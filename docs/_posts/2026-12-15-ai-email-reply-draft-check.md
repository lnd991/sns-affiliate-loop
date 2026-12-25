---
layout: post
title: "AIでメール返信の下書きを作るときの確認 — 要件と宛先を自分で締める"
description: "AIでメール返信の下書きを作るときに、要件の箇条書き化、宛先・金額・日時の確認、約束の言い換えすぎ防止を確認する手順を整理します。"
category: ai
translation_key: ai-email-reply-draft-check
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52034.svg
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2F%E3%83%8E%E3%83%BC%E3%83%88%E3%83%91%E3%82%BD%E3%82%B3%E3%83%B3%2F&ut=eyJwYWdlIjoidXJsIiwidHlwZSI6InRleHQiLCJjb2wiOjF9"
affiliate_advertiser: "楽天市場"
---

メール返信の下書きはAIに任せられますが、送信の責任は自分に残ります。約束していない納期や金額が文章に紛れ込んだり、相手の名前を取り違えたりすることがあります。先に要件を箇条書きで固定し、下書きは整形として使い、最後は自分の言葉で締めます。

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="メール下書きは要件を箇条書き、下書き作成、宛先と金額の確認、自分の言葉で直す順に進める">
<defs><marker id="arr52034" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. 要件を箇条書き</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr52034)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. 下書きを作成</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr52034)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. 宛先・金額確認</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr52034)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. 自分で締める</text>
</svg>
<figcaption>要件を固定してから下書きを使い、送信前に締めます。</figcaption>
</figure>

## 要件を箇条書きにして渡す

返信で答える質問、伝える日時、添付の有無を箇条書きにします。「丁寧に」「詳しく」だけでは、AIが約束を足す余地が残ります。返してはいけない情報、社外に出せない数値も先に除外します。Google Workspaceの生成AIプライバシー情報でも、仕事用アカウントでは取り扱いが通常と異なる場合があることが案内されています。

## 下書きは整形として使い、約束を足さない

下書きで得た文面は、接続詞や段落の整え方として使います。納期、金額、割引、対応可否などの約束に当たる語は、箇条書きの要件に無いものを削ります。謝罪の強さや結論の順序も、自分が意図したものに合わせます。Microsoft SupportのCopilot向け案内は機能確認の出発点になりますが、送信内容の責任は送信者に残ります。

## 宛先・添付・症状から見る

| チェック | 症状 | 直し方 |
| --- | --- | --- |
| 宛先・敬称 | 別人の名前や部署 | 元メールと突き合わせる |
| 日時・金額 | 要件にない約束が入る | 箇条書きと照合し削除 |
| 添付ファイル | 言及だけあって未添付 | 送信前に添付を確認 |
| 口調 | 強すぎる・弱すぎる | 自分の定型文に置換 |

顧客情報、見積金額、社内事情は、外部サービスに貼る前に社内ルールを確認します。OpenAIの利用規約でも、出力は常に正確ではなく、利用前に評価することが求められています。事実確認は、元のメールや社内資料など一次情報に戻って行います。

## まとめ

- 答える要件と出せない情報を箇条書きで先に固定する
- 下書きは整形として使い、要件にない約束を削る
- 宛先・日時・金額・添付は送信前に元情報と照合する
- 機密情報は貼る前にルールを確認し、締めの文は自分で書く

文面の作り方は[AI記事のチェックリスト](/sns-affiliate-loop/2026/12/11/ai-article-writing-checklist/)、送信前の推敲は[AIライティングの推敲チェック](/sns-affiliate-loop/2026/12/13/ai-writing-revision-checklist/)も参考にしてください。

あわせて読みたい: [AIで日程調整の下書きを作るときの確認 — 条件と送信前チェック](/sns-affiliate-loop/2026/12/15/ai-schedule-coordination/)

## 参考資料

- Google Workspace Help「Generative AI in Google Workspace Privacy Hub」: [ページ](https://support.google.com/a/answer/15706919) (確認日: 2026-12-15)
- Microsoft Support「Get help with Copilot」: [ページ](https://support.microsoft.com/en-us/microsoft-copilot/) (確認日: 2026-12-15)
- OpenAI「Terms of Use」: [ページ](https://openai.com/policies/terms-of-use/) (確認日: 2026-12-15)
