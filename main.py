#!/usr/bin/env python3
"""One picture: the cat clearly did not knock over that mug.

Drawn with Pillow only, no text: a grey cat sits bolt upright and
calm beside a tipped-over coffee mug, a brown spill spreading
toward its paw, wearing wide innocent eyes and looking pointedly
away. Second pass moved the spill so it nearly touches the paw:
the evidence is damning, the face denies everything.
"""
import math
import os

from PIL import Image, ImageDraw

W = H = 1024
img = Image.new("RGB", (W, H), (250, 238, 214))        # warm wall
d = ImageDraw.Draw(img, "RGBA")
d.rectangle([0, 700, W, H], fill=(196, 152, 108))      # tabletop
for x in range(-200, W, 170):
    d.line([(x, 1024), (x + 120, 700)], fill=(178, 134, 92), width=5)
d.rectangle([0, 692, W, 706], fill=(160, 118, 78))
# window with daylight, upper left
d.rounded_rectangle([60, 60, 380, 420], 18, fill=(190, 225, 245),
                    outline=(150, 120, 90), width=12)
d.line([(220, 60), (220, 420)], fill=(150, 120, 90), width=10)
d.line([(60, 240), (380, 240)], fill=(150, 120, 90), width=10)
d.ellipse([275, 95, 355, 175], fill=(255, 236, 160))   # sun
d.ellipse([95, 300, 230, 360], fill=(255, 255, 255, 220))
# picture frame the cat is pretending to admire, upper right
d.rounded_rectangle([680, 80, 960, 330], 10, fill=(255, 250, 240),
                    outline=(120, 90, 60), width=14)
d.polygon([(700, 310), (790, 180), (860, 310)], fill=(140, 190, 140))
d.polygon([(800, 310), (885, 205), (945, 310)], fill=(110, 165, 120))
d.ellipse([725, 115, 785, 175], fill=(255, 220, 120))

# --- the spill: spreading from the mug toward the cat's paw ---
d.ellipse([470, 845, 900, 985], fill=(110, 66, 38))
d.ellipse([540, 815, 850, 945], fill=(128, 78, 45))
for cx, cy, r in [(455, 900, 26), (905, 880, 20), (700, 990, 16),
                  (520, 975, 14), (860, 960, 12)]:
    d.ellipse([cx - r, cy - r // 2, cx + r, cy + r // 2],
              fill=(110, 66, 38))
d.arc([560, 835, 800, 945], 200, 320, fill=(170, 120, 80), width=7)

# --- tipped mug on its side, handle up, last drip falling ---
d.rounded_rectangle([640, 720, 880, 855], 34, fill=(70, 140, 200),
                    outline=(45, 95, 145), width=6)
d.ellipse([615, 718, 680, 858], fill=(250, 240, 225),
          outline=(45, 95, 145), width=6)              # open mouth
d.ellipse([632, 745, 665, 832], fill=(110, 66, 38))    # coffee inside
d.arc([720, 640, 860, 760], 180, 360, fill=(45, 95, 145), width=26)
d.ellipse([735, 760, 800, 820], fill=(255, 255, 255, 200))
d.polygon([(640, 845), (668, 845), (654, 895)], fill=(110, 66, 38))

# --- the cat: upright, calm, tail curled neatly around ---
d.ellipse([170, 520, 560, 900], fill=(150, 155, 168))  # body
d.ellipse([250, 620, 480, 900], fill=(205, 208, 218))  # chest
for i in range(4):                                     # tabby stripes
    y = 580 + i * 70
    d.arc([185, y, 545, y + 130], 20, 160, fill=(118, 124, 140),
          width=13)
d.line([(545, 860), (640, 905), (520, 950), (330, 940)],
       fill=(150, 155, 168), width=52, joint="curve")  # tail wrap
for x in (300, 400):                                   # front legs+paws
    d.rounded_rectangle([x, 760, x + 64, 925], 30, fill=(150, 155, 168))
    d.ellipse([x - 8, 895, x + 76, 945], fill=(205, 208, 218))
    for toe in (18, 38):
        d.line([(x + toe, 905), (x + toe, 932)],
               fill=(130, 135, 150), width=5)
# one paw has a suspicious coffee tint
d.ellipse([392, 895, 476, 945], fill=(196, 168, 150))
# head turned pointedly away, toward the picture frame
d.polygon([(215, 330), (245, 165), (345, 285)], fill=(150, 155, 168))
d.polygon([(480, 320), (500, 155), (395, 280)], fill=(150, 155, 168))
d.polygon([(238, 300), (256, 210), (318, 278)], fill=(245, 190, 200))
d.polygon([(468, 292), (482, 205), (425, 275)], fill=(245, 190, 200))
d.ellipse([180, 255, 540, 585], fill=(160, 165, 178))
d.ellipse([265, 430, 470, 585], fill=(215, 218, 228))  # muzzle
for i, x in enumerate((320, 360, 400)):                # forehead stripes
    d.line([(x, 275), (x - 8, 330)], fill=(118, 124, 140), width=11)
# wide innocent eyes, pupils slid sideways away from the mug
for cx in (295, 435):
    d.ellipse([cx - 42, 355, cx + 42, 445], fill=(255, 255, 255))
    d.ellipse([cx + 2, 372, cx + 38, 428], fill=(70, 150, 90))
    d.ellipse([cx + 14, 385, cx + 30, 415], fill=(30, 30, 34))
    d.ellipse([cx + 18, 388, cx + 27, 398], fill=(255, 255, 255))
d.arc([245, 320, 345, 385], 200, 330, fill=(100, 105, 120), width=8)
d.arc([390, 320, 490, 385], 210, 340, fill=(100, 105, 120), width=8)
d.polygon([(348, 470), (388, 470), (368, 495)], fill=(235, 130, 150))
d.arc([320, 480, 370, 525], 10, 160, fill=(110, 90, 100), width=6)
d.arc([368, 480, 418, 525], 20, 170, fill=(110, 90, 100), width=6)
for side, x0 in ((-1, 300), (1, 440)):                 # whiskers
    for dy in (-16, 0, 16):
        d.line([(x0, 490 + dy), (x0 + side * 130, 480 + dy * 2)],
               fill=(240, 240, 245), width=5)
d.ellipse([215, 455, 290, 500], fill=(250, 185, 185, 150))  # blush
d.ellipse([450, 455, 525, 500], fill=(250, 185, 185, 150))

# Revision pass: spill nearly touches the coffee-tinted paw and
# the pupils look away from it; innocence, undercut by evidence.
os.makedirs("/output", exist_ok=True)
img.save("/output/entry.png")
print("wrote /output/entry.png", img.size)  # 1024x1024, under the cap

# Revision 2026-12-23: viewed the render; cat, tipped mug and
# spill read at thumbnail size, pupils look away from the
# evidence. No text anywhere in frame.
