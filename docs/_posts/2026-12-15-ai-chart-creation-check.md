---
layout: post
title: "AIに表からグラフを作らせる前の確認"
description: "AIに表からグラフを作らせる前に、元の表の範囲と列、グラフの種類、軸の意味、数値の照合方法を確認し、生成後に元のデータと突き合わせる手順を整理します。"
category: ai
translation_key: ai-chart-creation-check
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-54041.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=%E3%83%8E%E3%83%BC%E3%83%88%E3%83%91%E3%82%BD%E3%82%B3%E3%83%B3&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

AIに表からグラフを作らせるときは、作らせる前に元の表の範囲と意味をそろえておかないと、数字やラベルの間違いに気づきにくくなります。グラフの種類には向き不向きがあり、Google Sheetsのヘルプでも、傾向を見るなら折れ線図、比較するなら棒グラフなど、種類ごとに用途が示されています。表の確認→条件の指定→生成→照合の順で進めます。

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="AIに表からグラフを作らせる確認は表の範囲、列の意味、グラフの種類、数値の照合の順に行う">
<defs><marker id="arr54041" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. 表の範囲</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr54041)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. 列の意味</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr54041)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. グラフの種類</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr54041)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. 数値の照合</text>
</svg>
<figcaption>表の範囲→列の意味→種類→照合の順に確認すると、数字の取り違えに気づきやすくなります。</figcaption>
</figure>

## 表の範囲と見出しを確認する

最初に、グラフに使う範囲を決めます。見出し行を含めるか、合計行を除くか、単位が混ざっていないかをそろえます。Google Sheetsのヘルプでは、グラフに含めるセルを選んでから挿入する手順が示されています。AIに渡す表も、同じ考え方で範囲を明確にします。

数値の列に文字や空白が混ざっていると、グラフ化のときに誤解が生じやすいため、渡す前に整えます。

## 列の意味と軸を伝える

次に、各列が何を表すかを伝えます。横軸が時間かカテゴリか、縦軸の単位は何か、凡例はどの列か、を指示に含めます。Google Sheetsのヘルプでも、折れ線図は時間の傾向、棒グラフはカテゴリの比較、円グラフは割合に向くと説明されています。伝えたい結論に合う種類を選ぶことが大切です。

## 生成後に数字とラベルを照合する

生成されたら、軸のタイトル、目盛り、凡例、数値を元の表と1つずつ突き合わせます。特に、最大値と最小値、合計、対象期間のラベルが合っているかを確認します。NISTのAIリスクマネジメントの考え方でも、結果を評価し確認するプロセスが重視されています。AIの出力は下書きとして扱い、出典の表と照合してから使います。

## よくある間違いと直し方

| 生成結果の様子 | 疑う場所 | 直し方 |
| --- | --- | --- |
| 軸の単位が抜けている | 指示不足 | 軸の意味と単位を追記する |
| 合計行までグラフに入っている | 範囲の指定不足 | 使う行を明確にする |
| 凡例の名前が元の列名と違う | ラベルの取り違え | 列名をそのまま使うよう指示する |
| 傾向なのに棒グラフになっている | 種類の不一致 | 用途に合う種類を指定する |

数値が1つでも合わない場合は、グラフ全体を作り直すより、元の表との差異を指摘して修正させる方が確実です。

## まとめ

- グラフに使う範囲と見出し、単位を先にそろえる
- 軸の意味と伝えたい結論に合うグラフの種類を指示に入れる
- 生成後は軸・凡例・数値を元の表と突き合わせる
- 数字が合わないときは差異を指摘して修正させる

表の整え方は[AIに表の整備を頼むときの確認](/sns-affiliate-loop/2026/12/15/ai-data-cleaning-check/)、出典の確認は[AIの出典を確認する習慣](/sns-affiliate-loop/2026/12/15/ai-source-verification-habit/)も参考にしてください。

この記事にはアフィリエイト広告を含みます。

## 参考資料

- Google Docs Editors ヘルプ「Types of charts & graphs in Google Sheets」: [ページ](https://support.google.com/docs/answer/190718) (確認日: 2026-12-15)
- Google Docs Editors ヘルプ「Add & edit a chart or graph」: [ページ](https://support.google.com/docs/answer/63824) (確認日: 2026-12-15)
- NIST「AI Risk Management Framework」: [ページ](https://www.nist.gov/itl/ai-risk-management-framework) (確認日: 2026-12-15)
