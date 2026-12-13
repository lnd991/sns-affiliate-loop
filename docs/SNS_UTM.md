# SNS 流入用 UTM パラメータ規約

## 目的
SNS（YouTube / TikTok / Instagram）からの流入を GA4 で正確に分離計測し、チャネル別・記事別のセッション・直帰率・記事到達・`affiliate_click` を把握する。

---

## UTM 設計規則

| パラメータ | 値のルール | 例 |
|---|---|---|
| `utm_source` | プラットフォーム識別子（固定値） | `youtube` / `tiktok` / `instagram` |
| `utm_medium` | メディア種別（固定値） | `social` |
| `utm_campaign` | 記事スラッグ（ファイル名から `.md` 除く） | `iteration-066-used-pc-windows11` |
| `utm_content` | 配置箇所・形式（任意・推奨） | `description` / `pinned_comment` / `story_link` / `reel_caption` / `profile_link` |
| `utm_term` | キーワード・検索語（任意） | ショート動画のフックキーワード等 |

### 完全な URL 例

```
https://lnd991.github.io/sns-affiliate-loop/2026/12/09/iteration-066-used-pc-windows11/?utm_source=youtube&utm_medium=social&utm_campaign=iteration-066-used-pc-windows11&utm_content=description
```

---

## プラットフォーム別 推奨配置

| プラットフォーム | 配置箇所 | `utm_content` 値 | 備考 |
|---|---|---|---|
| **YouTube** | 概要欄 1 行目 | `description` | チャプター直前に記事 URL 配置 |
| YouTube | 固定コメント | `pinned_comment` | 「詳細はブログ記事で👇」＋ URL |
| YouTube | コミュニティ投稿 | `community_post` | 公開連動で投稿する場合 |
| **TikTok** | プロフィールリンク | `profile_link` | リンクインバイオ（`/links/`）経由 |
| TikTok | 動画キャプション | `caption` | URL 非クリック可、誘導文のみ |
| TikTok | 固定コメント | `pinned_comment` | 「プロフィールのリンクから詳細👆」 |
| **Instagram** | プロフィールリンク | `profile_link` | リンクインバイオ（`/links/`）経由 |
| Instagram | リールキャプション | `reel_caption` | 「プロフィールリンクから詳細」 |
| Instagram | ストーリーズ リンクスタンプ | `story_link` | 24h 限定、ハイライト保存時は `story_highlight` |
| Instagram | フィード投稿キャプション | `feed_caption` | 「プロフィールリンクから詳細」 |

---

## 実装チェックリスト

- [ ] 記事公開ワークフローで UTM 付き URL を自動生成（`scripts/generate-utm-urls.js` 等）
- [ ] `check-posts.js` で front matter `utm_campaign` がスラッグと一致すること検証
- [ ] GA4 で `utm_source` 別の探索レポート・ダッシュボード作成
- [ ] SNS 投稿テンプレート（Notion / Sheets）に UTM 列を追加
- [ ] 短縮 URL（bit.ly 等）を使わない＝GA4 でパラメータそのまま取得

---

## GA4 確認クエリ（探索レポート用）

| ディメンション | 指標 | フィルタ |
|---|---|---|
| `Session source / medium` / `Campaign` | `Sessions` / `Engaged sessions` / `Average engagement time` / `Event count (affiliate_click)` | `utm_medium = social` |

---

## 更新履歴

| 日付 | 変更内容 |
|---|---|
| 2026-12-14 | 初版作成（Phase 0 土台整備） |