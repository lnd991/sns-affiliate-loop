"""Derive build_wireless_keyboard_short.py from build_quality_short.py.

hero-tips-stat pattern (salt 3). Voice matched to the longform salt 0
(template voice_for(LONG_SLUG, 0) already matches), pair shares piper-male.
"""

from pathlib import Path

HERE = Path(__file__).resolve().parent
src = (HERE / "build_quality_short.py").read_text(encoding="utf-8")
items = (HERE / "wireless_keyboard_short_items.txt").read_text(encoding="utf-8").strip()

repls = [
    ('SLUG = "home-wifi-security-short"', 'SLUG = "wireless-keyboard-short"'),
    ('LONG_SLUG = "home-wifi-security-longform"', 'LONG_SLUG = "wireless-keyboard-longform"'),
    ('CATEGORY = "network"', 'CATEGORY = "device"'),
    (
        'ARTICLE_URL = "https://lnd991.github.io/sns-affiliate-loop/2026/12/09/iteration-073-home-wifi-security/"',
        'ARTICLE_URL = "https://lnd991.github.io/sns-affiliate-loop/2026/12/11/wireless-keyboard-checklist/"',
    ),
    ("VARIANT_SALT = 0", "VARIANT_SALT = 3  # hero-tips-stat pattern (see variation.py)"),
]
for a, b in repls:
    assert a in src, a
    src = src.replace(a, b)

start = src.index("ITEMS = [")
end_marker = "\n\n\ndef chunk_long_captions" if "\n\n\ndef chunk_long_captions" in src else "\n\n\ndef duration_of"
end = src.index(end_marker, start)
src = src[:start] + items + "\n" + src[end:]

out = HERE / "build_wireless_keyboard_short.py"
out.write_text(src, encoding="utf-8")
print("wrote", out)
