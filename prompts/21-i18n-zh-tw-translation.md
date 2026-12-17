# Prompt: i18n translation (Japanese article → Traditional Chinese edition)

語言登錄與發布規則：`I18N.md` 與 `docs/_data/locales.yml`。UI 字串：`docs/_data/ui/zh-TW.yml`。
格式範本：`docs/_posts/2026-12-11-chair-mat-checklist-zh-TW.md`。

## 單篇文章流程

1. 閱讀原文（日文 `.md`）與範本（chair-mat 繁體中文版）。
2. 建立新檔 `docs/_posts/<原檔名>-zh-TW.md`。
   - front matter：`layout: post`、標題與說明以自然的繁體中文翻譯、
     `category` 保持原樣、`translation_key: <slug>`（不含日期前綴）、
     `lang: zh-TW`、`permalink: /zh-tw/<原文日期 YYYY/MM/DD>/<slug>/`、日期與圖片保持原樣。
   - 不要複製 `affiliate` / `affiliate_link` / `affiliate_advertiser`（廣告另行指派）。
3. 完整翻譯正文（標題、表格、清單、總結）。不要加入原文沒有的主張、價格或規格。
   日本制度與機構要具體翻譯，不要過度一般化。數字與單位保持原樣。
4. 內部連結：不要連結日文 URL。若同一批次已有繁體中文版，
   使用 `/sns-affiliate-loop/zh-tw/<原文日期 YYYY/MM/DD>/<slug>/` 並加上繁體中文錨文字。
   否則移除連結，保留純文字。只連結本批次已建立的檔案。
5. 參考資料：標題 `## 參考資料`，來源名稱翻成繁體中文，URL 不變，
   每行結尾加上 `(確認日期: YYYY-MM-DD)`（原文的日期）。
6. 不要修改原文或其他檔案。不要 commit 或 push。

## 完成前檢查

- front matter 完整、`lang: zh-TW`、permalink `/zh-tw/...` 正確
- 沒有 `affiliate_*` 欄位、沒有 `TODO` / placeholder
- 有 `## 參考資料`，每行來源都有 Markdown 連結與確認日期
- 沒有殘留日文 URL 或日文錨文字
- `node scripts/check-posts.js` 對自己的文章沒有錯誤
