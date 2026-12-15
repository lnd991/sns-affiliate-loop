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

SLUG = "ai-fact-checking-longform"
CATEGORY = "ai"
ARTICLE_URL = "https://lnd991.github.io/sns-affiliate-loop/2026/12/13/ai-fact-checking-checklist/"
ARTICLE_PATH = "C:/Users/chi/Downloads/loop/docs/_posts/2026-12-13-ai-fact-checking-checklist.md"
AFFILIATE_URL = ""
HERO_TOPIC = "desk"
DARK_TEXT = "#1F2937"
LIGHT_ACCENT = vr.accent_for(SLUG)
VARIANT_SALT = 3  # piper-female voice + playful BGM (see variation.py)

# (scene fields, narration segment, presenter label or None to hide character)
ITEMS = [
    (
        {"type": "hero_title", "text": "AIの出力を事実確認するチェックリスト", "subtitle": "仕事で使う前に一次情報へ当たる"},
        "AIの出力を事実確認するチェックリストを詳しく解説します。AIはもっともらしい文章で誤った情報を出すことがあるため、公開・納品の前に確認することが大切です。",
        "こんにちは！",
    ),
    (
        {"type": "comparison", "title": "もっともらしい誤りに注意", "leftLabel": "AIの出力", "leftValue": "もっともらしい文章で誤情報も出る", "rightLabel": "確認してから使う", "rightValue": "公開・納品前に一次情報で裏取りする"},
        "AIは、もっともらしい文章で誤った情報を出すことがあります。公開・納品の前に確認することが大切です。",
        None,
    ),
    (
        {"type": "callout", "callout_type": "info", "title": "OpenAI利用規約の注意", "text": "出力は常に正確とは限らず、唯一の情報源や専門的助言の代わりにしないよう求めている"},
        "OpenAIの利用規約も、出力は常に正確とは限らず、唯一の情報源や専門的助言の代わりにしないよう求めています。AIの答えをそのまま信じないことが前提になります。",
        "正確とは限らない前提です",
    ),
    (
        {"type": "callout", "callout_type": "warning", "title": "確認が必要な箇所を見分ける", "text": "数字・金額・件数、日付・期限・期間"},
        "まず確認が必要な箇所を見分けます。数字、金額、件数と、日付、期限、期間は、特によく確認したい項目です。",
        "確認箇所を見分けます",
    ),
    (
        {"type": "callout", "callout_type": "info", "title": "固有名詞と制度を確認", "text": "会社名・人名・商品名・地名、法制度・制度改正・手続き"},
        "固有名詞である会社名、人名、商品名、地名と、法制度、制度改正、手続きも確認が必要です。名前や制度は、似た表現で混ざりやすい項目です。",
        "名前と制度を確認します",
    ),
    (
        {"type": "callout", "callout_type": "warning", "title": "医療・安全と引用リンク", "text": "医療・健康・安全、引用・参考文献・リンク、比較やランキング"},
        "医療、健康、安全に関わる内容と、引用、参考文献、リンク、比較やランキングも確認が必要です。影響の大きい項目から優先して見ます。",
        "影響の大きい項目から見ます",
    ),
    (
        {"type": "callout", "callout_type": "info", "title": "一次情報に当たる", "text": "官公庁・自治体の公式ページ、企業の公式サイト・公式マニュアル"},
        "確認するときは一次情報に当たります。官公庁や自治体の公式ページ、企業の公式サイトや公式マニュアルを確認します。",
        "一次情報に当たります",
    ),
    (
        {"type": "callout", "callout_type": "tip", "title": "原典を確認する", "text": "法令・規約の原文、論文・統計の原典。AIの説明をそのまま根拠にしない"},
        "法令や規約の原文、論文や統計の原典に当たります。AIの説明を、そのまま根拠にはしません。",
        "原典に戻って確認します",
    ),
    (
        {"type": "callout", "callout_type": "info", "title": "数字と単位を確認する", "text": "桁、単位（円・千円・%・件）といつのデータか"},
        "数字と単位を確認します。桁、単位が円か千円かパーセントか件か、そして期間はいつのデータかを見ます。",
        "単位と期間を確認します",
    ),
    (
        {"type": "callout", "callout_type": "tip", "title": "合計と計算をやり直す", "text": "合計と内訳が合うか計算をやり直す"},
        "合計と内訳が合っているかを確認し、計算をやり直します。数字の確認は、桁と単位の見直しから始まります。",
        "計算をやり直します",
    ),
    (
        {"type": "callout", "callout_type": "info", "title": "引用と参考文献を確認する", "text": "リンクを実際に開き、書名・著者・ページが実在するか確認"},
        "引用と参考文献を確認します。リンクを実際に開き、書名、著者、ページが実在するかどうかを確認します。",
        "リンクを実際に開きます",
    ),
    (
        {"type": "callout", "callout_type": "warning", "title": "存在しないURLや文献がないか", "text": "AIが作った存在しないURLや文献がないか、引用範囲が原文と一致するか"},
        "AIが作った存在しないURLや文献がないかを確認します。引用の範囲が原文と一致するかも見ます。",
        "捏造がないか確かめます",
    ),
    (
        {"type": "callout", "callout_type": "info", "title": "情報の日付を確認する", "text": "制度や料金は改正される。公式ページの最終更新日を見る"},
        "情報の日付を確認します。制度や料金は改正されるため、古い情報を最新として使っていないか、公式ページの最終更新日を見て確認します。",
        "最終更新日を見ます",
    ),
    (
        {"type": "comparison", "title": "情報源の質を見極める", "leftLabel": "公式情報と二次情報", "leftValue": "区別して扱う", "rightLabel": "出どころが1つだけの場合", "rightValue": "注意して扱う"},
        "公式情報と二次情報を区別します。同じ内容でも出どころが1つだけなら注意が必要です。意見と事実を分けて、複数の情報源を比べます。",
        None,
    ),
    (
        {"type": "callout", "callout_type": "tip", "title": "意見と事実を分ける", "text": "複数の情報源を比べ、意見と事実を分けて扱う"},
        "複数の情報源を比べるときは、意見と事実を分けて扱います。出どころを確認することで、情報の強さを見極めやすくなります。",
        "意見と事実を分けます",
    ),
    (
        {"type": "callout", "callout_type": "info", "title": "AIに根拠を求める", "text": "「出典は？」「確認できるURLは？」と聞き、返ってきた根拠も自分で開いて確認"},
        "AIに根拠を求めることもできます。「出典は？」「確認できるURLは？」と聞き、返ってきた根拠も自分で開いて確認します。",
        "出典を聞いて開きます",
    ),
    (
        {"type": "callout", "callout_type": "warning", "title": "根拠の捏造に注意する", "text": "AIは根拠を捏造することがあるため鵜呑みにしない"},
        "AIは根拠を捏造することがあるため、鵜呑みにしません。根拠が示されても、実在するかどうかを自分で確かめます。",
        "根拠も検証します",
    ),
    (
        {"type": "callout", "callout_type": "info", "title": "専門家に確認する", "text": "医療・法律・税務・労務は資格者や窓口に。重要な契約は担当者・弁護士に相談"},
        "医療、法律、税務、労務は、資格者や窓口に確認します。判断が必要な内容はAIの回答をそのまま使わず、重要な契約は担当者や弁護士に相談します。",
        "専門家に確認します",
    ),
    (
        {"type": "callout", "callout_type": "tip", "title": "確認の記録を残す", "text": "確認した項目と日時、出典とURL、確認した人、未確認の点"},
        "確認の記録を残します。確認した項目と日時、出典とURL、確認した人、未確認のまま残している点を記録しておくと、後から見直せます。",
        "記録を残しておきます",
    ),
    (
        {"type": "stat_card", "stat": "5点", "subtitle": "数字・制度確認／一次情報／根拠検証／専門家確認／記録"},
        "まとめると確認点は五つです。数字・固有名詞・制度・引用は必ず確認し、一次情報に当たり、AIの根拠は自分で検証し、専門的な判断は専門家に確認し、確認の記録を残します。",
        "まとめは5点です",
    ),
    (
        {"type": "callout", "callout_type": "tip", "title": "公開前の最終確認", "text": "事実と数字、引用とリンク、断定の強さ、個人情報、修正履歴の反映"},
        "公開前には、事実と数字、引用とリンク、表現の強さが断定しすぎていないか、個人情報が含まれていないか、修正履歴が反映されているかを最終確認します。関連して、AIの回答の出典確認を習慣にする記事も参考にしてください。",
        "公開前に最終確認です",
    ),
    (
        {"type": "text_card", "text": "記事で詳しく解説 ・ リンクは概要欄から"},
        "最後に記事のご案内です。ブログ記事では確認の手順を詳しく紹介しています。概要欄のリンクから、ぜひご覧ください。",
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
