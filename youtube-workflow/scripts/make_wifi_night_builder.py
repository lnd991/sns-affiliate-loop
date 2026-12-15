"""Derive build_wifi_night_longform.py from build_quality_longform.py.

No article affiliate link; falls back to network sponsor (Flets).
VARIANT_SALT=3 (edge-keita voice, bright BGM). Structure B (problem-first).
"""

from pathlib import Path

HERE = Path(__file__).resolve().parent
src = (HERE / "build_quality_longform.py").read_text(encoding="utf-8")
items = (HERE / "wifi_night_items.txt").read_text(encoding="utf-8").strip()

repls = [
    ('SLUG = "home-wifi-security-longform"', 'SLUG = "wifi-slow-at-night-longform"'),
    (
        'ARTICLE_URL = "https://lnd991.github.io/sns-affiliate-loop/2026/12/09/iteration-073-home-wifi-security/"',
        'ARTICLE_URL = "https://lnd991.github.io/sns-affiliate-loop/2026/12/15/wifi-slow-at-night/"',
    ),
    (
        'ARTICLE_PATH = "C:/Users/chi/Downloads/loop/docs/_posts/2026-12-09-iteration-073-home-wifi-security.md"',
        'ARTICLE_PATH = "C:/Users/chi/Downloads/loop/docs/_posts/2026-12-15-wifi-slow-at-night.md"',
    ),
    (
        'AFFILIATE_URL = "https://www.amazon.co.jp/dp/B0CDWRJ32Q/?tag=loopbg-22"',
        'AFFILIATE_URL = "https://px.a8.net/svt/ejp?a8mat=4BIND2+8V4D0Y+1MWA+1TP6LT"',
    ),
    ('HERO_TOPIC = "desk"', 'HERO_TOPIC = "connector"'),
    ("VARIANT_SALT = 0", "VARIANT_SALT = 3  # edge-keita voice + bright BGM (see variation.py)"),
]
for a, b in repls:
    assert a in src, a
    src = src.replace(a, b)

start = src.index("ITEMS = [")
end = src.index("\n]\n", start) + len("\n]\n")
src = src[:start] + items + "\n" + src[end:]

out = HERE / "build_wifi_night_longform.py"
out.write_text(src, encoding="utf-8")
print("wrote", out)
