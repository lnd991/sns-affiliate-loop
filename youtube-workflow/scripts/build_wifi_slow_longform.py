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

SLUG = "wifi-slow-speed-longform"
CATEGORY = "network"
ARTICLE_URL = "https://lnd991.github.io/sns-affiliate-loop/2026/12/15/wifi-slow-speed/"
ARTICLE_PATH = "C:/Users/chi/Downloads/loop/docs/_posts/2026-12-15-wifi-slow-speed.md"
AFFILIATE_URL = "https://px.a8.net/svt/ejp?a8mat=4BIND2+8V4D0Y+1MWA+1TP6LT"
HERO_TOPIC = "sky"
DARK_TEXT = "#1F2937"
LIGHT_ACCENT = vr.accent_for(SLUG)
VARIANT_SALT = 0

# (scene fields, narration segment, presenter label or None to hide character)
ITEMS = [
    (
        {"type": "hero_title", "text": "Wi-Fi速度が出ないときに確認すること", "subtitle": "測定条件から端末・電波・ルーターの順に切り分ける"},
        "Wi-Fiの速度が出ないときに確認することを詳しく解説します。条件をそろえて測り、有線と比べて遅い場所を絞り、設定を見直す順番を紹介します。",
        "こんにちは！",
    ),
    (
        {"type": "comparison", "title": "いきなり買い替えは得策でない", "leftLabel": "衝動的な買い替え", "leftValue": "原因が残る場合がある", "rightLabel": "条件をそろえて切り分け", "rightValue": "遅い場所を先に分ける"},
        "Wi-Fiが遅いと感じたとき、いきなりルーターを買い替えるのは得策ではありません。速さは回線、ルーター、電波、端末のどこで詰まっているかで変わり、測り方の条件が違うと比較もできません。",
        None,
    ),
    (
        {"type": "callout", "callout_type": "info", "title": "まず測り方をそろえる", "text": "同じ端末・同じ場所・同じ時間帯で測ることが基本"},
        "まず測り方をそろえます。同じ端末、同じ場所、同じ時間帯で測ることが基本です。",
        "条件をそろえて測ります",
    ),
    (
        {"type": "callout", "callout_type": "tip", "title": "測定中の負荷を止める", "text": "大きなダウンロード・クラウド同期・動画再生を止め、数回測って幅を見る"},
        "測定中は大きなダウンロード、クラウド同期、動画の再生を止め、1回の結果で決めずに数回測って幅を見ます。",
        "負荷を止めて測ります",
    ),
    (
        {"type": "callout", "callout_type": "warning", "title": "単位に注意する", "text": "MbpsとMB/sは同じ数字でも意味が違う"},
        "単位にも注意します。速度テストはMbps、ダウンロード画面はMB/sのことが多く、同じ数字でも意味が違います。",
        "単位を確認します",
    ),
    (
        {"type": "callout", "callout_type": "info", "title": "有線と比較する", "text": "同じ端末を有線LANでつなぎ、同じページや作業で比べる"},
        "次に、同じ端末を可能なら有線LANでつなぎ、同じページや作業で比べます。",
        "有線と比べてみます",
    ),
    (
        {"type": "comparison", "title": "遅い場所を分ける", "leftLabel": "有線でも遅い", "leftValue": "回線・契約・時間帯の混雑が候補", "rightLabel": "Wi-Fiだけ遅い", "rightValue": "電波か端末側の問題に絞れる"},
        "有線でも遅ければ回線や契約、時間帯の混雑が候補になり、Wi-Fiだけ遅ければ電波か端末側の問題に絞れます。問い合わせ先の判断にも使えます。",
        None,
    ),
    (
        {"type": "text_card", "text": "条件 ・ 有線比較 ・ 電波と接続先 ・ 端末と設定"},
        "切り分けの順番は、条件をそろえる、有線と比較する、電波と接続先を見る、端末と設定を見る、の順番です。",
        "順番に切り分けます",
    ),
    (
        {"type": "callout", "callout_type": "info", "title": "電波の届き方を見る", "text": "ルーターとの距離、壁や金属棚などの障害物、周辺の電子機器"},
        "ルーターとの距離、壁や金属棚などの障害物、周辺の電子機器は電波の質に影響します。",
        "届き方を見ていきます",
    ),
    (
        {"type": "callout", "callout_type": "warning", "title": "干渉源に注意する", "text": "電子レンジや2.4GHzのコードレス電話が干渉の原因になり得る"},
        "Microsoftは、電子レンジや2.4GHzのコードレス電話が干渉や遮断の原因になり得るとし、アクセスポイントに近づくことや障害物をなくすことを勧めています。",
        "干渉源がないか見ます",
    ),
    (
        {"type": "callout", "callout_type": "info", "title": "接続中の帯域を確認する", "text": "2.4GHzは遠くまで届くが混雑しやすい。5GHzは速いが距離や壁に弱い"},
        "端末が2.4GHzと5GHzのどちらにつながっているかも確認します。2.4GHzは遠くまで届く代わりに混雑しやすく、5GHzは速い代わりに距離や壁に弱いです。",
        "帯域を確認します",
    ),
    (
        {"type": "callout", "callout_type": "tip", "title": "遠い部屋はまず近づいて試す", "text": "遠い部屋だけ遅いときは、近づいて同じ作業を試す"},
        "遠い部屋だけ遅いときは、まず近づいて同じ作業を試します。場所で差が出るかどうかで、電波か端末かを分けやすくなります。",
        "近づいて試してみます",
    ),
    (
        {"type": "callout", "callout_type": "info", "title": "端末側の状態を確認する", "text": "OSとWi-Fiドライバーを更新し、端末を再起動する"},
        "同じWi-Fiでも、端末によって結果が違うことがあります。OSとWi-Fiドライバーを更新し、端末を再起動します。",
        "端末を更新して再起動します",
    ),
    (
        {"type": "callout", "callout_type": "warning", "title": "省電力と常駐ソフトを見る", "text": "バッテリー節約の通信抑制設定、アドオン・常駐プログラム、ディスク容量不足"},
        "バッテリー節約のために通信を抑える設定になっていないかも確認します。ブラウザーのアドオンや常駐プログラム、ディスク容量の不足も速度に影響すると説明されています。",
        "常駐ソフトも確認します",
    ),
    (
        {"type": "callout", "callout_type": "tip", "title": "別の端末で速いなら端末側を疑う", "text": "裏で動く同期や更新を止めて比べると影響が見つかりやすい"},
        "別の端末で速いなら、回線ではなく端末側の状態を疑います。裏で動く同期や更新を止めて比べると、影響していたものが見つかりやすくなります。",
        "端末同士で比べます",
    ),
    (
        {"type": "callout", "callout_type": "info", "title": "ルーターの設定と置き場所を見直す", "text": "ファームウェアを最新にし、サポート期間内の機種か確認する"},
        "最後にルーター側です。ファームウェアを最新にし、サポート期間内の機種かを確認します。大型家電や窓辺を避けて設置することも大切です。",
        "ルーター側も見直します",
    ),
    (
        {"type": "callout", "callout_type": "tip", "title": "チャンネルの試し方", "text": "2.4GHzなら1・6・11で幅20MHz、5GHzなら36〜44チャンネルを試す例"},
        "チャンネルは、2.4GHzなら1・6・11チャンネルで幅を20MHz、5GHzなら36から44チャンネルを試す例が示されています。",
        "チャンネルを試してみます",
    ),
    (
        {"type": "callout", "callout_type": "warning", "title": "DFS帯域の停波に注意", "text": "52以上はDFS帯域でレーダー回避のため停波することがある"},
        "52以上のチャンネルはDFS帯域で、レーダー回避のため停波することがあると説明されています。つながりにくい場合は帯域も確認します。",
        "停波の可能性も見ます",
    ),
    (
        {"type": "callout", "callout_type": "warning", "title": "二重ルーターとバンドステアリング", "text": "スマートコネクトで意図せず2.4GHzにつながる場合や二重ルーターの場合もある"},
        "スマートコネクトが原因で、5GHzを使える場所でも2.4GHzにつながる場合や、二重ルーターになっている場合もあります。接続先と構成を確認します。",
        "接続先を確認します",
    ),
    (
        {"type": "stat_card", "stat": "4ステップ", "subtitle": "条件をそろえる／有線と比較／電波と接続先／端末と設定"},
        "まとめると切り分けは四つの順番です。同じ端末・場所・時間帯で測り、有線と比べ、距離・障害物・電子機器・接続中の帯域を確認し、端末の設定とルーターを見直します。",
        "まとめは4ステップです",
    ),
    (
        {"type": "callout", "callout_type": "tip", "title": "変更は一つずつ行う", "text": "一度に一つだけ変更し、前の設定を控えてから進める"},
        "設定を変えるときは、一度に一つだけ行い、前の設定を控えてから進めてください。どの端末も遅い場合は回線や時間帯を疑い、有線で測り直します。詳しくはブログ記事も参考にしてください。",
        "一つずつ変えていきます",
    ),
    (
        {"type": "pr_endcard", "title": "ブログ記事で詳しく解説", "subtitle": "Wi-Fi速度の切り分け手順と、記事で紹介している回線サービスをまとめています", "url": ARTICLE_URL, "qrImage": "qr/wifi-slow-article.png", "disclosure": "※この動画にはアフィリエイト広告を含みます。商品リンクは記事と概要欄に掲載しています。"},
        "最後に、広告のお知らせです。この動画の元になったブログ記事では、Wi-Fiの速度が出ないときの切り分け手順も紹介しています。画面のURLか、QRコードから記事をご覧ください。",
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
