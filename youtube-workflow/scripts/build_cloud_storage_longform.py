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

SLUG = "cloud-storage-sharing-longform"
CATEGORY = "device"
ARTICLE_URL = "https://lnd991.github.io/sns-affiliate-loop/2026/12/11/cloud-storage-sharing-checklist/"
ARTICLE_PATH = "C:/Users/chi/Downloads/loop/docs/_posts/2026-12-11-cloud-storage-sharing-checklist.md"
AFFILIATE_URL = "https://px.a8.net/svt/ejp?a8mat=4BIO5B+B43BAQ+CO4+1TK1F5"
HERO_TOPIC = "desk"
DARK_TEXT = "#1F2937"
LIGHT_ACCENT = vr.accent_for(SLUG)
VARIANT_SALT = 2  # edge-keita voice + bright BGM (see variation.py)

# (scene fields, narration segment, presenter label or None to hide character)
ITEMS = [
    (
        {"type": "hero_title", "text": "在宅ワークのファイル共有", "subtitle": "クラウドストレージ利用前の確認手順"},
        "クラウドストレージ利用前の確認手順を詳しく解説します。共有範囲や権限の設定を確認しておくと、不要な共有や誤った公開を防ぐことができます。",
        "こんにちは！",
    ),
    (
        {"type": "callout", "callout_type": "info", "title": "共有設定の確認で誤公開を防ぐ", "text": "利用前に確認する項目と、運用中の確認手順を整理する"},
        "在宅ワークでファイルを共有するときは、クラウドストレージの共有範囲や権限の設定を確認しておくと、不要な共有や誤った公開を防ぐことができます。ここでは利用前の確認項目と運用中の手順を整理します。",
        "設定確認で誤公開を防ぎます",
    ),
    (
        {"type": "callout", "callout_type": "info", "title": "項目1：共有範囲を確認する", "text": "共有する相手が、業務に必要な範囲に限定されているか"},
        "項目1は共有範囲です。フォルダやファイルを共有する相手が、業務に必要な範囲に限定されているかを確認します。",
        "必要な範囲に限定します",
    ),
    (
        {"type": "callout", "callout_type": "info", "title": "項目2：権限を確認する", "text": "閲覧のみか、編集も可能かなど、相手ごとの権限が用途に合うか"},
        "項目2は権限です。閲覧のみか編集も可能かなど、相手ごとの権限が用途に合っているかを確認します。",
        "権限が用途に合うか見ます",
    ),
    (
        {"type": "callout", "callout_type": "tip", "title": "権限を相手ごとに分ける", "text": "見るだけの相手と編集する相手を分けると、誤操作を防げる"},
        "権限を相手ごとに分けると、誤った編集や削除を防ぎやすくなります。見るだけの相手には閲覧のみにしておきます。",
        "相手ごとに権限を分けます",
    ),
    (
        {"type": "callout", "callout_type": "warning", "title": "項目3：公開設定を確認する", "text": "意図しない公開設定（リンク共有など）が有効になっていないか"},
        "項目3は公開設定です。意図しない公開設定、リンク共有などが有効になっていないかを確認します。",
        "リンク共有を確認します",
    ),
    (
        {"type": "callout", "callout_type": "warning", "title": "項目4：保管場所を確認する", "text": "取引先や顧客の情報を、共有フォルダに置く運用でよいか"},
        "項目4は保管場所です。取引先や顧客の情報を含むファイルを、共有フォルダに置く運用でよいかを確認します。",
        "置いてよい場所か確認します",
    ),
    (
        {"type": "callout", "callout_type": "info", "title": "項目5：バックアップの役割分担", "text": "クラウド上のファイルと端末側のバックアップの役割分担を決める"},
        "項目5はバックアップです。クラウド上のファイルと、端末側のバックアップの役割分担が決まっているかを確認します。",
        "役割分担を決めておきます",
    ),
    (
        {"type": "callout", "callout_type": "info", "title": "項目6：契約終了時の扱い", "text": "契約を終了したときに、データの持ち出しや削除の手順が分かるか"},
        "項目6は契約終了時の扱いです。契約を終了したときに、データの持ち出しや削除の手順が分かるかを確認します。",
        "終了時の手順も確認します",
    ),
    (
        {"type": "callout", "callout_type": "tip", "title": "運用中：担当者交代時に見直す", "text": "共有相手や担当者が変わったときは設定を見直し、個人情報の扱いに注意する"},
        "運用が始まったら、共有相手の変更や担当者の交代があったときに共有設定を見直します。連絡先や氏名などの情報は個人情報に該当する場合があります。共有の範囲と保存場所に注意します。",
        "交代時は設定を見直します",
    ),
    (
        {"type": "comparison", "title": "クラウドだけとバックアップ併用", "leftLabel": "クラウドだけ", "leftValue": "端末側の復旧手段が限られる", "rightLabel": "端末側と併用", "rightValue": "復旧の手段を確保しておく"},
        "クラウド上のファイルと端末側のバックアップを併用し、復旧の手段を確保しておくことが大切です。役割分担を決めておくと、トラブル時にも戻しやすくなります。",
        None,
    ),
    (
        {"type": "stat_card", "stat": "6項目", "subtitle": "共有範囲／権限／公開設定／保管場所／バックアップ分担／契約終了時の扱い"},
        "まとめると利用前の確認項目は六つです。共有範囲、権限、公開設定、保管場所、バックアップとの役割分担、契約終了時の扱いを確認し、共有相手や担当者が変わったときは設定を見直します。",
        "まとめは6項目です",
    ),
    (
        {"type": "callout", "callout_type": "tip", "title": "関連記事も参考に", "text": "PCバックアップと復旧や、データ管理の記事も紹介しています"},
        "ブログ記事では関連して、在宅ワークのPCバックアップと復旧や、データ管理の記事も紹介しています。合わせてご覧ください。",
        "関連記事もご覧ください",
    ),
    (
        {"type": "callout", "callout_type": "info", "title": "記事で詳しく確認", "text": "利用前の確認表をまとめた記事も用意しています"},
        "ブログ記事では利用前の確認項目を表でまとめています。動画のあとに紹介するリンクから、ぜひ記事もご覧ください。",
        "記事もぜひご覧ください",
    ),
    (
        {"type": "pr_endcard", "title": "ブログ記事で詳しく解説", "subtitle": "クラウドストレージ利用前の確認手順と、記事で紹介しているサービスをまとめています", "url": ARTICLE_URL, "qrImage": "qr/cloud-storage-article.png", "disclosure": "※この動画にはアフィリエイト広告を含みます。商品リンクは記事と概要欄に掲載しています。"},
        "最後に、広告のお知らせです。この動画の元になったブログ記事では、クラウドストレージの確認手順も紹介しています。画面のURLか、QRコードから記事をご覧ください。",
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
