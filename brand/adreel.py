# Code-made Reel in the approved red "agency ad" style (fallback when Gemini isn't reachable).
# 1080x1920, ~12 s: Anton hook naming the city > tilted phone with an app/website screen and
# feature chips popping in one by one > red end card (logo chip, city, FREE website audit, CTA bar).
# Usage: import render(out_mp4, cfg)  -- see posts/2026-12-25/make_reel.py for a cfg example.
import sys, os, math, subprocess
from PIL import Image, ImageDraw, ImageFilter
sys.path.insert(0, os.path.dirname(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "cartoon"))
from adposter import red_bg, anton, phone, shadow, chip, rr, RED, WA
from common import font, BOLD, REG, logo_at, check_glyphs
from kinetic import ease, eo, make_music

W, H, FPS = 1080, 1920, 30
SAFE_TOP, SAFE_BOT = 170, H - 300

def orbs(img):
    for (x, y, r, col) in [(960, 300, 150, (255, 120, 160)), (100, 1600, 190, (200, 20, 170))]:
        o = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(o).ellipse((x - r, y - r, x + r, y + r), fill=col + (110,))
        img = Image.alpha_composite(img, o.filter(ImageFilter.GaussianBlur(40)))
    return img

def logo_chip(img, cy, size=200):
    d = ImageDraw.Draw(img); lg = logo_at(size).convert("RGBA"); cw, chh = lg.width + 50, lg.height + 30
    rr(d, (W // 2 - cw // 2, cy, W // 2 + cw // 2, cy + chh), chh // 2, fill="white")
    img.alpha_composite(lg, (W // 2 - lg.width // 2, cy + 15)); return cy + chh

def headline_layer(lines, maxw=960, start=150, gap=8, colors=None):
    """Big white Anton lines with a dark drop shadow, centred. Returns RGBA layer and its height."""
    tmp = ImageDraw.Draw(Image.new("L", (1, 1))); fonts = []
    for ln in lines:
        sz = start
        while tmp.textlength(ln, font=anton(sz)) > maxw: sz -= 4
        fonts.append(anton(sz))
    hgt = sum(f.size + gap for f in fonts) + 20
    lay = Image.new("RGBA", (W, hgt), (0, 0, 0, 0)); d = ImageDraw.Draw(lay); y = 0
    for i, (ln, f) in enumerate(zip(lines, fonts)):
        col = (colors[i] if colors else None) or "white"
        d.text((W // 2 + 5, y + 7), ln, font=f, fill=(70, 0, 6), anchor="mt")
        d.text((W // 2, y), ln, font=f, fill=col, anchor="mt"); y += f.size + gap
    return lay, hgt

def paste_scaled(img, layer, s, cx, cy, alpha=1.0):
    if s <= 0.01: return
    l = layer.resize((max(1, int(layer.width * s)), max(1, int(layer.height * s))), Image.LANCZOS)
    if alpha < 1: l.putalpha(l.split()[-1].point(lambda v: int(v * alpha)))
    img.alpha_composite(l, (int(cx - l.width / 2), int(cy - l.height / 2)))

def cta_bar(img, y, w=820, h=104):
    d = ImageDraw.Draw(img); x = (W - w) // 2
    rr(d, (x, y, x + w, y + h), h // 2, fill="white")
    rr(d, (x + 8, y + 8, x + 320, y + h - 8), (h - 16) // 2, fill=RED)
    d.text((x + 164, y + h // 2), "Contact Us", font=font(BOLD, 38), fill="white", anchor="mm")
    d.text((x + 575, y + h // 2), "+91 84802 67352", font=font(BOLD, 42), fill=(30, 12, 30), anchor="mm")

def render(out_mp4, cfg, workdir=None):
    """cfg: city, hook (list of lines), mid_head (lines), screen (PIL image), chips [(title, sub, rgb)],
    end_lines (list), end_sub, hook_len, mid_len, end_len."""
    workdir = workdir or out_mp4 + "_frames"; os.makedirs(workdir, exist_ok=True)
    hl, ml, el = cfg.get("hook_len", 2.6), cfg.get("mid_len", 6.0), cfg.get("end_len", 3.4)
    total = hl + ml + el; N = int(round(total * FPS))
    base = orbs(red_bg(W, H, .55, .45))
    hook, hh = headline_layer(cfg["hook"], start=190, colors=cfg.get("hook_colors"))
    mid, mh = headline_layer(cfg["mid_head"], start=110)
    ph = phone(cfg["screen"], pw=500, tilt=-6); sh, off = shadow(ph)
    chips = [chip(t, s, c, w=470) for (t, s, c) in cfg["chips"]]
    end, eh = headline_layer(cfg["end_lines"], start=170, colors=cfg.get("end_colors"))
    texts = cfg["hook"] + cfg["mid_head"] + cfg["end_lines"] + [cfg["end_sub"], "Contact Us", "+91 84802 67352", "dfetechnology.in", "@dfe_technology"]
    texts += [x for c in cfg["chips"] for x in c[:2]]; check_glyphs(texts)
    # layout checks (safe zones)
    assert 700 - hh / 2 > SAFE_TOP and 700 + hh / 2 < SAFE_BOT, "hook outside safe zone"
    assert SAFE_TOP + 20 + mh < 520, "mid headline collides with phone"
    chip_pos = [(560, 640), (40, 930), (560, 1210), (40, 1460)][:len(chips)]
    for (cx, cy) in chip_pos: assert cy + 110 < SAFE_BOT and cy > SAFE_TOP
    for fi in range(N):
        t = fi / FPS; img = base.copy(); d = ImageDraw.Draw(img)
        if t < hl:
            s = ease(t / 0.45); wob = 1 + 0.015 * math.sin(t * 7)
            paste_scaled(img, hook, s * wob, W // 2, 700)
            if t > 0.9:
                a = eo((t - 0.9) / 0.4)
                paste_scaled(img, headline_layer([cfg["hook_sub"]], start=54)[0], 1, W // 2, 1180 + (1 - a) * 40, alpha=a)
        elif t < hl + ml:
            lt = t - hl
            img.alpha_composite(mid, (0, int(SAFE_TOP + 20 - (1 - eo(lt / 0.4)) * 200)))
            px = 290 + int((1 - eo(lt / 0.5)) * 900); py = 520 + int(10 * math.sin(lt * 2))
            img.alpha_composite(sh, (px + off[0], py + off[1])); img.alpha_composite(ph, (px, py))
            step = (ml - 0.8) / len(chips)
            for i, (c, (cx, cy)) in enumerate(zip(chips, chip_pos)):
                ct = lt - 0.6 - i * step
                if ct <= 0: continue
                csh, co = shadow(c, blur=14, off=(8, 12), alpha=90)
                s = ease(ct / 0.35); img.alpha_composite(csh, (cx + co[0], cy + co[1]))
                paste_scaled(img, c, s, cx + c.width / 2, cy + c.height / 2)
        else:
            lt = t - hl - ml
            yb = logo_chip(img, 230 - int((1 - eo(lt / 0.35)) * 120))
            d = ImageDraw.Draw(img); d.text((W // 2, yb + 34), "@dfe_technology", font=font(REG, 30), fill=(255, 225, 225), anchor="mm")
            paste_scaled(img, end, ease((lt - 0.15) / 0.45), W // 2, 560 + eh / 2)
            if lt > 0.6:
                a = eo((lt - 0.6) / 0.3)
                paste_scaled(img, headline_layer([cfg["end_sub"]], start=50)[0], 1, W // 2, 600 + eh + 60, alpha=a)
            if lt > 0.9:
                y = 1330 + int((1 - eo((lt - 0.9) / 0.35)) * 400); cta_bar(img, y)
                d = ImageDraw.Draw(img); d.text((W // 2, y + 150), "dfetechnology.in", font=font(BOLD, 40), fill="white", anchor="mm")
        img.convert("RGB").save(f"{workdir}/f{fi:04d}.png")
    wav = os.path.join(workdir, "music.wav"); make_music(wav, total, [0.05, hl, hl + ml], bpm=118)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", f"{workdir}/f%04d.png", "-i", wav,
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-r", str(FPS),
                    "-c:a", "aac", "-b:a", "160k", "-shortest", "-movflags", "+faststart", out_mp4], check=True)
    return total
