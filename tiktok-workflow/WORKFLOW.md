# TikTokワークフロー（Content Posting API）

YouTubeワークフロー（`youtube-workflow/`）と同型の、TikTokへの自動投稿基盤。
認証情報（client secret・トークン）はリポジトリに置かず `~/.config/social-upload/` に保存する。

## 現在の状態（2026-12-15）

- 開発者アカウント: 登録・ログイン済み（LoopSiteブラウザ）
- アプリ: 「Loop Blog Video Uploader」作成済み（App ID: 7719470236021753874、Client key: `aw5hvu2mt1xskvov`）
- 対象アカウント: `@ai.money.history`（ログイン済み）
- 製品: Login Kit（追加済み・要再保存）、Content Posting API（追加済み・要再保存、Direct Post ON）
- スコープ: user.info.basic / video.publish / video.upload（製品追加で自動付与）
- 基本情報: アイコン（1024×1024、`app-icon.png`）、説明文（120文字以内）、利用規約URL、プライバシーURL、URLプロパティ検証（URLプレフィックス `https://lnd991.github.io/sns-affiliate-loop/`）は完了。**フォーム全体のSaveはデモ動画アップロードが先**（未保存のまま再読込すると製品・スコープ等の入力が消えるため注意）
- 審査（audit）: 未申請。監査合格まではDirect Postも非公開（SELF_ONLY）制限。公開投稿には監査合格が必要

## 残作業（順序）

1. 審査用デモ動画（MP4、50MB以下）を「App review」セクションにアップロードする
2. 製品（Login Kit / Content Posting API）を再追加し、Direct PostをONにする
3. Login KitのDesktop用Redirect URIを設定する（予定: `https://lnd991.github.io/sns-affiliate-loop/`）
4. Saveして再読込で保持されることを確認する
5. OAuth認可（`upload_to_tiktok.py --auth-url` → 同意 → コードを `--exchange-code` で交換）し、トークンを `~/.config/social-upload/tiktok_token.json` に保存する
6. Creator Info取得と非公開（SELF_ONLY）でのテスト投稿で疎通確認する
7. 監査を申請する（デモ動画・ポリシーURL等。合格後に公開投稿が可能になる）

## アップロード手順（スクリプト完成後）

```powershell
# 初回だけ: client_key/client_secret を ~/.config/social-upload/tiktok_client.json に保存
python scripts\upload_to_tiktok.py --auth-url
python scripts\upload_to_tiktok.py --exchange-code <認可コード>
# 投稿（監査前は SELF_ONLY のみ実質有効）
python scripts\upload_to_tiktok.py --file short.mp4 --title "タイトル #Shorts" --privacy SELF_ONLY
```

## 関連ファイル

- `scripts/upload_to_tiktok.py` — アップローダー本体（Creator Info→init→チャンクアップロード→ステータス確認、トークン自動更新）
- `app-icon.png` — アプリ登録用アイコン（1024×1024）
- URL検証用の署名ファイルはブログ側 `docs/tiktokBa8y3M1nNp28514qxj5bibv8HWkBicJt.txt` に配置済み（削除しないこと。検証の根拠になる）
