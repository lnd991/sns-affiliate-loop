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

SLUG = "earphone-checklist-longform"
CATEGORY = "device"
ARTICLE_URL = "https://lnd991.github.io/sns-affiliate-loop/2026/12/11/earphone-checklist/"
ARTICLE_PATH = "C:/Users/chi/Downloads/loop/docs/_posts/2026-12-11-earphone-checklist.md"
AFFILIATE_URL = "https://www.amazon.co.jp/dp/B0H5HWVP58/?tag=loopbg-22"
HERO_TOPIC = "connector"
DARK_TEXT = "#1F2937"
LIGHT_ACCENT = vr.accent_for(SLUG)
VARIANT_SALT = 0

# (scene fields, narration segment, presenter label or None to hide character)
ITEMS = [
    (
        {"type": "hero_title", "text": "イヤホン導入前確認", "subtitle": "装着のしやすさと保管の6項目チェック"},
        "イヤホンを買う前に確認したい六つの項目を、詳しく解説します。長時間使うものだからこそ、耳に合うかどうかが大切です。",
        "こんにちは！6項目を詳しく見ます",
    ),
    (
        {"type": "callout", "callout_type": "info", "title": "装着のしやすさ", "text": "耳に入れたときに痛くないかを確認する"},
        "一つ目は装着のしやすさです。耳に入れたときに痛くないかを、購入前に確認します。ここが合わないと、毎日使う道具として続きません。",
        "まずは装着感の確認です",
    ),
    (
        {"type": "text_card", "text": "長時間の使い心地で選ぶ"},
        "オンライン会議や動画視聴で音を聞くとき、イヤホンは耳に合うかどうかで長時間の使い心地が変わります。短時間で判断せず、長く使う場面を想像して選びましょう。",
        "長時間の使い心地が大事です",
    ),
    (
        {"type": "comparison", "title": "接続方法は使い方で決める", "leftLabel": "ケーブル", "leftValue": "端子の形と接続を確認", "rightLabel": "無線", "rightValue": "接続方法と給電を確認"},
        "二つ目は、ケーブルか無線かという接続方法です。どちらを選ぶかで、確認する項目が変わります。",
        None,
    ),
    (
        {"type": "callout", "callout_type": "info", "title": "端子の形と接続方法", "text": "使う機器の端子と合うか先に確かめる"},
        "ケーブルタイプは、使う機器の端子の形と合わせて確認します。装着のしやすさと端子の形を先に確かめると、選びやすくなります。",
        "端子が合うか先に確認",
    ),
    (
        {"type": "callout", "callout_type": "tip", "title": "イヤーピースの大きさ", "text": "替えの大きさが付いているか確認する"},
        "三つ目はイヤーピースの大きさです。替えの大きさが付いているかどうかを確認しておくと、耳に合わないときの調整ができます。",
        "替えの有無を確認します",
    ),
    (
        {"type": "callout", "callout_type": "warning", "title": "痛いときは大きさを変える", "text": "付けていて痛ければイヤーピースを交換する"},
        "導入後に付けて試して耳が痛いときは、イヤーピースの大きさを変えます。大きさを変えるだけで、使い心地が変わることもあります。",
        "痛いときは交換します",
    ),
    (
        {"type": "callout", "callout_type": "info", "title": "マイクの有無", "text": "通話に使うかどうかを先に決めておく"},
        "四つ目はマイクの有無です。通話に使うかどうかが決まっている場合は、マイク付きかどうかを購入前に確認しておきましょう。",
        "マイクは使い方で決めます",
    ),
    (
        {"type": "comparison", "title": "マイクの要否", "leftLabel": "マイクあり", "leftValue": "会議・通話で使う場合", "rightLabel": "マイクなし", "rightValue": "聞くことが中心の場合"},
        "会議や通話で使うならマイク付きを、聞くことが中心ならマイクの有無にこだわらなくても構いません。使い方に合わせて選べます。",
        None,
    ),
    (
        {"type": "callout", "callout_type": "info", "title": "保管方法", "text": "ケースにしまう方法が分かるか確認する"},
        "五つ目は保管方法です。ケースにしまう方法が分かるかを確認しておくと、持ち運びや置き場所で困りにくくなります。",
        "保管の仕方も確認します",
    ),
    (
        {"type": "callout", "callout_type": "warning", "title": "導入後は付けて試す", "text": "しばらく付けて耳の痛みとケーブルの張りを見る"},
        "買ったら終わりではありません。導入後は、付けてしばらく試す確認が大切です。",
        "付けて試す確認も忘れずに",
    ),
    (
        {"type": "callout", "callout_type": "tip", "title": "耳の痛みをチェック", "text": "しばらく付けて耳が痛くならないかを見る"},
        "付けてからしばらく試して、耳が痛くならないかを見ます。長時間の会議に耐えられるかどうかも、この段階で確認できます。",
        "痛みが出ないか見ます",
    ),
    (
        {"type": "callout", "callout_type": "warning", "title": "ケーブルの張りを見る", "text": "引っ張られないか確認し張るときはゆるめる"},
        "ケーブルタイプの場合は、ケーブルが引っ張られないかも見ます。ケーブルが張るときは、留め方をゆるめるなどの調整をします。",
        "張り具合も見直します",
    ),
    (
        {"type": "stat_card", "stat": "6項目", "subtitle": "装着感／接続方法／イヤーピース／マイク／保管／料金条件"},
        "導入前の六項目を確認できれば、あとは付けて試す段階です。順番に確認しておくと、選びやすくなります。",
        None,
    ),
    (
        {"type": "progress_bar", "title": "導入前確認の進み具合", "progress": 100, "progressLabel": "6項目を確認できたか", "progressColor": LIGHT_ACCENT},
        "まとめると確認項目は六つです。装着感、接続方法、イヤーピースの大きさ、マイクの有無、保管方法、料金条件です。",
        "6項目を覚えておきます",
    ),
    (
        {"type": "callout", "callout_type": "info", "title": "料金条件", "text": "料金の表示方法と実際の支払総額が分かるか確認"},
        "六つ目は料金条件です。料金の表示方法と、実際の支払総額が分かるかを確認します。表示価格だけで判断しないことが大切です。",
        "料金は総額で確認します",
    ),
    (
        {"type": "comparison", "title": "確認するのは前と後で違う", "leftLabel": "購入前の確認", "leftValue": "装着感・接続・保管・料金", "rightLabel": "導入後の確認", "rightValue": "痛みとケーブルの張り"},
        "購入前は六項目の確認、導入後は付けて試す確認です。前と後で見る項目が違うことを押さえておきましょう。",
        None,
    ),
    (
        {"type": "callout", "callout_type": "info", "title": "頭に掛けるタイプなら", "text": "ヘッドホンの導入前確認も参考になる"},
        "頭に掛けるタイプを選ぶ場合は、ヘッドホンの導入前確認の記事も参考になります。耳への当たり方が違うので、種類に合わせて確認しましょう。",
        "タイプ別の確認もあります",
    ),
    (
        {"type": "callout", "callout_type": "tip", "title": "音を机から出す方法も", "text": "PCスピーカーという選択肢もある"},
        "音を机から出す方法は、PCスピーカーの導入前確認も参考になります。使う場面に合わせて、音の出し方を選ぶこともできます。",
        "スピーカーも選択肢です",
    ),
    (
        {"type": "text_card", "text": "買う前に6項目を確認"},
        "六項目を確認してから買えば、耳に合わないイヤホンを避けやすくなります。装着感と接続方法を先に押さえることが近道です。",
        "買う前の確認が大切です",
    ),
    (
        {"type": "callout", "callout_type": "tip", "title": "記事で詳しく確認", "text": "確認項目を表にまとめた記事も用意しています"},
        "ブログ記事では確認項目を表にまとめています。動画のあとに紹介するリンクから、ぜひ記事もご覧ください。",
        "記事もぜひご覧ください",
    ),
    (
        {"type": "pr_endcard", "title": "ブログ記事で詳しく解説", "subtitle": "イヤホン導入前確認の6項目と、記事で紹介しているおすすめイヤホンをまとめています", "url": ARTICLE_URL, "qrImage": "qr/earphone-article.png", "disclosure": "※この動画にはアフィリエイト広告を含みます。商品リンクは記事と概要欄に掲載しています。"},
        "最後に、広告のお知らせです。この動画の元になったブログ記事では、おすすめのイヤホンも紹介しています。画面のURLか、QRコードから記事をご覧ください。",
        None,
    ),
]


def main() -> None:
    proj = ROOT / "projects" / "blog-videos" / SLUG
    assets = proj / "assets"
    assets.mkdir(parents=True, exist_ok=True)

    video = {"slug": SLUG, "segments": [seg for _, seg, _ in ITEMS]}
    # Reuse existing segment WAVs when present (same ITEMS) to avoid
    # re-synthesizing on template tweaks.
    seg_paths = [assets / f"seg{i}.wav" for i in range(1, len(ITEMS) + 1)]
    if all(p.exists() for p in seg_paths) and (assets / "narration-ja.wav").exists():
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
        "variation": vr.variation_record(SLUG, VARIANT_SALT, category=CATEGORY),
        **timing,
    }
    (proj / "meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8")
    print("props:", props_path)
    print(f"total={total}s ({total / 60:.2f} min), scenes={len(cuts)}, music={variant['music_track']}")
    print("characters:", [o.get("character") for o in overlays])


if __name__ == "__main__":
    main()
