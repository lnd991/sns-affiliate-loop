---
layout: post
title: "AIに表を作らせるときの確認 — 元データと合計を検算する"
description: "AIに表を作らせるときに、元データの固定、列と単位の指定、合計や比率の検算、出典の保存を確認する手順を整理します。"
category: ai
translation_key: ai-data-table-check
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52033.svg
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2F%E3%83%8E%E3%83%BC%E3%83%88%E3%83%91%E3%82%BD%E3%82%B3%E3%83%B3%2F&ut=eyJwYWdlIjoidXJsIiwidHlwZSI6InRleHQiLCJjb2wiOjF9"
affiliate_advertiser: "楽天市場"
---

表は見た目が整っているほど、数字の間違いに気づきにくくなります。AIに作らせる場合は、元データを先に固定し、列の意味と単位を決めてから、合計や比率を自分で検算します。表の数字は、生成結果ではなく元データから再計算したものだけを採用します。

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="表作りは元データの確認、列と単位の固定、合計の検算、出典を残す順に進める">
<defs><marker id="arr52033" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. 元データ確認</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr52033)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. 列・単位固定</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr52033)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. 合計を検算</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr52033)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. 出典を残す</text>
</svg>
<figcaption>表は元データに戻り、合計から検算します。</figcaption>
</figure>

## 元データと列の定義を先に渡す

依頼前に、元データの範囲、列の意味、単位、集計期間を固定します。「売上」と「利益」、「件数」と「比率」を同じ列に混ぜないよう、見出しに単位を入れます。欠けた値の扱い（0にする、空白にする、除外する）も先に決めます。定義が曖昧なまま作らせると、もっともらしい数値が補われます。

## 合計・比率・行数の検算

生成された表は、まず行数と列数が依頼どおりか数えます。次に、合計行は電卓や表計算で再計算し、比率は分母を確認します。端数処理で合計が合わない場合は、その注記を表の下に残します。Microsoft SupportのCopilot向け案内でも、機能の利用方法は公式サポートで確認できますが、数字の正しさは元データで担保します。

## 症状から直す

| 症状 | 疑うこと | 確認すること |
| --- | --- | --- |
| 合計が合わない | 端数や二重計上 | 元データから再集計 |
| 単位が混ざる | 円・％・件の取り違え | 見出しに単位を明記 |
| 行が増減する | 欠けや重複の補完 | 元データの行数と照合 |
| いつの数字か不明 | 期間の取り違え | 集計期間を表に注記 |

顧客名、単価、未公開の売上など機密情報は、外部サービスに貼る前に社内ルールを確認し、必要な集計だけを行います。OpenAIの利用規約でも、出力が正確でないことがあるため、事実の唯一の出典として頼らず、利用前に評価することが求められています。GoogleのGemini Apps Privacy Hubでも、機密情報を入力しないよう注意が示されています。

## まとめ

- 元データの範囲、列の定義、単位、期間を先に固定する
- 行数・列数・合計・比率を再計算して検算する
- 欠けた値の扱いと端数処理を表に注記する
- 機密データは貼る前にルールを確認し、出典を表に残す

文章の整え方は[AIライティングの推敲チェック](/sns-affiliate-loop/2026/12/13/ai-writing-revision-checklist/)、数字の扱いは[AIで経費を整理するときのチェック](/sns-affiliate-loop/2026/12/13/ai-expense-bookkeeping-checklist/)も参考にしてください。

あわせて読みたい: [AIでマニュアルを作成するときの確認 — 手順と責任者](/sns-affiliate-loop/2026/12/15/ai-manual-creation-check/), [AIに表からグラフを作らせる前の確認](/sns-affiliate-loop/2026/12/15/ai-chart-creation-check/)、[AIに調べものを頼む前に条件を揃える確認](/sns-affiliate-loop/2026/12/15/ai-research-brief-check/), [AIに作らせた練習問題の答えを確認するときの確認 — 範囲・条件・出典の順に照らす](/sns-affiliate-loop/2026/12/15/ai-practice-question-check/)

## 参考資料

- Microsoft Support「Get help with Copilot」: [ページ](https://support.microsoft.com/en-us/microsoft-copilot/) (確認日: 2026-12-15)
- Google Gemini Apps Help「Gemini Apps Privacy Hub」: [ページ](https://support.google.com/gemini/answer/13594961) (確認日: 2026-12-15)
- OpenAI「Privacy Policy」: [ページ](https://openai.com/policies/privacy-policy/) (確認日: 2026-12-15)
