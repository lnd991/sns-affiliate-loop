# SNS 制作・運用 クイックリファレンス

---

## 📁 ファイル構成まとめ

| 用途 | パス |
|---|---|
| リンクインバイオ | `docs/links/index.html` → `https://lnd991.github.io/sns-affiliate-loop/links/` |
| UTM 規約 | `docs/SNS_UTM.md` |
| GA4 ディメンション設定 | `docs/GA4_CUSTOM_DIMENSIONS_SETUP.md` |
| GA4 ダッシュボード定義 | `docs/GA4_SNS_DASHBOARD.json` |
| スケジュール雛形 | `docs/SNS_SCHEDULE_TEMPLATE.csv` |
| 制作進行管理 | `docs/SNS_PRODUCTION_TRACKER.csv` |
| 短尺台本（5本） | `drafts/sns/scripts/short-iteration-06{6,7,8,9,0}-*.md` |
| 長尺台本（5本） | `drafts/sns/scripts/long-iteration-06{6,7,8,9,0}-*.md` |
| カルーセル台本（5本） | `drafts/sns/scripts/carousel-iteration-06{6,7,8,9,0}-*.md` |
| ショットリスト（5本） | `drafts/sns/shotlists/shotlist-iteration-06{6,7,8,9,0}-*.md` |
| ショットリスト（全記事） | `drafts/sns/shotlists/shotlist-*.md` (1,561 本) |
| 検証スクリプト | `scripts/check-posts.js` (UTM・SNSリンク検証追加済み) |
| ショットリスト生成 | `scripts/generate-shotlist.js` |
| パイロット台本一括生成 | `scripts/generate-pilot-scripts.js` |

---

## 🚀 今すぐやること（優先順）

### 1. リンクインバイオ ページ公開確認
```bash
# GitHub Pages へ push 後、以下にアクセス
https://lnd991.github.io/sns-affiliate-loop/links/
```
- カテゴリ 6 色・SNS 3 アイコン・ダークモード確認
- プロフィールリンクとして 3 アカウントに設定

### 2. GA4 カスタムディメンション作成（5 分）
`docs/GA4_CUSTOM_DIMENSIONS_SETUP.md` 手順通りに 5 項目作成
- `utm_source` / `utm_medium` / `utm_campaign` / `utm_content` / `utm_term`
- 全て **イベントスコープ**

### 3. パイロット 5 記事の台本レビュー
`drafts/sns/scripts/` の 15 ファイル（短尺 5・長尺 5・カルーセル 5）を確認
- 内容・トーン・CTA 文言の微調整
- 承認後に「Script Status」を `Approved` に更新

### 4. 撮影実行（ショットリストに従う）
`drafts/sns/shotlists/shotlist-iteration-066-used-pc-windows11.md` 等を参照
- 優先度 High: 環境全景・手元チェックリスト・手順実演
- 優先度 Medium: 比較・機器クローズアップ・画面収録
- 命名規則: `shot-{{slug}}-{{id}}.mp4`

### 5. 編集・書き出し
- 短尺: 9:16 / 30-45 秒 / 字幕必須 / カテゴリ色 4px ライン
- 長尺: 16:9 / 5-15 分 / チャプター入り / 概要欄テンプレ使用
- カルーセル: 1:1 or 4:5 / 5-8 枚 / セーフゾーン内に文字

### 6. 投稿・UTM 付与
| プラットフォーム | 配置 | `utm_content` 値 |
|---|---|---|
| YouTube | 概要欄 1 行目 | `description` |
| YouTube | 固定コメント | `pinned_comment` |
| TikTok | プロフィールリンク | `profile_link` |
| TikTok | 固定コメント | `pinned_comment` |
| Reels | キャプション | `reel_caption` |
| Instagram | プロフィールリンク | `profile_link` |
| Instagram | ストーリーズ リンク | `story_link` |
| Carousel | フィードキャプション | `feed_caption` |

### 7. 週次 GA4 レビュー（毎週月曜）
1. 探索レポート `GA4_SNS_DASHBOARD.json` 開く
2. セグメント「YouTube / TikTok / Instagram / 短尺 / 長尺 / カルーセル」で比較
3. `affiliate_click` 到達率・記事別 CVR 確認
4. 翌週スケジュール調整（`SNS_PRODUCTION_TRACKER.csv` 更新）

---

## ✅ 品質ゲート（投稿前チェックリスト）

- [ ] 台本の CTA が「プロフィールリンク/ブログで詳細」になっている
- [ ] 動画内で特定商品名・価格・アフィリエイト URL を言わない・出さない
- [ ] 概要欄・固定コメント・プロフィールリンクの URL に **UTM フル付与** 済み
- [ ] 短縮 URL（bit.ly 等）を使っていない
- [ ] 字幕・テロップが全台詞に入っている（音声オフ対応）
- [ ] カテゴリカラー（4px ライン・バッジ）が適用されている
- [ ] `check-posts.js` で記事の `utm_campaign` がスラッグと一致すること確認済み
- [ ] PR 表記・ADS.md 登録は記事側で完了済み（動画では触れない）

---

## 📊 KPI 追指標（週次）

| 指標 | 目安（パイロット 4 週間） |
|---|---|
| SNS 経由セッション | 週 100+ |
| エンゲージメント率 | 60% 以上 |
| 記事到達（スクロール 90%） | セッションの 30% 以上 |
| `affiliate_click` 発火数 | 週 10+ |
| 記事別 CVR（click/session） | 5% 以上 |

---

## 🔗 アカウント情報

| プラットフォーム | アカウント | チャンネル ID / ユーザー名 |
|---|---|---|
| YouTube | @ai.money.history | `UCkozCGxJ4StE4i7aso8ua-Q` |
| TikTok | @ai.money.history | `tiktok.com/@ai.money.history` |
| Instagram | @ai.money.history | `instagram.com/ai.money.history/` |

---

## 📅 パイロット スケジュール（抜粋）

| 週 | 日付 | 記事 | 種別 | プラットフォーム |
|---|---|---|---|---|
| 1 | 12/16 | 066 used-pc | Short ×3 | TikTok/Reels/Shorts |
| 1 | 12/17 | 067 desk | Short ×3 | TikTok/Reels/Shorts |
| 1 | 12/18 | 068 network | Short ×3 | TikTok/Reels/Shorts |
| 1 | 12/19 | 069 learn | Short ×3 | TikTok/Reels/Shorts |
| 1 | 12/20 | 070 business | Short ×3 | TikTok/Reels/Shorts |
| 1 | 12/21 | 071/072 | Carousel ×2 | Instagram/LinkedIn |
| 2 | 12/23 | 066 | Long | YouTube |
| 2 | 12/25 | 067 | Long | YouTube |
| 2 | 12/27 | 068 | Long | YouTube |
| 2 | 12/29 | 069 | Long | YouTube |
| 2 | 12/31 | 070 | Long | YouTube |

（詳細: `docs/SNS_SCHEDULE_TEMPLATE.csv` / `docs/SNS_PRODUCTION_TRACKER.csv`）

---

## 🛠 よく使うコマンド

```bash
# 記事検証（UTM・SNSリンク含む）
node scripts/check-posts.js

# 特定記事のショットリスト生成
node scripts/generate-shotlist.js --slug=iteration-066-used-pc-windows11

# 全記事ショットリスト再生成
node scripts/generate-shotlist.js --all

# パイロット台本再生成
node scripts/generate-pilot-scripts.js
```

---

## 📝 次のバッチ選定基準（パイロット後）

1. **GA4 で `affiliate_click` 到達上位** の記事スラッグを抽出
2. 同カテゴリの未制作記事を優先（カテゴリバランス考慮）
3. チェックリスト・比較表・判断軸が豊富な記事を優先（台本化しやすい）
4. 季節性・トレンド（確定申告期・新生活期・ボーナス期等）に合わせる