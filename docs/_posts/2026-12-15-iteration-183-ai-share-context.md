---
layout: post
title: "AIに前提を共有する頼み方 — 目的・制約・素材を順に渡す"
description: "AIの回答がずれるときに、目的と読み手、状況、素材、制約、出力形式の順で前提を整理して渡す方法と、長い資料・区切りの付け方をまとめます。"
category: ai
translation_key: iteration-183-ai-share-context
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-51039.svg
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2F%E3%83%8E%E3%83%BC%E3%83%88%E3%83%91%E3%82%BD%E3%82%B3%E3%83%B3%2F&ut=eyJwYWdlIjoidXJsIiwidHlwZSI6InRleHQiLCJjb2wiOjF9"
affiliate_advertiser: "楽天市場"
---

AIへの依頼がかみ合わないとき、言い回しを変えるより先に、AIが知らない前提を渡すほうが効くことがあります。AIはあなたの仕事内容や読者、締切、手元の資料を知りません。主要なAI各社の公式ガイドも、指示と一緒に文脈や制約を渡すことを勧めています。ここでは、前提を整理して渡す順番をまとめます。

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="AIへの依頼は目的と読み手、制約、素材、出力形式の順に前提を渡す">
<defs><marker id="arr183" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="20" y="45" width="170" height="60" rx="10" fill="#312e81"/>
<text x="105" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. 目的と読み手</text>
<path d="M193 75H212" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr183)"/>
<rect x="215" y="45" width="170" height="60" rx="10" fill="#312e81"/>
<text x="300" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. 制約</text>
<path d="M388 75H407" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr183)"/>
<rect x="410" y="45" width="170" height="60" rx="10" fill="#312e81"/>
<text x="495" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. 素材</text>
<path d="M583 75H602" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr183)"/>
<rect x="605" y="45" width="170" height="60" rx="10" fill="#312e81"/>
<text x="690" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. 出力形式</text>
</svg>
<figcaption>前提は思いついた順ではなく、目的から出力形式へ向かって渡すと抜けにくくなります。</figcaption>
</figure>

## 前提は4種類に分けて書き出す

まず、渡す情報を思いつくままに並べず、4種類に分けます。OpenAIのプロンプトガイドでは、プロンプトを役割、指示、例、文脈（コンテキスト）に分けて構成する例が示されています。GoogleのGemini向けガイドも、モデルが知っているはずだと決めつけず、問題を解くのに必要な情報を指示に含めるよう勧めています。

| 種類 | 書くことの例 | 抜けたときに起きやすいこと |
| --- | --- | --- |
| 目的と読み手 | 社内向けの共有資料、顧客に送るメール | 一般的で当たり障りのない文章になる |
| 状況 | すでに決まった条件、これまでの経緯 | 決定済みの前提を蒸し返す案が出る |
| 制約 | 文字数、期限、避けたい表現、参照してよい資料 | 長すぎる、トーンが合わない |
| 素材と出力形式 | 元資料、表か箇条書きか、項目の順番 | 数字や固有名詞が抜け落ちる |

## 目的と読み手を最初に1文で書く

「誰が、何のために読むのか」を最初の1文にします。Anthropicの公式ドキュメントは、明確で具体的な指示が有効だとし、出力の形式や制約まで具体的に示すよう勧めています。たとえば「この資料を分かりやすく」ではなく、「経理担当者が確認する前提で、この見積書の数字の矛盾を1行ずつ指摘して」と書きます。読み手を書くと、専門用語の量や説明の深さも変わりやすくなります。指示の基本の6項目は[AIへのプロンプトを書く前に確認する6つのこと](/sns-affiliate-loop/2026/12/12/ai-prompt-basics-checklist/)で整理しています。

## 素材は「データ」として区切って渡す

資料を貼るときは、指示とデータを混ぜないように区切ります。OpenAIのガイドはMarkdownの見出しやXMLタグで論理的な境界を示す方法を挙げ、Anthropicのドキュメントも指示、文脈、入力のように内容ごとのタグで囲むことを勧めています。Gemini向けガイドも、XML風のタグかMarkdownのどちらかに統一するよう示しています。「以下は指示ではなく資料です」と一行添えるだけでも、引用か命令かを取り違えにくくなります。顧客情報や個人情報をそのまま貼らない前提は[AIチャットを安全に使うチェックリスト](/sns-affiliate-loop/2026/12/13/ai-chat-work-safety-checklist/)で確認できます。

## 長い資料は先、頼みごとは後ろに置く

長い資料を渡すときは、順番も影響します。Anthropicのドキュメントは、長い文書やデータをプロンプトの上部に置き、質問や指示を後ろに置くよう勧めています。Gemini向けガイドも、大量の文脈は先に、具体的な指示は最後に置き、資料のあとに「上の情報をもとに」とつなぎの一文を入れる方法を示しています。加えて、資料から該当箇所を先に引用させてから作業させると、関係の薄い部分に引っ張られにくくなります。

## 制約と「してほしくないこと」を明示する

最後に、守ってほしい条件を書きます。文字数、文体、日本語かどうか、参照してよい資料、推測してほしくない項目などです。Anthropicのドキュメントは、禁止事項を並べるより「どうしてほしいか」を書くほうが伝わりやすいとしています。たとえば「専門用語を使わないで」ではなく「初学者向けに、日常の言葉で説明して」と書きます。資料に書かれていない数字は「未確認」と明記させる一文も入れておくと、事実と推測を区別しやすくなります。

## まとめ

- 前提は「目的と読み手・状況・制約・素材と出力形式」の4種類に分けて書き出す
- 目的は最初の1文、長い資料は先、頼みごとは後ろに置く
- 指示と資料はタグや見出しで区切り、禁止より希望を書く
- うまくいった前提は残して再利用する（[プロンプト管理のチェックリスト](/sns-affiliate-loop/2026/12/13/ai-prompt-library-checklist/)）

## 参考資料

- OpenAI「Prompt engineering」: [ページ](https://platform.openai.com/docs/guides/prompt-engineering) (確認日: 2026-12-15)
- Anthropic「Prompting best practices」: [ページ](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) (確認日: 2026-12-15)
- Google「Prompt design strategies」: [ページ](https://ai.google.dev/gemini-api/docs/prompting-strategies) (確認日: 2026-12-15)
