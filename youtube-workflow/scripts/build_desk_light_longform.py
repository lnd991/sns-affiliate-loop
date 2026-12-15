"""Quality-template long-form builder (general-purpose).

Applies the §5.5b/§5.5c template to a blog article: expanded narration
(~4-5 min), clause captions, procedural bright BGM chosen per video,
category-representative mascot opening + roster rotation, light
article-related backgrounds, scene fades (built into Explainer).

Fill ARTICLE / ITEMS for the target article, set SLUG and CATEGORY.
"""

import json
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(HERE))

import build_character_one as bc  # noqa: E402,F401  (envelope helper)
import make_videos as mv  # noqa: E402
import variation as vr  # noqa: E402
from build_quality_sample import LIGHT_THEME, build_captions  # noqa: E402
from tools.audio.piper_tts import PiperTTS  # noqa: E402

SLUG = "desk-light-longform"
CATEGORY = "desk"
ARTICLE_URL = "https://lnd991.github.io/sns-affiliate-loop/2026/12/11/desk-light-checklist/"
ARTICLE_PATH = "C:/Users/chi/Downloads/loop/docs/_posts/2026-12-11-desk-light-checklist.md"
AFFILIATE_URL = "https://www.amazon.co.jp/dp/B0BQ71L6R9/?tag=loopbg-22"
HERO_TOPIC = "desk"
DARK_TEXT = "#1F2937"
LIGHT_ACCENT = vr.accent_for(SLUG)
VARIANT_SALT = 3  # edge-keita-brisk voice + news BGM (see variation.py)

# (scene fields, narration segment, presenter label or None to hide character)
ITEMS = [
    (
        {"type": "hero_title", "text": "デスクライトの導入前確認", "subtitle": "照らす範囲と置き場所の確認"},
        "デスクライトの導入前確認を詳しく解説します。照らす範囲、置き場所、調光の方法、色温度の切り替え、電源の取り方、料金条件を確認する手順を整理します。",
        "こんにちは！",
    ),
    (
        {"type": "text_card", "text": "どこまで照らすかで置き場所と選び方が変わる"},
        "デスクライトは、作業する手元と資料をどこまで照らすかで、置き場所と選び方が変わります。まずは照らしたい範囲を机の上で確かめ、ライト本体を置く位置に十分な余白があるかを見ておきます。",
        "照らす範囲を先に確かめます",
    ),
    (
        {"type": "callout", "callout_type": "info", "title": "照らす範囲をどう確かめる？", "text": "手元・資料・キーボードのどこまで照らしたいか、机の上で確かめたか"},
        "照らす範囲はどう確かめるでしょうか。手元、資料、キーボードのどこまで照らしたいかを、机の上で確かめます。",
        "机の上で範囲を確認します",
    ),
    (
        {"type": "callout", "callout_type": "info", "title": "置き場所の余白は足りる？", "text": "台座やクランプを置く余白があり、書類や飲み物を置く場所を妨げないか"},
        "置き場所の余白は足りるでしょうか。台座やクランプを置く余白があり、書類や飲み物を置く場所を妨げないかを確認します。",
        "余白があるか確認します",
    ),
    (
        {"type": "callout", "callout_type": "info", "title": "調光の方法は分かる？", "text": "明るさを段階的に変えられるか、操作方法が案内で分かるか"},
        "調光の方法は分かるでしょうか。明るさを段階的に変えられるか、操作方法が案内で分かるかを確認します。",
        "調光の方法を確認します",
    ),
    (
        {"type": "callout", "callout_type": "info", "title": "色温度は切り替えられる？", "text": "作業内容に合わせて色温度を切り替えられるか、切り替えの手順が案内にあるか"},
        "色温度は切り替えられるでしょうか。作業内容に合わせて色温度を切り替えられるか、切り替えの手順が案内にあるかを確認します。",
        "色温度の切り替えを確認します",
    ),
    (
        {"type": "callout", "callout_type": "info", "title": "電源の取り方は合う？", "text": "コンセントの位置、USB給電の可否、ケーブルの長さが利用環境に合うか"},
        "電源の取り方は環境に合うでしょうか。コンセントの位置、USB給電の可否、ケーブルの長さを確認します。",
        "電源まわりを確認します",
    ),
    (
        {"type": "callout", "callout_type": "warning", "title": "料金条件は分かる？", "text": "料金の表示方法と、送料を含めた実際の支払総額が分かるか"},
        "料金条件は分かるでしょうか。料金の表示方法と、送料を含めた実際の支払総額が分かるかを確認します。",
        "支払総額を確認します",
    ),
    (
        {"type": "comparison", "title": "導入前と導入後の確認", "leftLabel": "導入前", "leftValue": "机上で範囲と余白を確認する", "rightLabel": "導入後", "rightValue": "実際の作業で光の届きと操作を確認する"},
        "机の配置を決めたうえで、導入前に項目を順に確認します。設置したら、手元と資料に光が届いているかを実際の作業で確かめます。",
        None,
    ),
    (
        {"type": "callout", "callout_type": "info", "title": "導入後の確認をする", "text": "調光と色温度を切り替えて、操作がしやすい位置にライトがあるか見直す"},
        "設置したら、調光と色温度を切り替えて、それぞれの操作がしやすい位置にライトがあるかも見直します。",
        "操作しやすい位置か見直します",
    ),
    (
        {"type": "callout", "callout_type": "tip", "title": "ケーブルは先に整える", "text": "電源ケーブルが書類などに引っかかるようなら、取り回しを先に整えてから使う"},
        "電源ケーブルがペン立てや書類に引っかかるようなら、取り回しを先に整えてから使います。引っかかりを放置しないことが大切です。",
        "取り回しを先に整えます",
    ),
    (
        {"type": "stat_card", "stat": "6項目", "subtitle": "照らす範囲／置き場所／調光／色温度／電源／料金条件"},
        "まとめると導入前の確認項目は六つです。照らす範囲、置き場所、調光の方法、色温度の切り替え、電源の取り方、料金条件を確認し、設置後は実際の作業で光の届き方を確かめます。",
        "まとめは6項目です",
    ),
    (
        {"type": "callout", "callout_type": "tip", "title": "関連記事も参考に", "text": "モニターライトバーやブックライト、クリップライトの記事も紹介しています"},
        "ブログ記事では関連して、モニターライトバーの導入前確認や、ブックライト、クリップライトの記事も紹介しています。合わせてご覧ください。",
        "関連記事もご覧ください",
    ),
    (
        {"type": "callout", "callout_type": "info", "title": "記事で詳しく確認", "text": "導入前の確認表をまとめた記事も用意しています"},
        "ブログ記事では導入前の確認項目を表でまとめています。動画のあとに紹介するリンクから、ぜひ記事もご覧ください。",
        "記事もぜひご覧ください",
    ),
    (
        {"type": "pr_endcard", "title": "ブログ記事で詳しく解説", "subtitle": "デスクライト導入前の確認手順と、記事で紹介している商品をまとめています", "url": ARTICLE_URL, "qrImage": "qr/desk-light-article.png", "disclosure": "※この動画にはアフィリエイト広告を含みます。商品リンクは記事と概要欄に掲載しています。"},
        "最後に、広告のお知らせです。この動画の元になったブログ記事では、デスクライトの確認手順も紹介しています。画面のURLか、QRコードから記事をご覧ください。",
        None,
    ),
]


def main() -> None:
    proj = ROOT / "projects" / "blog-videos" / SLUG
    assets = proj / "assets"
    assets.mkdir(parents=True, exist_ok=True)

    voice = vr.voice_for(SLUG, VARIANT_SALT)
    print("voice:", voice)
    video = {
        "slug": SLUG,
        "segments": [seg for _, seg, _ in ITEMS],
        "backend": voice.get("backend", "piper"),
        "edge_voice": voice.get("voice"),
        "rate": voice.get("rate"),
        "speaker_id": voice.get("speaker_id") if voice.get("speaker_id") is not None else 0,
        "length_scale": voice.get("length_scale") or 0.88,
        "voice": voice,
    }
    # Reuse existing segment WAVs when present (same ITEMS and same voice)
    # to avoid re-synthesizing on template tweaks.
    existing_voice = None
    meta_path = proj / "meta.json"
    if meta_path.exists():
        try:
            existing_voice = json.loads(meta_path.read_text(encoding="utf-8")).get("voice")
        except Exception:
            existing_voice = None
    seg_paths = [assets / f"seg{i}.wav" for i in range(1, len(ITEMS) + 1)]
    if all(p.exists() for p in seg_paths) and (assets / "narration-ja.wav").exists() and existing_voice == voice:
        import wave as _wave

        durations = []
        for p in seg_paths:
            with _wave.open(str(p), "rb") as w:
                durations.append(round(w.getnframes() / w.getframerate(), 3))
        starts, t = [], 0.0
        for d in durations:
            starts.append(round(t, 3))
            t = round(t + d + mv.GAP, 3)
        timing = {"durations": durations, "starts": starts, "total": round(starts[-1] + durations[-1] + mv.TAIL, 3)}
        print("reusing existing narration segments")
    else:
        tool = PiperTTS()
        print("piper status:", tool.get_status())
        timing = mv.synthesize(tool, video, assets)
    starts, total = timing["starts"], timing["total"]
    print("timing:", timing)

    envelope = bc.compute_envelope(assets / "narration-ja.wav", total)
    # No burned captions over the PR end card: the disclosure text must
    # stay unobstructed for the whole PR scene.
    if ITEMS[-1][0]["type"] == "pr_endcard":
        captions = build_captions(video["segments"][:-1], starts[:-1], timing["durations"][:-1])
    else:
        captions = build_captions(video["segments"], starts, timing["durations"])
    print(f"captions: {len(captions)} clauses")

    variant = vr.video_variant(SLUG, VARIANT_SALT)
    cuts, overlays = [], []
    for i, (scene, _seg, label) in enumerate(ITEMS):
        cut = {
            "id": f"{SLUG}-{i + 1}",
            "source": "",
            "in_seconds": starts[i],
            "out_seconds": starts[i + 1] if i + 1 < len(starts) else total,
            "backgroundColor": "rgba(255, 255, 255, 0.94)",
            "backgroundImage": vr.background_for(SLUG, i, topic=HERO_TOPIC if i == 0 else None, salt=VARIANT_SALT),
            "backgroundOverlay": 0.10 if i == 0 else 0.12,
            "backgroundOverlayColor": "255, 255, 255",
        }
        cut.update(scene)
        if scene["type"] == "pr_endcard":
            # Calm, low-clutter backdrop so URL/QR/disclosure stay legible
            cut["backgroundImage"] = "bg/light-sky.jpg"
            cut["backgroundOverlay"] = 0.30
        if scene["type"] == "stat_card":
            # Stat subtitles are light-coloured; keep them on the calm
            # sky backdrop so busy desk/shelf art cannot swallow them.
            cut["backgroundImage"] = "bg/light-sky.jpg"
            cut["backgroundOverlay"] = 0.30
        if scene["type"] in ("callout", "comparison", "stat_card", "pr_endcard"):
            cut.setdefault("accentColor", LIGHT_ACCENT)
        if scene["type"] in ("callout", "comparison", "text_card", "pr_endcard", "hero_title"):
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
                    "scale": round((1.38 if scene["type"] in ("hero_title", "stat_card", "text_card") else 1.18) * (1 + ((variant["seed"] // 5) % 3 - 1) * 0.07), 3),
                }
            )

    shutil.copy2(assets / "narration-ja.wav", ROOT / "remotion-composer" / "public" / f"{SLUG}-narration.wav")
    props = {
        "themeConfig": LIGHT_THEME,
        "cuts": cuts,
        "overlays": overlays,
        "captions": captions,
        "captionStyle": vr.caption_style(SLUG, VARIANT_SALT),
        "captionProps": {"wordSeparator": ""},
        "audio": {
            "narration": {"src": f"{SLUG}-narration.wav", "volume": 1.0},
            "music": {
                "src": variant["music_track"],
                "volume": variant["music_volume"],
                "offsetSeconds": variant["music_offset_seconds"],
                "fadeInSeconds": 1.5,
                "fadeOutSeconds": 2.0,
                "loop": True,
            },
        },
    }
    props_path = ROOT / "remotion-composer" / "public" / "demo-props" / f"{SLUG}.json"
    props_path.write_text(json.dumps(props, ensure_ascii=False, indent=2), encoding="utf-8")

    meta = {
        "slug": SLUG,
        "category": CATEGORY,
        "article": ARTICLE_PATH,
        "article_url": ARTICLE_URL,
        "affiliate_url": AFFILIATE_URL,
        "segments": video["segments"],
        "voice": voice,
        "variation": vr.variation_record(SLUG, VARIANT_SALT, category=CATEGORY),
        **timing,
    }
    (proj / "meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8")
    print("props:", props_path)
    print(f"total={total}s ({total / 60:.2f} min), scenes={len(cuts)}, music={variant['music_track']}")
    print("characters:", [o.get("character") for o in overlays])


if __name__ == "__main__":
    main()
