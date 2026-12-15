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

SLUG = "used-pc-windows11-longform"
CATEGORY = "device"
ARTICLE_URL = "https://lnd991.github.io/sns-affiliate-loop/2026/12/09/iteration-066-used-pc-windows11/"
ARTICLE_PATH = "C:/Users/chi/Downloads/loop/docs/_posts/2026-12-09-iteration-066-used-pc-windows11.md"
AFFILIATE_URL = "https://px.a8.net/svt/ejp?a8mat=4BIGBC+DXB04Y+4U56+5ZMCH"
HERO_TOPIC = "sky"
DARK_TEXT = "#1F2937"
LIGHT_ACCENT = vr.accent_for(SLUG)
VARIANT_SALT = 0

# (scene fields, narration segment, presenter label or None to hide character)
ITEMS = [
    (
        {"type": "hero_title", "text": "中古PCを業務に使う前に", "subtitle": "Windows 11の要件とサポート期限を確認する"},
        "中古パソコンを仕事で使う前に確認する、Windows 11の要件とサポート期限の見方を詳しく解説します。同じ型番でも使える期間が変わることがあります。",
        "こんにちは！",
    ),
    (
        {"type": "comparison", "title": "価格だけで決めない", "leftLabel": "型番と価格だけ", "leftValue": "使える期間が見えない", "rightLabel": "OS期限と要件をセットで確認", "rightValue": "いつまで使えるかが見える"},
        "中古パソコンは同じ型番でも、OSの状態やサポート状況で使える期間が変わります。価格だけで決める前に、OSの期限とWindows 11の要件を確認します。",
        None,
    ),
    (
        {"type": "callout", "callout_type": "warning", "title": "まずサポート期限を見る", "text": "Windows 10のサポートは2025年10月14日に終了。通常の更新は提供されない"},
        "まずサポート期限を見ます。MicrosoftはWindows 10のサポートが2025年10月14日に終了したと案内しています。通常の機能更新やセキュリティ更新は提供されません。",
        "サポート期限を先に見ます",
    ),
    (
        {"type": "callout", "callout_type": "info", "title": "いつまで更新を受けられるか", "text": "延長などの例外は対象と条件が利用形態で異なる"},
        "延長セキュリティ更新などの例外はありますが、対象や条件は利用形態によって異なります。業務で使うなら、購入予定のパソコンがいつまで更新を受けられるかを条件に含めます。",
        "更新期間を条件に入れます",
    ),
    (
        {"type": "text_card", "text": "価格の前にOSの期限と要件を見る"},
        "中古パソコンを選ぶときは、価格の前にOSの期限とWindows 11の要件を確認します。ここが業務で使えるかどうかを決めます。",
        "期限と要件を先に確認です",
    ),
    (
        {"type": "callout", "callout_type": "info", "title": "Windows 11最小要件：CPU", "text": "1GHz以上・2コア以上の64ビット互換プロセッサ（またはSoC）"},
        "Microsoftが公表しているWindows 11の最小要件を確認します。プロセッサは1ギガヘルツ以上で2コア以上、64ビット互換が要件です。",
        "CPU要件を確認します",
    ),
    (
        {"type": "callout", "callout_type": "info", "title": "最小要件：メモリとストレージ", "text": "メモリ4GB以上・ストレージ64GB以上"},
        "メモリは4ギガバイト以上、ストレージは64ギガバイト以上です。これらはインストールできる下限で、実際の作業内容によって必要な量は変わります。",
        "メモリと容量を確認します",
    ),
    (
        {"type": "callout", "callout_type": "tip", "title": "最小要件：UEFIとTPM", "text": "UEFI・セキュアブート対応、TPM 2.0が必要"},
        "ファームウェアはUEFIとセキュアブートに対応し、TPM 2.0が必要です。中古パソコンではこの対応の有無が分かれ目になります。",
        "TPMの対応を確認します",
    ),
    (
        {"type": "callout", "callout_type": "tip", "title": "最小要件：グラフィックスと画面", "text": "DirectX 12以上（WDDM 2.0）と9インチ以上・720p以上画面"},
        "グラフィックスはDirectX 12以上でWDDM 2.0ドライバー対応、ディスプレイは対角9インチ以上で720p以上が要件です。",
        "画面の要件も確認します",
    ),
    (
        {"type": "callout", "callout_type": "warning", "title": "下限を満たすだけでは足りない", "text": "動いても余裕が足りない場合がある。用途で考える"},
        "Windows 11が動いても、動画編集や大量のタブ操作では余裕が足りないことがあります。メモリや画面サイズは用途に応じて考えましょう。",
        "余裕も別に考えます",
    ),
    (
        {"type": "callout", "callout_type": "info", "title": "手順1：型番とCPUを確認", "text": "Windows 11の対応プロセッサか調べる"},
        "中古パソコンの確認手順です。一つ目は型番とCPUを確認し、Windows 11の対応プロセッサかどうか調べることです。",
        "手順1は型番とCPUです",
    ),
    (
        {"type": "callout", "callout_type": "info", "title": "手順2：互換性確認ツール", "text": "Microsoftの互換性確認ツールで要件を満たすか確認"},
        "二つ目は、Microsoftの互換性確認ツールで要件を満たすかどうかを確認することです。",
        "互換性ツールで確認します",
    ),
    (
        {"type": "callout", "callout_type": "tip", "title": "手順3：TPMが有効か確認", "text": "「TPM管理」でTPM 2.0が有効か確認する"},
        "三つ目は、TPM管理でTPM 2.0が有効かどうかを確認することです。対応していても無効な場合があるため、設定画面で見ます。",
        "TPMの有効化を確認します",
    ),
    (
        {"type": "callout", "callout_type": "info", "title": "手順4：容量と増設可否", "text": "メモリとストレージの実容量、増設できるかを確認"},
        "四つ目は、メモリとストレージの実容量と、増設できるかどうかを確認することです。業務で使うなら初期設定とデータ移行の時間も見積もっておきましょう。",
        "容量と増設を確認します",
    ),
    (
        {"type": "callout", "callout_type": "info", "title": "手順5：ライセンスと回復ドライブ", "text": "OSのライセンス形態と回復ドライブの有無を確認"},
        "五つ目は、OSのライセンス形態と回復ドライブの有無を確認することです。購入後に困らないよう、事前に見ておきます。",
        "ライセンスを確認します",
    ),
    (
        {"type": "callout", "callout_type": "warning", "title": "手順6：保証・返品・バッテリー", "text": "保証期間、返品条件、バッテリーの状態を確認する"},
        "六つ目は、保証期間と返品条件、バッテリーの状態を確認することです。中古パソコンは型番・OS・保証・返品条件をセットで確認します。",
        "保証と状態を確認します",
    ),
    (
        {"type": "callout", "callout_type": "tip", "title": "店頭と遠隔購入の違い", "text": "店頭なら設定画面まで起動確認。遠隔購入では記載を控える"},
        "店頭なら設定画面まで起動して確認できます。遠隔購入では、型番・OS・メモリ・ストレージ・保証の記載を控えておきましょう。",
        "記載を控えておきます",
    ),
    (
        {"type": "stat_card", "stat": "6手順", "subtitle": "型番・CPU／互換性／TPM／容量・増設／保証・返品"},
        "まとめると確認手順は六つです。型番とCPU、互換性確認ツール、TPMの有効化、容量と増設可否、ライセンスと回復ドライブ、保証・返品・バッテリーの状態です。",
        "まとめは6手順です",
    ),
    (
        {"type": "callout", "callout_type": "info", "title": "購入後の作業：更新と回復", "text": "Windows Updateを適用し、回復ドライブを作成する"},
        "購入後に必要な作業です。届いたら、まずWindows Updateを適用し、回復ドライブを作成します。業務用のアカウントとデータを移す前に、空き容量とバックアップ先を確認しましょう。",
        "まず更新と回復です",
    ),
    (
        {"type": "callout", "callout_type": "warning", "title": "初期化と管理者を確認", "text": "初期化済みか、管理者が自分だけか。暗号化も業務前に済ませる"},
        "中古パソコンには前の利用者の設定が残っている場合があります。初期化されているか、管理者アカウントが自分だけかを確認します。パスワード管理とディスク暗号化の設定も、業務データを扱う前に済ませましょう。",
        "初期化を確認します",
    ),
    (
        {"type": "callout", "callout_type": "tip", "title": "関連記事も参考に", "text": "動画編集PCの要件確認やPCのアップデートと保守も紹介しています"},
        "ブログ記事では関連して、動画編集に使うパソコンの要件確認や、在宅ワークのパソコンのアップデートと保守の記事も紹介しています。合わせてご覧ください。",
        "関連記事もご覧ください",
    ),
    (
        {"type": "pr_endcard", "title": "ブログ記事で詳しく解説", "subtitle": "中古PC確認手順と、記事で紹介しているPC関連サービスをまとめています", "url": ARTICLE_URL, "qrImage": "qr/used-pc-article.png", "disclosure": "※この動画にはアフィリエイト広告を含みます。商品リンクは記事と概要欄に掲載しています。"},
        "最後に、広告のお知らせです。この動画の元になったブログ記事では、中古パソコンを業務に使う前の確認手順も紹介しています。画面のURLか、QRコードから記事をご覧ください。",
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
