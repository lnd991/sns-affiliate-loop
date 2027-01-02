---
layout: post
title: "マウス接続が3回切れたら、方式ごとに原因を絞る"
description: "マウスの接続が切れるときに、切れ方（すぐ戻る・戻らない・スリープ後だけ）と接続方式（有線・レシーバー・Bluetooth）から原因を絞る確認手順を整理します。"
category: device
translation_key: mouse-connection-drops
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-56036.svg
affiliate: true
affiliate_link: "https://yahoo.jp/rgv2rw"
affiliate_advertiser: "Yahoo!ショッピング"
---

マウスが突然止まる。切れたまま戻らない。スリープ復帰後だけ切れる。同じ「接続が切れる」でも原因は違います。買い替える前に、切れ方と接続方式から絞ります。

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="切れ方、接続方式、省電力、別ポートの順に確認する">
<defs><marker id="arr-mouse-connection-drops" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. 切れ方を記録</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-mouse-connection-drops)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. 接続方式を確認</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-mouse-connection-drops)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. 省電力を見る</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-mouse-connection-drops)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. 別ポート・別PC</text>
</svg>
<figcaption>記録してから、接続方式ごとに確認します。</figcaption>
</figure>

## まず切れ方を記録する

記録するのは、切れた時刻と復帰までの時間、戻るか戻らないか、スリープ後だけか、同じポートで他の機器も切れるか、です。Bluetoothマウスは8〜10分無操作で休止し、再開まで数秒かかることがあります。これは仕様なので、復帰時間が当てはまるか確認します。

## 接続方式で見る場所を分ける

| 接続方式 | よくある切れ方 | 最初に見る場所 |
| --- | --- | --- |
| 有線 | 動かすと切れる | ケーブル、ポート、ハブ |
| レシーバー | 離すと切れる | 位置、干渉、電池 |
| Bluetooth | スリープ後に切れる | 電池、省電力、ペアリング |

有線はハブを外し、本体の別ポートへ直接つなぎます。ハブ経由で切れるときは[USBハブ経由で機器が切れるときの確認](/sns-affiliate-loop/2026/12/15/usb-hub-device-drop/)も参考に。レシーバーは机の下やPCの裏を避け、遮へいの少ない位置へ。Bluetoothはペアリングを削除してやり直すのも有効です。なお、BluetoothはマウスとPCが直接ペアリングするのに対し、レシーバーは挿したUSB端子とマウスがつながります。そのため、Bluetooth側の省電力設定やペアリングのやり直しは、レシーバー接続の切り分けには関係しません。

## Bluetoothの切断を確認する

Microsoftは原因として省電力設定、古いドライバー、一時的な不具合を挙げています。

1. 電池残量とBluetoothのオンを確認する
2. バッテリー節約機能を一度オフにする
3. デバイスマネージャーのBluetoothデバイスの「電源管理」タブで、節電のための電源オフ許可を外す
4. `services.msc` の「Bluetooth サポート サービス」を再起動する
5. Bluetoothドライバーを更新する

一覧に出ないときは、ペアリングボタンを5〜7秒押し、ランプの点滅を見ます。点滅しなければ電池を疑います。3回点滅して消えるなら、近くの別PCと接続済みです。そのPCで登録を削除してからやり直します。

## USBポートと干渉を見直す

省電力設定で接続が切られることもあります。ハブ経由なら外して本体ポートで比べます。USBポートは、キーボードなど他の機器が安定しているポートと比べると違いが分かりやすいです。シールドされていないUSB機器、特にUSB 3.0ポートの機器はBluetoothと干渉することがあります。Windowsの更新も行います。古い、または互換性のないドライバーは接続問題のよくある原因です。

## 直らないときは切り分ける

- 別のマウスを同じPCで試す → 出ればPC側
- 同じマウスを別のPCで試す → 出ればマウス側
- ハブ経由と直接を比べる → 差があればハブ

途中では、試したことと結果をセットで記録します。「ハブ経由で切れたが、本体ポートでは切れない」「電池交換後も同じ時刻に切れる」のように残すと、マウス側かPC側かの判断がぶれません。

どのPCでも同じならマウス本体を疑い、メーカーに相談します。同じPCで別のマウスも切れるなら、USBポートやBluetoothアダプター、ドライバーを確認します。認識されないときは[マウスが認識されないときの確認順](/sns-affiliate-loop/2026/12/15/mouse-not-detected/)、カーソルが飛ぶときは[マウスが途切れる・カーソルが飛ぶとき](/sns-affiliate-loop/2026/12/15/mouse-disconnects/)も参考に。

## まとめ

- 切れ方を記録してから確認する
- 接続方式ごとに見る場所を分ける
- 別のマウス・別のPC・ハブの有無で切り分ける

## あわせて読みたい

- [Wi-Fiが切れるのは1台だけ？全部かで原因が変わる](/sns-affiliate-loop/2026/12/15/iteration-147-device-wifi-drops/)
- [マイクが切れるのはUSBか省電力か、切れ方で切り分ける](/sns-affiliate-loop/2026/12/15/microphone-connection-drops/)
- [ヘッドセットが切れる原因、接続方式2つで切り分ける](/sns-affiliate-loop/2026/12/15/headset-connection-drops/)

## 参考資料

- Microsoft サポート「Windows で Bluetooth が断続的に切断する」: [ページ](https://support.microsoft.com/ja-jp/windows/hardware/bluetooth/bluetooth-keeps-disconnecting-in-windows) (確認日: 2026-12-15)
- Microsoft サポート「Surface マウスまたはキーボードの問題のトラブルシューティング」: [ページ](https://support.microsoft.com/topic/5afe478d-6402-d72b-93b9-e4235fd5c4cd) (確認日: 2026-12-15)
- Microsoft サポート「Windows で Bluetooth デバイスをペアリングする」: [ページ](https://support.microsoft.com/ja-jp/windows/hardware/bluetooth/pair-a-bluetooth-device-in-windows) (確認日: 2026-12-15)
