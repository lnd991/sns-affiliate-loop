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

SLUG = "ai-writing-revision-longform"
CATEGORY = "ai"
ARTICLE_URL = "https://lnd991.github.io/sns-affiliate-loop/2026/12/13/ai-writing-revision-checklist/"
ARTICLE_PATH = "C:/Users/chi/Downloads/loop/docs/_posts/2026-12-13-ai-writing-revision-checklist.md"
AFFILIATE_URL = ""
HERO_TOPIC = "connector"
DARK_TEXT = "#1F2937"
LIGHT_ACCENT = vr.accent_for(SLUG)
VARIANT_SALT = 0

# (scene fields, narration segment, presenter label or None to hide character)
ITEMS = [
    (
        {"type": "hero_title", "text": "AIで自分の文章を推敲するチェックリスト", "subtitle": "元の文章を残して提案を選ぶ"},
        "AIで自分の文章を推敲するときのチェックリストを詳しく解説します。AIは文章の誤りや分かりにくい部分を指摘できますが、全部を書き換えられると自分の言いたいことが消えることがあります。",
        "こんにちは！",
    ),
    (
        {"type": "comparison", "title": "全部書き換えると自分の文章が消える", "leftLabel": "全部書き換えてもらう", "leftValue": "自分の言いたいことが消える場合がある", "rightLabel": "提案を一つずつ選ぶ", "rightValue": "元の文章を残して選んで直す"},
        "AIは文章の誤りや分かりにくい部分を指摘できます。ただし、全部を書き換えられると自分の言いたいことが消えることがあります。元の文章を残し、提案を一つずつ選んでください。",
        None,
    ),
    (
        {"type": "callout", "callout_type": "info", "title": "項目1：目的と読者を決める", "text": "誰が読むか、何を伝えたいか、読んだ後にどうしてほしいか、長さの目安"},
        "まず目的と読者を決めます。誰が読むか、何を伝えたいか、読んだ後にどうしてほしいか、長さの目安を確認します。",
        "目的と読者を決めます",
    ),
    (
        {"type": "callout", "callout_type": "info", "title": "項目2：元の文章を残す", "text": "別のファイルに保存し、変更前と変更後を比べ、戻せるようにする"},
        "元の文章を残します。別のファイルに保存し、変更前と変更後を比べ、大きな変更は一つずつ行って戻せるようにします。",
        "元の文章を残します",
    ),
    (
        {"type": "callout", "callout_type": "warning", "title": "項目3：渡してよい情報を決める", "text": "顧客名・連絡先・未公開情報は入れない。社名は置き換える"},
        "AIに渡してよい情報を決めます。顧客名、連絡先、未公開情報は入れません。必要なら社名を置き換え、学習に使われない設定か確認します。",
        "渡す情報を決めます",
    ),
    (
        {"type": "callout", "callout_type": "info", "title": "項目4：一度に一つの観点で頼む", "text": "誤字と文法、構成、分かりにくい文、短くする、丁寧さ。一度に全部を頼まない"},
        "一度に一つの観点で頼みます。誤字と文法、構成、分かりにくい文、短くする、丁寧さの順に、一度に全部を頼まないことが大切です。",
        "観点を分けて頼みます",
    ),
    (
        {"type": "callout", "callout_type": "tip", "title": "頼み方を分けると直しやすい", "text": "観点ごとに頼むと、提案の採用と却下が判断しやすい"},
        "観点を分けて頼むと、提案を一つずつ比べやすくなります。全部を一度に頼むと、どこが変わったのか分かりにくくなります。",
        "分けて頼むと判断しやすいです",
    ),
    (
        {"type": "callout", "callout_type": "info", "title": "項目5：事実と数字を確認する", "text": "日付・金額・固有名詞・引用を元の資料と照合する"},
        "事実と数字を確認します。日付、金額、固有名詞、引用を、元の資料と照合します。",
        "数字は元の資料で確認します",
    ),
    (
        {"type": "callout", "callout_type": "tip", "title": "項目6：構成を確認する", "text": "結論が先か、話の順番、重複、必要な背景、読み手が迷うところ"},
        "構成を確認します。結論が先かどうか、話の順番、重複、必要な背景、読み手が迷うところを見ます。",
        "構成を確認します",
    ),
    (
        {"type": "callout", "callout_type": "info", "title": "項目7：短くする", "text": "長い文を分け、繰り返しと形容詞を減らし、具体例を一つ残す"},
        "短くします。長い文を分け、繰り返しを消し、形容詞を減らし、具体例を一つ残します。意味が変わっていないかも確認します。",
        "短くして意味も確認します",
    ),
    (
        {"type": "callout", "callout_type": "tip", "title": "項目8：自分の文体を残す", "text": "いつもの言い回し、丁寧さの度合い、消してはいけない感情や主張"},
        "自分の文体を残します。いつもの言い回し、丁寧さの度合い、消してはいけない感情や主張を守り、AIが書いたような均一な文にしないようにします。",
        "自分の文体を残します",
    ),
    (
        {"type": "callout", "callout_type": "info", "title": "項目9：AIの提案を選ぶ", "text": "一つずつ比べ、採用する・一部だけ採用する・断る。理由をメモする"},
        "AIの提案を選びます。一つずつ比べ、採用する、一部だけ採用する、断るを判断し、理由をメモします。",
        "提案を選んでメモします",
    ),
    (
        {"type": "callout", "callout_type": "warning", "title": "全部採用しない", "text": "提案をそのまま全部入れると自分の文章が消えることがある"},
        "提案を全部そのまま採用しないことが大切です。元の文章を残しているからこそ、比べながら選べます。",
        "全部は採用しません",
    ),
    (
        {"type": "callout", "callout_type": "info", "title": "項目10：最終確認をする", "text": "声に出して読む。誤字・文字化け、事実、相手に失礼でないか、公開前に別の目で見る"},
        "最後に最終確認をします。声に出して読む、誤字や文字化け、事実、相手に失礼でないかを確認し、公開前に別の目で見ます。",
        "最終確認をします",
    ),
    (
        {"type": "stat_card", "stat": "5点", "subtitle": "元の文章を残す／情報を渡さない／観点を分ける／数字を確認／提案を選ぶ"},
        "まとめると確認点は五つです。元の文章を残すこと、AIには個人情報を入れないこと、一度に一つの観点で頼むこと、数字と固有名詞は元の資料で確認すること、提案を選び自分の文体を残して最終確認することです。",
        "まとめは5点です",
    ),
    (
        {"type": "callout", "callout_type": "tip", "title": "関連記事も参考に", "text": "AI記事ライティングや文章校正の基本の記事も紹介しています"},
        "ブログ記事では関連して、AIでブログ記事を書くチェックリストや、文章校正の基本の記事も紹介しています。合わせてご覧ください。",
        "関連記事もご覧ください",
    ),
    (
        {"type": "callout", "callout_type": "info", "title": "記事で詳しく確認", "text": "推敲の手順をまとめた記事も用意しています"},
        "ブログ記事では推敲の手順をまとめています。動画のあとに紹介するリンクから、ぜひ記事もご覧ください。",
        "記事もぜひご覧ください",
    ),
    (
        {"type": "text_card", "text": "記事で詳しく解説 ・ リンクは概要欄から"},
        "最後に記事のご案内です。ブログ記事では推敲の手順を詳しく紹介しています。概要欄のリンクから、ぜひご覧ください。",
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
