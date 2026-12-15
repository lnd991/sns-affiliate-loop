"""Build a vertical (1080x1920) Short version of the SSD checklist video.

Reuses already-synthesized narration segments from the 80s character video:
seg1 (intro), seg2 (terminal), seg3 (capacity), seg5 (after purchase),
seg7 (close), seg8-pr (PR). Total ~60s.
"""

import json
import shutil
import sys
import wave
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(HERE))

import build_character_one as bc  # noqa: E402
import build_pr_one as bp  # noqa: E402

SLUG = "external-ssd-short"
SRC = ROOT / "projects" / "blog-videos" / "external-ssd-checklist" / "assets"
ARTICLE_URL = "https://lnd991.github.io/sns-affiliate-loop/2026/12/11/external-ssd-checklist/"
ACCENT = "#22D3EE"
BG = "#0F172A"
FG = "#F8FAFC"
GAP = 0.5
TAIL = 1.2

# (source wav, scene fields, presenter label or None, background file)
ITEMS = [
    (
        "seg1.wav",
        {"type": "hero_title", "text": "外付けSSD導入前確認", "subtitle": "接続端子と保存範囲の6項目チェック"},
        "こんにちは！6項目を60秒で",
        "bg/ssd-scene1.jpg",
    ),
    (
        "seg2.wav",
        {"type": "callout", "callout_type": "info", "title": "接続する端子", "text": "機器の端子の種類と位置が分かるか確認する"},
        "まずは端子が合うか確認",
        "bg/ssd-scene2.jpg",
    ),
    (
        "seg3.wav",
        {"type": "callout", "callout_type": "tip", "title": "保存データと容量", "text": "データの範囲と大きさ、不足しない容量か案内で確認"},
        "容量は案内で確認します",
        "bg/ssd-scene3.jpg",
    ),
    (
        "seg5.wav",
        {"type": "callout", "callout_type": "info", "title": "導入後の確認", "text": "使えるか・データが入るかを確認する"},
        "導入後の確認も忘れずに",
        "bg/ssd-scene5.jpg",
    ),
    (
        "seg7.wav",
        {"type": "text_card", "text": "買う前に6項目を確認"},
        "まとめ：購入前に確認を",
        "bg/ssd-scene7.jpg",
    ),
    (
        "seg8-pr.wav",
        {
            "type": "pr_endcard",
            "title": "ブログ記事で詳しく解説",
            "subtitle": "外付けSSD導入前確認の6項目と、記事で紹介しているおすすめSSDをまとめています",
            "url": ARTICLE_URL,
            "qrImage": "qr/ssd-article.png",
            "disclosure": "※この動画にはアフィリエイト広告を含みます。商品リンクは記事と概要欄に掲載しています。",
        },
        None,
        "bg/ssd-scene28.jpg",
    ),
]


def duration_of(path: Path) -> float:
    with wave.open(str(path), "rb") as w:
        return w.getnframes() / w.getframerate()


def main() -> None:
    proj = ROOT / "projects" / "blog-videos" / SLUG
    assets = proj / "assets"
    assets.mkdir(parents=True, exist_ok=True)

    durations = [round(duration_of(SRC / name), 3) for name, _, _, _ in ITEMS]
    starts, t = [], 0.0
    for d in durations:
        starts.append(round(t, 3))
        t = round(t + d + GAP, 3)
    total = round(starts[-1] + durations[-1] + TAIL, 3)
    print("durations:", durations)
    print("starts:", starts, "total:", total)

    narration = assets / "narration-short.wav"
    bp.concat_wavs([SRC / name for name, _, _, _ in ITEMS], narration)
    shutil.copy2(narration, ROOT / "remotion-composer" / "public" / f"{SLUG}-narration.wav")

    envelope = bc.compute_envelope(narration, total)
    cuts, overlays = [], []
    for i, (_name, scene, label, bgfile) in enumerate(ITEMS):
        cut = {
            "id": f"{SLUG}-{i + 1}",
            "source": "",
            "in_seconds": starts[i],
            "out_seconds": starts[i + 1] if i + 1 < len(starts) else total,
            "backgroundColor": BG,
            "backgroundImage": bgfile,
            "backgroundOverlay": 0.32 if i == 0 else 0.4,
        }
        cut.update(scene)
        if scene["type"] in ("callout", "stat_card", "pr_endcard"):
            cut.setdefault("accentColor", ACCENT)
        if scene["type"] in ("callout", "text_card", "pr_endcard"):
            cut.setdefault("color", FG)
        cuts.append(cut)
        if label:
            overlays.append(
                {
                    "type": "presenter",
                    "in_seconds": round(starts[i] + 0.3, 3),
                    "out_seconds": round(starts[i + 1], 3) if i + 1 < len(starts) else total,
                    "text": label,
                    "accentColor": ACCENT,
                    "position": "bottom-left",
                    "envelope": envelope,
                    "startFrame": round((starts[i] + 0.3) * 30),
                    "scale": 1.05 if scene["type"] in ("hero_title", "text_card") else 0.95,
                }
            )

    props = {
        "theme": "flat-motion-graphics",
        "cuts": cuts,
        "overlays": overlays,
        "captions": [],
        "audio": {"narration": {"src": f"{SLUG}-narration.wav", "volume": 1.0}},
    }
    props_path = ROOT / "remotion-composer" / "public" / "demo-props" / f"{SLUG}.json"
    props_path.write_text(json.dumps(props, ensure_ascii=False, indent=2), encoding="utf-8")
    meta = {"slug": SLUG, "durations": durations, "starts": starts, "total": total, "article_url": ARTICLE_URL}
    (proj / "meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8")
    print("props:", props_path)
    print(f"total={total}s scenes={len(cuts)}")


if __name__ == "__main__":
    main()
