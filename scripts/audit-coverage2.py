import glob, re

DISCLOSURE = {
 'en': r'affiliate advertising|contains affiliate',
 'es': r'afiliaci', 'fr': r"affiliation", 'ru': r'партнёрск',
 'it': r'affiliazione|affiliate', 'de': r'Affiliate-Werbung|Werbelink', 'ko': r'제휴',
 'hi': r'एफिलिएट', 'ar': r'تابعة', 'zh': r'联盟', 'id': r'afiliasi',
 'tr': r'satış ortaklığı', 'bn': r'অ্যাফিলিয়েট', 'ur': r'ملحق', 'am': r'አፊሊየት', 'pt-br': r'afiliad',
}

print('lang   files  link  real-disc  link-no-disc')
problems = []
for code, pat in DISCLOSURE.items():
    files = glob.glob(f'C:/Users/chi/Downloads/loop/docs/_posts/*-{code}.md')
    n_link = n_disc = n_bad = 0
    for f in files:
        content = open(f, encoding='utf-8', errors='ignore').read()
        # front matter を除去
        parts = re.split(r'^---\s*$', content, maxsplit=2, flags=re.M)
        body = parts[2] if len(parts) >= 3 else content
        # Markdown URL と素のURLを除去
        body_clean = re.sub(r'\]\([^)]*\)', ']', body)
        body_clean = re.sub(r'https?://\S+', '', body_clean)
        has_link = re.search(r'^affiliate_link:', content, re.M) is not None
        has_disc = re.search(pat, body_clean, re.I) is not None
        if has_link: n_link += 1
        if has_disc: n_disc += 1
        if has_link and not has_disc:
            n_bad += 1
            problems.append(f.split(chr(92))[-1].split('/')[-1])
    print(f'{code:6s} {len(files):6d} {n_link:5d} {n_disc:10d} {n_bad:13d}')
print()
print('Total missing real disclosure:', len(problems))
for p in problems[:15]:
    print(' ', p)