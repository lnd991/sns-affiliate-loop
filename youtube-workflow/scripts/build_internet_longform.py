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

SLUG = "home-internet-line-longform"
CATEGORY = "network"
ARTICLE_URL = "https://lnd991.github.io/sns-affiliate-loop/2026/12/09/iteration-068-home-internet-line/"
ARTICLE_PATH = "C:/Users/chi/Downloads/loop/docs/_posts/2026-12-09-iteration-068-home-internet-line.md"
AFFILIATE_URL = "https://px.a8.net/svt/ejp?a8mat=4BIGBC+FG2VSI+50+6MC8W1"
HERO_TOPIC = "connector"
DARK_TEXT = "#1F2937"
LIGHT_ACCENT = vr.accent_for(SLUG)
VARIANT_SALT = 0

# (scene fields, narration segment, presenter label or None to hide character)
ITEMS = [
    (
        {"type": "hero_title", "text": "光回線を申し込む前に確認する4点", "subtitle": "提供エリア・総額・工事・実速度"},
        "自宅の光回線を申し込む前に確認する四点を、詳しく解説します。比較サイトの月額だけを見て決めると、開通日や実際の速度で想定が外れることがあります。",
        "こんにちは！",
    ),
    (
        {"type": "comparison", "title": "月額だけで決めると想定が外れる", "leftLabel": "月額だけの比較", "leftValue": "開通日や実速度が見えない", "rightLabel": "4点を先に確認", "rightValue": "条件と総額がそろう"},
        "在宅ワークでは回線が止まると仕事が止まります。だから月額だけでなく、提供エリア、総額、工事の日程、速度表示の前提まで確認します。",
        None,
    ),
    (
        {"type": "callout", "callout_type": "info", "title": "項目1：提供エリアを確認", "text": "利用する住所で提供可能か確認してから申し込む"},
        "一つ目の確認項目は提供エリアです。NTT東日本の申込ページでは、利用する住所で提供可能かを確認してから申し込みへ進みます。",
        "住所で提供可能か確認します",
    ),
    (
        {"type": "callout", "callout_type": "warning", "title": "戸建てか集合住宅か", "text": "プランが分かれる。賃貸は工事可否と立会い条件を管理会社へ確認"},
        "戸建てと集合住宅ではプランが分かれています。賃貸の場合は、工事の可否や立会いの条件を管理会社や大家に確認しましょう。",
        "賃貸は管理会社へ確認を",
    ),
    (
        {"type": "text_card", "text": "提供エリアに入っているか最初に見る"},
        "申し込みの前に、住所が提供エリアに入っているかどうかを最初に確認します。ここが確認できていないと、ほかの条件も比べられません。",
        "最初にエリア確認です",
    ),
    (
        {"type": "callout", "callout_type": "info", "title": "項目2：プロバイダ込みの総額", "text": "回線月額にプロバイダ料と初期費用を足して比べる"},
        "二つ目はプロバイダ込みの総額です。フレッツ光をインターネット接続に使うにはプロバイダとの契約が別途必要で、プロバイダサービスの月額利用料がかかります。光回線の月額にプロバイダ料を足し、初期費用も含めた総額で比較しましょう。",
        "総額で比べます",
    ),
    (
        {"type": "comparison", "title": "月額と総額は別で見る", "leftLabel": "回線の月額", "leftValue": "プロバイダ料は別途かかる場合がある", "rightLabel": "支払総額", "rightValue": "初期費用とプロバイダ料を含める"},
        "回線の月額だけでは総額は見えません。プロバイダ料と初期費用を含めた総額で比べることが大切です。",
        None,
    ),
    (
        {"type": "callout", "callout_type": "tip", "title": "キャンペーンの条件を確認", "text": "割引の適用期間と条件を負担合計とあわせて見る"},
        "キャンペーンの割引は、適用期間と条件を確認します。割引後の月額だけでなく、期間中の負担合計で見ましょう。",
        "割引期間も確認します",
    ),
    (
        {"type": "callout", "callout_type": "info", "title": "項目3：開通工事と日程", "text": "工事日は希望どおりとは限らない。逆算して余裕を持つ"},
        "三つ目は開通工事と日程です。申し込み後の流れには開通工事があります。工事日は希望どおりに決まるとは限らないため、仕事を始める日から逆算して余裕を持たせましょう。",
        "日から逆算して余裕を",
    ),
    (
        {"type": "callout", "callout_type": "warning", "title": "解約日と開通日を重ねない", "text": "引っ越し時は前の回線解約と新しい回線開通の順序を確認"},
        "引っ越しの場合は、前の回線の解約日と新しい回線の開通日が重ならないようにします。順序を先に確認しておきましょう。",
        "順序を先に確認します",
    ),
    (
        {"type": "callout", "callout_type": "info", "title": "項目4：「最大速度」は実測値ではない", "text": "最大1Gbpsなどは技術規格上の最大値"},
        "四つ目は速度表示の前提です。光回線の最大1ギガビーピーエスなどは技術規格上の最大値で、実際の通信速度を示すものではありません。",
        "最大値は規格上の数値です",
    ),
    (
        {"type": "callout", "callout_type": "tip", "title": "機器側の規格も確認", "text": "LANポートが1000BASE-T・ケーブルがカテゴリー5e以上でないと100Mbps超は出ない"},
        "使用する機器も確認します。パソコンのLANポートが1000BASE-Tに対応し、LANケーブルがカテゴリー5e以上でないと、100メガビーピーエスを超える速度は出ません。",
        "機器の規格も確認します",
    ),
    (
        {"type": "callout", "callout_type": "info", "title": "有線LANも選択肢に入れる", "text": "Wi-Fiより有線LANの方が速く安定する"},
        "Wi-Fiより有線LANのほうが速く安定するため、デスクでは有線接続も選択肢に入れましょう。速度は端末の性能や回線の混雑でも変わります。",
        "有線も選択肢に入れます",
    ),
    (
        {"type": "callout", "callout_type": "warning", "title": "切り替えの順序", "text": "新しい回線の開通と接続確認が済むまで現在の回線は解約しない"},
        "切り替えの順序が大切です。新しい回線の開通と接続確認が済むまで、現在の回線は解約しません。",
        "確認まで解約しません",
    ),
    (
        {"type": "callout", "callout_type": "info", "title": "引き継ぎの条件", "text": "メールアドレスや電話番号を引き継ぐ場合は条件と期間を先に確認"},
        "仕事用のメールアドレスや電話番号を引き継ぐ場合は、引き継ぎの条件と期間を先に確認します。",
        "引き継ぎ条件を先に確認",
    ),
    (
        {"type": "callout", "callout_type": "tip", "title": "モバイル回線のバックアップ", "text": "回線障害に備えてモバイル回線を用意しておく"},
        "回線障害に備えて、モバイル回線をバックアップとして用意しておくと、作業を止めずに済みます。",
        "予備回線も用意します",
    ),
    (
        {"type": "stat_card", "stat": "4点", "subtitle": "提供エリア／プロバイダ込み総額／開通工事／実速度の前提"},
        "まとめると確認点は四つです。提供エリアと建物の条件、プロバイダ込みの総額、開通工事の日程、そして最大速度は実測値ではないという前提です。",
        "4点を覚えておきます",
    ),
    (
        {"type": "text_card", "text": "申し込む前に確認メモをそろえる"},
        "住所が提供エリアに入っているか、戸建てか集合住宅か、プロバイダ込みの月額と初期費用、工事日と立会いの要否、現在の回線の解約条件、使用するパソコンのLAN規格まで、メモをそろえてから申し込みましょう。",
        "メモをそろえてから申込みを",
    ),
    (
        {"type": "callout", "callout_type": "tip", "title": "関連記事も参考に", "text": "光回線の乗り換え手順や情報セキュリティ対策も記事で紹介しています"},
        "ブログ記事では関連して、光回線の乗り換えと事務手続きや、在宅ワークの情報セキュリティ対策の記事も紹介しています。合わせてご覧ください。",
        "関連記事もご覧ください",
    ),
    (
        {"type": "callout", "callout_type": "info", "title": "記事で詳しく確認", "text": "申込前の確認メモをまとめた記事も用意しています"},
        "ブログ記事では申込前の確認メモをまとめています。動画のあとに紹介するリンクから、ぜひ記事もご覧ください。",
        "記事もぜひご覧ください",
    ),
    (
        {"type": "pr_endcard", "title": "ブログ記事で詳しく解説", "subtitle": "光回線申込み前の4点と、記事で紹介しているおすすめ回線をまとめています", "url": ARTICLE_URL, "qrImage": "qr/internet-article.png", "disclosure": "※この動画にはアフィリエイト広告を含みます。商品リンクは記事と概要欄に掲載しています。"},
        "最後に、広告のお知らせです。この動画の元になったブログ記事では、おすすめの光回線も紹介しています。画面のURLか、QRコードから記事をご覧ください。",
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
