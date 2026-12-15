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

SLUG = "ai-chat-safety-longform"
CATEGORY = "ai"
ARTICLE_URL = "https://lnd991.github.io/sns-affiliate-loop/2026/12/15/ai-chat-safety-check/"
ARTICLE_PATH = "C:/Users/chi/Downloads/loop/docs/_posts/2026-12-15-ai-chat-safety-check.md"
AFFILIATE_URL = ""
HERO_TOPIC = "sky"
DARK_TEXT = "#1F2937"
LIGHT_ACCENT = vr.accent_for(SLUG)
VARIANT_SALT = 0

# (scene fields, narration segment, presenter label or None to hide character)
ITEMS = [
    (
        {"type": "hero_title", "text": "AIチャットを安全に使う確認", "subtitle": "返答・リンク・添付をそのまま実行しない"},
        "AIチャットの返答を安全に使うための確認手順を詳しく解説します。リンク、コード、実行コマンド、ファイル作成の手順まで含まれることがあるため、使う前の確認が大切です。",
        "こんにちは！",
    ),
    (
        {"type": "comparison", "title": "そのまま使わない", "leftLabel": "そのまま信じる・実行する", "leftValue": "誤った内容や思わぬ結果につながる", "rightLabel": "確かめてから使う", "rightValue": "読む・確かめる・実行しない・記録する"},
        "AIチャットの返答には、リンク、コード、実行コマンド、ファイル作成の手順まで含まれることがあります。内容が誤っていたり、思わぬ結果を招いたりする可能性もあるため、使う前の確認を整理します。",
        None,
    ),
    (
        {"type": "callout", "callout_type": "info", "title": "返答は「提案」として読む", "text": "AIはもっともらしい言い方で間違えることがある"},
        "まず返答は提案として読みます。AIは、もっともらしい言い方で間違えることがあります。金額、日付、固有名詞、法制度、医療や安全に関わる内容は注意が必要です。",
        "返答は提案として読みます",
    ),
    (
        {"type": "callout", "callout_type": "tip", "title": "裏取りしてから使う", "text": "金額・日付・固有名詞・法制度・医療安全は公式サイトや一次資料で確認"},
        "金額、日付、固有名詞、法制度、医療や安全に関わる内容は、公式サイトや一次資料で裏取りしてから使います。",
        "公式情報で裏取りします",
    ),
    (
        {"type": "callout", "callout_type": "warning", "title": "リンク先確認まで根拠にしない", "text": "根拠が示されていてもリンク先を確認するまで扱わない"},
        "根拠が示されていても、リンク先を確認するまでは根拠として扱いません。提出・公開・意思決定は、自分の確認を挟みます。",
        "確認まで根拠にしません",
    ),
    (
        {"type": "callout", "callout_type": "info", "title": "自分の確認を挟む", "text": "提出・公開・意思決定の前に自分で確かめる"},
        "返答をそのまま提出したり公開したりせず、重要な判断の前には自分の確認を挟みます。返答は提案として受け取り、使う前に確かめることが基本です。",
        "自分の確認を挟みます",
    ),
    (
        {"type": "callout", "callout_type": "warning", "title": "リンクは行き先を見る", "text": "表示された文字と実際のURLが一致するとは限らない"},
        "返答のリンクは、表示された文字と実際のURLが一致するとは限りません。開く前に行き先を見ます。",
        "行き先を見てから開きます",
    ),
    (
        {"type": "callout", "callout_type": "tip", "title": "短縮URLやログイン要求に注意", "text": "開いた後もID・パスワード・カード情報は入力しない"},
        "短縮URL、ログインを求めるページ、見覚えのない配布サイトに注意します。開いた後も、ID・パスワード・カード情報は入力しません。",
        "認証情報は入力しません",
    ),
    (
        {"type": "callout", "callout_type": "info", "title": "公式サイトを自分で検索して開く", "text": "AIが示したページでも公式サイトを自分で検索して開くほうが安全"},
        "AIが示したページでも、公式サイトを自分で検索して開くほうが安全です。リンクをたどる前に、行き先を自分で確かめましょう。",
        "公式サイトを自分で開きます",
    ),
    (
        {"type": "text_card", "text": "読む ・ 確かめる ・ 実行しない ・ 記録する"},
        "返答の扱いは、読む、確かめる、実行しない、記録するの順番が基本です。この順番を意識すると、リスクを減らせます。",
        "順番が基本になります",
    ),
    (
        {"type": "callout", "callout_type": "info", "title": "コードは読んでから実行する", "text": "削除・上書き・外部送信・管理者権限の操作がないか確認"},
        "AIが生成したコードやコマンドは、中身を読んでから実行します。削除・上書き・外部送信・管理者権限の操作がないか確認します。",
        "中身を読んでから実行します",
    ),
    (
        {"type": "callout", "callout_type": "tip", "title": "分からないときの選択肢", "text": "実行せず質問する、仮のデータで試す、確認できる環境に限る"},
        "分からないときは、実行せずに質問する、仮のデータで試す、確認できる環境に限る、といった選択肢を取ります。",
        "無理に実行しません",
    ),
    (
        {"type": "callout", "callout_type": "info", "title": "ダウンロードファイルの確認", "text": "ダウンロードしたファイルは拡張子と作成元も確認する"},
        "ダウンロードしたファイルは、拡張子と作成元も確認します。添付やコードは、そのまま実行しないことが大切です。",
        "拡張子と作成元を確認します",
    ),
    (
        {"type": "callout", "callout_type": "warning", "title": "外部の文章に含まれる命令を疑う", "text": "間接的なプロンプトインジェクションに注意する（OWASP）"},
        "ウェブサイトやファイルなど外部入力から起きる、間接的なプロンプトインジェクションに注意します。ページやPDFの中に、AIへの指示が隠れていることがあります。",
        "命令が隠れているか疑います",
    ),
    (
        {"type": "callout", "callout_type": "tip", "title": "止めて確認するサイン", "text": "要約なのに別リンクを開こうとしたり情報を書き出そうとしたら止める"},
        "要約を頼んだのに別のリンクを開こうとしたり、情報を書き出そうとしたりしたら、止めて確認します。",
        "おかしな動きは止めます",
    ),
    (
        {"type": "callout", "callout_type": "info", "title": "外部の文章はデータとして扱う", "text": "信頼できないデータとして明確に分離する"},
        "外部の文章はデータとして扱います。OWASPは、外部から読み込んだ文章を信頼できないデータとして明確に分離することを挙げています。",
        "データとして分離します",
    ),
    (
        {"type": "callout", "callout_type": "warning", "title": "高リスク操作には人間の承認を", "text": "送金・削除・公開などに人間の承認を置き、権限は最小限に抑える"},
        "送金・削除・公開など高リスクの操作には人間の承認を置き、AIへ与える権限を業務に必要な最小限に抑える対策も挙げられています。",
        "承認と最小権限が大切です",
    ),
    (
        {"type": "callout", "callout_type": "tip", "title": "渡す情報を絞る", "text": "氏名・連絡先・契約情報・認証情報・未公開資料は必要性を確かめてから渡す"},
        "氏名、連絡先、契約情報、認証情報、未公開の資料は、必要性を確かめてから渡します。渡す情報は絞ることが基本です。",
        "渡す情報を絞ります",
    ),
    (
        {"type": "callout", "callout_type": "warning", "title": "事故のときは記録・変更・報告", "text": "会話を保存し経緯をメモ、パスワードやAPIキーを変更、管理者へ報告"},
        "誤って情報を入力した、怪しいリンクを開いた、コードを実行した場合は、会話を保存し、経緯をメモします。パスワードやAPIキーを変更し、管理者に報告します。",
        "記録と報告が大切です",
    ),
    (
        {"type": "stat_card", "stat": "5点", "subtitle": "提案として読む／リンク先確認／読んでから実行／命令を疑う／記録・変更・報告"},
        "まとめると確認点は五つです。返答は提案として扱い、リンクは行き先を見て開き、コードやコマンドは読んでから実行し、外部の文章に含まれる命令を疑い、事故のときは記録・変更・報告を行います。",
        "まとめは5点です",
    ),
    (
        {"type": "callout", "callout_type": "tip", "title": "関連記事も参考に", "text": "データの整理・安全チェックリスト・会話共有前の確認も紹介しています"},
        "ブログ記事では関連して、AIチャットに渡すデータの整理や、安全に使うチェックリスト、会話を共有する前の確認も紹介しています。合わせてご覧ください。",
        "関連記事もご覧ください",
    ),
    (
        {"type": "text_card", "text": "記事で詳しく解説 ・ リンクは概要欄から"},
        "最後に記事のご案内です。ブログ記事では確認手順を詳しく紹介しています。概要欄のリンクから、ぜひご覧ください。",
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
