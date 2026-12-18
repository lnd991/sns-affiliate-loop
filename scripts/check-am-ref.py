import re

f = 'C:/Users/chi/Downloads/loop/docs/_posts/2026-12-09-iteration-066-used-pc-windows11-am.md'
with open(f, 'r', encoding='utf-8') as fp:
    content = fp.read()

# The validator expects '## ምንጮች' for Amharic
ref_heading = '## ምንጮች'
idx = content.find(ref_heading)
if idx >= 0:
    print(f'Found "{ref_heading}" at index {idx}')
    print(repr(content[idx:idx+50]))
else:
    print(f'NOT FOUND: {ref_heading}')
    # Search for similar
    for m in re.finditer(r'## .+', content):
        if 'ምንጮች' in m.group() or 'መንጮች' in m.group() or '来源' in m.group() or '参考' in m.group():
            print(f'  Found similar: {m.group()}')