---
layout: post
title: "マウスが認識されないときの確認順 — 接続・ペアリング・ドライバーを順に切り分ける"
description: "マウスが反応しない・認識されないときに、USBポートとケーブル、ワイヤレスのペアリング、デバイスマネージャー、別のPCでの切り分けの順に確認する手順を、Microsoftのサポート情報をもとに整理します。"
category: device
translation_key: mouse-not-detected
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-56021.svg
affiliate: true
affiliate_link: "https://yahoo.jp/rgv2rw"
affiliate_advertiser: "Yahoo!ショッピング"
---

マウスが反応しないとき、原因はマウス本体とは限りません。給電、USBポート、ハブ、電池、ペアリング、ドライバーのどこかで止まっていることが多くあります。ここでは、Microsoftのサポート情報をもとに、負担の少ない順に確認する手順を整理します。

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="マウスが認識されないときは接続と電源、ペアリング、ドライバー、別PCでの確認の順に見る">
<defs><marker id="arr-mouse-not-detected" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. 接続と電源</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-mouse-not-detected)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. ペアリング</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-mouse-not-detected)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. ドライバー</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-mouse-not-detected)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. 別PCで確認</text>
</svg>
<figcaption>左から順に確認し、原因が見つかった段階でそこを直します。</figcaption>
</figure>

## まず症状を分ける

ひとことで「認識されない」と言っても、見る場所は症状で変わります。

| 症状 | 疑う場所 | 最初にやること |
| --- | --- | --- |
| ランプも点かない | 給電・ケーブル・電池 | 別のポートに直接つなぎ、電池を替える |
| ランプは点くがカーソルが出ない | 認識・ドライバー | デバイスマネージャーを見る |
| Bluetoothマウスだけつながらない | ペアリング | 一度削除して追加し直す |
| 別のPCでは動く | PC側 | ポートとドライバーを確認する |

## 接続と電源を確認する

最初に、電気が届いているかとUSB機器として拾えているかを見ます。Microsoftのサポートでも、USBケーブルを抜いて少し待ち、ドライバーが解放されてから差し直す方法が案内されています。

- 10秒ほど待ってから差し直す
- 別のUSBポート（前面・背面、USB 2.0・3.0）を試す
- ハブを外して直接つなぎ、ハブを使うなら給電を確認する
- ケーブルの傷、電池切れ、充電不足、底面の電源スイッチ、センサーの汚れを見る

## ワイヤレスの接続を確認する

レシーバーを10秒抜いて差し直します。底面やレシーバーにリセットボタンがあれば押します。Bluetoothは「設定 > Bluetoothとデバイス」でオンを確認し、一覧に出ない場合はデバイス検出を「詳細」にします。それでもだめなら「デバイスを削除」して追加し直します。Bluetooth自体が怪しいときは、トラブルシューティングとアダプターのドライバー更新を行います。

## デバイスマネージャーで状態を見る

カーソルが出ないときは、スタートを右クリックしてデバイスマネージャーを開き、「マウスとそのほかのポインティングデバイス」「ヒューマン インターフェイス デバイス」「ユニバーサル シリアル バス コントローラー」を見ます。警告マークの項目は「デバイスの状態」のコードを読みます。

- コード10: 開始できない → ドライバーを更新
- コード28: ドライバー未インストール → 削除して再スキャン
- コード43: 問題を報告して停止 → 入れ直す
- コード22: 無効 → 有効にする

ドライバーは「ドライバーの更新」かWindows Updateで更新し、改善しなければアンインストール後に「ハードウェア変更のスキャン」を実行します。USB機器全般で同じ症状なら、[USB機器が認識されないときの記事](/sns-affiliate-loop/2026/12/15/usb-device-not-recognized/)を先に確認してください。

## 別のPC・別のマウスで切り分ける

同じマウスを別のPCで試します。そこでも動かなければマウス本体、動けばPC側です。逆に別のマウスを今のPCで試し、動けば元のマウス、動かなければPC側と判断できます。カーソルは出るが途切れる・飛ぶ場合は、「設定 > Bluetoothとデバイス > マウス」でポインター速度や「ポインターの精度を高める」を確認し、詳しくは[マウスが途切れるときの記事](/sns-affiliate-loop/2026/12/15/mouse-disconnects/)を見てください。キーボードも反応しないなら、[キーボードが認識されないときの記事](/sns-affiliate-loop/2026/12/15/keyboard-not-detected/)も合わせてどうぞ。

## まとめ

- 給電とUSB接続を先に見て、ポート・ハブなし・電池の順に試す
- ワイヤレスはレシーバーの差し直し、リセット、再ペアリングを見る
- デバイスマネージャーのコードでドライバーか無効化かを判断する
- 別PC・別マウスで比べ、本体かPC側かを分ける
- 問い合わせ前に症状、試したこと、エラーコードを控える

あわせて読みたい: [マイクが認識されないときの確認順 — 入力先・許可・アプリ・ドライバーを順に切り分ける](/sns-affiliate-loop/2026/12/15/microphone-not-detected/)

この記事にはアフィリエイト広告を含みます。

## 参考資料

- Microsoft サポート「Mouse and keyboard problems in Windows」: [ページ](https://support.microsoft.com/en-us/windows/hardware/input-devices/mouse-and-keyboard-problems-in-windows) (確認日: 2026-12-15)
- Microsoft サポート「Change mouse settings」: [ページ](https://support.microsoft.com/en-us/windows/hardware/input-devices/change-mouse-settings) (確認日: 2026-12-15)
- Microsoft サポート「Error codes in Device Manager in Windows」: [ページ](https://support.microsoft.com/en-us/windows/hardware/drivers/error-codes-in-device-manager-in-windows) (確認日: 2026-12-15)
- Microsoft サポート「Fix Bluetooth problems in Windows」: [ページ](https://support.microsoft.com/en-us/windows/hardware/bluetooth/fix-bluetooth-problems-in-windows) (確認日: 2026-12-15)
