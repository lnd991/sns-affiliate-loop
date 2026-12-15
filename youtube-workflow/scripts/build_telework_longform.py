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

SLUG = "telework-work-hours-longform"
CATEGORY = "business"
ARTICLE_URL = "https://lnd991.github.io/sns-affiliate-loop/2026/12/09/iteration-072-telework-work-hours/"
ARTICLE_PATH = "C:/Users/chi/Downloads/loop/docs/_posts/2026-12-09-iteration-072-telework-work-hours.md"
AFFILIATE_URL = "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2F%25E3%2582%25BF%25E3%2582%25A4%25E3%2583%25A0%25E3%2582%25AB%25E3%2583%25BC%25E3%2583%2589%2F&link_type=text&ut=eyJwYWdlIjoidXJsIiwidHlwIjoidGV4dCIsImNvbCI6MX0"
HERO_TOPIC = "desk"
DARK_TEXT = "#1F2937"
LIGHT_ACCENT = vr.accent_for(SLUG)
VARIANT_SALT = 0

# (scene fields, narration segment, presenter label or None to hide character)
ITEMS = [
    (
        {"type": "hero_title", "text": "テレワークの労働時間管理", "subtitle": "客観的記録と長時間労働の防止"},
        "テレワークの労働時間管理と、長時間労働を防ぐための確認事項を詳しく解説します。現認が難しい働き方だからこそ、把握と管理の工夫が必要になります。",
        "こんにちは！",
    ),
    (
        {"type": "comparison", "title": "現認できない働き方", "leftLabel": "テレワークの課題", "leftValue": "使用者が現認できない状況がある", "rightLabel": "ガイドラインの方法", "rightValue": "客観的な記録を基礎に把握する"},
        "テレワークでは使用者が現認できない状況があるため、労働時間をどう把握するかが課題になります。厚生労働省のガイドラインでは、客観的な記録を基礎にする方法が挙げられています。",
        None,
    ),
    (
        {"type": "callout", "callout_type": "info", "title": "厚生労働省のガイドライン", "text": "テレワークの適切な導入及び実施の推進のためのガイドライン"},
        "厚生労働省は、テレワークの適切な導入及び実施の推進のためのガイドラインを公表しています。労働時間の把握も、その確認事項の一つです。",
        "ガイドラインを確認します",
    ),
    (
        {"type": "callout", "callout_type": "warning", "title": "長時間労働と健康", "text": "長時間労働は健康障害のリスクを高める"},
        "長時間労働は健康障害のリスクを高めるため、テレワークの導入時は労働時間管理を含めて確認することが大切です。",
        "健康への影響も考えます",
    ),
    (
        {"type": "text_card", "text": "現認できないからこそ工夫が必要"},
        "テレワークでは現認が難しいため、労働時間の把握に工夫が必要です。記録を基礎にするか、自己申告にするかをあらかじめ決めておきます。",
        "工夫が大切になります",
    ),
    (
        {"type": "callout", "callout_type": "info", "title": "客観的な記録を基礎に", "text": "PC使用時間の記録等を基礎に始業・終業時刻を確認する"},
        "ガイドラインは、パソコンの使用時間の記録等の客観的な記録を基礎に、始業及び終業の時刻を確認する方法を挙げています。",
        "客観的記録が基礎です",
    ),
    (
        {"type": "callout", "callout_type": "info", "title": "記録が残る手段を使う", "text": "情報通信機器やサテライトオフィスの記録を基に把握できる"},
        "情報通信機器やサテライトオフィスで記録が残る場合は、それを基に労働時間を把握できます。残せる記録があるかどうかを先に確認します。",
        "残る記録を基にします",
    ),
    (
        {"type": "callout", "callout_type": "tip", "title": "自己申告の方法も", "text": "記録が始業・終業を反映できない場合は自己申告で把握する"},
        "一方で、情報通信機器を使っていても記録が始業・終業を反映できない場合は、労働者の自己申告によって把握する方法も考えられます。",
        "自己申告も選択肢です",
    ),
    (
        {"type": "comparison", "title": "記録の二つの方法", "leftLabel": "客観的な記録", "leftValue": "PC使用時間の記録等を基礎にする", "rightLabel": "自己申告", "rightValue": "記録で反映できない場合の方法"},
        "把握する方法は大きく二つです。客観的な記録を基礎にする方法と、記録が始業・終業を反映できない場合の自己申告です。",
        None,
    ),
    (
        {"type": "callout", "callout_type": "info", "title": "管理方法を事前に明確に", "text": "テレワークでの労働時間管理方法をあらかじめ明確にしておく"},
        "テレワークでの労働時間管理方法を、あらかじめ明確にしておくことが望ましいとされています。導入前に決めておくと運用がぶれにくくなります。",
        "事前決定が大切です",
    ),
    (
        {"type": "callout", "callout_type": "warning", "title": "注意喚起と警告表示", "text": "長時間労働のおそれがある労働者等への注意喚起や警告表示"},
        "長時間労働を生じるおそれがある労働者や、休日・所定外の深夜労働が生じた労働者には、使用者による注意喚起や、労務管理システムでの警告表示などを行う方法が考えられます。",
        "警告の仕組みも用意します",
    ),
    (
        {"type": "callout", "callout_type": "tip", "title": "勤務間インターバル", "text": "長時間労働を抑制する手段の一つとして有効"},
        "勤務間インターバルは、長時間労働を抑制するための手段の一つとして、テレワークでも有効です。あわせて仕組みを整えます。",
        "インターバルも有効です",
    ),
    (
        {"type": "callout", "callout_type": "info", "title": "時間外労働の事前設定", "text": "時間外労働の時間帯や回数を事前に設定する場合もある"},
        "時間外労働の時間帯や回数を、事前に設定する場合もあります。上限の考え方を先に決めておくと、長時間労働を防ぎやすくなります。",
        "時間外も事前設定します",
    ),
    (
        {"type": "text_card", "text": "導入前に順番を決めておく"},
        "記録方法を定める手順は、導入前に順で決めておくと運用がぶれにくくなります。四つの手順で確認します。",
        "順番に決めていきます",
    ),
    (
        {"type": "callout", "callout_type": "info", "title": "手順1：客観的記録を確認", "text": "PC使用時間の記録など、客観的な記録が残る手段があるか確認"},
        "手順の一つ目は、客観的な記録が残る手段があるかを確認することです。パソコンの使用時間の記録などが使えるかを見ます。",
        "手順1は記録手段です",
    ),
    (
        {"type": "callout", "callout_type": "tip", "title": "手順2：自己申告を定める", "text": "記録で把握できない場合は自己申告の方法と確認頻度を決める"},
        "手順の二つ目は、記録で始業・終業を把握できない場合に、自己申告の方法と確認頻度を決めることです。",
        "手順2は自己申告です",
    ),
    (
        {"type": "callout", "callout_type": "warning", "title": "手順3：注意喚起の方法", "text": "休日・深夜・所定外労働が続く場合の注意喚起を定める"},
        "手順の三つ目は、休日労働や深夜労働、所定外労働が続く場合の注意喚起の方法を定めることです。",
        "手順3は注意喚起です",
    ),
    (
        {"type": "callout", "callout_type": "info", "title": "手順4：防ぐ仕組みを整える", "text": "勤務間インターバルや時間外労働の上限など仕組みを整える"},
        "手順の四つ目は、勤務間インターバルや時間外労働の上限など、長時間労働を防ぐ仕組みをあわせて整えることです。",
        "手順4は仕組み整備です",
    ),
    (
        {"type": "stat_card", "stat": "4手順", "subtitle": "客観的記録／自己申告／注意喚起／上限の仕組み"},
        "まとめると手順は四つです。客観的な記録、自己申告、注意喚起、そして勤務間インターバルや時間外の上限の仕組みです。長時間労働による健康影響は、事業者の健康管理と注意喚起の対象となります。",
        "まとめは4手順です",
    ),
    (
        {"type": "callout", "callout_type": "tip", "title": "関連記事も参考に", "text": "在宅ワークの経費や副業でHPを開設する前の記事も紹介しています"},
        "ブログ記事では関連して、在宅ワークの経費や、副業でホームページを開設する前に確認することの記事も紹介しています。合わせてご覧ください。",
        "関連記事もご覧ください",
    ),
    (
        {"type": "pr_endcard", "title": "ブログ記事で詳しく解説", "subtitle": "労働時間管理の手順と、記事で紹介している関連商品をまとめています", "url": ARTICLE_URL, "qrImage": "qr/telework-article.png", "disclosure": "※この動画にはアフィリエイト広告を含みます。商品リンクは記事と概要欄に掲載しています。"},
        "最後に、広告のお知らせです。この動画の元になったブログ記事では、テレワークの労働時間管理の手順も紹介しています。画面のURLか、QRコードから記事をご覧ください。",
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
