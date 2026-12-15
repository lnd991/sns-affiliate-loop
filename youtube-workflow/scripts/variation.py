"""Per-video variation rules (anti-monotony).

Every produced video must differ from the previous one in:
  - which presenter character opens the video and the rotation order
  - presenter screen side (left/right) pattern
  - background set order (hero background first)
  - BGM start offset (chord position) and volume

The choices are a deterministic function of the video slug, so a given
slug always reproduces the same variant, while different slugs
(virtually always) get a different combination. The chosen variant is
recorded in the video's meta.json (see `variation_record`).
"""

from pathlib import Path

# (character variant, body accent color)
CHARACTERS = [
    ("robot", "#0284C7"),
    ("cat", "#EC4899"),
    ("fox", "#0D9488"),
    ("penguin", "#2563EB"),
]

# Light illustrated background pool (make_light_backgrounds.py)
BACKGROUND_POOL = [
    "bg/light-sky.jpg",
    "bg/light-desk.jpg",
    "bg/light-connector.jpg",
    "bg/light-shelf.jpg",
]

# Topic -> preferred hero (first-scene) background
TOPIC_HERO = {
    "sky": "bg/light-sky.jpg",
    "desk": "bg/light-desk.jpg",
    "connector": "bg/light-connector.jpg",
    "shelf": "bg/light-shelf.jpg",
}


def _seed(slug: str) -> int:
    return sum((i + 1) * b for i, b in enumerate(slug.encode("utf-8")))


def video_variant(slug: str, salt: int = 0) -> dict:
    # salt: if this slug's pattern collides with the previous video's
    # (same opening character AND same first background), rebuild with
    # salt=1, 2, ... until it differs. Record the used salt in meta.json.
    seed = _seed(slug) + salt * 10131
    return {
        "seed": seed,
        "character_offset": seed % len(CHARACTERS),
        "background_offset": (seed // 3) % len(BACKGROUND_POOL),
        "start_side": (seed // 7) % 2,
        "music_offset_seconds": (seed % 4) * 5.0,
        "music_volume": round(0.16 + (seed % 3) * 0.02, 2),
    }


def presenter_for(slug: str, scene_index: int, salt: int = 0) -> dict:
    """Character/accent/position for one scene of one video."""
    v = video_variant(slug, salt)
    character, accent = CHARACTERS[(v["character_offset"] + scene_index) % len(CHARACTERS)]
    left_first = v["start_side"] == 0
    is_left = (scene_index % 2 == 0) == left_first
    return {
        "character": character,
        "accentColor": accent,
        "position": "bottom-left" if is_left else "bottom-right",
    }


def background_for(slug: str, scene_index: int, topic: str | None = None, salt: int = 0) -> str:
    """Background image for one scene; consecutive scenes always differ,
    and the whole order rotates per video."""
    v = video_variant(slug, salt)
    pool = BACKGROUND_POOL
    rotated = pool[v["background_offset"]:] + pool[:v["background_offset"]]

    def choice_at(i: int) -> str:
        if i == 0 and topic in TOPIC_HERO:
            return TOPIC_HERO[topic]
        cand = rotated[i % len(rotated)]
        if i > 0 and cand == choice_at(i - 1):
            cand = rotated[(i + 1) % len(rotated)]
        return cand

    return choice_at(scene_index)


def hero_background(slug: str, topic: str | None = None, salt: int = 0) -> str:
    return background_for(slug, 0, topic=topic, salt=salt)


def variation_record(slug: str, salt: int = 0) -> dict:
    """Serializable record written into meta.json for each production."""
    v = video_variant(slug, salt)
    return {
        **v,
        "salt": salt,
        "character_order": [CHARACTERS[(v["character_offset"] + i) % len(CHARACTERS)][0] for i in range(len(CHARACTERS))],
        "background_pool_order": BACKGROUND_POOL[v["background_offset"]:] + BACKGROUND_POOL[:v["background_offset"]],
    }
