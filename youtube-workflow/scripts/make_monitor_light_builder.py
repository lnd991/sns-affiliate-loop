"""Derive build_monitor_light_longform.py from build_quality_longform.py.

Structure A (standard). VARIANT_SALT=2 (piper-female voice; music from
variation rotation, currently bgm-pop1.wav Carefree by Kevin MacLeod).
Affiliate: Amazon dp short form from article affiliate_link.
"""

from pathlib import Path

HERE = Path(__file__).resolve().parent
src = (HERE / "build_quality_longform.py").read_text(encoding="utf-8")
items = (HERE / "monitor_light_items.txt").read_text(encoding="utf-8").strip()

repls = [
    ('SLUG = "home-wifi-security-longform"', 'SLUG = "monitor-light-bar-longform"'),
    ('CATEGORY = "network"', 'CATEGORY = "desk"'),
    (
        'ARTICLE_URL = "https://lnd991.github.io/sns-affiliate-loop/2026/12/09/iteration-073-home-wifi-security/"',
        'ARTICLE_URL = "https://lnd991.github.io/sns-affiliate-loop/2026/12/11/monitor-light-bar-checklist/"',
    ),
    (
        'ARTICLE_PATH = "C:/Users/chi/Downloads/loop/docs/_posts/2026-12-09-iteration-073-home-wifi-security.md"',
        'ARTICLE_PATH = "C:/Users/chi/Downloads/loop/docs/_posts/2026-12-11-monitor-light-bar-checklist.md"',
    ),
    (
        'AFFILIATE_URL = "https://www.amazon.co.jp/dp/B0CDWRJ32Q/?tag=loopbg-22"',
        'AFFILIATE_URL = "https://www.amazon.co.jp/dp/B0G5YPH9SG/?tag=loopbg-22"',
    ),
    ("VARIANT_SALT = 0", "VARIANT_SALT = 2  # piper-female voice (see variation.py)"),
]
for a, b in repls:
    assert a in src, a
    src = src.replace(a, b)

start = src.index("ITEMS = [")
end = src.index("\n]\n", start) + len("\n]\n")
src = src[:start] + items + "\n" + src[end:]

out = HERE / "build_monitor_light_longform.py"
out.write_text(src, encoding="utf-8")
print("wrote", out)
