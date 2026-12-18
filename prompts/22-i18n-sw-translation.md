# Prompt: i18n translation (Japanese article → Swahili edition)

対象範囲: `docs/_posts/` の日本語記事すべて（固定200本＋2026-12-11以降の新規記事を含む）。新規記事の未翻訳は `node scripts/translation-status.js --lang=<code>` で確認して追加する。
形式の正本テンプレート: `docs/_posts/2026-12-11-chair-mat-checklist-sw.md`。
言語レジストリと公開ルール: `I18N.md` と `docs/_data/locales.yml`。UI文字列: `docs/_data/ui/sw.yml`。
手順書: `prompts/07-next-languages-handoff.md`。

## 1本ごとの手順

1. 原文（日本語.md）とテンプレート（chair-matスワヒリ語版）を読む。
2. スワヒリ語版ファイル `docs/_posts/<原文ファイル名ベース>-sw.md` を新規作成する。
   - front matter: `layout: post`、タイトルと説明文を自然なスワヒリ語（標準スワヒリ語）に翻訳、
     `category` は原文のまま、`translation_key: <スラッグ>`（日付プレフィックスなし）、
     `lang: sw`、`permalink: /sw/<原文の日付YYYY/MM/DD>/<スラッグ>/`、日付と画像は原文のまま。
   - `affiliate` / `affiliate_link` / `affiliate_advertiser` は付けない。
   - 原文に `affiliate_link` がある場合、導入文の末尾に
     "Huu nipangiwa wa Kiswahili hauna viungo vya uhusiano vya toleo la Kijapani."
     を付け、原文のアフィリエイト開示文は省く。ない場合は付けない。
3. 本文は見出し・表・リスト・まとめまで完全に翻訳する。原文にない主張・価格・仕様を加えない。
   日本固有の制度・機関・税制等は、一般化せず原文のままスワヒリ語で忠実に訳す
   （例: Shirika la Uhifadhi wa Wateja la Japani、Wizara ya Afya, Kazi na Ustawi wa Jamii ya Japani）。
   数値・単位・日付は原文どおり西暦数字で保持する。
4. 内部リンク: 日本語URLへはリンクしない。スワヒリ語版が存在する（または今回のバッチで作成される）
   スラッグへのリンクは `/sw/<そのスラッグの原文日付YYYY/MM/DD>/<スラッグ>/` にスワヒリ語アンカーでリンクする。
   それ以外はリンクを外してプレーンテキストとして残す。
   スワヒリ語版スラッグ一覧（このリストと担当割り当て内のバッチ内スラッグへのリンク可）:
   chair-mat-checklist
   （以降、翻訳済みスラッグを随時追加する）
5. 参考資料は見出しを `## Vyanzo` とし、出典名をスワヒリ語化、URLは原文のまま、
   各行末尾を `(tarehe ya uangalizi: YYYY-MM-DD)`（原文の日付）とする。
   注意: 本文の他のh2見出しを `Vyanzo...` で始めない（検証ツールが誤検出する）。
6. 原文（日本語版）は編集しない。`translation_key` は英語フェーズで全200本に付与済み。
7. 他ファイルは編集しない。コミット・pushはしない（統合側がまとめて行う）。

## 完了前チェック

- front matter一式があり `lang: sw` と正しい permalink（`/sw/...`）になっている
- `affiliate_link` がない、`TODO` / プレースホルダーがない
- `## Vyanzo` があり、全出典行にMarkdownリンクURLとtarehe ya uangalizi日付がある
- 日本語URLへのリンクが残っていない（`](/2026/` がない）

## エンコーディング必須ルール（文字化け防止）

- 書き込みは **UTF-8（BOM なし）・LF 改行** で行う。読み書き時に `encoding='utf-8'` を明示し、OS 既定のコードページ（Windows の CP932 等）に依存しない。
- 一度書いたテキストを別コードページで再デコードしない（二重デコード禁止）。
- 出力ファイルに文字化けシグネチャ（`U+FFFD` / 私用領域 `U+E000–U+F8FF` / 半角カナ `U+FF61–U+FF9F` / `U+2001` / `U+2181` / `ÁE` / `ﾂｫﾂｻ`）が無いことを確認する。
- 詳細: `I18N.md` の「文字化け（エンコーディング破損）の原因と防止策」を参照。