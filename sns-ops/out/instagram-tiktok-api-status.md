# Instagram / TikTok API Status（プロジェクト記録の整理）

- 作成日: 2026-12-16
- 情報源: `instagram-workflow/WORKFLOW.md`、`tiktok-workflow/WORKFLOW.md`、`STATE.md`、`ADS.md`、`youtube-workflow/WORKFLOW.md`
- 認証情報: **読んでいない・記録していない・表示していない**（トークン、シークレット、パスワードは扱っていない）
- アカウント設定の変更・申請の再提出: **していない**
- 実投稿: **していない**

---

## 1. Instagram

### (1) 何を申請中か

| 項目 | 内容 |
|---|---|
| アプリ | Metaアプリ「Loop Blog Video Uploader」（App ID `1267591912814714`、非公開モード） |
| API | Instagram Graph API（Instagram Content Publishing） |
| 主な権限 | `instagram_basic`、`instagram_content_publish`。ページアクセスのため `pages_read_engagement`、`pages_show_list` も設定 |
| 審査 | App Review（Advanced Access）の**下書き**（submission_id `1268162032757702`）。`instagram_manage_messages` は未使用のため申請から外した |
| アカウント | Instagramビジネス `ai.money.history`（ID `17841457085831651`）。Facebookページ「Aiマネー史」にリンク済み |

### (2) 現在どこで止まっているか／未設定か

| 状態 | 内容 |
|---|---|
| **ビジネス認証** | 2026-12-15に個人名義で申請済み。ステータス「審査中」、完了まで約2営業日と表示。**これが現在の主なブロッカー** |
| テストAPIコール | Graph API Explorerで実行済み。反映まで最大24時間と案内 |
| App Review | **未申請**。ビジネス認証とテストコール反映後に「審査を申請」できる状態 |
| 長期トークン | 2026-12-15に再発行のため失効済み。`business_management` を含むスコープでOAuthをやり直す必要がある |
| リール送信 | コンテナ作成は成功するが、ruploadで `ProcessingFailedError: Request processing failed`（400・非リトライ可）が継続。トークン種別、返却URI、再エンコードでも再現。Meta側障害やPPA（Page Publishing Authorization）の可能性を含め未解決 |

### (3) 見通しと残作業

1. ビジネス認証の審査完了を待つ（約2営業日と表示）。
2. テストAPIコールの反映を待つ（最大24時間）。
3. 必要ならApp Reviewを申請する。
4. `business_management` 込みでOAuthをやり直し、長期トークンを再取得する。
5. テストリールを再送信し、`ProcessingFailedError` を切り分ける。
6. 成功後に本番投稿へ。

**自分のアカウントへの投稿だけなら、App Reviewやビジネス認証が不要な可能性**について: Meta自身の案内として「自分のInstagramビジネスだけに使う場合はレビューをスキップ可能」と記録されています。ただし、現在のReels送信失敗は権限審査とは別の問題（rupload）であり、レビューをスキップしても直るとは限りません。ビジネス認証が完全に不要かは未確認のため、**「不要の可能性がある」止まり**です。APIを待つよりブラウザ投稿の方が早い可能性が高いです。

### (4) ブラウザ操作で投稿する場合

手順:
1. LoopSiteブラウザで `https://www.instagram.com/` を開き、`ai.money.history` でログイン済みか確認する。ログイン画面なら**停止**。
2. プロフィールで当日の既存投稿がないか確認する。
3. 「作成」→「投稿/リール」で、1080x1920のMP4を選ぶ。
4. キャプションに hook・detail・UTM付きURL・PR表記を入れる。
5. 共有し、処理完了を待つ。投稿URLを取得する。
6. `sns-ops/log/post-log.csv` に投稿URL・日時・プラットフォーム・記事を追記する。

リスク:
- 自動操作とみなされると、アクション制限、チェックポイント、CAPTCHA、2段階認証、本人確認が出る可能性。
- 画面変更でセレクタが壊れる可能性。
- 失敗時の再試行で二重投稿する危険。
- 1日1本を超えると制限リスクが上がる。
- コンテンツモデレーションで非表示・削除される可能性。

**警告・ログイン確認・2段階認証・本人確認・CAPTCHAが出たら、その時点で停止して報告する。**

---

## 2. TikTok

### (1) 何を申請中か

| 項目 | 内容 |
|---|---|
| アプリ | 「Loop Blog Video Uploader」（App ID `7719470236021753874`、Client key `aw5hvu2mt1xskvov`） |
| API | TikTok Content Posting API（Direct Post ON）＋ Login Kit |
| スコープ | `user.info.basic`、`video.publish`、`video.upload` |
| 審査 | **Content Posting API の監査（audit）を提出済み**。2026-12-16時点で Production は「In review」 |

### (2) 現在どこで止まっているか／未設定か

| 状態 | 内容 |
|---|---|
| 監査 | **In review**。ポータルに「App reviews are taking longer than usual」と混雑の表示あり |
| 公開投稿 | 監査合格までDirect Postは**非公開（SELF_ONLY）**に制限 |
| Sandbox | `loopblog-sandbox` を作成。ターゲット `@ai.money.history` を登録。Sandboxトークン取得・Creator Info取得に成功 |
| Draft投稿 | 受信箱到達（`SEND_TO_USER_INBOX`）まで確認済み |
| 基本情報 | アイコン、説明、利用規約URL、プライバシーURL、URLプロパティ検証は完了 |
| デモ動画 | 審査用デモ動画をアップロードしてSave済み。リロード後も製品・スコープ・Direct Post ON・Redirect URIの保持を確認 |

### (3) 見通しと残作業

1. 監査の結果を待つ（明確な期限は記録されていない。「通常より時間がかかっている」との表示のみ）。
2. 合格後、公開Direct Postのテストを行う。
3. トークンの更新・スコープ確認。
4. プライバシー設定（公開範囲）の最終確認。
5. 本番投稿へ。

**見通しは不確実**。監査待ちの間にブラウザ投稿で進めるのは、ユーザー方針（「API申請に時間がかかりそうならブラウザ操作で良い」）と整合します。

### (4) ブラウザ操作で投稿する場合

手順:
1. LoopSiteブラウザで `https://www.tiktok.com/` を開き、`@ai.money.history` でログイン済みか確認する。ログイン画面なら**停止**。
2. 当日の既存投稿を確認する。
3. アップロード画面（`https://www.tiktok.com/tiktokstudio/upload` 等）で1080x1920のMP4を選ぶ。
4. キャプションに hook・detail・UTM付きURL・PR表記を入れる。公開範囲を確認する。
5. 投稿し、投稿URLを取得する。
6. `sns-ops/log/post-log.csv` に追記する。

リスク:
- 自動操作検知によるCAPTCHA、2段階認証、アップロード制限、アカウント制限。
- 下書きのつもりが公開、またはその逆の設定ミス。
- 失敗時の再試行で二重投稿。
- シャドウバン・リーチ制限・モデレーション。
- 1日1本を超えると制限リスクが上がる。

**警告・ログイン確認・2段階認証・本人確認・CAPTCHAが出たら、その時点で停止して報告する。**

---

## 3. 比較と推奨

| 観点 | Instagram | TikTok |
|---|---|---|
| APIの主なブロッカー | ビジネス認証審査中、App Review未申請、トークン失効、rupload失敗 | 監査 In review |
| API公開投稿の可否 | 現状不可（切り分け中） | 監査合格まで非公開のみ |
| ブラウザ投稿 | 可能ならこちらが早い | 可能ならこちらが早い |
| 主なリスク | チェックポイント・CAPTCHA・2FA・アクション制限 | CAPTCHA・2FA・アップロード制限・モデレーション |
| 推奨 | API待ちよりブラウザ。ただし準備と安全ガードが先 | 同じくブラウザ。監査は並行して待つ |

**共通の結論**: API審査を待つより、ブラウザ投稿の方が現実的。ただし、動画素材・キャプション・PR表記・停止ガード付きの投稿ラッパーが揃うまでは実行しない。1日1本、同日重複確認、失敗時の投稿済み確認、投稿後のログ記録を守る。

---

## 4. 未確認・要判断

- Instagramのビジネス認証が自分のアカウント投稿に必須か（不要の可能性あり、未確認）。
- Instagramの `rupload` 失敗がMeta側障害かPPAかアプリ設定か（未確定）。
- Instagram/TikTokのPR表記の最終要件（プラットフォームの商用コンテンツ開示、景表法上の表示）。
- TikTok監査の合格時期（期限の記載なし）。
- ブラウザ投稿時の各SNSの利用規約上の扱い（自動操作の許容範囲）。
