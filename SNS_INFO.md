# SNS情報一元管理シート

6プラットフォーム（YouTube、Instagram、TikTok、loopblog、note、Substack）のアカウント・認証・投稿情報を一元化したものです。
投稿自動化スクリプトは `browser_poster.py`（ブラウザ操作系）および `social_poster.py`（API系）に集約しています。

---

## 1. プラットフォーム別 サマリ

| プラットフォーム | アカウント/ハンドル | チャンネル/ページURL | 認証方式 | 投稿形式 | 投稿処理 | 状態 |
|---|---|---|---|---|---|---|
| YouTube | チャンネル名「Loop Blog 在宅ワーク」、ハンドル `@loopblog.telework` | `https://www.youtube.com/@loopblog.telework` | OAuth2（`youtube_client_secret.json` + `youtube_token.pickle`） | 動画 / Shorts（タイトル・説明文・サムネイル・公開範囲） | `browser_poster.py` `post_youtube()` / `social_poster.py` `youtube_upload()` | ✅ 実装済み |
| Instagram | ユーザー名 `loopblog.telework`（旧 `ai.money.history`）、表示名「Loop Blog 在宅ワーク」 | `https://www.instagram.com/loopblog.telework/` | ブラウザ既存ログイン（Braveセッション、LoopSite経由） | フィード（画像）/ Reels（動画）/ ストーリー、キャプション | `browser_poster.py` `post_instagram_feed()` / `post_instagram_reels()` / `social_poster.py` `insta_post_*()` | ✅ 実装済み |
| TikTok | `@loopblog.telework`（旧 `@ai.money.history`）、ニックネーム「AIマネー史」 | `https://www.tiktok.com/@loopblog.telework` | ブラウザ既存ログイン（LoopSite経由） または OAuthトークン（`~/.config/social-upload/tiktok_token.json`） | 動画、キャプション・ハッシュタグ・プライバシー設定 | `browser_poster.py` `post_tiktok()` / `social_poster.py` `tiktok_post_video()` | ✅ 実装済み |
| loopblog | 独自ブログ（Jekyll / GitHub Pages） | `https://loopblog.telework/`（サイトURL要確認） | GitHub Pages / Jekyll ビルド | 記事公開（Markdown + front matter）、SNSシェア用URL | 未実装（記事投稿フローは別途ドキュメントあり） | ⚠️ 手動/別フロー |
| note | ユーザー名要確認 | `https://note.com/` | 未実装（ブラウザ操作 or API） | 記事投稿（テキスト・画像・有料記事対応） | 未実装 | ❌ 未実装 |
| Substack | ユーザー名要確認 | `https://substack.com/` | 未実装（ブラウザ操作 or API） | ニュースレター記事投稿 | 未実装 | ❌ 未実装 |

---

## 2. 認証情報・ファイル場所（保存先）

| 項目 | ファイルパス | 備考 |
|---|---|---|
| YouTube OAuth クライアントシークレット | `./youtube_client_secret.json` | Google Cloud Consoleで作成 |
| YouTube OAuth トークン | `./youtube_token.pickle` | `social_poster.py` が自動保存 |
| TikTok OAuth トークン | `~/.config/social-upload/tiktok_token.json` | `tiktok-workflow/WORKFLOW.md` 参照 |
| TikTok Cookie | `./tiktok_cookies.json` | `social_config.json` の `tiktok.cookies_file` |
| Instagram セッション | `./insta_session.json` | `social_poster.py` が自動保存 |
| Instagram 認証情報 | `social_config.json` → `instagram.*` | ブラウザ既存ログインを優先（LoopSite） |
| 統合設定ファイル | `social_config.json` | 全プラットフォームの設定を一元管理 |

> **注意:** 認証情報（パスワード・トークン・クッキー等）は `social_config.json` には実値を書き込まず、プレースホルダーのままにするか、環境変数/外部シークレット管理で注入してください。`AGENTS.md` によると、成果物・バックアップは `C:\` に保存し、`R:\`（キャッシュドライブ、シャットダウンで消滅）には置かないこと。

---

## 3. 投稿ワークフロー（自動化済み）

### YouTube（ブラウザ版：`browser_poster.py`）

1. `https://studio.youtube.com/` へ移動
2. 「動画をアップロード」→「ファイルを選択」→ 動画ファイルをJS DataTransferでセット
3. タイトル・説明文入力
4. 「いいえ、子ども向けではありません」を選択
5. 「公開設定」タブへ移動 → 公開範囲（公開/限定公開/非公開）を選択
6. 「保存」または「公開」をクリック → 完了確認 → 動画URL取得

### YouTube（API版：`social_poster.py`）

- `youtube_auth()` で OAuth2 認証
- `youtube_upload()` で動画アップロード（ resumable、進捗表示対応）
- Shorts 判定：`#shorts` タグまたは縦長動画で自動的に `Shorts` タグ付与
- `youtube_upload_thumbnail()` でサムネイル設定

### Instagram（ブラウザ版：`browser_poster.py`）

1. `https://www.instagram.com/` へ移動 → 「投稿」ボタンクリックで作成ダイアログを開く
2. 画像/動画ファイルを `input[type=file]` にセット
3. 「次へ」×2（トリミング→編集）をクリック
4. キャプション入力 → 「シェア」→「完了」
5. 「投稿をシェアしました」で完了確認

### TikTok（ブラウザ版：`browser_poster.py`）

1. `https://www.tiktok.com/tiktokstudio/upload` へ移動
2. チュートリアルポップアップがあれば閉じる
3. 動画ファイルセット → アップロード完了待ち（「再試行」が出たら失敗）
4. キャプション入力 → 「投稿」クリック
5. 「投稿が公開されました」または「動画を管理」で完了確認

---

## 4. 未実装プラットフォーム（loopblog / note / Substack）

### loopblog（独自ブログ）

- 構成: Jekyll / GitHub Pages、記事は `docs/_posts/` に Markdown + front matter で配置
- 公開フロー: 記事作成 → レビュー（`reviews/` ディレクトリ） → GitHub Pages へ push → ビルド成功で公開
- SNS連携: 公開記事URLを YouTube 説明文 / Instagram キャプション / TikTok キャプション / note / Substack に掲載してクロスポスト
- 参考: `ADS.md`（広告リンク選定記録）、`STATE.md`（公開記事累計数）、`HANDOFF.md`（引き継ぎ）
- **実装課題:** ブラウザ操作による記事投稿 or GitHub API によるファイル作成・PR・マージを自動化するか検討

### note

- アカウント: ユーザー名要確認（A8.netのSNS掲載可否リストに「note」は記載済み）
- 投稿形式: 記事（テキスト・画像・有料マガジン対応）
- **実装課題:** note 公式APIは非公開のため、ブラウザ操作（LoopSite経由）による投稿自動化を検討。ログイン状態の維持と投稿フォームのセレクタ特定が必要。

### Substack

- アカウント: ユーザー名要確認（A8.netのSNS掲載可否リストには Substack の記載なし—掲載可否の確認が必要）
- 投稿形式: ニュースレター記事（メール配信付き）
- **実装課題:** Substack はREST API（`https://substack.com/api/v1`）が存在する可能性あり。認証方式と投稿エンドポイントの確認が必要。

---

## 5. クロスポスト運用ルール（案）

1. 1つのトピックでコンテンツを生成 → 各プラットフォームに最適化した形式で投稿
2. YouTube 動画 → Instagram Reels / TikTok に短縮版を流用
3. 記事（loopblog / note / Substack） → YouTube 説明文・SNSキャプションにリンクを掲載
4. 投稿結果は `post_results.json`（`sns_auto_poster.py` `save_results()`）に記録
5. 失敗したプラットフォームはリトライまたは手動投稿に切り替え

---

## 6. 参考ファイル一覧

| ファイル | 用途 |
|---|---|
| `browser_poster.py` | ブラウザ操作ベース SNS自動投稿（YouTube/Instagram/TikTok） |
| `sns_auto_poster.py` | 全SNS統合自動投稿CLI（トピック→生成→投稿） |
| `social_poster.py` | APIベース SNS投稿（Instagram API / TikTok uploader / YouTube Data API） |
| `social_config.json` | 各プラットフォームの認証・接続設定 |
| `content_generator.py` | トピックからSNS用コンテンツ（キャプション等）をAI生成 |
| `free_ai.py` | 無料AIクライアント（コンテンツ生成用） |
| `WORKFLOW.md` (youtube-workflow/) | YouTube ワークフロー詳細 |
| `WORKFLOW.md` (tiktok-workflow/) | TikTok ワークフロー詳細 |
| `ADS.md` | アフィリエイト広告リンク選定記録（SNS掲載可否含む） |
| `STATE.md` | 公開記事累計・運用状態 |
| `HANDOFF.md` | 次回作業引き継ぎ |

---

## 7. 次のアクション案

- [ ] `social_config.json` に loopblog / note / Substack の設定項目を追加
- [ ] `browser_poster.py` に `post_loopblog()`, `post_note()`, `post_substack()` を実装
- [ ] `sns_auto_poster.py` のプラットフォーム選択肢に 6プラットフォームをすべて追加
- [ ] note / Substack の認証方式（ブラウザ操作 vs API）を決定
- [ ] 投稿結果保存先・履歴管理の仕組みを整備

どのプラットフォームから優先的に実装したいか、また loopblog/note/Substack の認証情報（ログインID/パスワードやAPIキーなど）は既にご用意いただけますか？
