# 25 Dec 2026 (Fri): mobile app idea for Cuttack sweet shops - New Year / party pre-orders.
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "..", "brand"))
from PIL import Image, ImageDraw
from adreel import render
from adposter import rr, WA
from common import font, BOLD, REG, gradient

def app_screen(sw=560, sh=1148):
    s = Image.new("RGB", (sw, sh), (252, 248, 243)); d = ImageDraw.Draw(s)
    d.text((70, 40), "9:41", font=font(BOLD, 22), fill=(20, 20, 20), anchor="mm")
    d.text((28, 90), "Your Sweet Shop", font=font(BOLD, 38), fill=(40, 12, 20))
    d.text((28, 140), "Cuttack, Odisha  |  Open now", font=font(REG, 22), fill=(120, 100, 110))
    hero = gradient(sw - 56, 170).convert("RGB"); s.paste(hero, (28, 186))
    d.text((52, 220), "Party pre-order", font=font(BOLD, 32), fill="white")
    d.text((52, 264), "Pick a date & time", font=font(REG, 24), fill="white")
    rr(d, (sw - 190, 282, sw - 52, 330), 24, fill="white")
    d.text((sw - 121, 306), "Book", font=font(BOLD, 24), fill=(200, 20, 120), anchor="mm")
    d.text((28, 382), "Menu", font=font(BOLD, 30), fill=(40, 12, 20))
    items = [("Rasagola box", (255, 245, 225), (250, 235, 200)), ("Chhena poda", (255, 225, 190), (205, 120, 60)),
             ("Rasabali", (255, 238, 215), (235, 180, 110)), ("Mixed box", (240, 228, 250), (200, 150, 220))]
    y = 430
    for i, (name, bg, dot) in enumerate(items):
        x0 = 28 + (i % 2) * ((sw - 56) // 2 + 8); bw = (sw - 56) // 2 - 8
        rr(d, (x0, y, x0 + bw, y + 230), 20, fill="white")
        rr(d, (x0 + 12, y + 12, x0 + bw - 12, y + 130), 14, fill=bg)
        for k in range(3):
            cx = x0 + 50 + k * 70; d.ellipse((cx - 24, y + 48, cx + 24, y + 96), fill=dot)
        d.text((x0 + 16, y + 146), name, font=font(BOLD, 24), fill=(40, 12, 20))
        rr(d, (x0 + 16, y + 186, x0 + 110, y + 218), 16, fill=(245, 235, 240))
        d.text((x0 + 63, y + 202), "+ Add", font=font(BOLD, 20), fill=(200, 20, 120), anchor="mm")
        if i % 2: y += 246
    rr(d, (28, y + 10, sw - 28, y + 84), 37, fill=(40, 12, 20))
    d.text((sw // 2, y + 47), "Repeat last order", font=font(BOLD, 28), fill="white", anchor="mm")
    rr(d, (28, y + 100, sw - 28, y + 174), 37, fill=WA)
    d.text((sw // 2, y + 137), "Order alert on WhatsApp", font=font(BOLD, 26), fill="white", anchor="mm")
    return s

cfg = dict(
    city="Cuttack",
    hook=["CUTTACK", "SWEET SHOP?", "DON'T SWIPE"],
    hook_colors=[(255, 214, 102), None, None],
    hook_sub="New Year orders are coming",
    mid_head=["AN APP THAT", "TAKES ORDERS FOR YOU"],
    screen=app_screen(),
    chips=[("Menu with photos", "customers choose fast", (255, 152, 0)),
           ("Party pre-orders", "date & time booked", (200, 20, 170)),
           ("Order alert", "straight to WhatsApp", WA),
           ("Repeat order", "in one tap", (106, 13, 200))],
    end_lines=["CUTTACK", "LET'S BUILD", "YOUR APP"],
    end_colors=[(255, 214, 102), None, None],
    end_sub="+ FREE website audit",
    hook_len=2.6, mid_len=6.0, end_len=3.4,
)

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "reel-cuttack-sweet-shop-app.mp4")
    print(render(out, cfg, workdir=sys.argv[2] if len(sys.argv) > 2 else None))
