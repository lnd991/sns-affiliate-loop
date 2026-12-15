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

SLUG = "video-edit-pc-longform"
CATEGORY = "device"
ARTICLE_URL = "https://lnd991.github.io/sns-affiliate-loop/2026/12/09/iteration-074-video-edit-pc/"
ARTICLE_PATH = "C:/Users/chi/Downloads/loop/docs/_posts/2026-12-09-iteration-074-video-edit-pc.md"
AFFILIATE_URL = "https://px.a8.net/svt/ejp?a8mat=4BIGBC+DXB04Y+4U56+5ZMCH"
HERO_TOPIC = "desk"
DARK_TEXT = "#1F2937"
LIGHT_ACCENT = vr.accent_for(SLUG)
VARIANT_SALT = 0

# (scene fields, narration segment, presenter label or None to hide character)
ITEMS = [
    (
        {"type": "hero_title", "text": "動画編集PCの要件確認", "subtitle": "公式システム要件とOSサポートから判断する"},
        "動画編集に使うパソコンの要件確認を、公式のシステム要件から判断する方法で詳しく解説します。買ってから分かるのではなく、購入前に確認することが大切です。",
        "こんにちは！",
    ),
    (
        {"type": "comparison", "title": "買ってからでは遅い", "leftLabel": "買ってから確認", "leftValue": "動かない・サポート終了に気づく", "rightLabel": "購入前に確認", "rightValue": "公式要件とOSサポートを先に見る"},
        "動画編集は、パソコンを買ってから要件を確認すると、動かない・遅い・サポートが終わっている、という事態になりかねません。だから使う編集ソフトとOSを先に確認します。",
        None,
    ),
    (
        {"type": "callout", "callout_type": "info", "title": "公式のシステム要件を確認", "text": "対応OSと最低スペックは編集ソフトの公式サイトで確認"},
        "一つ目の確認は、使う編集ソフトの公式サイトで対応OSと最低スペックを確認することです。ここが判断の土台になります。",
        "公式要件が土台です",
    ),
    (
        {"type": "callout", "callout_type": "tip", "title": "対応OSの確認例", "text": "DaVinci ResolveはWindows 11等が対応OSとして示されている"},
        "例えばBlackmagic DesignのDaVinci Resolveでは、Windows 10 Creators UpdateやWindows 11が対応OSとして示されています。ソフトごとに公式ページで確認しましょう。",
        "公式ページで確認します",
    ),
    (
        {"type": "text_card", "text": "使うソフトを決めて公式要件を開く"},
        "まずは使うソフトを決めて、公式のシステム要件を開きます。製品ページのスペック表が確認場所です。",
        "まず公式要件を開きます",
    ),
    (
        {"type": "callout", "callout_type": "warning", "title": "Windows 10のサポート終了", "text": "Windows 10は2025年10月14日にサポート終了。Windows 11を基本とする"},
        "二つ目はOSのサポート状況です。MicrosoftはWindows 10のサポートを2025年10月14日に終了し、Windows 11を基本としています。",
        "サポート終了を確認します",
    ),
    (
        {"type": "callout", "callout_type": "info", "title": "業務用PCはサポート中のOSを選ぶ", "text": "サポート終了済みのOSを前提にしない"},
        "業務で動画編集を行うパソコンでは、対応するOSを選ぶ必要があります。サポートが終了したOSを前提にしないことが大切です。",
        "サポート中のOSを選びます",
    ),
    (
        {"type": "comparison", "title": "最小要件は下限でしかない", "leftLabel": "公式の最小要件", "leftValue": "動作するための下限", "rightLabel": "用途に合わせた構成", "rightValue": "作業内容に応じてスペックを増やす"},
        "公式の最小要件は、あくまで動作するための下限です。動画編集で使うメモリやストレージ、グラフィックスの要件は作業内容によって変わります。",
        None,
    ),
    (
        {"type": "callout", "callout_type": "tip", "title": "作業内容で要件は変わる", "text": "メモリ・ストレージ・グラフィックスは用途で変わる"},
        "扱う映像の画質や量、使うエフェクトが増えるほど、最小要件だけでは余裕が足りない場合があります。用途から逆算して見積もりましょう。",
        "用途から逆算します",
    ),
    (
        {"type": "callout", "callout_type": "info", "title": "増強の見積もり", "text": "最小要件からの増強が必要かどうかを見積もる"},
        "メモリやストレージの余裕、グラフィックスの性能は、作業内容に合わせて増強が必要かどうかを見積もります。",
        "増強を見積もります",
    ),
    (
        {"type": "callout", "callout_type": "warning", "title": "中古PCでも両方を確認", "text": "OSのサポート終了とソフト要件の両方を確認する"},
        "中古パソコンを動画編集に使う場合も、OSのサポート終了とソフト要件の両方を確認します。ここは新品でも中古でも同じです。",
        "中古でも両方確認です",
    ),
    (
        {"type": "callout", "callout_type": "info", "title": "購入前に互換性を確認", "text": "候補PCのOSと編集ソフトの公式要件が合うか見る"},
        "購入前に互換性を確認します。候補のパソコンのOSと、使う編集ソフトの公式要件が合っているかを見ます。",
        "互換性を確認します",
    ),
    (
        {"type": "callout", "callout_type": "tip", "title": "保証と返品をセットで確認", "text": "要件に合わない場合の扱いを買う前に知っておく"},
        "保証と返品の条件もセットで確認します。要件に合わない場合にどうできるかを、買う前に知っておきましょう。",
        "保証と返品を確認します",
    ),
    (
        {"type": "text_card", "text": "確認は順番が大切"},
        "購入前の確認は順番が大切です。候補を絞る前に、決まった順で確認します。",
        "順番に確認していきます",
    ),
    (
        {"type": "callout", "callout_type": "info", "title": "手順1：公式要件で確認", "text": "対応OSと最低要件を公式システム要件で確認する"},
        "手順の一つ目は、使う編集ソフトの公式システム要件で、対応OSと最低要件を確認することです。",
        "手順1は公式要件です",
    ),
    (
        {"type": "callout", "callout_type": "warning", "title": "手順2：OSサポートを確認", "text": "サポート終了済みのOSを前提にしない"},
        "手順の二つ目は、OSのサポート状況を確認し、サポート終了済みのOSを前提にしないことです。",
        "手順2はOSサポートです",
    ),
    (
        {"type": "callout", "callout_type": "tip", "title": "手順3：増強を見積もる", "text": "作業内容に合わせて最小要件からの増強を見積もる"},
        "手順の三つ目は、作業内容に合わせて、最小要件からの増強が必要かどうかを見積もることです。",
        "手順3は増強の見積りです",
    ),
    (
        {"type": "stat_card", "stat": "4項目", "subtitle": "公式要件／OSサポート／増強見積もり／保証と返品"},
        "手順の四つ目は、中古パソコンの場合は互換性に加えて、保証と返品の条件を購入前に確認することです。公式要件、OSサポート、増強の見積もり、保証と返品の四点が確認項目です。",
        "まとめは4項目です",
    ),
    (
        {"type": "callout", "callout_type": "tip", "title": "関連記事も参考に", "text": "PCのアップデートと保守・中古PCの記事も紹介しています"},
        "ブログ記事では関連して、在宅ワークのパソコンのアップデートと保守や、中古パソコンを業務に使う前の記事も紹介しています。合わせてご覧ください。",
        "関連記事もご覧ください",
    ),
    (
        {"type": "callout", "callout_type": "info", "title": "記事で詳しく確認", "text": "購入前の確認リストをまとめた記事も用意しています"},
        "ブログ記事では購入前の確認リストをまとめています。動画のあとに紹介するリンクから、ぜひ記事もご覧ください。",
        "記事もぜひご覧ください",
    ),
    (
        {"type": "pr_endcard", "title": "ブログ記事で詳しく解説", "subtitle": "動画編集PCの要件確認と、記事で紹介しているPC関連サービスをまとめています", "url": ARTICLE_URL, "qrImage": "qr/video-edit-pc-article.png", "disclosure": "※この動画にはアフィリエイト広告を含みます。商品リンクは記事と概要欄に掲載しています。"},
        "最後に、広告のお知らせです。この動画の元になったブログ記事では、動画編集に使うパソコン選びに役立つ情報も紹介しています。画面のURLか、QRコードから記事をご覧ください。",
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
