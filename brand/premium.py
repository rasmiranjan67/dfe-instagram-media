# Premium "Pinterest-mood" image template for DFE (1080x1350, 4:5).
# Dark plum/navy base, film grain, soft brand-colour glows, an original ikat-inspired
# diamond band (Sambalpuri bandha mood, drawn from scratch), Lora italic eyebrow +
# huge Poppins hook, frosted card, CTA footer.
# Usage: from premium import poster; poster(path, city, eyebrow, hook_lines, card_lines, cta)
import sys, os, math, random
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "cartoon"))
from common import font, BOLD, REG, gradient, grad_color, logo_at, check_glyphs, wrap
W, H = 1080, 1350
LORA_I = "/usr/share/fonts/truetype/google-fonts/Lora-Italic-Variable.ttf"
CREAM = (250, 244, 236)

def lora(size, weight=500):
    f = ImageFont.truetype(LORA_I, size)
    try: f.set_variation_by_axes([weight])
    except Exception: pass
    return f

def background(seed=1, w=W, h=H):
    rnd = random.Random(seed)
    y = np.linspace(0, 1, h)[:, None]; x = np.linspace(0, 1, w)[None, :]
    base = np.zeros((h, w, 3))
    top, bot = np.array([22, 8, 44]), np.array([46, 6, 52])
    base[:] = top + (bot - top) * y[..., None]
    for c, cx, cy, r, a in [((106, 13, 200), .15, .12, .55, .55), ((200, 20, 170), .95, .55, .5, .45), ((255, 23, 68), .3, 1.0, .45, .35)]:
        d = np.sqrt((x - cx) ** 2 + ((y - cy) * h / w) ** 2)
        g = np.clip(1 - d / r, 0, 1) ** 2 * a
        base = base * (1 - g[..., None]) + np.array(c) * g[..., None]
    base += np.random.default_rng(seed).normal(0, 7, (h, w, 1))  # film grain
    return Image.fromarray(np.clip(base, 0, 255).astype(np.uint8))

def ikat_band(w, h, seed=2):
    """Original ikat-style stepped diamonds with soft 'bleed' edges."""
    band = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(band)
    s = h; n = w // s + 2
    for i in range(n):
        cx = i * s; col = grad_color((i % 6) / 5)
        for k, (scale, alpha) in enumerate([(0.48, 200), (0.32, 255), (0.14, 255)]):
            r = s * scale; c = col if k != 1 else (250, 244, 236)
            pts = [(cx, h / 2 - r), (cx + r, h / 2), (cx, h / 2 + r), (cx - r, h / 2)]
            d.polygon(pts, fill=c + (alpha,))
        d.rectangle((cx + s * 0.45, h / 2 - 3, cx + s * 0.55, h / 2 + 3), fill=(250, 244, 236, 160))
    band = band.filter(ImageFilter.GaussianBlur(1.2))
    # ikat bleed: horizontal jitter per row
    a = np.array(band); rng = np.random.default_rng(seed)
    for row in range(h): a[row] = np.roll(a[row], int(rng.integers(-4, 5)), axis=0)
    return Image.fromarray(a)

def frosted(img, box, radius=36):
    x0, y0, x1, y1 = box
    crop = img.crop(box).filter(ImageFilter.GaussianBlur(24))
    tint = Image.new("RGB", crop.size, (255, 255, 255)); crop = Image.blend(crop, tint, 0.10)
    m = Image.new("L", crop.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, crop.width - 1, crop.height - 1), radius, fill=255)
    img.paste(crop, (x0, y0), m)
    ImageDraw.Draw(img).rounded_rectangle(box, radius, outline=(255, 255, 255, 90), width=2)

def grad_text_on(img, xy, text, f, anchor="la"):
    d = ImageDraw.Draw(img); b = d.textbbox(xy, text, font=f, anchor=anchor)
    m = Image.new("L", img.size, 0); ImageDraw.Draw(m).text(xy, text, font=f, fill=255, anchor=anchor)
    g = Image.new("RGB", img.size); gw = b[2] - b[0] + 4
    g.paste(gradient(gw, b[3] - b[1] + 4), (b[0], b[1]))
    # lighten gradient for dark bg
    g = Image.blend(g, Image.new("RGB", img.size, (255, 255, 255)), 0.12)
    img.paste(g, (0, 0), m)

def white_logo(w):
    l = logo_at(w).convert("RGBA"); a = np.array(l)
    navy = (a[..., 2] < 120) & (a[..., 0] < 90) & (a[..., 3] > 0)  # "TECHNOLOGY" navy -> cream
    a[navy, 0:3] = CREAM; return Image.fromarray(a)

def poster(path, city, eyebrow, hook_lines, card_lines, cta="WhatsApp +91 84802 67352", seed=1, accent_idx=-1):
    """hook_lines: list of str; line index accent_idx drawn in gradient. card_lines: 2-3 short strings."""
    img = background(seed); d = ImageDraw.Draw(img)
    lg = logo_at(170).convert("RGBA"); cw, chh = lg.width + 44, lg.height + 28
    m = Image.new("L", (cw, chh), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, cw - 1, chh - 1), 22, fill=255)
    img.paste(Image.new("RGB", (cw, chh), (255, 255, 255)), (60, 58), m); img.paste(lg, (82, 72), lg)
    d.text((W - 70, 92), f"{city.upper()}  ·  ODISHA", font=font(BOLD, 24), fill=(230, 220, 240), anchor="ra")
    d.text((72, 230), eyebrow, font=lora(54), fill=(240, 200, 230))
    y = 300; hf = font(BOLD, 104)
    for i, line in enumerate(hook_lines):
        if i == (accent_idx % len(hook_lines)): grad_text_on(img, (66, y), line, hf)
        else: d.text((66, y), line, font=hf, fill=CREAM)
        y += 118
    band = ikat_band(W + 120, 70, seed); img.paste(band, (-60 + (seed * 17) % 60, y + 14), band)
    cy = y + 118; ch = 70 + 72 * len(card_lines)
    frosted(img, (66, cy, W - 66, cy + ch)); d = ImageDraw.Draw(img)
    yy = cy + 40
    for line in card_lines:
        d.ellipse((104, yy + 18, 122, yy + 36), fill=(255, 60, 140))
        d.text((146, yy), line, font=font(REG, 42), fill=CREAM); yy += 72
    # footer CTA pill
    pw, ph = 660, 92; px, py = (W - pw) // 2, H - 190
    m = Image.new("L", (pw, ph), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, pw - 1, ph - 1), ph // 2, fill=255)
    img.paste(gradient(pw, ph), (px, py), m)
    d.text((W // 2, py + ph // 2), cta, font=font(BOLD, 36), fill="white", anchor="mm")
    d.text((W // 2, H - 64), "dfetechnology.in  ·  @dfe_technology", font=font(REG, 28), fill=(220, 210, 235), anchor="mm")
    assert cy + ch < H - 215, "card overlaps CTA: shorten hook or card lines"
    check_glyphs([eyebrow] + hook_lines + card_lines + [cta, city.upper() + "  ·  ODISHA", "dfetechnology.in  ·  @dfe_technology"])
    img.convert("RGB").save(path, "JPEG", quality=93)
    return path

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "premium_sample.jpg"
    poster(out, "Bhubaneswar", "Bhubaneswar is searching.", ["Can they", "find your", "business?"],
           ["Google Maps profile, fully filled", "A fast website with WhatsApp", "Reels that show your real work"], seed=3)
