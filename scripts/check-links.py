"""ビルド後の生成HTMLから内部リンクを抽出し、実ファイルの存在を検査する。

deploy.yml の Build site 直後に実行し、切れリンクがあれば非ゼロで終了して
デプロイを止める。対象は <a href> / <link rel="alternate"> 等、HTML中の
相対パス（/ で始まる）リンク。外部URL・アンカー・スキーマ付きは除外。
"""
import os
import re
import sys
from urllib.parse import urlparse

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# ローカル実行では docs/_site、Actions では リポジトリルート/_site を探す
SITE_CANDIDATES = (
    os.path.join(ROOT, '_site'),
    os.path.join(ROOT, 'docs', '_site'),
)
SITE = next((p for p in SITE_CANDIDATES if os.path.isdir(p)), SITE_CANDIDATES[0])

# スキップする接頭辞（生成物が常に存在しない/検査不要なパス）
SKIP_PREFIXES = (
    '/assets/',  # 静的アセットは別途存在するが `?v=` クエリを含むため単純照合できない
)


# HTMLParser は18kページで遅いため正規表現で抽出する（対象は a[href] と
# link[rel=alternate|describedby][href] のみ、従来と同じ）。
_A_RE = re.compile(r'<a\b[^>]*?\bhref\s*=\s*(?:"([^"]*)"|' + "'([^']*)'" + r')', re.I)
_LINK_RE = re.compile(r'<link\b[^>]*>', re.I)
_HREF_RE = re.compile(r'\bhref\s*=\s*(?:"([^"]*)"|' + "'([^']*)'" + r')', re.I)
_REL_RE = re.compile(r'\brel\s*=\s*(?:"([^"]*)"|' + "'([^']*)'" + r')', re.I)


def _extract(html):
    links = [a or b for a, b in _A_RE.findall(html)]
    for tag in _LINK_RE.findall(html):
        rel_m = _REL_RE.search(tag)
        rel = (rel_m.group(1) or rel_m.group(2) or '') if rel_m else ''
        if rel in ('alternate', 'describedby'):
            href_m = _HREF_RE.search(tag)
            if href_m:
                links.append(href_m.group(1) or href_m.group(2) or '')
    return links


def internal_links(html):
    out = []
    for href in _extract(html):
        href = href.strip()
        if not href or href.startswith(('#', 'mailto:', 'tel:', 'javascript:', 'http://', 'https://', '//')):
            continue
        path = urlparse(href).path
        if not path.startswith('/'):
            continue
        if path.startswith('/sns-affiliate-loop'):
            path = path[len('/sns-affiliate-loop'):] or '/'
        if path.startswith(SKIP_PREFIXES):
            continue
        out.append(path)
    return out


_EXISTING = None
_RESOLVE_CACHE = {}


def _existing():
    global _EXISTING
    if _EXISTING is None:
        found = set()
        for dirpath, _dirnames, filenames in os.walk(SITE):
            for fn in filenames:
                found.add(os.path.relpath(os.path.join(dirpath, fn), SITE))
        _EXISTING = found
    return _EXISTING


def resolve(path):
    """URL パスを実ファイルに解決する。存在すればそのパス、しなければ None。"""
    if path in _RESOLVE_CACHE:
        return _RESOLVE_CACHE[path]
    rel = path.lstrip('/')
    if path.endswith('/'):
        cands = [os.path.join(rel, 'index.html')]
    elif path.endswith('.html'):
        cands = [rel]
    else:
        cands = [rel]
        if not path.endswith('.xml') and not path.endswith('.txt'):
            cands.append(rel + '.html')
            cands.append(os.path.join(rel, 'index.html'))
    existing = _existing()
    result = next((c for c in cands if c in existing), None)
    _RESOLVE_CACHE[path] = result
    return result


def main():
    if not os.path.isdir(SITE):
        print('check-links: _site not found, skip', file=sys.stderr)
        return 0
    broken = {}
    checked = 0
    for dirpath, dirnames, filenames in os.walk(SITE):
        dirnames[:] = [d for d in dirnames if d not in ('assets',)]
        for fn in filenames:
            if not fn.endswith('.html'):
                continue
            full = os.path.join(dirpath, fn)
            try:
                with open(full, encoding='utf-8') as fh:
                    html = fh.read()
            except (OSError, UnicodeDecodeError):
                continue
            for path in internal_links(html):
                checked += 1
                if resolve(path) is None:
                    rel = os.path.relpath(full, SITE)
                    broken.setdefault(path, []).append(rel)
    if broken:
        print(f'check-links: {len(broken)} broken internal links '
              f'(checked {checked}) in {SITE}')
        for path in sorted(broken)[:100]:
            print(f'  BROKEN {path}  <- {len(broken[path])} pages, e.g. {broken[path][0]}')
            print(f'::error title=Broken internal link::{path} <- {len(broken[path])} pages, e.g. {broken[path][0]}')
        return 1
    print(f'check-links: OK ({checked} internal links checked)')
    return 0


if __name__ == '__main__':
    sys.exit(main())
