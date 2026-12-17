# 3日分キュー レビュー反映メモ

- 作成日: 2026-12-16
- 対象: `sns-ops/queue/3day-dryrun.json`（9件）
- モード: ドライランのみ。**実投稿はしていない。**
- 差し替え提案: **未適用**。ユーザー承認後に反映する。
- 既存の未コミット成果物: 触れていない。

---

## 1. 差し替え候補（承認前の提案）

### day-2 TikTok: 現行 `ai-chat-safety-check`（intent 低）

| 候補 | 記事タイトル | article_slug | カテゴリ | intent | 差し替え理由 |
|---|---|---|---|---|---|
| A | AI記事作成ツールの確認手順 — 下書きの出典確認とファクトチェック | `ai-article-writing-checklist` | business | 高 | AIツールの導入・契約を検討する読者に近く、現行の「安全な使い方」より購入意図が高い |
| B | 在宅ワークのVPN利用 — 接続前に確認する手順 | `vpn-for-remote-work-checklist` | network | 高 | VPNサービスの契約検討に近い。在宅ワークのセキュリティ文脈も維持できる |

差し替え時のUTM例:

```text
A: https://lnd991.github.io/sns-affiliate-loop/2026/12/11/ai-article-writing-checklist/?utm_source=tiktok&utm_medium=social&utm_campaign=ai-article-writing-checklist&utm_content=caption
B: https://lnd991.github.io/sns-affiliate-loop/2026/12/11/vpn-for-remote-work-checklist/?utm_source=tiktok&utm_medium=social&utm_campaign=vpn-for-remote-work-checklist&utm_content=caption
```

### day-3 Instagram: 現行 `online-course-keep-going`（intent 低）

| 候補 | 記事タイトル | article_slug | カテゴリ | intent | 差し替え理由 |
|---|---|---|---|---|---|
| A | フリーランス向け請求書ソフトの導入前チェックリスト | `freelance-invoice-software-checklist` | business | 高 | 請求書ソフトの契約前検討に直結し、購入意図が高い |
| B | 自宅NASの導入前確認 — バックアップ保存先としての検討手順 | `home-nas-backup-checklist` | device | 高 | NASという機器購入の検討に直結する。カテゴリの偏りも減らせる |

差し替え時のUTM例:

```text
A: https://lnd991.github.io/sns-affiliate-loop/2026/12/12/freelance-invoice-software-checklist/?utm_source=instagram&utm_medium=social&utm_campaign=freelance-invoice-software-checklist&utm_content=reel_caption
B: https://lnd991.github.io/sns-affiliate-loop/2026/12/11/home-nas-backup-checklist/?utm_source=instagram&utm_medium=social&utm_campaign=home-nas-backup-checklist&utm_content=reel_caption
```

**注意**: 上記は候補であり、キューは現行の `ai-chat-safety-check` / `online-course-keep-going` のまま。承認後に差し替える。

---

## 2. タイトル型の再生成（9件）

型の定義:

- **失敗回避型** (`failure-avoidance`): `失敗しないために：{{problem}}｜{{conclusion}}`
- **数字/具体型** (`specific`): `{{problem}}｜{{specifics.join('・')}}など{{specifics.length}}点を確認`（件数は記事に書かれた具体項目の数だけ）
- **質問/結論型** (`question-conclusion`): `{{problem}}？｜{{conclusion}}`

同じプラットフォームで同じ型が連続しないよう、各プラットフォーム内で3型を一巡させている。

| Day | Platform | article_slug | 型 | 投稿タイトル | hook（2秒） |
|---|---|---|---|---|---|
| day-1 | YouTube | `monitor-arm-checklist` | 失敗回避型 | 失敗しないために：モニターアームが自分の環境に合うか分からない｜取り付け前に確認すれば合わない製品を避けられる | モニターアームは買う前に規格を見ます。 |
| day-1 | Instagram | `laptop-replacement-timing` | 数字/具体型 | ノートPCを買い替えるべきか迷う｜遅さの原因・OSのサポート期限・バッテリーと発熱など5点を確認 | ノートPCの買い替えは症状から判断します。 |
| day-1 | TikTok | `wifi-slow-speed` | 質問/結論型 | Wi-Fiが遅い？｜測定条件から順に確認すれば原因に近づける | Wi-Fiが遅いときは何から見ますか？ |
| day-2 | YouTube | `iteration-077-home-office-chair` | 数字/具体型 | 在宅用の椅子選びで失敗したくない｜座面の高さ・背もたれ・安定性・座り心地など4点を確認 | 椅子は座り心地より調整範囲を見ます。 |
| day-2 | Instagram | `desk-light-checklist` | 質問/結論型 | デスクライトは何から選ぶ？｜置き場所と向きを先に決めれば選びやすい | デスクライトは何を先に決めますか？ |
| day-2 | TikTok | `ai-chat-safety-check` | 失敗回避型 | 失敗しないために：AIチャットに仕事の情報を入れてよいか迷う｜入力前に確認すれば事故を減らせる | AIチャットには機密情報を貼らない。 |
| day-3 | YouTube | `desk-mat-checklist` | 質問/結論型 | デスクマットは必要か？｜天板サイズと用途を先に決めれば失敗しにくい | デスクマットは本当に必要ですか？ |
| day-3 | Instagram | `online-course-keep-going` | 失敗回避型 | 失敗しないために：オンライン講座が続かない｜1回の分量を小さく決めれば続けやすい | オンライン講座は1回の量を小さくします。 |
| day-3 | TikTok | `keyboard-checklist` | 数字/具体型 | キーボード選びで迷う｜キーの配列・キーの間隔・接続方法など5点を確認 | キーボードは配列と接続方法で選びます。 |

型の連続チェック:

- YouTube: 失敗回避型 → 数字/具体型 → 質問/結論型
- Instagram: 数字/具体型 → 質問/結論型 → 失敗回避型
- TikTok: 質問/結論型 → 失敗回避型 → 数字/具体型

---

## 3. hookの短縮（詳細は後半へ）

新hookはすべて40文字以内の一文。旧hookの「失敗」と「結論」は `detail` に回した。

### d1-youtube
- 旧hook: 「モニターアームが自分の環境に合うか分からない」で画面サイズ・重さ・VESA規格を見ずに買って後悔。取り付け前に確認すれば合わない製品を避けられる。
- 新hook（19文字）: モニターアームは買う前に規格を見ます。
- detail: 画面サイズ・重さ・VESA規格を見ずに買って後悔。取り付け前に確認すれば合わない製品を避けられる。

### d1-instagram
- 旧hook: 「ノートPCを買い替えるべきか迷う」で遅さの原因を切り分けずに買い替えてしまう。症状とサポート期限を順に確認すれば判断できる。
- 新hook（21文字）: ノートPCの買い替えは症状から判断します。
- detail: 遅さの原因を切り分けずに買い替えてしまう。症状とサポート期限を順に確認すれば判断できる。

### d1-tiktok
- 旧hook: 「Wi-Fiが遅い原因が分からない」でルーターを買い替えても直らない。切り分けの順番を決めれば原因に近づける。
- 新hook（19文字）: Wi-Fiが遅いときは何から見ますか？
- detail: 原因を切り分けずにルーターを買い替える。測定条件から順に確認すれば原因に近づける。

### d2-youtube
- 旧hook: 「在宅用の椅子選びで失敗したくない」で座り心地だけで選んで高さが合わない。調整できる範囲を先に確認すれば合わない椅子を避けられる。
- 新hook（18文字）: 椅子は座り心地より調整範囲を見ます。
- detail: 座り心地だけで選んで高さが合わない。調整できる範囲を先に確認すれば合わない椅子を避けられる。

### d2-instagram
- 旧hook: 「デスクライトの選び方が分からない」で明るさだけ見て眩しさを見落とす。置き場所と向きを先に決めれば選びやすい。
- 新hook（17文字）: デスクライトは何を先に決めますか？
- detail: 明るさだけ見て眩しさを見落とす。置き場所と向きを先に決めれば選びやすい。

### d2-tiktok
- 旧hook: 「AIチャットに仕事の情報を入れてよいか迷う」で機密情報をそのまま貼ってしまう。入力前に確認すれば事故を減らせる。
- 新hook（18文字）: AIチャットには機密情報を貼らない。
- detail: 機密情報をそのまま貼ってしまう。入力前に確認すれば事故を減らせる。

### d3-youtube
- 旧hook: 「デスクマットが必要か分からない」でサイズを測らずに買って机からはみ出す。天板サイズと用途を先に決めれば失敗しにくい。
- 新hook（16文字）: デスクマットは本当に必要ですか？
- detail: サイズを測らずに買って机からはみ出す。天板サイズと用途を先に決めれば失敗しにくい。

### d3-instagram
- 旧hook: 「オンライン講座が続かない」で最初にまとめて申し込んで挫折する。1回の分量を小さく決めれば続けやすい。
- 新hook（20文字）: オンライン講座は1回の量を小さくします。
- detail: 最初にまとめて申し込んで挫折する。1回の分量を小さく決めれば続けやすい。

### d3-tiktok
- 旧hook: 「キーボード選びで迷う」で打鍵感だけで選んで接続方式を見落とす。使う場所と接続方式を先に決めれば絞れる。
- 新hook（19文字）: キーボードは配列と接続方法で選びます。
- detail: 打鍵感だけで選んで接続方式を見落とす。使う場所と接続方式を先に決めれば絞れる。

---

## 4. キューに追加したフィールドと検証

追加:

- `titlePattern`: `failure-avoidance` / `specific` / `question-conclusion`
- `specifics`: 数字/具体型のときの、記事に書かれている具体項目（2件以上）
- `hook`: 40文字以内の一文
- `selection_reason`: 選定理由
- `intent`: `高` / `中` / `低`

検証テスト（`node --test sns-ops/tests`）: **16 pass / 0 fail**。

追加・更新した主なテスト:

- 同一プラットフォーム・同一日の2件目を拒否
- Xを拒否
- `utmContent` 欠落を拒否
- UTM URLの重複を拒否
- タイトルの必須要素欠落を拒否
- **同一プラットフォームで同じ型が連続した日を拒否**
- **hookが40文字を超えたら拒否**
- **hookが複数文なら拒否**
- **数字/具体型で specifics が2件未満なら拒否**
- **selection_reason 欠落・intent 不正を拒否**
- ログ必須・二重投稿拒否・追記専用ログ

ドライラン（`node sns-ops/scripts/dry-run.js`）: **PASS**

- 9件、YouTube 3 / Instagram 3 / TikTok 3
- 型: 失敗回避型 3 / 数字/具体型 3 / 質問/結論型 3
- intent: 高 6 / 中 1 / 低 2
- エラー0、警告0

---

## 5. 残リスク・承認事項

- 差し替え候補は**未適用**。承認後にキューを更新し、再ドライランする。
- `intent` は記事タイトル・descriptionからの**判断**であり、実測値ではない。
- `specifics` は記事内容に依存する。記事を改稿したら再検証が必要。
- 「40文字＝2秒」は目安のヒューリスティックで、実際の読みやすさは人間の確認が必要。
- 実投稿処理は未実装。初回は手動確認、警告・CAPTCHA・ログイン確認が出たら即停止する方針は変わらない。
- 開始日は未固定。開始日決定後に実日付へ変換して再検証する。
- GA4等の数値は引き続き手動エクスポート。認証情報は保存しない。

---

# 追記（2026-12-16）差し替え確定

## アフィリエイトリンクの確認

| 差し替え先 | `affiliate_link` | 広告主 | 判定 |
|---|---|---|---|
| `vpn-for-remote-work-checklist` | あり（A8） | MillenVPN | **適用可** |
| `freelance-invoice-software-checklist` | あり（楽天市場） | 楽天市場 | **適用可** |

両記事とも front matter に `affiliate: true` と `affiliate_link` があり、本文にもアフィリエイト広告の表示があります。そのため差し替えを適用しました。

## 適用した差し替え

| Day | Platform | 旧 | 新 |
|---|---|---|---|
| day-2 | TikTok | `ai-chat-safety-check` | `vpn-for-remote-work-checklist` |
| day-3 | Instagram | `online-course-keep-going` | `freelance-invoice-software-checklist` |

## 新しい2件

| id | 型 | タイトル | hook（文字数） | selection_reason | intent |
|---|---|---|---|---|---|
| d2-tiktok | 失敗回避型 | 失敗しないために：在宅ワークのVPN選びで迷う｜接続先と認証情報を先に確認すれば失敗しにくい | VPNは契約前に接続先を確認します。（18） | VPN契約の検討に近く購入意図が高い。在宅ワークのセキュリティ文脈も維持できる。 | 高 |
| d3-instagram | 失敗回避型 | 失敗しないために：請求書ソフトの選び方が分からない｜必要な機能を先に書き出せば絞れる | 請求書ソフトは機能を先に書き出します。（19） | 請求書ソフトの契約前検討に直結し購入意図が高い。 | 高 |

再生成したUTM:

```text
d2-tiktok: https://lnd991.github.io/sns-affiliate-loop/2026/12/11/vpn-for-remote-work-checklist/?utm_source=tiktok&utm_medium=social&utm_campaign=vpn-for-remote-work-checklist&utm_content=caption
d3-instagram: https://lnd991.github.io/sns-affiliate-loop/2026/12/12/freelance-invoice-software-checklist/?utm_source=instagram&utm_medium=social&utm_campaign=freelance-invoice-software-checklist&utm_content=reel_caption
```

## 再検証結果

- `node --test sns-ops/tests`: **16 pass / 0 fail**
- `node sns-ops/scripts/dry-run.js`: **PASS**
  - 9件、YouTube 3 / Instagram 3 / TikTok 3
  - 型: 失敗回避型 3 / 数字/具体型 3 / 質問/結論型 3（各プラットフォームで連続なし）
  - intent: 高 8 / 中 1 / 低 0
  - エラー0、警告0
- **実投稿はしていない。** 既存の未コミット成果物にも触れていない。

---

## 更新メモ（2026-12-16 後半）

第三のAI（Sakana Fugu Max）の指摘を受け、タイトル型を「短い状況描写から始める」形に更新した。失敗回避型は `{{problem}}。{{failure}}を避けるには` になり、数字/具体型の件数は記事で扱う項目数と一致する場合だけ使う。最新の9件は `sns-ops/out/dry-run-report.md`、最終キャプションは `sns-ops/captions/` を参照。差し替え2件（d2-tiktok = vpn-for-remote-work-checklist、d3-instagram = freelance-invoice-software-checklist）は確定済み。
