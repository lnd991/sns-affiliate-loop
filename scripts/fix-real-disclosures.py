import glob, re

TARGETS = {
 'en': ('affiliate advertising|contains affiliate', 'This article contains affiliate advertising (product links).'),
 'it': ('affiliazione|affiliate', 'Questo articolo contiene pubblicità di affiliazione (link a prodotti).'),
 'de': ('Affiliate-Werbung|Werbelink', 'Dieser Artikel enthält Affiliate-Werbung (Produktlinks).'),
}

fixed = 0
for code, (pat, disclosure) in TARGETS.items():
    for f in glob.glob(f'C:/Users/chi/Downloads/loop/docs/_posts/*-{code}.md'):
        content = open(f, encoding='utf-8', errors='ignore').read()
        if not re.search(r'^affiliate_link:', content, re.M):
            continue
        parts = re.split(r'^(---\s*)$', content, maxsplit=2, flags=re.M)
        # parts: ['', '---', '\nfront...\n', '---', '\nbody']
        if len(parts) < 5:
            continue
        fm_block = parts[0] if parts[0] else ''
        fm = parts[2]
        body = parts[4]
        body_clean = re.sub(r'\]\([^)]*\)', ']', body)
        body_clean = re.sub(r'https?://\S+', '', body_clean)
        if re.search(pat, body_clean, re.I):
            continue
        new_body = '\n' + disclosure + '\n' + body if not body.startswith('\n') else '\n' + disclosure + '\n' + body
        new_content = fm_block + '---' + fm + '---' + new_body
        open(f, 'w', encoding='utf-8', newline='').write(new_content)
        fixed += 1
        print(f'Added disclosure: {f.split(chr(92))[-1].split("/")[-1]}')

print(f'Total fixed: {fixed}')