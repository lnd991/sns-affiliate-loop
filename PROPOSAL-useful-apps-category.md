# 提案: 「便利アプリ」カテゴリの追加可否（調査・検討のみ）

- 日付: 2026-12-16
- 状態: 提案段階。**カテゴリ追加・記事公開・設定変更は未実施。** 実施はユーザーの確認後。
- 機密情報は含まない（アフィリエイトリンク自体は転記していない）。

## 結論（推奨）

**条件付きで追加を推奨する。** ただし一括の作り替えはせず、新規記事を中心に段階的に始める。

- カテゴリkey: `apps`、表示名: `便利アプリ`、入口URL: `/categories/apps/`
- 既存記事は原則そのまま（大規模な再分類はしない）。アプリ中心の既存4本だけ、承認後に `apps` へ移す案を別途確認する。
- 代表記事を5本程度そろえてから公開し、反応を見る。
- Pi-holeは慎重に、NewPipeは当面見送りを推奨（理由は後述）。

## 現在のカテゴリ構成（調査結果）

日本語記事 2,002本。`docs/_data/editorial.yml` の6カテゴリ（主5＋`ai`）で運用している。

| カテゴリ | key | 日本語記事数 | 対応する有料側の既存テーマ例 |
|---|---|---:|---|
| デスク環境 | `desk` | 442 | デスク用品、業務ソフト（弥生など） |
| PC・機器 | `device` | 440 | NAS、クラウドストレージ、Plaud、Amazon/楽天 |
| 回線・通信 | `network` | 268 | 光回線、VPN（MillenVPN／インターリンク） |
| 学び・スキル | `learn` | 320 | オンライン講座、英会話、動画編集 |
| 実務・事業 | `business` | 273 | 請求書ソフト、レンタルサーバー、ドメイン、FAX |
| AI活用 | `ai` | 259 | AIライティング、文字起こし（Notta）など |

アプリ系の既存記事は特定カテゴリにまとまっておらず、分散している:

- `password-manager-checklist`（device）、`password-manager-mfa-checklist`（network）、`ai-family-password-management-checklist`（ai）
- `cloud-storage-sharing-checklist`（device、XServerドライブ）
- `note-app-selection-checklist`（learn）
- `screen-sharing-safety-checklist`（device）
- VPN関連8本（network中心）、請求書ソフト関連（business）、バックアップ関連6本、Web会議関連17本など

Pi-hole / Jellyfin / NewPipe を題材にした日本語記事は **0本**（スラッグ検索で確認）。

## 既存カテゴリとの重なり

| 新カテゴリの想定テーマ | 重なる既存カテゴリ | 境界の目安（提案） |
|---|---|---|
| パスワード管理・メモ・タスク管理などの単体アプリ | device / learn / business | ソフト単体で完結する紹介は `apps`。機器・契約が主役の記事は既存カテゴリ |
| Pi-hole・自宅サーバー（Jellyfin等） | network / device | 回線・VPN契約が主役なら network、NAS機器選定は device。自宅サーバー構築手順は `apps` |
| 画面録画・配信ツール | learn / ai | 学習講座の紹介は learn、ツール単体の使い方・選び方は `apps` |
| AI生成・要約ツール | ai | AIが主役なら ai のまま。汎用効率化ツールは `apps` |

重なり自体は避けられないが、「アプリ単体で完結するか／契約・機器が主役か」で線を引けば運用可能。タイトル・カテゴリの分類ルールを editorial に1行で決めておくことを推奨する。

## カテゴリ追加に必要な最小変更（実施時の見込み）

カテゴリ表示はほぼ `docs/_data/editorial.yml` の `categories` から自動生成される（トップ、カテゴリページのナビ、検索の絞り込み、記事カードのラベル）。必要な変更は次のとおり:

1. `docs/_data/editorial.yml` に1エントリ追加（`key: apps`、`label: 便利アプリ`、説明、`search_query`）。
2. `docs/categories/apps.md` を新規作成（既存カテゴリページと同じ形式。`permalink: /categories/apps/`、`sitemap: true`）。ヒーロー画像は無くても表示できる（`desk.md` は画像なし）。
3. `docs/assets/style.css` にカテゴリ色を追加（`--cat-apps` の変数定義と `.category-apps` のアクセント。既存6カテゴリ分が同様に定義されている）。無いままでも動作するが、色が付かない。
4. 数字が固定で書かれている箇所の文言更新:
   - `docs/_layouts/category.html` の「全N記事を6つのカテゴリーに分けています」
   - `docs/categories/index.html` の説明文（6カテゴリー名の列挙）
5. 新規記事の front matter に `category: apps` を付ける。
6. （任意・要承認）既存のアプリ中心記事4本の `category` を `apps` に変更する:
   `password-manager-checklist`、`cloud-storage-sharing-checklist`、`note-app-selection-checklist`、`screen-sharing-safety-checklist`
   ※ これらは公開済み記事の書き換えになるため、実施するかどうかは確認してから決める。大規模移行はしない。

カテゴリページは日本語のみ（既存方式どおり）。多言語版は後から必要になれば追加する。

## 代表記事の候補（新規・日本語、`category: apps`）

いずれも「実在しない機能・体験を書かない」「公開前に公式情報でライセンス・利用条件を確認する」ことが前提。以下は候補であり、内容の正確性は執筆時に確認する。

| # | 候補テーマ | 狙い | 内部リンク先（既存の有料側記事） |
|---|---|---|---|
| 1 | 自宅サーバーでJellyfinを始める前に確認すること | 自宅サーバー系の入口。無料で集客 | `home-nas-backup-checklist`、`nas-selection-checklist`（device）／`rental-server-contract-checklist`（business） |
| 2 | 無料で使えるタスク管理アプリの選び方 | 在宅ワークの効率化。既存カバレッジが薄い | `freelance-invoice-software-checklist`（business）など実務記事 |
| 3 | 無料の画面録画・画面共有ツールの選び方 | 動画・配信系と接続。既存の `screen-sharing-safety-checklist` とは「安全性確認」側で補完 | `voice-recorder-meeting-notes-checklist`（device）、learn系の講座記事 |
| 4 | 無料クラウドストレージの使い分けとバックアップ | 既存の共有チェックリストの前段として位置づけ、重複させない | `cloud-storage-sharing-checklist`（XServerドライブ） |
| 5 | Pi-holeで家庭のDNSを整える（慎重に） | 回線・通信テーマの入口 | `iteration-068-home-internet-line`、`vpn-for-remote-work-checklist`（network） |

見送り推奨:

- **NewPipe**: YouTube の利用規約との関係がグレーで、広告収益との競合も大きい。代表記事にはしない。
- **Pi-hole**: 広告ブロックは自サイトの広告表示と矛盾しやすい。「仕事用端末のトラッキング遮断と集中環境」という文脈に限定し、広告ブロックを売りにしない形にするなら可。判断はユーザー確認後。

## 内部リンクの付け方（提案）

- 新規の便利アプリ記事から、対応する有料側の既存記事へ1〜2本リンクする（上表のとおり）。無料アプリ記事で集客し、VPN・回線・クラウドストレージ・NAS・請求書ソフト・レンタルサーバーの比較／選び方記事へつなげる。
- 既存の有料側記事への逆リンク追加は、初回は行わない（公開済み記事の書き換えになるため）。必要になれば個別に確認して行う。
- カテゴリ入口（`/categories/apps/`）は、既存カテゴリと同様にトップとカテゴリ一覧から自動で参照される。
- 動画化する場合は、ショート1本「在宅ワークで使える無料アプリ」等から記事URLへUTM付きで誘導する想定。動画制作・投稿は別途承認後に行う。本提案では実施しない。

## リスクと注意

- **薄いカテゴリ問題**: 1〜2本で公開すると入口が弱く見える。5本前後の新規記事と（承認した場合）既存4本の移行で9本程度にしてから公開するのが目安。
- **分類のブレ**: 同じテーマが既存カテゴリにも残るため、上記の境界ルールを先に決める。
- **広告ブロック系の競合**: Pi-hole等はアフィリエイト収益と矛盾する可能性がある。扱いは慎重に（上記のとおり）。
- **ライセンス・利用条件**: 各アプリの公式情報を執筆前に確認する。実在しない機能や使っていない体験は書かない（editorial の除外事項どおり）。
- **7カテゴリ化の影響**: カテゴリ数はサイト全体で表示されるため、固定文言の更新漏れがないよう上記4の2か所を確認する。

## 決定してほしいこと（実施前確認）

1. カテゴリ `apps`（便利アプリ）の追加自体を行うか。
2. 既存のアプリ中心4本を `apps` へ移すか（移さない場合は新規5本のみで開始）。
3. Pi-holeを代表記事に含めるか／NewPipeを見送りでよいか。
4. 入口URL `/categories/apps/` と表示名「便利アプリ」でよいか。

上記が決まれば、最小変更（editorial.yml＋カテゴリページ＋CSS＋文言2か所）から実施し、ビルドと表示確認を行う。既存の未コミット作業には触れていない。

---

# 追記（2026-12-16）記事候補10本の検討

ユーザーから追加された記事候補10本を、既存記事（日本語）との重なり、内部リンク先の有無、グレーの有無で照合した結果。**本追記時点では記事は作っていない。** 次に作る場合の優先順位付けが目的。

## 照合結果まとめ

| # | 候補 | 判定 | 理由（既存記事との関係） |
|---|---|---|---|
| 1 | タスク管理アプリの選び方 | 作成済み | `task-management-app-checklist`（apps）を作成済み。Trello／Asana等の個別比較は既存記事の拡張候補であり、新規記事は不要 |
| 2 | 会議メモ・文字起こしアプリ（ScreenAppなど） | 条件付き可 | 既存のAI議事録・文字起こし系（`ai-transcription-tool-selection-checklist`、`ai-minutes-*` 系列、`minutes-checklist`）と近い。「録画→文字起こし→要約」を一気通貫で行うツール型として差別化し、相手の同意確認を書く場合のみ新規可 |
| 3 | 時間追跡アプリ（Clockifyなど） | 新規不要 | `time-tracking-checklist` と `freelance-time-tracking-checklist`（いずれも business）が既にある。新規を作らず、入口などからの内部リンクでつなぐ |
| 4 | 集中力を保つアプリ（Freedom、Forestなど） | 可 | 既存の集中系記事（`iteration-117-home-office-focus`、`focus-notifications`、`focus-bgm-white-noise`）は環境・習慣側。アプリ単体（アクセス制限・タイマー）の選び方として差別化できる。Freedom は有料のため「無料中心、条件は公式確認」と位置づける |
| 5 | チームチャット・コミュニケーションアプリ比較 | 新規不要に近い | `iteration-109-home-office-communication-tools`（目的別の選び方）が既にある。無料プラン中心の比較に絞る場合のみ差別化余地あり |
| 6 | Jellyfin（自宅サーバー） | 作成済み | `jellyfin-home-server-checklist`（apps）を作成済み |
| 7 | 画面録画・共有ツール | 作成済み | `screen-recording-free-tools-checklist`（apps）を作成済み |
| 8 | 無料クラウドストレージ | 作成済み | `free-cloud-storage-checklist`（apps）を作成済み |
| 9 | パスワード管理アプリの選び方 | 新規不要 | `password-manager-checklist`（device）と `password-manager-mfa-checklist`（network）が既にある。無料特化でも既存と重なりやすいため、新規は作らず内部リンクでつなぐ |
| 10 | デザイン・動画編集の無料アプリ（Canva、Vrew、CapCutなど） | 可 | 既存の動画編集系（`video-editing-software-selection-checklist` など learn 群）は270本規模で工程別チェックが中心。テンプレート／AI字幕などの軽量ツール紹介として差別化できる。機能・無料枠は執筆前に公式確認が必須 |

## 次に作る場合の優先順位（案）

1. **#10 デザイン・動画編集の無料アプリ** — 新規性が高く、learn／AIカテゴリへの導線と動画制作の相乗効果がある。グレーではない（広告ブロック系ではない）が、無料枠・AI機能の主張は公式ページで確認してから書く。
2. **#4 集中力を保つアプリ** — 既存の集中系記事群の下位として位置づけられる。内部リンク先は desk の集中力記事群。
3. **#2 会議メモ・文字起こしアプリ（ScreenApp型）** — 公式サイトを確認済み（2026-12-16時点で、無料プランは「45分以内の録画の文字起こし2件、アップロード3件、月10回のAIチャット」と公式FAQに記載。数字は執筆時に再確認する）。ただし既存の `ai-*` 議事録系と重なるため、「録画から要約まで一気通貫のツール」という軸と、会議参加者への同意確認の注意喚起を明確にする場合に限る。

## グレー判定メモ

- 10案すべて、広告ブロック系や規約上グレーなものは含まれていない。
- #2 は会議にボットを参加させる使い方があるため、「参加者の同意を先に取る」ことを記事内で確認項目にする（現状の `ai-minutes-safety-check` の考え方と整合させる）。
- #4 の Freedom は有料アプリのため、「無料中心」というカテゴリ方針との位置づけを執筆時に明記する。
- いずれも無料プランの制限・価格は変動するため、記事には確認日付きで公式ページの条件を参照する形にする（断定的な価格の固定表記はしない）。

## 内部リンク先の確認

各候補のリンク先はすべて既存記事が存在することを確認済み（代表例）:

- #1 → `freelance-invoice-software-checklist`（business）
- #2 → `screen-sharing-safety-checklist`（device）、`ai-transcription-tool-selection-checklist`（ai）
- #3 → `freelance-invoice-software-checklist`、`time-tracking-checklist`
- #4 → `iteration-117-home-office-focus`（desk）
- #5 → `iteration-109-home-office-communication-tools`（desk）、回線系は `iteration-068-home-internet-line`（network）
- #9 → `password-manager-mfa-checklist`（network）、`vpn-for-remote-work-checklist`（network）
- #10 → `video-editing-software-selection-checklist`（learn）、AIカテゴリ記事群

## 使い方

- 次の記事作成バッチは、上記優先順位の #10・#4・#2 からユーザーが選ぶ形がよい。#1・#6・#7・#8 は作成済み、#3・#5・#9 は既存記事があるため新規作成しない。

## 実施記録（2026-12-16 第2バッチ）

ユーザーの委任により、アフィリエイトへのつながりやすさ・検索需要・内部リンクの自然さで優先順位を付けて3本を作成した（日本語のみ、`category: apps`、ヒーロー画像 `post-2105.svg`〜`2107.svg`）。

| スラッグ | 元候補 | 導線（内部リンク） | 条件の扱い |
|---|---|---|---|
| `meeting-transcription-apps-checklist` | #2 | `ai-transcription-tool-selection-checklist`（Notta等AI文字起こし記事）、`screen-sharing-safety-checklist`、`voice-recorder-meeting-notes-checklist` | 会議ボット参加時の**参加者全員の同意確認**を専用セクションで明記。ScreenApp の無料枠は公式FAQの記載を2026-12-16確認日付きで引用し、変動前提で公式料金ページ確認を促す |
| `video-design-free-apps-checklist` | #10 | `video-editing-software-selection-checklist`（learn）、`iteration-074-video-edit-pc`（device） | CapCut／Vrew は公式サイトで確認できた範囲のみ記載。Canva は取得制限のため断定せず「条件は公式で確認」と明記 |
| `focus-apps-checklist` | #4 | `iteration-117-home-office-focus`、`focus-notifications`、`focus-bgm-white-noise`（いずれも desk） | Freedom は「すべて無料ではない」ことを明記（無料プランで使える範囲と有料Premiumの区別、価格は公式確認）。Forest も無料／Plus の区別を明記 |

検証: `check-posts.js` 合格（7,603投稿）、`check-translations.js` 合格（2,009グループ）、`check-hero-consistency.js` エラー0、`check-duplicates.js` 合格。

## 次の優先順位（第3バッチ候補）

1. **#1 の拡張** — 作成済みの `task-management-app-checklist` に Trello／Asana 等の比較軸を追加する。新規記事ではなく既存記事の書き換えになるため、実施する場合は確認してから行う。
2. **反応の良い型の横展開** — 「無料アプリの入口記事 → 既存の有料側記事への内部リンク」の型が機能すれば、メモ・ファイル整理系など同じ型で広げる。
3. **保留** — #3（時間追跡）、#5（チームチャット）、#9（パスワード管理）は既存記事と重なるため新規作成しない。必要なら入口記事からのリンクで代替する。
