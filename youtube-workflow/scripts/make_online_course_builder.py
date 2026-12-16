"""Derive build_online_course_longform.py from build_quality_longform.py.

Structure B (problem-first). VARIANT_SALT=2 (edge-nanami voice; music
from variation rotation, currently bgm-pop1.wav Carefree).
No article affiliate link: category sponsor fallback in description,
PR endcard still used. AFFILIATE_URL empty.
"""

from pathlib import Path

HERE = Path(__file__).resolve().parent
src = (HERE / "build_quality_longform.py").read_text(encoding="utf-8")
items = (HERE / "online_course_items.txt").read_text(encoding="utf-8").strip()

repls = [
    ('SLUG = "home-wifi-security-longform"', 'SLUG = "online-course-keep-going-longform"'),
    ('CATEGORY = "network"', 'CATEGORY = "learn"'),
    (
        'ARTICLE_URL = "https://lnd991.github.io/sns-affiliate-loop/2026/12/09/iteration-073-home-wifi-security/"',
        'ARTICLE_URL = "https://lnd991.github.io/sns-affiliate-loop/2026/12/15/online-course-keep-going/"',
    ),
    (
        'ARTICLE_PATH = "C:/Users/chi/Downloads/loop/docs/_posts/2026-12-09-iteration-073-home-wifi-security.md"',
        'ARTICLE_PATH = "C:/Users/chi/Downloads/loop/docs/_posts/2026-12-15-online-course-keep-going.md"',
    ),
    (
        'AFFILIATE_URL = "https://www.amazon.co.jp/dp/B0CDWRJ32Q/?tag=loopbg-22"',
        'AFFILIATE_URL = ""',
    ),
    ("VARIANT_SALT = 0", "VARIANT_SALT = 2  # edge-nanami voice (see variation.py)"),
]
for a, b in repls:
    assert a in src, a
    src = src.replace(a, b)

start = src.index("ITEMS = [")
end = src.index("\n]\n", start) + len("\n]\n")
src = src[:start] + items + "\n" + src[end:]

out = HERE / "build_online_course_longform.py"
out.write_text(src, encoding="utf-8")
print("wrote", out)
