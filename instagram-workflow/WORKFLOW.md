# Instagramワークフロー（Meta Graph API）

YouTubeワークフロー（`youtube-workflow/`）と同型の、Instagramリールへの自動投稿基盤。
認証情報（App Secret・アクセストークン）はリポジトリに置かず `~/.config/social-upload/` に保存する。

## 現在の状態（2026-12-15）

- アカウント: `ai.money.history` にLoopSiteブラウザでログイン済み（投稿7件、YouTubeチャンネルのリンクをプロフィールに掲載）
- アカウント種別: プロフェッショナルかどうか最終確認中（連携フローで `require_professional` が要求される）
- Facebook側: ログイン済み（Lnd Stickam）。**Facebookページ「Aiマネー史」を新規作成済み**（カテゴリ: ブロガー、API上のページIDは認可画面表示の `1447277035143551`）。ページID・App ID/Secret・Redirect URI は `~/.config/social-upload/instagram_client.json` に保存済み（Secretはチャット経由ではなくダウンロード経由で受領し、copyは削除済み）
- Metaアプリ: 「Loop Blog Video Uploader」（App ID `1267591912814714`、非公開モード）作成済み。Instagramユースケース追加済み、権限（instagram_basic／instagram_content_publishing／pages_read_engagement／pages_show_list 等）を追加済み、FacebookログインのRedirect URI `https://lnd991.github.io/sns-affiliate-loop/` 保存済み
- Instagram連携: Facebook設定→「リンクするアカウント」→Instagram からページ連携を試行したが、OAuth認可画面のInstagramアカウント選択が空となり、**連携がAPIアセットとして成立しているか未確認**。次はMeta Business Suite経由の連携と、アカウント種別（プロ）確認を行う
- アップロードスクリプト: `scripts/upload_to_instagram.py` を作成済み（dry-run確認済み）。長期トークン（約60日）取得後は自動更新されるため、通常投稿でブラウザ再認証に戻ることはない（再認証はApp Secret表示など機密操作時とトークン失効時のみ）

## 残作業（順序）

1. ~~LoopSiteブラウザでFacebookにログインする~~ → 済み
2. ~~Metaアプリを作成する~~ → 済み（「Loop Blog Video Uploader」）
3. Instagramアカウント（プロ種別を確認）とFacebookページ「Aiマネー史」の連携をAPIアセットとして成立させる（Meta Business Suite経由の連携を試す。プロでない場合はInstagram側でプロ種別へ切り替え＝ユーザー作業）
4. 権限を取得する（自分のアカウント運用は標準アクセス範囲で可能な場合がある。第三者向け公開にはAdvanced Access＝アプリ審査が必要）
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
