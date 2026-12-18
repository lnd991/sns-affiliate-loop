import glob, re, collections

# 拡張シグネチャ: U+FFFD, 私用領域, 半角カナ断片, U+2001, U+2181, ÁE型
SIG = re.compile(r'[\ufffd\ue000-\uf8ff\u2001\u2181]|ÁE|ﾂ[ｫｻｰ]|ﾅ')

result = collections.Counter()
samples = collections.defaultdict(list)
for f in glob.glob('C:/Users/chi/Downloads/loop/docs/_posts/*.md'):
    content = open(f, encoding='utf-8', errors='ignore').read()
    hits = len(SIG.findall(content))
    if hits:
        name = f.split(chr(92))[-1].split('/')[-1]
        code = re.search(r'-([a-z]{2}(?:-[a-z]{2})?)\.md$', name)
        code = code.group(1) if code else 'ja'
        result[code] += 1
        samples[code].append((name, hits))

for code, n in sorted(result.items()):
    print(f'{code:6s} {n:4d} files affected')
print()
for code in ['it', 'ja', 'ko', 'tr', 'am', 'zh', 'de', 'en']:
    if samples[code]:
        print(f'--- {code} top files ---')
        for name, hits in sorted(samples[code], key=lambda x: -x[1])[:5]:
            print(f'  {hits:4d}  {name}')