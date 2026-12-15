"""Character catalog preview: one 2s scene per mascot variant.

Renders the full PresenterMascot roster (9 characters) so new designs
can be visually checked before use in productions.
"""

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import variation as vr  # noqa: E402
from build_quality_sample import LIGHT_THEME  # noqa: E402

LABELS = {
    "robot": "ロボット「技術担当」",
    "cat": "猫「癒し担当」",
    "fox": "キツネ「工夫担当」",
    "penguin": "ペンギン「外出担当」",
    "dog": "犬「ガード担当」",
    "rabbit": "ウサギ「整理担当」",
    "bear": "クマ「力持ち担当」",
    "owl": "フクロウ「見守り担当」",
    "human": "人間「ガジェット担当」",
    "ai": "AI「AI活用担当」",
    "panda": "パンダ「癒し担当」",
    "turtle": "カメ「コツコツ担当」",
    "pigeon": "ハト「お届け担当」",
}
SCENE_SECONDS = 2.0


def main() -> None:
    cuts, overlays = [], []
    for i, (name, accent) in enumerate(vr.CHARACTERS):
        start = i * SCENE_SECONDS
        cuts.append(
            {
                "id": f"catalog-{i + 1}",
                "source": "",
                "in_seconds": start,
                "out_seconds": start + SCENE_SECONDS,
                "type": "text_card",
                "text": LABELS[name],
                "color": "#1F2937",
                "backgroundColor": "rgba(255,255,255,0.94)",
                "backgroundImage": vr.BACKGROUND_POOL[i % len(vr.BACKGROUND_POOL)],
                "backgroundOverlay": 0.12,
                "backgroundOverlayColor": "255,255,255",
            }
        )
        overlays.append(
            {
                "type": "presenter",
                "in_seconds": start + 0.2,
                "out_seconds": start + SCENE_SECONDS,
                "text": LABELS[name],
                "accentColor": accent,
                "character": name,
                "position": "bottom-left" if i % 2 == 0 else "bottom-right",
                "startFrame": round((start + 0.2) * 30),
                "scale": 1.18,
            }
        )
    props = {
        "themeConfig": LIGHT_THEME,
        "cuts": cuts,
        "overlays": overlays,
        "captions": [],
        "audio": {"music": {"src": "bgm-bright.wav", "volume": 0.18, "fadeInSeconds": 0.5, "fadeOutSeconds": 1.0, "loop": True}},
    }
    path = ROOT / "remotion-composer" / "public" / "demo-props" / "character-catalog.json"
    path.write_text(json.dumps(props, ensure_ascii=False, indent=2), encoding="utf-8")
    print("props:", path)


if __name__ == "__main__":
    main()
