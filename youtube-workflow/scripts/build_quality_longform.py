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

SLUG = "home-wifi-security-longform"
CATEGORY = "network"
ARTICLE_URL = "https://lnd991.github.io/sns-affiliate-loop/2026/12/09/iteration-073-home-wifi-security/"
ARTICLE_PATH = "C:/Users/chi/Downloads/loop/docs/_posts/2026-12-09-iteration-073-home-wifi-security.md"
AFFILIATE_URL = "https://www.amazon.co.jp/dp/B0CDWRJ32Q/?tag=loopbg-22"
HERO_TOPIC = "desk"
DARK_TEXT = "#1F2937"
LIGHT_ACCENT = vr.accent_for(SLUG)
VARIANT_SALT = 0

# (scene fields, narration segment, presenter label or None to hide character)
ITEMS = [
    (
        {"type": "hero_title", "text": "自宅Wi-Fiのセキュリティ", "subtitle": "総務省ガイドラインの5つの対策ポイント"},
        "自宅Wi-Fiを安全に使うための五つの対策を、詳しく解説します。無線は傍受される危険があるため、設定の確認が大切です。",
        "こんにちは！5つの対策を詳しく見ます",
    ),
    (
        {"type": "callout", "callout_type": "info", "title": "なぜ確認が必要か", "text": "無線通信は傍受される危険がある"},
        "自宅Wi-Fiは、ケーブルの代わりに電波で通信します。そのぶん通信内容が傍受される危険があります。オフィスのように設備担当者が点検してくれるわけではないので、利用者自身の確認が大切です。",
        "無線だからこその確認ですね",
    ),
    (
        {"type": "callout", "callout_type": "tip", "title": "対策1：暗号化方式", "text": "WPA2またはWPA3を選ぶ"},
        "一つ目の対策は暗号化です。セキュリティ方式は、WPA2またはWPA3を選択します。総務省のガイドラインでも、この方式が基本とされています。",
        "暗号化はWPA2かWPA3です",
    ),
    (
        {"type": "comparison", "title": "方式の違いを押さえる", "leftLabel": "WEP", "leftValue": "短時間で解読されるため使わない", "rightLabel": "WPA2 / WPA3", "rightValue": "選択する方式"},
        "WEPは、短時間で解読される方法が発見されており、安全とは言えません。使われている場合は、WPA2またはWPA3への変更が必要です。",
        None,
    ),
    (
        {"type": "callout", "callout_type": "info", "title": "対策2：パスワード", "text": "第三者に推測されにくいものにする"},
        "二つ目の対策はパスワードです。第三者に推測されにくいものに設定しましょう。初期設定のままや分かりやすい文字列は避けます。",
        "パスワードは推測されにくく",
    ),
    (
        {"type": "callout", "callout_type": "warning", "title": "推測されやすい例に注意", "text": "名前・誕生日・初期パスワードのままは避ける"},
        "名前や誕生日など、本人から推測されやすい文字列は避けます。ルーターの初期パスワードを変更していない場合も、変更が必要です。",
        "初期設定のままは危険です",
    ),
    (
        {"type": "callout", "callout_type": "info", "title": "対策3：サポート期限", "text": "サポート期限内のルーターを使う"},
        "三つ目の対策は、サポート期限内のWi-Fiルーターを利用することです。期限を過ぎた機器は更新も提供されず、危険が残りやすくなります。",
        "期限内の機器か確認します",
    ),
    (
        {"type": "callout", "callout_type": "tip", "title": "対策4：ファームウェア更新", "text": "最新の状態に更新しておく"},
        "四つ目は、ファームウェアを最新の状態に更新することです。更新を止めたままにせず、提供されている最新版を適用しておきます。",
        "更新は最新に保ちます",
    ),
    (
        {"type": "comparison", "title": "機器と更新の状態で差が出る", "leftLabel": "期限切れ・更新なし", "leftValue": "危険が残りやすい", "rightLabel": "期限内＋最新FW", "rightValue": "対策の土台になる"},
        "機器の状態も対策の一部です。期限切れのまま使い続けるより、サポート期限内のルーターを最新のファームウェアで使う方が安全です。",
        None,
    ),
    (
        {"type": "text_card", "text": "設定画面で順番に確認する"},
        "五つ目は設定の定期確認です。確認は、ルーターの設定画面で行います。順番を決めておくと、見落としを減らせます。",
        "順番を決めて確認します",
    ),
    (
        {"type": "callout", "callout_type": "info", "title": "確認の順番", "text": "方式→パスワード→期限→更新状態の順で見る"},
        "確認の順番は、セキュリティ方式、パスワード、サポート期限、ファームウェアの更新状態です。この順に画面を見ていけば、五つの対策を一度に点検できます。",
        "方式から順に点検します",
    ),
    (
        {"type": "progress_bar", "title": "5つの対策チェック", "progress": 100, "progressLabel": "方式／パスワード／期限／更新／定期確認", "progressColor": "#0284C7"},
        "方式、パスワード、期限、更新状態を確認できれば、対策の土台はそろいます。あとは定期的に繰り返すことです。",
        None,
    ),
    (
        {"type": "stat_card", "stat": "5対策", "subtitle": "暗号化／パスワード／期限内ルーター／FW更新／定期確認"},
        "まとめると対策は五つです。暗号化、パスワード、サポート期限内のルーター、ファームウェアの更新、そして定期確認です。",
        "5対策を覚えておきます",
    ),
    (
        {"type": "callout", "callout_type": "info", "title": "複数端末の整合", "text": "スマホ・タブレット・PCで設定の食い違いがないか確認"},
        "スマートフォンやタブレット、ノートパソコンなど複数端末を使う場合は、各端末のWi-Fi設定と暗号化の整合も確認します。",
        "端末ごとの設定も揃えます",
    ),
    (
        {"type": "callout", "callout_type": "warning", "title": "公衆Wi-Fi：接続先を確認", "text": "接続するアクセスポイントを正しく確認する"},
        "外出先の公衆Wi-Fiでは、接続するアクセスポイントが正しいかを確認します。紛らわしい名前の接続先には注意が必要です。",
        "接続先の確認が先です",
    ),
    (
        {"type": "callout", "callout_type": "info", "title": "公衆Wi-Fi：HTTPSを確認", "text": "正しいURLでHTTPS通信かを確認する"},
        "公衆Wi-Fiでは、正しいURLでHTTPS通信を使っているかを確認します。通信先の確認とあわせて行います。",
        "HTTPSかURLで確認します",
    ),
    (
        {"type": "callout", "callout_type": "tip", "title": "公衆Wi-Fi：ファイル共有を解除", "text": "使うときはファイル共有機能を解除しておく"},
        "ファイル共有機能を使っていない場合は、解除しておくことも大切です。公衆Wi-Fiを使うときの基本動作として覚えておきましょう。",
        "共有は解除しておきます",
    ),
    (
        {"type": "callout", "callout_type": "info", "title": "VPNという選択肢", "text": "自宅外で仕事をする場合はVPNで暗号化される場合がある"},
        "自宅以外の場所で仕事をする場合は、VPNを利用すると通信が暗号化される場合があります。公衆Wi-Fiでの対策の一つとして検討できます。",
        "VPNも選択肢の一つです",
    ),
    (
        {"type": "comparison", "title": "自宅と公衆Wi-Fi、見る所が違う", "leftLabel": "自宅のWi-Fi", "leftValue": "方式・パスワード・期限・更新", "rightLabel": "公衆Wi-Fi", "rightValue": "接続先・HTTPS・ファイル共有"},
        "自宅ではルーターの設定を点検し、公衆Wi-Fiでは接続先と通信の確認を優先します。場所によって見るポイントが違うことを押さえておきましょう。",
        None,
    ),
    (
        {"type": "callout", "callout_type": "info", "title": "変更後の確認も忘れずに", "text": "設定を変えたら接続中の端末で通信できるか確認"},
        "設定を変更したときは、接続中の端末で実際に通信できるかもあわせて確認します。変えて終わりではなく、動作まで見るのが大切です。",
        "変更後は動作確認まで",
    ),
    (
        {"type": "text_card", "text": "設定して終わりじゃない。定期確認までが対策"},
        "自宅Wi-Fiは設定して終わりではありません。定期的な確認まで行うことが対策です。機器の買い替え時にも、方式と期限を見直しましょう。",
        "定期確認までが対策です",
    ),
    (
        {"type": "callout", "callout_type": "tip", "title": "記事でも順番を確認できます", "text": "設定確認の手順をまとめた記事も用意しています"},
        "ブログ記事では五つの対策と確認手順をまとめています。動画のあとに紹介するリンクから、ぜひ記事もご覧ください。",
        "記事もぜひご覧ください",
    ),
    (
        {"type": "pr_endcard", "title": "ブログ記事で詳しく解説", "subtitle": "自宅Wi-Fiの5つの対策と確認手順を、記事で紹介しているルーターとあわせてまとめています", "url": ARTICLE_URL, "qrImage": "qr/wifi-article.png", "disclosure": "※この動画にはアフィリエイト広告を含みます。商品リンクは記事と概要欄に掲載しています。"},
        "最後に、広告のお知らせです。この動画の元になったブログ記事では、おすすめのWi-Fiルーターも紹介しています。画面のURLか、QRコードから記事をご覧ください。",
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
