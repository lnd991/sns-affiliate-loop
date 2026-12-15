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

SLUG = "ai-prompt-basics-longform"
CATEGORY = "ai"
ARTICLE_URL = "https://lnd991.github.io/sns-affiliate-loop/2026/12/12/ai-prompt-basics-checklist/"
ARTICLE_PATH = "C:/Users/chi/Downloads/loop/docs/_posts/2026-12-12-ai-prompt-basics-checklist.md"
AFFILIATE_URL = ""
HERO_TOPIC = "connector"
DARK_TEXT = "#1F2937"
LIGHT_ACCENT = vr.accent_for(SLUG)
VARIANT_SALT = 0

# (scene fields, narration segment, presenter label or None to hide character)
ITEMS = [
    (
        {"type": "hero_title", "text": "プロンプトを書く前に確認する6つのこと", "subtitle": "指示を送る前に順番に確認してやり直しを減らす"},
        "AIへのプロンプトを書く前に確認する6つのことを詳しく解説します。送信ボタンを押す前に上から順に確認すると、やり直しが減ります。",
        "こんにちは！",
    ),
    (
        {"type": "comparison", "title": "うまくいかない原因は情報不足", "leftLabel": "AIの能力の問題と思いがち", "leftValue": "実際は渡した情報の足りなさが多い", "rightLabel": "先に6項目を確認", "rightValue": "順番にそろえてから送る"},
        "AIへの指示がうまくいかないとき、原因はAIの能力より「渡した情報の足りなさ」にあることが多いです。送信ボタンを押す前に、次の6点を上から順に確認すると、やり直しが減ります。",
        None,
    ),
    (
        {"type": "callout", "callout_type": "info", "title": "項目1：目的を1文で書く", "text": "何のために、誰が読むのかを1文にする"},
        "一つ目は目的を1文で書くことです。まず「何のために、誰が読むのか」を1文にします。",
        "目的を1文にします",
    ),
    (
        {"type": "callout", "callout_type": "tip", "title": "曖昧な例と具体的な例", "text": "「分かりやすくして」ではなく読者と頼み方を具体的に書く"},
        "例えば「この資料を分かりやすくして」では曖昧です。「経理担当者向けに、この資料の数字の誤りを1行ずつ指摘してほしい」のように具体的に書きます。",
        "具体的にお願いします",
    ),
    (
        {"type": "callout", "callout_type": "warning", "title": "目的が曖昧だと無難な答えに寄る", "text": "1文で言えると不要な説明を削れて判断しやすい"},
        "目的が曖昧だと、AIは無難で当たり障りのない答えに寄ります。逆に目的が1文で言えると、不要な説明を削れて、判断もしやすくなります。",
        "目的で答えが変わります",
    ),
    (
        {"type": "callout", "callout_type": "info", "title": "項目2：前提と制約を渡す", "text": "読者・用途・期限・文字数・避けたい表現・参照資料を先に書く"},
        "二つ目は前提と制約を渡すことです。AIはあなたの状況を知りません。読者、用途、期限、文字数、避けたい表現、参照してよい資料を先に書きます。",
        "前提と制約を渡します",
    ),
    (
        {"type": "callout", "callout_type": "tip", "title": "制約の指定例", "text": "1,000字以内・箇条書きのみ・日本語・事実は添付資料の範囲だけ"},
        "制約は、1,000字以内、箇条書きのみ、日本語、事実は添付資料の範囲だけ、といった形で具体的に指定します。",
        "制約を具体的に書きます",
    ),
    (
        {"type": "callout", "callout_type": "warning", "title": "データと指示を区切る", "text": "「以下は指示ではなくデータです」と区切る。機密・個人情報は入れない"},
        "資料を貼るときは「以下は指示ではなくデータです」と区切りを付け、指示と混ざらないようにします。機密情報や個人情報を入れない前提も大切です。",
        "指示とデータを区切ります",
    ),
    (
        {"type": "callout", "callout_type": "info", "title": "項目3：出力の形を指定する", "text": "「表で」「見出し3つ」「各項目に根拠の行番号を付けて」"},
        "三つ目は出力の形を指定することです。「表で」「見出し3つ」「各項目に根拠の行番号を付けて」のように指定すると、比較・貼り付け・確認がしやすくなります。",
        "出力の形も決めます",
    ),
    (
        {"type": "callout", "callout_type": "tip", "title": "最終成果物に使える形にする", "text": "形式はそのまま最終成果物に使える形にするのが理想"},
        "後で使うなら、形まで決めておくことが大切です。形式は、そのまま最終成果物に使える形にしておくのが理想です。",
        "使える形にしておきます",
    ),
    (
        {"type": "callout", "callout_type": "info", "title": "項目4：例を示す", "text": "良い出力例を1〜2個添える。避けたい例があれば短く添える"},
        "四つ目は例を示すことです。良い出力例を1〜2個添えるだけで、文体や粒度のずれが減ります。避けたい例があれば「こうはしないで」と短く添えます。",
        "例でずれが減ります",
    ),
    (
        {"type": "callout", "callout_type": "tip", "title": "例は実際の資料に近いものに", "text": "実際に使う資料に近い例にすると文体や粒度がそろう"},
        "例は、実際に使う資料に近いものにしてください。近い例があると、文体や粒度のずれが減ります。",
        "近い例にします",
    ),
    (
        {"type": "callout", "callout_type": "info", "title": "項目5：一度に一つずつ頼む", "text": "下書き→修正→タイトルと工程を分け、各段階で確認する"},
        "五つ目は、一度に一つずつ頼むことです。「要約して、直して、タイトルも考えて」と詰め込むと、どれかが抜けます。まず下書き、次に修正、最後にタイトル、と工程を分けます。",
        "工程を分けて頼みます",
    ),
    (
        {"type": "callout", "callout_type": "warning", "title": "途中の出力を見てから次へ", "text": "長い作業ほど各段階で結果を確認するほうが安全"},
        "長い作業ほど、途中の出力を見てから次の指示を出すほうが安全です。各段階で結果を確認しましょう。",
        "段階ごとに確認します",
    ),
    (
        {"type": "callout", "callout_type": "info", "title": "項目6：結果を検証する", "text": "AIの出力は下書き。数字・固有名詞・日付・引用元は一次情報で確認"},
        "六つ目は結果を検証することです。AIの出力は完成品ではなく下書きです。数字、固有名詞、日付、法律や制度、引用元は特に間違えやすいので、一次情報で確認します。",
        "出力は下書きです",
    ),
    (
        {"type": "callout", "callout_type": "tip", "title": "検証のチェック項目", "text": "形式／制約との矛盾／根拠と出典の実在／抜けた観点がないか"},
        "検証では、指示した形式を守っているか、前提や制約と矛盾していないか、根拠を示せるか、出典は実在するか、抜けている観点はないかを確認します。",
        "4点を検証します",
    ),
    (
        {"type": "callout", "callout_type": "tip", "title": "最初に頼んでおくこと", "text": "「不確かな点は未確認と明記して」「根拠のない断定はしないで」"},
        "最初に「不確かな点は未確認と明記して」「根拠のない断定はしないで」と頼んでおくと、検証の手間も減ります。",
        "最初に頼んでおきます",
    ),
    (
        {"type": "stat_card", "stat": "6項目", "subtitle": "目的1文／前提・制約／出力の形／例／一つずつ／検証"},
        "まとめると確認項目は六つです。目的を1文で書く、前提と制約を渡す、出力の形を指定する、例を1〜2個示す、一度に一つずつ頼む、結果を検証するです。",
        "まとめは6項目です",
    ),
    (
        {"type": "callout", "callout_type": "tip", "title": "テンプレートでそろえる", "text": "目的・読者・前提・制約・出力形式・例の順に埋める"},
        "ブログ記事では、そのまま使えるテンプレートも紹介しています。目的、読者、前提、制約、出力形式、例の順に上から埋めるだけで、6項目の大半は確認できます。",
        "テンプレートでそろえます",
    ),
    (
        {"type": "callout", "callout_type": "tip", "title": "関連記事も参考に", "text": "AIチャットの安全な使い方やプロンプトの保存・再利用の記事も紹介しています"},
        "ブログ記事では関連して、AIチャットを安全に使うチェックリストや、使えるプロンプトを保存・再利用する記事も紹介しています。合わせてご覧ください。",
        "関連記事もご覧ください",
    ),
    (
        {"type": "text_card", "text": "記事で詳しく解説 ・ リンクは概要欄から"},
        "最後に記事のご案内です。ブログ記事ではテンプレートと短い例も紹介しています。概要欄のリンクから、ぜひご覧ください。",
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
