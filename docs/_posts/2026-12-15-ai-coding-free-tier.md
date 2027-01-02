---
layout: post
title: "回数と機能、AIコーディングの無料枠はどこまで足りる？"
description: "GitHub Copilot・OpenAI Codex・Claude・Gemini Code Assist の公式ページで確認できる無料枠を、機能・回数・データの扱い・有料への判断の順に整理します。"
category: ai
translation_key: ai-coding-free-tier
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52195.svg
affiliate: false
---

AIコーディングツールの「無料プラン」は、どれも同じ意味ではありません。コード補完は使えるがエージェントは限定、チャットは使えるがモデルは自動選択だけ、といった差があります。ここでは、GitHub Copilot・OpenAI Codex・Claude・Gemini Code Assist の公式ページで確認できる範囲をもとに、無料枠の読み方と、足りなくなったときの対処を整理します。回数や価格は2026年12月時点のもので、変わることがあります。

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="無料枠は、機能、回数、データの扱い、有料への判断の順に確認する">
<defs><marker id="arrow-ai-coding-free-tier" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. 機能を見る</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arrow-ai-coding-free-tier)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. 回数を見る</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arrow-ai-coding-free-tier)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. データの扱い</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arrow-ai-coding-free-tier)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. 有料を判断</text>
</svg>
<figcaption>無料枠は、機能・回数・データの扱い・有料への判断の順に確認すると迷いません。</figcaption>
</figure>

## 無料枠は「機能」と「回数」の2層で読む

無料枠を見るときは、まず「何ができるか」と「何回できるか」を分けます。同じ無料でも、補完だけのもの、チャットまで使えるもの、エージェントにファイルを編集させるものでは、できる作業の幅が違います。回数の数え方も、月あたり・1日あたり・5時間ごととサービスごとに異なります。さらに、モデルを選べるか自動選択だけか、クラウド上の機能が使えるか、という差も加わります。何をAIに任せるかの線引きは[AIコーディングの使い分け](/sns-affiliate-loop/2026/12/15/ai-image-when-to-use/)に整理しています。

## 公式情報で確認できる無料枠

各社の公式ページ（2026年12月時点）で確認できた範囲をまとめます。具体的な回数は変更されることが多いため、使う前に自分の環境のヘルプ画面で確かめてください。

| ツール | 無料枠の基本 | 限定されているもの |
| --- | --- | --- |
| GitHub Copilot Free | 無料。GitHub AIクレジットの割当あり | インライン補完は月2,000回まで。モデルは自動選択のみ。エージェントは限定 |
| OpenAI Codex Free | $0/月。短いコーディング作業向け | 使えるモデルと画面が限られる（GPT-6 Luna・標準速度・展開状況による）。Codexの画像生成は含まれない |
| Claude（無料プラン） | チャットは使える。5時間ごと・週ごとに利用制限 | Claude Code は含まれない（Pro以上） |

Google Cloud の Gemini Code Assist のように、1日あたりのリクエスト数がエディションごとに定められているツールもあります。公式の割当ページでは、コード生成・補完が6,000、チャットなどが960、エージェントモードとGemini CLIが1,500（Standard）と記載されています。無料か有料かとは別に、回数の上限だけを見てもツールの性格は分かりません。

## 上限に当たったときの減らし方

上限に当たっても、すぐ有料プランが必要とは限りません。まず依頼を小さく分けます。大きなファイルを丸ごと渡すより、関係する箇所だけを見せるほうが消費は小さくなります。次に会話を新しく開きます。長い会話は毎回その文脈を読み直すため、同じ質問でも重くなります。急ぎでなければ時間を置きます。リセットの間隔はサービスごとに違うので公式ヘルプで確認します。軽い作業は回数の余っている別のツールに回す、という併用も方法です。

## 無料枠でも確認したいデータの扱い

無料枠でも、入力したコードや文章の扱いが有料プランと同じとは限りません。学習への利用をオプトアウトできると表示されているサービスでも、既定の設定や保持期間は自分で確認する必要があります。顧客の個人情報、APIキー、パスワード、社外に出せない資料は、送る前に除くか置き換えます。渡す内容の整理は[AIコーディングに渡すデータの整理](/sns-affiliate-loop/2026/12/15/ai-coding-data-prep/)を参考にしてください。

## 有料に上げるかどうかを決める

有料プランに上げるかは、上限で作業が止まる頻度と、無料枠では使えない機能が必要かどうかで決めます。月に数回の待ち時間なら、依頼の分け方を見直すだけで足りることが多いです。毎日のように止まるなら、金額と取り戻せる時間を比べます。たとえば Claude Pro は月20ドル（年払いで月17ドル相当）、GitHub Copilot Pro は月10ドルと公式ページに表示されています。まずは1か月、無料枠だけで足りるか試してから決めると判断しやすくなります。他ツールの無料枠は[AIチャットの無料枠](/sns-affiliate-loop/2026/12/15/ai-image-free-tier/)も参考になります。

## まとめ

- 無料枠は「できること」と「回数」を分けて確認する
- 回数の数え方はサービスごとに違い、数字は変わるため公式ヘルプを見る
- 長い会話や大きなファイルは消費が大きいので、短く分けて渡す
- 無料枠でも、学習利用の設定と入力する情報は自分で確認する
- 有料に上げるかは、止まる頻度と必要な機能で判断する

## あわせて読みたい

- [AI画像生成の無料枠を把握する — 機能・回数・条件の3層で読む](/sns-affiliate-loop/2026/12/15/ai-image-free-tier/)
- [無料枠は3つで決まる：AI翻訳の文字数・機能・データの扱い](/sns-affiliate-loop/2026/12/15/ai-translation-free-tier/)
- [テストが失敗しないと信じるな、AIコーディング出力の検証](/sns-affiliate-loop/2026/12/15/ai-coding-verify-output/)

## 参考資料

- GitHub「Plans for GitHub Copilot」: [ページ](https://docs.github.com/en/copilot/about-github-copilot/plans-for-github-copilot) (確認日: 2026-12-15)
- OpenAI「Pricing（Codex）」: [ページ](https://developers.openai.com/codex/pricing) (確認日: 2026-12-15)
- Anthropic「Pricing」: [ページ](https://www.anthropic.com/pricing) (確認日: 2026-12-15)
- Google Cloud「Gemini Code Assist の割当と上限」: [ページ](https://developers.google.com/gemini-code-assist/resources/quotas) (確認日: 2026-12-15)
