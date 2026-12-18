import glob, re, collections

# 広域シグネチャ: 既存 + é+半角カナ・半角カナ一般・既知断片
SIG = re.compile(r'[\ufffd\ue000-\uf8ff\u2001\u2181]|ÁE|é[\uff61-\uff9f]|ﾂ[ｫｻｰ]|ﾅ|\u30fbE')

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
for code in sorted(samples):
    print(f'--- {code} top files ---')
    for name, hits in sorted(samples[code], key=lambda x: -x[1])[:8]:
        print(f'  {hits:4d}  {name}')