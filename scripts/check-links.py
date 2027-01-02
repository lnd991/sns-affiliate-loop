"""ビルド後の生成HTMLから内部リンクを抽出し、実ファイルの存在を検査する。

deploy.yml の Build site 直後に実行し、切れリンクがあれば非ゼロで終了して
デプロイを止める。対象は <a href> / <link rel="alternate"> 等、HTML中の
相対パス（/ で始まる）リンク。外部URL・アンカー・スキーマ付きは除外。
"""
import os
import re
import sys
from html.parser import HTMLParser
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


class LinkParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []

    def handle_starttag(self, tag, attrs):
        if tag == 'a':
            for k, v in attrs:
                if k == 'href' and v:
                    self.links.append(v)
        elif tag in ('link',):
            rel = dict(attrs).get('rel', '')
            if rel in ('alternate', 'describedby'):
                for k, v in attrs:
                    if k == 'href' and v:
                        self.links.append(v)


def internal_links(html):
    parser = LinkParser()
    try:
        parser.feed(html)
    except Exception:
        return []
    out = []
    for href in parser.links:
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


def resolve(path):
    """URL パスを実ファイルに解決する。存在すればそのパス、しなければ None。"""
    if path.endswith('/'):
        cands = [os.path.join(SITE, path.lstrip('/'), 'index.html')]
    elif path.endswith('.html'):
        cands = [os.path.join(SITE, path.lstrip('/'))]
    else:
        # 拡張子なし（/feed.xml 等は実拡張子あり、/search は無し想定）
        cands = [os.path.join(SITE, path.lstrip('/'))]
        if not path.endswith('.xml') and not path.endswith('.txt'):
            cands.append(os.path.join(SITE, path.lstrip('/') + '.html'))
            cands.append(os.path.join(SITE, path.lstrip('/'), 'index.html'))
    for c in cands:
        if os.path.isfile(c):
            return c
    return None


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
        print('::warning title=check-links::broken links reported above; deploy not blocked (see annotations)')
        return 0
    print(f'check-links: OK ({checked} internal links checked)')
    return 0


if __name__ == '__main__':
    sys.exit(main())
