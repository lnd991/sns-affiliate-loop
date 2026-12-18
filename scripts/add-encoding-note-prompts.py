import glob

NOTE = """
## エンコーディング必須ルール（文字化け防止）

- 書き込みは **UTF-8（BOM なし）・LF 改行** で行う。読み書き時に `encoding='utf-8'` を明示し、OS 既定のコードページ（Windows の CP932 等）に依存しない。
- 一度書いたテキストを別コードページで再デコードしない（二重デコード禁止）。
- 出力ファイルに文字化けシグネチャ（`U+FFFD` / 私用領域 `U+E000–U+F8FF` / 半角カナ `U+FF61–U+FF9F` / `U+2001` / `U+2181` / `ÁE` / `ﾂｫﾂｻ`）が無いことを確認する。
- 詳細: `I18N.md` の「文字化け（エンコーディング破損）の原因と防止策」を参照。
"""

files = sorted(glob.glob('C:/Users/chi/Downloads/loop/prompts/*i18n*translation*.md'))
updated = 0
for f in files:
    content = open(f, encoding='utf-8', errors='ignore').read()
    if 'エンコーディング必須ルール' in content:
        continue
    with open(f, 'a', encoding='utf-8', newline='') as fp:
        fp.write(NOTE if content.endswith('\n') else '\n' + NOTE)
    updated += 1

print(f'Updated {updated} / {len(files)} prompt files')