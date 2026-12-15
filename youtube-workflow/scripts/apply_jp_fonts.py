"""Put Japanese rounded fonts first in component font stacks.

Replaces the generic Inter/Space Grotesk stacks in remotion-composer
components with stacks that start with M PLUS Rounded 1c (body) /
Zen Maru Gothic (headings) so Japanese glyphs use the rounded faces
instead of the system fallback.
"""

from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
COMPONENTS = ROOT / "remotion-composer" / "src" / "components"

BODY = "'M PLUS Rounded 1c', 'Zen Maru Gothic', Inter, system-ui, sans-serif"
HEAD = "'Zen Maru Gothic', 'M PLUS Rounded 1c', 'Space Grotesk', Inter, system-ui, sans-serif"

SUBS = [
    ('"Inter, system-ui, sans-serif"', f'"{BODY}"'),
    ('"Inter, sans-serif"', "\"'M PLUS Rounded 1c', 'Zen Maru Gothic', Inter, sans-serif\""),
    ('"Inter, -apple-system, sans-serif"', "\"'M PLUS Rounded 1c', 'Zen Maru Gothic', Inter, -apple-system, sans-serif\""),
    ('"Space Grotesk, Inter, system-ui, sans-serif"', f'"{HEAD}"'),
    ("\"'Space Grotesk', Inter, sans-serif\"", "\"'Zen Maru Gothic', 'M PLUS Rounded 1c', 'Space Grotesk', Inter, sans-serif\""),
]


def main() -> None:
    changed = []
    for p in COMPONENTS.rglob("*.tsx"):
        txt = p.read_text(encoding="utf-8")
        orig = txt
        for a, b in SUBS:
            txt = txt.replace(a, b)
        if txt != orig:
            p.write_text(txt, encoding="utf-8")
            changed.append(str(p.relative_to(COMPONENTS)))
    print("changed:", changed)


if __name__ == "__main__":
    main()
