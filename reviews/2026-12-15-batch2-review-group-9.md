# 独立レビュー: Group 9（20本）

- 実施日: 2026-12-15
- 対象: `REVIEW_GROUPS.md` の Group 9（20本）
- 設定確認: `docs/_data/editorial.yml`（category `business` / `ai` は設定済み。テーマ「在宅ワーク・副業のデスク環境と学び」の範囲「経費・請求・開業などの実務」「AIツールの選び方と在宅ワークでの使い方」に適合）
- 結果: **PASS 20 / FAIL 0**

記事本文は一切変更していません。

## 判定の方法

- front matter: 各記事の `layout / title / description / category / translation_key / date / image` を確認し、`translation_key` はファイル名の日付以降の slug と一致、`category` は `editorial.yml` に存在するキーか照合。
- 画像: `image:` のパスを `docs/assets/img` と突き合わせ、実在と非空を確認（post-52161.svg〜post-52180.svg の20件）。
- 参考資料: 各URLを webfetch で実際に開き、記事の主要な主張と一致するか確認。60本のユニークURLをすべて開いた。
- 内部リンク: `/sns-affiliate-loop/YYYY/MM/DD/slug/` を `docs/_posts/YYYY-MM-DD-slug.md` に対応させ、実在を確認（全65本が解決）。
- タイトル重複: `docs/_posts` 全体で照合。Group 9 の20タイトルはいずれも1回のみ（他の既存記事との重複なし）。
- 広告・PR: 参考資料以外の外部URL・アフィリエイトリンク・PR表記は20本ともなし（`/sns-affiliate-loop/` はサイト内パスなので除外）。商品リンクを含む記事がないため「広告を含みます」表記は不要。
- 事実の捏造: 価格・在庫・ランキング・保証・未確認の体験談・統計値の記述はなし。数値・制度の記述は出典と照合済み。
- 文字数: front matter・`<figure>` ブロック・URL・空白を除いた本文の日本語（CJK）文字数。`prompts/02-draft.md` の目安 1,000〜1,800字と比較（「おおむね」の目安のため、範囲内であることを確認する）。

## 記事ごとの判定

| # | 記事 | カテゴリ | 判定 | CJK文字数 | 内部リンク | 参考資料 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | receipt-digitization | business | PASS | 1,805 | 5/5 実在 | 4/4 開けた |
| 2 | contract-digitization | business | PASS | 1,612 | 3/3 実在 | 4/4 開けた |
| 3 | withholding-digitization | business | PASS | 1,480 | 3/3 実在 | 4/4 開けた |
| 4 | invoice-mistake | business | PASS | 1,601 | 5/5 実在 | 4/4 到達（うちPDF3件は下記） |
| 5 | estimate-mistake | business | PASS | 1,461 | 4/4 実在 | 3/3 開けた |
| 6 | receipt-mistake | business | PASS | 1,398 | 3/3 実在 | 3/3 開けた |
| 7 | contract-mistake | business | PASS | 1,674 | 3/3 実在 | 4/4 開けた |
| 8 | withholding-mistake | business | PASS | 1,435 | 3/3 実在 | 4/4 開けた |
| 9 | invoice-before-tax-advisor | business | PASS | 1,696 | 2/2 実在 | 4/4 開けた |
| 10 | receipt-before-tax-advisor | business | PASS | 1,394 | 3/3 実在 | 4/4 開けた |
| 11 | ai-chat-safety-check | ai | PASS | 1,250 | 3/3 実在 | 3/3 開けた |
| 12 | ai-image-safety-check | ai | PASS | 1,464 | 3/3 実在 | 4/4 開けた |
| 13 | ai-minutes-safety-check | ai | PASS | 1,588 | 3/3 実在 | 4/4 開けた |
| 14 | ai-translation-safety-check | ai | PASS | 1,531 | 3/3 実在 | 4/4 開けた |
| 15 | ai-coding-safety-check | ai | PASS | 1,562 | 3/3 実在 | 4/4 開けた |
| 16 | ai-chat-verify-output | ai | PASS | 1,582 | 3/3 実在 | 3/3 開けた |
| 17 | ai-image-verify-output | ai | PASS | 1,417 | 3/3 実在 | 4/4 開けた |
| 18 | ai-minutes-verify-output | ai | PASS | 1,693 | 3/3 実在 | 3/3 開けた |
| 19 | ai-translation-verify-output | ai | PASS | 1,686 | 3/3 実在 | 4/4 開けた |
| 20 | ai-coding-verify-output | ai | PASS | 1,373 | 3/3 実在 | 3/3 開けた |

補足: receipt-digitization は 1,805字で上限1,800をわずかに超えますが、実測5字程度の差で「おおむね」の目安内と判断しました。他19本は範囲内です。

## 参考資料の主な照合結果

- e-Gov法令データ（電子署名法 412AC0000000102 / 電子帳簿保存法 410AC0000000025）: contract-digitization の条文引用（電子署名法2条・3条、電子帳簿保存法2条・4条3項・7条）は条文本文と一致。
- 国税庁ページ群（6625 / 2080 / 2506 / 2675 / 2671 / 2026 / 2792 / 7100 / 02.htm / スキャナ保存 / 電子取引 / 年末調整 / 法定調書 / みなし提出 / インボイス特設 / 公表サイト）: 記事中の数値・制度の記述はページ内容と一致（例: 6,000枚程度・20MB以下、スマホからの法定調書作成不可、令和9年1月1日からの給与支払報告書によるみなし提出、誤納額還付請求の5年時効、過少申告加算税5%/10%・15%、請求書は5年・法定帳簿7年・消費税の適格請求書等は7年保存、簡易インボイスの宛名省略と税率/税額の一方記載）。
- 個人情報保護委員会（通則編ガイドライン / 生成AI注意喚起）、OWASP（LLM01/LLM05/LLM09/Top10）、IPA「AI利用者のためのセキュリティ豆知識」、OpenAI（利用ポリシー / 企業プライバシー / ハルシネーション解説 / 画像生成 / 音声認識）、Google（生成AI禁止用途 / Imagenプロンプトガイド / Translateヘルプ / Meetヘルプ）、DeepL（プライバシーポリシー / Customize）、文化庁、C2PA、SynthID、MQM（Type/比較）、JTF、GitHub Copilot関連: いずれも記事の主張はページ内容と一致。
- 問い合わせ先系（法テラス、国民生活センター、中小企業庁、税理士会連合会、フリーランス・トラブル110番）: どれも開け、記事の説明（運営主体・提供サービス）と一致。

## 例外・限界

- invoice-mistake の参考資料のうち国税庁インボイスQ&Aの PDF（問32 / 問33 / 問92）は、webfetch が PDF 非対応のため本文テキストを直接確認できませんでした。ただし3件とも実際にダウンロードでき（正常なPDF）、問番号と題名は国税庁のQ&A目次ページで「問32 交付した適格請求書に誤りがあった場合の対応」「問33 修正した適格請求書の交付方法」「問92 交付を受けた適格請求書に誤りがあった場合の対応」として実在を確認し、記事の記述（2つの交付方法、受け取った側の仕入明細書による対応）とも整合します。
- NTAの一部ページは旧エンコーディングのため表示が文字化けしましたが、URL自体は有効で、ページの同定と内容の要点は確認できました。

## Review

- 判定: **PASS**
- 理由: Group 9 の20本は front matter・画像・内部リンク・タイトル・文字数・PR表記のいずれも問題なく、参考資料は実際に開いて記事の主張と一致することを確認した。捏造された価格・在庫・ランキング・保証・体験談・統計値はない。
- 修正案: なし
