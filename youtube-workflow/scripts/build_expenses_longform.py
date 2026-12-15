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

SLUG = "home-office-expenses-longform"
CATEGORY = "business"
ARTICLE_URL = "https://lnd991.github.io/sns-affiliate-loop/2026/12/09/iteration-070-home-office-expenses/"
ARTICLE_PATH = "C:/Users/chi/Downloads/loop/docs/_posts/2026-12-09-iteration-070-home-office-expenses.md"
AFFILIATE_URL = "https://px.a8.net/svt/ejp?a8mat=4BIO5A+A1E4Z6+35XE+609HU"
HERO_TOPIC = "shelf"
DARK_TEXT = "#1F2937"
LIGHT_ACCENT = vr.accent_for(SLUG)
VARIANT_SALT = 0

# (scene fields, narration segment, presenter label or None to hide character)
ITEMS = [
    (
        {"type": "hero_title", "text": "在宅ワークの経費", "subtitle": "PC・デスク・通信費をどこまで計上できるか"},
        "在宅ワークの経費はどこまで計上できるのか、詳しく解説します。判断の軸は業務に必要だったかどうかです。",
        "こんにちは！経費の扱いを解説します",
    ),
    (
        {"type": "comparison", "title": "自宅の費用は生活と仕事が混ざる", "leftLabel": "家事関連費", "leftValue": "家賃・通信費など按分の対象", "rightLabel": "業務だけの費用", "rightValue": "直接必要な部分だけ経費に"},
        "在宅ワークの費用は、生活と仕事が混ざります。家賃や通信費のように両方にかかわる費用は、業務上直接必要だったことが区分できる部分だけが必要経費になります。",
        None,
    ),
    (
        {"type": "callout", "callout_type": "info", "title": "必要経費の基本", "text": "業務上の費用は債務が確定した年に計上する"},
        "まず必要経費の基本です。事業所得などの金額を計算するとき必要経費に算入できるのは、総収入に対応する売上原価その他直接要した費用と、その年に生じた販売費や一般管理費などの業務上の費用です。金額はその年に債務が確定したものが対象になります。",
        "必要経費の基本からです",
    ),
    (
        {"type": "callout", "callout_type": "tip", "title": "家事関連費は按分する", "text": "業務上直接必要な部分だけを按分する"},
        "家賃、水道光熱費、通信費など生活と業務の両方にかかわる費用は家事関連費です。必要経費になるのは、取引の記録などに基づいて業務遂行上直接必要だったことが明らかに区分できる部分だけです。",
        "按分できる部分だけです",
    ),
    (
        {"type": "callout", "callout_type": "info", "title": "按分の根拠を残す", "text": "利用時間や専用区画の面積など根拠を記録する"},
        "通信費なら利用時間や回線の用途、家賃なら専用区画の面積など、按分の根拠を残します。根拠が残っているかどうかが、判断を左右します。",
        "根拠を残すのが大切です",
    ),
    (
        {"type": "stat_card", "stat": "10万円未満", "subtitle": "全額を必要経費にできる場合がある"},
        "備品の扱いは金額で変わります。使用可能期間が一年未満のもの、または取得価額が10万円未満のものは、取得した金額の全額を業務の用に供した年分の必要経費にできます。",
        "10万円未満は全額の場合も",
    ),
    (
        {"type": "callout", "callout_type": "tip", "title": "デスク周りの小物も対象になり得る", "text": "安価な周辺機器は少額資産の扱いが使える場合がある"},
        "デスク周りの小物や安価な周辺機器は、この扱いが使える場合があります。まずは金額と使用期間の見通しを確認しましょう。",
        "小物も確認しておきます",
    ),
    (
        {"type": "comparison", "title": "金額で扱いが変わる", "leftLabel": "10万円未満", "leftValue": "全額を必要経費にできる場合", "rightLabel": "10万円以上", "rightValue": "減価償却や特例の対象になり得る"},
        "10万円未満なら全額を経費にできる場合がありますが、10万円以上は減価償却や特例の対象になり得ます。PCやデスクの扱いは金額で変わります。",
        None,
    ),
    (
        {"type": "callout", "callout_type": "info", "title": "10万円以上の減価償却", "text": "10万円以上20万円未満は3分の1を3年間にわたって計上"},
        "10万円以上20万円未満の減価償却資産は、一定の要件のもとで、取得価額の合計額の3分の1を3年間にわたって必要経費にできます。",
        "償却の扱いも確認します",
    ),
    (
        {"type": "callout", "callout_type": "tip", "title": "青色申告の特例", "text": "要件を満たせば年間300万円に達するまでその年の経費にできる場合がある"},
        "さらに一定の要件を満たす青色申告者は、10万円以上40万円未満の減価償却資産について、年間300万円に達するまで取得価額をその年の必要経費にできる特例があります。取得時期によって対象範囲が変わる点にも注意しましょう。",
        "特例の対象範囲を見ます",
    ),
    (
        {"type": "callout", "callout_type": "warning", "title": "判断は取得時期と申告方法で変わる", "text": "PC・デスク・椅子の扱いは取得価額と時期で変わる"},
        "PC、デスク、椅子がどの扱いになるかは、取得価額と取得時期、申告方法で変わります。判断が分かれる場合は、税務署や税理士に確認しましょう。",
        "迷ったら専門家に確認を",
    ),
    (
        {"type": "text_card", "text": "記録は購入した月に残す"},
        "経費の土台は記録です。確定申告の前にまとめて整理するのではなく、購入した月に記録します。",
        "購入月に記録するのがコツ",
    ),
    (
        {"type": "callout", "callout_type": "info", "title": "記録のセット", "text": "領収書・請求書・購入日・用途・按分の根拠をそろえる"},
        "領収書や請求書、購入日、用途、按分の根拠をセットで残します。現金で買った少額の備品も、業務用と説明できるように記録しておきましょう。",
        "セットで残す習慣を",
    ),
    (
        {"type": "callout", "callout_type": "info", "title": "インボイス制度", "text": "仕入税額控除には原則インボイスの保存が必要"},
        "インボイス制度は2023年10月1日から始まりました。仕入税額控除を受けるには、原則としてインボイスの保存が必要です。",
        "インボイス保存を確認します",
    ),
    (
        {"type": "callout", "callout_type": "tip", "title": "保存が不要なケースと経過措置", "text": "簡易課税など保存不要の場合や経過措置がある"},
        "簡易課税制度や2割特例、3割特例を使う場合など、保存が不要となるケースもあります。令和13年9月末までは、インボイスがなくても一定割合を控除できる経過措置があります。",
        "特例の有無を確認します",
    ),
    (
        {"type": "comparison", "title": "記録のタイミングで差が出る", "leftLabel": "後からまとめる", "leftValue": "探す手間と説明不足になりやすい", "rightLabel": "購入月に記録する", "rightValue": "根拠がそろって説明しやすい"},
        "後からまとめて整理すると、根拠を探す手間がかかります。購入した月に記録しておくと、説明しやすくなります。",
        None,
    ),
    (
        {"type": "progress_bar", "title": "経費判断チェック", "progress": 100, "progressLabel": "必要経費／按分／少額資産／償却・特例／インボイス", "progressColor": LIGHT_ACCENT},
        "必要経費の範囲、按分の根拠、少額資産、償却と特例、インボイスの保存を確認できれば、経費処理の土台はそろいます。",
        None,
    ),
    (
        {"type": "text_card", "text": "業務に必要だったかで判断する"},
        "在宅ワークの経費は、業務に必要だったかで判断します。生活と混ざる費用こそ、区分と根拠を残すことが大切です。",
        "必要だったかで判断します",
    ),
    (
        {"type": "callout", "callout_type": "tip", "title": "関連記事も参考に", "text": "請求書とインボイス制度・労働時間管理の記事も用意しています"},
        "ブログ記事では関連して、請求書とインボイス制度の実務や、テレワークの労働時間管理の記事も紹介しています。合わせてご覧ください。",
        "関連記事もご覧ください",
    ),
    (
        {"type": "pr_endcard", "title": "ブログ記事で詳しく解説", "subtitle": "経費処理の4点と、記事で紹介している会計ソフトをまとめています", "url": ARTICLE_URL, "qrImage": "qr/expenses-article.png", "disclosure": "※この動画にはアフィリエイト広告を含みます。商品リンクは記事と概要欄に掲載しています。"},
        "最後に、広告のお知らせです。この動画の元になったブログ記事では、おすすめの会計ソフトも紹介しています。画面のURLか、QRコードから記事をご覧ください。",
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
