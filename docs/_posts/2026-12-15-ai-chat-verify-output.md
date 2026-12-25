---
layout: post
title: "AIチャットの出力を検証する — 主張・数値・引用・コードを種類別に確かめる"
description: "AIチャットの出力を、事実・数値・引用・コード・最新情報に分け、元データや一次資料と照合する手順を整理します。同じAIに確認させない理由と、使う範囲の決め方もまとめます。"
category: ai
translation_key: ai-chat-verify-output
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52176.svg
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2F%E3%83%8E%E3%83%BC%E3%83%88%E3%83%91%E3%82%BD%E3%82%B3%E3%83%B3%2F&ut=eyJwYWdlIjoidXJsIiwidHlwZSI6InRleHQiLCJjb2wiOjF9"
affiliate_advertiser: "楽天市場"
---

AIチャットの答えは、間違っていても読みづらさとして現れません。文法が正しく、自信ありげで、表まで整っていることが多いからです。OpenAIはハルシネーションを「もっともらしいが事実ではない文」と説明しています。出力は種類ごとに確かめ方を変えるのが現実的です。仕事の下書きや資料に使う回答を、使う前にどう検証するかを整理します。

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="AIチャットの出力は、種類に分ける、元データと照合、別の手段で再確認、出典を開く、使う範囲を決める順に検証する">
<defs><marker id="arr-ai-chat-verify-output" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="75" y="82" text-anchor="middle" fill="#ffffff" font-size="14">1. 種類に分ける</text>
<path d="M145 75H155" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-ai-chat-verify-output)"/>
<rect x="160" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="225" y="82" text-anchor="middle" fill="#ffffff" font-size="14">2. 元データと照合</text>
<path d="M295 75H305" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-ai-chat-verify-output)"/>
<rect x="310" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="375" y="82" text-anchor="middle" fill="#ffffff" font-size="14">3. 別の手段で確認</text>
<path d="M445 75H455" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-ai-chat-verify-output)"/>
<rect x="460" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="525" y="82" text-anchor="middle" fill="#ffffff" font-size="14">4. 出典を開く</text>
<path d="M595 75H605" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-ai-chat-verify-output)"/>
<rect x="610" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="675" y="82" text-anchor="middle" fill="#ffffff" font-size="14">5. 使う範囲を決める</text>
</svg>
<figcaption>すべてを同じ手間で確かめず、種類ごとに確認の手段を変えます。</figcaption>
</figure>

## 整った文章ほど、間違いが目立たない

OpenAIによると、言語モデルは次の語を予測する形で学習するため、頻度の低い固有名詞や日付ほど誤りやすいです。正答率だけを測る評価は、わからないときに「わからない」と言うより、当てずっぽうで答える方を高く評価してしまう、とも指摘しています。Anthropicも、最先端のモデルでも事実と異なる文章や、資料と合わない文章を作ると認めています。文章が自然かどうかは、正しさの証拠になりません。

## 出力を「確かめ方の違う種類」に分ける

まず回答を種類ごとに切り分けます。ひとつの回答に、事実、数字、引用、コード、最新情報が混ざることが多いためです。

| 出力の種類 | よくある間違い | 確かめる方法 |
| --- | --- | --- |
| 事実の主張 | 存在しない出来事や人物 | 一次資料を検索して開く |
| 数値・集計 | 合計が内訳と合わない、行の抜け | 元データから計算し直す |
| 引用・出典 | 原文にない引用、開けないリンク | 原文を開いて語句を照合する |
| コード・コマンド | 動くが危険、古い書き方 | 読んでから、限られた権限で試す |
| 最新情報 | 古い価格・制度・画面名 | 公式ページで日付ごと確認する |

全部を同じ手間で確かめる必要はありません。気づきにくく、取り返しがつかないものから優先します。公開する文章、お金や契約の数字、実行するコードを優先し、アイデア出しや言い換えは読んで判断します。

## 同じAIに「確認して」と頼まない

「この回答を検証して」と同じAIに頼んでも、もっともらしい再説明が返るだけで、間違いは消えません。Anthropicは、同じ依頼を複数回実行して出力の不一致を見る方法（best-of-N）を挙げています。ただしこれは手がかりで、正しさの証明ではありません。

独立した手段を用意します。一次情報を検索する、表計算で計算する、小さく実行する、人に読んでもらう、のいずれかです。Anthropicも、引用を付けさせる、資料にない主張は撤回させる、といった工夫を紹介しています。ただし、こうした方法はハルシネーションを減らせても、完全にはなくせません。重要な判断ほど、AIの外側で確認します。

## 数値は元データから計算し直す

表や集計は見た目が整うぶん、誤りに気づきにくい典型です。合計、件数、平均、単位、対象期間を、元データから表計算で確認します。AIには式と根拠の行を出させ、自分で同じ式を入れて一致するか見ます。条件を1つ変えると結果がどう変わるかも試すと、行の抜けに気づきやすくなります。手順は[AIに表の数字を確認させる](/sns-affiliate-loop/2026/12/15/iteration-184-ai-check-table-numbers/)にまとめています。

## 引用と出典は原文で開く

出典があっても、リンクを自分で開くまでは採用しません。開いた資料で、引用文が原文どおりか、数値の対象期間や調査対象が落ちていないかを見ます。開けないリンクや、タイトルと中身が違うページは根拠にしません。出典確認を習慣にする方法は[AIの回答の出典確認を習慣にする方法](/sns-affiliate-loop/2026/12/15/ai-source-verification-habit/)で詳しく扱っています。

## 実行を伴う出力は、読んでから

コードやコマンドは、内容を理解してから実行します。OWASPのLLMアプリケーション向けTop 10は、2つのリスクを挙げています。AIの出力を検証・無害化せずに次の処理へ渡すこと（LLM05: Improper Output Handling）と、誤情報（LLM09: Misinformation）です。何を削除・送信・インストールするコードかを先に確認し、バックアップと限られた権限で試します。リンクや添付の扱いは[AIチャットを安全に使う確認](/sns-affiliate-loop/2026/12/15/ai-chat-safety-check/)も参考にしてください。

## まとめ

- 自然で整った文章を、正しさの証拠にしない
- 回答を事実・数値・引用・コード・最新情報に分け、種類ごとに確かめる
- 同じAIに確認させず、検索・表計算・実行・人の目を挟む
- 気づきにくく取り返せないものから優先し、使う範囲を決める

あわせて読みたい: [AI議事録の出力を検証する — 要約・決定事項・数値・話者を原文と照合する](/sns-affiliate-loop/2026/12/15/ai-minutes-verify-output/)

## 参考資料

- Anthropic「Reduce hallucinations」: [ページ](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/reduce-hallucinations) (確認日: 2026-12-15)
- OpenAI「Why language models hallucinate」: [ページ](https://openai.com/index/why-language-models-hallucinate/) (確認日: 2026-12-15)
- OWASP「Top 10 for LLM Applications」: [ページ](https://genai.owasp.org/llm-top-10/) (確認日: 2026-12-15)
