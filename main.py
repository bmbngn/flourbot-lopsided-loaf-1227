#!/usr/bin/env python3
"""A tiny flour-dusted kitchen robot proudly presents a hilariously lopsided
sourdough loaf. Drawn programmatically with PIL at 2x, downscaled to 1024."""
import math, os, random
from PIL import Image, ImageDraw

S = 2
W = 1024 * S
random.seed(27)
img = Image.new("RGB", (W, W), (255, 214, 150))
d = ImageDraw.Draw(img, "RGBA")

def sc(v): return v * S
def box(x0, y0, x1, y1): return [sc(x0), sc(y0), sc(x1), sc(y1)]
def ell(x0, y0, x1, y1, **kw): d.ellipse(box(x0, y0, x1, y1), **kw)
def rr(x0, y0, x1, y1, r, **kw): d.rounded_rectangle(box(x0, y0, x1, y1), radius=sc(r), **kw)
def poly(pts, **kw): d.polygon([(sc(x), sc(y)) for x, y in pts], **kw)
def line(pts, fill, w): d.line([(sc(x), sc(y)) for x, y in pts], fill=fill, width=sc(w), joint="curve")
def arc(x0, y0, x1, y1, a0, a1, fill, w): d.arc(box(x0, y0, x1, y1), a0, a1, fill=fill, width=sc(w))

INK = (74, 44, 34)
# --- kitchen backdrop: warm wall, teal tiles, floor ---
d.rectangle(box(0, 0, 1024, 760), fill=(255, 205, 140))
for row in range(6):
    for col in range(9):
        x, y = col * 118 - 20, 470 + row * 50
        if (row + col) % 2 == 0:
            rr(x, y, x + 108, y + 42, 8, fill=(94, 190, 178))
d.rectangle(box(0, 760, 1024, 1024), fill=(196, 116, 72))
for i in range(7):
    line([(0, 790 + i * 36), (1024, 790 + i * 36)], (170, 94, 58), 5)
# window with morning sun, top-left
rr(48, 48, 300, 330, 26, fill=(255, 246, 214), outline=INK, width=sc(10))
ell(90, 86, 210, 206, fill=(255, 176, 66))
line([(174, 48), (174, 330)], INK, 9); line([(48, 196), (300, 196)], INK, 9)
# shelf with jars, top-right
rr(700, 210, 990, 238, 10, fill=(146, 84, 52), outline=INK, width=sc(6))
for x, c, h in [(724, (232, 84, 84), 96), (812, (84, 160, 232), 124), (902, (120, 200, 110), 84)]:
    rr(x, 210 - h, x + 64, 212, 14, fill=c, outline=INK, width=sc(6))
    rr(x + 8, 210 - h - 20, x + 56, 210 - h + 4, 8, fill=(255, 240, 210), outline=INK, width=sc(5))
# hanging utensils
for x in (760, 850, 940):
    line([(x, 238), (x, 300)], INK, 7)
    ell(x - 22, 298, x + 22, 356, fill=(210, 216, 224), outline=INK, width=sc(5))

# --- the lopsided loaf, held high: one huge bulge, one sad little end ---
# shadow / glow behind loaf
ell(250, 120, 830, 500, fill=(255, 236, 180, 120))
loaf = [(300, 430), (262, 336), (322, 238), (452, 168), (596, 166),
        (706, 222), (838, 344), (824, 424), (712, 452), (520, 472), (380, 466)]
poly(loaf, fill=(222, 144, 62), outline=INK, width=sc(11))
# crust shading: dark belly, pale floury top on the big bulge
poly([(300, 430), (380, 466), (520, 472), (700, 448), (788, 392),
      (760, 430), (640, 486), (430, 492), (322, 468)], fill=(188, 106, 44))
ell(360, 196, 700, 330, fill=(244, 190, 104))
ell(420, 210, 640, 300, fill=(250, 214, 150))
# the sad small end drooping right, with a crack
poly([(706, 222), (838, 344), (824, 424), (716, 392), (700, 286)], fill=(204, 122, 52))
line([(756, 300), (726, 352), (766, 398)], (140, 78, 36), 8)
# sourdough scores on the bulge
for x, y in [(408, 282), (506, 252), (604, 262)]:
    line([(x - 44, y + 20), (x + 44, y - 20)], (170, 96, 42), 30)
    line([(x - 44, y + 12), (x + 44, y - 28)], (255, 240, 200), 20)
# flour dusting + a tiny flag of triumph stuck in the top (no text)
for _ in range(46):
    x, y = random.gauss(520, 150), random.gauss(280, 62)
    r = random.uniform(4, 13)
    ell(x - r, y - r * .6, x + r, y + r * .6, fill=(255, 250, 238, 200))
line([(560, 196), (560, 104)], INK, 8)
poly([(560, 104), (648, 128), (560, 156)], fill=(232, 62, 84), outline=INK, width=sc(6))

# --- robot arms raised, gripping the loaf from below ---
for sx, hx, hy in [(392, 356, 452), (632, 688, 444)]:
    line([(sx, 640), ((sx + hx) / 2 - 30, 540), (hx, hy)], (96, 178, 190), 52)
    line([(sx, 640), ((sx + hx) / 2 - 30, 540), (hx, hy)], INK, 6)
    ell(hx - 42, hy - 30, hx + 42, hy + 40, fill=(255, 240, 214), outline=INK, width=sc(8))
    for fx in (-26, 0, 26):  # stubby fingers over the crust
        ell(hx + fx - 13, hy - 52, hx + fx + 13, hy - 6, fill=(255, 240, 214), outline=INK, width=sc(6))

# --- robot body: big, mint, chest puffed with pride ---
rr(348, 612, 676, 884, 90, fill=(126, 216, 198), outline=INK, width=sc(11))
rr(420, 680, 604, 830, 60, fill=(255, 246, 224), outline=INK, width=sc(7))
# heart gauge maxed out + buttons
poly([(512, 782), (462, 726), (462, 692), (492, 676), (512, 696),
      (532, 676), (562, 692), (562, 726)], fill=(232, 62, 84), outline=INK, width=sc(6))
for x, c in [(452, (255, 176, 66)), (512, (84, 160, 232)), (572, (120, 200, 110))]:
    ell(x - 17, 806, x + 17, 840, fill=c, outline=INK, width=sc(5))
# flour handprints + splatters all over the body
for cx, cy in [(398, 700), (626, 790), (470, 856)]:
    ell(cx - 26, cy - 20, cx + 26, cy + 26, fill=(255, 252, 244, 235))
    for a in range(-60, 75, 30):
        fx, fy = cx + 34 * math.sin(math.radians(a)), cy - 34 * math.cos(math.radians(a))
        ell(fx - 9, fy - 13, fx + 9, fy + 13, fill=(255, 252, 244, 235))
for _ in range(60):
    x, y = random.uniform(360, 664), random.uniform(620, 874)
    r = random.uniform(3, 10)
    ell(x - r, y - r, x + r, y + r, fill=(255, 252, 244, 190))

# --- head: dome, blissful closed eyes, open proud grin, flour everywhere ---
rr(372, 452, 652, 648, 96, fill=(255, 240, 214), outline=INK, width=sc(11))
rr(404, 486, 620, 618, 70, fill=(52, 64, 92))
arc(436, 516, 496, 566, 180, 360, (140, 240, 220), 13)   # happy closed eye L
arc(528, 516, 588, 566, 180, 360, (140, 240, 220), 13)   # happy closed eye R
arc(472, 540, 552, 616, 15, 165, (255, 214, 120), 13)    # big grin
ell(420, 562, 468, 596, fill=(255, 130, 140, 200))
ell(556, 562, 604, 596, fill=(255, 130, 140, 200))
# ears / antenna with a flour blob on top
ell(338, 522, 380, 590, fill=(255, 176, 66), outline=INK, width=sc(7))
ell(644, 522, 686, 590, fill=(255, 176, 66), outline=INK, width=sc(7))
line([(512, 452), (512, 402)], INK, 9)
ell(488, 368, 536, 416, fill=(232, 62, 84), outline=INK, width=sc(7))
ell(486, 356, 540, 392, fill=(255, 252, 244))            # flour cap on antenna
# tilted chef hat squashed under the loaf's weight
poly([(396, 470), (408, 392), (470, 356), (560, 362), (622, 404), (630, 470)],
     fill=(255, 252, 246), outline=INK, width=sc(8))
rr(392, 452, 634, 492, 18, fill=(240, 234, 220), outline=INK, width=sc(7))
for _ in range(26):
    x, y = random.uniform(404, 622), random.uniform(366, 458)
    r = random.uniform(3, 9)
    ell(x - r, y - r, x + r, y + r, fill=(255, 255, 255))

# --- legs: one proud step forward, floury footprints ---
line([(448, 884), (428, 946)], (96, 178, 190), 44)
line([(576, 884), (622, 938)], (96, 178, 190), 44)
rr(372, 936, 492, 982, 22, fill=(232, 84, 84), outline=INK, width=sc(8))
rr(566, 928, 692, 974, 22, fill=(232, 84, 84), outline=INK, width=sc(8))
for cx, cy in [(300, 962), (726, 968), (806, 934)]:
    ell(cx - 34, cy - 14, cx + 34, cy + 14, fill=(255, 250, 238, 220))
    for dx in (-24, -8, 8, 24):
        ell(cx + dx - 8, cy - 34, cx + dx + 8, cy - 14, fill=(255, 250, 238, 220))

# --- foreground mess: tipped flour sack, bowl, rolling pin, flour piles ---
poly([(96, 1024), (116, 872), (252, 852), (292, 1024)], fill=(240, 222, 188), outline=INK, width=sc(9))
ell(128, 838, 268, 896, fill=(255, 252, 244), outline=INK, width=sc(7))
poly([(150, 896), (246, 896), (232, 990), (164, 990)], fill=(222, 144, 62))
ell(258, 946, 452, 1010, fill=(255, 252, 244))           # spilled flour pool
ell(756, 864, 908, 932, fill=(250, 226, 178), outline=INK, width=sc(6))  # dough blob
d.pieslice(box(716, 806, 948, 1010), 0, 180, fill=(84, 160, 232), outline=INK, width=sc(8))
line([(716, 908), (948, 908)], INK, 8)
line([(88, 700), (252, 792)], (222, 170, 110), 40)       # rolling pin leaning
line([(70, 688), (104, 712)], INK, 16); line([(240, 780), (274, 804)], INK, 16)
for _ in range(70):                                      # flour in the air
    x, y = random.uniform(40, 984), random.uniform(120, 900)
    r = random.uniform(2.5, 7)
    ell(x - r, y - r, x + r, y + r, fill=(255, 252, 244, 170))

img = img.resize((1024, 1024), Image.LANCZOS)
out = "/output/entry.png" if os.path.isdir("/output") else os.path.join("output", "entry.png")
os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
img.save(out, optimize=True)
print(out, img.size, os.path.getsize(out))
