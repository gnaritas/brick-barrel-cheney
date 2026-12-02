#!/usr/bin/env python3
"""make_og.py — og.png 1200x630 for Brick & Barrel demo host (t_3b1d1445, 2026-12-02).
Lane painter pattern (ortaya/pho-mai-mai lineage): measured text lines end <= TEXT_RIGHT,
art geometry >= ART_LEFT, asserted before save."""
import os, sys
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "public", "og.png")
W, H = 1200, 630
TEXT_RIGHT = 742
ART_LEFT = 780
fails = []

BASE_HI = (46, 35, 29)    # warm ink, top
BASE_LO = (18, 13, 10)
CREAM = (244, 238, 225)
BRICK = (163, 64, 44)
BRICK_LIT = (192, 91, 63)
AMBER = (217, 155, 46)
AMBER_LIT = (239, 192, 106)
MUTED = (200, 184, 153)

def F(size, bold=False):
    for cand in (
        "/System/Library/Fonts/Supplemental/Impact.ttf" if bold else "/System/Library/Fonts/Supplemental/Avenir Next.ttc",
        "/System/Library/Fonts/Supplemental/Arial Black.ttf" if bold else "/System/Library/Fonts/Supplemental/Arial Bold.ttf",
    ):
        if os.path.exists(cand):
            try:
                return ImageFont.truetype(cand, size, index=0 if "Impact" in cand or "Arial" in cand else 0)
            except Exception:
                continue
    return ImageFont.load_default()

img = Image.new("RGB", (W, H))
d = ImageDraw.Draw(img)
for y in range(H):
    t = y / H
    r = int(BASE_HI[0] + (BASE_LO[0] - BASE_HI[0]) * t)
    g = int(BASE_HI[1] + (BASE_LO[1] - BASE_HI[1]) * t)
    b = int(BASE_HI[2] + (BASE_LO[2] - BASE_HI[2]) * t)
    d.line([(0, y), (W, y)], fill=(r, g, b))
# brick rule top, amber rule bottom
d.rectangle([0, 0, W, 10], fill=BRICK_LIT)
d.rectangle([0, H - 10, W, H], fill=AMBER)

# art: whiskey-barrel front + pint + football, right column
import math
cx, cy, R = 1000, 330, 168
d.ellipse([cx - R, cy - R, cx + R, cy + R], fill=BRICK, outline=(20, 15, 12), width=10)
for hy in (cy - 84, cy + 60):
    half = math.sqrt(max(R * R - (hy - cy) ** 2, 0))
    d.rectangle([cx - half, hy - 13, cx + half, hy + 13], fill=AMBER, outline=(20, 15, 12), width=3)
d.ellipse([cx - 52, cy - 52, cx + 52, cy + 52], fill=CREAM, outline=(20, 15, 12), width=6)
# staves
for a in range(0, 360, 30):
    x1 = cx + 58 * math.cos(math.radians(a)); y1 = cy + 58 * math.sin(math.radians(a))
    x2 = cx + (R - 12) * math.cos(math.radians(a)); y2 = cy + (R - 12) * math.sin(math.radians(a))
    d.line([(x1, y1), (x2, y2)], fill=(120, 44, 30), width=3)
if cx - R < ART_LEFT: fails.append("barrel crosses TEXT_RIGHT")
if cx + R > W - 20: fails.append("barrel clipped right")
if cy - R < 20: fails.append("barrel clipped top")
if cy + R > H - 20: fails.append("barrel clipped bottom")
# pint, right of barrel (overlaps corner)
px, py = 1128, 210
d.polygon([(px - 34, py), (px + 34, py), (px + 25, py + 210), (px - 25, py + 210)], fill=CREAM, outline=(20, 15, 12))
d.polygon([(px - 29, py + 62), (px + 29, py + 62), (px + 22, py + 202), (px - 22, py + 202)], fill=AMBER)
d.ellipse([px - 40, py - 22, px + 40, py + 22], fill=CREAM, outline=(20, 15, 12), width=4)
if px + 40 > W - 14: fails.append("pint clipped right")
# football, lower-left of art column
fx, fy = 852, 512
d.ellipse([fx - 52, fy - 33, fx + 52, fy + 33], fill=CREAM, outline=(20, 15, 12), width=6)
d.line([(fx - 26, fy - 12), (fx + 26, fy - 12)], fill=BRICK, width=5)
d.line([(fx - 20, fy + 12), (fx + 20, fy + 12)], fill=BRICK, width=5)
d.line([(fx, fy - 22), (fx, fy + 22)], fill=BRICK, width=5)

# text column
x = 72
def line(y, font, text, col, max_right):
    bb = d.textbbox((x, y), text, font=font)
    if bb[2] > max_right: fails.append(f"line past TEXT_RIGHT: {text!r} ({bb[2]}px)")
    d.text((x, y), text, font=font, fill=col)
    return bb

line(58, F(24, True), "OPENING DECEMBER 2026 · DOWNTOWN CHENEY, KANSAS", AMBER_LIT, TEXT_RIGHT)
line(104, F(104, True), "BRICK & BARREL", CREAM, TEXT_RIGHT)
line(222, F(46, True), "SPORTS BAR & CRAFT KITCHEN", BRICK_LIT, TEXT_RIGHT)
line(312, F(27, True), "213 N Main St · Cheney, KS 67036", AMBER, TEXT_RIGHT)
line(470, F(23), "Whiskey-barrel tables · 75-inch screens · Kansas craft taps", MUTED, TEXT_RIGHT)
line(508, F(23), "bricknbarrel1898@gmail.com", MUTED, TEXT_RIGHT)

os.makedirs(os.path.dirname(OUT), exist_ok=True)
img.save(OUT, "PNG", optimize=True)
print("wrote", OUT, os.path.getsize(OUT), "B")
if fails:
    print("FAILS:"); [print(" -", f) for f in fails]; sys.exit(1)
print("paint asserts OK")
