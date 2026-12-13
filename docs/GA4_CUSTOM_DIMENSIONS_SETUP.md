# GA4 カスタムディメンション作成手順書

## 目的
SNS（YouTube / TikTok / Instagram）からの流入を `utm_source` / `utm_medium` / `utm_campaign` / `utm_content` / `utm_term` で分離計測するため、GA4 に **イベントスコープのカスタムディメンション** を 5 つ作成する。

---

## 必要なカスタムディメンション（計 5 つ）

| # | ディメンション名 | スコープ | イベント パラメータ | 説明 |
|---|---|---|---|---|
| 1 | `utm_source` | イベント | `utm_source` | 流入元プラットフォーム（`youtube` / `tiktok` / `instagram`） |
| 2 | `utm_medium` | イベント | `utm_medium` | メディア種別（固定値 `social`） |
| 3 | `utm_campaign` | イベント | `utm_campaign` | 記事スラッグ（例: `iteration-066-used-pc-windows11`） |
| 4 | `utm_content` | イベント | `utm_content` | 配置箇所（`description` / `pinned_comment` / `reel_caption` / `profile_link` 等） |
| 5 | `utm_term` | イベント | `utm_term` | キーワード・検索語（任意、ショート動画のフックワード等） |

---

## 手順（GA4 管理画面）

1. **GA4 プロパティを開く** → 左メニュー **管理（歯車アイコン）**
2. **プロパティ列** → **カスタム定義** → **カスタム ディメンションを作成**
3. 以下を入力して **保存** を 5 回繰り返す：

### 1. utm_source
```
ディメンション名: utm_source
範囲: イベント
イベント パラメータ: utm_source
説明: SNS流入元プラットフォーム（youtube/tiktok/instagram）
```

### 2. utm_medium
```
ディメンション名: utm_medium
範囲: イベント
イベント パラメータ: utm_medium
説明: メディア種別（固定値 social）
```

### 3. utm_campaign
```
ディメンション名: utm_campaign
範囲: イベント
イベント パラメータ: utm_campaign
説明: 記事スラッグ（記事単位の識別子）
```

### 4. utm_content
```
ディメンション名: utm_content
範囲: イベント
イベント パラメータ: utm_content
説明: 配置箇所・形式（description/pinned_comment/reel_caption/profile_link等）
```

### 4. utm_term
```
ディメンション名: utm_term
範囲: イベント
イベント パラメータ: utm_term
説明: キーワード・検索語（任意）
```

---

## 確認方法

作成後、**レポート > エンゲージメント > イベント** で任意のイベント（例 `page_view`）をクリックし、**パラメータを追加** で `utm_source` 等が表示されるか確認。

> ⚠️ **注意**: カスタムディメンションは**作成以降のデータのみ**反映される（遡及不可）。早めの作成を推奨。

---

## 探索レポート（`docs/GA4_SNS_DASHBOARD.json`）での活用

カスタムディメンション作成後、探索レポートで以下のように使用可能：

| 探索タブ | ディメンション | 指標 |
|---|---|---|
| チャネル別 | `utm_source` / `utm_medium` | セッション、エンゲージドセッション、平均エンゲージメント時間、`affiliate_click` 回数 |
| 記事別 | `utm_campaign` | セッション、直帰率、記事到達率、`affiliate_click` 回数 |
| 配置別 | `utm_content` | セッション、`affiliate_click` 回数、CTR 相当 |
| ファネル | `utm_source` → `utm_campaign` → `scroll_depth_90` → `affiliate_click` | 各ステップの遷移数・率 |

---

## 実装チェックリスト

- [ ] GA4 管理画面で 5 つのカスタムディメンション作成完了
- [ ] `page_view` イベントで `utm_*` パラメータが取得できているか確認（リアルタイムレポート）
- [ ] 探索レポート（`GA4_SNS_DASHBOARD.json`）をインポート・保存
- [ ] 週次レビュー用ダッシュボードをブックマーク
- [ ] チーム共有（編集権限付与）

---

## トラブルシューティング

| 現象 | 原因 | 対処 |
|---|---|---|
| ディメンションが表示されない | 作成から 24-48h 反映待ち | 待つ / リアルタイムレポートで `page_view` のパラメータ確認 |
| `utm_campaign` が `(not set)` | URL にパラメータがない | 投稿時の UTM 付与漏れをチェック（`check-posts.js` で検証可能） |
| `utm_source` が `direct` になる | リファラが取れない環境 | UTM 必須運用でカバー（短縮 URL 禁止） |

---

## 参考：UTM 付与ルール（`docs/SNS_UTM.md` より抜粋）

```text
https://lnd991.github.io/sns-affiliate-loop/2026/12/09/iteration-066-used-pc-windows11/?utm_source=youtube&utm_medium=social&utm_campaign=iteration-066-used-pc-windows11&utm_content=description
```

- `utm_source`: `youtube` / `tiktok` / `instagram`（固定）
- `utm_medium`: `social`（固定）
- `utm_campaign`: 記事スラッグ（ファイル名から日付プレフィックスと `.md` 除く）
- `utm_content`: 配置箇所（`description` / `pinned_comment` / `reel_caption` / `profile_link` / `story_link` 等）
- `utm_term`: キーワード（任意）