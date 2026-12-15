"""Quality-improvement sample: first 3 scenes of the SSD long-form video
with clause captions, procedural BGM, and scene fade transitions.

Captions: each clause (split on 、/。) becomes one WordCaption entry with
pageBreakAfter, timed proportionally to character count within its
segment wav (Piper word timings are unavailable; clause-level timing is
accurate enough for burned-in captions).
"""

import json
import re
import shutil
import sys
import wave
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(HERE))

import build_character_one as bc  # noqa: E402
import build_longform as bl  # noqa: E402
import build_pr_one as bp  # noqa: E402
import variation as vr  # noqa: E402

SLUG = "external-ssd-quality-sample"
SRC = ROOT / "projects" / "blog-videos" / "external-ssd-longform" / "assets"
GAP = 0.5
TAIL = 1.2
SCENE_COUNT = 4

DARK_TEXT = "#1F2937"
LIGHT_ACCENT = "#0284C7"
# Per-video variation (character order/side, background order, BGM offset)
# is decided by variation.py from the slug — see WORKFLOW.md §5.5c.
VARIANT_SALT = 0
SCENE_TOPICS = ["sky", "desk", "connector", "shelf"]
LIGHT_THEME = {
    "primaryColor": "#0284C7",
    "accentColor": "#0284C7",
    "backgroundColor": "#F0F9FF",
    "surfaceColor": "#FFFFFF",
    "textColor": "#1F2937",
    "mutedTextColor": "#64748B",
    "chartColors": ["#0284C7", "#F59E0B", "#10B981", "#8B5CF6", "#EC4899", "#06B6D4"],
    "captionHighlightColor": "#0284C7",
    "captionBackgroundColor": "rgba(255, 255, 255, 0.92)",
}


def duration_of(path: Path) -> float:
    with wave.open(str(path), "rb") as w:
        return w.getnframes() / w.getframerate()


def split_clauses(text: str) -> list[str]:
    parts = re.split(r"(?<=、)(?=[^、])|(?<=。)", text)
    return [p for p in (x.strip() for x in parts) if p]


def build_captions(segments: list[str], starts: list[float], durations: list[float]) -> list[dict]:
    captions = []
    for seg_text, start, dur in zip(segments, starts, durations):
        clauses = split_clauses(seg_text)
        total_chars = sum(len(c) for c in clauses) or 1
        cursor = start
        for i, clause in enumerate(clauses):
            seg_dur = dur * (len(clause) / total_chars)
            captions.append(
                {
                    "word": clause,
                    "startMs": round(cursor * 1000),
                    "endMs": round((cursor + seg_dur) * 1000),
                    "pageBreakAfter": True,
                }
            )
            cursor += seg_dur
    return captions


def main() -> None:
    items = bl.ITEMS[:SCENE_COUNT]
    proj = ROOT / "projects" / "blog-videos" / SLUG
    assets = proj / "assets"
    assets.mkdir(parents=True, exist_ok=True)

    seg_paths = [SRC / f"seg{i + 1}.wav" for i in range(SCENE_COUNT)]
    durations = [round(duration_of(p), 3) for p in seg_paths]
    starts, t = [], 0.0
    for d in durations:
        starts.append(round(t, 3))
        t = round(t + d + GAP, 3)
    total = round(starts[-1] + durations[-1] + TAIL, 3)
    print("durations:", durations, "starts:", starts, "total:", total)

    narration = assets / "narration-sample.wav"
    bp.concat_wavs(seg_paths, narration)
    shutil.copy2(narration, ROOT / "remotion-composer" / "public" / f"{SLUG}-narration.wav")

    envelope = bc.compute_envelope(narration, total)
    captions = build_captions([seg for _, seg, _ in items], starts, durations)
    print(f"captions: {len(captions)} clauses")
    for c in captions:
        print(f"  {c['startMs'] / 1000:6.2f}-{c['endMs'] / 1000:6.2f}  {c['word']}")

    cuts, overlays = [], []
    for i, (scene, _seg, label) in enumerate(items):
        cut = {
            "id": f"{SLUG}-{i + 1}",
            "source": "",
            "in_seconds": starts[i],
            "out_seconds": starts[i + 1] if i + 1 < len(starts) else total,
            # White card surface + dark text on the bright scenery
            "backgroundColor": "rgba(255, 255, 255, 0.94)",
            "backgroundImage": vr.background_for(SLUG, i, topic=SCENE_TOPICS[i] if i == 0 else None, salt=VARIANT_SALT),
            "backgroundOverlay": 0.10 if i == 0 else 0.12,
            "backgroundOverlayColor": "255, 255, 255",
        }
        cut.update(scene)
        if scene["type"] in ("callout", "comparison", "stat_card", "pr_endcard"):
            cut.setdefault("accentColor", LIGHT_ACCENT)
        if scene["type"] in ("callout", "comparison", "text_card", "pr_endcard", "hero_title"):
            cut.setdefault("color", DARK_TEXT)
        cuts.append(cut)

        if label:
            presenter = vr.presenter_for(SLUG, i, salt=VARIANT_SALT, category="device")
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
                    "scale": 1.38 if scene["type"] in ("hero_title", "stat_card", "text_card") else 1.18,
                }
            )

    props = {
        "themeConfig": LIGHT_THEME,
        "cuts": cuts,
        "overlays": overlays,
        "captions": captions,
        "captionStyle": {"wordsPerPage": 10, "fontSize": 44, "bottomOffset": 72},
        "captionProps": {"wordSeparator": ""},
        "audio": {
            "narration": {"src": f"{SLUG}-narration.wav", "volume": 1.0},
            "music": {
                "src": vr.music_track(SLUG, VARIANT_SALT),
                "volume": vr.video_variant(SLUG, VARIANT_SALT)["music_volume"],
                "offsetSeconds": vr.video_variant(SLUG, VARIANT_SALT)["music_offset_seconds"],
                "fadeInSeconds": 1.5,
                "fadeOutSeconds": 2.0,
                "loop": True,
            },
        },
    }
    props_path = ROOT / "remotion-composer" / "public" / "demo-props" / f"{SLUG}.json"
    props_path.write_text(json.dumps(props, ensure_ascii=False, indent=2), encoding="utf-8")

    meta = {"slug": SLUG, "durations": durations, "starts": starts, "total": total, "captions": captions, "variation": vr.variation_record(SLUG, VARIANT_SALT, category="device")}
    (proj / "meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8")
    print("props:", props_path)


if __name__ == "__main__":
    main()
