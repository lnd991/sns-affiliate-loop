# Instagramワークフロー（Meta Graph API）

YouTubeワークフロー（`youtube-workflow/`）と同型の、Instagramリールへの自動投稿基盤。
認証情報（App Secret・アクセストークン）はリポジトリに置かず `~/.config/social-upload/` に保存する。

## 現在の状態（2026-12-15）

- アカウント: `ai.money.history` にLoopSiteブラウザでログイン済み（投稿7件、YouTubeチャンネルのリンクをプロフィールに掲載）
- アカウント種別: 設定にプロフェッショナル用メニュー（「インサイトとツール」）がありプロアカウントの可能性が高い（要最終確認）
- Facebook側: 未ログイン（Meta Business Suiteにアクセスできず）。Facebookページ連携の有無は未確認
- Metaアプリ: 未作成。`developers.facebook.com` はFacebookログインが必要で、ログイン後にアプリ作成へ進む
- アップロードスクリプト: `scripts/upload_to_instagram.py` を作成済み（dry-run確認済み）

## 残作業（順序）

1. LoopSiteブラウザでFacebookにログインする（ユーザー作業）
2. Metaアプリを作成する（developers.facebook.com → アプリ作成。名称は「Loop Blog Video Uploader」）
3. Instagram製品を追加し、Instagramアカウント（プロ）を連携する。Facebookログイン方式ではFacebookページとの連携も必要
4. 権限 `instagram_content_publish` を取得する（自分のアカウント運用は標準アクセス範囲で可能な場合がある。第三者向け公開にはAdvanced Access＝アプリ審査が必要）
5. OAuth認可（`upload_to_instagram.py --auth-url` → 同意 → `--exchange-code` で長期トークン交換）し、トークンを `~/.config/social-upload/instagram_token.json` に保存する
6. テスト用リールで投稿を検証する（レート制限: 24時間あたりAPI公開100投稿まで）

## アップロード手順（スクリプト完成後）

```powershell
# 初回だけ: app_id/app_secret/ig_user_id/page_id/redirect_uri を
# ~/.config/social-upload/instagram_client.json に保存
python scripts\upload_to_instagram.py --auth-url
python scripts\upload_to_instagram.py --exchange-code <認可コード>
# 投稿（レジューム可能アップロード方式。ローカルMP4を直接送信）
python scripts\upload_to_instagram.py --file short.mp4 --caption "キャプション文"
```

## 関連ファイル

- `scripts/upload_to_instagram.py` — アップローダー本体（コンテナ作成→ruploadアップロード→ステータス確認→公開、長期トークンの自動更新）
