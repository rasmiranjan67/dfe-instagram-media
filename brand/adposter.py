# Bold "agency ad" poster (Pinterest reference style, owner's choice 23 Dec 2026):
# solid red studio background with vignette, huge Anton condensed headline, a 3D-tilted phone
# mockup showing a DFE-style website/app screen drawn from scratch, floating notification chips,
# white CTA pill "Contact Us | +91 84802 67352". 1080x1350.
import sys, os, math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "cartoon"))
from common import font, BOLD, REG, gradient, logo_at, check_glyphs
W, H = 1080, 1350
ANTON = "/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf"
def anton(s): return ImageFont.truetype(ANTON, s)
RED_DARK, RED, RED_LIGHT = (95, 4, 10), (178, 14, 24), (226, 58, 58)
WA = (37, 211, 102)

def red_bg(w=W, h=H, cx=.62, cy=.42, base=(RED_DARK, RED, RED_LIGHT)):
    y, x = np.mgrid[0:h, 0:w]; d = np.sqrt(((x / w - cx) * 1.1) ** 2 + (y / h - cy) ** 2)
    t = np.clip(d / 0.85, 0, 1)[..., None]
    a, b, c = [np.array(v, float) for v in base]
    img = np.where(t < .5, c + (b - c) * (t / .5), b + (a - b) * ((t - .5) / .5))
    img += np.random.default_rng(1).normal(0, 3, (h, w, 1))
    return Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).convert("RGBA")

def rr(d, box, r, **k): d.rounded_rectangle(box, r, **k)

def screen_website(sw, sh, city, shop="Your Shop", accent=(200, 20, 70)):
    """A generic small-business website screen, drawn from scratch."""
    s = Image.new("RGB", (sw, sh), (250, 247, 244)); d = ImageDraw.Draw(s)
    d.text((70, 40), "9:41", font=font(BOLD, 22), fill=(20, 20, 20), anchor="mm")
    rr(d, (24, 92, sw - 24, 140), 24, fill=(236, 232, 228))
    d.text((48, 116), f"{shop.lower().replace(' ', '')}.in", font=font(REG, 22), fill=(90, 90, 90), anchor="lm")
    d.text((28, 150), shop, font=font(BOLD, 40), fill=(30, 12, 30))
    d.text((28, 200), f"{city}, Odisha", font=font(REG, 24), fill=(120, 100, 110))
    hero = gradient(sw - 56, 230).convert("RGB"); s.paste(hero, (28, 250))
    for i in range(3):  # abstract product shapes
        cx = 110 + i * 150; d.ellipse((cx - 55, 300, cx + 55, 410), fill=(255, 240, 230)); d.ellipse((cx - 30, 325, cx + 30, 385), fill=(255, 200, 150))
    d.text((48, 440), "Fresh today", font=font(BOLD, 28), fill="white")
    rr(d, (28, 510, sw - 28, 584), 37, fill=WA)
    d.text((sw // 2, 547), "Order on WhatsApp", font=font(BOLD, 28), fill="white", anchor="mm")
    rr(d, (28, 600, sw - 28, 674), 37, outline=(30, 12, 30), width=3)
    d.text((sw // 2, 637), "Call now", font=font(BOLD, 28), fill=(30, 12, 30), anchor="mm")
    y = 700
    for r in range(2):
        for c in range(2):
            x0 = 28 + c * ((sw - 56) // 2 + 6); bw = (sw - 56) // 2 - 6
            rr(d, (x0, y, x0 + bw, y + 200), 20, fill="white")
            rr(d, (x0 + 14, y + 14, x0 + bw - 14, y + 120), 14, fill=(245, 225, 215) if (r + c) % 2 else (230, 225, 245))
            d.rectangle((x0 + 14, y + 138, x0 + bw - 60, y + 152), fill=(60, 50, 60))
            d.rectangle((x0 + 14, y + 166, x0 + bw - 110, y + 178), fill=(180, 170, 180))
        y += 216
    return s

def phone(screen, pw=520, tilt=-7):
    ph = int(pw * 2.05); body = Image.new("RGBA", (pw + 40, ph + 40), (0, 0, 0, 0)); d = ImageDraw.Draw(body)
    rr(d, (20, 20, pw + 20, ph + 20), 78, fill=(30, 30, 34))
    rr(d, (24, 24, pw + 16, ph + 16), 74, outline=(120, 120, 128), width=3)
    sc = screen.resize((pw - 40, ph - 40)); m = Image.new("L", sc.size, 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, sc.width - 1, sc.height - 1), 60, fill=255)
    body.paste(sc, (40, 40), m)
    rr(d, (pw // 2 - 60, 58, pw // 2 + 100, 96), 19, fill=(10, 10, 12))  # island
    # glass highlight
    gl = Image.new("L", body.size, 0); ImageDraw.Draw(gl).polygon([(40, 40), (pw * .55, 40), (40, ph * .5)], fill=38)
    body.paste(Image.new("RGBA", body.size, (255, 255, 255, 255)), (0, 0), gl)
    return body.rotate(tilt, resample=Image.BICUBIC, expand=True)

def shadow(layer, blur=40, off=(30, 50), alpha=150):
    a = layer.split()[-1].point(lambda v: alpha if v > 0 else 0)
    sh = Image.new("RGBA", layer.size, (40, 0, 0, 0)); sh.putalpha(a)
    pad = blur * 3; big = Image.new("RGBA", (layer.width + pad * 2, layer.height + pad * 2), (0, 0, 0, 0))
    big.paste(sh, (pad, pad)); return big.filter(ImageFilter.GaussianBlur(blur)), (off[0] - pad, off[1] - pad)

def chip(text, sub, icon_col=WA, w=420):
    c = Image.new("RGBA", (w, 110), (0, 0, 0, 0)); d = ImageDraw.Draw(c)
    rr(d, (0, 0, w - 1, 109), 28, fill=(255, 255, 255, 245))
    d.ellipse((20, 25, 80, 85), fill=icon_col); d.line((36, 56, 47, 68, 66, 42), fill="white", width=7, joint="curve")
    d.text((100, 26), text, font=font(BOLD, 26), fill=(30, 12, 30)); d.text((100, 62), sub, font=font(REG, 22), fill=(110, 100, 110))
    return c

def poster(path, city, head_lines, sub_lines, chips=(("New WhatsApp enquiry", "from your website"),), shop="Your Shop"):
    img = red_bg()
    for (x, y, r, col) in [(980, 160, 110, (255, 120, 160)), (90, 1180, 140, (200, 20, 170))]:  # blurred brand orbs
        o = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(o).ellipse((x - r, y - r, x + r, y + r), fill=col + (120,))
        img = Image.alpha_composite(img, o.filter(ImageFilter.GaussianBlur(28)))
    d = ImageDraw.Draw(img)
    # logo chip top-centre
    lg = logo_at(200).convert("RGBA"); cw, chh = lg.width + 50, lg.height + 30
    rr(d, (W // 2 - cw // 2, 46, W // 2 + cw // 2, 46 + chh), chh // 2, fill="white")
    img.alpha_composite(lg, (W // 2 - lg.width // 2, 61))
    d.text((W // 2, 46 + chh + 30), "@dfe_technology", font=font(REG, 26), fill=(255, 225, 225), anchor="mm")
    # phone
    ph = phone(screen_website(560, 1148, city, shop), pw=420)
    sh, off = shadow(ph); px, py = 10, 230
    img.alpha_composite(sh, (px + off[0], py + off[1])); img.alpha_composite(ph, (px, py))
    # headline
    x = 545; y = 290; d = ImageDraw.Draw(img); maxw = W - x - 50
    for i, line in enumerate(head_lines):
        sz = 132
        while d.textlength(line, font=anton(sz)) > maxw: sz -= 4
        f = anton(sz)
        d.text((x + 4, y + 6), line, font=f, fill=(70, 0, 6)); d.text((x, y), line, font=f, fill="white")
        y += f.size + 6
    y += 30
    for line in sub_lines:
        d.text((x + 4, y), line, font=font(REG, 36), fill=(255, 232, 232)); y += 50
    # chips
    spots = [(x - 10, y + 40), (120, 835)]
    for (t, s), (cx_, cy_) in zip(chips, spots):
        c = chip(t, s); csh, co = shadow(c, blur=18, off=(8, 14), alpha=90)
        img.alpha_composite(csh, (cx_ + co[0], cy_ + co[1])); img.alpha_composite(c, (cx_, cy_))
    assert y + 40 + 110 < H - 180, "headline block too tall" 
    # CTA pill
    pw_, ph_ = 760, 96; px_, py_ = (W - pw_) // 2, H - 160
    rr(d, (px_, py_, px_ + pw_, py_ + ph_), ph_ // 2, fill="white")
    rr(d, (px_ + 8, py_ + 8, px_ + 300, py_ + ph_ - 8), (ph_ - 16) // 2, fill=RED)
    d.text((px_ + 154, py_ + ph_ // 2), "Contact Us", font=font(BOLD, 36), fill="white", anchor="mm")
    d.text((px_ + 530, py_ + ph_ // 2), "+91 84802 67352", font=font(BOLD, 40), fill=(30, 12, 30), anchor="mm")
    d = ImageDraw.Draw(img); d.text((W // 2, H - 36), "dfetechnology.in", font=font(BOLD, 24), fill=(255, 220, 220), anchor="mm")
    check_glyphs(head_lines + sub_lines + [c[0] for c in chips] + [c[1] for c in chips] + ["Contact Us", "+91 84802 67352", "Order on WhatsApp", "Call now", "Fresh today", f"{city}, Odisha"])
    img.convert("RGB").save(path, "JPEG", quality=93); return path

if __name__ == "__main__":
    poster(sys.argv[1] if len(sys.argv) > 1 else "adposter_sample.jpg", "Cuttack",
           ["GET YOUR", "CUTTACK", "SHOP", "ONLINE"], ["Websites that bring", "WhatsApp orders"],
           chips=(("New WhatsApp order", "from your website"), ("Found on Google", "\"sweet shop near me\"")))
