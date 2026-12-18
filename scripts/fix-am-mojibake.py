import glob
import re

# アムハラ語 mojibake: UTF-8 bytes が CP932 として誤デコードされた
# 逆変換: text.encode('cp932').decode('utf-8')

ETHIOPIC = re.compile(r'[\u1200-\u137F]')
fixed_files = 0
fixed_lines = 0
failed_lines = 0

for f in glob.glob('C:/Users/chi/Downloads/loop/docs/_posts/*-am.md'):
    with open(f, 'r', encoding='utf-8', errors='ignore') as fp:
        content = fp.read()
    if content.startswith('\ufeff'):
        content = content[1:]
    lines = content.split('\n')
    changed = False
    for i, line in enumerate(lines):
        if not line.strip():
            continue
        try:
            candidate = line.encode('cp932').decode('utf-8')
        except (UnicodeEncodeError, UnicodeDecodeError):
            continue
        # 復元結果がエチオピア文字を含み、元より文字化けが少ない場合のみ採用
        if ETHIOPIC.search(candidate) and len(candidate) < len(line):
            lines[i] = candidate
            changed = True
            fixed_lines += 1
    if changed:
        new_content = '\n'.join(lines)
        with open(f, 'w', encoding='utf-8', newline='') as fp:
            fp.write(new_content)
        fixed_files += 1

print(f'Fixed files: {fixed_files}, Fixed lines: {fixed_lines}')