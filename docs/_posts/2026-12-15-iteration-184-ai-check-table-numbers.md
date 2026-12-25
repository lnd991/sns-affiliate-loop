---
layout: post
title: "AIが作った表の数値を検算する手順 — 合計・件数・単位の確かめ方"
description: "AIが作った表の数値をそのまま使わず、元データとの突き合わせ、合計と内訳の一致、件数、単位と桁、別の方法での再計算の順に確認する手順を整理します。"
category: ai
translation_key: iteration-184-ai-check-table-numbers
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-51040.svg
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2F%E3%83%8E%E3%83%BC%E3%83%88%E3%83%91%E3%82%BD%E3%82%B3%E3%83%B3%2F&ut=eyJwYWdlIjoidXJsIiwidHlwZSI6InRleHQiLCJjb2wiOjF9"
affiliate_advertiser: "楽天市場"
---

AIが表の形で数字を出してくると、見た目が整っているぶん、ついそのまま使いたくなります。しかし生成AIは、合計が内訳と合わない、行が抜けている、円と千円を取り違えるといった間違いを、自然な文章と一緒に出すことがあります。数字は文章と違って「読んで違和感がない」だけでは正しさを確かめられません。ここでは、AIが作った表を仕事で使う前に、上から順に行う検算の手順を整理します。

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="AIの表の検算は、元データとの照合、合計と内訳、件数と単位、別の方法での再計算の順に行う">
<defs><marker id="arr184" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="165" height="60" rx="10" fill="#312e81"/>
<text x="92.5" y="82" text-anchor="middle" fill="#ffffff" font-size="15">1. 元データと照合</text>
<path d="M180 75H195" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr184)"/>
<rect x="200" y="45" width="165" height="60" rx="10" fill="#312e81"/>
<text x="282.5" y="82" text-anchor="middle" fill="#ffffff" font-size="15">2. 合計と内訳</text>
<path d="M370 75H385" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr184)"/>
<rect x="390" y="45" width="165" height="60" rx="10" fill="#312e81"/>
<text x="472.5" y="82" text-anchor="middle" fill="#ffffff" font-size="15">3. 件数・単位</text>
<path d="M560 75H575" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr184)"/>
<rect x="580" y="45" width="165" height="60" rx="10" fill="#312e81"/>
<text x="662.5" y="82" text-anchor="middle" fill="#ffffff" font-size="15">4. 別方法で再計算</text>
</svg>
<figcaption>確認は元データから始め、差の理由を説明できるまで表を使いません。</figcaption>
</figure>

## まず元データと行数を突き合わせる

検算の出発点は、AIの表ではなく元データです。AIに渡したCSVや請求明細の行数と、返ってきた表の行数を数えます。表計算ソフトなら最終行まで選択して件数を表示する、COUNTA関数で数える、といった方法で確認できます。行数が合わないときは、AIが重複をまとめたのか、条件で絞ったのか、単に行を落としたのかを、出力の説明から読み取ります。理由が説明できない差は、そのままにしないでください。

## 合計・内訳・件数の3点を確かめる

次に、次の3つを別々に計算します。

| 確認する数 | 見るポイント | よくある食い違い |
| --- | --- | --- |
| 合計 | 明細の合計と、AIが出した合計が一致するか | 端数の丸め、行の抜け |
| 内訳 | 区分ごとの合計を足すと全体の合計になるか | 区分の重複、未分類の行 |
| 件数 | 明細の件数と、集計後の件数が説明できるか | 空白行、重複の結合 |

合計は表計算のSUM関数で、元の列から直接計算し直します。AIが出した合計をAIに「確認して」と頼むと、同じ間違いを繰り返すことがあるため、計算は決定的な道具に任せます。表計算の基本は[表計算の基本チェックリスト](/sns-affiliate-loop/2026/12/12/spreadsheet-basics-checklist/)も参考になります。

## 単位と桁をそろえる

金額や割合は、単位の取り違えがいちばん紛らわしい間違いです。円と千円、%とポイント、人と件数を、表の見出しと1行ずつ照合します。割合の列は、合計が100%になるか、四捨五入で誤差が出る範囲かを見ます。日付は、年が抜けていないか、月と日が入れ替わっていないかも確認します。数式の読み方や範囲の指定は[AIで表計算の数式を作るチェックリスト](/sns-affiliate-loop/2026/12/13/ai-spreadsheet-formula-checklist/)も参考になります。

## 別の方法で再計算する

同じ数字を、別の手順でもう一度出します。たとえば並べ替えて上位と下位を見る、フィルタで条件に合う行だけを数える、元の明細から1件だけ手で追う、といった方法です。1件を手で追うと、AIが使った計算の前提が見えて、全体の誤りの傾向にも気づけます。極端に大きい値や小さい値は、外れ値か入力ミスかを元データで確かめます。AIに整理や分析を頼むときの全体の流れは[AIでデータ整理・分析を進めるチェックリスト](/sns-affiliate-loop/2026/12/13/ai-data-analysis-checklist/)にまとめています。

## 差分を説明できるまで使わない

2つの計算結果が食い違ったときは、差額そのものを記録します。差が丸めの範囲なのか、特定の行が原因なのかを、説明できるまで表を使いません。AIに理由を聞くのは有用ですが、最後は元データと計算で確かめます。検算に使った式、元データ、差の理由は、表と一緒に保存しておくと、あとから見直せます。

## まとめ

- AIの表は、元データとの行数・件数の一致から確認する
- 合計・内訳・件数を、表計算など決定的な方法で別々に計算する
- 円と千円、%とポイント、日付の桁と順序を照合する
- 並べ替えやフィルタなど別の手順でもう一度出し、差を説明できてから使う

## 参考資料

- NIST「AI Risk Management Framework」: [ページ](https://www.nist.gov/itl/ai-risk-management-framework) (確認日: 2026-12-15)
- 経済産業省「AI事業者ガイドライン検討会」: [ページ](https://www.meti.go.jp/shingikai/mono_info_service/ai_shakai_jisso/index.html) (確認日: 2026-12-15)
- Microsoft「SUM function」: [ページ](https://support.microsoft.com/en-us/office/sum-function-043e1c7d-7726-4e80-8f32-07b23e057f89) (確認日: 2026-12-15)
