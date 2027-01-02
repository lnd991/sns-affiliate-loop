import glob, re, json, os
from bisect import bisect_right

# リポジトリルートからの相対パスで動作（GitHub Actions でも同じ）
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# baseurl を _config.yml から取得（クライアント用 JSON の URL に前置するため）
def read_baseurl():
    cfg = os.path.join(ROOT, 'docs', '_config.yml')
    try:
        with open(cfg, encoding='utf-8') as fh:
            m = re.search(r'^baseurl:\s*"?([^"\n]*)"?\s*$', fh.read(), re.M)
        b = (m.group(1).strip() if m else '').rstrip('/')
        return b
    except OSError:
        return ''

BASEURL = read_baseurl()

def list_post_files():
    root = os.path.join(ROOT, 'docs', '_posts')
    out = []
    for dirpath, dirnames, filenames in os.walk(root):
        # サブディレクトリは Jekyll が記事として扱わないため除外する
        # （32=作業残骸、2026-12-11/2026-12-12=重複下書き）
        if dirpath != root:
            continue
        for fn in filenames:
            if fn.endswith('.md'):
                out.append(os.path.join(dirpath, fn))
    return sorted(out)

files = list_post_files()
by_key = {}
by_lang = {}
by_url = {}

def slug_from_filename(name):
    base = os.path.basename(name)
    m = re.match(r'\d{4}-\d{2}-\d{2}-(.+)\.md$', base)
    slug = m.group(1) if m else base[:-3]
    # ファイル名末尾の言語サフィックスは slug から除く（-hi / -pt-br など）
    return re.sub(r'-(pt-br|zh-cn|zh-tw|ko|hi|ar|tr|ha|sw|en|de|es|fr|id|it|ru|cs|he|ms|nl|sv|uk|ne|th|tl|vi|ur|bn|am|fa|pl)$', '', slug)

def yaml_unquote(s):
    s = s.strip()
    if (s.startswith('"') and s.endswith('"')) or (s.startswith("'") and s.endswith("'")):
        return s[1:-1]
    return s

def yaml_unquote_keep_inner(s):
    # 外側の引用符だけ外し、中身（日付など）はそのまま返す
    return yaml_unquote(s)

for f in files:
    name = os.path.basename(f)
    with open(f, encoding='utf-8') as fh:
        text = fh.read()
    head = text[:3000]
    # published: false の記事は索引・hreflang対象から外す（2027-01-02 剪定対応）
    if re.search(r'^published:\s*false\s*$', head, re.M):
        continue
    tk = re.search(r'^translation_key: (.+)$', head, re.M)
    lang = re.search(r'^lang: (.+)$', head, re.M)
    pm = re.search(r'^permalink: (.+)$', head, re.M)
    dt = re.search(r'^date: (.+)$', head, re.M)
    title = re.search(r'^title: (.+)$', head, re.M)
    img = re.search(r'^image: (.+)$', head, re.M)
    cat = re.search(r'^category: (.+)$', head, re.M)

    lang_code = yaml_unquote(lang.group(1)) if lang else 'ja'
    # date は引用符付きでも正しく parse する（例: date: "2026-12-09 00:00:00 +0900"）
    date_raw = yaml_unquote(dt.group(1)) if dt else ''
    date_match = re.match(r'(\d{4})-(\d{2})-(\d{2})', date_raw)
    date_key = date_match.group(0) if date_match else '1970-01-01'
    # ファイル名に言語サフィックスがあるのに lang: が無い場合は補正する
    # （例: 2026-12-12-desk-corner-shelf-checklist-hi.md → hi 記事として扱う）
    suffix = re.search(r'-(pt-br|zh-cn|zh-tw|ko|hi|ar|tr|ha|sw|en|de|es|fr|id|it|ru|cs|he|ms|nl|sv|uk|ne|th|tl|vi|ur|bn|am|fa|pl)\.md$', name)
    if lang_code == 'ja' and suffix:
        lang_code = suffix.group(1)
    if pm:
        url = yaml_unquote(pm.group(1))
        # 言語サフィックス付き slug は正規化する（例: /hi/.../xxx-hi/ → /hi/.../xxx/）
        if suffix and lang_code != 'ja':
            seg_prefix = '/' + lang_code.lower() + '/'
            if url.startswith(seg_prefix):
                body = url[len(seg_prefix):]
                if re.search(r'-(pt-br|zh-cn|zh-tw|ko|hi|ar|tr|ha|sw|en|de|es|fr|id|it|ru|cs|he|ms|nl|sv|uk|ne|th|tl|vi|ur|bn|am|fa|pl)/$', body):
                    body = re.sub(r'-(pt-br|zh-cn|zh-tw|ko|hi|ar|tr|ha|sw|en|de|es|fr|id|it|ru|cs|he|ms|nl|sv|uk|ne|th|tl|vi|ur|bn|am|fa|pl)/$', '/', body)
                    url = seg_prefix + body
                elif not url.endswith('/'):
                    url = url + '/'
    else:
        slug = slug_from_filename(name)
        y, mo, dd = date_key.split('-')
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
        full['date'] = date_key
    if img:
        full['image'] = yaml_unquote(img.group(1))
    # 読了分数の概算（post-card.html の content strip_html size / 500 + 1 に近似）
    full['minutes'] = len(text) // 500 + 1
    by_lang.setdefault(lang_code, []).append((date_key, name, full))

# 日付降順・同日内はファイル名降順（Jekyll の site.posts 順序に近似）。
# ※ 旧実装は「日付降順ソート→ファイル名昇順ソート」の2段ソートで、
#   後のソートが日付順を上書きして古い順になっていたため修正。
out_by_lang = {}
for lang, items in by_lang.items():
    items.sort(key=lambda x: (x[0], x[1]), reverse=True)
    out_by_lang[lang] = [it[2] for it in items]

# by_url: prev（older）/ next（newer）/ related を precompute
for lang, lst in out_by_lang.items():
    # カテゴリ別の位置リスト（関連記事の同カテゴリ優先を二分探索で引く）
    cat_positions = {}
    for idx, e in enumerate(lst):
        cat_positions.setdefault(e.get('category', ''), []).append(idx)
    n = len(lst)
    for i, e in enumerate(lst):
        nav = {'lang': lang, 'title': e.get('title', ''), 'image': e.get('image', '')}
        if i + 1 < len(lst):
            nav['prev_url'] = lst[i+1]['url']
            nav['prev_title'] = lst[i+1].get('title', '')
        if i - 1 >= 0:
            nav['next_url'] = lst[i-1]['url']
            nav['next_title'] = lst[i-1].get('title', '')
        # 関連記事3件: 自分以降→先頭へ回転した順で同カテゴリ優先、不足分は他カテゴリ。
        # 旧レイアウトの言語内全件走査 O(n^2) をここで O(log n) に置き換える。
        positions = cat_positions.get(e.get('category', ''), [])
        start = bisect_right(positions, i)
        same_idx = (positions[start:] + positions[:start])[:3]
        related = [lst[j] for j in same_idx]
        if len(related) < 3 and n > 1:
            chosen = set(same_idx) | {i}
            k = 1
            while len(related) < 3 and k < n:
                j = (i + k) % n
                if j not in chosen:
                    related.append(lst[j])
                k += 1
        if related:
            nav['related'] = [r['url'] for r in related]
        by_url[e['url']] = nav

out = {'by_key': by_key, 'by_lang': out_by_lang, 'by_url': by_url}
out_path = os.path.join(ROOT, 'docs', '_data', 'posts_index.json')
with open(out_path, 'w', encoding='utf-8') as fh:
    json.dump(out, fh, ensure_ascii=False, separators=(',', ':'))
print('written. by_key:', len(by_key), 'langs:', len(out_by_lang), 'by_url:', len(by_url))
print('size: %.1f MB' % (os.path.getsize(out_path) / 1048576))
