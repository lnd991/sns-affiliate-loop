"""Derive build_desk_mat_longform.py from build_quality_longform.py.

Structure D (Q&A). VARIANT_SALT=0 (edge-nanami voice; music from
variation rotation, currently bgm-pop1.wav Carefree).
Affiliate: Amazon dp short form from article affiliate_link.
"""

from pathlib import Path

HERE = Path(__file__).resolve().parent
src = (HERE / "build_quality_longform.py").read_text(encoding="utf-8")
items = (HERE / "desk_mat_items.txt").read_text(encoding="utf-8").strip()

repls = [
    ('SLUG = "home-wifi-security-longform"', 'SLUG = "desk-mat-longform"'),
    ('CATEGORY = "network"', 'CATEGORY = "desk"'),
    (
        'ARTICLE_URL = "https://lnd991.github.io/sns-affiliate-loop/2026/12/09/iteration-073-home-wifi-security/"',
        'ARTICLE_URL = "https://lnd991.github.io/sns-affiliate-loop/2026/12/11/desk-mat-checklist/"',
    ),
    (
        'ARTICLE_PATH = "C:/Users/chi/Downloads/loop/docs/_posts/2026-12-09-iteration-073-home-wifi-security.md"',
        'ARTICLE_PATH = "C:/Users/chi/Downloads/loop/docs/_posts/2026-12-11-desk-mat-checklist.md"',
    ),
    (
        'AFFILIATE_URL = "https://www.amazon.co.jp/dp/B0CDWRJ32Q/?tag=loopbg-22"',
        'AFFILIATE_URL = "https://www.amazon.co.jp/dp/B0C16R4SGF/?tag=loopbg-22"',
    ),
]
for a, b in repls:
    assert a in src, a
    src = src.replace(a, b)

start = src.index("ITEMS = [")
end = src.index("\n]\n", start) + len("\n]\n")
src = src[:start] + items + "\n" + src[end:]

out = HERE / "build_desk_mat_longform.py"
out.write_text(src, encoding="utf-8")
print("wrote", out)
