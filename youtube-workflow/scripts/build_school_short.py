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

SLUG = "video-school-checklist-short"
LONG_SLUG = "video-school-checklist-longform"
CATEGORY = "learn"
ARTICLE_URL = "https://lnd991.github.io/sns-affiliate-loop/2026/12/09/iteration-069-video-school-checklist/"
DARK_TEXT = "#1F2937"
LIGHT_ACCENT = vr.accent_for(SLUG)
VARIANT_SALT = 4  # hero-tips-stat pattern + sunny BGM (see variation.py)
GAP = 0.5
TAIL = 1.2

# (longform seg index, scene fields, presenter label or None)
ITEMS = [
    (
        1,
        {"type": "hero_title", "text": "動画編集スクール申込み前確認", "subtitle": "表示・返品・解約・追加費用の5項目"},
        "申込み前の5項目です",
    ),
    (
        4,
        {"type": "callout", "callout_type": "info", "title": "項目1：法律で求められる表示", "text": "特定商取引法が定める表示事項を確認する"},
        "表示事項を確認します",
    ),
    (
        6,
        {"type": "callout", "callout_type": "warning", "title": "項目2：解約条件", "text": "途中解約の可否・違約金・返金の範囲・連絡方法を確認"},
        "解約条件を契約前に確認",
    ),
    (
        9,
        {"type": "callout", "callout_type": "info", "title": "項目3：教材とサポートの範囲", "text": "動画数・視聴期限・質問回数と期間・添削の有無を確認"},
        "サポート範囲を確認します",
    ),
    (
        11,
        {"type": "stat_card", "stat": "5項目", "subtitle": "表示／解約条件／教材・サポート／追加費用／実績の根拠"},
        "残り2項目も確認します",
    ),
    (
        21,
        {"type": "pr_endcard", "title": "ブログ記事で詳しく解説", "subtitle": "申込み前確認の5項目と、記事で紹介している講座をまとめています", "url": ARTICLE_URL, "qrImage": "qr/school-article.png", "disclosure": "※この動画にはアフィリエイト広告を含みます。商品リンクは記事と概要欄に掲載しています。"},
        None,
    ),
]

SEG_TEXTS = {
    1: "動画編集スクールを申し込む前に確認したい五つの項目を、詳しく解説します。申込ボタンを押す前に、表示と条件の確認を済ませましょう。",
    4: "一つ目の確認項目は、法律で求められている表示です。特定商取引法では、通信販売の広告に表示すべき事項が定められています。まず講座のページで探してみましょう。",
    6: "二つ目は返品・解約の条件です。役務の講座では返品ではなく解約条件が問題になります。途中解約の可否、違約金、返金の範囲、解約の連絡方法を契約前に確認します。",
    9: "三つ目は教材とサポートの範囲です。動画の本数、視聴期限、質問対応の回数と期間、添削の有無を確認します。",
    11: "ここまでの確認項目は、表示、解約条件、教材とサポートの範囲です。残りの二つ、追加費用と実績表示の見方も見ていきましょう。",
    21: "最後に、広告のお知らせです。この動画の元になったブログ記事では、おすすめの動画編集講座も紹介しています。画面のURLか、QRコードから記事をご覧ください。",
}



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

    variant = vr.video_variant(SLUG, VARIANT_SALT)
    cuts, overlays = [], []
    for i, (_idx, scene, label) in enumerate(ITEMS):
        cut = {
            "id": f"{SLUG}-{i + 1}",
            "source": "",
            "in_seconds": starts[i],
            "out_seconds": starts[i + 1] if i + 1 < len(starts) else total,
            "backgroundColor": "rgba(255, 255, 255, 0.94)",
            "backgroundImage": vr.background_for(SLUG, i, topic="sky" if i == 0 else None, salt=VARIANT_SALT),
            "backgroundOverlay": 0.10 if i == 0 else 0.12,
            "backgroundOverlayColor": "255, 255, 255",
        }
        cut.update(scene)
        if scene["type"] == "pr_endcard":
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
    meta = {
        "slug": SLUG,
        "category": CATEGORY,
        "article_url": ARTICLE_URL,
        "source_longform": LONG_SLUG,
        "seg_indices": [idx for idx, _, _ in ITEMS],
        "durations": durations,
        "starts": starts,
        "total": total,
        "variation": vr.variation_record(SLUG, VARIANT_SALT, category=CATEGORY),
    }
    (proj / "meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8")
    print("props:", props_path)
    print(f"total={total}s scenes={len(cuts)} music={variant['music_track']}")
    print("characters:", [o.get("character") for o in overlays])


if __name__ == "__main__":
    main()
