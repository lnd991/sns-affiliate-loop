import subprocess
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[2]
video = ROOT / "projects" / "demos" / "renders" / "external-ssd-longform.mp4"
frames = ROOT / "projects" / "blog-videos" / "external-ssd-longform" / "frames"
frames.mkdir(parents=True, exist_ok=True)
paths = []
for i, t in enumerate([4, 51, 92, 278], start=1):
    p = frames / f"L{i}.png"
    subprocess.run(
        ["ffmpeg", "-y", "-v", "error", "-ss", str(t), "-i", str(video), "-frames:v", "1", str(p)],
        check=True,
    )
    paths.append(p)
sheet = Image.new("RGB", (1280, 720), "black")
for i, p in enumerate(paths):
    sheet.paste(Image.open(p).resize((640, 360)), ((i % 2) * 640, (i // 2) * 360))
out = frames / "contact-sheet.png"
sheet.save(out)
print(out)
