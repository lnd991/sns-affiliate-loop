"""Derive build_ai_prompt_longform.py from build_quality_longform.py.

Note: this article has no affiliate link and the blog defines no
category sponsor for "ai", so AFFILIATE_URL is empty and the ending
scene is a guide card (no PR endcard / no paid-promotion declaration).
"""

from pathlib import Path

HERE = Path(__file__).resolve().parent
src = (HERE / "build_quality_longform.py").read_text(encoding="utf-8")
items = (HERE / "ai_prompt_items.txt").read_text(encoding="utf-8").strip()

repls = [
    ('SLUG = "home-wifi-security-longform"', 'SLUG = "ai-prompt-basics-longform"'),
    ('CATEGORY = "network"', 'CATEGORY = "ai"'),
    (
        'ARTICLE_URL = "https://lnd991.github.io/sns-affiliate-loop/2026/12/09/iteration-073-home-wifi-security/"',
        'ARTICLE_URL = "https://lnd991.github.io/sns-affiliate-loop/2026/12/12/ai-prompt-basics-checklist/"',
    ),
    (
        'ARTICLE_PATH = "C:/Users/chi/Downloads/loop/docs/_posts/2026-12-09-iteration-073-home-wifi-security.md"',
        'ARTICLE_PATH = "C:/Users/chi/Downloads/loop/docs/_posts/2026-12-12-ai-prompt-basics-checklist.md"',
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

out = HERE / "build_ai_prompt_longform.py"
out.write_text(src, encoding="utf-8")
print("wrote", out)
