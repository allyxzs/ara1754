#!/usr/bin/env python3
"""Generate print.png and demo.gif (PIL only, deterministic): apparatus silhouettes."""
import os
from PIL import Image, ImageDraw, ImageFont
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
A = (167, 139, 250); BG = (18, 10, 36); CARD = (32, 20, 61); TXT = (245, 243, 255); MUT = (196, 181, 232)
TITLE = 'Gymnastics Routine Builder'; SUB = 'D plus E, element by element.'; N = "1754"
def font(s, bold=False):
    p = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
    return ImageFont.truetype(p, s) if os.path.exists(p) else ImageFont.load_default()
def frame(t=1.0):
    W, H = 1200, 750; im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im, "RGBA")
    for i in range(28):
        d.ellipse([W-420+i*6, -260+i*4, W+80-i*2, 240-i*2], fill=A+(7,))
    d.rounded_rectangle([48, 44, W-48, H-44], 32, fill=CARD+(235,), outline=A+(120,), width=2)
    d.text((88, 80), f"ARA {N}", font=font(26, True), fill=A)
    d.text((88, 118), TITLE, font=font(44, True), fill=TXT)
    d.text((88, 182), SUB, font=font(25), fill=MUT)
    for i, lab in enumerate(["EN", "PT", "ES"]):
        x = W-330+i*78; d.rounded_rectangle([x, 78, x+62, 118], 20, fill=A+(255,) if i == 0 else CARD+(255,))
        d.text((x+16, 87), lab, font=font(20, True), fill=(46, 16, 101) if i == 0 else TXT)
    for cx in (330,520):
        d.line([(cx,300),(cx,380)], fill=MUT+(255,), width=6)
        d.ellipse([cx-52,378,cx+52,482], outline=A+(255,), width=12)
    d.rounded_rectangle([680,410,1020,428], 9, fill=A+(255,))
    d.line([(730,428),(700,545)], fill=MUT+(255,), width=8); d.line([(970,428),(1000,545)], fill=MUT+(255,), width=8)
    for i in range(6):
        x=180+i*155; r=int((26+4*i)*t)+8
        d.ellipse([x-r,560-r,x+r,560+r], fill=A+(110+int(20*i),), outline=A+(255,), width=2)
    for i, (lab, val) in enumerate([('Total', '13.10'), ('D score', '4.30'), ('E score', '8.80')]):
        x = 88+i*348; d.rounded_rectangle([x, 612, x+316, 690], 20, fill=BG, outline=A+(110,))
        d.text((x+22, 626), lab, font=font(19), fill=MUT); d.text((x+22, 650), val, font=font(32, True), fill=TXT)
    return im
if __name__ == "__main__":
    os.makedirs(os.path.join(ROOT, "assets"), exist_ok=True)
    frame(1.0).save(os.path.join(ROOT, "assets", "print.png"))
    frames = [frame(0.15+0.85*i/11) for i in range(12)] + [frame(1.0)]*4
    frames[0].save(os.path.join(ROOT, "assets", "demo.gif"), save_all=True, append_images=frames[1:], duration=140, loop=0)
    print("assets ok")
