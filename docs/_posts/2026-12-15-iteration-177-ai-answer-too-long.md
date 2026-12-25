---
layout: post
title: "AIの回答が長すぎるときの頼み方"
description: "AIチャットの回答が長いときに、長さ・形式・残す情報を先に指定して短くする頼み方と、返ってきた回答を削る指示、短くしすぎたときの調整を整理します。"
category: ai
translation_key: iteration-177-ai-answer-too-long
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-51033.svg
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2F%E3%83%8E%E3%83%BC%E3%83%88%E3%83%91%E3%82%BD%E3%82%B3%E3%83%B3%2F&ut=eyJwYWdlIjoidXJsIiwidHlwZSI6InRleHQiLCJjb2wiOjF9"
affiliate_advertiser: "楽天市場"
---

AIチャットの回答が長すぎるとき、読み飛ばす前に「何を残してほしいか」を伝えると、たいてい一度で短くなります。長さはAIの性格ではなく、指示の不足で決まることが多いためです。OpenAI、Google、Anthropicの公式ガイドでも、出力の形式や制約を具体的に指定することが勧められています。ここでは、最初から短く頼む方法と、返ってきた回答を削る方法を分けて整理します。

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="長い回答は、長さ・形式・残す情報を指定して短くする">
<defs><marker id="arr177" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. 依頼</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr177)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. 長い回答</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr177)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. 条件を足す</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr177)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. 短い回答</text>
</svg>
<figcaption>長さ・形式・残す情報を指定すると、回答は必要な分だけに近づきます。</figcaption>
</figure>

## 長い回答は「指定の不足」で起きやすい

AIは、丁寧に説明しようとすると、前置き、背景、例外、まとめを足しがちです。とくに「〜について教えて」のように範囲が広い頼み方だと、答えの全体像を網羅しようとして長くなります。反対に、読む側が「1文で」「3項目で」と決めれば、AIはその枠に合わせて情報を選びます。プロンプトの基本は[AIへのプロンプトを書く前に確認する6つのこと](/sns-affiliate-loop/2026/12/12/ai-prompt-basics-checklist/)でも整理しています。

## 最初の一文に長さを入れる

一番効くのは、依頼の最初に長さを書くことです。長さの指定がどのモデルでも同じように効くとは限りませんが、具体的なほど意図は伝わりやすくなります。

- 「結論を1文で。理由は次の行に1つだけ」
- 「箇条書き3項目、各1行」
- 「200字以内。前置きなし」
- 「表で、行は3案まで」

「短く」よりも数字のほうが、どこまで削るかを共有しやすくなります。ただし、字数を厳密に守る保証はないので、最後は自分で確認します。

## 形式を決めると削りやすい

長さと一緒に、形を指定します。

| 欲しいもの | 頼み方の例 |
| --- | --- |
| 結論 | 「結論から1文。続けて根拠を1行」 |
| 手順 | 「手順は3〜5項目。各項目は動詞から始める」 |
| 比較 | 「表で。行は候補3つ、列は費用・手間・注意点」 |
| メール文面 | 「150字以内。あいさつは入れず、そのまま送れる文」 |
| 確認 | 「原文の該当箇所を引用してから、1行でコメント」 |

表や箇条書きを指定すると、AIが同じ内容を文章で繰り返しにくくなります。

## 残す情報を先に決める

短くすると、大事な条件が落ちることがあります。削ってほしくないものを先に列挙します。

- 数字、期限、金額、固有名詞
- 例外や条件（「〜の場合のみ」）
- 判断に必要な根拠
- 不明な点（「分からなければ『未確認』と書いて」）

「短く」だけでなく「この4つは残して」とセットで頼むと、短縮の副作用を減らせます。

## 返ってきた回答を短くする

すでに長い回答には、次のように追加で頼みます。

- 「この回答を3行に要約して。新しい情報は足さないで」
- 「同じ内容の繰り返しを削って」
- 「前置きと締めの挨拶を省いて、結論から書き直して」
- 「最後のまとめだけ残して」

Anthropicのガイドは「〜するな」より「〜の形で書いて」と望む形を伝えるほうが効きやすいとしています。「だらだら書かないで」ではなく「結論から、平文で」と指定します。長い資料の要約は[AIで長文資料を要約するチェックリスト](/sns-affiliate-loop/2026/12/13/ai-document-summary-checklist/)も参考になります。

## 短くしすぎたときは一段戻す

短い回答で判断できないときは、全体を長く戻すのではなく、足りない部分だけを頼みます。

- 「理由を1行ずつ追加して」
- 「数字と期限だけ補足して」
- 「反対の選択肢も1行で比較して」

一度に全部を出し直させると、また長くなります。足りない観点を名指しするのがコツです。

## そのまま使えるテンプレート

```text
目的: （何の判断に使うか）
残す情報: 数字・期限・例外・根拠
長さ: 3行以内
形式: 箇条書き
書かないもの: 前置き、重複した要約、一般的な解説
不明な点: 「未確認」と明記
```

同じ指示を使い回すなら、[AIでプロンプトを管理・再利用するチェックリスト](/sns-affiliate-loop/2026/12/13/ai-prompt-library-checklist/)のようにテンプレートとして保存しておくと、毎回の書き直しが減ります。

## まとめ

- 長さは「短く」より数字と形式で指定する
- 残す情報（数字・期限・例外）を先に決める
- 返ってきた回答は「要約」「重複削除」で段階的に削る
- 短すぎたら、足りない観点だけを名指しで追加する

## 参考資料

- OpenAI「Prompt engineering」: [ページ](https://platform.openai.com/docs/guides/prompt-engineering) (確認日: 2026-12-15)
- Google「Prompt design strategies」: [ページ](https://ai.google.dev/gemini-api/docs/prompting-strategies) (確認日: 2026-12-15)
- Anthropic「Prompting best practices」: [ページ](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) (確認日: 2026-12-15)
