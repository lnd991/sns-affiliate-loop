---
layout: post
title: "キーボード入力が遅れる・勝手に繰り返すとき — 接続から順に切り分ける"
description: "キーボード入力が遅れる、勝手に繰り返すときに、接続と電池、リピート設定、ポートや別のキーボードでの切り分け、ドライバーの順で確認する手順を整理します。"
category: device
translation_key: keyboard-input-lag
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52001.svg
affiliate: true
affiliate_link: "https://yahoo.jp/rgv2rw"
affiliate_advertiser: "Yahoo!ショッピング"
---

キーボードを打つと反応が遅れたり、同じ文字が勝手に繰り返されたりするとき、原因はキーボード本体の故障とは限りません。接続が不安定、キーリピートの設定、干渉や電池の消耗がよくある理由です。負担の少ない順に確認します。

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="キーボード入力の遅れは接続と電池、リピート設定、別ポートでの確認、ドライバーの順に確認する">
<defs><marker id="arr52001" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. 接続・電池</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr52001)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. リピート設定</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr52001)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. 別ポート・別機</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr52001)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. ドライバー</text>
</svg>
<figcaption>まず接続まわりを見て、直らなければ設定と機器側へ進みます。</figcaption>
</figure>

## 接続と電池を確認する

有線ならケーブルがしっかり挿さっているか、途中で断線しそうな折れがないかを見ます。ワイヤレスなら電池残量と、レシーバーがPC本体に近い位置にあるかを確認します。USBハブ経由で不安定になることがあるため、一度ハブを外して直接つないでみます。Microsoftのサポートも、マウスとキーボードの不具合では接続の見直しを早い段階の確認に挙げています。

## キーリピートの設定を見る

キーを押し続けると文字が繰り返される速度と、繰り返しが始まるまでの待ち時間は、Windowsの設定で調整できます。「設定」→「アクセシビリティ」→「キーボード」でフィルター キーなどの補助機能がオンになっていないかも確認します。勝手に繰り返す場合は、キーの間にゴミが挟まっていることもあります。電源を切ってから、キーボードを軽く振ってゴミを落とします。

## 別のポート、別のキーボードで比べる

症状が出ているキーボードを別のUSBポートにつなぐ、可能なら別のPCにつなぐ、といった切り分けをします。逆に、別のキーボードを今のPCにつないで同じ症状が出るかも見ます。Microsoftの「Windows keyboard tips and tricks」でも、問題の切り分けには別の機器での確認が有効とされています。特定のキーだけ反応がおかしい場合は、そのキーだけの不具合も考えられます。

## 症状から切り分ける

| 症状 | 疑う場所 | 確認すること |
| --- | --- | --- |
| 全体的に遅れる | 接続・電池 | 抜き差し、電池交換、レシーバーの位置 |
| 文字が繰り返す | リピート設定・ゴミ | リピート設定、キーの間のゴミ |
| ハブ経由だけおかしい | ハブ・ポート | ハブを外す、別のポートに変える |
| 特定のキーだけだめ | キー本体 | 別のPCでも再現するか確認する |

## ドライバーと最後の確認

デバイス マネージャーでキーボードに警告マークがないかを見ます。ワイヤレスキーボードはBluetoothのペアリングを一度解除してつなぎ直すと直ることがあります。MicrosoftのBluetoothサポートも、接続が不安定なときの再ペアリングを案内しています。ここまでで直らない場合は、キーボードが故障している可能性も考え、メーカーのサポートに相談します。

## まとめ

- 接続の緩み、電池、ハブ経由かどうかを最初に確認する
- キーリピートやフィルター キーの設定、キーの間のゴミを見る
- 別のポートや別のPCで症状が再現するか比べる
- 直らないときはドライバーとBluetoothの再接続を確認し、最後はメーカーに問い合わせる

周辺機器の選び方は[在宅ワークの周辺機器選び](/sns-affiliate-loop/2026/12/09/iteration-105-home-office-peripherals/)、PC自体の手入れは[在宅ワークPCのメンテナンス](/sns-affiliate-loop/2026/12/09/iteration-079-home-office-pc-maintenance/)も参考にしてください。

あわせて読みたい: [モニターの接続が切れるときの切り分け — 一瞬消える・繰り返す場合の確認順](/sns-affiliate-loop/2026/12/15/monitor-connection-drops/)

この記事にはアフィリエイト広告を含みます。

## 参考資料

- Microsoft サポート「Mouse and keyboard problems in Windows」: [ページ](https://support.microsoft.com/en-us/windows/hardware/input-devices/mouse-and-keyboard-problems-in-windows) (確認日: 2026-12-15)
- Microsoft サポート「Windows keyboard tips and tricks」: [ページ](https://support.microsoft.com/en-us/windows/hardware/input-devices/windows-keyboard-tips-and-tricks) (確認日: 2026-12-15)
- Microsoft サポート「Fix Bluetooth problems in Windows」: [ページ](https://support.microsoft.com/en-us/windows/hardware/bluetooth/fix-bluetooth-problems-in-windows) (確認日: 2026-12-15)
