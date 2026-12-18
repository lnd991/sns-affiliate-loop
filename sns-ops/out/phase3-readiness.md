# Phase 3 Readiness Report

- 作成日: 2026-12-16
- 開始予定: 2026-12-17（day-1）、12-18（day-2）、12-19（day-3）、各日19:00目安 Asia/Tokyo
- 対象: `sns-ops/queue/3day-dryrun.json` の9件
- 判定: **NOT READY（自動投稿を開始しない）**
- 実投稿: **なし**。スケジュール: **未作成**。
- 既存の未コミット成果物: 触れていない。

## 判定の理由（要約）

1. **動画素材が3件足りない**（`laptop-replacement-timing`、`vpn-for-remote-work-checklist`、`freelance-invoice-software-checklist`）。
2. **9件すべてキャプションが未確定**。hook・detail・UTMはあるが、プラットフォーム別の最終文面としてレビューしていない。
3. **PR表記の方針が未確定**。9件中7件のリンク先記事にアフィリエイト広告がある。
4. **既存の投稿スクリプトには、警告・CAPTCHA・2段階認証・本人確認で停止する明示的なガードと、キュー/ログ連携がない**。このままでは厳守事項を満たせない。
5. アカウントのログイン状態は2026-12-15/16時点の記録であり、投稿直前に再確認が必要。

**したがって、12/17〜19の自動投稿は行いません。** 準備が整い、安全確認を通過した場合のみ再開します。

---

## 1. 9件のコンテンツ準備

| ID | 日付 | Platform | 記事 | 投稿タイトル | hook（2秒） | PR表記 | intent |
|---|---|---|---|---|---|---|---|
| d1-youtube | 12/17 | YouTube | モニターアームの導入前確認 | 失敗しないために：モニターアームが自分の環境に合うか分からない｜取り付け前に確認すれば合わない製品を避けられる | モニターアームは買う前に規格を見ます。 | **要**（リンク先に楽天市場の広告） | 高 |
| d1-instagram | 12/17 | Instagram | ノートPCの買い替え時期の見極め | ノートPCを買い替えるべきか迷う｜遅さの原因・OSのサポート期限・バッテリーと発熱など5点を確認 | ノートPCの買い替えは症状から判断します。 | 不要の想定（リンク先に広告なし。投稿自体の宣伝性は要確認） | 高 |
| d1-tiktok | 12/17 | TikTok | Wi-Fiの速度が出ないときに確認すること | Wi-Fiが遅い？｜測定条件から順に確認すれば原因に近づける | Wi-Fiが遅いときは何から見ますか？ | 不要の想定（リンク先に広告なし。投稿自体の宣伝性は要確認） | 中 |
| d2-youtube | 12/18 | YouTube | 在宅ワークの椅子 — デスク環境の安全策 | 在宅用の椅子選びで失敗したくない｜座面の高さ・背もたれ・安定性・座り心地など4点を確認 | 椅子は座り心地より調整範囲を見ます。 | **要**（リンク先にオフィスコムの広告） | 高 |
| d2-instagram | 12/18 | Instagram | デスクライトの導入前確認 | デスクライトは何から選ぶ？｜置き場所と向きを先に決めれば選びやすい | デスクライトは何を先に決めますか？ | **要**（リンク先にAmazonの広告） | 高 |
| d2-tiktok | 12/18 | TikTok | 在宅ワークのVPN利用 | 失敗しないために：在宅ワークのVPN選びで迷う｜接続先と認証情報を先に確認すれば失敗しにくい | VPNは契約前に接続先を確認します。 | **要**（リンク先にMillenVPNの広告） | 高 |
| d3-youtube | 12/19 | YouTube | デスクマットの導入前確認 | デスクマットは必要か？｜天板サイズと用途を先に決めれば失敗しにくい | デスクマットは本当に必要ですか？ | **要**（リンク先にAmazonの広告） | 高 |
| d3-instagram | 12/19 | Instagram | フリーランス向け請求書ソフトの導入前チェックリスト | 失敗しないために：請求書ソフトの選び方が分からない｜必要な機能を先に書き出せば絞れる | 請求書ソフトは機能を先に書き出します。 | **要**（リンク先に楽天市場の広告） | 高 |
| d3-tiktok | 12/19 | TikTok | キーボードの導入前確認 | キーボード選びで迷う｜キーの配列・キーの間隔・接続方法など5点を確認 | キーボードは配列と接続方法で選びます。 | **要**（リンク先にAmazonの広告） | 高 |

### UTM付きURL（再生成済み）

```text
d1-youtube   https://lnd991.github.io/sns-affiliate-loop/2026/12/12/monitor-arm-checklist/?utm_source=youtube&utm_medium=social&utm_campaign=monitor-arm-checklist&utm_content=description
d1-instagram https://lnd991.github.io/sns-affiliate-loop/2026/12/15/laptop-replacement-timing/?utm_source=instagram&utm_medium=social&utm_campaign=laptop-replacement-timing&utm_content=reel_caption
d1-tiktok    https://lnd991.github.io/sns-affiliate-loop/2026/12/15/wifi-slow-speed/?utm_source=tiktok&utm_medium=social&utm_campaign=wifi-slow-speed&utm_content=caption
d2-youtube   https://lnd991.github.io/sns-affiliate-loop/2026/12/09/iteration-077-home-office-chair/?utm_source=youtube&utm_medium=social&utm_campaign=iteration-077-home-office-chair&utm_content=description
d2-instagram https://lnd991.github.io/sns-affiliate-loop/2026/12/11/desk-light-checklist/?utm_source=instagram&utm_medium=social&utm_campaign=desk-light-checklist&utm_content=feed_caption
d2-tiktok    https://lnd991.github.io/sns-affiliate-loop/2026/12/11/vpn-for-remote-work-checklist/?utm_source=tiktok&utm_medium=social&utm_campaign=vpn-for-remote-work-checklist&utm_content=caption
d3-youtube   https://lnd991.github.io/sns-affiliate-loop/2026/12/11/desk-mat-checklist/?utm_source=youtube&utm_medium=social&utm_campaign=desk-mat-checklist&utm_content=description
d3-instagram https://lnd991.github.io/sns-affiliate-loop/2026/12/12/freelance-invoice-software-checklist/?utm_source=instagram&utm_medium=social&utm_campaign=freelance-invoice-software-checklist&utm_content=reel_caption
d3-tiktok    https://lnd991.github.io/sns-affiliate-loop/2026/12/11/keyboard-checklist/?utm_source=tiktok&utm_medium=social&utm_campaign=keyboard-checklist&utm_content=caption
```

キャプションは「hook ＋ 改行 ＋ detail ＋ 改行 ＋ UTM」で生成可能。ただし9件とも最終文面のレビューは未実施。

---

## 2. 動画素材・台本・ショットリスト

| ID | 記事 | 動画素材 | 尺/比率 | 台本 | ショットリスト | 判定 |
|---|---|---|---|---|---|---|
| d1-youtube | monitor-arm-checklist | `home-office-monitor-arm-short.mp4` | 75.7秒 / 1080x1920 | なし | あり | 素材OK。台本なし |
| d1-instagram | laptop-replacement-timing | **なし** | - | なし | なし | **BLOCKER** |
| d1-tiktok | wifi-slow-speed | `wifi-slow-speed-short.mp4` | 53.7秒 / 1080x1920 | なし | なし | 素材OK。台本・ショットリストなし |
| d2-youtube | iteration-077-home-office-chair | `home-office-chair-longform.mp4` | 149.6秒 / 1920x1080 | あり（long/short/carousel） | あり | 最も準備が進んでいる |
| d2-instagram | desk-light-checklist | `desk-light-short.mp4` | 58.5秒 / 1080x1920 | なし | あり | 素材OK。台本なし |
| d2-tiktok | vpn-for-remote-work-checklist | **なし** | - | なし | あり | **BLOCKER** |
| d3-youtube | desk-mat-checklist | `desk-mat-short.mp4` | 55.8秒 / 1080x1920 | なし | あり | 素材OK。台本なし |
| d3-instagram | freelance-invoice-software-checklist | **なし** | - | なし | あり | **BLOCKER** |
| d3-tiktok | keyboard-checklist | `keyboard-checklist-short.mp4` | 52.5秒 / 1080x1920 | なし | あり | 素材OK。台本なし |

補足:
- 縦型ショート6件はすべて1080x1920（9:16）を確認。
- 長尺2件（モニターアーム、椅子）は1920x1080（16:9）。YouTubeの通常動画に使える。
- 動画は `C:\Users\chi\Downloads\blog-videos\` にあり。`R:\Temp\opencode` は一時領域なので、恒久素材は置かない。

---

## 3. 投稿経路（既存スクリプトの安全性）

| スクリプト | 経路 | 安全性 | 判定 |
|---|---|---|---|
| `sns_auto_post.py` | browse MCP（既存ブラウザセッション）、1回1プラットフォーム | 認証情報をリポジトリに置かない。単一投稿で制御しやすい | **最有力**（ただしガードとログ連携が無い） |
| `browser_poster.py` | `sns_auto_post.py` から使われるヘルパー | 単体実行用ではない | 補助 |
| `sns_auto_post_standalone.py` | Playwright / CDP | CDPエンドポイント設定が必要。ブラウザ起動状態に依存 | 次点 |
| `sns_auto_post_final.js` | browse MCP、3プラットフォームを連続投稿 | 1回で複数SNSに出る。1日1本ルールと衝突 | **使わない** |
| `sns_auto_poster.py` | 生成→複数プラットフォーム投稿のオーケストレーター | `--all` で複数SNSに出る | **使わない** |
| `social_poster.py` | instagrapi（ID/パスワード）、tiktok_uploader、YouTube API | パスワード依存。API制限・審査の影響 | 第一選択にしない |
| `youtube-workflow/` | YouTube Data API | 公式API。トークンが有効なら最も安定 | YouTubeはこれを優先候補 |

**結論**: Instagram/TikTokは `sns_auto_post.py` を単一プラットフォームで使うのが最も安全。ただし現状は次の不足がある。

- キューを読まず、1日1本制限を自分では強制しない。
- 警告・CAPTCHA・2段階認証・本人確認を検知して停止する明示的な処理がない。
- 投稿後に `post-log.csv` へURLを書かない。
- 投稿済み確認（失敗時の二重投稿防止）がない。

そのため、**実投稿前に、キューを読み、ゲートを呼び、停止条件を検知し、投稿URLをログに追記するラッパーが必要**。

---

## 4. スケジュール実行の可否

- 実行基盤は**あり**: `automation.create` で `at` / `cron` を `tz: "Asia/Tokyo"` 付きで登録できる。19:00 JST の定期実行も技術的には可能。
- ただし **今回は自動化を作成していない**。理由は上記の未準備（素材3件不足、キャプション未確定、PR未確定、安全ガード未実装）。
- 代替の実行方法:
  1. 準備完了後に、人間が19:00に `sns-ops` の投稿ラッパーを手動実行する。
  2. 準備完了後に、`automation.create` で各日19:00のプロンプトを登録し、エージェントが直前チェック→投稿→ログ記録を行う。
  3. 部分開始する場合は、素材が揃っている6件だけに縮小し、ユーザー承認を得てからスケジュールする。

---

## 5. 実投稿前の安全チェック（必須）

- [ ] 9件すべての動画素材が恒久領域にあり、9:16/16:9の確認済み
- [ ] 9件すべてのキャプション最終稿（hook＋detail＋UTM＋PR表記）
- [ ] PR表記の最終方針（YouTubeの有料プロモーション、InstagramのPR、TikTokの商用コンテンツ開示）
- [ ] 投稿ラッパー: キュー読込、1日1本ゲート、ログ必須、二重投稿チェック
- [ ] 投稿ラッパー: 警告・CAPTCHA・2FA・本人確認・ログイン確認で即停止
- [ ] 投稿直前に各アカウントのログイン状態を確認（ログイン画面なら停止）
- [ ] 投稿直前に同日の既存投稿を確認
- [ ] 初回は手動で画面を監視
- [ ] 失敗時は再投稿前に投稿済みでないことを確認
- [ ] 投稿後にURLを `post-log.csv` へ追記し、表示確認

---

## 6. 次の判断

- **12/17開始は不可**。素材3件とキャプション・PR方針・安全ラッパーが未完了。
- 進める選択肢:
  - A. 素材3件を制作し、9件すべて準備してから開始する（推奨）。
  - B. 素材が揃っている6件だけで開始する（要承認。9件計画からの縮小）。
  - C. API審査を待ち、Instagram/TikTokをAPI投稿にする（ただし現状のInstagramはrupload失敗、TikTokは監査中）。
- いずれも、開始日と範囲の再承認が必要。

---

# 追記（2026-12-16）素材・キャプション・投稿ラッパー

## 判定

- **12/17〜19の自動投稿は行わない。開始日をずらす。**
- 理由: 実投稿アダプターの初回手動確認が未完了で、アカウントのログイン状態とInstagram/TikTokのPR表記要件も投稿直前の確認が必要。
- `automation.create` による19:00 JSTのスケジュール実行は**技術的には可能**だが、**自動化は作成していない**。

## 動画素材（9件）

| ID | 動画 | 状態 |
|---|---|---|
| d1-youtube | `blog-videos/home-office-monitor-arm-short.mp4` | 既存・1080x1920 |
| d1-instagram | `sns-ops/assets/video/laptop-replacement-timing.mp4` | **新規生成**・1080x1920 |
| d1-tiktok | `blog-videos/wifi-slow-speed-short.mp4` | 既存・1080x1920 |
| d2-youtube | `blog-videos/home-office-chair-longform.mp4` | 既存・1920x1080 |
| d2-instagram | `blog-videos/desk-light-short.mp4` | 既存・1080x1920 |
| d2-tiktok | `sns-ops/assets/video/vpn-for-remote-work-checklist.mp4` | **新規生成**・1080x1920 |
| d3-youtube | `blog-videos/desk-mat-short.mp4` | 既存・1080x1920 |
| d3-instagram | `sns-ops/assets/video/freelance-invoice-software-checklist.mp4` | **新規生成**・1080x1920 |
| d3-tiktok | `blog-videos/keyboard-checklist-short.mp4` | 既存・1080x1920 |

新規3件は `sns-ops/scripts/build-vertical-video.js` で生成した。

- laptop-replacement-timing: 35.4秒
- vpn-for-remote-work-checklist: 40.8秒
- freelance-invoice-software-checklist: 40.7秒

生成方法: この作業ツリーに Remotion composer が無いため、他セッションの一時領域を使わず、`sns-ops/` 内の自己完結パイプライン（ffmpeg の gradients/ass/libx264 ＋ Windows日本語TTS Haruka）を使った。出力は `sns-ops/assets/video/` のみ。

## キャプション（9件）

- `sns-ops/captions/<id>.txt` に9件生成（`render-captions.js`）。
- すべて UTM付きURL入り。
- PR表記: **7件あり**（d1-youtube, d2-youtube, d2-instagram, d2-tiktok, d3-youtube, d3-instagram, d3-tiktok）。リンク先記事にアフィリエイト広告があるため。
- PR表記なし: **2件**（d1-instagram = laptop-replacement-timing、d1-tiktok = wifi-slow-speed）。リンク先にアフィリエイトリンクが無いため。ただし投稿自体の宣伝性で開示が必要かはプラットフォーム規約の最終確認が必要。

## 投稿ラッパー

`sns-ops/scripts/post-guarded.js` を実装。

- キューの検証（1日1本、UTM、重複、ログ）
- キャプション・動画の存在確認（動画はプラットフォーム別の縦横も確認）
- アダプターコマンド経由でのみ投稿（既定はドライラン）
- 警告・ログイン確認・2FA・本人確認・CAPTCHA・投稿制限の検知で停止
- 自動リトライ禁止
- 失敗時に投稿URLが見つかった場合は「投稿済み」としてログに記録し、再投稿を止める
- 成功時はURLを `post-log.csv` に追記

テスト: `node --test sns-ops/tests` → **22 pass / 0 fail**（ラッパーの成功・CAPTCHA停止・URL付き失敗・二重投稿拒否を含む）。

## フィードバックの反映

- 3日サイクルは観察に使い、1回の見直しで変えるのは1項目だけ、と明記。
- 計測は3層（動画・プロフィール・ブログ）で、`post-log.csv` に列を追加。
- 1日1本は上限で、無理に埋めない。
- 同じ素材でも冒頭・字幕・説明文・CTAはSNS別に調整する方針を追加。
- タイトル型は短い状況描写から始める形に修正。数字は記事で扱う項目数と一致する場合だけ。
- 記事選定基準に鮮度・独自性・記事へ進む理由を追加。
- 動画内CTAは記事URLの1つに統一。

## 残ブロッカー

1. **実投稿アダプターの初回手動確認が未完了**。テストは偽アダプターで、実ブラウザ投稿は実行していない。
2. **アカウントのログイン状態**は投稿直前に要確認。ログイン画面・2FA・CAPTCHAが出たら停止。
3. **Instagram/TikTokのPR表記要件**の最終確認。
4. **TikTokの監査**はIn review、**InstagramのReels API**はrupload失敗が継続。
5. 数値は引き続き手動エクスポート。

## 新しい開始日

- 12/17〜19の自動投稿はキャンセル。
- 初回を手動で投稿し、画面・URL・ログを確認できた後に、3日サイクルを開始する。
- 新しい開始日は初回手動投稿の完了後に決定する。

---

# 追記（2026-12-16）延期理由の具体化

## (1) 「初回手動確認」の中身

**推奨: 3SNS各1件（YouTube・Instagram・TikTok）を、ユーザーが見守る状態で確認する。**

- 誰が: エージェントがブラウザ操作を実行し、ユーザーが同じ画面を見守る。投稿ボタンを押す前に、ユーザーがタイトル・キャプション・公開範囲・PR表記を確認して承認する。
- 何を: 各SNSで「ログイン済み → アップロード → キャプション/UTM → 公開範囲 → 投稿 → URL取得 → ログ追記」まで。
- なぜ3件か: 3SNSはUI・アップロード経路・公開範囲・制限の出方が異なる。1件だけだと、他の2つは未検証のまま自動化することになる。
- 1件で足りる場合: どうしても最短にしたいなら、最も壊れやすいInstagramまたはTikTokの1件だけでも「ブラウザ自動化の基本動作」は確認できる。ただしYouTubeともう片方は未検証のままになる。
- 1件も投稿せずに自動化を始めるのは不可。

## (2) ログイン状態の未確認箇所

| ブラウザ/プロファイル | 用途 | 状態 |
|---|---|---|
| このセッションの in-app browser（`browser` ツール） | 確認・手動補助 | **未確認**。Google系は未ログインを確認済み（GA4画面）。Instagram/TikTok/YouTubeは未確認 |
| `sns_auto_post.py` が使う LoopSite ブラウザ（browse MCP、`browser_id="loopsite"`） | ブラウザ自動投稿 | **未確認** |
| `sns_auto_post_standalone.py` が繋ぐ CDP ブラウザ | スケジュール実行の候補 | **未確認**（CDPエンドポイントの設定も必要） |

ユーザーが、**実際に投稿に使うブラウザ/プロファイル**で YouTube・Instagram・TikTok にログインすれば、このブロッカーは解消する。2FA・CAPTCHA・本人確認はユーザー操作が必要。認証情報はチャットやリポジトリに書かない。

## (3) PR表記の最終確認とは

最終確認が必要なのは「リンク先にアフィリエイト広告があるだけの投稿」を、各プラットフォームが有料プロモーションとして扱うかどうか。

- YouTube: 「有料プロモーション」チェックの要否
- Instagram: 「有料パートナーシップ」ラベルまたは `#PR` の要否
- TikTok: 「商用コンテンツ」トグルの要否

広告なし2件（laptop-replacement-timing、wifi-slow-speed）だけの判断では足りない。**リンク先に広告がある7件の扱い**が本体。

**全9件にPR表記を付ける案: 可（安全側）。** ただし次の条件付き。

- 文言は「PR：リンク先の記事にはアフィリエイト広告を含む場合があります。#PR」のようにし、広告がない2件について「この動画は広告です」と断定しない。
- キャプションの `#PR` だけではプラットフォームの開示要件を満たさない可能性がある。YouTubeのチェック、Instagramのラベル、TikTokのトグルは別途確認する。
- 迷うなら全9件に付ける方が安全。ただし公式ラベルの設定は手動確認が必要。

## (4) 横型が混ざる件

既存6件のうち横型（1920x1080）は **d2-youtube（在宅ワークの椅子、`home-office-chair-longform.mp4`）だけ**。

- d2-youtube は `postType=long` のYouTube通常動画なので、16:9で正しい。
- Instagram/TikTokの5件（d1-instagram, d1-tiktok, d2-instagram, d3-instagram, d3-tiktok）はすべて1080x1920の縦型。
- したがって、縦型SNS投稿に横型が混ざる問題は**ない**。d2-youtubeをShortsとして出す場合だけ、縦型に差し替える必要がある。

## (5) 最短開始日とスケジュール作成手順

前提: ブラウザのログイン、PR方針、実投稿アダプターの手動確認が完了した場合。

| 手動確認の進め方 | 最短開始日 |
|---|---|
| 12/17に3SNS各1件をまとめて確認 | **12/18から3日サイクル開始** |
| 12/17〜19に1日1件ずつ確認 | **12/20から3日サイクル開始** |
| 1件だけ確認して開始 | 12/18開始。ただし残り2SNSは未検証のまま |

12/17〜19の自動投稿は行わない。

スケジュール作成手順:

1. 実際に使うブラウザ/プロファイルで3SNSにログインする（ユーザー操作）。
2. 投稿アダプターを確定する（候補: `sns_auto_post_standalone.py`。`sns_auto_post.py` はCode Mode前提）。
3. `sns-ops/scripts/post-guarded.js --id=<id> --execute --adapter="<command>"` を1件ずつ手動で実行し、ユーザーが見守る。
4. `sns-ops/log/post-log.csv` に投稿URLと日時が入ったこと、URLが表示できることを確認する。
5. 3SNS分の確認後、`automation.create` で各日19:00 Asia/Tokyo のジョブを作る（`trigger: {type:"at", at:"2026-12-20T19:00", tz:"Asia/Tokyo"}` など）。
6. ジョブの内容は「ラッパーを実行し、警告・ログイン確認・2FA・本人確認・CAPTCHA・投稿制限が出たら停止して報告する」にする。
7. `automation.list` で次回実行時刻を確認する。
8. 各実行後に投稿URLとログを確認し、異常があれば即座にジョブを一時停止する。

現在は 1〜4 が未完了のため、5以降は作成していない。

---

# 追記（2026-12-16）ログイン状態の確認

- 確認した経路: **in-app browser**（このセッションで操作できるブラウザ）。LoopSite ブラウザと CDP ブラウザは未設定・未確認。
- **Instagram: 未ログイン。** `instagram.com` を開いたところ、ユーザー名/パスワードのログイン画面が表示された。`@loopblog.telework` の表示は確認できなかった。
- 指示により、ログイン画面が出た時点で**確認を停止**した。TikTok と YouTube は未確認。
- 認証情報の入力・記録・表示はしていない。アカウント設定の変更もしていない。実投稿もしていない。

解消には、ユーザーが実際に使うブラウザで Instagram（必要なら TikTok・YouTube も）にログインする操作が必要。2FA・本人確認・CAPTCHA が出た場合はユーザー操作で対応し、エージェントは認証情報を扱わない。ログイン後、同じ経路で3SNSのアカウント名を再確認する。

---

# 追記（2026-12-16）ログイン再確認

ユーザーから「すべてログイン済み」との連絡を受けて、同じ in-app browser で再確認した。

- **Instagram: 依然として未ログイン。** `instagram.com` にログイン画面（携帯電話番号/ユーザーネーム/メールアドレス、パスワード、ログインボタン）が表示された。`@loopblog.telework` の表示は無い。
- 指示により、ログイン画面が出た時点で**停止**。TikTok と YouTube は確認していない。
- 認証情報の入力・記録・表示、アカウント設定の変更、実投稿は行っていない。

**考えられる原因**: ユーザーがログインしたブラウザ/プロファイルと、このセッションの in-app browser が別の可能性がある。in-app browser でログインし直すか、実際に使う LoopSite/CDP ブラウザを指定してもらう必要がある。ログイン画面・2FA・本人確認・CAPTCHA が出た場合は、そこで停止して報告する。

---

# 追記（2026-12-16）Brave経路でのログイン確認

ユーザーのログイン先は **Brave Browser** で、in-app browser ではなかった。`browse` MCP（LoopSite、Braveの拡張経由）で読み取り専用タブを開いて確認した。

| SNS | ログイン | 確認したアカウント名 | 想定との一致 |
|---|---|---|---|
| YouTube | 済み | チャンネル名「Loop Blog 在宅ワーク」、ハンドル `@loopblog.telework`、チャンネルID `UCkozCGxJ4StE4i7aso8ua-Q` | **一致** |
| Instagram | 済み | `@loopblog.telework`（プロフィールに「プロフィールを編集」が表示） | **一致** |
| TikTok | 済み | `@loopblog.telework`、表示名「Loop Blog 在宅ワーク」 | **一致** |

- ログイン画面・2FA・本人確認・CAPTCHA は出なかった。
- 認証情報の入力・記録・表示、アカウント設定の変更、実投稿は行っていない。
- 確認用に開いたタブはすべて閉じた。既存のタブには触れていない。

## A/Bの結論

- **A（Braveのログイン済みセッションを使う）が現実的**。`browse` MCP が Brave に接続できており、`sns_auto_post.py` は同じ `browse` ツールを使う設計。CDP接続やプロファイル指定は不要（確認用途では）。
- **B（in-app browserでログインし直す）は不要**。ユーザーが内蔵ブラウザを普段使っていないため、最終手段とする。
- 注意: `sns_auto_post.py` は Code Mode の `browse` ツール前提。スケジュール実行する場合は、Code Mode の自動化アクションから呼ぶか、`browse` を使うJSラッパーが必要。`sns_auto_post_standalone.py` の CDP 経路は、Brave にデバッグポートを開ける場合だけ必要。

## 保留中の作業（今回は未実施）

- Meta Business Suite の Facebookページ名「Aiマネー史」→「Loop Blog」への変更。
- 変更手順・審査・制限の有無を先に確認し、要点を報告してから実施する。今回はページ名を変更していない。

---

# 追記（2026-12-16）day-1 投稿前チェック

Brave のログイン済みセッションで、投稿前に各SNSの当日分を確認した。

| SNS | 本日の既存投稿 | 判定 |
|---|---|---|
| YouTube | 2026/12/16 公開の動画が複数ある（モニターアーム関連を含む） | **本日は投稿しない** |
| Instagram | 最新リールが36分前 | **本日は投稿しない** |
| TikTok | 最新動画が5分前（非公開設定） | **本日は投稿しない** |

- 各SNS 1日1本の上限に達しているため、day-1 の新規投稿は**実行していない**。
- 警告・投稿制限・ログイン確認・2FA・本人確認・CAPTCHA は出ていない。
- 新規投稿は0件、新しい投稿URLは無い。`post-log.csv` への追記も無い。
- スケジュールは**作成していない**。条件8の「3SNSの初回投稿が成功」がまだ満たされていないため。
- 代替案: 2026-12-17 19:00 に day-1、12-18 に day-2、12-19 に day-3 を実行する（ユーザー承認が必要）。12/17 も当日投稿があれば同じルールで見送る。

---

# 追記（2026-12-16）計画変更後の day-1 実行結果

ユーザー指示により1日1本の上限を解除し、本日 day-1 を実行、day-2 を 12/17、day-3 を 12/18 に変更した。

| SNS | 結果 | 投稿URL | 表示確認 |
|---|---|---|---|
| YouTube | **投稿成功** | https://youtube.com/shorts/nHAciFIskMc | 公開（2026/12/16）。Shorts一覧で確認 |
| Instagram | **投稿成功**（リール） | https://www.instagram.com/reels/DeS3S9doVhc/ | プロフィールの投稿数 45→46 を確認 |
| TikTok | **未投稿（停止）** | - | アップロード画面に既存の未保存ドラフト確認が出たため、破棄も続行もせず停止 |

- 同一記事・同一動画の重複は、投稿前の確認では見つからなかった。
- キャプション/説明文にはUTM付き記事URLと「PR：広告を含む場合があります。#PR」を入れた。
- YouTubeの「有料プロモーション」チェックは、今回のアップロード画面には表示されなかった。Instagramの有料パートナーシップ/商用コンテンツの切替も、リール投稿画面には表示されなかった。TikTokは未投稿のため未確認。
- ブラウザの動画・音声要素はミュートした。
- `post-log.csv` には YouTube と Instagram の投稿URLを追記した。TikTokは追記なし。
- 認証情報の記録・表示はしていない。既存の未コミット作業と別セッションの動画生成には触れていない。

## スケジュール

新規に2件だけ作成した（12/19分は元々存在せず、削除不要）。

| 日付 | 内容 | automation ID | 状態 |
|---|---|---|---|
| 2026-12-17 19:00 JST | day-2（d2-youtube / d2-instagram / d2-tiktok） | `aut_27ce704320016zpZEsEcuD98pa` | active |
| 2026-12-18 19:00 JST | day-3（d3-youtube / d3-instagram / d3-tiktok） | `aut_27ce704340012Uo2AFUciHrUvs` | active |

各ジョブは、投稿前の重複確認、1日1本ではなく同一記事・同一動画の重複禁止、UTM/PR表記、プラットフォームの商用表示確認、警告・制限・ログイン・2FA・本人確認・CAPTCHAでの停止、失敗時の投稿済み確認、投稿URLのログ記録と表示確認、ブラウザ音声のミュートを含む。TikTokの未保存ドラフト確認が出た場合は停止するよう明記した。

## 残ブロッカー

- TikTokの未保存ドラフト: ユーザーが保存/破棄を決めるか、別の投稿経路を承認する必要がある。自動化はこの画面が出た時点で停止する。
- YouTube/Instagramの商用・プロモーション表示が今回の画面に出なかった点は、各プラットフォームの管理画面で再確認が必要。

## TikTokの未保存ドラフトの読み取り（破棄せず）

ユーザーが心当たりなしとのことなので、破棄も続行もせず、Brave内のTikTok下書き領域（IndexedDB `web_creation_draft`）のメタデータだけを読み取った。

| 項目 | 値 |
|---|---|
| 動画ファイル名 | `home-wifi-security-short.mp4` |
| サイズ | 20,718,815 bytes |
| 解像度 | 1080x1920 |
| 長さ | 67.1秒 |
| キャプション | `home-wifi-security-short`（ファイル名のみ。本文は未入力） |
| 作成時刻 | 2026-12-16 01:28 JST（UTC 2026-12-15 16:28） |
| 更新時刻 | 2026-12-16 01:56 JST（UTC 2026-12-15 16:56） |
| その他 | AIGCラベルなし。公開範囲の値は読み取ったが意味は未確認 |

- 動画は自宅Wi-Fiセキュリティのショートで、day-1のTikTok対象（`wifi-slow-speed`）とは別の記事。
- ユーザーが心当たりなしとのことなので、別セッションのアップロード作業の可能性がある。
- **破棄・続行はしていない**。ユーザーの指示があるまで触らない。

## 追記（2026-12-16）TikTokドラフト保存と day-1 TikTok 投稿

- ユーザー指示により、未保存ドラフトは**「続ける」で保存扱いのまま保持**した。破棄はしていない。IndexedDB の下書きデータは残っている。
- 新規投稿は、ドラフトとは別のクラシック投稿ページ（`tiktok.com/upload`）から行った。ドラフトの編集画面とは分離している。
- 投稿した動画: `wifi-slow-speed-short.mp4`（1080x1920、約54秒）
- 投稿URL: https://www.tiktok.com/@loopblog.telework/video/7719742179442216199
- キャプション: UTM付き記事URLと「PR：広告を含む場合があります。#PR」を含む。
- 商用コンテンツ開示スイッチ: **ONに設定**。ただし実際のラベル表示は未確認。
- **公開範囲は「誰でも」を選んだが、投稿後の一覧では「自分のみ」「コンテンツ審査中」と表示された。** 理由は未確認。公開表示の確認は `ERR_HTTP_RESPONSE_CODE_FAILURE` でできなかった。
- 警告・投稿制限・ログイン確認・2FA・本人確認・CAPTCHA は出ていない。
- `post-log.csv` に投稿URLと状態を追記した。ブラウザの音はミュートしたまま。
- 認証情報は記録・表示していない。既存の未コミット作業と別セッションの動画生成には触れていない。

---

# 追記（2026-12-17）day-2 実行結果

- 実行: 2026-12-17 19:00 JST 頃。経路は Brave のログイン済みセッション（browse MCP）。
- 投稿前のログイン確認: YouTube Studio・Instagram プロフィール・TikTok Studio のいずれもログイン済みのアカウント画面を確認した。
- 警告・投稿制限・ログイン確認・2FA・本人確認・CAPTCHA は出ていない。

| ID | SNS | 結果 | 理由・確認内容 |
|---|---|---|---|
| d2-youtube | YouTube | **見送り（重複）** | 同一記事 `iteration-077-home-office-chair`・同一動画（2:30＝`home-office-chair-longform.mp4`、149.65秒）が既に投稿済み。確認した投稿: https://www.youtube.com/watch?v=XEI9kSuraB8 （説明文の元記事が `.../2026/12/09/iteration-077-home-office-chair/`、公開 2026-12-16 10:05 JST、長さ150秒）。ショート版（1:18、`WxsxWfBYA9Q`）もある。 |
| d2-instagram | Instagram | **見送り（重複）** | 同一記事 `desk-light-checklist`・同一動画（58.5秒＝`desk-light-short.mp4`）のリールが既に投稿済み。確認した投稿: https://www.instagram.com/loopblog.telework/reel/Dg_QAmgDUkL/ （投稿 2026-12-16 08:51 JST、動画長 58.53秒、キャプションはデスクライト導入前の6項目）。 |
| d2-tiktok | TikTok | **停止（未投稿）** | TikTok Studio の「投稿の説明を検索」で「VPN」を検索し該当なし（重複なし）を確認。アップロード画面（`tiktok.com/upload` → `tiktok.com/tiktokstudio/upload`）で「編集していた動画は保存されませんでした。編集を続けますか？」（破棄する／続ける）が表示されたため、指示どおり**破棄も続行もせず停止**した。 |

- 本日の既存投稿: 別パイプラインによる動画が3SNSに複数ある（YouTube は 2026/12/17 公開の通常動画が複数、Instagram は本日のリール、TikTok は本日 10:51〜15:37 の動画）。いずれも今回の day-2 対象記事・動画とは別。
- TikTok の未保存ドラフト確認ダイアログはクリックせず、アップロードタブを開いたままにしてある（破棄・続行の判断はユーザーに委ねる）。
- 動画アセット確認: d2-tiktok = `sns-ops/assets/video/vpn-for-remote-work-checklist.mp4`（1080x1920、40.8秒、h264）、d2-youtube = 1920x1080（long、149.65秒）、d2-instagram = 1080x1920（58.58秒）。1080x1920の縦型指定は d2-tiktok で満たす。
- 新規投稿 0件、新しい投稿URLなし。`post-log.csv` への追記なし。ブラウザの video/audio 要素はミュートした。
- 認証情報の入力・記録・表示はしていない。既存の未コミット作業と別セッションの動画生成には触れていない。

---

# 追記（2026-12-18）TikTokドラフト破棄の確認

- ユーザーから「ドラフトは破棄していいよ」との承認を受けた。
- 破棄前に IndexedDB `web_creation_draft` のメタデータを読み取り専用で確認したところ、**承認対象の旧ドラフト（`home-wifi-security-short.mp4`、2026-12-16 作成）は既に存在しなかった**。
- 代わりに、**本日 2026-12-18 15:17 JST 頃に作成された別の下書き**が1件あった。
  - キャプション: `タイムトラッカー｜確認6項目 #Shorts`
  - 動画: `video/mp4` 20,243,424 bytes、サムネイル `image/png` 114,277 bytes
  - 作成 2026-12-18 15:17 JST / 更新 2026-12-18 15:18 JST
- これは別セッションの作業（本日のTikTok投稿パイプライン）と判断できるため、**破棄も続行もせず停止**した。アップロード画面の「破棄する／続ける」はクリックしていない。
- 確認用に開いたタブは閉じた。既存の他セッションのタブ（TikTok Studio、A8.net）には触れていない。
- 新規投稿 0件。`post-log.csv` への追記なし。認証情報の記録・表示なし。
