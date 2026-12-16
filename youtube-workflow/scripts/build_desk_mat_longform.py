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

SLUG = "desk-mat-longform"
CATEGORY = "desk"
ARTICLE_URL = "https://lnd991.github.io/sns-affiliate-loop/2026/12/11/desk-mat-checklist/"
ARTICLE_PATH = "C:/Users/chi/Downloads/loop/docs/_posts/2026-12-11-desk-mat-checklist.md"
AFFILIATE_URL = "https://www.amazon.co.jp/dp/B0C16R4SGF/?tag=loopbg-22"
HERO_TOPIC = "desk"
DARK_TEXT = "#1F2937"
LIGHT_ACCENT = vr.accent_for(SLUG)
VARIANT_SALT = 0

# (scene fields, narration segment, presenter label or None to hide character)
ITEMS = [
    (
        {"type": "hero_title", "text": "デスクマットの導入前確認", "subtitle": "サイズと厚みの選び方"},
        "デスクマットの導入前確認を詳しく解説します。デスクの広さ、サイズ、厚み、表面の滑り、清掃方法、料金条件を確認する手順を整理します。",
        "こんにちは！",
    ),
    (
        {"type": "text_card", "text": "デスクの作業面を整える場合に検討することがある"},
        "デスクの作業面を整える場合、デスクマットの導入を検討することがあります。置く前に、デスクの広さとマットのサイズ、厚みの確認をしておくことが大切です。",
        "置く前に確認します",
    ),
    (
        {"type": "callout", "callout_type": "info", "title": "デスクの広さは足りる？", "text": "マットを置く範囲が、デスクの広さに収まるか"},
        "デスクの広さは足りるでしょうか。マットを置く範囲が、デスクの広さに収まるかを確認します。",
        "広さに収まるか見ます",
    ),
    (
        {"type": "callout", "callout_type": "info", "title": "サイズは決まっている？", "text": "必要なサイズが、置く範囲で決まっているか"},
        "サイズは決まっているでしょうか。必要なサイズが、置く範囲で決まっているかを確認します。",
        "必要なサイズを決めます",
    ),
    (
        {"type": "callout", "callout_type": "info", "title": "厚みは合っている？", "text": "作業に合う厚みを、案内の記載で確認したか"},
        "厚みは合っているでしょうか。作業に合う厚みを、案内の記載で確認したかを見ます。",
        "厚みを確認します",
    ),
    (
        {"type": "callout", "callout_type": "info", "title": "表面の滑りは合う？", "text": "マウスや手の動きに合う表面か、案内で確認したか"},
        "表面の滑りは合うでしょうか。マウスや手の動きに合う表面か、案内で確認したかを見ます。",
        "表面の滑りを確認します",
    ),
    (
        {"type": "callout", "callout_type": "info", "title": "清掃方法は続けられる？", "text": "日常の清掃方法が、業務の合間にできるか"},
        "清掃方法は続けられるでしょうか。日常の清掃方法が、業務の合間にできるかを確認します。",
        "清掃が合間にできるか見ます",
    ),
    (
        {"type": "callout", "callout_type": "warning", "title": "料金条件は分かる？", "text": "料金の表示方法と、実際の支払総額が分かるか"},
        "料金条件は分かるでしょうか。料金の表示方法と、実際の支払総額が分かるかを確認します。",
        "支払総額を確認します",
    ),
    (
        {"type": "comparison", "title": "導入前と導入後の確認", "leftLabel": "導入前", "leftValue": "机上で広さとサイズを確認する", "rightLabel": "導入後", "rightValue": "ずれないかと作業のしやすさを確認する"},
        "導入する前に、次の項目を確認します。導入したら、マットがずれないかと、作業のしやすさを確認します。",
        None,
    ),
    (
        {"type": "callout", "callout_type": "info", "title": "導入後の確認をする", "text": "マットがずれないかと、作業のしやすさを確認する"},
        "導入したら、マットがずれないかと、作業のしやすさを確認します。",
        "導入後に確認します",
    ),
    (
        {"type": "callout", "callout_type": "tip", "title": "合わない場合は見直す", "text": "サイズが合わない場合は置く範囲を見直し、清掃頻度が合わない場合は清掃方法を調整する"},
        "サイズが合わない場合は、置く範囲を見直します。清掃の頻度が業務に合わない場合は、清掃方法を調整します。",
        "合わないときは見直します",
    ),
    (
        {"type": "stat_card", "stat": "6項目", "subtitle": "デスクの広さ／サイズ／厚み／表面の滑り／清掃方法／料金条件"},
        "まとめると導入前の確認項目は六つです。デスクの広さ、サイズ、厚み、表面の滑り、清掃方法、料金条件を確認し、導入後はマットがずれないかと作業のしやすさを確認します。",
        "まとめは6項目です",
    ),
    (
        {"type": "callout", "callout_type": "tip", "title": "関連記事も参考に", "text": "卓上加湿器やノートPCスタンド、疲労軽減マットの記事も紹介しています"},
        "ブログ記事では関連して、卓上加湿器の導入前確認や、ノートPCスタンド、疲労軽減マットの記事も紹介しています。合わせてご覧ください。",
        "関連記事もご覧ください",
    ),
    (
        {"type": "callout", "callout_type": "info", "title": "記事で詳しく確認", "text": "導入前の確認表をまとめた記事も用意しています"},
        "ブログ記事では導入前の確認項目を表でまとめています。動画のあとに紹介するリンクから、ぜひ記事もご覧ください。",
        "記事もぜひご覧ください",
    ),
    (
        {"type": "pr_endcard", "title": "ブログ記事で詳しく解説", "subtitle": "デスクマット導入前の確認手順と、記事で紹介している商品をまとめています", "url": ARTICLE_URL, "qrImage": "qr/desk-mat-article.png", "disclosure": "※この動画にはアフィリエイト広告を含みます。商品リンクは記事と概要欄に掲載しています。"},
        "最後に、広告のお知らせです。この動画の元になったブログ記事では、デスクマットの選び方も紹介しています。画面のURLか、QRコードから記事をご覧ください。",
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
