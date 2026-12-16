---
layout: post
title: "AIチャットに渡すデータの整理 — 目的を絞り、除いて、区切る"
description: "AIチャットに資料を渡す前に、目的を1つに絞り、個人情報や不要な情報を除き、表や見出しで形をそろえ、指示とデータを区切って渡す手順を整理します。"
category: ai
translation_key: ai-chat-data-prep
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52186.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=%E3%83%8E%E3%83%BC%E3%83%88%E3%83%91%E3%82%BD%E3%82%B3%E3%83%B3&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

資料をそのまま貼り付けて「まとめて」と頼むと、回答がそれるだけでなく、渡す必要のない情報まで送ってしまいます。AIチャットに渡すデータは、聞きたいことを絞り、除く・そろえる・区切るの順に整えると、回答の確認もしやすくなります。ここでは、送信前に見直す手順をまとめます。

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="AIチャットに渡すデータは、目的を絞る、除く、そろえる、区切るの順に整える">
<defs><marker id="arr-ai-chat-data-prep" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. 目的を絞る</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-ai-chat-data-prep)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. 除く</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-ai-chat-data-prep)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. そろえる</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-ai-chat-data-prep)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. 区切る</text>
</svg>
<figcaption>目的を先に決めてから除く・そろえる・区切るへ進むと、手戻りが少なくなります。</figcaption>
</figure>

## まず目的を1つに絞る

最初に「このデータで何を出してほしいか」を1文で書きます。要約、比較、表への変換、誤りの指摘、文章の推敲では、必要な情報も出力の形も変わります。目的が2つ以上あるときは、1つの会話に詰め込まず、会話を分けたほうが結果を比べやすくなります。出力の形式（箇条書き、表、見出し付きの文章）と文字数の目安も、この段階で決めておきます。

## 渡す前に中身を確認する

ファイルやメモを添付する前に、中身を上から確認します。氏名、住所、連絡先、口座やカードの番号、顧客名、公開前の売上などが含まれていないかを見ます。個人情報保護委員会は、生成AIサービスの利用に関する注意喚起の中で、入力する情報の取扱いに留意するよう呼びかけています。除き方の詳細は[AIに渡す前にデータを匿名化するチェックリスト](/sns-affiliate-loop/2026/12/13/ai-data-anonymization-checklist/)で確認できます。本文だけでなく、ファイル名、作成者、コメント、変更履歴、非表示の行や列も見てください。

## 形をそろえて読みやすくする

同じ意味の情報は、同じ書き方にそろえます。日付は「2026-12-15」か「2026年12月15日」のどちらかに統一し、金額には単位を付け、表は1行に1つの意味だけを入れます。空欄は「なし」と明記し、0と未入力が混ざらないようにします。見出しを付けて話題ごとにまとめると、AIも人も、どこを指しているかを追いやすくなります。長い文章は、段落を短くするだけでも読み違えが減ります。

## 指示とデータを区切る

頼みごとと資料は、混ぜずに分けます。Anthropicのドキュメントは、指示、文脈、入力をXMLタグで囲む方法を勧めています。GoogleのGemini向けガイドも、XML風のタグかMarkdownの見出しのどちらかに統一して区切るよう示しています。長い資料は先に置き、質問や指示は最後に置くのも共通の助言です。資料から該当箇所を先に引用させてから作業させると、関係の薄い部分に引っ張られにくくなります。前提の渡し方は[AIに前提を共有する頼み方](/sns-affiliate-loop/2026/12/15/iteration-183-ai-share-context/)も参考になります。

## 出典と前提を一緒に残す

渡すデータには、どこから来た情報かを添えます。元のファイル名、取得した日、対象の期間、集計の条件、まだ確認していない数字などです。AIの回答は、渡した資料にないことを補う場合があるため、数字や固有名詞は元の資料と照合します。会話を共有したり資料に引用したりする前の確認は[AIとの会話を共有する前の確認](/sns-affiliate-loop/2026/12/15/ai-chat-sharing-check/)にまとめています。

## よくある失敗と直し方

| よくある渡し方 | 起きやすいこと | 直し方 |
| --- | --- | --- |
| 資料をそのまま全部貼る | 関係ない部分に引っ張られる | 目的に関係する章だけに絞る |
| 指示と資料が混ざる | 資料を命令と取り違える | タグや見出しで区切る |
| 表の空欄を放置する | 0と未入力が混ざる | 「なし」と書く |
| 出典を書かない | 確認できない数字が残る | ファイル名と日付を添える |

## まとめ

- 目的と出力形式を先に1つへ絞る
- 個人情報や社内情報を除き、ファイルの付随情報も見る
- 日付・単位・空欄の書き方をそろえる
- 指示と資料をタグや見出しで分け、長い資料は先に置く
- 出典と未確認の点を残し、回答は元資料と照合する

この記事にはアフィリエイト広告を含みます。

## 参考資料

- 個人情報保護委員会「生成AIサービスの利用に関する注意喚起等について」: [ページ](https://www.ppc.go.jp/news/careful_information/230602_AI_utilize_alert/) (確認日: 2026-12-15)
- Anthropic「Prompting best practices」: [ページ](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices) (確認日: 2026-12-15)
- Google「Prompt design strategies」: [ページ](https://ai.google.dev/gemini-api/docs/prompting-strategies) (確認日: 2026-12-15)
