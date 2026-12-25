---
layout: post
title: "モニターの電源が入らないとき — 電源ケーブルと入力切替から確認する"
description: "モニターの電源ランプが点かないときに、電源ケーブルとコンセント、映像ケーブルと入力切替、別のPCや端子での確認、画面が真っ黒なままの場合の順で切り分ける手順を整理します。"
category: device
translation_key: monitor-no-power
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52008.svg
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2F%E3%83%A2%E3%83%8B%E3%82%BF%E3%83%BC%2F&ut=eyJwYWdlIjoidXJsIiwidHlwZSI6InRleHQiLCJjb2wiOjF9"
affiliate_advertiser: "楽天市場"
---

モニターの電源が入らないとき、モニター本体の故障とは限らず、電源ケーブルの緩みや入力切替の不一致であることが多くあります。まず電源ランプの状態を見て、ケーブルを挿し直します。画面そのものではなく、接続側の問題を負担の少ない順に確認します。

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="モニターの電源が入らないときは電源ケーブル、入力切替、別端子と別PC、ランプの状態の順に確認する">
<defs><marker id="arr52008" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. 電源ケーブル</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr52008)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. 入力切替</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr52008)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. 別端子・別PC</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr52008)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. ランプの状態</text>
</svg>
<figcaption>ランプが点くかどうかで、電源の問題か映像信号の問題かを分けます。</figcaption>
</figure>

## 電源ケーブルとコンセントを確認する

モニター本体とコンセントの両方で、電源ケーブルが奥まで挿さっているかを見ます。電源タップを使っている場合は、タップのスイッチがオンか、別のコンセントでも点くか試します。ACアダプター式の機種では、アダプターのコネクタの緩みや、変換アダプターの接触不良も確認します。Microsoftの外付けモニターのサポートでも、電源とケーブルの確認が最初の手順に入っています。

## 映像ケーブルと入力切替を見る

HDMIやDisplayPortケーブルを両端とも挿し直します。モニターの入力切替が、ケーブルを挿している端子（HDMI 1など）に合っているかを確認します。入力が合っていないと「信号がありません」と表示されるか、黒画面のままになります。PC側の電源も入っているか、スリープから復帰できているかも見ます。キーボードのキーを押してスリープを解除してみます。

## 別の端子や別のPCで試す

別の映像ケーブルや、PC側の別の端子に替えて試します。可能なら別のPCやノートPCをつないで、モニターが点くか比べます。ドックやハブ経由でつないでいる場合は、一度モニターを直接PCにつなぎ直します。Microsoftの「Troubleshooting blank screens in Windows」でも、ケーブルと接続先を変えた確認が案内されています。別のPCでも点かない場合は、モニター側の可能性が高まります。

## 症状から切り分ける

| 症状 | 疑う場所 | 確認すること |
| --- | --- | --- |
| 電源ランプが点かない | 電源ケーブル・コンセント | 両端の挿し直し、別のコンセント |
| ランプは点くが画面が出ない | 入力切替・映像ケーブル | 入力ポートの選択、ケーブルの挿し直し |
| 信号がありませんと出る | 入力の不一致 | モニターの入力をケーブルに合わせる |
| どのPCでも点かない | モニター本体 | アダプターや内部電源の故障を検討する |

## ランプの点滅とメーカーへの相談

電源ランプが点滅繰り返すだけ、といった場合は台数固有の異常を示していることがあります。取扱説明書のランプの意味を確認します。別のPCでも表示されない、異音や焦げたにおいがある場合は使用を控え、メーカーのサポートに相談します。Microsoftの外付けモニターのサポートでも、ケーブルを替えても直らない場合はメーカーへの問い合わせが案内されています。

## まとめ

- 電源ケーブルを両端で挿し直し、コンセントとタップのスイッチを確認する
- モニターの入力切替が映像ケーブルの端子に合っているか見る
- ケーブルや端子を変え、別のPCでも表示されるか比べる
- どのPCでも点かない場合はモニター本体の故障を考え、メーカーに問い合わせる

モニターの確認項目は[モニター導入前のチェックリスト](/sns-affiliate-loop/2026/12/11/monitor-checklist/)、周辺機器の選び方は[在宅ワークの周辺機器選び](/sns-affiliate-loop/2026/12/09/iteration-105-home-office-peripherals/)も参考にしてください。

あわせて読みたい: [モバイルモニターの電源をどう確保するか](/sns-affiliate-loop/2026/12/15/mobile-monitor-power/)

## 参考資料

- Microsoft サポート「Troubleshoot external monitor connections in Windows」: [ページ](https://support.microsoft.com/en-us/windows/hardware/display-graphics/troubleshoot-external-monitor-connections-in-windows) (確認日: 2026-12-15)
- Microsoft サポート「Troubleshooting blank screens in Windows」: [ページ](https://support.microsoft.com/en-us/windows/hardware/display-graphics/troubleshooting-blank-screens-in-windows) (確認日: 2026-12-15)
