# sns-ops（Muse連携用・Phase 0-2）

SNS投稿の**キュー・ゲート・テンプレート・UTM・投稿ログ・検証**を、既存の未コミット成果物に触れず新規ファイルだけで実装したものです。**実投稿は行いません。**

## 決定事項（2026-12-16）

- サイクルは **3日**（14日ではない）。3日ごとに見直す。
- 上限は **YouTube / Instagram / TikTok の各アカウント1日1本**。
- YouTubeは通常動画とShortsを合わせて1本と数える。
- **Xは保留**。既存の `@LndStickam` は使わない。
- 開始日は未固定。ドライランと承認後に決める。
- 実投稿は初回を手動確認してから、ブラウザ自動投稿を検討する。
- 数値取得は当面**手動エクスポート**。GA4サービスアカウントJSONなどの認証情報はチャット・リポジトリに置かない。

## ファイル構成

```text
sns-ops/
  config/platforms.json          上限・許可プラットフォーム・UTM content
  lib/title.js                   3パターンのタイトル/短いhookの生成と検証
  lib/utm.js                     UTM URL生成（記事スラッグから）
  lib/log.js                     追記専用CSVログ
  lib/gate.js                    1日1本・UTM必須・重複禁止・ログ必須のゲート
  queue/3day-dryrun.json         3日分（各SNS 1本ずつ、計9件）のドライランキュー
  templates/title-hook.md        タイトル/冒頭テンプレート
  log/post-log.csv               追記専用ログ（投稿＋3層の数値スナップショット）
  video-specs/                   縦型動画の仕様（3件）
  video-assets.json              9件の動画素材の対応表
  captions/                      9件分のキャプション（生成物）
  assets/video/                  生成した1080x1920動画（3件）
  scripts/validate-queue.js      キューの検証
  scripts/dry-run.js             3日分ドライランとレポート出力
  scripts/generate-utm.js        UTMの単体生成／キュー一括表示
  scripts/append-log.js          検証済みログの追記（--dry-run可）
  scripts/render-captions.js     9件分のキャプション生成
  scripts/build-vertical-video.js 1080x1920動画の生成（ffmpeg＋日本語TTS）
  scripts/post-guarded.js        停止ガード付き投稿ラッパー（既定はドライラン）
  scripts/inventory-sns-scripts.js 既存SNSスクリプトの棚卸し（読み取りのみ）
  tests/sns-ops.test.js          node:test による検証
  out/                           ドライラン・レビュー・準備状況の生成物
```

## 実行方法

リポジトリ直下で実行します。

```powershell
# 検証テスト
node --test sns-ops/tests

# キューの検証
node sns-ops/scripts/validate-queue.js

# 3日分ドライラン（実投稿なし。out/ にレポートを書く）
node sns-ops/scripts/dry-run.js

# UTMの単体生成
node sns-ops/scripts/generate-utm.js --slug=monitor-arm-checklist --platform=youtube --content=description

# キュー内のUTMを一括表示
node sns-ops/scripts/generate-utm.js --queue=sns-ops/queue/3day-dryrun.json

# 既存SNSスクリプトの棚卸し（読み取りのみ）
node sns-ops/scripts/inventory-sns-scripts.js

# 9件分のキャプション生成
node sns-ops/scripts/render-captions.js

# 縦型動画の生成（1080x1920、例）
node sns-ops/scripts/build-vertical-video.js --spec=sns-ops/video-specs/vpn-for-remote-work-checklist.json

# 投稿ラッパーのドライラン（実際には投稿しない）
node sns-ops/scripts/post-guarded.js --id=d1-instagram

# ログ追記の事前確認（実際には追記しない）
node sns-ops/scripts/append-log.js --entry='{"day":"day-1","platform":"youtube","article_slug":"monitor-arm-checklist","utm_url":"...","posted_url":"...","title":"...","hook":"...","status":"posted"}' --dry-run
```

## ゲートのルール

`lib/gate.js` の `validateQueue` は次を検査します。

1. プラットフォームは `youtube` / `instagram` / `tiktok` のみ。`x` は拒否。
2. 同一プラットフォーム・同一日は最大1件（`dailyLimitPerPlatform`）。
3. `utmContent` 必須。UTM URLを記事スラッグから生成できること。
4. UTM URLの重複禁止。
5. タイトル・hookの重複禁止。
6. `titlePattern` は `failure-avoidance` / `specific` / `question-conclusion` のいずれか。
7. 同じプラットフォームで同じ `titlePattern` が連続した日に出ないこと。
8. `hook` は40文字以内の一文（2秒で読める目安）。詳細は `detail` として後半に回す。
9. `specific` パターンは、記事に書かれている `specifics` が2件以上。タイトルの件数はリストの長さだけを使う。
10. `selection_reason` が空でないこと。`intent` は `高` / `中` / `低`。
11. 投稿ログが存在し、ヘッダが正しいこと。
12. ログに同一プラットフォーム・同一日の `posted` 行が無いこと。

`validateLogEntry` は、ログ追記前に同じ条件＋`posted_url`（status=posted時）を検査します。

## キューの項目

| フィールド | 必須 | 内容 |
|---|---|---|
| `day` / `platform` | はい | 論理日（`day-1` 等）と投稿先 |
| `articleSlug` | はい | `docs/_posts` の記事スラッグ（完全一致） |
| `utmContent` | はい | `description` / `reel_caption` / `caption` 等 |
| `titlePattern` | はい | `failure-avoidance` / `specific` / `question-conclusion` |
| `problem` / `failure` / `conclusion` | はい | タイトル・詳細の元になる要素 |
| `specifics` | `specific` のとき | 記事に書かれている具体項目（2件以上） |
| `hook` | はい | 40文字以内の一文 |
| `selection_reason` | はい | この記事・プラットフォームを選んだ理由 |
| `intent` | はい | `高` / `中` / `低` |

タイトル型の詳細は `templates/title-hook.md` を参照してください。

## 実投稿について

`post-guarded.js` は投稿処理を**アダプター**として外に出しています。既定はドライランで、`--execute` と `--adapter` を両方指定したときだけ外部コマンドを呼びます。

- 初回は人間が画面を見て手動確認する。
- 警告・ログイン確認・CAPTCHA・2FA・本人確認が出たら**即停止して報告**する。
- 同じプラットフォーム・同じ日の2件目は、キューとログの両方で拒否する。
- 失敗しても**自動リトライしない**。URLが見つかった失敗は「投稿済み」としてログに記録し、再投稿を止める。
- アカウント設定の変更、大量投稿、削除は行わない。

`sns_auto_post.py` は Code Mode の `browse` ツール前提のため、通常のスケジュール実行では動きません。代わりに `sns_auto_post_standalone.py`（Playwright/CDP）などの実行可能なアダプターを指定します。

## 3日サイクルの見直し

- 3日間は**観察**に使い、結論を急がない。
- 1回の見直しで変えるのは**1つだけ**（テーマ・尺・投稿時間・冒頭のどれか）。一度に変えると原因を切り分けられない。
- 1日1本は**上限**で、無理に埋めない。投稿しない日があってよい。
- 同じ素材でも、冒頭画面・字幕・説明文・CTAは各SNSに合わせる。

## 数値記録（3層）

`log/post-log.csv` は追記専用です。投稿行（`record_type=post`）の後に、数値のスナップショット行（`record_type=metrics`、`post_id` で紐付け）を追記します。

| 層 | 主な列 | 見るもの |
|---|---|---|
| 動画 | `video_views`, `hook_retention`, `avg_view_sec`, `completion_rate`, `saves`, `shares` | 冒頭離脱、平均視聴時間、完視聴率、保存・共有 |
| プロフィール | `profile_views`, `profile_link_clicks` | プロフィール閲覧、リンククリック |
| ブログ | `utm_sessions`, `engaged_sessions`, `pages_per_session`, `affiliate_clicks` | UTM別セッション、回遊、アフィリエイトクリック |

数値は各SNS／GA4／Search Console／A8から**手動エクスポート**した値を記録し、`exported_at` と `source_note` に取得元と日付を残します。認証情報は保存しません。

## 記事選定の基準

1. **鮮度**: 公開日が新しいか。
2. **独自性**: 既存記事と同じ切り口になっていないか。
3. **記事へ進む理由**: SNSの続きを読みたくなるか。
4. **購入意図**: おすすめ・比較・選び方・使い方のどれに近いか。

`selection_reason` には、この4点のうち当てはまるものを書きます。
