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

SLUG = "video-school-checklist-longform"
CATEGORY = "learn"
ARTICLE_URL = "https://lnd991.github.io/sns-affiliate-loop/2026/12/09/iteration-069-video-school-checklist/"
ARTICLE_PATH = "C:/Users/chi/Downloads/loop/docs/_posts/2026-12-09-iteration-069-video-school-checklist.md"
AFFILIATE_URL = "https://px.a8.net/svt/ejp?a8mat=4BIGBC+EQH8S2+4LJQ+5ZMCH"
HERO_TOPIC = "sky"
DARK_TEXT = "#1F2937"
LIGHT_ACCENT = vr.accent_for(SLUG)
VARIANT_SALT = 0

# (scene fields, narration segment, presenter label or None to hide character)
ITEMS = [
    (
        {"type": "hero_title", "text": "動画編集スクール申込み前確認", "subtitle": "表示・返品・解約・追加費用の5項目"},
        "動画編集スクールを申し込む前に確認したい五つの項目を、詳しく解説します。申込ボタンを押す前に、表示と条件の確認を済ませましょう。",
        "こんにちは！申込み前の5項目です",
    ),
    (
        {"type": "text_card", "text": "申込ボタンを押す前に確認を決める"},
        "動画編集を学ぶ方法は、独学、書籍、オンライン講座、スクールなどさまざまです。講座は申込み後の解約や返金でトラブルになりやすいため、申込ボタンを押す前に確認する項目を決めておきます。",
        "押す前に決めておきます",
    ),
    (
        {"type": "comparison", "title": "表示は広告と最終確認画面の両方で見る", "leftLabel": "広告ページ", "leftValue": "価格・支払条件・提供時期・解約条件", "rightLabel": "最終確認画面", "rightValue": "分量と事項を表示し誤認防止"},
        "通信販売の広告では、役務の対価、支払の時期と方法、役務の提供時期、申込みの撤回や解除に関する事項などの表示が義務づけられています。最終確認画面でも分量とこれらの事項を表示し、誤認させる表示をしてはなりません。",
        None,
    ),
    (
        {"type": "callout", "callout_type": "info", "title": "項目1：法律で求められる表示", "text": "特定商取引法が定める表示事項を確認する"},
        "一つ目の確認項目は、法律で求められている表示です。特定商取引法では、通信販売の広告に表示すべき事項が定められています。まず講座のページで探してみましょう。",
        "表示事項を確認します",
    ),
    (
        {"type": "callout", "callout_type": "tip", "title": "まずページで探す", "text": "事業者名・連絡先・価格・支払条件・提供時期・解約条件"},
        "講座のページに、事業者名や連絡先、価格、支払条件、提供時期、解約条件が書かれているか確認します。見つからない場合は、申し込む前に問い合わせて回答を保存しましょう。",
        "見つからなければ質問します",
    ),
    (
        {"type": "callout", "callout_type": "info", "title": "項目2：返品ではなく解約条件", "text": "途中解約の可否・違約金・返金の範囲・連絡方法を確認"},
        "二つ目は返品・解約の条件です。役務の講座では返品ではなく解約条件が問題になります。途中解約の可否、違約金、返金の範囲、解約の連絡方法を契約前に確認します。",
        "解約条件を契約前に確認",
    ),
    (
        {"type": "callout", "callout_type": "warning", "title": "返品特約の表示ルール", "text": "返品の可否・条件・送料負担を認識できるように表示"},
        "返品特約を広告に表示する場合は、返品の可否、返品の条件、返品に係る送料負担を、消費者が容易に認識できるように表示する必要があります。消費者庁のガイドラインで定められています。",
        "表示の仕方も確認します",
    ),
    (
        {"type": "comparison", "title": "契約前に分かるかで変わる", "leftLabel": "契約前の確認", "leftValue": "解約・返金・追加費用が分かる", "rightLabel": "申込み後の確認", "rightValue": "条件が分からず慌てやすい"},
        "契約前に条件が分かれば、申し込んでから慌てることが減ります。解約や返金の条件ほど、後回しにしやすい項目です。",
        None,
    ),
    (
        {"type": "callout", "callout_type": "info", "title": "項目3：教材とサポートの範囲", "text": "動画数・視聴期限・質問回数と期間・添削の有無を確認"},
        "三つ目は教材とサポートの範囲です。動画の本数、視聴期限、質問対応の回数と期間、添削の有無を確認します。",
        "サポート範囲を確認します",
    ),
    (
        {"type": "callout", "callout_type": "tip", "title": "記録に残っているかを見る", "text": "口頭だけで受けず申込ページや契約書で確認する"},
        "説明を口頭だけで受けず、申込ページや契約書に残っているかを見ます。サポートが期間限定なら、学習の進め方も合わせて計画しましょう。",
        "記録で確認するのが確実です",
    ),
    (
        {"type": "stat_card", "stat": "5項目", "subtitle": "表示／解約条件／教材・サポート／追加費用／実績の根拠"},
        "ここまでの確認項目は、表示、解約条件、教材とサポートの範囲です。残りの二つ、追加費用と実績表示の見方も見ていきましょう。",
        "残り2項目も確認します",
    ),
    (
        {"type": "callout", "callout_type": "info", "title": "項目4：表示価格以外の費用", "text": "入会金・教材費・試験料・機材やソフトの費用を確認"},
        "四つ目は表示価格以外の費用です。入会金、教材費、認定試験の受験料、必要な機材やソフトの費用を確認します。",
        "追加費用を確認します",
    ),
    (
        {"type": "callout", "callout_type": "warning", "title": "分割と月額の確認", "text": "分割は総額と手数料、月額は最低利用期間と更新条件"},
        "分割払いの場合は総額と手数料を表示価格と別に確認します。月額制の講座は、最低利用期間と更新条件も確認しましょう。",
        "総額と更新条件を見ます",
    ),
    (
        {"type": "comparison", "title": "表示価格と総額は別で見る", "leftLabel": "表示価格", "leftValue": "講座料金の表示額", "rightLabel": "支払総額", "rightValue": "入会金・教材費・手数料を含む"},
        "表示価格は講座料金の表示額です。入会金や教材費、手数料まで含めた支払総額とは別で確認しましょう。",
        None,
    ),
    (
        {"type": "callout", "callout_type": "info", "title": "項目5：実績・成果の表示", "text": "「稼げる」「必ず案件が取れる」表現の根拠を確認"},
        "五つ目は実績・成果の表示です。「稼げる」「必ず案件が取れる」といった表現は、根拠を確認できるかを見ます。",
        "成果表現の根拠を見ます",
    ),
    (
        {"type": "callout", "callout_type": "warning", "title": "誤認させる広告の禁止", "text": "著しく優良・有利だと誤認させる表示は禁止されている"},
        "特定商取引法は、商品の性能や役務の内容について、実際より著しく優良または有利だと誤認させる広告を禁止しています。受講者の作品や実績は、本人の許諾と確認方法があるかを見ましょう。",
        "誤認表示でないか見ます",
    ),
    (
        {"type": "text_card", "text": "見つからない項目は質問して残す"},
        "見つからない項目は、申し込む前に質問し、回答をメールなどで残します。講座選びは内容の好みだけでなく、契約条件の確認が半分手間です。",
        "質問して記録を残します",
    ),
    (
        {"type": "callout", "callout_type": "info", "title": "困ったときの相談先", "text": "国民生活センターや地域の消費生活センターに相談できる"},
        "困ったときは、国民生活センターや地域の消費生活センターに相談できます。契約の前に確認を重ねることが、トラブル回避につながります。",
        "相談先も覚えておきます",
    ),
    (
        {"type": "progress_bar", "title": "申込前チェックの進み具合", "progress": 100, "progressLabel": "表示／解約条件／教材・サポート／追加費用／実績の根拠", "progressColor": LIGHT_ACCENT},
        "表示、解約条件、教材とサポート、追加費用、成果表現の根拠を確認できれば、申込み前の点検はそろいます。",
        None,
    ),
    (
        {"type": "callout", "callout_type": "tip", "title": "関連記事も参考に", "text": "副業の情報収集や情報管理の記事も用意しています"},
        "ブログ記事では関連して、副業の情報収集と市場調査や、情報管理と知識管理の記事も紹介しています。合わせてご覧ください。",
        "関連記事もご覧ください",
    ),
    (
        {"type": "pr_endcard", "title": "ブログ記事で詳しく解説", "subtitle": "申込み前確認の5項目と、記事で紹介している講座をまとめています", "url": ARTICLE_URL, "qrImage": "qr/school-article.png", "disclosure": "※この動画にはアフィリエイト広告を含みます。商品リンクは記事と概要欄に掲載しています。"},
        "最後に、広告のお知らせです。この動画の元になったブログ記事では、おすすめの動画編集講座も紹介しています。画面のURLか、QRコードから記事をご覧ください。",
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
