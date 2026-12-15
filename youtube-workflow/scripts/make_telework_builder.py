"""Derive build_telework_longform.py from build_quality_longform.py."""

from pathlib import Path

HERE = Path(__file__).resolve().parent
src = (HERE / "build_quality_longform.py").read_text(encoding="utf-8")
items = (HERE / "telework_items.txt").read_text(encoding="utf-8").strip()

repls = [
    ('SLUG = "home-wifi-security-longform"', 'SLUG = "telework-work-hours-longform"'),
    ('CATEGORY = "network"', 'CATEGORY = "business"'),
    (
        'ARTICLE_URL = "https://lnd991.github.io/sns-affiliate-loop/2026/12/09/iteration-073-home-wifi-security/"',
        'ARTICLE_URL = "https://lnd991.github.io/sns-affiliate-loop/2026/12/09/iteration-072-telework-work-hours/"',
    ),
    (
        'ARTICLE_PATH = "C:/Users/chi/Downloads/loop/docs/_posts/2026-12-09-iteration-073-home-wifi-security.md"',
        'ARTICLE_PATH = "C:/Users/chi/Downloads/loop/docs/_posts/2026-12-09-iteration-072-telework-work-hours.md"',
    ),
    (
        'AFFILIATE_URL = "https://www.amazon.co.jp/dp/B0CDWRJ32Q/?tag=loopbg-22"',
        'AFFILIATE_URL = "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2F%25E3%2582%25BF%25E3%2582%25A4%25E3%2583%25A0%25E3%2582%25AB%25E3%2583%25BC%25E3%2583%2589%2F&link_type=text&ut=eyJwYWdlIjoidXJsIiwidHlwIjoidGV4dCIsImNvbCI6MX0"',
    ),
]
for a, b in repls:
    assert a in src, a
    src = src.replace(a, b)

start = src.index("ITEMS = [")
end = src.index("\n]\n", start) + len("\n]\n")
src = src[:start] + items + "\n" + src[end:]

out = HERE / "build_telework_longform.py"
out.write_text(src, encoding="utf-8")
print("wrote", out)
