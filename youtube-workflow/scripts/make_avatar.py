from PIL import Image, ImageDraw, ImageFont
from pathlib import Path

S = 800
bg_path = Path(r"R:\Temp\opencode\OpenMontage\remotion-composer\public\bg\light-sky.jpg")
bg = Image.open(bg_path).convert("RGB")
scale = max(S / bg.width, S / bg.height)
bg = bg.resize((round(bg.width * scale), round(bg.height * scale)), Image.LANCZOS)
x0 = (bg.width - S) // 2
y0 = (bg.height - S) // 2
canvas = bg.crop((x0, y0, x0 + S, y0 + S)).convert("RGBA")
draw = ImageDraw.Draw(canvas, "RGBA")

fonts = Path(r"R:\Temp\opencode\OpenMontage\remotion-composer\src\fonts")
t1 = ImageFont.truetype(str(fonts / "ZenMaruGothic-Black.ttf"), 92)
t2 = ImageFont.truetype(str(fonts / "MPLUSRounded1c-Bold.ttf"), 52)

# White circular badge (avatars render circular)
cx, cy, r = S // 2, S // 2, 300
draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 255, 255, 242), outline=(2, 132, 199, 255), width=10)

title = "Loop Blog"
tw = draw.textlength(title, font=t1)
draw.text(((S - tw) / 2, cy - 118), title, font=t1, fill=(31, 41, 55, 255))
draw.rounded_rectangle([cx - 110, cy + 8, cx + 110, cy + 22], radius=7, fill=(2, 132, 199, 255))
sub = "在宅ワーク"
sw = draw.textlength(sub, font=t2)
draw.text(((S - sw) / 2, cy + 44), sub, font=t2, fill=(2, 132, 199, 255))

out = Path(r"C:\Users\chi\Downloads\blog-videos\channel-avatar.png")
canvas.convert("RGB").save(out)
print("saved", out, canvas.size)
