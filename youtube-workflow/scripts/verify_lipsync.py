import json
import subprocess
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[2]
props = json.loads(
    (ROOT / "remotion-composer/public/demo-props/external-ssd-character.json").read_text(encoding="utf-8")
)
presenter = next(o for o in props["overlays"] if o["type"] == "presenter")
env = presenter["envelope"]

# In the hero segment (frames 30-300): pick loudest and quietest frames.
seg = env[30:310]
loud_idx = 30 + seg.index(max(seg))
quiet_idx = 30 + seg.index(min(seg))
print(f"loud: frame={loud_idx} t={loud_idx / 30:.2f}s env={env[loud_idx]:.2f}")
print(f"quiet: frame={quiet_idx} t={quiet_idx / 30:.2f}s env={env[quiet_idx]:.2f}")

video = ROOT / "projects/demos/renders/external-ssd-character.mp4"
outdir = ROOT / "projects/blog-videos/external-ssd-character/frames"
outdir.mkdir(parents=True, exist_ok=True)
crops = []
for name, idx in [("loud", loud_idx), ("quiet", quiet_idx)]:
    p = outdir / f"sync-{name}.png"
    subprocess.run(
        ["ffmpeg", "-y", "-v", "error", "-ss", str(idx / 30), "-i", str(video), "-frames:v", "1", str(p)],
        check=True,
    )
    im = Image.open(p).crop((0, 380, 620, 1080))  # mascot area, bottom-left
    crops.append(im.resize((465, 525)))
    print(name, p)

sheet = Image.new("RGB", (930, 525), "black")
sheet.paste(crops[0], (0, 0))
sheet.paste(crops[1], (465, 0))
sheet_path = outdir / "lipsync-check.png"
sheet.save(sheet_path)
print(sheet_path)
