---
layout: post
title: "AIでマニュアルを作成するときの確認 — 手順と責任者"
description: "AIにマニュアルの下書きを作ってもらうときに、元の資料の確認、手順の事実検証、機密情報の除去、公開前の責任者確認までを整理します。"
category: ai
translation_key: ai-manual-creation-check
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-53040.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=%E3%83%8E%E3%83%BC%E3%83%88%E3%83%91%E3%82%BD%E3%82%B3%E3%83%B3&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

マニュアルの下書きをAIに作らせると、手順の文章は整いますが、実際の画面や社内ルールと合っているとは限りません。元の資料を照合し、公開前の確認者を決める手順をまとめます。

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="マニュアル作成は、元の資料、機密を除く、手順を検証、責任者が確認の順に進める">
<defs><marker id="arr53040" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. 元の資料</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr53040)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. 機密を除く</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr53040)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. 手順を検証</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr53040)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. 責任者が確認</text>
</svg>
<figcaption>AIの文章は下書きとして使い、手順は実際の作業で検証します。</figcaption>
</figure>

## 元の資料と目的を決める

最初に、マニュアルの対象者と、作業の目的、使う道具を決めます。元の資料は、現行の手順書、公式ヘルプ、実際の画面など、公開や社内使用が許されたものに限ります。Microsoft SupportのWordヘルプのように、文書作成ツールの公式資料も、書式確認の参照になります。目的が曖昧なままAIに渡すと、対象者によって異なる手順が混ざります。

## 機密情報と個人情報を除く

社内名、顧客名、認証情報、個人の連絡先などは、入力前に除去するか伏字にします。AIに渡すのは、手順の構造を作るのに必要な一般的な情報だけにします。添付ファイルの取扱いはサービスごとに異なるため、公式ヘルプで最新の条件を確認してから渡します。ファイルの共有が必要な場合は、公開範囲も合わせて確認します。

## 手順を実際の作業で検証する

AIが出した手順は、実際の画面や道具で1つずつ検証します。ボタンの名前、メニューの位置、手順の順番が現場と合っているかを見ます。検証できない手順は、マニュアルに載せず、確認中として保留します。文章の自然さより、手順の正確さを優先します。

## 責任者が確認して公開する

最後に、業務の責任者が内容を確認し、承認のうえで公開します。更新履歴と版番号を付け、古い版が残らないようにします。Google Drive ヘルプ「Share and manage access to files and folders in Google Drive」でも、共有権限の管理手順が案内されています。公開先の閲覧権限と、更新時の通知方法も決めておきます。

## 状況別に直す場所を変える

| 状況 | 疑う場所 | 確認すること |
| --- | --- | --- |
| 手順が実際の画面と違う | 生成結果 | 現場での検証 |
| 対象者によって手順が違う | 目的の設定 | 対象者と道具の明示 |
| 機密情報が残っている | 入力データ | 伏字と除去 |
| 古い版が残る | 公開管理 | 版番号と権限 |

## まとめ

- 対象者と目的、元の資料を先に決める
- 機密情報と個人情報を除去してからAIに渡す
- 手順は実際の作業で検証し、確認できないものは保留する
- 責任者の確認と版管理を行ってから公開する

記事づくりの確認は[AI記事ライティングチェックリスト](/sns-affiliate-loop/2026/12/11/ai-article-writing-checklist/)、推敲の見直しは[AIライティング推敲チェックリスト](/sns-affiliate-loop/2026/12/13/ai-writing-revision-checklist/)も参考にしてください。

この記事にはアフィリエイト広告を含みます。

## 参考資料

- Microsoft Support「Word help & learning」: [ページ](https://support.microsoft.com/en-us/word) (確認日: 2026-12-15)
- Google Drive ヘルプ「Share and manage access to files and folders in Google Drive」: [ページ](https://support.google.com/drive/answer/2494822) (確認日: 2026-12-15)
- OpenAI Help Center「Uploading files, audio, and videos to ChatGPT」: [ページ](https://help.openai.com/en/articles/8555545-sharing-and-publishing-chatgpt-conversations) (確認日: 2026-12-15)
