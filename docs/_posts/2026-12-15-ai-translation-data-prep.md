---
layout: post
title: "AI翻訳の精度を落とさない、原文・用語・記号の整え方"
description: "AI翻訳に原文を渡す前に、目的を決め、不要な要素を除き、文を短く分け、用語集と差し込み記号を守る整理手順をまとめます。"
category: ai
translation_key: ai-translation-data-prep
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52189.svg
affiliate: true
affiliate_link: "https://px.a8.net/svt/ejp?a8mat=4BIO5B+B1PKVM+1JUK+1HL85U"
affiliate_advertiser: "Value AI Writer"
---

AI翻訳の結果が不自然になるとき、原因は訳文側だけでなく、渡した原文にあることが少なくありません。原文を短く整え、用語を決め、記号の位置を守るだけでも、訳文の確認は楽になります。AI翻訳に渡す前の整理手順をまとめます。

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="AI翻訳に渡すデータは、目的、原文、用語、記号の順に整える">
<defs><marker id="arrow-ai-translation-data-prep" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. 目的</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arrow-ai-translation-data-prep)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. 原文</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arrow-ai-translation-data-prep)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. 用語</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arrow-ai-translation-data-prep)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. 記号</text>
</svg>
<figcaption>原文をそのまま渡さず、目的・原文・用語・記号の順に整えます。</figcaption>
</figure>

## 目的と読み手を先に決める

「何のために訳すのか」を1文で書きます。資料を読むだけなら大意で十分ですが、顧客に送るメールや公開する案内文は、そのまま使える正確さが必要です。社内向けと顧客向けでは、説明の補い方が違います。文体、日付や通貨の書き方、訳すか迷う商品名も、この段階で決めると修正が減ります。用途ごとの道具の選び方は[AI翻訳の使い分け](/sns-affiliate-loop/2026/12/15/ai-translation-when-to-use/)で整理しています。

## 原文から訳さなくてよいものを外す

PDFやWebページからコピーした原文には、ページ番号、ヘッダー、目次、広告、脚注の残骸、OCRの誤認識など、訳す必要のない要素が混ざります。これを残すと短い断片が大量に訳され、本文のつながりが分かりにくくなります。本文だけを抜き出し、段落途中の改行はつなげ、1行に詰まった複数段落は分けます。表はセルごとに確認し、結合セルや空欄は印を付けます。図のキャプションや表の見出しは本文と分けて扱います。

## 1文を短く、1段落を1トピックに分ける

AI翻訳は、1文が長く、主語が省略され、指示語が多いほど読み違えやすくなります。1文に2つ以上の話題が入るなら、意味の切れ目で分けます。「〜しない」という条件や「Aの場合はB」の対応関係は、分けたあともつながるようにします。「これ」「それ」「同社」は具体的な名前に置き換えます。1段落には1トピックだけを置き、手順は箇条書きにします。見出しは本文と混ぜず、独立した短い文にすると、訳文でも構造が保たれます。

## 用語集と表記ルールを先に作る

固有名詞や業務用語は訳す前に決めます。Cloud Translation の用語集は、分野特有の用語を一貫して訳す辞書で、1語または5語未満の短い表現に向きます。ファイルは TSV・CSV・TMX が使え、TSV/CSV は見出し行なしで、言語は登録時に指定します。既定では大文字と小文字を区別します。DeepL の用語集も TSV/CSV の対訳を登録でき、大きさや1項目の長さに上限があります。Azure Translator の文書翻訳も CSV・XLIFF・TSV の用語集に対応しています。商品名、会社名、役職、訳さない略語を入れ、敬称や日付の形式、単位の表記も別表にまとめます。

## 差し込み記号と書式を壊さない

書式や記号は、訳文で消えたり動いたりしやすい部分です。HTMLのタグ、Markdownの記号、差し込み変数（{name} など）、URL、メールアドレス、コード、ファイル名は訳す対象ではありません。含まれる場合は、一意な仮トークンに置き換えて翻訳し、訳後に元へ戻すと確実です。仮トークンは本文に現れない文字列にし、対応表を残します。表は列の順序を揃え、改行コードと文字コード（UTF-8）も確認します。

## 送信前のチェックリスト

送信前は、次の項目を上から確認します。

| 確認する場所 | よくある崩れ | 渡す前の対処 |
| --- | --- | --- |
| 氏名・連絡先・顧客名 | 個人情報や機密が原文に残る | 置換・削除し、サービス側の取扱いを確認する |
| 見出し・改行 | 段落が途中で切れる | 段落単位に戻し、見出しを分ける |
| 用語 | 同じ語が別の訳になる | 用語集に入れ、訳す・訳さないを決める |
| 記号・変数 | タグや { } が消える | 一意な仮トークンに置換し、訳後に戻す |
| 数字・日付・単位 | 桁区切りや形式が変わる | 形式を決め、訳後に原文と照合する |

個人情報保護委員会は、生成AIサービスの利用に関する注意喚起を公表しています。氏名や連絡先などを含む原文は、送る前にサービス側の取扱いを確認し、必要なら除くか置き換えます。ファイル名、作成者、変更履歴、非表示の行や列も確認してください。

## まとめ

- 目的と読み手を決め、訳す範囲を絞る
- 訳さなくてよい要素を外し、1文を短く、1段落を1トピックにする
- 用語集と表記ルールを先に作り、差し込み記号は仮トークンで守る
- 送信前に個人情報を確認し、訳後は原文と並べて確認する

AIに渡す前の一般的なデータ整理は[AIチャットに渡すデータの整理](/sns-affiliate-loop/2026/12/15/ai-chat-data-prep/)、訳文の確認は[AI翻訳文の確認手順](/sns-affiliate-loop/2026/12/15/ai-translation-review-check/)を参照してください。

## あわせて読みたい

- [音声・資料・参加者名、AI議事録に渡すデータを先にそろえる](/sns-affiliate-loop/2026/12/15/ai-minutes-data-prep/)
- [素材・形式・権利の順に整える、AI画像生成へのデータ準備](/sns-affiliate-loop/2026/12/15/ai-image-data-prep/)
- [秘密情報は先に外す：AIコーディングへ渡すデータの整理](/sns-affiliate-loop/2026/12/15/ai-coding-data-prep/)

## 参考資料

- 個人情報保護委員会「生成AIサービスの利用に関する注意喚起等について」: [ページ](https://www.ppc.go.jp/news/careful_information/230602_AI_utilize_alert) (確認日: 2026-12-15)
- Google Cloud「Creating and using glossaries (Advanced)」: [ページ](https://cloud.google.com/translate/docs/advanced/glossary) (確認日: 2026-12-15)
- Microsoft Learn「What is Azure Translator document translation?」: [ページ](https://learn.microsoft.com/en-us/azure/ai-services/translator/document-translation/overview) (確認日: 2026-12-15)
- DeepL「Create a glossary」: [ページ](https://developers.deepl.com/docs/api-reference/glossaries) (確認日: 2026-12-15)
