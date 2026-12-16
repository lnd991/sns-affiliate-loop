"""Derive build_online_course_short.py from build_quality_short.py.

hook-compare-tips pattern (salt 2). Voice matched to the longform
salt 2 so the pair shares the edge-nanami narration.
"""

from pathlib import Path

HERE = Path(__file__).resolve().parent
src = (HERE / "build_quality_short.py").read_text(encoding="utf-8")
items = (HERE / "online_course_short_items.txt").read_text(encoding="utf-8").strip()

repls = [
    ('SLUG = "home-wifi-security-short"', 'SLUG = "online-course-keep-going-short"'),
    ('LONG_SLUG = "home-wifi-security-longform"', 'LONG_SLUG = "online-course-keep-going-longform"'),
    ('CATEGORY = "network"', 'CATEGORY = "learn"'),
    (
        'ARTICLE_URL = "https://lnd991.github.io/sns-affiliate-loop/2026/12/09/iteration-073-home-wifi-security/"',
        'ARTICLE_URL = "https://lnd991.github.io/sns-affiliate-loop/2026/12/15/online-course-keep-going/"',
    ),
    ("VARIANT_SALT = 0", "VARIANT_SALT = 2  # hook-compare-tips pattern (see variation.py)"),
    ("voice_for(LONG_SLUG, 0)", "voice_for(LONG_SLUG, 2)"),
]
for a, b in repls:
    assert a in src, a
    src = src.replace(a, b)

start = src.index("ITEMS = [")
end_marker = "\n\n\ndef chunk_long_captions" if "\n\n\ndef chunk_long_captions" in src else "\n\n\ndef duration_of"
end = src.index(end_marker, start)
src = src[:start] + items + "\n" + src[end:]

out = HERE / "build_online_course_short.py"
out.write_text(src, encoding="utf-8")
print("wrote", out)
