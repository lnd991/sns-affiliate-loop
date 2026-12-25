---
layout: post
title: "AI要約の出力を検証する手順 — 足された内容・すり替え・落ちた内容を原文と照合する"
description: "AIの要約をそのまま使わず、主張ごとの原文照合、足された内容やすり替えの確認、落ちた重要事項の確認、自動チェックの限界、合格基準と記録の残し方を整理します。"
category: ai
translation_key: ai-summary-verify-output
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52250.svg
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2F%E3%83%8E%E3%83%BC%E3%83%88%E3%83%91%E3%82%BD%E3%82%B3%E3%83%B3%2F&ut=eyJwYWdlIjoidXJsIiwidHlwZSI6InRleHQiLCJjb2wiOjF9"
affiliate_advertiser: "楽天市場"
---

AIの要約は流暢で読みやすいため、原文より先に読んでしまいがちです。しかし要約は「短くした文章」ではなく、AIが選んで言い直した主張の集合です。そのまま使うと、原文にない結論や、条件を落とした断定が混ざっていることがあります。検証は「足されていないか」「すり替わっていないか」「落ちていないか」の3つに分けると、確認する場所がはっきりします。ここでは、要約を仕事で使う前の手順を整理します。

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="要約の検証は、主張を原文に戻す、足された内容を確認する、落ちた内容を確認する、基準と記録に残すの順に行う">
<defs><marker id="arr-asvo" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="170" height="60" rx="10" fill="#312e81"/>
<text x="95" y="82" text-anchor="middle" fill="#ffffff" font-size="15">1. 原文に戻す</text>
<path d="M185 75H215" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-asvo)"/>
<rect x="225" y="45" width="170" height="60" rx="10" fill="#312e81"/>
<text x="310" y="82" text-anchor="middle" fill="#ffffff" font-size="15">2. 主張ごとに照合</text>
<path d="M400 75H430" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-asvo)"/>
<rect x="440" y="45" width="170" height="60" rx="10" fill="#312e81"/>
<text x="525" y="82" text-anchor="middle" fill="#ffffff" font-size="15">3. 抜けを確認</text>
<path d="M615 75H645" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-asvo)"/>
<rect x="655" y="45" width="135" height="60" rx="10" fill="#312e81"/>
<text x="722" y="82" text-anchor="middle" fill="#ffffff" font-size="15">4. 記録する</text>
</svg>
<figcaption>主張を1つずつ原文に戻し、最後に落ちた内容と判断の記録を残します。</figcaption>
</figure>

## 検証は3つの問いに分ける

要約の品質は、次の3つに分けると確認しやすくなります。

- **忠実性**: 要約の各主張が、原文の記述で支えられるか
- **網羅性**: 判断に必要な重要点が残っているか
- **有用性**: 目的に対して長さと粒度が適切か

Google Cloud の check grounding では、回答候補のすべての主張が1つ以上の事実で支えられている状態を「完全なグラウンディング」とし、一部だけ正しい主張はグラウンディングされていないものとして扱います。要約も「だいたい合っている」で止めず、主張の単位で確認します。

## 主張を1文ずつ原文に戻す

要約を文単位に分け、各文について原文の該当箇所を開きます。要約から探すのではなく、原文側からキーワードを探すほうが見落としに気づきやすくなります。見つからない主張は「未確認」として印を付け、後でまとめて判断します。1文に複数の主張が混ざっている場合は、さらに分けてから照合します。

| 文の類型 | 見るポイント | ありがちなずれ |
| --- | --- | --- |
| 数値・日付 | 桁、単位、期間、比較の基準 | 「3割減」が原文では「前年比で30%減」 |
| 否定・条件 | できる／できない、以上／未満、例外 | 「無料」が原文では「初回のみ無料」 |
| 帰属 | 誰が言ったか、誰が決めたか | 「当局が認めた」が原文では「事業者が説明した」 |
| 因果・時系列 | 原因と結果、順序 | 「〜したため」が原文では「〜と同時に起きた」 |

生成検索エンジンを監査した Liu らの研究では、対象とした4つのサービスで、平均すると生成文の51.5%だけが引用によって完全に支持され、引用の74.5%が対応する文を支持していた、と報告されています。

## 足された内容とすり替えを見つける

AIは、原文にないつなぎの説明や結論を足すことがあります。数字・主語・断定の変化は、文章が自然なほど気づきにくくなります。Microsoft Learn の groundedness detection は要約と原文の照合を想定したタスク指定を用意していますが、現時点では英語の内容に最適化されているという限界も明記しています。日本語の要約では、自動判定をそのまま合格にせず、人が原文と照合する前提で使います。一般的な事実確認の観点は[AIの出力を事実確認するチェックリスト](/sns-affiliate-loop/2026/12/13/ai-fact-checking-checklist/)にまとめています。

## 落ちた内容を確認する

原文の見出し、章立て、表の行を一覧にし、要約に対応する記述があるかを逆方向に照合します。期限、金額、例外、対象外の条件、反対意見は落ちやすい項目です。原文が長い場合は全部を一度に比べず、章ごとに分けます。短さより、判断に必要な条件が残っているかを優先します。長文を要約させるときの指示の作り方は[AIで長文資料を要約するチェックリスト](/sns-affiliate-loop/2026/12/13/ai-document-summary-checklist/)も参考になります。

## 自動チェックは補助として使う

グラウンディングの確認 API は、支持スコアを0〜1で返し、主張ごとのスコアも出せます。ただしスコアは、グラウンディングされた主張のおおよその割合を示すもので、入力できる言語や長さにも制約があります。しきい値で捨てるだけでは、原文にない結論や帰属の誤りを拾いきれません。自動チェックは候補の絞り込みに使い、最終判断は人が行います。数値の検算は[AIが作った表の数値を検算する手順](/sns-affiliate-loop/2026/12/15/iteration-184-ai-check-table-numbers/)も参考にしてください。

## 合格の基準と記録を決める

- サンプルの数と選び方（章ごとに1つなど）
- 許容する誤りの種類（数値・固有名詞・条件はゼロ、表現の揺れは許容）
- 誰が確認し、どこに記録するか（要約、原文、指摘、修正版）
- やり直しの回数と、使わないと判断する条件

記録があれば、再要約で同じ誤りが出るかを後から比較できます。

## まとめ

- 要約は忠実性・網羅性・有用性の3つの問いに分けて確認する
- 1文ずつ原文に戻し、数値・否定・条件・帰属・因果を見る
- 落ちた重要事項は原文の見出しと表から逆方向に照合する
- 自動スコアは絞り込みに使い、最終判断は人が行う

## 参考資料

- Google Cloud「Check grounding」: [ページ](https://cloud.google.com/generative-ai-app-builder/docs/check-grounding) (確認日: 2026-12-15)
- Microsoft Learn「Groundedness detection in Azure AI Content Safety」: [ページ](https://learn.microsoft.com/en-us/azure/ai-services/content-safety/concepts/groundedness) (確認日: 2026-12-15)
- Nelson F. Liu, Tianyi Zhang, Percy Liang「Evaluating Verifiability in Generative Search Engines」: [ページ](https://arxiv.org/abs/2304.09848) (確認日: 2026-12-15)
- Tianyu Gao ほか「Enabling Large Language Models to Generate Text with Citations」: [ページ](https://arxiv.org/abs/2305.14627) (確認日: 2026-12-15)
