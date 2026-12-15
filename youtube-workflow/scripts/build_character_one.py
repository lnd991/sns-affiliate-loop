"""Build ONE upgraded video: external-ssd-checklist with presenter mascot
overlay + per-scene generated background images. Reuses the already
synthesized narration/timings from make_videos.py (no re-synthesis)."""

import json
import math
import random
import shutil
import wave
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

ROOT = Path(__file__).resolve().parents[2]
BASE = ROOT / "projects" / "blog-videos" / "external-ssd-checklist"
PUBLIC = ROOT / "remotion-composer" / "public"
BG_DIR = PUBLIC / "bg"
BG_DIR.mkdir(parents=True, exist_ok=True)
SLUG = "external-ssd-character"
ACCENT = "#22D3EE"
BG = "#0F172A"
FG = "#F8FAFC"

PALETTES = [
    ((11, 16, 38), (19, 78, 94)),     # navy -> teal
    ((16, 27, 60), (30, 58, 138)),    # deep blue
    ((36, 16, 64), (76, 29, 149)),    # violet
    ((15, 46, 46), (17, 94, 89)),     # deep teal-green
    ((42, 18, 0), (124, 45, 18)),     # burnt orange
    ((48, 16, 43), (131, 24, 67)),    # magenta-plum
    ((11, 16, 38), (21, 94, 117)),    # navy -> cyan
]

SCENES = [
    {"type": "hero_title", "text": "外付けSSD導入前確認", "subtitle": "接続端子と保存範囲の6項目チェック",
     "label": "こんにちは！SSDの6項目チェックです"},
    {"type": "callout", "callout_type": "info", "title": "接続する端子",
     "text": "機器の端子の種類と位置が分かるか確認する", "label": "まずは端子が合うか確認"},
    {"type": "callout", "callout_type": "tip", "title": "保存データと容量",
     "text": "データの範囲と大きさ、不足しない容量か案内で確認", "label": "容量は案内で確認します"},
    {"type": "comparison", "title": "確認するのは前と後で違う",
     "leftLabel": "購入前の確認", "leftValue": "端子・容量・置き場所・料金",
     "rightLabel": "購入後の確認", "rightValue": "使えるか・データが入るか",
     "label": "前と後で確認が違います"},
    {"type": "stat_card", "stat": "6項目",
     "subtitle": "端子／データ範囲／容量／置き場所／ケーブル／料金条件",
     "label": "全部で6項目あります"},
    {"type": "callout", "callout_type": "warning", "title": "合わないときは調整",
     "text": "容量不足なら保存範囲を見直し、置き場所が合わなければ保管方法を調整",
     "label": "合わなければ調整しましょう"},
    {"type": "text_card", "text": "買う前に6項目を確認", "label": "まとめ：購入前に確認を"},
]


def compute_envelope(wav_path: Path, total_seconds: float, fps: int = 30) -> list:
    """RMS loudness per video frame (0-1), smoothed, for pseudo lip-sync."""
    with wave.open(str(wav_path), "rb") as w:
        rate, n, ch, width = w.getframerate(), w.getnframes(), w.getnchannels(), w.getsampwidth()
        raw = w.readframes(n)
    samples = np.frombuffer(raw, dtype=np.int16).astype(np.float32) / 32768.0
    if ch > 1:
        samples = samples.reshape(-1, ch).mean(axis=1)
    win = max(1, rate // fps)
    n_frames = int(total_seconds * fps)
    env = np.zeros(n_frames, dtype=np.float32)
    for f in range(n_frames):
        seg = samples[f * win:(f + 1) * win]
        if len(seg):
            env[f] = float(np.sqrt(np.mean(seg ** 2)))
    p95 = float(np.percentile(env[env > 0], 95)) if (env > 0).any() else 1.0
    env = np.clip(env / max(p95, 1e-6), 0, 1)
    kernel = np.ones(5, dtype=np.float32) / 5.0
    env = np.convolve(np.pad(env, 2, mode="edge"), kernel, mode="valid")
    return [round(float(v), 3) for v in env]


def make_background(idx: int, c1, c2) -> Path:
    w, h = 480, 270
    xs = np.linspace(0, 1, w)[None, :]
    ys = np.linspace(0, 1, h)[:, None]
    t = (xs + ys) / 2.0
    arr = np.zeros((h, w, 3), dtype=np.uint8)
    for ch in range(3):
        arr[:, :, ch] = (c1[ch] * (1 - t) + c2[ch] * t).astype(np.uint8)
    img = Image.fromarray(arr).resize((1920, 1080), Image.BICUBIC).convert("RGBA")

    rng = random.Random(idx * 77 + 5)
    overlay = Image.new("RGBA", img.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(overlay)
    for _ in range(16):
        cx, cy = rng.uniform(0, 1920), rng.uniform(0, 1080)
        r = rng.uniform(90, 380)
        col = (rng.randint(120, 255), rng.randint(140, 255), 255, rng.randint(18, 46))
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=col)
    # bottom waves
    for layer, (alpha, wl, ybase) in enumerate([(46, 620.0, 880), (30, 430.0, 950)]):
        pts = [(x, ybase + math.sin(x / wl * 6.28 + idx + layer * 2) * 46) for x in range(0, 1921, 40)]
        pts += [(1920, 1080), (0, 1080)]
        d.polygon(pts, fill=(255, 255, 255, alpha) if layer == 0 else (0, 0, 0, alpha + 14))
    # dot grid
    off = (idx * 13) % 48
    for gx in range(40 + off, 1920, 96):
        for gy in range(40 + off, 1080, 96):
            d.ellipse([gx - 4, gy - 4, gx + 4, gy + 4], fill=(255, 255, 255, 34))
    overlay = overlay.filter(ImageFilter.GaussianBlur(6))
    out = Image.alpha_composite(img, overlay).convert("RGB")
    path = BG_DIR / f"ssd-scene{idx + 1}.jpg"
    out.save(path, quality=82)
    return path


def main() -> None:
    meta = json.loads((BASE / "meta.json").read_text(encoding="utf-8"))
    starts, total = meta["starts"], meta["total"]
    envelope = compute_envelope(BASE / "assets" / "narration-ja.wav", total + 0.8)
    print(f"envelope frames={len(envelope)} max={max(envelope):.2f}")

    cuts, overlays = [], []
    for i, scene in enumerate(SCENES):
        make_background(i, *PALETTES[i])
        cut = {
            "id": f"ssd-char-{i + 1}",
            "source": "",
            "in_seconds": starts[i],
            "out_seconds": starts[i + 1] if i + 1 < len(starts) else total + 0.8,
            "backgroundColor": BG,
            "backgroundImage": f"bg/ssd-scene{i + 1}.jpg",
            "backgroundOverlay": 0.32 if i == 0 else 0.4,
        }
        for k, v in scene.items():
            if k != "label":
                cut[k] = v
        if scene["type"] in ("callout", "comparison", "stat_card"):
            cut.setdefault("accentColor", ACCENT)
        if scene["type"] in ("callout", "comparison", "text_card"):
            cut.setdefault("color", FG)
        cuts.append(cut)

        if i == 3:
            continue  # comparison scene: keep the wide card unobscured
        overlays.append({
            "type": "presenter",
            "in_seconds": round(starts[i] + 0.3, 3),
            "out_seconds": round(starts[i + 1], 3) if i + 1 < len(starts) else total + 0.8,
            "text": scene["label"],
            "accentColor": ACCENT,
            "position": "bottom-left",
            "envelope": envelope,
            "startFrame": round((starts[i] + 0.3) * 30),
            "scale": 1.38 if scene["type"] in ("hero_title", "stat_card", "text_card") else 1.18,
        })

    props = {
        "theme": "flat-motion-graphics",
        "cuts": cuts,
        "overlays": overlays,
        "captions": [],
        "audio": {"narration": {"src": f"{SLUG}-narration.wav", "volume": 1.0}},
    }
    shutil.copy2(BASE / "assets" / "narration-ja.wav", PUBLIC / f"{SLUG}-narration.wav")
    path = PUBLIC / "demo-props" / f"{SLUG}.json"
    path.write_text(json.dumps(props, ensure_ascii=False, indent=2), encoding="utf-8")
    print("props:", path)
    print("total planned:", total + 0.8)


if __name__ == "__main__":
    main()
