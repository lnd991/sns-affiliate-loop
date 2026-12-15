import subprocess
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[2]
video = ROOT / "projects" / "demos" / "renders" / "external-ssd-short.mp4"
frames = ROOT / "projects" / "blog-videos" / "external-ssd-short" / "frames"
frames.mkdir(parents=True, exist_ok=True)
paths = []
for i, t in enumerate([4, 15, 33, 52], start=1):
    p = frames / f"S{i}.png"
    subprocess.run(
        ["ffmpeg", "-y", "-v", "error", "-ss", str(t), "-i", str(video), "-frames:v", "1", str(p)],
        check=True,
    )
    paths.append(p)
sheet = Image.new("RGB", (720, 1280), "black")
for i, p in enumerate(paths):
    sheet.paste(Image.open(p).resize((360, 640)), ((i % 2) * 360, (i // 2) * 640))
out = frames / "contact-sheet.png"
sheet.save(out)
print(out)
