#!/usr/bin/env python3
"""Build the BetterPipe launcher icons from assets/betterpipe-logo-source.jpg.

Run from the project root: python3 scripts/make_icons.py
"""
from PIL import Image, ImageDraw
from collections import deque
import os

SRC = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                   "assets", "betterpipe-logo-source.jpg")
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RES = os.path.join(ROOT, "app", "src", "main", "res")
BG = (191, 227, 240)          # @color/ic_launcher_background
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
SCREEN = (145, 226, 255)
RED = (255, 0, 0)

src = Image.open(SRC).convert("RGB")
W, H = src.size
sp = src.load()


def classify(c):
    return min((WHITE, BLACK, SCREEN, RED),
               key=lambda p: (c[0] - p[0]) ** 2 + (c[1] - p[1]) ** 2 + (c[2] - p[2]) ** 2)


# flat colours only: kills the JPEG noise so the edges stay sharp when scaled
flat = Image.new("RGB", (W, H))
fp = flat.load()
for y in range(H):
    for x in range(W):
        fp[x, y] = classify(sp[x, y])

xs, ys = [], []
for y in range(H):
    for x in range(W):
        if fp[x, y] != WHITE:
            xs.append(x)
            ys.append(y)
phone = flat.crop((min(xs), min(ys), max(xs) + 1, max(ys) + 1))
pw, ph = phone.size
side = max(pw, ph)

# pad to a square; the padding is transparent, and so is the white paper around the phone
square = Image.new("RGBA", (side, side), (0, 0, 0, 0))
square.paste(phone, ((side - pw) // 2, (side - ph) // 2))

q = deque()
seen = set()
for y in range(side):
    for x in (0, side - 1):
        q.append((x, y))
for x in range(side):
    for y in (0, side - 1):
        q.append((x, y))
sq = square.load()
while q:
    x, y = q.popleft()
    if (x, y) in seen or not (0 <= x < side and 0 <= y < side):
        continue
    seen.add((x, y))
    if sq[x, y][3] == 0:
        for nx, ny in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
            q.append((nx, ny))
        continue
    if sq[x, y][:3] == WHITE:
        sq[x, y] = (0, 0, 0, 0)          # outside paper, not the little home button
        for nx, ny in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
            q.append((nx, ny))


def scaled(frac, size, silhouette=False):
    """The phone at `frac` of a `size` square, on a transparent canvas."""
    target = max(1, int(round(size * frac)))
    img = square.copy()
    if silhouette:
        mp = img.load()
        for y in range(img.height):
            for x in range(img.width):
                r, g, b, a = mp[x, y]
                if a and (r, g, b) in (BLACK, RED):
                    mp[x, y] = (255, 255, 255, 255)
                else:
                    mp[x, y] = (0, 0, 0, 0)   # paper, and the blue screen, cut out
    img = img.resize((target, target), Image.LANCZOS if target < side else Image.NEAREST)
    canvas = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    canvas.alpha_composite(img, ((size - target) // 2, (size - target) // 2))
    return canvas


def legacy(size):
    ss = 4
    big = Image.new("RGBA", (size * ss, size * ss), (0, 0, 0, 0))
    d = ImageDraw.Draw(big)
    d.rounded_rectangle((0, 0, size * ss - 1, size * ss - 1),
                        radius=int(size * ss * 0.2), fill=BG + (255,))
    out = big.resize((size, size), Image.LANCZOS)
    out.alpha_composite(scaled(0.76, size))
    return out


sizes = {"mdpi": 48, "hdpi": 72, "xhdpi": 96, "xxhdpi": 144, "xxxhdpi": 192}
for dpi, px in sizes.items():
    legacy(px).save(f"{RES}/mipmap-{dpi}/ic_launcher.png")
    scaled(0.60, px * 108 // 48).save(f"{RES}/mipmap-{dpi}/ic_launcher_foreground.png")
    scaled(0.60, px * 108 // 48, silhouette=True).save(
        f"{RES}/mipmap-{dpi}/ic_launcher_monochrome.png")

banner = Image.new("RGBA", (320, 180), BG + (255,))
banner.alpha_composite(scaled(0.80, 160), (80, 10))
banner.save(f"{RES}/mipmap-xhdpi/tv_banner.png")

legacy(512).save(os.path.join(ROOT, "assets", "betterpipe-icon.png"))

print("icons written from phone", phone.size, "on a", square.size, "square")
