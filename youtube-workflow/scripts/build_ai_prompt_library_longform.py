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

SLUG = "ai-prompt-library-longform"
CATEGORY = "ai"
ARTICLE_URL = "https://lnd991.github.io/sns-affiliate-loop/2026/12/13/ai-prompt-library-checklist/"
ARTICLE_PATH = "C:/Users/chi/Downloads/loop/docs/_posts/2026-12-13-ai-prompt-library-checklist.md"
AFFILIATE_URL = "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2F%25E3%2583%25A1%25E3%2583%25A2%25E5%25B8%25B3%2F&link_type=text&ut=eyJwYWdlIjoidXJsIiwidHlwIjoicGFwZXIiLCJjb2wiOjF9"
HERO_TOPIC = "connector"
DARK_TEXT = "#1F2937"
LIGHT_ACCENT = vr.accent_for(SLUG)
VARIANT_SALT = 1  # edge-nanami voice + news BGM (see variation.py)

# (scene fields, narration segment, presenter label or None to hide character)
ITEMS = [
    (
        {"type": "hero_title", "text": "プロンプトを管理・再利用するチェックリスト", "subtitle": "うまくいった指示を型として残す"},
        "AIでプロンプトを管理・再利用するチェックリストを詳しく解説します。同じ指示を毎回書き直すと結果がばらつくため、うまくいった指示を型として残すことが大切です。",
        "こんにちは！",
    ),
    (
        {"type": "comparison", "title": "書き直すたびに結果がばらつく", "leftLabel": "毎回書き直す", "leftValue": "結果の品質が安定しない", "rightLabel": "型として残す", "rightValue": "同じ品質で再利用できる"},
        "同じ指示を毎回書き直すと、結果がばらつきます。うまくいった指示を型として残すと、同じ品質で再利用できます。ただし、入力に個人情報や機密情報を入れないようにしてください。",
        None,
    ),
    (
        {"type": "callout", "callout_type": "info", "title": "目的を決める", "text": "何を繰り返しやりたいか、誰が使うか、出力の使い方、必要な品質"},
        "まず目的を決めます。何を繰り返しやりたいか、誰が使うか、出力をどう使うか、どのくらいの品質が必要かを確認します。",
        "目的から決めます",
    ),
    (
        {"type": "callout", "callout_type": "info", "title": "うまくいった例を保存する", "text": "指示の全文、入力の例、出力の例、良かった理由、うまくいかなかった例"},
        "うまくいった例を保存します。指示の全文、入力の例、出力の例、良かった理由、うまくいかなかった例をあわせて残します。",
        "成功例を保存します",
    ),
    (
        {"type": "callout", "callout_type": "tip", "title": "理由まで残すと再利用しやすい", "text": "良かった理由と比較で、次に活かせる型になる"},
        "出力の例だけでなく、良かった理由やうまくいかなかった例も残すと、再利用するときに判断しやすくなります。",
        "理由まで残しておきます",
    ),
    (
        {"type": "text_card", "text": "型にする前に記録項目を決める"},
        "プロンプトを型にする前に、記録する項目を決めておきます。項目がそろっていると、後で探しやすくなります。",
        "記録項目を先に決めます",
    ),
    (
        {"type": "callout", "callout_type": "info", "title": "記録する項目", "text": "名前・目的・使う場面・モデルやツール・入出力の形式・注意点・作成日と更新日"},
        "記録する項目は、名前、目的、使う場面、モデルやツール、入力の形式、出力の形式、注意点、作成日と更新日です。",
        "項目をそろえて残します",
    ),
    (
        {"type": "callout", "callout_type": "tip", "title": "変数を置き換えられるようにする", "text": "顧客名や日付は変数にし、変える部分と固定する部分を分ける"},
        "再利用しやすくするには変数を置きます。顧客名や日付は変数のようにし、変える部分と固定する部分を分けます。",
        "変数で置き換えます",
    ),
    (
        {"type": "callout", "callout_type": "info", "title": "例を一つ入れ、空欄時の扱いを決める", "text": "例を一つ入れる。入力が空のときにどうするか決めておく"},
        "変数には例を一つ入れます。入力が空のときにどうするかも決めておくと、使う場面で迷いません。",
        "空欄時の扱いも決めます",
    ),
    (
        {"type": "callout", "callout_type": "warning", "title": "禁止事項を書く", "text": "してはいけないこと、出してはいけない情報、断定してはいけない内容"},
        "禁止事項を書きます。してはいけないこと、出してはいけない情報、断定してはいけない内容を明記します。",
        "禁止事項を書きます",
    ),
    (
        {"type": "callout", "callout_type": "tip", "title": "古い情報と長さの上限", "text": "古い情報を使わないことと、長さの上限も書いておく"},
        "古い情報を使わないことと、長さの上限も書いておきます。禁止事項があると、出力のぶれを減らせます。",
        "上限も書いておきます",
    ),
    (
        {"type": "callout", "callout_type": "info", "title": "バージョン管理をする", "text": "変更したら番号を付け、理由を残し、前の版も保存し、使う版を一つに決める"},
        "バージョン管理をします。変更したら番号を付け、変更した理由を残し、前の版も保存し、使う版を一つに決めます。",
        "版を管理して残します",
    ),
    (
        {"type": "comparison", "title": "共有範囲を決める", "leftLabel": "自分だけ・チーム", "leftValue": "使う範囲を先に決める", "rightLabel": "顧客と共有する場合", "rightValue": "権限を確認してから共有する"},
        "共有範囲を決めます。自分だけか、チームか、顧客と共有するかです。権限を確認してから共有します。",
        None,
    ),
    (
        {"type": "callout", "callout_type": "warning", "title": "個人情報を例に入れない", "text": "顧客名・連絡先・契約情報は例から除き、ダミーのデータを使う"},
        "個人情報を入れないことも大切です。顧客名、連絡先、契約情報は例から除き、ダミーのデータを使います。",
        "個人情報は入れません",
    ),
    (
        {"type": "callout", "callout_type": "info", "title": "学習設定を確認する", "text": "学習に使われない設定か確認する"},
        "学習に使われない設定かどうかも確認します。プロンプトを保存するときは、入力内容の扱いもあわせて見ます。",
        "設定を確認しておきます",
    ),
    (
        {"type": "callout", "callout_type": "tip", "title": "定期的に見直す", "text": "出力の劣化、モデルの変更、料金や制限の変化、未使用プロンプトの整理"},
        "定期的に見直します。出力が劣化していないか、モデルが変わっていないか、料金や制限が変わっていないかを確認し、使われていないプロンプトを整理します。",
        "定期的に見直します",
    ),
    (
        {"type": "callout", "callout_type": "info", "title": "チームで運用する", "text": "命名ルール、置き場所、更新担当、使い方の説明、困ったときの相談先"},
        "チームで運用する場合は、命名ルール、置き場所、誰が更新するか、使い方の説明、困ったときの相談先を決めておきます。",
        "運用の決め方をそろえます",
    ),
    (
        {"type": "stat_card", "stat": "5点", "subtitle": "保存する／変数化／禁止事項／版と共有範囲／見直し"},
        "まとめると確認点は五つです。うまくいった指示と入出力を保存し、変わる部分を変数にし、禁止事項と出力の形式を書き、版と共有範囲を管理し、個人情報を例に入れず定期的に見直します。",
        "まとめは5点です",
    ),
    (
        {"type": "callout", "callout_type": "tip", "title": "関連記事も参考に", "text": "プロンプトを書く前の6項目やAI利用ルールの記事も紹介しています"},
        "ブログ記事では関連して、AIへのプロンプトを書く前に確認する6つのことや、在宅ワークでAI利用ルールを決めるチェックリストも紹介しています。合わせてご覧ください。",
        "関連記事もご覧ください",
    ),
    (
        {"type": "callout", "callout_type": "info", "title": "記事で詳しく確認", "text": "記録項目と運用の決め方をまとめた記事も用意しています"},
        "ブログ記事ではプロンプト管理の確認項目をまとめています。動画のあとに紹介するリンクから、ぜひ記事もご覧ください。",
        "記事もぜひご覧ください",
    ),
    (
        {"type": "pr_endcard", "title": "ブログ記事で詳しく解説", "subtitle": "プロンプト管理の手順と、記事で紹介している関連商品をまとめています", "url": ARTICLE_URL, "qrImage": "qr/prompt-library-article.png", "disclosure": "※この動画にはアフィリエイト広告を含みます。商品リンクは記事と概要欄に掲載しています。"},
        "最後に、広告のお知らせです。この動画の元になったブログ記事では、プロンプトを管理・再利用する手順も紹介しています。画面のURLか、QRコードから記事をご覧ください。",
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
