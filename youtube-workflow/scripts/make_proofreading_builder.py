"""Derive build_proofreading_longform.py from build_quality_longform.py.

Structure D (Q&A). VARIANT_SALT=3 (piper-male voice, sunny BGM).
Affiliate: A8 Bunken from article affiliate_link.
"""

from pathlib import Path

HERE = Path(__file__).resolve().parent
src = (HERE / "build_quality_longform.py").read_text(encoding="utf-8")
items = (HERE / "proofreading_items.txt").read_text(encoding="utf-8").strip()

repls = [
    ('SLUG = "home-wifi-security-longform"', 'SLUG = "proofreading-writing-longform"'),
    ('CATEGORY = "network"', 'CATEGORY = "business"'),
    (
        'ARTICLE_URL = "https://lnd991.github.io/sns-affiliate-loop/2026/12/09/iteration-073-home-wifi-security/"',
        'ARTICLE_URL = "https://lnd991.github.io/sns-affiliate-loop/2026/12/11/proofreading-writing-checklist/"',
    ),
    (
        'ARTICLE_PATH = "C:/Users/chi/Downloads/loop/docs/_posts/2026-12-09-iteration-073-home-wifi-security.md"',
        'ARTICLE_PATH = "C:/Users/chi/Downloads/loop/docs/_posts/2026-12-11-proofreading-writing-checklist.md"',
    ),
    (
        'AFFILIATE_URL = "https://www.amazon.co.jp/dp/B0CDWRJ32Q/?tag=loopbg-22"',
        'AFFILIATE_URL = "https://px.a8.net/svt/ejp?a8mat=4BIO5B+B2B0HE+3Q2O+HYFLU"',
    ),
    ("VARIANT_SALT = 0", "VARIANT_SALT = 3  # piper-male voice + sunny BGM (see variation.py)"),
]
for a, b in repls:
    assert a in src, a
    src = src.replace(a, b)

start = src.index("ITEMS = [")
end = src.index("\n]\n", start) + len("\n]\n")
src = src[:start] + items + "\n" + src[end:]

out = HERE / "build_proofreading_longform.py"
out.write_text(src, encoding="utf-8")
print("wrote", out)
