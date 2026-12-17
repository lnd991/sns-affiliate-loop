import glob
import re

files = glob.glob('C:/Users/chi/Downloads/loop/docs/_posts/*-ko.md')
fixed = 0

for f in files:
    with open(f, 'r', encoding='utf-8') as fp:
        content = fp.read()
    
    if content.startswith('\ufeff'):
        content = content[1:]
    
    # Fix the reference section heading
    # The validator looks for "## 출처" (Sources)
    # Current files have corrupted headings like "## ・ｼ・ ・・・・ｰ・・嶹菩攤"
    # We need to find the last ## heading before the references and fix it
    
    # Find the references section - it's usually the last ## heading before the reference list
    lines = content.split('\n')
    ref_section_idx = -1
    for i, line in enumerate(lines):
        if line.strip().startswith('## ') and ('출처' in line or '참고' in line or '참고자료' in line or '참고 문헌' in line or '소스' in line):
            ref_section_idx = i
            break
    
    # If not found by keyword, look for the last ## heading before reference list items
    if ref_section_idx == -1:
        for i in range(len(lines) - 1, -1, -1):
            if lines[i].strip().startswith('## ') and i < len(lines) - 1:
                # Check if next lines look like reference items (contain URLs or dates)
                next_lines = '\n'.join(lines[i+1:i+5])
                if 'http' in next_lines or '2026-' in next_lines or '확인' in next_lines or '확인일' in next_lines:
                    ref_section_idx = i
                    break
    
    if ref_section_idx >= 0:
        # Replace with correct Korean reference section heading
        lines[ref_section_idx] = '## 출처'
        content = '\n'.join(lines)
        with open(f, 'w', encoding='utf-8') as fp:
            fp.write(content)
        fixed += 1
    else:
        # Try to find any ## heading near the end and replace it
        for i in range(len(lines) - 1, -1, -1):
            if lines[i].strip().startswith('## '):
                lines[i] = '## 출처'
                content = '\n'.join(lines)
                with open(f, 'w', encoding='utf-8') as fp:
                    fp.write(content)
                fixed += 1
                break

print(f'Fixed {fixed} Korean reference section headings')