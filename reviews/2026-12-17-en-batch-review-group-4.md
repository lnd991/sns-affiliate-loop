# Group 4 英語版 独立レビュー（2026-12-17）

- 対象: `R:\Temp\opencode\en_group_4.md` に列挙された15本（`docs/_posts/2026-12-15-<slug>-en.md`）と日本語原文（`docs/_posts/2026-12-15-<slug>.md`）
- 確認方法（ローカル機械確認＋目視照合）:
  - front matter のキー・値（category / date / image / translation_key / lang / permalink、affiliate 系・utm_campaign・sns_links の有無）
  - 見出し・表の行・リスト・図（`<svg>` マークアップを属性/座標/id のまま比較し、`aria-label`・`<text>`・`<figcaption>` のみ英訳されているか）、段落構成
  - 内部リンクを原文から抽出し、パケットの KEEP / DROP と照合
  - 参考資料セクションの URL 完全一致と各行の確認日
  - 本文の数値・固有名詞を原文と照合（数字が英単語表記になった箇所は意味一致を確認）
  - 残存日本語（CJK 文字）の有無

## 判定一覧

| # | 記事 | 判定 |
| --- | --- | --- |
| 1 | 2026-12-15-ebook-record-en.md | **PASS** |
| 2 | 2026-12-15-english-keep-going-en.md | **FAIL** |
| 3 | 2026-12-15-english-record-en.md | **PASS** |
| 4 | 2026-12-15-english-restart-en.md | **FAIL** |
| 5 | 2026-12-15-english-review-en.md | **FAIL** |
| 6 | 2026-12-15-estimate-mistake-en.md | **PASS** |
| 7 | 2026-12-15-evening-room-lighting-en.md | **PASS** |
| 8 | 2026-12-15-exam-restart-en.md | **PASS** |
| 9 | 2026-12-15-external-hdd-cleaning-en.md | **PASS** |
| 10 | 2026-12-15-fiber-line-moving-en.md | **PASS** |
| 11 | 2026-12-15-headset-before-reset-en.md | **PASS** |
| 12 | 2026-12-15-headset-connection-drops-en.md | **PASS** |
| 13 | 2026-12-15-headset-not-detected-en.md | **PASS** |
| 14 | 2026-12-15-headset-one-ear-en.md | **PASS** |
| 15 | 2026-12-15-internet-contract-renewal-check-en.md | **PASS** |

## 記事ごとの確認内容

1. **ebook-record-en.md: PASS** — front matter（learn / 同一 image / translation_key=ebook-record / lang: en / permalink `/en/2026/12/15/ebook-record/`、affiliate 系なし）。見出し8・表6行・リスト10・図1・キャプション1が原文と同数。SVG は id `arr-ebook-record`・座標・属性が同一で、aria-label・`<text>` 4件・figcaption が英訳済み。内部リンク: reading-record と ebook-learning-habit を KEEP（指定URL）、ai-reading-notes-checklist はプレーンテキスト。参考資料3件は URL 完全一致・確認日一致。2桁以上の数値はすべて一致（「1冊1行」「5項目」等の1桁の個数が英単語表記になった箇所は意味一致を確認）。日本語残存なし。
2. **english-keep-going-en.md: FAIL** — front matter・本文構成（見出し7・リスト8・図1）・SVG・参考資料（3件、URL/確認日一致）は問題なし。ただし **内部リンクの KEEP 2件がリンクになっていない**: パケット指定の `/sns-affiliate-loop/en/2026/12/15/learn-study-time-recording/`（本文中 "the notes on recording study time" がプレーン）と `/sns-affiliate-loop/en/2026/12/15/english-restart/`（"restarting English study after a setback" がプレーン）。DROP 指定の english-listening-habit-checklist はプレーンで正しい。 → **再レビュー: PASS**（KEEP 2件が指定URL `/sns-affiliate-loop/en/2026/12/15/learn-study-time-recording/` と `/sns-affiliate-loop/en/2026/12/15/english-restart/` でリンク化され、内部リンクは計2件のみ。余計なリンクなし。見出し7・リスト8も不変。日本語残存なし）
3. **english-record-en.md: PASS** — front matter（learn / translation_key / permalink 一致）。見出し8・表7行・リスト8・図1。SVG は id `arrEnglishRecord` 含め属性同一、テキスト英訳。内部リンク: english-restart・english-keep-going・online-course-record を KEEP、online-learning-note-taking-checklist と video-editing-record はプレーン。参考資料4件 URL/確認日一致。数値: 34 scales、「8割→80%」（"caught 80%" として訳出）を確認。
4. **english-restart-en.md: FAIL** — front matter・構成（見出し8・表7行・リスト9・図1）・SVG・参考資料（4件、URL/確認日一致）は問題なし。ただし **内部リンクの KEEP 2件がリンクになっていない**: `/sns-affiliate-loop/en/2026/12/11/english-app-practice-habit/`（"speaking practice with an English conversation app" がプレーン）と `/sns-affiliate-loop/en/2026/12/15/online-course-restart/`（"restarting after an online course setback" がプレーン）。DROP の english-listening-habit-checklist はプレーンで正しい。reading-restart は KEEP 済み。 → **再レビュー: PASS**（KEEP 3件が指定URL `/sns-affiliate-loop/en/2026/12/11/english-app-practice-habit/`・`/sns-affiliate-loop/en/2026/12/15/online-course-restart/`・`/sns-affiliate-loop/en/2026/12/15/reading-restart/` でリンク化され、内部リンクは計3件のみ。余計なリンクなし。見出し8・表7行・リスト9も不変。日本語残存なし）
5. **english-review-en.md: FAIL** — front matter・構成（見出し7・表5行・リスト13・図1）・SVG・参考資料（3件、URL/確認日一致）は問題なし。ただし **内部リンクの KEEP 1件がリンクになっていない**: `/sns-affiliate-loop/en/2026/12/15/learn-study-time-recording/`（"see also the notes on recording study time" がプレーン）。english-keep-going・english-record は KEEP 済み、english-materials・exam-review はプレーン（DROP どおり）。 → **再レビュー: PASS**（KEEP 3件が指定URL `/sns-affiliate-loop/en/2026/12/15/learn-study-time-recording/`・`/sns-affiliate-loop/en/2026/12/15/english-keep-going/`・`/sns-affiliate-loop/en/2026/12/15/english-record/` でリンク化され、内部リンクは計3件のみ。余計なリンクなし。見出し7・表5行・リスト13も不変。日本語残存なし）
6. **estimate-mistake-en.md: PASS** — front matter（business）。見出し7・表7行・リスト12・図1。SVG id `arr-estimate-mistake` 同一。内部リンク: iteration-175-business-reissue-invoice・receipt-mistake を KEEP、estimate-document-check・estimate-revision-checklist はプレーン。参考資料3件一致。No.123/No.124、10個→12個、Rev.2 など数値・固有名詞一致。日本語残存なし。
7. **evening-room-lighting-en.md: PASS** — front matter（desk）。見出し7・表6行・リスト6・図1。SVG id `arr52019` 同一。内部リンク2件とも KEEP。参考資料2件一致（PDF/ページ表記も一致）。数値一致。
8. **exam-restart-en.md: PASS** — front matter（learn）。見出し7・表6行・リスト8・図1。SVG id `arr-exam-restart` 同一（「週2回20分」→ "2x20 min a week"）。内部リンク: learn-study-note-method・online-course-restart を KEEP、learn-certificate-retake-plan はプレーン。参考資料3件一致。週2〜3回・20〜30分等の数値一致。
9. **external-hdd-cleaning-en.md: PASS** — front matter（device）。見出し8・表6行・リスト8・図1。SVG 同一。内部リンク: under-desk-cleaning・iteration-100-home-office-pc-maintenance・iteration-081-home-office-backup を KEEP、mouse-cleaning はプレーン。参考資料2件一致。本文の注意（乾拭き・中性洗剤・避ける薬剤）も原文どおり。
10. **fiber-line-moving-en.md: PASS** — front matter（network）。見出し7・表5行・リスト10・図1。SVG 同一。内部リンク3件とも KEEP。参考資料2件一致。22,000円/11,660円/3,300円/11,000円、2026年11月・2026年9月29日・2027年4月1日などの数値・日付一致（「11月」は November と表記）。
11. **headset-before-reset-en.md: PASS** — front matter（device）。見出し8・表6行・リスト8・図1。SVG 同一。内部リンク3件とも KEEP。参考資料4件一致。15秒・USB 3.0 等の数値一致。
12. **headset-connection-drops-en.md: PASS** — front matter（device）。見出し8・表5行・リスト10・番号付きリスト5・図1。SVG 同一。内部リンク: headset-not-detected・bluetooth-audio-delay・iteration-098-home-office-headset を KEEP、microphone/mouse/keyboard-connection-drops はプレーン。参考資料3件一致。
13. **headset-not-detected-en.md: PASS** — front matter（device）。見出し7・表7行・リスト8・図1。SVG id `arrHeadsetNotDetected` 同一。内部リンク3件とも KEEP。参考資料4件一致。USB-C アナログ/デジタルの注意も原文どおり。
14. **headset-one-ear-en.md: PASS** — front matter（device）。見出し7・表6行・リスト6・図1。SVG id `arr52003` 同一。内部リンク2件とも KEEP。参考資料2件一致。
15. **internet-contract-renewal-check-en.md: PASS** — front matter（network）。見出し7・表6行・リスト6・図1。SVG id `arr55012` 同一。内部リンク3件とも KEEP（本文2件＋あわせて読みたい1件）。参考資料2件一致。「具体的な日数・金額は扱わない」という注意書きも保持。

## 共通の確認結果

- **front matter**: 15本すべて title/description は原文の意味を英訳し、category・date・image・translation_key は原文と同一。`lang: en` と `permalink: /en/2026/12/15/<slug>/` あり。affiliate 系・utm_campaign・sns_links は15本すべてなし（原文の affiliate / affiliate_link / affiliate_advertiser は除去済み）。
- **本文**: 15本すべてで見出し・表の行数・リスト項目数・図・figcaption の数が原文と一致し、段落の欠落は認められない。数値・固有名詞も一致（英文で数字を単語表記にした箇所は意味が同じことを個別に確認）。
- **図（インラインSVG）**: 15本すべてで `<svg>` のマークアップ・id・属性・座標が原文と同一で、`aria-label`・全 `<text>`・`<figcaption>` が英訳されている。
- **参考資料**: 15本すべて見出しが `## References`。URL は原文と完全一致（計41件）し、各行に `(checked: 原文の確認日)` がある。
- **内部リンク**: 12本はパケットどおり。3本（english-keep-going / english-restart / english-review）で KEEP 指定の計5リンクがプレーンテキストになっている。日本語URLへのリンクは15本ともなし。
- **日本語の残存**: 15本とも CJK 文字はなし（固有名詞の残置もなし）。
- **補足（FAIL とはしない）**: 全15本に原文にない一文 "This English edition does not carry the Japanese edition's affiliate link." がある。アフィリエイトリンク除去に伴う版の注記で、リポジトリ内の他の英語版149本にも共通して入っている慣例どおりの文言であり、内容面の主張の追加ではないと判断した。なお原文の「この記事にはアフィリエイト広告を含みます。」は、広告リンクを外した英語版では削除されている（整合的）。

**総合判定: 12/15 PASS、3/15 FAIL**

FAIL 一覧:

- `2026-12-15-english-keep-going-en.md` — KEEP 対象2リンクがリンクになっていない（learn-study-time-recording、english-restart）
- `2026-12-15-english-restart-en.md` — KEEP 対象2リンクがリンクになっていない（english-app-practice-habit、online-course-restart）
- `2026-12-15-english-review-en.md` — KEEP 対象1リンクがリンクになっていない（learn-study-time-recording）
