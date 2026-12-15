"""Derive build_used_pc_short.py from build_quality_short.py."""

from pathlib import Path

HERE = Path(__file__).resolve().parent
src = (HERE / "build_quality_short.py").read_text(encoding="utf-8")
items = (HERE / "used-pc_short_items.txt").read_text(encoding="utf-8").strip()

repls = [
    ('SLUG = "home-wifi-security-short"', 'SLUG = "used-pc-windows11-short"'),
    ('LONG_SLUG = "home-wifi-security-longform"', 'LONG_SLUG = "used-pc-windows11-longform"'),
    ('CATEGORY = "network"', 'CATEGORY = "device"'),
    (
        'ARTICLE_URL = "https://lnd991.github.io/sns-affiliate-loop/2026/12/09/iteration-073-home-wifi-security/"',
        'ARTICLE_URL = "https://lnd991.github.io/sns-affiliate-loop/2026/12/09/iteration-066-used-pc-windows11/"',
    ),
    ("VARIANT_SALT = 0", "VARIANT_SALT = 2  # hero-tips-stat pattern + bright BGM (see variation.py)"),
    ('topic="desk" if i == 0 else None', 'topic="sky" if i == 0 else None'),
]
for a, b in repls:
    assert a in src, a
    src = src.replace(a, b)

start = src.index("ITEMS = [")
end_marker = "\n\n\ndef chunk_long_captions" if "\n\n\ndef chunk_long_captions" in src else "\n\n\ndef duration_of"
end = src.index(end_marker, start)
src = src[:start] + items + "\n" + src[end:]

out = HERE / "build_used_pc_short.py"
out.write_text(src, encoding="utf-8")
print("wrote", out)
