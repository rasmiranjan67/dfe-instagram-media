# Reusable kinetic-typography Reel renderer (1080x1920) in DFE brand style.
# Usage: python3 kinetic.py OUTDIR  (edit HOOK / BEATS / END below, or import render())
import sys, os, math, subprocess, wave
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "cartoon"))
from common import *

W, H, FPS = 1080, 1920, 30

def ease(t):  # easeOutBack
    t = max(0, min(1, t)); c = 1.70158
    return 1 + (c + 1) * (t - 1) ** 3 + c * (t - 1) ** 2
def eo(t):
    t = max(0, min(1, t)); return 1 - (1 - t) ** 3

def pill(img, cx, cy, text, f, pad=40, h=110, grad=True, fg="white", alpha=1.0):
    d = ImageDraw.Draw(img); w = int(d.textlength(text, font=f)) + pad * 2
    box = gradient(w, h) if grad else Image.new("RGB", (w, h), (243, 238, 250))
    m = Image.new("L", (w, h), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, w - 1, h - 1), h // 2, fill=int(255 * alpha))
    img.paste(box, (cx - w // 2, cy - h // 2), m)
    if alpha > 0.5: d.text((cx, cy), text, font=f, fill=fg, anchor="mm")

def paste_scaled(img, layer, s, cx, cy):
    if s <= 0.01: return
    l = layer.resize((max(1, int(layer.width * s)), max(1, int(layer.height * s))), Image.LANCZOS)
    img.paste(l, (int(cx - l.width / 2), int(cy - l.height / 2)), l)

def text_layer(text, f, color=NAVY, gradfill=False):
    tmp = ImageDraw.Draw(Image.new("L", (1, 1))); b = tmp.textbbox((0, 0), text, font=f)
    w, h = b[2] - b[0] + 10, b[3] - b[1] + 10
    lay = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    m = Image.new("L", (w, h), 0); ImageDraw.Draw(m).text((-b[0] + 5, -b[1] + 5), text, font=f, fill=255)
    fill = gradient(w, h).convert("RGBA") if gradfill else Image.new("RGBA", (w, h), color + (255,))
    lay.paste(fill, (0, 0), m); return lay

def frame_base(t):
    img = Image.new("RGB", (W, H), "white"); d = ImageDraw.Draw(img)
    # drifting soft gradient circles
    for i, (x0, y0, r) in enumerate([(150, 420, 260), (950, 1450, 320), (900, 300, 140)]):
        x = x0 + 30 * math.sin(t * 0.8 + i); y = y0 + 30 * math.cos(t * 0.6 + i)
        c = grad_color(i / 2); c = lerp(c, (255, 255, 255), 0.9)
        d.ellipse((x - r, y - r, x + r, y + r), fill=c)
    img.paste(gradient(W, 16), (0, 0)); img.paste(gradient(W, 16), (0, H - 16))
    return img, d

def render(out_mp4, hook, beats, end, beat_len=2.7, hook_len=2.6, end_len=3.8, wav=None):
    tmp = out_mp4 + "_frames"; os.makedirs(tmp, exist_ok=True)
    total = hook_len + beat_len * len(beats) + end_len; N = int(total * FPS)
    lg = logo_at(300)
    for fi in range(N):
        t = fi / FPS; img, d = frame_base(t)
        img.paste(logo_at(220), (70, 190), logo_at(220))
        if t < hook_len:
            lt = t
            for i, (txt, size, g) in enumerate(hook):
                lay = text_layer(txt, font(BOLD, size), gradfill=g)
                s = ease((lt - i * 0.22) / 0.35)
                paste_scaled(img, lay, s, W // 2, 640 + sum(h[1] * 1.2 for h in hook[:i]))
        elif t < hook_len + beat_len * len(beats):
            k = int((t - hook_len) // beat_len); lt = (t - hook_len) - k * beat_len
            num, title, ex = beats[k]
            # progress dots
            for j in range(len(beats)):
                cx = W // 2 + (j - (len(beats) - 1) / 2) * 60
                if j <= k: img.paste(gradient(36, 36), (int(cx - 18), 1500), Image.new("L", (36, 36), 0) if False else _circ(36))
                else: d.ellipse((cx - 18, 1500, cx + 18, 1536), outline=GREY, width=3)
            off = int((1 - eo(lt / 0.35)) * 900)
            nl = text_layer(num, font(BOLD, 300), gradfill=True)
            paste_scaled(img, nl, ease(lt / 0.4), W // 2, 560)
            y = 820
            for i, line in enumerate(wrap(d, title, font(BOLD, 84), 940)):
                lay = text_layer(line, font(BOLD, 84))
                o = int((1 - eo((lt - 0.12 - i * 0.08) / 0.35)) * 1000)
                img.paste(lay, (W // 2 - lay.width // 2 + o, y), lay); y += 110
            if lt > 0.6:
                a = eo((lt - 0.6) / 0.3)
                d.text((W // 2, y + 70), "e.g.", font=font(REG, 44), fill=GREY, anchor="mm")
                ys = y + 180
                for line in ex.split("\n"):
                    pill(img, W // 2, ys + int((1 - a) * 60), line, font(BOLD, 52), grad=False, fg=NAVY, alpha=a); ys += 135
        else:
            lt = t - hook_len - beat_len * len(beats)
            paste_scaled(img, lg.convert("RGBA"), ease(lt / 0.45) * 2.4, W // 2, 560)
            y = 820
            for i, (txt, size, g) in enumerate(end["lines"]):
                lay = text_layer(txt, font(BOLD, size), gradfill=g)
                paste_scaled(img, lay, ease((lt - 0.3 - i * 0.15) / 0.35), W // 2, int(y)); y += size * 1.3
            if lt > 1.0:
                s = 1 + 0.04 * math.sin((lt - 1) * 6)
                lay = Image.new("RGBA", (900, 180), (0, 0, 0, 0)); pill(lay, 450, 90, end["cta"], font(BOLD, 72), pad=60, h=170)
                paste_scaled(img, lay, ease((lt - 1.0) / 0.35) * s, W // 2, 1400)
        d.text((W // 2, H - 330), "@dfe_technology", font=font(BOLD, 36), fill=GREY, anchor="mm")
        img.save(f"{tmp}/f{fi:04d}.png")
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", f"{tmp}/f%04d.png"]
    if wav: cmd += ["-i", wav, "-c:a", "aac", "-b:a", "160k", "-shortest"]
    cmd += ["-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-movflags", "+faststart", out_mp4]
    subprocess.run(cmd, check=True); return N

_cc = {}
def _circ(s):
    if s not in _cc:
        m = Image.new("L", (s, s), 0); ImageDraw.Draw(m).ellipse((0, 0, s - 1, s - 1), fill=255); _cc[s] = m
    return _cc[s]

def make_music(path, total, cues, bpm=112, sr=44100):
    """Self-generated soft synth groove + whoosh on each cue time (seconds)."""
    n = int(total * sr); out = np.zeros(n); beat = 60 / bpm
    notes = [57, 60, 64, 67, 69, 67, 64, 60]  # A minor-ish arpeggio
    prog = [0, 0, -4, -4, -7, -7, -2, -2]
    i = 0; t = 0.0
    while t < total:
        st = int(t * sr); L = int(beat / 2 * sr); tt = np.arange(L) / sr
        root = prog[(i // 8) % len(prog)]
        f = 440 * 2 ** ((notes[i % 8] + root - 69) / 12)
        tone = (np.sin(2 * np.pi * f * tt) + 0.3 * np.sin(4 * np.pi * f * tt)) * np.exp(-tt * 7) * 0.12
        out[st:st + L] += tone[:max(0, min(L, n - st))]
        if i % 2 == 0:  # kick
            kL = int(0.18 * sr); kt = np.arange(kL) / sr
            k = np.sin(2 * np.pi * (50 + 90 * np.exp(-kt * 30)) * kt) * np.exp(-kt * 14) * 0.35
            out[st:st + kL] += k[:max(0, min(kL, n - st))]
        if i % 4 == 2:  # hat/snare-ish
            hL = int(0.08 * sr); h = np.random.randn(hL) * np.exp(-np.arange(hL) / sr * 40) * 0.08
            out[st:st + hL] += h[:max(0, min(hL, n - st))]
        if i % 8 == 0:  # bass
            bL = int(beat * 4 * sr); bt = np.arange(bL) / sr
            fb = 440 * 2 ** ((45 + root - 69) / 12)
            b = np.sin(2 * np.pi * fb * bt) * np.minimum(1, bt * 20) * np.exp(-bt * 0.8) * 0.16
            out[st:st + bL] += b[:max(0, min(bL, n - st))]
        i += 1; t += beat / 2
    for c in cues:  # whoosh
        st = int(c * sr); L = int(0.35 * sr)
        wn = np.random.randn(L); env = np.sin(np.linspace(0, np.pi, L)) ** 2
        wn = np.convolve(wn, np.ones(8) / 8, mode="same") * env * 0.12
        out[st:st + L] += wn[:max(0, min(L, n - st))]
    fade = int(0.8 * sr); out[-fade:] *= np.linspace(1, 0, fade)
    out = np.clip(out / max(1e-6, np.abs(out).max()) * 0.8, -1, 1)
    with wave.open(path, "w") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((out * 32767).astype(np.int16).tobytes())
