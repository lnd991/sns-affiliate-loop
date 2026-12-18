import re
from pathlib import Path

POSTS = Path('C:/Users/chi/Downloads/loop/docs/_posts')
files = list(POSTS.glob('*.md'))

# 全ファイルの permalink 集計
def get_permalink(f):
    content = f.read_text(encoding='utf-8', errors='ignore')
    m = re.search(r'^permalink:\s*"?([^"\s]+)"?\s*$', content, re.M)
    return m.group(1) if m else None

permalinks = {}
for f in files:
    p = get_permalink(f)
    if p:
        permalinks[p.rstrip('/') + '/'] = f

fixed_permalinks = 0
unlinked = 0

for f in files:
    content = f.read_text(encoding='utf-8', errors='ignore')
    original = content
    for m in list(re.finditer(r'\[([^\]]+)\]\((/sns-affiliate-loop/[^)]+)\)', content)):
        url = m.group(2)
        norm = url.rstrip('/') + '/'
        if norm in permalinks:
            continue
        # URL からターゲットファイル名を推定
        parts = url.strip('/').split('/')
        if len(parts) < 6:
            continue
        lang, y, mo, d, slug = parts[1], parts[2], parts[3], parts[4], parts[5]
        target = None
        for cand in [f'{y}-{mo}-{d}-{slug}-{lang}.md', f'{y}-{mo}-{d}-{slug}.md']:
            if (POSTS / cand).exists():
                target = POSTS / cand
                break
        if target is not None:
            # ファイルは存在する → permalink を標準形式に修正
            tp = get_permalink(target)
            std = f'/{lang}/{y}/{mo}/{d}/{slug}/'
            if tp != std:
                tc = target.read_text(encoding='utf-8', errors='ignore')
                tc = tc.replace(f'permalink: {tp}', f'permalink: {std}', 1)
                tc = tc.replace(f'permalink: "{tp}"', f'permalink: "{std}"', 1)
                target.write_text(tc, encoding='utf-8', newline='')
                permalinks[std] = target
                fixed_permalinks += 1
                print(f'Fixed permalink: {target.name}: {tp} -> {std}')
        else:
            # 本当に存在しない → リンク解除
            content = content.replace(m.group(0), m.group(1), 1)
            unlinked += 1
            print(f'Unlinked in {f.name}: {url}')
    if content != original:
        f.write_text(content, encoding='utf-8', newline='')

print(f'Fixed permalinks: {fixed_permalinks}, Unlinked: {unlinked}')