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

SLUG = "ai-article-writing-longform"
CATEGORY = "business"
ARTICLE_URL = "https://lnd991.github.io/sns-affiliate-loop/2026/12/11/ai-article-writing-checklist/"
ARTICLE_PATH = "C:/Users/chi/Downloads/loop/docs/_posts/2026-12-11-ai-article-writing-checklist.md"
AFFILIATE_URL = "https://px.a8.net/svt/ejp?a8mat=4BIO5B+B1PKVM+1JUK+1HL85U"
HERO_TOPIC = "desk"
DARK_TEXT = "#1F2937"
LIGHT_ACCENT = vr.accent_for(SLUG)
VARIANT_SALT = 1  # piper-male voice + calm BGM (see variation.py)

# (scene fields, narration segment, presenter label or None to hide character)
ITEMS = [
    (
        {"type": "hero_title", "text": "AI記事作成ツールの確認手順", "subtitle": "下書きの出典確認とファクトチェック"},
        "AI記事作成ツールで下書きを作るときの確認手順を詳しく解説します。公開前の確認は人が行う必要があり、出典の確認、数値や固有名詞の裏付け、表現の見直しを順に行います。",
        "こんにちは！",
    ),
    (
        {"type": "callout", "callout_type": "info", "title": "公開前の確認は人が行う", "text": "下書きができたら公開前の確認項目を順に見る"},
        "AI記事作成ツールで下書きを作る場合でも、公開前の確認手順は人が行う必要があります。下書きができたら、次の項目を順に確認します。",
        "順に確認していきます",
    ),
    (
        {"type": "callout", "callout_type": "info", "title": "項目1：出典を確認する", "text": "主張の根拠となる一次資料が確認でき、確認日が記録されているか"},
        "一つ目は出典です。主張の根拠となる一次資料が確認できるか、確認日が記録されているかを見ます。",
        "出典を確認します",
    ),
    (
        {"type": "callout", "callout_type": "tip", "title": "項目2：数値を照合する", "text": "数値や統計が、出典の記載どおりに転記されているか"},
        "二つ目は数値です。数値や統計が、出典の記載どおりに転記されているかを確認します。",
        "数値を照合します",
    ),
    (
        {"type": "callout", "callout_type": "info", "title": "項目3：固有名詞の表記を見る", "text": "会社名・商品名・人物名などの表記に誤りがないか"},
        "三つ目は固有名詞です。会社名、商品名、人物名などの表記に誤りがないかを見ます。",
        "表記の誤りを見ます",
    ),
    (
        {"type": "callout", "callout_type": "warning", "title": "項目4：条件の表現を見る", "text": "料金・期間・条件などの表示が、実際の内容と食い違っていないか"},
        "四つ目は条件の表現です。料金、期間、条件などの表示が、実際の内容と食い違っていないかを確認します。",
        "条件表示を確認します",
    ),
    (
        {"type": "callout", "callout_type": "warning", "title": "項目5：断定の表現を見る", "text": "根拠のない断定、効果の保証、順位の主張が含まれていないか"},
        "五つ目は断定の表現です。根拠のない断定、効果の保証、順位の主張が含まれていないかを見ます。",
        "断定しすぎていないか見ます",
    ),
    (
        {"type": "callout", "callout_type": "tip", "title": "項目6：文章の整え方を見る", "text": "読み手に伝わる順序と、重複する説明がないか"},
        "六つ目は文章の整え方です。読み手に伝わる順序になっているか、重複する説明がないかを見ます。",
        "順序と重複を見ます",
    ),
    (
        {"type": "text_card", "text": "事実の確認と文章の見直しを分ける"},
        "確認は、事実の確認と文章の見直しを分けて行います。混ぜると見落としやすいため、順番を分けることが大切です。",
        "確認を分けて行います",
    ),
    (
        {"type": "callout", "callout_type": "info", "title": "まず出典と数値を照合する", "text": "事実の確認を先に行う"},
        "まず出典と数値を照合します。事実関係を先に固めてから、表現を見直します。",
        "事実から照合します",
    ),
    (
        {"type": "callout", "callout_type": "tip", "title": "次に条件と断定の表現を点検する", "text": "条件や断定の表現を点検する"},
        "次に条件や断定の表現を点検します。根拠のない断定を残さないことが大切です。",
        "表現を点検します",
    ),
    (
        {"type": "callout", "callout_type": "info", "title": "最後に通読して直す", "text": "通読して読みにくい箇所を直す"},
        "最後に、通読して読みにくい箇所を直します。表示の考え方は消費者庁の資料も参考にしてください。",
        "通読して直します",
    ),
    (
        {"type": "comparison", "title": "確認を分けることで見落としが減る", "leftLabel": "まとめて確認", "leftValue": "事実と表現が混ざって見落としやすい", "rightLabel": "分けて確認", "rightValue": "事実の照合と文章の見直しを順に行う"},
        "確認は、事実の確認と文章の見直しを分けることで見落としが減ります。まず出典と数値を照合し、次に条件や断定の表現を点検し、最後に通読して直します。",
        None,
    ),
    (
        {"type": "callout", "callout_type": "warning", "title": "広告を含む記事の確認", "text": "広告を含む記事は表示と提携条件もあわせて確認する"},
        "広告を含む記事は、表示と提携条件もあわせて確認します。公開前の確認項目として、広告の表示も含めて見ます。",
        "広告表示も確認します",
    ),
    (
        {"type": "stat_card", "stat": "6項目", "subtitle": "出典／数値／固有名詞／条件の表現／断定の表現／文章の整え方"},
        "まとめると公開前の確認項目は六つです。出典、数値、固有名詞、条件の表現、断定の表現、文章の整え方を確認し、事実の照合と文章の見直しを分けて行い、根拠のない断定を残しません。",
        "まとめは6項目です",
    ),
    (
        {"type": "callout", "callout_type": "tip", "title": "関連記事も参考に", "text": "コンテンツマーケティングの進め方や広告表示の確認記事も紹介しています"},
        "ブログ記事では関連して、コンテンツマーケティングの進め方や、アフィリエイト広告を記事に入れる前の表示・内容・提携確認の記事も紹介しています。合わせてご覧ください。",
        "関連記事もご覧ください",
    ),
    (
        {"type": "callout", "callout_type": "info", "title": "記事で詳しく確認", "text": "公開前の確認表をまとめた記事も用意しています"},
        "ブログ記事では公開前の確認表をまとめています。動画のあとに紹介するリンクから、ぜひ記事もご覧ください。",
        "記事もぜひご覧ください",
    ),
    (
        {"type": "pr_endcard", "title": "ブログ記事で詳しく解説", "subtitle": "AI記事作成の確認手順と、記事で紹介しているAIライティングツールをまとめています", "url": ARTICLE_URL, "qrImage": "qr/ai-article-article.png", "disclosure": "※この動画にはアフィリエイト広告を含みます。商品リンクは記事と概要欄に掲載しています。"},
        "最後に、広告のお知らせです。この動画の元になったブログ記事では、AI記事作成ツールの確認手順も紹介しています。画面のURLか、QRコードから記事をご覧ください。",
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
