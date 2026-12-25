---
layout: post
title: "AI議事録に渡すデータの整理 — 音声・資料・参加者情報をそろえる手順"
description: "AI議事録の精度は入力データで決まります。会議の目的、音声と文字起こし、配布資料と参加者名、伏せる情報、議題ごとの区切りを渡す前に整理する手順をまとめます。"
category: ai
translation_key: ai-minutes-data-prep
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52188.svg
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2FIC%E3%83%AC%E3%82%B3%E3%83%BC%E3%83%80%E3%83%BC%2F&ut=eyJwYWdlIjoidXJsIiwidHlwZSI6InRleHQiLCJjb2wiOjF9"
affiliate_advertiser: "楽天市場"
---

会議の音声や資料をそのままAI議事録に渡すと、要点がぼやけたり、話していない内容が補われたりします。AI議事録の出来は、要約の指示よりも入力データで大きく変わります。ここでは、会議の前後にそろえておきたいデータと、渡す前に見直す順番を整理します。

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="AI議事録に渡すデータは目的と議題、音声と原稿、資料と参加者、伏せる情報と区切りを順に整理する">
<defs><marker id="arr-ai-minutes-data-prep" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. 目的と議題</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-ai-minutes-data-prep)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. 音声と原稿</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-ai-minutes-data-prep)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. 資料・参加者</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-ai-minutes-data-prep)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. 伏せる・区切る</text>
</svg>
<figcaption>目的から順にデータをそろえ、最後に個人情報を伏せて議題ごとに区切ります。</figcaption>
</figure>

## 先に「何を残すか」を決める

AIに渡す前に、会議の目的と、残したいものを一行で決めます。決定事項なのか、ToDoなのか、議論の流れなのか、発言の原文なのかで、必要なデータは変わります。議題（アジェンダ）があれば、その見出しをそのまま区切りの単位にできます。参加者に「この会議はAIで記録します」と伝えておくことも、後の確認を減らします。会議ごとの向き不向きは[AI議事録の使い分け](/sns-affiliate-loop/2026/12/15/ai-minutes-when-to-use/)で整理しています。

## 音声と文字起こしをそろえる

音声と原稿は、AI議事録の中心になるデータです。Google Meetのヘルプでは、文字起こしに含まれるのは会議で話された言葉だけで、チャットの発言は含まれないとされています。文字起こしは主催者のGoogle Driveに保存され、一時停止はできず、開始するたびに別のファイルが作られます。長い会議ほど処理に時間がかかる点も案内されています。

録画には8時間の上限があり、キャプションを一緒に保存することもできます。そのため、会議が途中で切れたり、複数のファイルに分かれたりしたときは、時刻と議題のメモを添えて前後関係を補います。聞き取りにくい箇所には印を付け、必要なら配布資料で内容を確かめておきます。

## 資料と参加者名を先に渡す

議事録の誤りは、固有名詞や略語の聞き間違いから生まれがちです。配布資料、議題、参加者の名前と役割、社内でしか通じない略語の意味を、音声と一緒に渡しておくと、AIが文脈を取り違えにくくなります。表やグラフは形が崩れることがあるため、要点だけを文章で抜き出すと扱いやすくなります。ファイル名にも日付と会議名を入れ、後から対応関係をたどれるようにします。

## 個人情報と機密情報を除く

録音や文字起こしには、同意と共有範囲の確認が要ります。氏名や連絡先、健康、評価など、要約に不要な情報は伏せるか削ります。個人情報の扱いが不安なときは、個人情報保護委員会が公開しているガイドライン（通則編など）を確認します。

外部のAIサービスに渡す場合は、学習に使われるか、保存期間はどうかも確認します。OpenAIの法人向け説明では、既定では顧客データをモデルの学習に使わず、Enterpriseなどの一部プランでは保持期間を選べるとされています。ただし個人向けと法人向け、プランによって条件は異なるので、契約内容と自社のルールを照らし合わせます。

## 長い会議は議題で区切る

全部を一度に渡すと、要点が前後で混ざることがあります。議題ごとに分割し、各区切りの先頭に「日時・議題・参加者・資料名」を書きます。区切りごとに「決定事項だけ」「ToDoだけ」と頼み、全体の要約は最後にまとめると、結果を確認しやすくなります。AIには「資料にないことは補わない」「不明な点は不明と書く」と伝えておきます。

## 渡す前のチェックリスト

| 項目 | 確認すること |
| --- | --- |
| 目的 | 何を残す会議か、成果物が決まっているか |
| 音声・原稿 | 欠けた部分や複数ファイル、聞き取りにくい箇所の印 |
| 資料・名前 | 配布資料、参加者名、略語の意味 |
| 機密 | 同意、伏せる情報、保存期間と共有範囲 |
| 区切り | 議題ごとの分割と、各区切りの見出し |
| 指示 | データと指示を分け、出力の形式を指定する |

渡した後も、固有名詞や数値は人が照合します。原稿を直すときの手順は[AI文字起こしの原稿を直すときの確認](/sns-affiliate-loop/2026/12/15/ai-transcript-proofread-check/)、議事録全体の確認項目は[AI議事録を仕事で使うチェックリスト](/sns-affiliate-loop/2026/12/13/ai-meeting-minutes-checklist/)にまとめています。

## まとめ

- 目的と成果物を先に決め、議題を見出しの単位にする
- 文字起こしは複数ファイルになりうるので、時刻と議題で前後を補う
- 資料・参加者名・略語を渡し、固有名詞の誤りを減らす
- 個人情報は伏せ、外部サービスの学習利用と保存期間を確認する
- 長い会議は区切り、不明点は不明と書くよう指示する

あわせて読みたい: [AI翻訳に渡すデータの整理 — 原文・用語・記号を整える手順](/sns-affiliate-loop/2026/12/15/ai-translation-data-prep/)

## 参考資料

- Google Meet ヘルプ「Use Transcripts with Google Meet」: [ページ](https://support.google.com/meet/answer/12849897) (確認日: 2026-12-15)
- Google Meet ヘルプ「Record a video meeting」: [ページ](https://support.google.com/meet/answer/9308681) (確認日: 2026-12-15)
- OpenAI「Enterprise privacy at OpenAI」: [ページ](https://openai.com/enterprise-privacy/) (確認日: 2026-12-15)
- 個人情報保護委員会「個人情報保護法等」: [ページ](https://www.ppc.go.jp/personalinfo/) (確認日: 2026-12-15)
