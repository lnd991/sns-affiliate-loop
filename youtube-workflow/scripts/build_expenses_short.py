"""Quality-template vertical Short builder.

Reuses narration segments from the long-form build of the same article
(seg indices below), vertical composition (ExplainerVertical),
category-representative mascot opening, clause captions raised above
the Shorts platform UI, and a per-slug BGM track.
"""

import json
import shutil
import sys
import wave
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(HERE))

import build_character_one as bc  # noqa: E402
import build_pr_one as bp  # noqa: E402
import variation as vr  # noqa: E402
from build_quality_sample import LIGHT_THEME, build_captions  # noqa: E402

SLUG = "home-office-expenses-short"
LONG_SLUG = "home-office-expenses-longform"
CATEGORY = "business"
ARTICLE_URL = "https://lnd991.github.io/sns-affiliate-loop/2026/12/09/iteration-070-home-office-expenses/"
DARK_TEXT = "#1F2937"
LIGHT_ACCENT = vr.accent_for(SLUG)
VARIANT_SALT = 1  # tips-progress pattern + playful BGM (see variation.py)
GAP = 0.5
TAIL = 1.2

# (longform seg index, scene fields, presenter label or None)
ITEMS = [
    (
        3,
        {"type": "callout", "callout_type": "info", "title": "必要経費の基本", "text": "業務上の費用は債務が確定した年に計上する"},
        "経費の基本からです",
    ),
    (
        4,
        {"type": "callout", "callout_type": "tip", "title": "家事関連費は按分する", "text": "業務上直接必要な部分だけを按分する"},
        "按分できる部分だけです",
    ),
    (
        7,
        {"type": "callout", "callout_type": "tip", "title": "デスク周りの小物も対象になり得る", "text": "安価な周辺機器は少額資産の扱いが使える場合がある"},
        "小物も確認しておきます",
    ),
    (
        14,
        {"type": "callout", "callout_type": "info", "title": "インボイス制度", "text": "仕入税額控除には原則インボイスの保存が必要"},
        "インボイス保存を確認します",
    ),
    (
        17,
        {"type": "progress_bar", "title": "経費判断チェック", "progress": 100, "progressLabel": "必要経費／按分／少額資産／インボイス", "progressColor": LIGHT_ACCENT},
        "経費の土台を確認します",
    ),
    (
        20,
        {"type": "pr_endcard", "title": "ブログ記事で詳しく解説", "subtitle": "経費処理の4点と、記事で紹介している会計ソフトをまとめています", "url": ARTICLE_URL, "qrImage": "qr/expenses-article.png", "disclosure": "※この動画にはアフィリエイト広告を含みます。商品リンクは記事と概要欄に掲載しています。"},
        None,
    ),
]

SEG_TEXTS = {
    3: "まず必要経費の基本です。事業所得などの金額を計算するとき必要経費に算入できるのは、総収入に対応する売上原価その他直接要した費用と、その年に生じた販売費や一般管理費などの業務上の費用です。金額はその年に債務が確定したものが対象になります。",
    4: "家賃、水道光熱費、通信費など生活と業務の両方にかかわる費用は家事関連費です。必要経費になるのは、取引の記録などに基づいて業務遂行上直接必要だったことが明らかに区分できる部分だけです。",
    7: "デスク周りの小物や安価な周辺機器は、この扱いが使える場合があります。まずは金額と使用期間の見通しを確認しましょう。",
    14: "インボイス制度は2023年10月1日から始まりました。仕入税額控除を受けるには、原則としてインボイスの保存が必要です。",
    17: "必要経費の範囲、按分の根拠、少額資産、償却と特例、インボイスの保存を確認できれば、経費処理の土台はそろいます。",
    20: "最後に、広告のお知らせです。この動画の元になったブログ記事では、おすすめの会計ソフトも紹介しています。画面のURLか、QRコードから記事をご覧ください。",
}



def chunk_long_captions(captions: list[dict], max_chars: int = 16) -> list[dict]:
    """Split over-long clause captions so they fit vertical frames.

    CaptionOverlay renders each entry as one unbreakable word span, so a
    long clause overflows a 1080px-wide frame. Chunk at max_chars with
    character-proportional timings.
    """
    out = []
    for c in captions:
        w = c["word"]
        if len(w) <= max_chars:
            out.append(c)
            continue
        chunks = [w[i : i + max_chars] for i in range(0, len(w), max_chars)]
        cursor = c["startMs"]
        for j, ch in enumerate(chunks):
            dur = round((c["endMs"] - c["startMs"]) * len(ch) / len(w))
            end = c["endMs"] if j == len(chunks) - 1 else cursor + dur
            out.append({**c, "word": ch, "startMs": cursor, "endMs": end, "pageBreakAfter": True})
            cursor = end
    return out


def duration_of(path: Path) -> float:
    with wave.open(str(path), "rb") as w:
        return w.getnframes() / w.getframerate()


def main() -> None:
    src = ROOT / "projects" / "blog-videos" / LONG_SLUG / "assets"
    proj = ROOT / "projects" / "blog-videos" / SLUG
    assets = proj / "assets"
    assets.mkdir(parents=True, exist_ok=True)

    seg_paths = [src / f"seg{idx}.wav" for idx, _, _ in ITEMS]
    durations = [round(duration_of(p), 3) for p in seg_paths]
    starts, t = [], 0.0
    for d in durations:
        starts.append(round(t, 3))
        t = round(t + d + GAP, 3)
    total = round(starts[-1] + durations[-1] + TAIL, 3)
    print("durations:", durations, "starts:", starts, "total:", total)

    narration = assets / "narration-short.wav"
    bp.concat_wavs(seg_paths, narration)
    shutil.copy2(narration, ROOT / "remotion-composer" / "public" / f"{SLUG}-narration.wav")

    envelope = bc.compute_envelope(narration, total)
    # No burned captions over the PR end card (disclosure must stay clear).
    seg_texts = [SEG_TEXTS[idx] for idx, _, _ in ITEMS]
    if ITEMS[-1][1]["type"] == "pr_endcard":
        captions = build_captions(seg_texts[:-1], starts[:-1], durations[:-1])
    else:
        captions = build_captions(seg_texts, starts, durations)
    captions = chunk_long_captions(captions)

    variant = vr.video_variant(SLUG, VARIANT_SALT)
    cuts, overlays = [], []
    for i, (_idx, scene, label) in enumerate(ITEMS):
        cut = {
            "id": f"{SLUG}-{i + 1}",
            "source": "",
            "in_seconds": starts[i],
            "out_seconds": starts[i + 1] if i + 1 < len(starts) else total,
            "backgroundColor": "rgba(255, 255, 255, 0.94)",
            "backgroundImage": vr.background_for(SLUG, i, topic="shelf" if i == 0 else None, salt=VARIANT_SALT),
            "backgroundOverlay": 0.10 if i == 0 else 0.12,
            "backgroundOverlayColor": "255, 255, 255",
        }
        cut.update(scene)
        if scene["type"] == "pr_endcard":
            cut["backgroundImage"] = "bg/light-sky.jpg"
            cut["backgroundOverlay"] = 0.30
        if scene["type"] in ("callout", "stat_card", "pr_endcard"):
            cut.setdefault("accentColor", LIGHT_ACCENT)
        if scene["type"] in ("callout", "stat_card", "text_card", "pr_endcard", "hero_title"):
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
                    "scale": round((1.05 if scene["type"] in ("hero_title", "stat_card") else 0.95) * (1 + ((variant["seed"] // 5) % 3 - 1) * 0.07), 3),
                }
            )

    props = {
        "themeConfig": LIGHT_THEME,
        "cuts": cuts,
        "overlays": overlays,
        "captions": captions,
        # Vertical: keep burned captions clear of Shorts platform UI
        "captionStyle": vr.caption_style(SLUG, VARIANT_SALT, vertical=True),
        "captionProps": {"wordSeparator": ""},
        "audio": {
            "narration": {"src": f"{SLUG}-narration.wav", "volume": 1.0},
            "music": {
                "src": variant["music_track"],
                "volume": variant["music_volume"],
                "offsetSeconds": variant["music_offset_seconds"],
                "fadeInSeconds": 1.0,
                "fadeOutSeconds": 1.5,
                "loop": True,
            },
        },
    }
    props_path = ROOT / "remotion-composer" / "public" / "demo-props" / f"{SLUG}.json"
    props_path.write_text(json.dumps(props, ensure_ascii=False, indent=2), encoding="utf-8")
    meta = {
        "slug": SLUG,
        "category": CATEGORY,
        "article_url": ARTICLE_URL,
        "source_longform": LONG_SLUG,
        "seg_indices": [idx for idx, _, _ in ITEMS],
        "durations": durations,
        "starts": starts,
        "total": total,
        "variation": vr.variation_record(SLUG, VARIANT_SALT, category=CATEGORY),
    }
    (proj / "meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8")
    print("props:", props_path)
    print(f"total={total}s scenes={len(cuts)} music={variant['music_track']}")
    print("characters:", [o.get("character") for o in overlays])


if __name__ == "__main__":
    main()
