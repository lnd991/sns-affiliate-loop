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

SLUG = "wifi-slow-at-night-longform"
CATEGORY = "network"
ARTICLE_URL = "https://lnd991.github.io/sns-affiliate-loop/2026/12/15/wifi-slow-at-night/"
ARTICLE_PATH = "C:/Users/chi/Downloads/loop/docs/_posts/2026-12-15-wifi-slow-at-night.md"
AFFILIATE_URL = "https://px.a8.net/svt/ejp?a8mat=4BIND2+8V4D0Y+1MWA+1TP6LT"
HERO_TOPIC = "connector"
DARK_TEXT = "#1F2937"
LIGHT_ACCENT = vr.accent_for(SLUG)
VARIANT_SALT = 3  # edge-keita voice + bright BGM (see variation.py)

# (scene fields, narration segment, presenter label or None to hide character)
ITEMS = [
    (
        {"type": "hero_title", "text": "夜だけWi-Fiが遅いときに確認すること", "subtitle": "同じ条件で確認する順序"},
        "夜だけWi-Fiが遅く感じるときの確認手順を詳しく解説します。昼は問題ないのに夜になると重く感じられる場合に、同じ条件で比べながら確認する方法を紹介します。",
        "こんにちは！",
    ),
    (
        {"type": "text_card", "text": "昼は問題ないのに、夜になるとWi-Fiが重く感じられる"},
        "昼は問題ないのに、夜になるとWi-Fiが重く感じられることがあります。",
        "夜だけ重く感じます",
    ),
    (
        {"type": "callout", "callout_type": "warning", "title": "考えられる理由", "text": "家族の利用が重なる時間帯、遠い部屋での利用、同期や更新が走ること"},
        "家族の利用が重なる時間帯、端末が遠い部屋に移動している、バックグラウンドで同期や更新が走るといった理由も考えられます。",
        "理由はいくつか考えられます",
    ),
    (
        {"type": "callout", "callout_type": "info", "title": "思い当たる順ではなく比べながら確認", "text": "同じ条件で比べながら確認する"},
        "思い当たる順ではなく、同じ条件で比べながら確認します。条件をそろえることで、時間帯の問題なのか場所や端末の問題なのかが見分けやすくなります。",
        "条件をそろえて比べます",
    ),
    (
        {"type": "callout", "callout_type": "info", "title": "手順1：時間帯と場所をそろえる", "text": "昼と夜で使う場所と端末をそろえ、同じ場所で両方試す"},
        "最初に、昼と夜で使う場所と端末をそろえます。夜だけ寝室で使う、昼はルーターの近くで使うといった違いがあると、時間帯のせいなのか場所のせいなのか分かりません。同じ端末で、できるだけ同じ場所で、昼と夜の両方を試します。",
        "場所と端末をそろえます",
    ),
    (
        {"type": "callout", "callout_type": "tip", "title": "別の端末も遅いか確認する", "text": "特定の端末だけなのか、別の端末でも遅いのかも確認"},
        "別の端末でも遅いのか、特定の端末だけなのかも確認します。端末の範囲が分かると、疑う場所が絞れてきます。",
        "端末の範囲も確認します",
    ),
    (
        {"type": "callout", "callout_type": "info", "title": "手順2：つながっているSSIDを見る", "text": "夜に使う部屋でのSSID名と、ルーター近くでのSSIDが同じか見る"},
        "端末によっては、2.4GHzと5GHzでSSIDが分かれている場合に、自動で遠い方のSSIDにつながっていることがあります。夜に使う部屋でつながっているSSID名を確認し、ルーターの近くでも同じSSIDかを見ます。",
        "SSIDを確認します",
    ),
    (
        {"type": "callout", "callout_type": "tip", "title": "近づけて再接続を試す", "text": "接続中のネットワークを確認し、必要ならルーターに近づけて再接続する"},
        "Microsoftの案内でも、接続中のWi-Fiネットワークを確認し、必要ならルーターに近づけて再接続することが勧められています。",
        "近づけて再接続します",
    ),
    (
        {"type": "callout", "callout_type": "warning", "title": "手順3：夜に重なる使い方", "text": "家族の動画やゲーム、クラウド同期、OSやアプリの更新が夜に走ることがある"},
        "家族が同時に動画を見たり、ゲームをダウンロードしたりする時間帯は、回線の使い方自体が重なります。クラウドへの写真や動画の同期、OSやアプリの更新も夜に走ることがあります。",
        "夜の使い方を見直します",
    ),
    (
        {"type": "callout", "callout_type": "tip", "title": "止めて同じ作業を試す", "text": "同期や更新を一時停止して改善するか見る。順番に止めると分かりやすい"},
        "まず同期や更新を一時停止して同じ作業を試し、改善するかどうかを見ます。順番に止めると、どれが影響していたのかが分かりやすくなります。",
        "止めて改善するか見ます",
    ),
    (
        {"type": "comparison", "title": "有線でも重いか、Wi-Fiだけか", "leftLabel": "有線でも夜に重い", "leftValue": "回線側や時間帯の混雑を疑う", "rightLabel": "Wi-Fiだけ重い", "rightValue": "設置場所・電子機器の位置・距離を見直す"},
        "可能であれば、同じ端末を有線LANでつないで同じページや作業を試します。有線でも夜に重い場合は、Wi-Fiではなく回線側や時間帯の混雑を疑います。Wi-Fiだけが重い場合は、ルーターの設置場所、周りの電子機器との位置関係、端末とルーターの距離を見直します。",
        None,
    ),
    (
        {"type": "callout", "callout_type": "info", "title": "手順4：有線で比べる", "text": "同じ端末を有線LANでつないで同じ作業で比べる"},
        "有線で比べることで、回線側かWi-Fi側かを先に分けられます。問い合わせ先の判断にも使えます。",
        "有線で比較します",
    ),
    (
        {"type": "callout", "callout_type": "warning", "title": "症状別：夜だけどの端末も遅い", "text": "疑う場所は回線の混雑。使い方を止めて再確認する"},
        "症状から切り分けます。夜だけどの端末も遅い場合は回線の混雑を疑い、使い方を止めて再確認します。",
        "症状で疑う場所を分けます",
    ),
    (
        {"type": "callout", "callout_type": "tip", "title": "症状別：特定の端末だけ遅い", "text": "疑う場所は端末の接続。SSID・再接続・再起動を確認する"},
        "特定の端末だけ遅い場合は端末の接続を疑い、SSID、再接続、再起動を確認します。",
        "端末の接続を見直します",
    ),
    (
        {"type": "callout", "callout_type": "info", "title": "症状別：遠い部屋だけ遅い", "text": "疑う場所は設置場所と距離。ルーターの位置とSSIDの切替を見る"},
        "遠い部屋だけ遅い場合は設置場所と距離を疑い、ルーターの位置とSSIDの切替を見ます。有線でも遅い場合は回線側を疑い、時間帯を変えて比べます。",
        "部屋ごとの差も見ます",
    ),
    (
        {"type": "callout", "callout_type": "tip", "title": "改善しなければ再起動して同じ条件で試す", "text": "繰り返す場合はメーカーのサポートで型番ごとの案内を確認する"},
        "ここまでで改善しなければ、ルーターを再起動してから同じ条件で試します。再起動で一時的に直っても繰り返す場合は、メーカーのサポートで型番ごとの案内を確認します。",
        "再起動して同じ条件で試します",
    ),
    (
        {"type": "stat_card", "stat": "4ステップ", "subtitle": "時間帯と場所／端末の接続先／混雑する使い方／有線で比較"},
        "まとめると確認の順番は四つです。昼と夜で場所と端末をそろえて比べ、つながっているSSIDと遠い部屋での接続状態を見て、夜に重なる同期・更新・ダウンロードを止めて試し、有線と比較してWi-Fi側か回線側かを切り分けます。",
        "まとめは4ステップです",
    ),
    (
        {"type": "callout", "callout_type": "tip", "title": "関連記事も参考に", "text": "回線選び方・メッシュWi-Fi・ルーター再接続の記事も紹介しています"},
        "ブログ記事では関連して、自宅インターネット回線の選び方や、メッシュWi-Fiの確認リスト、ルーターが再接続を繰り返すときの記事も紹介しています。合わせてご覧ください。",
        "関連記事もご覧ください",
    ),
    (
        {"type": "callout", "callout_type": "info", "title": "記事で詳しく確認", "text": "症状から切り分ける表も含めて記事で詳しくまとめています"},
        "ブログ記事では症状から切り分ける表も含めてまとめています。動画のあとに紹介するリンクから、ぜひ記事もご覧ください。",
        "記事もぜひご覧ください",
    ),
    (
        {"type": "pr_endcard", "title": "ブログ記事で詳しく解説", "subtitle": "Wi-Fi速度の切り分け手順と、記事で紹介している回線サービスをまとめています", "url": ARTICLE_URL, "qrImage": "qr/wifi-night-article.png", "disclosure": "※この動画にはアフィリエイト広告を含みます。商品リンクは記事と概要欄に掲載しています。"},
        "最後に、広告のお知らせです。この動画の元になったブログ記事では、夜だけWi-Fiが遅く感じるときの確認手順も紹介しています。画面のURLか、QRコードから記事をご覧ください。",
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
