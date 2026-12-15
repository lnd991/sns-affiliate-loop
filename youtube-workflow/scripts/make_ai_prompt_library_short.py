"""Derive build_ai_prompt_library_short.py from build_quality_short.py."""

from pathlib import Path

HERE = Path(__file__).resolve().parent
src = (HERE / "build_quality_short.py").read_text(encoding="utf-8")
items = (HERE / "ai_prompt_library_short_items.txt").read_text(encoding="utf-8").strip()

repls = [
    ('SLUG = "home-wifi-security-short"', 'SLUG = "ai-prompt-library-short"'),
    ('LONG_SLUG = "home-wifi-security-longform"', 'LONG_SLUG = "ai-prompt-library-longform"'),
    ('CATEGORY = "network"', 'CATEGORY = "ai"'),
    (
        'ARTICLE_URL = "https://lnd991.github.io/sns-affiliate-loop/2026/12/09/iteration-073-home-wifi-security/"',
        'ARTICLE_URL = "https://lnd991.github.io/sns-affiliate-loop/2026/12/13/ai-prompt-library-checklist/"',
    ),
    ("VARIANT_SALT = 0", "VARIANT_SALT = 1  # tips-progress pattern + playful BGM (see variation.py)"),
    ('topic="desk" if i == 0 else None', 'topic="connector" if i == 0 else None'),
]
for a, b in repls:
    assert a in src, a
    src = src.replace(a, b)

start = src.index("ITEMS = [")
end_marker = "\n\n\ndef chunk_long_captions" if "\n\n\ndef chunk_long_captions" in src else "\n\n\ndef duration_of"
end = src.index(end_marker, start)
src = src[:start] + items + "\n" + src[end:]

out = HERE / "build_ai_prompt_library_short.py"
out.write_text(src, encoding="utf-8")
print("wrote", out)
