---
layout: post
title: "AIで日程調整の下書きを作るときの確認 — 条件と送信前チェック"
description: "AIに日程調整の文面や候補時刻の下書きを作ってもらうときに、条件の整理、事実確認、個人情報の扱い、送信前の最終確認を順に整理します。"
category: ai
translation_key: ai-schedule-coordination
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-53031.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=%E3%83%8E%E3%83%BC%E3%83%88%E3%83%91%E3%82%BD%E3%82%B3%E3%83%B3&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

日程調整は、AIに下書きを作らせると速くなりますが、相手の都合や会議室の空きまでAIが知っているとは限りません。条件を渡して下書きを作り、送信前に人間が事実を照合する手順を分けると、行き違いを減らせます。

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="日程調整の下書きは、条件を書く、候補を出す、事実を照合、送信前に確認の順に進める">
<defs><marker id="arr53031" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. 条件を書く</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr53031)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. 候補の下書き</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr53031)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. 事実を照合</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr53031)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. 送信前確認</text>
</svg>
<figcaption>AIは文面の下書き役にし、時刻の成否は自分のカレンダーで確認します。</figcaption>
</figure>

## 条件を先にメモしてから渡す

最初に、期間、所要時間、相手と自分のタイムゾーン、避けたい時間帯、会議の目的を短くメモします。AIに条件なしで「候補を出して」と頼むと、もっともらしい時刻が返ってきても、予定と重なっていることがあります。条件を先に書いておくと、下書きの比較もしやすくなります。

## 候補時刻と文面の下書きを作る

候補は3件程度に絞り、理由（午前中が希望、移動時間が必要など）も一緒に書いてもらいます。メールやメッセージの文面は、相手への配慮と締切日の表現だけを整える用途に限定します。Google カレンダー ヘルプの「Get started with Google Calendar」でも、予定の作成や共有が基本手順として案内されています。カレンダーへの登録は、最終候補が決まってから行います。

## 事実確認を送信前に行う

AIが出した日付と曜日、祝日、相手の参加可否、会議室やリンクの有無は、必ず自分の情報で照合します。特に曜日と日付の組み合わせは、生成時にずれることがあるため、カレンダー画面と並べて確認します。「先方に確認済み」という前提をAIが書いていても、それは確認した事実にはなりません。

## 個人情報と社内情報を入れない

住所、電話番号、社内会議の議事内容、未公開の案件名などは、プロンプトに入力しないのが原則です。下書きに必要なのは、相手の氏名や部署など、相手自身がすでに知っている範囲に限ります。共有用のファイルを作った場合は、リンクの公開範囲も送信前に見直します。

## 状況別に直す場所を変える

| 状況 | 疑う場所 | 確認すること |
| --- | --- | --- |
| 候補時刻が重なる | 条件の渡し方 | 空き時間と所要時間を書き直す |
| 曜日がずれている | AIの生成結果 | カレンダーで日付と曜日を照合 |
| 相手の都合とずれ | 前提情報 | 確認済みか、希望かを見分ける |
| 文面が強すぎる | 表現の下書き | 締切と依頼の言い方を整える |

## まとめ

- 期間、所要時間、避ける時間帯などの条件を先にメモする
- AIには候補時刻と文面の下書きだけを作らせる
- 日付・曜日・参加者は自分のカレンダーと情報源で照合する
- 個人情報や社内情報は入力せず、送信前に公開範囲を再確認する

学習計画と日程の組み立ては[在宅ワークの学習計画](/sns-affiliate-loop/2026/12/09/iteration-140-home-office-learning-plan/)、文章の見直しは[AIライティング推敲チェックリスト](/sns-affiliate-loop/2026/12/13/ai-writing-revision-checklist/)も参考にしてください。

この記事にはアフィリエイト広告を含みます。

## 参考資料

- Google カレンダー ヘルプ「Get started with Google Calendar」: [ページ](https://support.google.com/calendar/answer/2465776) (確認日: 2026-12-15)
- Google Drive ヘルプ「Share and manage access to files and folders in Google Drive」: [ページ](https://support.google.com/drive/answer/2494822) (確認日: 2026-12-15)
- Google Meet ヘルプ「Fix audio issues in Google Meet」: [ページ](https://support.google.com/meet/answer/10620276) (確認日: 2026-12-15)
