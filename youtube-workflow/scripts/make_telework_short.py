"""Derive build_telework_short.py from build_quality_short.py."""

from pathlib import Path

HERE = Path(__file__).resolve().parent
src = (HERE / "build_quality_short.py").read_text(encoding="utf-8")
items = (HERE / "telework_short_items.txt").read_text(encoding="utf-8").strip()

repls = [
    ('SLUG = "home-wifi-security-short"', 'SLUG = "telework-work-hours-short"'),
    ('LONG_SLUG = "home-wifi-security-longform"', 'LONG_SLUG = "telework-work-hours-longform"'),
    ('CATEGORY = "network"', 'CATEGORY = "business"'),
    (
        'ARTICLE_URL = "https://lnd991.github.io/sns-affiliate-loop/2026/12/09/iteration-073-home-wifi-security/"',
        'ARTICLE_URL = "https://lnd991.github.io/sns-affiliate-loop/2026/12/09/iteration-072-telework-work-hours/"',
    ),
    ("VARIANT_SALT = 0", "VARIANT_SALT = 2  # hook-compare-tips pattern + bright BGM (see variation.py)"),
]
for a, b in repls:
    assert a in src, a
    src = src.replace(a, b)

start = src.index("ITEMS = [")
end_marker = "\n\n\ndef chunk_long_captions" if "\n\n\ndef chunk_long_captions" in src else "\n\n\ndef duration_of"
end = src.index(end_marker, start)
src = src[:start] + items + "\n" + src[end:]

out = HERE / "build_telework_short.py"
out.write_text(src, encoding="utf-8")
print("wrote", out)
