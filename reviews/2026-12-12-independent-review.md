# 独立レビュー記録 — 2026-12-12 日本語記事8本

独立レビュー担当（生成担当とは別セッション）が `prompts/03-review.md` と `docs/_data/editorial.yml` に従って判定した結果。

| 記事 | 判定 |
| --- | --- |
| 2026-12-12-password-manager-mfa-checklist.md | PASS |
| 2026-12-12-screen-sharing-safety-checklist.md | PASS |
| 2026-12-12-secure-file-sharing-for-remote-work.md | PASS |
| 2026-12-12-meeting-recording-retention-and-deletion.md | PASS |
| 2026-12-12-backup-restore-drill-checklist.md | PASS |
| 2026-12-12-email-misdelivery-prevention-checklist.md | PASS |
| 2026-12-12-freelance-scope-change-checklist.md | 初回FAIL → 修正 |
| 2026-12-12-secure-disposal-for-remote-work.md | PASS |

## 初回FAILと修正

- `freelance-scope-change-checklist.md`: 参考資料で社内記事を「独立行政法人情報処理推進機構」と誤記し、広告を含む内部ページを出典としていた。内部記事への参照を参考資料から削除し、IPAのモデル契約資料のみを出典とした。
- 他の7本: 出典URL、確認日、カテゴリ、PR表記なし、プレースホルダーなし、出典の誇張なしを確認。

## 検証

- `node scripts/check-posts.js`: 3652本、全チェックPASS。
- `docs/assets/img/post-448.svg`〜`post-455.svg`: 生成済み、記事の `image` と一致。
- アフィリエイトリンク、価格、在庫、ランキング、使用体験の記述なし。

## 停止位置

利用者指示により、ここで追加を停止。次回再開時は8本のライブ表示、sitemap、Pagesビルド、pushed HEADを確認してから継続する。
