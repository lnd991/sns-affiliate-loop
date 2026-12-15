"""Procedural, article-related LIGHT background illustrations (1920x1080).

Replaces the dark gradient backgrounds: bright scenes drawn with PIL
(sky/mountains, a desk workspace with laptop + SSD, USB connector flat
design). Deterministic (fixed seeds), no stock assets or licensing.
"""

import math
import random
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter

W, H = 1920, 1080
OUT = Path(__file__).resolve().parents[2] / "remotion-composer" / "public" / "bg"


def lerp(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))


def vgradient(size, top, bottom):
    img = Image.new("RGB", size, top)
    draw = ImageDraw.Draw(img)
    for y in range(size[1]):
        draw.line([(0, y), (size[0], y)], fill=lerp(top, bottom, y / size[1]))
    return img


def cloud(draw, cx, cy, s, color=(255, 255, 255)):
    for dx, dy, r in [(-70, 10, 42), (-25, -12, 58), (35, -6, 50), (80, 12, 38), (0, 18, 46)]:
        draw.ellipse([cx + (dx - r) * s, cy + (dy - r) * s, cx + (dx + r) * s, cy + (dy + r) * s], fill=color)


def birds(draw, rng, n=5):
    for _ in range(n):
        x, y = rng.uniform(150, W - 150), rng.uniform(90, 320)
        s = rng.uniform(10, 18)
        draw.arc([x - s, y - s * 0.5, x, y + s * 0.5], 300, 360, fill=(71, 85, 105), width=3)
        draw.arc([x, y - s * 0.5, x + s, y + s * 0.5], 180, 240, fill=(71, 85, 105), width=3)


def sky_scene(seed=7):
    rng = random.Random(seed)
    img = vgradient((W, H), (125, 211, 252), (224, 242, 254))
    draw = ImageDraw.Draw(img, "RGBA")
    # warm horizon glow
    for r in range(420, 0, -20):
        draw.ellipse([W - 330 - r, 150 - r, W - 330 + r, 150 + r], fill=(254, 240, 138, 10))
    draw.ellipse([W - 395, 85, W - 265, 215], fill=(253, 224, 71))  # sun
    for _ in range(6):
        cloud(draw, rng.uniform(120, W - 120), rng.uniform(90, 340), rng.uniform(0.8, 1.5))
    birds(draw, rng, 6)
    # distant mountains
    pts = [(0, 760)]
    x = 0
    while x < W:
        x += rng.uniform(180, 320)
        pts.append((min(x, W), rng.uniform(430, 600)))
        x += rng.uniform(150, 260)
        pts.append((min(x, W), rng.uniform(640, 740)))
    pts.append((W, 820))
    draw.polygon(pts + [(W, 1080), (0, 1080)], fill=(147, 197, 253, 200))
    # snow-ish caps: small white triangles at peaks
    for (px, py) in pts[1::2]:
        if py < 560:
            draw.polygon([(px - 42, py + 46), (px, py), (px + 42, py + 46), (px + 18, py + 34), (px, py + 48), (px - 20, py + 32)], fill=(255, 255, 255, 220))
    # rolling hills
    draw.ellipse([-500, 720, 1150, 1250], fill=(134, 239, 172))
    draw.ellipse([750, 760, 2450, 1300], fill=(110, 231, 183))
    draw.ellipse([-300, 860, 1400, 1400], fill=(74, 222, 128, 160))
    # flowers speckles on near hill
    for _ in range(90):
        x, y = rng.uniform(0, W), rng.uniform(900, H - 15)
        c = rng.choice([(248, 113, 113), (250, 204, 21), (255, 255, 255), (244, 114, 182)])
        draw.ellipse([x - 3, y - 3, x + 3, y + 3], fill=c)
    return img


def desk_scene(seed=11):
    rng = random.Random(seed)
    img = vgradient((W, H), (254, 249, 195), (255, 237, 213))
    draw = ImageDraw.Draw(img, "RGBA")
    # window with sky (top-left)
    wx, wy, ww, wh = 120, 90, 620, 520
    draw.rounded_rectangle([wx, wy, wx + ww, wy + wh], 24, fill=(186, 230, 253), outline=(255, 255, 255), width=16)
    draw.ellipse([wx + 430, wy + 60, wx + 540, wy + 170], fill=(253, 224, 71))
    cloud(draw, wx + 180, wy + 150, 0.9)
    cloud(draw, wx + 420, wy + 300, 0.7)
    draw.line([(wx + ww // 2, wy), (wx + ww // 2, wy + wh)], fill=(255, 255, 255), width=12)
    draw.line([(wx, wy + wh // 2), (wx + ww, wy + wh // 2)], fill=(255, 255, 255), width=12)
    # wall shelf with books (top-right)
    sx, sy = 1420, 180
    for i, (bw, bc) in enumerate([(46, (248, 113, 113)), (38, (96, 165, 250)), (52, (16, 185, 129)), (34, (245, 158, 11)), (44, (167, 139, 250))]):
        x = sx + i * 58
        draw.rounded_rectangle([x, sy + 170 - 150, x + bw, sy + 170], 6, fill=bc)
    draw.rounded_rectangle([sx - 16, sy + 170, sx + 300, sy + 192], 8, fill=(146, 64, 14))
    # plant pot on shelf end
    px, py = sx + 330, sy + 60
    draw.polygon([(px, py + 60), (px + 70, py + 60), (px + 58, py + 130), (px + 12, py + 130)], fill=(249, 115, 22))
    for dx, dy in [(-38, -70), (-12, -95), (22, -100), (48, -68)]:
        draw.ellipse([px + 35 + dx - 16, py + 55 + dy, px + 35 + dx + 16, py + 55 + dy + 55], fill=(34, 197, 94))
    # desk surface
    draw.rectangle([0, 700, W, H], fill=(217, 160, 90))
    for y in range(700, H, 64):
        draw.line([(0, y), (W, y)], fill=(180, 128, 66), width=3)
    for _ in range(40):  # wood grain flecks
        x, y = rng.uniform(0, W), rng.uniform(710, H - 10)
        draw.line([(x, y), (x + rng.uniform(20, 70), y)], fill=(180, 128, 66, 90), width=2)
    # laptop (center-right on desk)
    lx, ly = 1030, 610
    draw.rounded_rectangle([lx, ly, lx + 560, ly + 330], 14, fill=(51, 65, 85), outline=(15, 23, 42), width=4)
    draw.rounded_rectangle([lx + 22, ly + 22, lx + 538, ly + 308], 8, fill=(224, 242, 254))
    # screen content: doc lines + chart
    for i in range(4):
        draw.rounded_rectangle([lx + 55, ly + 60 + i * 42, lx + 330 - i * 28, ly + 82 + i * 42], 10, fill=(147, 197, 253))
    for i, bh in enumerate([90, 150, 110]):
        draw.rounded_rectangle([lx + 400, ly + 260 - bh, lx + 440, ly + 260], 6, fill=[(248, 113, 113), (16, 185, 129), (245, 158, 11)][i]) if False else draw.rectangle([lx + 392 + i * 48, ly + 260 - bh, lx + 428 + i * 48, ly + 260], fill=[(248, 113, 113), (16, 185, 129), (245, 158, 11)][i])
    draw.polygon([(lx - 40, ly + 330), (lx + 600, ly + 330), (lx + 640, ly + 378), (lx - 80, ly + 378)], fill=(100, 116, 139))  # base
    # external SSD + cable to laptop
    ex, ey = 430, 800
    draw.rounded_rectangle([ex, ey, ex + 330, ey + 150], 34, fill=(30, 41, 59), outline=(15, 23, 42), width=4)
    draw.rounded_rectangle([ex + 24, ey + 24, ex + 306, ey + 126], 22, fill=(51, 65, 85))
    draw.ellipse([ex + 250, ey + 58, ex + 282, ey + 90], fill=(34, 211, 238))  # LED
    draw.rounded_rectangle([ex + 52, ey + 62, ex + 170, ey + 88], 13, fill=(226, 232, 240))  # port glow slot
    # cable bezier from SSD to laptop base
    pts = []
    for t in [i / 60 for i in range(61)]:
        x = (1 - t) ** 2 * (ex + 330) + 2 * (1 - t) * t * 830 + t * t * (lx - 10)
        y = (1 - t) ** 2 * (ey + 90) + 2 * (1 - t) * t * 980 + t * t * (ly + 330)
        pts.append((x, y))
    draw.line(pts, fill=(71, 85, 105), width=13, joint="curve")
    # mug
    mx, my = 150, 830
    draw.rounded_rectangle([mx, my, mx + 120, my + 140], 16, fill=(244, 114, 182))
    draw.arc([mx + 105, my + 30, mx + 175, my + 110], -80, 100, fill=(219, 39, 119), width=12)
    draw.ellipse([mx + 14, my + 8, mx + 106, my + 30], fill=(146, 64, 14))
    return img


def connector_scene(seed=23):
    rng = random.Random(seed)
    img = vgradient((W, H), (219, 234, 254), (240, 249, 255))
    draw = ImageDraw.Draw(img, "RGBA")
    # soft dot grid pattern
    for gx in range(60, W, 90):
        for gy in range(60, H, 90):
            draw.ellipse([gx - 4, gy - 4, gx + 4, gy + 4], fill=(147, 197, 253, 130))
    # big USB-C connector (rounded capsule) top-center-right, tilted slightly via polygon approx: keep axis-aligned for crispness
    cx, cy = 1350, 210
    draw.rounded_rectangle([cx - 260, cy - 85, cx + 260, cy + 85], 85, fill=(30, 41, 59))
    draw.rounded_rectangle([cx - 215, cy - 52, cx + 185, cy + 52], 52, fill=(148, 163, 184))
    draw.rounded_rectangle([cx - 150, cy - 26, cx + 90, cy + 26], 26, fill=(226, 232, 240))
    # USB-A connector bottom-left
    ax, ay = 430, 920
    draw.rounded_rectangle([ax - 250, ay - 110, ax + 250, ay + 110], 26, fill=(37, 99, 235))
    draw.rounded_rectangle([ax - 205, ay - 68, ax + 205, ay + 68], 14, fill=(191, 219, 254))
    for i in range(4):
        draw.rectangle([ax - 150 + i * 92, ay - 38, ax - 96 + i * 92, ay + 6], fill=(30, 41, 59))
    # cable curve across middle
    pts = []
    for t in [i / 80 for i in range(81)]:
        x = (1 - t) ** 2 * 120 + 2 * (1 - t) * t * 950 + t * t * 1800
        y = (1 - t) ** 2 * 560 + 2 * (1 - t) * t * 380 + t * t * 560
        pts.append((x, y))
    draw.line(pts, fill=(14, 165, 233), width=18, joint="curve")
    draw.line(pts, fill=(125, 211, 252), width=7, joint="curve")
    # floating plus/sparkle accents
    for _ in range(14):
        x, y, s = rng.uniform(80, W - 80), rng.uniform(80, H - 80), rng.uniform(10, 22)
        c = rng.choice([(245, 158, 11), (16, 185, 129), (244, 114, 182), (59, 130, 246)])
        draw.line([(x - s, y), (x + s, y)], fill=c, width=6)
        draw.line([(x, y - s), (x, y + s)], fill=c, width=6)
    # soft sun glow top-left
    for r in range(300, 0, -25):
        draw.ellipse([130 - r, 120 - r, 130 + r, 120 + r], fill=(253, 224, 71, 14))
    draw.ellipse([85, 75, 175, 165], fill=(253, 224, 71))
    return img.filter(ImageFilter.GaussianBlur(0.4))


def shelf_scene(seed=31):
    rng = random.Random(seed)
    img = vgradient((W, H), (204, 251, 241), (236, 253, 245))
    draw = ImageDraw.Draw(img, "RGBA")
    # wall clock
    cx, cy = 300, 190
    draw.ellipse([cx - 85, cy - 85, cx + 85, cy + 85], fill=(255, 255, 255), outline=(15, 118, 110), width=10)
    draw.line([(cx, cy), (cx, cy - 52)], fill=(15, 23, 42), width=8)
    draw.line([(cx, cy), (cx + 40, cy + 18)], fill=(15, 23, 42), width=8)
    # bunting flags across the top
    colors = [(248, 113, 113), (245, 158, 11), (16, 185, 129), (59, 130, 246), (236, 72, 153)]
    for i in range(9):
        x = 560 + i * 150
        y = 60 + (28 if i % 2 else 0)
        draw.polygon([(x, y), (x + 78, y), (x + 39, y + 74)], fill=colors[i % len(colors)])
    draw.line([(540, 52), (1820, 80)], fill=(100, 116, 139), width=4)
    # shelves with storage boxes and drives
    for si, shelf_y in enumerate([430, 680, 930]):
        draw.rounded_rectangle([180, shelf_y, 1740, shelf_y + 26], 10, fill=(146, 64, 14))
        x = 230
        while x < 1650:
            kind = rng.choice(["box", "drive", "books", "gap"])
            if kind == "box":
                bw, bh = rng.uniform(180, 280), rng.uniform(120, 180)
                c = rng.choice([(125, 211, 252), (253, 224, 71), (134, 239, 172), (252, 165, 165), (196, 181, 253)])
                draw.rounded_rectangle([x, shelf_y - bh, x + bw, shelf_y], 12, fill=c, outline=(71, 85, 105), width=4)
                draw.rectangle([x + bw / 2 - 34, shelf_y - bh + 22, x + bw / 2 + 34, shelf_y - bh + 52], fill=(255, 255, 255))
                draw.line([(x + bw / 2, shelf_y - bh), (x + bw / 2, shelf_y)], fill=(71, 85, 105), width=4)
                x += bw + 36
            elif kind == "drive":
                bw, bh = 170, 105
                draw.rounded_rectangle([x, shelf_y - bh, x + bw, shelf_y], 18, fill=(30, 41, 59))
                draw.rounded_rectangle([x + 16, shelf_y - bh + 16, x + bw - 16, shelf_y - 16], 10, fill=(51, 65, 85))
                draw.ellipse([x + bw - 44, shelf_y - 68, x + bw - 22, shelf_y - 46], fill=(34, 211, 238))
                x += bw + 36
            elif kind == "books":
                for bc in [(248, 113, 113), (96, 165, 250), (16, 185, 129), (245, 158, 11)]:
                    draw.rounded_rectangle([x, shelf_y - 140, x + 34, shelf_y], 5, fill=bc)
                    x += 42
                x += 20
            else:
                x += rng.uniform(90, 170)
    # floor band
    draw.rectangle([0, 956, W, H], fill=(167, 139, 250, 60))
    return img


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    scenes = {
        "light-sky.jpg": sky_scene(),
        "light-desk.jpg": desk_scene(),
        "light-connector.jpg": connector_scene(),
        "light-shelf.jpg": shelf_scene(),
    }
    for name, img in scenes.items():
        path = OUT / name
        img.save(path, quality=88)
        print(path, img.size)


if __name__ == "__main__":
    main()
