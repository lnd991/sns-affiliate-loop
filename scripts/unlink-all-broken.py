import re
from pathlib import Path

POSTS = Path('C:/Users/chi/Downloads/loop/docs/_posts')
fixed = 0

for f in POSTS.glob('*.md'):
    content = f.read_text(encoding='utf-8', errors='ignore')
    changed = False
    for m in list(re.finditer(r'\[([^\]]+)\]\((/sns-affiliate-loop/([a-z]{2}(?:-[a-z]{2})?)/[^)]+)\)', content)):
        url = m.group(2)
        parts = url.strip('/').split('/')  # sns-affiliate-loop <lang> YYYY MM DD slug
        if len(parts) < 6:
            continue
        lang, y, mo, d, slug = parts[1], parts[2], parts[3], parts[4], parts[5]
        # リンク先の言語ロケールと対象ファイルの拡張子を言語コードから推定
        candidates = [
            POSTS / f'{y}-{mo}-{d}-{slug}-{lang}.md',
            POSTS / f'{y}-{mo}-{d}-{slug}.md',
        ]
        # ポルトガル語の特別扱い等
        if lang == 'pt-br':
            candidates.insert(0, POSTS / f'{y}-{mo}-{d}-{slug}-pt-br.md')
        if not any(c.exists() for c in candidates):
            content = content.replace(m.group(0), m.group(1), 1)
            changed = True
            fixed += 1
            print(f'Unlinked in {f.name}: {url}')
    if changed:
        f.write_text(content, encoding='utf-8', newline='')

print(f'Total unlinked: {fixed}')