import re
import glob

# --- 1. hi 075: 開示文追加（バリデータが期待する「एफिलिएट」を含む文） ---
f = 'C:/Users/chi/Downloads/loop/docs/_posts/2026-12-09-iteration-075-home-office-security-hi.md'
with open(f, 'r', encoding='utf-8') as fp:
    content = fp.read()
if 'एफिलिएट' not in content:
    parts = content.split('---', 2)
    disclosure = 'इस लेख में एफिलिएट विज्ञापन (उत्पाद लिंक) शामिल हैं।'
    new_content = '---' + parts[1] + '---\n' + disclosure + '\n\n' + parts[2].lstrip()
    with open(f, 'w', encoding='utf-8', newline='') as fp:
        fp.write(new_content)
    print(f'1. Added disclosure: {f.split("/")[-1]}')

# --- 2. ko 2ファイル: 参考URLをMarkdownリンク化 ---
ko_fixes = [
    ('2026-12-09-iteration-080-home-office-website-checklist-ko.md', 'https://www.caa.go.jp'),
    ('2026-12-09-iteration-082-home-office-line-switch-ko.md', 'https://www.soumu.go.jp'),
]
for fname, domain in ko_fixes:
    f = f'C:/Users/chi/Downloads/loop/docs/_posts/{fname}'
    with open(f, 'r', encoding='utf-8', errors='ignore') as fp:
        content = fp.read()
    lines = content.split('\n')
    changed = False
    for i, line in enumerate(lines):
        # 行にURLが裸で含まれ、Markdownリンクになっていない場合
        for m in re.finditer(r'(https?://[^\s\)\]>]+)', line):
            url = m.group(1)
            if url.startswith(domain) and '](' not in line:
                lines[i] = line.replace(url, f'[{url}]({url})', 1)
                changed = True
                break
        if changed:
            break
    if changed:
        with open(f, 'w', encoding='utf-8', newline='') as fp:
            fp.write('\n'.join(lines))
        print(f'2. Fixed ref URL: {fname}')

# --- 3. tr 壊れた内部リンク修正 ---
# laptop-checklist-tr.md: laptop-cooling-pad へのリンクが壊れている（tr版が存在しない場合、リンクを解除）
tr_fixes = [
    ('2026-12-11-laptop-checklist-tr.md', '/sns-affiliate-loop/tr/2026/12/11/laptop-cooling-pad-checklist/'),
    ('2026-12-12-hdmi-matrix-selection-checklist-tr.md', '/sns-affiliate-loop/tr/2026/12/12/hdmi-cable-selection-checklist/'),
    ('2026-12-12-hdmi-switch-selection-checklist-tr.md', '/sns-affiliate-loop/tr/2026/12/12/hdmi-matrix-selection-checklist/'),
]
for fname, broken_url in tr_fixes:
    f = f'C:/Users/chi/Downloads/loop/docs/_posts/{fname}'
    import os
    if not os.path.exists(f):
        print(f'3. SKIP (not found): {fname}')
        continue
    with open(f, 'r', encoding='utf-8', errors='ignore') as fp:
        content = fp.read()
    # リンクを平文に変換 [text](broken_url) -> text
    pattern = r'\[([^\]]+)\]\(' + re.escape(broken_url) + r'\)'
    if re.search(pattern, content):
        content = re.sub(pattern, r'\1', content)
        with open(f, 'w', encoding='utf-8', newline='') as fp:
            fp.write(content)
        print(f'3. Unlinked broken link in: {fname}')

# --- 4. de liquid-glue: 存在しない wood-glue-checklist-de.md へのリンクを解除 ---
f = 'C:/Users/chi/Downloads/loop/docs/_posts/2026-12-11-liquid-glue-checklist-de.md'
with open(f, 'r', encoding='utf-8', errors='ignore') as fp:
    content = fp.read()
broken = '/sns-affiliate-loop/de/2026/12/11/wood-glue-checklist/'
pattern = r'\[([^\]]+)\]\(' + re.escape(broken) + r'\)'
if re.search(pattern, content):
    content = re.sub(pattern, r'\1', content)
    with open(f, 'w', encoding='utf-8', newline='') as fp:
        fp.write(content)
    print(f'4. Unlinked broken link in: liquid-glue-checklist-de.md')

# --- 5. test-new-tr.md 削除 ---
import os
test_file = 'C:/Users/chi/Downloads/loop/docs/_posts/test-new-tr.md'
if os.path.exists(test_file):
    os.remove(test_file)
    print('5. Deleted test-new-tr.md')