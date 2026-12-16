---
layout: post
title: "マウスカーソルが勝手に動くとき — センサーと設定から順に確認する"
description: "マウスカーソルが勝手に動くときに、マウスの置き場所とセンサー、電源と接続、マウス設定、別機器での切り分けの順で確認します。"
category: device
translation_key: mouse-pointer-drift
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-53002.svg
affiliate: true
affiliate_link: "https://yahoo.jp/rgv2rw"
affiliate_advertiser: "Yahoo!ショッピング"
---

手を離しているのにカーソルが少しずつ動くときは、センサー面の問題や設定の影響が疑われます。故障と判断する前に、置き場所、電源と接続、マウスの設定という順で軽い確認をします。

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="マウスカーソルが勝手に動くときは置き場所、電源・接続、設定、切り分けの順に確認する">
<defs><marker id="arr53002" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. 置き場所</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr53002)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. 電源・接続</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr53002)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. マウス設定</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr53002)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. 切り分け</text>
</svg>
<figcaption>センサーに近い順から確認すると、設定の問題と機器の問題を分けやすくなります。</figcaption>
</figure>

## 置き場所とセンサー面を見る

光学式マウスは、光沢の強い面やガラスの上で誤作動することがあります。マウスパッドなど、表面が均一な場所に置き直して、手を離した状態で数分観察します。裏面のセンサー付近にほこりや髪の毛が付いていないか、電源を切って目視で確認します。水洗いはしません。

ノートPCでは、タッチパッドに手のひらや袖が触れている場合もカーソルが動きます。タイピング中かどうかで症状が変わるかを見ます。

## 電源と接続を確認する

無線マウスは電池残量が少ないと挙動が不安定になることがあります。電池の交換や充電、電源スイッチの状態を確認します。レシーバーを使う場合はUSBポートを変え、ハブ経由をやめてPC本体に直接挿します。Bluetoothマウスは接続が不安定でないか見直し、ペアリングし直します。

## マウスの設定を見る

Windowsの「設定」→「Bluetoothとデバイス」→「マウス」でポインター速度を確認し、「ポインターの精度を高める」にチェックが入っている場合は外して比べます。Microsoftの「Change mouse settings」でも、マウスの設定変更手順が案内されています。タッチパッド側の設定で感度が高すぎないかも合わせます。

## 症状から切り分ける

| 症状 | 疑う場所 | 確認すること |
| --- | --- | --- |
| 置き場所を変えると直る | センサー面 | パッド、光沢面を避ける |
| タイピング中だけ動く | タッチパッド | 手のひらの接触、感度 |
| 電池交換で直る | 電源 | 残量、充電、スイッチ |
| どのマウスでも動く | PC側の設定 | ポインター設定、ドライバー |

## 別マウスで切り分ける

別のマウスを接続しても同じ症状が出る場合はPC側の設定やドライバーを、そのマウスだけなら機器側を疑います。Microsoftの「Mouse and keyboard problems in Windows」では、接続の確認やドライバーの更新が案内されています。Windows Updateで推奨ドライバーを確認し、直らなければメーカーに相談します。

## まとめ

- 光沢面を避け、センサー面の汚れと置き場所を確認する
- 電池残量、レシーバーのポート、Bluetoothの接続を見直す
- ポインター速度と精度を高める設定をオフにして比べる
- 別マウスで切り分け、PC側か機器側かを決めてから相談する

周辺機器選びは[在宅ワークの周辺機器選び](/sns-affiliate-loop/2026/12/09/iteration-105-home-office-peripherals/)、PC側の確認は[在宅ワークPCのメンテナンス](/sns-affiliate-loop/2026/12/09/iteration-079-home-office-pc-maintenance/)も参考にしてください。

あわせて読みたい: [スマホの画面が勝手に暗くなるとき — 自動調整と温度から確認する](/sns-affiliate-loop/2026/12/15/smartphone-auto-brightness-trouble/)

この記事にはアフィリエイト広告を含みます。

## 参考資料

- Microsoft サポート「Mouse and keyboard problems in Windows」: [ページ](https://support.microsoft.com/en-us/windows/hardware/input-devices/mouse-and-keyboard-problems-in-windows) (確認日: 2026-12-15)
- Microsoft サポート「Change mouse settings」: [ページ](https://support.microsoft.com/en-us/windows/hardware/input-devices/change-mouse-settings) (確認日: 2026-12-15)
- Microsoft サポート「Fix Bluetooth problems in Windows」: [ページ](https://support.microsoft.com/en-us/windows/hardware/bluetooth/fix-bluetooth-problems-in-windows) (確認日: 2026-12-15)
