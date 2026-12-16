"""Quality-template vertical Short builder.

Reuses narration segments from the long-form build of the same article
(seg indices below), vertical composition (ExplainerVertical),
category-representative mascot opening, clause captions raised above
the Shorts platform UI, and a per-slug BGM track.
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
import variation as vr  # noqa: E402
from build_quality_sample import LIGHT_THEME, build_captions  # noqa: E402

SLUG = "wireless-keyboard-short"
LONG_SLUG = "wireless-keyboard-longform"
CATEGORY = "device"
ARTICLE_URL = "https://lnd991.github.io/sns-affiliate-loop/2026/12/11/wireless-keyboard-checklist/"
DARK_TEXT = "#1F2937"
LIGHT_ACCENT = vr.accent_for(SLUG)
VARIANT_SALT = 3  # hero-tips-stat pattern (see variation.py)
GAP = 0.5
TAIL = 1.2

# (longform seg index, scene fields, presenter label or None)
ITEMS = [
    (
        1,
        {"type": "hero_title", "text": "ワイヤレスキーボードの導入前確認", "subtitle": "接続方法と置き場所の確認"},
        "こんにちは！",
    ),
    (
        3,
        {"type": "callout", "callout_type": "info", "title": "項目1：接続方法を確認する", "text": "接続する方法が、案内で分かるか"},
        "接続方法を確認します",
    ),
    (
        6,
        {"type": "callout", "callout_type": "info", "title": "項目4：電池の扱いを確認する", "text": "電池の取り扱い方が、案内で分かるか"},
        "電池の扱いを確認します",
    ),
    (
        8,
        {"type": "callout", "callout_type": "warning", "title": "項目6：料金条件を確認する", "text": "料金の表示方法と、実際の支払総額が分かるか"},
        "支払総額を確認します",
    ),
    (
        11,
        {"type": "stat_card", "stat": "6項目", "subtitle": "接続方法／置き場所／大きさ／電池の扱い／キーの配列／料金条件"},
        "まとめは6項目です",
    ),
    (
        14,
        {"type": "pr_endcard", "title": "ブログ記事で詳しく解説", "subtitle": "ワイヤレスキーボード導入前の確認手順と、記事で紹介している商品をまとめています", "url": ARTICLE_URL, "qrImage": "qr/wireless-keyboard-article.png", "disclosure": "※この動画にはアフィリエイト広告を含みます。商品リンクは記事と概要欄に掲載しています。"},
        None,
    ),
]

SEG_TEXTS = {
    1: "ワイヤレスキーボードの導入前確認を詳しく解説します。接続方法、置き場所、大きさ、電池の扱い、キーの配列、料金条件を確認する手順を整理します。",
    3: "項目1は接続方法です。接続する方法が、案内で分かるかを確認します。",
    6: "項目4は電池の扱いです。電池の取り扱い方が、案内で分かるかを確認します。",
    8: "項目6は料金条件です。料金の表示方法と、実際の支払総額が分かるかを確認します。",
    11: "まとめると導入前の確認項目は六つです。接続方法、置き場所、大きさ、電池の扱い、キーの配列、料金条件を確認し、導入後は機器に接続して入力できるかと置き場所に入るかを確認します。",
    14: "最後に、広告のお知らせです。この動画の元になったブログ記事では、ワイヤレスキーボードの確認手順も紹介しています。画面のURLか、QRコードから記事をご覧ください。",
}



def chunk_long_captions(captions: list[dict], max_chars: int = 16) -> list[dict]:
    """Split over-long clause captions so they fit vertical frames.

    CaptionOverlay renders each entry as one unbreakable word span, so a
    long clause overflows a 1080px-wide frame. Chunk at max_chars with
    character-proportional timings.
    """
    out = []
    for c in captions:
        w = c["word"]
        if len(w) <= max_chars:
            out.append(c)
            continue
        chunks = [w[i : i + max_chars] for i in range(0, len(w), max_chars)]
        cursor = c["startMs"]
        for j, ch in enumerate(chunks):
            dur = round((c["endMs"] - c["startMs"]) * len(ch) / len(w))
            end = c["endMs"] if j == len(chunks) - 1 else cursor + dur
            out.append({**c, "word": ch, "startMs": cursor, "endMs": end, "pageBreakAfter": True})
            cursor = end
    return out


def duration_of(path: Path) -> float:
    with wave.open(str(path), "rb") as w:
        return w.getnframes() / w.getframerate()


def main() -> None:
    src = ROOT / "projects" / "blog-videos" / LONG_SLUG / "assets"
    proj = ROOT / "projects" / "blog-videos" / SLUG
    assets = proj / "assets"
    assets.mkdir(parents=True, exist_ok=True)

    seg_paths = [src / f"seg{idx}.wav" for idx, _, _ in ITEMS]
    durations = [round(duration_of(p), 3) for p in seg_paths]
    starts, t = [], 0.0
    for d in durations:
        starts.append(round(t, 3))
        t = round(t + d + GAP, 3)
    total = round(starts[-1] + durations[-1] + TAIL, 3)
    print("durations:", durations, "starts:", starts, "total:", total)

    narration = assets / "narration-short.wav"
    bp.concat_wavs(seg_paths, narration)
    shutil.copy2(narration, ROOT / "remotion-composer" / "public" / f"{SLUG}-narration.wav")

    envelope = bc.compute_envelope(narration, total)
    # No burned captions over the PR end card (disclosure must stay clear).
    seg_texts = [SEG_TEXTS[idx] for idx, _, _ in ITEMS]
    if ITEMS[-1][1]["type"] == "pr_endcard":
        captions = build_captions(seg_texts[:-1], starts[:-1], durations[:-1])
    else:
        captions = build_captions(seg_texts, starts, durations)
    captions = chunk_long_captions(captions)

    variant = vr.video_variant(SLUG, VARIANT_SALT)
    cuts, overlays = [], []
    for i, (_idx, scene, label) in enumerate(ITEMS):
        cut = {
            "id": f"{SLUG}-{i + 1}",
            "source": "",
            "in_seconds": starts[i],
            "out_seconds": starts[i + 1] if i + 1 < len(starts) else total,
            "backgroundColor": "rgba(255, 255, 255, 0.94)",
            "backgroundImage": vr.background_for(SLUG, i, topic="desk" if i == 0 else None, salt=VARIANT_SALT),
            "backgroundOverlay": 0.10 if i == 0 else 0.12,
            "backgroundOverlayColor": "255, 255, 255",
        }
        cut.update(scene)
        if scene["type"] == "pr_endcard":
            cut["backgroundImage"] = "bg/light-sky.jpg"
            cut["backgroundOverlay"] = 0.30
        if scene["type"] == "stat_card":
            # Same legibility rule as the longform template: stat
            # subtitles stay on the calm sky backdrop.
            cut["backgroundImage"] = "bg/light-sky.jpg"
            cut["backgroundOverlay"] = 0.30
        if scene["type"] in ("callout", "stat_card", "pr_endcard"):
            cut.setdefault("accentColor", LIGHT_ACCENT)
        if scene["type"] in ("callout", "stat_card", "text_card", "pr_endcard", "hero_title"):
            cut.setdefault("color", DARK_TEXT)
        cuts.append(cut)

        if label:
            presenter = vr.presenter_for(SLUG, i, salt=VARIANT_SALT, category=CATEGORY)
            overlays.append(
                {
                    "type": "presenter",
                    "in_seconds": round(starts[i] + 0.3, 3),
                    "out_seconds": round(starts[i + 1], 3) if i + 1 < len(starts) else total,
                    "text": label,
                    "accentColor": presenter["accentColor"],
                    "character": presenter["character"],
                    "position": presenter["position"],
                    "envelope": envelope,
                    "startFrame": round((starts[i] + 0.3) * 30),
                    "scale": round((1.05 if scene["type"] in ("hero_title", "stat_card") else 0.95) * (1 + ((variant["seed"] // 5) % 3 - 1) * 0.07), 3),
                }
            )

    props = {
        "themeConfig": LIGHT_THEME,
        "cuts": cuts,
        "overlays": overlays,
        "captions": captions,
        # Vertical: keep burned captions clear of Shorts platform UI
        "captionStyle": vr.caption_style(SLUG, VARIANT_SALT, vertical=True),
        "captionProps": {"wordSeparator": ""},
        "audio": {
            "narration": {"src": f"{SLUG}-narration.wav", "volume": 1.0},
            "music": {
                "src": variant["music_track"],
                "volume": variant["music_volume"],
                "offsetSeconds": variant["music_offset_seconds"],
                "fadeInSeconds": 1.0,
                "fadeOutSeconds": 1.5,
                "loop": True,
            },
        },
    }
    props_path = ROOT / "remotion-composer" / "public" / "demo-props" / f"{SLUG}.json"
    props_path.write_text(json.dumps(props, ensure_ascii=False, indent=2), encoding="utf-8")
    # The Short shares the longform's voice (it reuses its segment WAVs).
    voice = None
    long_meta = ROOT / "projects" / "blog-videos" / LONG_SLUG / "meta.json"
    if long_meta.exists():
        try:
            voice = json.loads(long_meta.read_text(encoding="utf-8")).get("voice")
        except Exception:
            voice = None
    if not voice:
        voice = vr.voice_for(LONG_SLUG, 0)
    variation = vr.variation_record(SLUG, VARIANT_SALT, category=CATEGORY)
    variation["voice"] = voice
    meta = {
        "slug": SLUG,
        "category": CATEGORY,
        "article_url": ARTICLE_URL,
        "source_longform": LONG_SLUG,
        "voice": voice,
        "seg_indices": [idx for idx, _, _ in ITEMS],
        "durations": durations,
        "starts": starts,
        "total": total,
        "variation": variation,
    }
    (proj / "meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8")
    print("props:", props_path)
    print(f"total={total}s scenes={len(cuts)} music={variant['music_track']}")
    print("characters:", [o.get("character") for o in overlays])


if __name__ == "__main__":
    main()
