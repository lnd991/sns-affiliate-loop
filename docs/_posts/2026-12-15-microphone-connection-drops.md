---
layout: post
title: "マイクが切れるのはUSBか省電力か、切れ方で切り分ける"
description: "会議中にマイクだけ切れる、スリープ復帰後に使えなくなるといった症状を、切れ方の記録、接続方式、Windowsの省電力とドライバー、アプリ設定の順に切り分ける手順を整理します。"
category: device
translation_key: microphone-connection-drops
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52010.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=%E3%83%9E%E3%82%A4%E3%82%AF&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

会議中にマイクだけが使えなくなる。スリープから戻すと入力が消える。同じ「接続が切れる」でも、ケーブル、USBの省電力、Bluetooth、アプリの取り合いで原因は違います。買い替える前に、切れ方の記録から順に絞ります。

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="マイクの接続が切れるときは切れ方の記録、接続方式、省電力設定、アプリと別機器の順に切り分ける">
<defs><marker id="arr-microphone-connection-drops" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. 切れ方を記録</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-microphone-connection-drops)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. 接続方式</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-microphone-connection-drops)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. 省電力設定</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-microphone-connection-drops)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. アプリ・機器</text>
</svg>
<figcaption>切れ方を記録してから、接続方式ごとに確認し、最後にアプリと機器を分けます。</figcaption>
</figure>

## まず切れ方をメモする

最初に症状を言葉にします。切れた時刻と復帰までの時間、勝手に戻るか、会議中だけか、スリープ後だけか、マイクだけか音声全体かを書き出します。

- 無操作のあとに切れる → 省電力でデバイスが止められている可能性
- 話している途中で切れる → ケーブルや端子、負荷の影響
- アプリを切り替えると切れる → 複数アプリの取り合い

再現する操作を書くと、変更を1つずつ試して効果を比べられます。

## 接続方式で見る場所を分ける

| 接続方式 | よくある切れ方 | 最初に見る場所 |
| --- | --- | --- |
| USB・USB-C | ケーブルやハブが動くと切れる | ポート、ケーブル、ハブ |
| 3.5mm | プラグの角度で切れる、片側だけ | 差し込み、延長、変換アダプター |
| Bluetooth | 離すと切れる、スリープ後に切れる | 省電力、ドライバー、接続先 |

3.5mmは最後まで差し込み、延長や変換アダプターを外した状態とも比べます。Microsoftの案内では、ピンクがマイク入力、緑が音声出力です。Bluetoothは一度削除して追加し直します。

## USBはポートとハブを疑う

USB接続なら、まずハブを外して直結します。給電不足やポートの不調で、マイクだけが落ちることがあります。別のUSBポート、できればPC背面の直結ポートで試し、ケーブルも替えて比べます。同じハブの他の機器も同時に切れるなら、ハブ側の問題です。詳しくは[USBハブ経由で機器が切れるときの確認](/sns-affiliate-loop/2026/12/15/usb-hub-device-drop/)。

## Windowsの省電力とドライバーを確認する

スリープ復帰後や無操作後に切れる場合は、省電力を疑います。MicrosoftはBluetooth切断の原因として、省電力設定、古いドライバー、一時的な不具合を挙げています。

1. バッテリー節約機能（エナジーセーバー）を一時的にオフにする
2. デバイスマネージャーで対象の機器（マイク、USBルートハブ、Bluetooth機器など）の「プロパティ」→「電源の管理」を開き、「電源を節約するために、このデバイスをオフにできる」のチェックを外す
3. Bluetoothなら、`services.msc` で「Bluetooth サポート サービス」を再起動する
4. 音声デバイスやBluetoothのドライバーを更新する

なお、USBの選択サスペンドは既定で有効で、全体を無効にすることは推奨されていません（Microsoftのドライバー向け資料）。変更は1つずつ行い、効果がなければ戻します。

ドライバーを入れ直す場合は、デバイスマネージャーで音声デバイスを右クリックし、「デバイスのアンインストール」→「このデバイスのドライバーを削除する」にチェック→再起動します。Windowsが再インストールを試みるので、Windows Updateも確認します。

## アプリの取り合いとBluetoothを確認する

接続が続いているのに会議中だけ切れる場合は、アプリ側も見ます。

- 会議アプリの入力先が目的のマイクになっているか、ミュートでないか
- 録音アプリや別の会議アプリを同時に開いていないか
- ブラウザなら、サイトごとのマイク許可が出ているか
- サウンドの詳細設定で録音デバイスが有効か、入力音量が極端に小さくないか

Bluetoothのマイクは、ほかのPCやスマートフォンと接続されたままだと、そちらへ切り替わることがあります。使わない機器の接続を解除します。ヘッドセットでは「ヘッドセット」と「ヘッドホン」が別々に表示され、マイクを使うと通話用モードに切り替わる機種があります。この違いは[ヘッドセットの接続が切れるときの切り分け](/sns-affiliate-loop/2026/12/15/headset-connection-drops/)も参考になります。音が戻らないときは「Windows Audio」と「Windows Audio Endpoint Builder」の再起動も試します。

## 直らないときは別の機器で切り分ける

- 別のマイクを同じPCで試す → 切れなければマイク側
- 同じマイクを別のPCで試す → 切れなければPC側
- ハブ経由と直結、別のポートを比べる → 差があればハブやポート

どのPCでも切れるならマイク本体を疑い、切れ方のメモと試した手順を添えてメーカーに相談します。認識されない場合は、[マイクが認識されないときの確認順](/sns-affiliate-loop/2026/12/15/microphone-not-detected/)で入力先や許可を確認してください。

## まとめ

- 切れた時刻、復帰の仕方、アプリ、スリープの有無を記録する
- 接続方式ごとにポート・端子・Bluetoothを確認する
- 省電力、ドライバー、アプリ、Bluetooth接続先の順に見る
- 別マイク・別PC・ハブで、機器側かPC側かを分ける

## あわせて読みたい

- [ヘッドセットが切れる原因、接続方式2つで切り分ける](/sns-affiliate-loop/2026/12/15/headset-connection-drops/)
- [マウス接続が3回切れたら、方式ごとに原因を絞る](/sns-affiliate-loop/2026/12/15/mouse-connection-drops/)
- [Wi-Fiが何度も切れる、再接続と再起動はどう違う？](/sns-affiliate-loop/2026/12/15/router-reconnects/)

## 参考資料

- Microsoft サポート「Fix microphone problems」: [ページ](https://support.microsoft.com/en-us/windows/hardware/drivers/fix-microphone-problems) (確認日: 2026-12-15)
- Microsoft サポート「Bluetooth keeps disconnecting in Windows」: [ページ](https://support.microsoft.com/en-us/windows/hardware/bluetooth/bluetooth-keeps-disconnecting-in-windows) (確認日: 2026-12-15)
- Microsoft サポート「Fix sound or audio problems in Windows」: [ページ](https://support.microsoft.com/en-us/windows/hardware/audio/fix-sound-or-audio-problems-in-windows) (確認日: 2026-12-15)
- Microsoft Learn「USB Selective Suspend」: [ページ](https://learn.microsoft.com/en-us/windows-hardware/drivers/usbcon/usb-selective-suspend) (確認日: 2026-12-15)
