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

# (character variant, body accent color) — 9 mascots prepared in advance
# (PresenterMascot.tsx) so productions rarely need to reuse the same few.
CHARACTERS = [
    ("robot", "#0284C7"),
    ("cat", "#EC4899"),
    ("fox", "#0D9488"),
    ("penguin", "#2563EB"),
    ("dog", "#DC2626"),
    ("rabbit", "#9333EA"),
    ("bear", "#059669"),
    ("owl", "#D97706"),
    ("human", "#4F46E5"),
    ("ai", "#7C3AED"),
    ("panda", "#38BDF8"),
    ("turtle", "#65A30D"),
    ("pigeon", "#78716C"),
]

# One representative mascot per blog category (docs/_data/editorial.yml).
# The representative opens every video in that category; later scenes
# rotate through the full roster (see presenter_for).
CATEGORY_CHARACTERS = {
    "desk": ("bear", "#059669"),      # デスク環境: 力持ちのクマ
    "device": ("robot", "#0284C7"),   # PC・機器: 技術担当ロボット
    "network": ("owl", "#D97706"),    # 回線・通信: 見守り担当フクロウ
    "learn": ("human", "#4F46E5"),    # 学び・スキル: 講座担当の人間
    "business": ("fox", "#0D9488"),   # 実務・事業: 賢いキツネ
    "ai": ("ai", "#7C3AED"),          # AI活用: AIオーブ
}

# Light illustrated background pool (make_light_backgrounds.py)
BACKGROUND_POOL = [
    "bg/light-sky.jpg",
    "bg/light-desk.jpg",
    "bg/light-connector.jpg",
    "bg/light-shelf.jpg",
]

# BGM tracks (generate_bgm.py). Bright tracks are weighted; the dark
# legacy "mellow" track is only used when explicitly requested.
MUSIC_VARIANTS = ["bright", "sunny", "playful", "bright", "calm", "news", "playful"]

# Accent colors rotated per video (callout borders, progress, PR card).
ACCENTS = ["#0284C7", "#9333EA", "#059669", "#D97706", "#DB2777", "#2563EB"]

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
    music_name = MUSIC_VARIANTS[(seed // 11) % len(MUSIC_VARIANTS)]
    short_pat = SHORT_PATTERNS[(seed // 17) % len(SHORT_PATTERNS)]
    return {
        "seed": seed,
        "character_offset": seed % len(CHARACTERS),
        "background_offset": (seed // 3) % len(BACKGROUND_POOL),
        "start_side": (seed // 7) % 2,
        "music_name": music_name,
        "music_track": f"bgm-{music_name}.wav",
        "short_pattern": short_pat,
        "music_offset_seconds": (seed % 4) * 5.0,
        "music_volume": round(0.16 + (seed % 3) * 0.02, 2),
    }


def music_track(slug: str, salt: int = 0) -> str:
    return video_variant(slug, salt)["music_track"]


# Shorts structure patterns (rotate so Shorts do not all share one design):
#   A hero-tips-stat     hero_title -> tips (callout) -> stat -> PR
#   B hook-compare-tips  hook text_card -> comparison -> tips -> PR
#   C tips-progress      tips -> progress_bar check -> PR
SHORT_PATTERNS = ["hero-tips-stat", "hook-compare-tips", "tips-progress"]


def short_pattern(slug: str, salt: int = 0) -> str:
    return SHORT_PATTERNS[(_seed(slug) + salt * 10131) // 17 % len(SHORT_PATTERNS)]


# Narrator roster (added 2026-12-15 at the user's request, like the
# character roster). Free Japanese voices available offline/online
# without an API key:
#   - Piper ja_JP-hi_fi_captain-medium: speaker 0=female, 1=male
#     (the only Japanese Piper model; length_scale jitters tempo)
#   - Edge TTS (edge-tts library, no key): ja-JP-KeitaNeural (male),
#     ja-JP-NanamiNeural (female); rate jitters tempo
# 4 base voices x tempo variants = 8 narrator settings. The narrator is
# chosen per article pair (longform + its Short share one narrator;
# the Short reuses the longform segment WAVs) so consecutive videos do
# not all sound identical, while a pair stays consistent. Recorded in
# meta.json ("voice"). Videos published before this roster all used
# piper-female at length_scale 0.88 and have no "voice" field.
VOICE_VARIANTS = [
    {"narrator_id": "edge-keita", "backend": "edge", "voice": "ja-JP-KeitaNeural", "speaker_id": None, "speaker_label": "male", "length_scale": None, "rate": "+10%"},
    {"narrator_id": "piper-female", "backend": "piper", "voice": None, "speaker_id": 0, "speaker_label": "female", "length_scale": 0.88, "rate": None},
    {"narrator_id": "edge-nanami", "backend": "edge", "voice": "ja-JP-NanamiNeural", "speaker_id": None, "speaker_label": "female", "length_scale": None, "rate": "+10%"},
    {"narrator_id": "piper-male", "backend": "piper", "voice": None, "speaker_id": 1, "speaker_label": "male", "length_scale": 0.88, "rate": None},
    {"narrator_id": "edge-keita-brisk", "backend": "edge", "voice": "ja-JP-KeitaNeural", "speaker_id": None, "speaker_label": "male", "length_scale": None, "rate": "+20%"},
    {"narrator_id": "piper-female-brisk", "backend": "piper", "voice": None, "speaker_id": 0, "speaker_label": "female", "length_scale": 0.84, "rate": None},
    {"narrator_id": "edge-nanami-calm", "backend": "edge", "voice": "ja-JP-NanamiNeural", "speaker_id": None, "speaker_label": "female", "length_scale": None, "rate": "+0%"},
    {"narrator_id": "piper-male-calm", "backend": "piper", "voice": None, "speaker_id": 1, "speaker_label": "male", "length_scale": 0.94, "rate": None},
]


def voice_for(slug: str, salt: int = 0) -> dict:
    seed = _seed(slug) + salt * 10131
    return dict(VOICE_VARIANTS[(seed // 23) % len(VOICE_VARIANTS)])


def accent_for(slug: str, salt: int = 0) -> str:
    return ACCENTS[(_seed(slug) + salt * 10131) // 13 % len(ACCENTS)]


def caption_style(slug: str, salt: int = 0, vertical: bool = False) -> dict:
    """Per-video caption sizing jitter (within safe ranges) so the
    burned-in subtitles also differ subtly between videos."""
    seed = _seed(slug) + salt * 10131
    if vertical:
        return {"wordsPerPage": 10, "fontSize": 44 + (seed % 3) * 2, "bottomOffset": 600 + (seed % 3) * 40}
    return {"wordsPerPage": 10, "fontSize": 42 + (seed % 4) * 2, "bottomOffset": 64 + (seed % 3) * 16}


def presenter_for(slug: str, scene_index: int, salt: int = 0, category: str | None = None) -> dict:
    """Character/accent/position for one scene of one video.

    If a blog category is given, its representative character opens the
    video (scene 0) and the roster rotates from there; otherwise the
    rotation starts at the slug-derived offset.
    """
    v = video_variant(slug, salt)
    left_first = v["start_side"] == 0
    is_left = (scene_index % 2 == 0) == left_first
    position = "bottom-left" if is_left else "bottom-right"
    if category in CATEGORY_CHARACTERS:
        rep_name, rep_accent = CATEGORY_CHARACTERS[category]
        if scene_index == 0:
            return {"character": rep_name, "accentColor": rep_accent, "position": position}
        # Post-opener rotation varies per slug (step 1-3, either
        # direction) so consecutive videos in the same category do not
        # replay the identical character sequence. The opener itself
        # stays the category representative.
        rep_idx = [c[0] for c in CHARACTERS].index(rep_name)
        step = ((v["seed"] // 11) % 3) + 1
        direction = 1 if (v["seed"] // 5) % 2 == 0 else -1
        character, accent = CHARACTERS[(rep_idx + direction * step * scene_index) % len(CHARACTERS)]
        return {"character": character, "accentColor": accent, "position": position}
    character, accent = CHARACTERS[(v["character_offset"] + scene_index) % len(CHARACTERS)]
    return {
        "character": character,
        "accentColor": accent,
        "position": position,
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


def variation_record(slug: str, salt: int = 0, category: str | None = None) -> dict:
    """Serializable record written into meta.json for each production."""
    v = video_variant(slug, salt)
    return {
        **v,
        "voice": voice_for(slug, salt),
        "salt": salt,
        "category": category,
        "category_representative": CATEGORY_CHARACTERS.get(category, (None, None))[0],
        "character_order": [CHARACTERS[(v["character_offset"] + i) % len(CHARACTERS)][0] for i in range(len(CHARACTERS))],
        "background_pool_order": BACKGROUND_POOL[v["background_offset"]:] + BACKGROUND_POOL[:v["background_offset"]],
    }
