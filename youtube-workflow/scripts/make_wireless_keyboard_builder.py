"""Derive build_wireless_keyboard_longform.py from build_quality_longform.py.

Structure C (sequential checklist). VARIANT_SALT=0 (piper-male voice;
music from variation rotation, currently bgm-pop2.wav Local Forecast).
Affiliate: Amazon dp short form from article affiliate_link.
"""

from pathlib import Path

HERE = Path(__file__).resolve().parent
src = (HERE / "build_quality_longform.py").read_text(encoding="utf-8")
items = (HERE / "wireless_keyboard_items.txt").read_text(encoding="utf-8").strip()

repls = [
    ('SLUG = "home-wifi-security-longform"', 'SLUG = "wireless-keyboard-longform"'),
    ('CATEGORY = "network"', 'CATEGORY = "device"'),
    (
        'ARTICLE_URL = "https://lnd991.github.io/sns-affiliate-loop/2026/12/09/iteration-073-home-wifi-security/"',
        'ARTICLE_URL = "https://lnd991.github.io/sns-affiliate-loop/2026/12/11/wireless-keyboard-checklist/"',
    ),
    (
        'ARTICLE_PATH = "C:/Users/chi/Downloads/loop/docs/_posts/2026-12-09-iteration-073-home-wifi-security.md"',
        'ARTICLE_PATH = "C:/Users/chi/Downloads/loop/docs/_posts/2026-12-11-wireless-keyboard-checklist.md"',
    ),
    (
        'AFFILIATE_URL = "https://www.amazon.co.jp/dp/B0CDWRJ32Q/?tag=loopbg-22"',
        'AFFILIATE_URL = "https://www.amazon.co.jp/dp/B07PJW2X2F/?tag=loopbg-22"',
    ),
]
for a, b in repls:
    assert a in src, a
    src = src.replace(a, b)

start = src.index("ITEMS = [")
end = src.index("\n]\n", start) + len("\n]\n")
src = src[:start] + items + "\n" + src[end:]

out = HERE / "build_wireless_keyboard_longform.py"
out.write_text(src, encoding="utf-8")
print("wrote", out)
