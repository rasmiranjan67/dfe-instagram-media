# 28 Dec 2026 (Mon): Google Maps tip for Berhampur shops before New Year 2027.
import sys, os, random
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "..", "brand"))
from PIL import Image, ImageDraw
from adreel import render
from adposter import rr, WA, RED
from common import font, BOLD, REG

def maps_screen(sw=560, sh=1148):
    s = Image.new("RGB", (sw, sh), (236, 240, 232)); d = ImageDraw.Draw(s)
    # generic map drawn from scratch
    d.rectangle((0, 0, sw, 560), fill=(229, 236, 224))
    d.polygon([(0, 380), (180, 330), (330, 420), (sw, 360), (sw, 470), (0, 500)], fill=(170, 210, 235))  # river
    for (a, b, w) in [((0, 160), (sw, 230), 26), ((200, 0), (250, 560), 22), ((420, 0), (380, 560), 18), ((0, 520), (sw, 470), 16)]:
        d.line([a, b], fill="white", width=w)
    random.seed(4)
    for _ in range(14):
        x, y = random.randint(10, sw - 70), random.randint(20, 520)
        d.rounded_rectangle((x, y, x + 50, y + 34), 6, fill=(214, 220, 208))
    rr(d, (24, 36, sw - 24, 96), 30, fill="white")
    d.text((56, 66), "shops near me", font=font(REG, 24), fill=(90, 90, 90), anchor="lm")
    # pin
    px, py = 290, 250
    d.ellipse((px - 40, py - 40, px + 40, py + 40), fill=RED); d.polygon([(px - 30, py + 22), (px + 30, py + 22), (px, py + 80)], fill=RED)
    d.ellipse((px - 15, py - 15, px + 15, py + 15), fill="white")
    # listing card
    rr(d, (0, 540, sw, sh), 34, fill="white")
    d.text((28, 590), "Your Shop", font=font(BOLD, 40), fill=(25, 25, 30))
    d.text((28, 645), "Berhampur, Odisha", font=font(REG, 24), fill=(110, 110, 120))
    for i in range(5):
        cx = 40 + i * 36; d.regular_polygon((cx, 700, 15), 5, rotation=-90, fill=(255, 183, 0))
    d.text((230, 700), "New reviews", font=font(REG, 22), fill=(110, 110, 120), anchor="lm")
    rr(d, (28, 740, 270, 784), 22, fill=(225, 245, 230))
    d.text((149, 762), "Open now", font=font(BOLD, 22), fill=(20, 130, 60), anchor="mm")
    rr(d, (284, 740, sw - 28, 784), 22, fill=(255, 238, 230))
    d.text(((284 + sw - 28) // 2, 762), "New Year hours", font=font(BOLD, 20), fill=(200, 60, 20), anchor="mm")
    bw = (sw - 56 - 24) // 3
    for i, (lab, col) in enumerate([("Call", (40, 90, 220)), ("WhatsApp", WA), ("Directions", (25, 25, 30))]):
        x0 = 28 + i * (bw + 12); rr(d, (x0, 810, x0 + bw, 870), 30, fill=col)
        d.text((x0 + bw // 2, 840), lab, font=font(BOLD, 21), fill="white", anchor="mm")
    cols = [(250, 220, 190), (210, 230, 250), (240, 210, 235)]
    for i in range(3):
        x0 = 28 + i * (bw + 12); rr(d, (x0, 900, x0 + bw, 1060), 16, fill=cols[i])
        d.ellipse((x0 + bw // 2 - 30, 950, x0 + bw // 2 + 30, 1010), fill="white")
    d.text((28, 1090), "Photos  |  Posts  |  Reviews", font=font(REG, 22), fill=(110, 110, 120))
    return s

cfg = dict(
    city="Berhampur",
    hook=["BERHAMPUR", "SHOP OWNERS", "DON'T SWIPE"],
    hook_colors=[(255, 214, 102), None, None],
    hook_sub="Is your shop on Google Maps?",
    mid_head=["4 MAPS FIXES", "BEFORE NEW YEAR"],
    screen=maps_screen(),
    chips=[("Update hours", "New Year timings", (255, 152, 0)),
           ("Add fresh photos", "shop, products, team", (200, 20, 170)),
           ("Ask for reviews", "after every happy sale", (106, 13, 200)),
           ("Call + WhatsApp", "one tap to reach you", WA)],
    end_lines=["BERHAMPUR", "GET FOUND", "ON GOOGLE"],
    end_colors=[(255, 214, 102), None, None],
    end_sub="+ FREE website audit",
    hook_len=2.6, mid_len=6.0, end_len=3.4,
)

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "reel-berhampur-google-maps.mp4")
    print(render(out, cfg, workdir=sys.argv[2] if len(sys.argv) > 2 else None))
