"""Derive build_keyboard_short.py from build_quality_short.py.

hook-compare-tips pattern (salt 2). Voice matched to the longform
salt 1 so the pair shares the piper-female-brisk narration.
"""

from pathlib import Path

HERE = Path(__file__).resolve().parent
src = (HERE / "build_quality_short.py").read_text(encoding="utf-8")
items = (HERE / "keyboard_short_items.txt").read_text(encoding="utf-8").strip()

repls = [
    ('SLUG = "home-wifi-security-short"', 'SLUG = "keyboard-checklist-short"'),
    ('LONG_SLUG = "home-wifi-security-longform"', 'LONG_SLUG = "keyboard-checklist-longform"'),
    ('CATEGORY = "network"', 'CATEGORY = "device"'),
    (
        'ARTICLE_URL = "https://lnd991.github.io/sns-affiliate-loop/2026/12/09/iteration-073-home-wifi-security/"',
        'ARTICLE_URL = "https://lnd991.github.io/sns-affiliate-loop/2026/12/11/keyboard-checklist/"',
    ),
    ("VARIANT_SALT = 0", "VARIANT_SALT = 2  # hook-compare-tips pattern (see variation.py)"),
    ("voice_for(LONG_SLUG, 0)", "voice_for(LONG_SLUG, 1)"),
]
for a, b in repls:
    assert a in src, a
    src = src.replace(a, b)

start = src.index("ITEMS = [")
end_marker = "\n\n\ndef chunk_long_captions" if "\n\n\ndef chunk_long_captions" in src else "\n\n\ndef duration_of"
end = src.index(end_marker, start)
src = src[:start] + items + "\n" + src[end:]

out = HERE / "build_keyboard_short.py"
out.write_text(src, encoding="utf-8")
print("wrote", out)
