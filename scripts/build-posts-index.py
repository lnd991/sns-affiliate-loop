import glob, re, json, os

# リポジトリルートからの相対パスで動作（GitHub Actions でも同じ）
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
files = sorted(glob.glob(os.path.join(ROOT, 'docs', '_posts', '*.md')))
by_key = {}
by_lang = {}
by_url = {}

def slug_from_filename(name):
    base = os.path.basename(name)
    m = re.match(r'\d{4}-\d{2}-\d{2}-(.+)\.md$', base)
    return m.group(1) if m else base[:-3]

def yaml_unquote(s):
    s = s.strip()
    if (s.startswith('"') and s.endswith('"')) or (s.startswith("'") and s.endswith("'")):
        return s[1:-1]
    return s

for f in files:
    name = os.path.basename(f)
    with open(f, encoding='utf-8') as fh:
        text = fh.read()
    head = text[:900]
    tk = re.search(r'^translation_key: (.+)$', head, re.M)
    lang = re.search(r'^lang: (.+)$', head, re.M)
    pm = re.search(r'^permalink: (.+)$', head, re.M)
    dt = re.search(r'^date: (\S+)', head, re.M)
    title = re.search(r'^title: (.+)$', head, re.M)
    img = re.search(r'^image: (.+)$', head, re.M)
    cat = re.search(r'^category: (.+)$', head, re.M)

    lang_code = yaml_unquote(lang.group(1)) if lang else 'ja'
    if pm:
        url = yaml_unquote(pm.group(1))
    else:
        slug = slug_from_filename(name)
        d = dt.group(1) if dt else '2026-12-09'
        y, mo, dd = d.split('-')
        if lang_code == 'ja':
            url = f'/{y}/{mo}/{dd}/{slug}/'
        else:
            url = f'/{lang_code.lower()}/{y}/{mo}/{dd}/{slug}/'

    entry = {'lang': lang_code, 'url': url}
    if tk:
        key = yaml_unquote(tk.group(1))
        by_key.setdefault(key, []).append(entry)
    full = dict(entry)
    if title:
        full['title'] = yaml_unquote(title.group(1))
    if cat:
        full['category'] = yaml_unquote(cat.group(1))
    if dt:
        full['date'] = dt.group(1)
    if img:
        full['image'] = yaml_unquote(img.group(1))
    # 読了分数の概算（post-card.html の content strip_html size / 500 + 1 に近似）
    full['minutes'] = len(text) // 500 + 1
    by_lang.setdefault(lang_code, []).append((dt.group(1) if dt else '', name, full))

# 日付降順・同日内はファイル名昇順（Jekyll の site.posts 順序に近似）
out_by_lang = {}
for lang, items in by_lang.items():
    items.sort(key=lambda x: (x[0], ), reverse=True)
    items.sort(key=lambda x: x[1])
    out_by_lang[lang] = [it[2] for it in items]

# by_url: prev（older）/ next（newer）を precompute
for lang, lst in out_by_lang.items():
    for i, e in enumerate(lst):
        nav = {'lang': lang}
        if i + 1 < len(lst):
            nav['prev_url'] = lst[i+1]['url']
            nav['prev_title'] = lst[i+1].get('title', '')
        if i - 1 >= 0:
            nav['next_url'] = lst[i-1]['url']
            nav['next_title'] = lst[i-1].get('title', '')
        by_url[e['url']] = nav

out = {'by_key': by_key, 'by_lang': out_by_lang, 'by_url': by_url}
out_path = os.path.join(ROOT, 'docs', '_data', 'posts_index.json')
with open(out_path, 'w', encoding='utf-8') as fh:
    json.dump(out, fh, ensure_ascii=False, separators=(',', ':'))
print('written. by_key:', len(by_key), 'langs:', len(out_by_lang), 'by_url:', len(by_url))
print('size: %.1f MB' % (os.path.getsize(out_path) / 1048576))
