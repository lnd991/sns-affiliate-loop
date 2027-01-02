---
layout: post
title: "無料枠は3つで決まる：AI翻訳の文字数・機能・データの扱い"
description: "DeepL無料版・Google Cloud Translation・Azure Translatorの公式情報をもとに、無料枠の文字数、使える機能、数え方の違い、自分の用途に足りるかの見積もり方、貼る前のデータ確認を整理します。"
category: ai
translation_key: ai-translation-free-tier
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52194.svg
affiliate: true
affiliate_link: "https://px.a8.net/svt/ejp?a8mat=4BIO5B+B1PKVM+1JUK+1HL85U"
affiliate_advertiser: "Value AI Writer"
---

AI翻訳の「無料で使える」という言葉は、サービスによって中身がまったく違います。画面から使う翻訳ツールは月の文字数と機能で区切られ、APIは月の無料分や1時間あたりの上限で区切られています。数字だけの比較では、機能や上限の違いを見落とします。ここでは、各社の公式ページで確認できた範囲から、無料枠の読み方と足りるかを確かめる手順を整理します。

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="無料枠は、文字数、使える機能、データの扱い、用途で足りるかの順に確認する">
<defs><marker id="arrow-ai-translation-free-tier" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. 文字数</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arrow-ai-translation-free-tier)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. 使える機能</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arrow-ai-translation-free-tier)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="14">3. データの扱い</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arrow-ai-translation-free-tier)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="14">4. 用途で判断</text>
</svg>
<figcaption>文字数の大小だけで決めず、機能とデータの扱いまで順に確認します。</figcaption>
</figure>

## 無料枠は「文字数・機能・データの扱い」の3つで決まる

無料枠は、文字数・機能・データの扱いの3つに分けて見ます。文字数は月あたりか1時間あたりかで、長時間使うときの挙動が変わります。テキスト翻訳ができても、ファイル翻訳、用語集、レイアウト保持は別の枠のことがあります。無料版では入力内容の扱いが有料版と異なる場合があるため、データの扱いは文字数より先に確認します。

## ツール型の無料枠: DeepL無料版

DeepLの料金ページでは、無料版はテキスト翻訳が月5万文字、ファイル翻訳が月1回で1ファイル5MBまで、用語集が1つ（言語ペアごとに5項目）、保存訳が1件とされています。文章を画面で訳すには十分ですが、PDFやWordを毎日訳す使い方には向きません。ファイル翻訳の回数が、無料版で足りるかの境目になります。

## API型の無料枠: Google Cloud Translation と Azure Translator

APIにも無料分があります。Google Cloud Translationの料金ページでは、Basic・Advancedとも最初の月50万文字までが無料で、毎月10ドル分のクレジットとして適用されます。クレジットはBasicとAdvancedの合算で、繰り越しはなく、整形済み文書の翻訳には適用されません。Azure Translatorの料金ページでは、無料のF0層で月200万文字まで（標準翻訳とカスタム翻訳の学習の組み合わせ）が無料とされています。ただしMicrosoft Learnの制限ページでは、F0は1時間あたり200万文字、1リクエストあたり全ターゲット言語を合わせて5万文字と記載されています。APIは無料枠を超えると課金されるため、カードの登録状況と支出の上限設定を先に確認します。

## 同じ文書でも文字数の数え方は違う

文字数の数え方もサービスごとに違います。Googleは空白も含めて1文字（コードポイント）単位で数え、リクエストに含めた未翻訳の文字も対象です。Azureはターゲット言語ごとに数え、たとえば3,000文字を3言語に訳すと9,000文字分として扱われます。DeepLは月の合計文字数で区切ります。同じ資料でも、訳す言語の数や空白の有無で消費が変わるため、単純に比較できません。

## 自分の用途で足りるかを見積もる

まず、よく訳す資料の文字数をワープロの文字数表示で数え、1回あたりの文字数に月の回数をかけます。1万字の資料を月5回なら合計5万文字で、DeepL無料版の月枠と同じ規模です。ファイル翻訳は文字数とは別に回数の枠も消費します。上限に近づいたら、依頼を短く分ける、訳す言語を絞る、別のサービスを併用する、の順で対処します。何をどの道具に任せるかは[AI翻訳の使い分け](/sns-affiliate-loop/2026/12/15/ai-translation-when-to-use/)に、AIチャット側の無料枠との違いは[AIチャットの無料枠を把握する](/sns-affiliate-loop/2026/12/15/ai-image-free-tier/)にまとめています。

## 無料枠を使う前に確認するデータの扱い

入力した原文の扱いは、無料版と有料版で同じとは限りません。DeepLの比較表では、無料版には「学習に使わない」の項目が付かず、有料プランには付いています。顧客名、契約前の資料、人事情報などは、貼る前に社内ルールとプライバシーポリシーを確認し、必要なら固有名詞を置き換えます。訳文の確認手順は[AI翻訳文の確認手順](/sns-affiliate-loop/2026/12/15/ai-translation-when-to-use/)にまとめています。

## まとめ

- 無料枠は文字数・機能・データの扱いをセットで見る
- DeepL無料版は月5万文字・ファイル月1回、APIはGoogleが月50万文字、AzureのF0が月200万文字
- 文字数の数え方はサービスごとに違い、訳す言語の数や空白で消費が変わる
- 自分の資料の文字数と月の回数から見積もり、上限が近ければ分割・併用で対処する
- 機密文書は無料版に貼る前に、学習利用の設定と規約を確認する

## あわせて読みたい

- [AI画像生成の無料枠を把握する — 機能・回数・条件の3層で読む](/sns-affiliate-loop/2026/12/15/ai-image-free-tier/)
- [回数と機能、AIコーディングの無料枠はどこまで足りる？](/sns-affiliate-loop/2026/12/15/ai-coding-free-tier/)
- [AI翻訳の精度を落とさない、原文・用語・記号の整え方](/sns-affiliate-loop/2026/12/15/ai-translation-data-prep/)

## 参考資料

- DeepL「Pricing」: [ページ](https://www.deepl.com/en/pro) (確認日: 2026-12-15)
- Google Cloud「Cloud Translation pricing」: [ページ](https://cloud.google.com/translate/pricing) (確認日: 2026-12-15)
- Microsoft Learn「Service limits - Translator」: [ページ](https://learn.microsoft.com/en-us/azure/ai-services/translator/service-limits) (確認日: 2026-12-15)
- Microsoft Azure「Azure Translator in Foundry Tools pricing」: [ページ](https://azure.microsoft.com/en-us/pricing/details/cognitive-services/translator/) (確認日: 2026-12-15)
