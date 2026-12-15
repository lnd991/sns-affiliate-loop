"""Derive build_audiobook_short.py from build_quality_short.py.

hook-compare-tips pattern (salt 0, calm BGM). Voice matched to the
longform salt 3 so the pair shares the edge-nanami narration.
"""

from pathlib import Path

HERE = Path(__file__).resolve().parent
src = (HERE / "build_quality_short.py").read_text(encoding="utf-8")
items = (HERE / "audiobook_short_items.txt").read_text(encoding="utf-8").strip()

repls = [
    ('SLUG = "home-wifi-security-short"', 'SLUG = "audiobook-learning-short"'),
    ('LONG_SLUG = "home-wifi-security-longform"', 'LONG_SLUG = "audiobook-learning-longform"'),
    ('CATEGORY = "network"', 'CATEGORY = "learn"'),
    (
        'ARTICLE_URL = "https://lnd991.github.io/sns-affiliate-loop/2026/12/09/iteration-073-home-wifi-security/"',
        'ARTICLE_URL = "https://lnd991.github.io/sns-affiliate-loop/2026/12/11/audiobook-learning-habit/"',
    ),
    ("VARIANT_SALT = 0", "VARIANT_SALT = 0  # hook-compare-tips pattern + calm BGM (see variation.py)"),
    ("voice_for(LONG_SLUG, 0)", "voice_for(LONG_SLUG, 3)"),
]
for a, b in repls:
    assert a in src, a
    src = src.replace(a, b)

start = src.index("ITEMS = [")
end_marker = "\n\n\ndef chunk_long_captions" if "\n\n\ndef chunk_long_captions" in src else "\n\n\ndef duration_of"
end = src.index(end_marker, start)
src = src[:start] + items + "\n" + src[end:]

out = HERE / "build_audiobook_short.py"
out.write_text(src, encoding="utf-8")
print("wrote", out)
