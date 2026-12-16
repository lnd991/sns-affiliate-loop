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

SLUG = "online-course-keep-going-longform"
CATEGORY = "learn"
ARTICLE_URL = "https://lnd991.github.io/sns-affiliate-loop/2026/12/15/online-course-keep-going/"
ARTICLE_PATH = "C:/Users/chi/Downloads/loop/docs/_posts/2026-12-15-online-course-keep-going.md"
AFFILIATE_URL = ""
HERO_TOPIC = "desk"
DARK_TEXT = "#1F2937"
LIGHT_ACCENT = vr.accent_for(SLUG)
VARIANT_SALT = 2  # edge-nanami voice (see variation.py)

# (scene fields, narration segment, presenter label or None to hide character)
ITEMS = [
    (
        {"type": "hero_title", "text": "オンライン講座を続けるコツ", "subtitle": "週のリズムと小さな達成で学習を途切れさせない"},
        "オンライン講座を続けるコツを詳しく解説します。1回の大きさの調整、週の固定枠、進み具合の記録、途切れた週の戻し方、講座との相性の見直しを順に整理します。",
        "こんにちは！",
    ),
    (
        {"type": "text_card", "text": "申し込んでも仕事や家事の合間に開かなくなりがち"},
        "オンライン講座は、申し込むところまでは勢いで進めても、仕事や家事の合間に見ているうちに開かなくなりがちです。続けるコツは気合を足すことではなく、仕組みを決めることです。",
        "気合ではなく仕組みです",
    ),
    (
        {"type": "comparison", "title": "気合任せと仕組みを決める", "leftLabel": "気合任せ", "leftValue": "合間の時間では開かなくなりがち", "rightLabel": "仕組みを決める", "rightValue": "1回を小さくし、決まった枠で進み、記録で戻す"},
        "続けるコツは気合を足すことではなく、1回を小さくし、決まった枠で進み、ずれを記録で戻すことです。続けるための組み立てを順に整理します。",
        None,
    ),
    (
        {"type": "callout", "callout_type": "info", "title": "項目1：1回の大きさを決める", "text": "20〜30分の終わりが見える単位に切る（1節・演習1問・要点3行）"},
        "項目1は1回の大きさです。1回の学習を終わりが見える大きさに切ります。目安は20分から30分で、1節を見る、演習を1問解く、要点を3行で書くのように終わったかどうかが分かる単位にします。",
        "終わりが見える単位に切ります",
    ),
    (
        {"type": "callout", "callout_type": "info", "title": "項目2：週の固定枠を先に取る", "text": "週2〜3回30分をカレンダーに入れ、予備枠を1つ用意する"},
        "項目2は週の固定枠です。週に2回から3回、30分でもよいので曜日と時間を決め、カレンダーに予定として入れます。忙しい週に備えて予備の枠を1つ用意しておくと安心です。",
        "固定枠をカレンダーに入れます",
    ),
    (
        {"type": "callout", "callout_type": "tip", "title": "項目3：終わりに1行だけ記録する", "text": "講座名・見た範囲・次に始める位置・つまずいた用語を1行で残す"},
        "項目3は記録です。毎回の終わりに、講座名、見た範囲、次に始める位置、つまずいた用語を1行で残します。次に開いたとき、どこから見るかを探さずに済みます。",
        "次回の位置を1行で残します",
    ),
    (
        {"type": "callout", "callout_type": "info", "title": "項目4：途切れた週はゼロに戻さない", "text": "止まった節の直前から再開し、初日は10分だけと決める"},
        "項目4は途切れた週の戻し方です。1週間開けなかったとしても、最初の章からやり直す必要はありません。戻るのは止まった節の直前からで、再開の初日は10分だけと決めます。",
        "止まった位置から戻します",
    ),
    (
        {"type": "callout", "callout_type": "tip", "title": "項目5：速度と環境を合わせる", "text": "手順は等速・復習は少し速く、机の上はノートと飲み物だけにして通知を切る"},
        "項目5は速度と環境です。手順の説明は等速で、復習や講義の概要は少し速くします。机の上は講座のノートと飲み物だけにし、スマートフォンの通知は切っておくと集中が途切れにくくなります。",
        "速度と環境を整えます",
    ),
    (
        {"type": "callout", "callout_type": "warning", "title": "項目6：月1回、相性を見直す", "text": "目的と内容を照らし、必要なら替える・範囲を絞る。修了条件も確認する"},
        "項目6は月1回の見直しです。月に1回、最初に立てた目的と今学んでいる内容を照らし、必要なら別の講座に替えるか範囲を絞ります。公的な支援を受けている講座は修了が給付の条件になることがあるため、修了条件も確認します。",
        "月1回で見直します",
    ),
    (
        {"type": "stat_card", "stat": "5ステップ", "subtitle": "固定枠を取る／1回を小さく切る／1行記録する／週末に調整する／月1回見直す"},
        "まとめると、続ける仕組みは固定枠、1回の縮小、記録、週末の調整、月1回の見直しの順に回します。一度決めて終わりではなく、記録と見直しを回すことで続けられます。",
        "まとめは5ステップです",
    ),
    (
        {"type": "callout", "callout_type": "tip", "title": "関連記事も参考に", "text": "学習時間の記録や挫折からの再開、倍速視聴の記事も紹介しています"},
        "ブログ記事では関連して、学習時間を記録するときの確認や、オンライン講座の挫折からの再開の記事も紹介しています。合わせてご覧ください。",
        "関連記事もご覧ください",
    ),
    (
        {"type": "callout", "callout_type": "info", "title": "記事で詳しく確認", "text": "続けるための組み立てをまとめた記事も用意しています"},
        "ブログ記事では続けるための組み立てを順にまとめています。動画のあとに紹介するリンクから、ぜひ記事もご覧ください。",
        "記事もぜひご覧ください",
    ),
    (
        {"type": "pr_endcard", "title": "ブログ記事で詳しく解説", "subtitle": "オンライン講座を続けるコツと、記事で紹介している内容をまとめています", "url": ARTICLE_URL, "qrImage": "qr/online-course-article.png", "disclosure": "※この動画にはアフィリエイト広告を含みます。商品リンクは記事と概要欄に掲載しています。"},
        "最後に、広告のお知らせです。この動画の元になったブログ記事では、オンライン講座を続けるコツも紹介しています。画面のURLか、QRコードから記事をご覧ください。",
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
