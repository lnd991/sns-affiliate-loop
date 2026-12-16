---
layout: post
title: "キーボードが認識されないときの確認順"
description: "キーボードが反応しない・認識されないときに、接続と電池、ワイヤレスのペアリング、デバイスマネージャー、別のPCでの切り分けの順に確認する手順を、Microsoftのサポート情報をもとに整理します。"
category: device
translation_key: keyboard-not-detected
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52002.svg
affiliate: true
affiliate_link: "https://yahoo.jp/rgv2rw"
affiliate_advertiser: "Yahoo!ショッピング"
---

朝PCを開いたらキーボードが反応しない、キーを打っても画面が変わらない——そんなとき、原因はキーボードの故障とは限りません。USBの接続、電池、ワイヤレスのペアリング、ドライバーのどこかで止まっていることが多くあります。ここでは、負担の少ない順に切り分ける手順を整理します。

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="キーボードが認識されないときは接続と電池、ペアリング、デバイスマネージャー、別PCでの確認の順に見る">
<defs><marker id="arrKeyboardNotDetected" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. 接続・電池</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arrKeyboardNotDetected)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. ペアリング</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arrKeyboardNotDetected)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="13">3. デバイスマネージャー</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arrKeyboardNotDetected)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. 別PCで確認</text>
</svg>
<figcaption>上流から順に確認し、問題が見つかった段階でその原因に対処します。</figcaption>
</figure>

## まず「どこで止まっているか」を分ける

症状によって最初に見る場所が変わります。ランプが点くか、一部のキーだけか全体かを分けてから確認すると、遠回りを避けられます。

| 症状 | 疑う原因 | 最初に確認する場所 |
| --- | --- | --- |
| ランプは点くが文字が出ない | OS側の認識、アプリの設定 | デバイスマネージャー、別のアプリ |
| ランプも点かない（有線） | ケーブル、USBポート、ハブ | 別のUSBポート、ケーブル |
| ランプも点かない（無線） | 電池、ペアリング、レシーバー | 電池、レシーバー、Bluetooth |

## 接続と電源から確認する

Microsoftのサポートページでは、まず基本的な確認を勧めています。

- USBケーブルを抜いて少し待ち、Windowsがドライバーを解放してから挿し直す
- 別のUSBポートに変えてみる
- USBハブを使っている場合は、ハブに電源があるか確認し、直らなければハブを外してPCに直接つなぐ
- ケーブルが傷んでいないか確認する
- 電池式なら、充電済みか新しい電池かを確認する
- キーやセンサーをふさぐ汚れがないか確認する

外付けキーボードなら、まずUSBの接続を疑います。USB機器全般の切り分けは[USB機器が認識しないとき](/sns-affiliate-loop/2026/12/15/usb-device-not-recognized/)にまとめています。

## ワイヤレスはペアリングと電池を見る

Bluetoothのキーボードは電池が減ると反応しないことがあります。Microsoftのサポートページでは、底面のリセットボタンを押す、USBレシーバーを約10秒抜いてから挿し直す、といった手順が案内されています。

Bluetoothの場合は、設定の「Bluetoothとデバイス」で一度デバイスを削除し、ペアリングし直します。機内モードを10〜15秒オンにしてから戻す、ほかのBluetooth機器をいったん切る、といった確認も有効です。ペアリングのランプが3回点滅して消えるときは、近くの別のPCと接続済みの可能性があります。Bluetoothのトラブルシューティングでは、USB 3.0ポートの機器がBluetoothに干渉することもあると説明されています。

## デバイスマネージャーで状態を見る

次に、Windowsがキーボードを認識しているかを見ます。デバイスマネージャーを開き、「キーボード」の項目に警告マークが付いていないかを見ます。ドライバーの更新は、Windows Updateから、またはデバイスマネージャーの「ドライバーの更新」から行えます。再起動を求められたら、再起動後にもう一度テストします。ワイヤレス機器では、Bluetoothアダプター側のドライバーが原因のこともあります。

認識されるが入力が遅れる・勝手に繰り返す場合は、[キーボード入力が遅れる・勝手に繰り返すとき](/sns-affiliate-loop/2026/12/15/keyboard-input-lag/)で切り分け方をまとめています。

## 別のキーボード・別のPCで比べる

最後に、キーボード側かPC側かを切り分けます。別のキーボードを今のPCにつなぐ、逆に今のキーボードを別のPCにつなぐ、の2方向で確かめます。Microsoftのサポートページでは、別のPCでも動かない場合は機器の交換が必要になることがあると説明されています。ただし専用ドライバーが必要な機器もあるため、結果の解釈には注意します。

なお、反応しないのが一部のキーだけ、あるいは記号の入力だけがおかしい場合は、故障ではなく配列の設定がずれていることもあります。[キーボードのJIS配列とUS配列を確認するチェックリスト](/sns-affiliate-loop/2026/12/13/keyboard-jis-us-layout-checklist/)も参考にしてください。

## まとめ

- 接続・電池 → ペアリング → デバイスマネージャー → 別PC、の順で切り分ける
- ハブを外して直接つなぐ、別のUSBポートに変える、を最初に試す
- Bluetoothは一度削除して再ペアリングし、レシーバーは10秒ほど抜き差しする
- 直らないときはメーカーのサポートに相談し、保証条件を確認する

この記事にはアフィリエイト広告を含みます。

## 参考資料

- Microsoft Support「Mouse and keyboard problems in Windows」: [ページ](https://support.microsoft.com/windows/mouse-and-keyboard-problems-in-windows-94b4ca7b-4f2f-077e-4eb4-f7b4ecdf4f61) (確認日: 2026-12-15)
- Microsoft Support「Troubleshoot problems with your Surface mouse or keyboard」: [ページ](https://support.microsoft.com/topic/troubleshoot-problems-with-your-microsoft-mouse-or-keyboard-5afe478d-6402-d72b-93b9-e4235fd5c4cd) (確認日: 2026-12-15)
- Microsoft Support「Fix Bluetooth problems in Windows」: [ページ](https://support.microsoft.com/en-us/topic/723e092f-03fa-858b-5c80-131ec3fba75c) (確認日: 2026-12-15)
