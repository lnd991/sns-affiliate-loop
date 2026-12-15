"""Derive build_ai_revision_longform.py from build_quality_longform.py.

Structure E (before/after). VARIANT_SALT=0 (piper-female-brisk voice,
bright BGM). No affiliate link / no "ai" category sponsor: guide ending.
"""

from pathlib import Path

HERE = Path(__file__).resolve().parent
src = (HERE / "build_quality_longform.py").read_text(encoding="utf-8")
items = (HERE / "ai_revision_items.txt").read_text(encoding="utf-8").strip()

repls = [
    ('SLUG = "home-wifi-security-longform"', 'SLUG = "ai-writing-revision-longform"'),
    ('CATEGORY = "network"', 'CATEGORY = "ai"'),
    (
        'ARTICLE_URL = "https://lnd991.github.io/sns-affiliate-loop/2026/12/09/iteration-073-home-wifi-security/"',
        'ARTICLE_URL = "https://lnd991.github.io/sns-affiliate-loop/2026/12/13/ai-writing-revision-checklist/"',
    ),
    (
        'ARTICLE_PATH = "C:/Users/chi/Downloads/loop/docs/_posts/2026-12-09-iteration-073-home-wifi-security.md"',
        'ARTICLE_PATH = "C:/Users/chi/Downloads/loop/docs/_posts/2026-12-13-ai-writing-revision-checklist.md"',
    ),
    (
        'AFFILIATE_URL = "https://www.amazon.co.jp/dp/B0CDWRJ32Q/?tag=loopbg-22"',
        'AFFILIATE_URL = ""',
    ),
    ('HERO_TOPIC = "desk"', 'HERO_TOPIC = "connector"'),
]
for a, b in repls:
    assert a in src, a
    src = src.replace(a, b)

start = src.index("ITEMS = [")
end = src.index("\n]\n", start) + len("\n]\n")
src = src[:start] + items + "\n" + src[end:]

out = HERE / "build_ai_revision_longform.py"
out.write_text(src, encoding="utf-8")
print("wrote", out)
