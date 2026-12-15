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

SLUG = "proofreading-writing-longform"
CATEGORY = "business"
ARTICLE_URL = "https://lnd991.github.io/sns-affiliate-loop/2026/12/11/proofreading-writing-checklist/"
ARTICLE_PATH = "C:/Users/chi/Downloads/loop/docs/_posts/2026-12-11-proofreading-writing-checklist.md"
AFFILIATE_URL = "https://px.a8.net/svt/ejp?a8mat=4BIO5B+B2B0HE+3Q2O+HYFLU"
HERO_TOPIC = "desk"
DARK_TEXT = "#1F2937"
LIGHT_ACCENT = vr.accent_for(SLUG)
VARIANT_SALT = 3  # piper-male voice + sunny BGM (see variation.py)

# (scene fields, narration segment, presenter label or None to hide character)
ITEMS = [
    (
        {"type": "hero_title", "text": "文章の推敲と校正の手順", "subtitle": "仕事の文章を整える確認項目"},
        "文章の推敲と校正の手順を詳しく解説します。仕事の文章は、書き上げた後に推敲と校正を行うことで、誤りや読みにくさを防ぐことができます。",
        "こんにちは！",
    ),
    (
        {"type": "text_card", "text": "書き上げた後の見直しで誤りと読みにくさを防ぐ"},
        "仕事の文章は、書き上げた後に推敲と校正を行うことで、誤りや読みにくさを防ぐことができます。発信業務の文章でも、顧客への連絡でも、同じ確認の流れが使えます。",
        "見直しで誤りを防ぎます",
    ),
    (
        {"type": "callout", "callout_type": "info", "title": "なぜ分けて確認するのか？", "text": "内容の確認と文章の確認を分けて行う"},
        "なぜ分けて確認するのでしょうか。校正は、内容の確認と文章の確認を分けて行います。一緒に確認すると見落としやすいため、順番を分けます。",
        "分けて確認します",
    ),
    (
        {"type": "callout", "callout_type": "tip", "title": "まず事実関係を照らし合わせる", "text": "数値や条件などの事実関係を先に照らし合わせる"},
        "まず数値や条件などの事実関係を照らし合わせます。事実が固まってから、表記の確認に進みます。",
        "事実関係から確認します",
    ),
    (
        {"type": "callout", "callout_type": "info", "title": "誤字・脱字はどう見る？", "text": "同じ単語の繰り返し、変換ミス、抜けた文字がないか"},
        "誤字・脱字はどう見るでしょうか。同じ単語の繰り返し、変換ミス、抜けた文字がないかを確認します。",
        "繰り返しや抜けを見ます",
    ),
    (
        {"type": "callout", "callout_type": "tip", "title": "表記の統一と誤字の順番", "text": "次に表記統一と誤字を確認し、最後に通読する"},
        "次に表記統一と誤字を確認し、最後に通読して読みにくい箇所を直します。順番を決めておくと、確認がぶれません。",
        "順番に確認していきます",
    ),
    (
        {"type": "callout", "callout_type": "info", "title": "数値・日付はどう照合する？", "text": "数値、日付、金額が根拠資料と一致しているか"},
        "数値・日付はどう照合するでしょうか。数値、日付、金額が、根拠資料と一致しているかを確認します。",
        "根拠資料と一致するか見ます",
    ),
    (
        {"type": "callout", "callout_type": "warning", "title": "条件の表現は実際の内容か？", "text": "料金・期間・範囲などの条件が、実際の内容と食い違っていないか"},
        "条件の表現は実際の内容と合っているでしょうか。料金、期間、範囲などの条件が、実際の内容と食い違っていないかを見ます。",
        "条件表示を確認します",
    ),
    (
        {"type": "callout", "callout_type": "warning", "title": "断定の強さは根拠に見合うか？", "text": "根拠に対して表現が強すぎる断定や、効果の保証になっていないか"},
        "断定の強さは根拠に見合っているでしょうか。根拠に対して表現が強すぎる断定や、効果の保証になっていないかを確認します。",
        "断定の強さを見ます",
    ),
    (
        {"type": "callout", "callout_type": "tip", "title": "読みやすさはどうか？", "text": "見出しの順序、文の長さ、重複する説明が整理されているか"},
        "読みやすさも確認します。見出しの順序、文の長さ、重複する説明が整理されているかを見ます。",
        "読みやすさを確認します",
    ),
    (
        {"type": "comparison", "title": "まとめて確認と分けて確認", "leftLabel": "まとめて確認", "leftValue": "事実と文章が混ざって見落としやすい", "rightLabel": "分けて確認", "rightValue": "事実関係→表記統一と誤字→通読の順に行う"},
        "確認は、内容の確認と文章の確認を分けて行います。まず数値や条件などの事実関係を照らし合わせ、次に表記統一と誤字を確認し、最後に通読して読みにくい箇所を直します。",
        None,
    ),
    (
        {"type": "callout", "callout_type": "info", "title": "最後に通読して直す", "text": "通読して読みにくい箇所を直す"},
        "最後に通読して読みにくい箇所を直します。声に出して読むように確認すると、引っかかるところに気づきやすくなります。",
        "通読して直します",
    ),
    (
        {"type": "callout", "callout_type": "warning", "title": "顧客向け文章は伝わる順序か", "text": "顧客向けの文章は、相手に伝わる順序になっているか最後に確認する"},
        "顧客向けの文章は、相手に伝わる順序になっているかを最後に確認します。在宅ワークでの業務の進め方は、厚生労働省の資料も参考にしてください。",
        "伝わる順序か確認します",
    ),
    (
        {"type": "stat_card", "stat": "6項目", "subtitle": "誤字脱字／表記統一／数値日付／条件表現／断定強さ／読みやすさ"},
        "まとめると校正の確認項目は六つです。誤字・脱字、表記の統一、数値・日付、条件の表現、断定の強さ、読みやすさを確認し、事実関係の確認と文章の確認を分けて行い、修正後に通読します。",
        "まとめは6項目です",
    ),
    (
        {"type": "callout", "callout_type": "tip", "title": "関連記事も参考に", "text": "コンテンツマーケティングの進め方や顧客対応の記事も紹介しています"},
        "ブログ記事では関連して、コンテンツマーケティングの進め方や、在宅ワークの顧客対応の記事も紹介しています。合わせてご覧ください。",
        "関連記事もご覧ください",
    ),
    (
        {"type": "callout", "callout_type": "info", "title": "記事で詳しく確認", "text": "校正の確認表をまとめた記事も用意しています"},
        "ブログ記事では校正の確認項目を表でまとめています。動画のあとに紹介するリンクから、ぜひ記事もご覧ください。",
        "記事もぜひご覧ください",
    ),
    (
        {"type": "pr_endcard", "title": "ブログ記事で詳しく解説", "subtitle": "推敲・校正の手順と、記事で紹介しているAIライティングツールをまとめています", "url": ARTICLE_URL, "qrImage": "qr/proofreading-article.png", "disclosure": "※この動画にはアフィリエイト広告を含みます。商品リンクは記事と概要欄に掲載しています。"},
        "最後に、広告のお知らせです。この動画の元になったブログ記事では、推敲と校正の手順も紹介しています。画面のURLか、QRコードから記事をご覧ください。",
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
