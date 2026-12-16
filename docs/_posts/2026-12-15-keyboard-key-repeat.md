---
layout: post
title: "キーボード入力が繰り返されるとき — リピート設定とキーの詰まりから確認する"
description: "キーボード入力が勝手に繰り返されるときに、症状の分け方、キーリピート設定、キーの状態と接続、ドライバーの順で確認する手順を整理します。"
category: device
translation_key: keyboard-key-repeat
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-53001.svg
affiliate: true
affiliate_link: "https://yahoo.jp/rgv2rw"
affiliate_advertiser: "Yahoo!ショッピング"
---

1回だけ押したはずの文字が「あああ」のように続くとき、キーの故障と決めつけなくても切り分けられます。押している間だけ繰り返す場合と、離しても続く場合では見る場所が変わります。軽い確認から順に試します。

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="キーボード入力が繰り返されるときは症状、リピート設定、キーと接続、ドライバーの順に確認する">
<defs><marker id="arr53001" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. 症状を分ける</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr53001)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. リピート設定</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr53001)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. キー・接続</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr53001)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. ドライバー</text>
</svg>
<figcaption>症状を先に分けると、設定で直る場合と機器側の問題を早く見分けられます。</figcaption>
</figure>

## まず症状を分ける

メモ帳などで、同じキーを軽く1回押して離す動作を繰り返します。離した後も文字が増えるのか、指が触れている間だけ増えるのか、特定のキーだけか、どのキーでも起こるかをメモします。アプリによってだけ起こる場合は、そのアプリ側の入力処理も疑う材料になります。

## キーリピートの設定を見る

キーを押し続けると文字が繰り返される速さは、コントロールパネルの「キーボード」で「キーのリピートの遅延」と「リピートの速度」を調整できます。遅延が短い設定では、短く押したつもりでも繰り返されやすくなります。設定を少し戻して再確認します。

「設定」→「アクセシビリティ」→「キーボード」で「フィルターキー」がオンになっていないかも見ます。意図せずオンになった場合は、短い入力の扱いが変わることがあります。変更したら、もう一度同じ入力で比べます。

## キー自体と接続を確認する

特定のキーだけ繰り返す場合は、そのキーに食べかすやほこりが挟まっていないか、押した後に戻りが悪いかを目視します。電源を切った状態でメーカーの案内に従う範囲で掃除し、水分を直接吹き付けません。有線は抜き差しし、無線は電池残量と再接続、別ポートを試します。別のキーボードでも再現するかで、PC側か機器側かを分けられます。

## 症状から切り分ける

| 症状 | 疑う場所 | 確認すること |
| --- | --- | --- |
| 離しても増え続ける | キー・接続 | 別キーボード、抜き差し、再接続 |
| 触れている間だけ増える | リピート設定 | 遅延と速度、フィルターキー |
| 特定のキーだけおかしい | キー自体 | 目視、汚れ、戻りの悪さ |
| どのキーでもおかしい | 接続・ドライバー | 別ポート、Windows Update |

## ドライバーと再起動を確認する

キーボードは多くの場合OS標準のドライバーで動き、Microsoftも「Mouse and keyboard problems in Windows」で接続とドライバー更新を案内しています。Windows Updateで推奨ドライバーを確認し、Bluetoothキーボードはペアリングし直します。直らない場合は、交換用のキーボードで切り分けたうえでメーカーに相談します。

## まとめ

- 離しても続くか、触れている間だけかで症状を分ける
- キーリピートの遅延・速度とフィルターキーの設定を見る
- 特定キーなら汚れと戻り、全体なら接続と別キーボードを確認する
- 設定と接続で直らないときはドライバーを確認し、メーカーに相談する

周辺機器全体の見直しは[在宅ワークの周辺機器選び](/sns-affiliate-loop/2026/12/09/iteration-105-home-office-peripherals/)、PC側の手入れは[在宅ワークPCのメンテナンス](/sns-affiliate-loop/2026/12/09/iteration-079-home-office-pc-maintenance/)も参考にしてください。

この記事にはアフィリエイト広告を含みます。

## 参考資料

- Microsoft サポート「Mouse and keyboard problems in Windows」: [ページ](https://support.microsoft.com/en-us/windows/hardware/input-devices/mouse-and-keyboard-problems-in-windows) (確認日: 2026-12-15)
- Microsoft サポート「Windows keyboard tips and tricks」: [ページ](https://support.microsoft.com/en-us/windows/hardware/input-devices/windows-keyboard-tips-and-tricks) (確認日: 2026-12-15)
- Microsoft サポート「Automatically get recommended and updated hardware drivers」: [ページ](https://support.microsoft.com/en-us/windows/hardware/drivers/automatically-get-recommended-and-updated-hardware-drivers) (確認日: 2026-12-15)
