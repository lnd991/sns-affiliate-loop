import json
import subprocess
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[2]
BASE = ROOT / "projects" / "blog-videos"
RENDERS = ROOT / "projects" / "demos" / "renders"
SLUGS = ["external-ssd-checklist", "home-wifi-security", "earphone-checklist"]

for slug in SLUGS:
    video = RENDERS / f"{slug}.mp4"
    meta = json.loads((BASE / slug / "meta.json").read_text(encoding="utf-8"))
    frames_dir = BASE / slug / "frames"
    frames_dir.mkdir(parents=True, exist_ok=True)
    times = [3.0, meta["starts"][1] + 3.0, meta["starts"][3] + 3.0, meta["total"] - 3.0]
    paths = []
    for i, t in enumerate(times, start=1):
        p = frames_dir / f"f{i}.png"
        subprocess.run(
            ["ffmpeg", "-y", "-v", "error", "-ss", str(t), "-i", str(video), "-frames:v", "1", str(p)],
            check=True,
        )
        paths.append(p)
    sheet = Image.new("RGB", (1280, 720), "black")
    for i, p in enumerate(paths):
        im = Image.open(p).resize((640, 360))
        sheet.paste(im, ((i % 2) * 640, (i // 2) * 360))
    sheet_path = BASE / slug / "contact-sheet.png"
    sheet.save(sheet_path)
    print(slug, sheet_path)
