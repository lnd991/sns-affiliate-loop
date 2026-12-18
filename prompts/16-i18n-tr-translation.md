# Prompt: i18n translation (Japanese article → Turkish edition)

言語レジストリと公開ルール: `I18N.md` と `docs/_data/locales.yml`。UI文字列: `docs/_data/ui/tr.yml`。
形式の正本テンプレート: `docs/_posts/2026-12-11-chair-mat-checklist-tr.md`。

## 1本ごとの手順

1. 原文（日本語.md）とテンプレート（chair-matトルコ語版）を読む。
2. トルコ語版ファイル `docs/_posts/<原文ファイル名ベース>-tr.md` を新規作成する。
   - front matter: `layout: post`、タイトルと説明文を自然なトルコ語に翻訳、
     `category` は原文のまま、`translation_key: <スラッグ>`（日付プレフィックスなし）、
     `lang: tr`、`permalink: /tr/<原文の日付YYYY/MM/DD>/<スラッグ>/`、日付と画像は原文のまま。
   - `affiliate` / `affiliate_link` / `affiliate_advertiser` は付けない。
   - 原文に `affiliate_link` がある場合、導入文の末尾に
     "Bu Türkçe sürüm, Japonca sürümdeki satış ortaklığı bağlantısını içermez." を付け、
     原文のアフィリエイト開示文は省く。ない場合は付けない。
3. 本文は見出し・表・リスト・まとめまで完全に翻訳する（トルコ語）。原文にない主張・価格・仕様を加えない。
   日本固有の制度・機関・税制等は一般化せず、具体的に訳す
   （例: Japonya Tüketici İşleri Ajansı (Consumer Affairs Agency)、Japonya Sağlık, Çalışma ve Refah Bakanlığı）。数字・単位は原文どおり保持する。
4. 内部リンク: 日本語URLへはリンクしない。トルコ語版が存在するスラッグへのリンクは
   `/sns-affiliate-loop/tr/<そのスラッグの原文日付YYYY/MM/DD>/<スラッグ>/` にトルコ語アンカーでリンクする。
   それ以外はリンクを外してプレーンテキストとして残す。担当バッチ内で作成済みのスラッグのみリンク可。
5. 参考資料は見出しを `## Kaynaklar` とし、出典名をトルコ語化、URLは原文のまま、
   各行末尾を `(kontrol edildi: YYYY-MM-DD)`（原文の日付）とする。
6. 原文（日本語版）は編集しない。他ファイルは編集しない。コミット・pushはしない。

## 完了前チェック

- front matter一式があり `lang: tr` と正しい permalink `/tr/...` になっている
- `affiliate_link` がない、`TODO` / プレースホルダーがない
- `## Kaynaklar` があり、全出典行にMarkdownリンクURLと kontrol edildi 日付がある
- 日本語URLへのリンクや日本語のアンカーが残っていない
- `node scripts/check-posts.js` で自分の記事にエラーがない

## エンコーディング必須ルール（文字化け防止）

- 書き込みは **UTF-8（BOM なし）・LF 改行** で行う。読み書き時に `encoding='utf-8'` を明示し、OS 既定のコードページ（Windows の CP932 等）に依存しない。
- 一度書いたテキストを別コードページで再デコードしない（二重デコード禁止）。
- 出力ファイルに文字化けシグネチャ（`U+FFFD` / 私用領域 `U+E000–U+F8FF` / 半角カナ `U+FF61–U+FF9F` / `U+2001` / `U+2181` / `ÁE` / `ﾂｫﾂｻ`）が無いことを確認する。
- 詳細: `I18N.md` の「文字化け（エンコーディング破損）の原因と防止策」を参照。
