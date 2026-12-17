# TikTokワークフロー（Content Posting API）

YouTubeワークフロー（`youtube-workflow/`）と同型の、TikTokへの自動投稿基盤。
認証情報（client secret・トークン）はリポジトリに置かず `~/.config/social-upload/` に保存する。

## 現在の状態（2026-12-15）

- 開発者アカウント: 登録・ログイン済み（LoopSiteブラウザ）
- アプリ: 「Loop Blog Video Uploader」作成済み（App ID: 7719470236021753874、Client key: `aw5hvu2mt1xskvov`）
- 対象アカウント: `@loopblog.telework`（2026-12-17の認可時にCreator Infoで確認。以前の記録は `@ai.money.history`）
- 製品: Login Kit（追加済み・要再保存）、Content Posting API（追加済み・要再保存、Direct Post ON）
- スコープ: user.info.basic / video.publish / video.upload（製品追加で自動付与）
- 基本情報: アイコン（1024×1024、`app-icon.png`）、説明文（120文字以内）、利用規約URL、プライバシーURL、URLプロパティ検証（URLプレフィックス `https://lnd991.github.io/sns-affiliate-loop/`）は完了。**フォーム全体のSaveはデモ動画アップロードが先**（未保存のまま再読込すると製品・スコープ等の入力が消えるため注意）
- 保存・検証: デモ動画（`tiktok-review-demo.mp4`、Remotion製ターミナル風デモ）をアップロードしてSave成功。リロード後も製品・スコープ・Direct Post ON・Desktop Redirect URI（`http://127.0.0.1:3455/callback/`）の保持を確認
- 審査（audit）: **アプリ自体は合格・Live（2026-12-17 12:42、利用者から承認の連絡）**。ただし Content Posting API の **Direct Post audit は未取得**で、投稿初期化は `unaudited_client_can_only_post_to_private_accounts`（HTTP 403）で拒否される。公式ガイドライン（2026-11-30版）では未監査クライアントは `SELF_ONLY` のみ・**投稿時にアカウントを非公開設定**にしておく必要があり、24時間で最大5ユーザー。監査の申請フォームは `https://developers.tiktok.com/application/content-posting-api`（未提出。Intended Use の審査では「自分・チームが管理するアカウントへのアップロード用ツール」は不可と明記されている点に注意）
- 認可・トークン（2026-12-17）: 本番アプリのOAuth認可を完了し、`~/.config/social-upload/tiktok_token.json` に保存（スコープ user.info.basic / video.publish / video.upload、open_id `-000n80CnqNf4fywsSwf71IxKgEGnwsiw8h4`）。認可先のアカウントは **`@loopblog.telework`**（Creator Info で確認。これまでの記録の `@ai.money.history` とは異なる。要確認）
- 下書き投稿（2026-12-17）: `--draft` は成功。`loop-short-001-wrist-rest--A-edge-nanami.mp4` を受信箱へ配信（publish_id `v_inbox_file~v2.7720152547008366599`、ステータス SEND_TO_USER_INBOX）。video.upload は監査なしで機能する。Direct Post のテストはアカウントを非公開にすれば SELF_ONLY で可能
- Sandbox: `loopblog-sandbox` をProductionから複製作成。ターゲットユーザー `@ai.money.history` を登録済み。Sandbox用トークン取得・Creator Info取得に成功。Draft投稿は受信箱到達（SEND_TO_USER_INBOX）まで確認（ステータス監視の終了条件はスクリプト側で修正済み）
- Draftエンドポイント: `POST /v2/post/publish/inbox/video/init/`（`video.upload` スコープが必要。認可URLのスコープに含めること）
- PKCE注意点: TikTok DesktopのPKCEチャレンジはRFC7636のbase64urlではなく **SHA256の16進数文字列**（公式Desktopドキュメント準拠）。スクリプトはその形式で実装済み。認可URLのスコープには `video.upload` も含める（Draft用）

## 残作業（順序）

アプリ登録・デモ動画・保存・アプリ審査・OAuth認可は完了済み。残り:

1. （任意）`@loopblog.telework` を一時的に非公開にして SELF_ONLY の Direct Post テストを行う（未監査クライアントの条件）
2. Direct Post audit の申請（`https://developers.tiktok.com/application/content-posting-api`。氏名・組織名・連絡先の入力が必要。Intended Use の条件を確認のうえ判断）
3. 監査合格後に公開投稿（PUBLIC_TO_EVERYONE）を使う。監査前は下書き（受信箱）投稿を使う

## アップロード手順（2026-12-17 確認済み）

認可済み（`tiktok_token.json` 保存済み・自動更新）なので、通常は下書き投稿だけ:

```powershell
py -3 tiktok-workflow\scripts\upload_to_tiktok.py --file short.mp4 --title "タイトル #Shorts" --draft
```

成功時は `status: SEND_TO_USER_INBOX` で `@loopblog.telework` の受信箱に届く。TikTokアプリで仕上げて投稿する。

- 再認可が必要なとき: `--auth-local`（`http://127.0.0.1:3455/callback/` で待ち受け、同意後に自動でトークン交換）
- Direct Post（`--privacy`）は監査合格まで使わない。未監査では `SELF_ONLY` のみ・投稿時にアカウント非公開が条件

## 関連ファイル

- `scripts/upload_to_tiktok.py` — アップローダー本体（Creator Info→init→チャンクアップロード→ステータス確認、トークン自動更新）
- `app-icon.png` — アプリ登録用アイコン（1024×1024）
- URL検証用の署名ファイルはブログ側 `docs/tiktokBa8y3M1nNp28514qxj5bibv8HWkBicJt.txt` に配置済み（削除しないこと。検証の根拠になる）
