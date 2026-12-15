from PIL import Image, ImageDraw, ImageFont
from pathlib import Path

W, H = 2560, 1440
bg_path = Path(r"R:\Temp\opencode\OpenMontage\remotion-composer\public\bg\light-sky.jpg")
bg = Image.open(bg_path).convert("RGB")
# Cover-crop to 2560x1440
scale = max(W / bg.width, H / bg.height)
bg = bg.resize((round(bg.width * scale), round(bg.height * scale)), Image.LANCZOS)
x0 = (bg.width - W) // 2
y0 = (bg.height - H) // 2
canvas = bg.crop((x0, y0, x0 + W, y0 + H)).convert("RGBA")
draw = ImageDraw.Draw(canvas, "RGBA")

fonts = Path(r"R:\Temp\opencode\OpenMontage\remotion-composer\src\fonts")
title_font = ImageFont.truetype(str(fonts / "ZenMaruGothic-Black.ttf"), 118)
sub_font = ImageFont.truetype(str(fonts / "MPLUSRounded1c-Bold.ttf"), 46)

# Center panel inside YouTube's safe area (1235x338 centered)
px0, py0, px1, py1 = 590, 528, 1970, 912
draw.rounded_rectangle([px0, py0, px1, py1], radius=48, fill=(255, 255, 255, 218))
draw.rounded_rectangle([px0, py0, px1, py1], radius=48, outline=(2, 132, 199, 255), width=6)

title = "Loop Blog｜在宅ワーク"
tw = draw.textlength(title, font=title_font)
draw.text(((W - tw) / 2, 600), title, font=title_font, fill=(31, 41, 55, 255))

# Accent rule under title
draw.rounded_rectangle([W // 2 - 170, 762, W // 2 + 170, 776], radius=7, fill=(2, 132, 199, 255))

sub = "在宅ワーク・AI活用・業務効率化をブログ記事と連動して解説"
sw = draw.textlength(sub, font=sub_font)
draw.text(((W - sw) / 2, 800), sub, font=sub_font, fill=(75, 85, 99, 255))

out = Path(r"C:\Users\chi\Downloads\blog-videos\channel-banner.png")
canvas.convert("RGB").save(out, quality=92)
print("saved", out, canvas.size)
