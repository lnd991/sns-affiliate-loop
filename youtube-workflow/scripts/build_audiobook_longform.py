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

SLUG = "audiobook-learning-longform"
CATEGORY = "learn"
ARTICLE_URL = "https://lnd991.github.io/sns-affiliate-loop/2026/12/11/audiobook-learning-habit/"
ARTICLE_PATH = "C:/Users/chi/Downloads/loop/docs/_posts/2026-12-11-audiobook-learning-habit.md"
AFFILIATE_URL = "https://px.a8.net/svt/ejp?a8mat=4BIO5B+BFEJSI+5TB0+609HT"
HERO_TOPIC = "desk"
DARK_TEXT = "#1F2937"
LIGHT_ACCENT = vr.accent_for(SLUG)
VARIANT_SALT = 3  # edge-nanami voice + sunny BGM (see variation.py)

# (scene fields, narration segment, presenter label or None to hide character)
ITEMS = [
    (
        {"type": "hero_title", "text": "オーディオブックで学ぶ工夫", "subtitle": "在宅ワークの合間の聴き方とメモ"},
        "オーディオブックで学ぶ工夫を詳しく解説します。聴く時間とメモの取り方を決めておくと、内容を仕事に活かしやすくなります。",
        "こんにちは！",
    ),
    (
        {"type": "text_card", "text": "聴くだけで終わってしまい内容を仕事に活かせない"},
        "オーディオブックは、移動時間や作業の合間に本の内容を聴く方法です。聴くだけで終わらせないために、聴く時間とメモの取り方を決めておくと、内容を仕事に活かしやすくなります。",
        "聴くだけで終わらせない工夫です",
    ),
    (
        {"type": "comparison", "title": "聴くだけと決めて聴く", "leftLabel": "聴くだけ", "leftValue": "内容が残りにくく仕事に活かしにくい", "rightLabel": "決めて聴く", "rightValue": "時間とメモを決めて仕事に活かす"},
        "聴くだけで終わらせると内容が残りにくくなります。聴く時間とメモの取り方を決めてから聴くと、仕事に活かしやすくなります。",
        None,
    ),
    (
        {"type": "callout", "callout_type": "info", "title": "項目1：目的を明確にする", "text": "聴く本を選ぶ理由と、得たいことが明確になっているか"},
        "項目1は目的です。聴く本を選ぶ理由と得たいことが明確になっているかを確認します。",
        "目的を明確にします",
    ),
    (
        {"type": "callout", "callout_type": "info", "title": "項目2：時間帯を決める", "text": "移動時間や休憩時間など、集中して聴ける時間帯が決まっているか"},
        "項目2は時間帯です。移動時間や休憩時間など、集中して聴ける時間帯が決まっているかを確認します。",
        "聴ける時間帯を決めます",
    ),
    (
        {"type": "callout", "callout_type": "info", "title": "項目3：再生環境を整える", "text": "聞き取りやすい環境と、端末の充電や通信状態が確保できるか"},
        "項目3は再生環境です。音声が聞き取りやすい環境と、端末の充電や通信状態が確保できるかを確認します。",
        "再生環境を整えます",
    ),
    (
        {"type": "callout", "callout_type": "tip", "title": "項目4：メモの方法を決める", "text": "気になる箇所を記録する方法（メモ帳、記録アプリなど）が決まっているか"},
        "項目4はメモの方法です。気になる箇所を記録する方法が、メモ帳や記録アプリなどで決まっているかを確認します。",
        "メモの方法を決めます",
    ),
    (
        {"type": "callout", "callout_type": "warning", "title": "項目5：料金条件を確認する", "text": "利用プランの料金表示と、実際の支払内容に食い違いがないか"},
        "項目5は料金条件です。利用プランの料金表示と、実際の支払内容に食い違いがないかを確認します。",
        "料金表示を確認します",
    ),
    (
        {"type": "callout", "callout_type": "info", "title": "聴いた後の確認をする", "text": "メモした箇所を見直し、仕事に使える言い回しや手順を1つ決める"},
        "聴き終わったら、メモした箇所を見直します。仕事に使える言い回しや手順を1つ決めておくと、学んだ内容を実務につなげやすくなります。",
        "メモを見直して1つ決めます",
    ),
    (
        {"type": "callout", "callout_type": "tip", "title": "正確な確認は元の書籍で", "text": "内容の確認や引用が必要な場合は、元の書籍で該当箇所を確認する"},
        "内容の確認や引用が必要な場合は、元の書籍で該当箇所を確認してください。音声だけで判断せず、正確な情報は原本で確かめます。",
        "原本で該当箇所を確認します",
    ),
    (
        {"type": "stat_card", "stat": "5項目", "subtitle": "目的／時間帯／再生環境／メモの方法／料金条件"},
        "まとめると聴く前の確認項目は五つです。目的、時間帯、再生環境、メモの方法、料金条件を確認し、聴いた後はメモを見直して仕事に使える項目を1つ決めます。",
        "まとめは5項目です",
    ),
    (
        {"type": "callout", "callout_type": "tip", "title": "関連記事も参考に", "text": "電子書籍で学びを続ける工夫や学習プランの記事も紹介しています"},
        "ブログ記事では関連して、電子書籍で学びを続ける工夫や、在宅ワークの学習プランの記事も紹介しています。合わせてご覧ください。",
        "関連記事もご覧ください",
    ),
    (
        {"type": "callout", "callout_type": "info", "title": "記事で詳しく確認", "text": "聴く前と聴いた後の確認手順をまとめた記事も用意しています"},
        "ブログ記事では聴く前と聴いた後の確認手順をまとめています。動画のあとに紹介するリンクから、ぜひ記事もご覧ください。",
        "記事もぜひご覧ください",
    ),
    (
        {"type": "pr_endcard", "title": "ブログ記事で詳しく解説", "subtitle": "オーディオブックで学ぶ工夫と、記事で紹介しているサービスをまとめています", "url": ARTICLE_URL, "qrImage": "qr/audiobook-article.png", "disclosure": "※この動画にはアフィリエイト広告を含みます。商品リンクは記事と概要欄に掲載しています。"},
        "最後に、広告のお知らせです。この動画の元になったブログ記事では、オーディオブックの聴き方も紹介しています。画面のURLか、QRコードから記事をご覧ください。",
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
