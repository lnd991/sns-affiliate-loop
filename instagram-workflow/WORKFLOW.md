# Instagramワークフロー（Meta Graph API）

YouTubeワークフロー（`youtube-workflow/`）と同型の、Instagramリールへの自動投稿基盤。
認証情報（App Secret・アクセストークン）はリポジトリに置かず `~/.config/social-upload/` に保存する。

## 現在の状態（2026-12-15）

- アカウント: `ai.money.history` にLoopSiteブラウザでログイン済み（投稿7件、YouTubeチャンネルのリンクをプロフィールに掲載）
- アカウント種別: プロフェッショナルかどうか最終確認中（連携フローで `require_professional` が要求される）
- Facebook側: ログイン済み（Lnd Stickam）。**Facebookページ「Aiマネー史」を新規作成済み**（カテゴリ: ブロガー、API上のページIDは認可画面表示の `1447277035143551`）。ページID・App ID/Secret・Redirect URI は `~/.config/social-upload/instagram_client.json` に保存済み（Secretはチャット経由ではなくダウンロード経由で受領し、copyは削除済み）
- Metaアプリ: 「Loop Blog Video Uploader」（App ID `1267591912814714`、非公開モード）作成済み。Instagramユースケース追加済み、権限（instagram_basic／instagram_content_publishing／pages_read_engagement／pages_show_list 等）を追加済み、FacebookログインのRedirect URI `https://lnd991.github.io/sns-affiliate-loop/` 保存済み（2026-12-16にダッシュボードで再確認: アプリは非公開のまま、必要なアクション0件。アプリレビュー（Advanced Access）は**未申請**で、ダッシュボードには「技術提供者になる」案内が表示されている。同日、ビジネスポートフォリオ「AIマネー史」をアプリにリンクし、レビュー申請の下書き（submission_id `1268162032757702`）を作成。対象権限は `instagram_basic` と `instagram_content_publish` に絞り込み（`instagram_manage_messages` は未使用のため申請から削除）、理由説明・アプリ設定（アイコン/プライバシーURL/カテゴリ/ウェブサイトプラットフォーム）・データ取り扱い・審査担当者向け指示・画面録画（Graph API Explorerで basic取得+Reelsコンテナ作成を録画した44秒MP4）を各権限ダイアログにアップロード済み。必須APIテストコールもExplorerで実行済み（反映まで最大24時間と案内される）。**残ブロッカーはビジネス認証のみ**（Business Suiteセキュリティセンターの「認証を開始」から組織書類を提出。`AIマネー史` は現在「未認証」）。認証完了とテストコール反映後に「審査を申請」ボタンで提出できる状態。なおMeta自身の案内では「自分のInstagramビジネスだけに使う場合はレビューをスキップ可能」とされている。同日、個人名義でビジネス認証を申請済み（銀行取引明細書＋KDDI請求書PDFをアップロードし、SMS認証コードで関係確認を完了。ステータスは「審査中」で完了まで約2営業日と表示された）。関連付けメールアドレスが `@github.io` 表示で変更できない問題があったためメール認証は使わずSMSルートを選択した。認証完了とテストコール反映（最大24時間）後にアプリレビューを提出予定）
- Instagram連携: **成立済み**。Meta Business Suiteからページ「Aiマネー史」へInstagramプロフィール「AIマネー史」をリンクし、ビジネスポートフォリオ「AIマネー史」（ID `1494207076062998`）へ追加済み。API確認: ページ直取得で `instagram_business_account` = `ai.money.history`（ID `17841457085831651`）。認可画面のInstagramアカウント選択にも表示されるようになった
- トークン: 長期トークンは一度取得したが、**再発行のため失効済み（2026-12-15）**。`~/.config/social-upload/instagram_token.json` の現在値は失効済みトークンなので、`business_management` を含む新スコープでOAuthをやり直して再取得すること（理由: 下記rupload失敗の切り分けでスコープ追加が必要なため）
- リール送信: コンテナ作成は成功するが、ruploadへのバイナリ送信で `ProcessingFailedError: Request processing failed`（400・非リトライ可）が継続中。ユーザートークン/ページトークン、返却URI使用、IG仕様への再エンコード（moov先頭・yuv420p・音声128kbps）でも再現。2026-12-15時点でMeta関連サービスの大規模障害が報じられており、**Meta側の障害・不具合の可能性も含め、安定を待って再検証**する。切り分け済みの修正（返却 `uri` 使用、エラー時のトークン伏せ、スコープ `business_management` 追加）はスクリプトに反映済み
- アップロードスクリプト: `scripts/upload_to_instagram.py` を作成済み（dry-run確認済み）。長期トークン（約60日）取得後は自動更新されるため、通常投稿でブラウザ再認証に戻ることはない（再認証はApp Secret表示など機密操作時とトークン失効時のみ）

## 残作業（順序）

1. ~~LoopSiteブラウザでFacebookにログインする~~ → 済み
2. ~~Metaアプリを作成する~~ → 済み（「Loop Blog Video Uploader」）
3. ~~InstagramアカウントとFacebookページ「Aiマネー史」の連携~~ → 成立済み（Business Suite経由、APIで `instagram_business_account` を確認）
3b. 新スコープ（`business_management` 込み）でOAuthを再実行し、長期トークンを再取得する（認可コードの受け渡しはダウンロード方式が不安定なため、アドレスバーのコードをユーザーがチャットへ貼る方法が確実）
3c. テストリール送信を再検証する（Meta側障害の様子を見てから。`ProcessingFailedError` が続く場合はPPA（Page Publishing Authorization）の完了要否を確認する）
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
