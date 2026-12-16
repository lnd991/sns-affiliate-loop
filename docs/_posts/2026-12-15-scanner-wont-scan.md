---
layout: post
title: "スキャナが読み取らないとき — 電源・接続・アプリの順に確認する"
description: "スキャナが読み取らないときに、電源と接続、Windowsへのスキャナの追加、読み取りアプリの選択、原稿とふたの状態の順で切り分ける手順を整理します。"
category: device
translation_key: scanner-wont-scan
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-56033.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=%E3%82%B9%E3%82%AD%E3%83%A3%E3%83%8A%E3%83%BC&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

スキャナで読み取りが始まらないとき、原因はスキャナ本体とは限りません。電源が入っていない、PCに機器として追加されていない、読み取りアプリが選ばれていない、のどれかであることが多くあります。負担の少ない順に確認します。

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="スキャナが読み取らないときは電源と接続、スキャナの追加、アプリの選択、原稿とふたの順に確認する">
<defs><marker id="arr52005" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. 電源・接続</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr52005)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. スキャナ追加</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr52005)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. アプリの選択</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr52005)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. 原稿・ふた</text>
</svg>
<figcaption>まず機器がPCから見えているかを確認し、次にアプリ側を見ます。</figcaption>
</figure>

## 電源と接続を確認する

スキャナの電源が入っているか、USBケーブルやLANケーブルが外れていないかを見ます。無線接続の場合は、スキャナとPCが同じネットワークにあるかを確認します。複合機では、プリンターとしては認識されているのにスキャナとして追加されていないことがあります。Microsoftのサポートでも、スキャナの追加前に電源と接続の確認が案内されています。USBハブ経由の場合は、一度直接つないでみます。

## Windowsにスキャナを追加する

「設定」→「Bluetooth とデバイス」→「プリンターとスキャナー」で、目的のスキャナが一覧にあるかを見ます。一覧にない場合は追加を選び、メーカー製のドライバーやアプリを入れてから再試行します。Microsoftの「Install and use a scanner in Windows」でも、Windowsへのスキャナの追加手順が案内されています。ネットワーク上のスキャナは、IPアドレスが変わると見つからなくなることがあります。

## 読み取りアプリを確認する

Windowsの「Windows Fax and Scan」やメーカー製アプリで読み取りを試します。アプリによっては、使うスキャナを個別に選ぶ設定があります。読み取り解像度が高すぎると、途中で止まるように見えることがあります。まず解像度を標準設定に戻して試し、うまくいくようなら少しずつ上げます。保存先フォルダーへの書き込み権限も見直します。

## 原稿とふたの状態を見る

原稿は読み取り面を下にして正しい位置に置きます。ADF（自動原稿送り）を使う場合は、原稿をそろえてガイドに寄せ、枚数を仕様内にします。ふたが浮いていると明るさセンサーが誤作動することがあります。ガラス面の汚れや指紋は、柔らかい布で軽く拭き取ります。厚みのある本を読み取るときは、ふたを強く押し付けないようにします。

## 症状から切り分ける

| 症状 | 疑う場所 | 確認すること |
| --- | --- | --- |
| 一覧に出てこない | 接続・追加 | 電源、ケーブル、機器の追加 |
| 読み取りが始まらない | アプリ・選択 | アプリ内のスキャナ選択、解像度 |
| 途中で止まる | 原稿・ADF | 原稿のそろえ方、ガラスの汚れ |
| プリンターは使える | スキャナ機能 | スキャナとして追加できているか |

## 直らないときの確認

ここまでで直らない場合は、別のUSBポートや別のPCで試し、ドライバーが最新かを確認します。Microsoftのプリンターサポートでも、機器が見つからないときの切り分けが案内されています。どのPCでも読み取れない場合は、スキャナ本体やADFの故障も考え、メーカーのサポートに相談します。

## まとめ

- 電源、ケーブル、ネットワーク接続を最初に確認する
- Windowsのプリンターとスキャナーの一覧に追加されているか見る
- アプリ内のスキャナ選択と解像度設定を確認する
- 原稿の置き方とADF、ガラスの汚れを見直し、直らなければメーカーに問い合わせる

PCまわりの手入れは[在宅ワークPCのメンテナンス](/sns-affiliate-loop/2026/12/09/iteration-079-home-office-pc-maintenance/)、周辺機器の選び方は[在宅ワークの周辺機器選び](/sns-affiliate-loop/2026/12/09/iteration-105-home-office-peripherals/)も参考にしてください。

あわせて読みたい: [スキャンが暗くて読み取れないときの確認 — 設定と原稿の置き方から直す](/sns-affiliate-loop/2026/12/15/scanner-contrast-dark/), [プリンターの印刷が遅いとき — キュー・接続・設定の順に確認する](/sns-affiliate-loop/2026/12/15/printer-printing-slow/)、[モニターの画面が暗いまま戻らないとき — 明るさ設定と接続から順に確認する](/sns-affiliate-loop/2026/12/15/monitor-too-dark/)

この記事にはアフィリエイト広告を含みます。

## 参考資料

- Microsoft サポート「Install and use a scanner in Windows」: [ページ](https://support.microsoft.com/en-us/windows/hardware/printer/install-and-use-a-scanner-in-windows) (確認日: 2026-12-15)
- Microsoft サポート「Fix printer connection and printing problems in Windows」: [ページ](https://support.microsoft.com/en-us/windows/hardware/printer/fix-printer-connection-and-printing-problems-in-windows) (確認日: 2026-12-15)
- Microsoft サポート「Fix printer not found and printer not recognized errors in Windows」: [ページ](https://support.microsoft.com/en-us/windows/hardware/printer/fix-printer-not-found-and-printer-not-recognized-errors-in-windows) (確認日: 2026-12-15)
