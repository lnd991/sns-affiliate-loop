---
layout: post
title: "USB-C→RS-232アダプターのドライバ導入前確認"
description: "USB-C→RS-232アダプターを使い始める前に、変換チップの見分け方、公式のドライバ配布元、Windows・macOS・Linux別の手順、署名とセキュリティ警告の扱い、COM番号の確認、動かないときの切り分けを順に整理します。"
category: device
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-50093-usb-c-to-rs232-driver-install-checklist.svg
translation_key: usb-c-to-rs232-driver-install-checklist
affiliate: true
affiliate_link: "https://www.amazon.co.jp/dp/B08B5M1KBZ/?tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

ルーターのコンソール、PLCの保守、測定器のログ取りなど、USB-C→RS-232アダプターは挿すだけで使えると思われがちです。しかし実際には、中に入っている変換チップのドライバが入って初めてCOMポートとして認識されます。ここでは、ドライバを入れる前に確認しておきたい順序をまとめます。アダプター自体の選び方は[USB-C→RS-232アダプターの導入前確認](/sns-affiliate-loop/2026/12/12/usb-c-to-rs232-adapter-checklist/)、ケーブル型は[USB-C→RS-232ケーブルの導入前確認](/sns-affiliate-loop/2026/12/12/usb-c-to-rs232-cable-checklist/)、配線は[USB-C→RS-232アダプターのピン配置の読み方](/sns-affiliate-loop/2026/12/12/usb-c-to-rs232-pinout-checklist/)も参考にしてください。

## まずチップを見分ける

商品ページの型番や見た目だけでは、中身のチップは分かりません。アダプターをパソコンに差し、次の方法でハードウェアID（ベンダーIDとプロダクトID）を確認します。

- Windows: デバイスマネージャーの「ポート（COMとLPT）」または「ほかのデバイス」で項目を右クリック → プロパティ → 詳細 → ハードウェアID（`VID_xxxx&PID_xxxx` の形）
- macOS: アップルメニュー → システム情報 → USB
- Linux: 端末で `lsusb`

代表的なチップとベンダーIDは、FTDIが0403、Silicon Labs（CP210x）が10C4、Prolific（PL2303）が067B、WCH（CH340/CH341）が1A86です。ただしこれは目安で、互換品や模造品も同じIDを名乗ることがあります。基板の刻印や商品説明も照合し、断定はしないでください。

## 公式の配布元を確認する

ドライバは、チップメーカー自身の公式サイトから入手します。

| チップ | メーカー | 主な入手先 |
| --- | --- | --- |
| FT232/FT2232 など | FTDI | ftdichip.com のVCPドライバ |
| CP2102/CP210x | Silicon Labs | silabs.com のUSB to UART VCPドライバ |
| PL2303 | Prolific | prolific.com.tw |
| CH340/CH341 | WCH（沁恒） | wch.cn のダウンロード |

配布ページは移転することがあるため、検索結果の広告ではなく、メーカー名で探して公式ドメインかどうかを確認します。ドライバまとめサイト、「ドライバ更新ツール」、広告から開いたダウンロードページは、配布元が分からない限り使いません。

## OS別の手順

**Windows** は、ダウンロードしたインストーラーかINFファイルを使います。INFの場合は右クリック → インストール、またはデバイスマネージャーで「ドライバーの更新」から選びます。インストール後に再起動し、COMポートが表示されるかを確認します。

**macOS** は、チップによっては標準で認識されますが、CH34xなどはメーカードライバが必要です。インストール後に「システム拡張機能がブロックされました」と出たら、システム設定 → プライバシーとセキュリティ → 「許可」を選び、再起動します。Apple Siliconへの対応もメーカーの説明で確認します。

**Linux** は、ftdi_sio、cp210x、pl2303、ch341 がカーネルに含まれているため、通常はドライバの追加インストールが不要です。差した後に `dmesg` で認識を確認し、必要ならユーザーを dialout グループに加えます。

## 署名とセキュリティ警告

ドライバの入手後、インストール前に発行元を確認します。Windowsならファイルのプロパティ → デジタル署名で、署名者の名前がチップメーカーになっているかを見ます。発行元が不明なもの、署名のないものは入れません。

「この投稿者を信頼しますか」といった警告や、macOSのGatekeeperの確認は、配布元が公式だと確認できたうえで進めます。警告を消すためにドライバ署名の強制を恒久的に無効化したり、セキュリティ設定を下げたままにしたりするのは避けてください。

## COM番号を確認する

- Windows: デバイスマネージャーの「ポート（COMとLPT）」に「COM3」などの形で表示されます。他機器と番号が競合するときは、プロパティ → ポートの設定 → 詳細設定から番号を変更します。古いソフトはCOM10以上だと `\\.\COM10` のような表記が必要なことがあります。
- macOS: ターミナルで `ls /dev/cu.*` を実行し、`/dev/cu.usbserial-xxxx` や `/dev/cu.SLAB_USBtoUART` などを探します。
- Linux: `/dev/ttyUSB0` などになります。`ls -l /dev/serial/by-id/` で機器ごとの固定名を確認できます。

ターミナルソフト（Tera Term、PuTTY、minicomなど）で開き、TxDとRxDを短絡して送った文字が戻るか（ループバック）を試すと、設定の切り分けがしやすくなります。

## 料金について

ドライバはチップメーカーが無償で配布するのが一般的で、料金の比較はこの記事の対象外です。有料のドライバ配布や「ドライバ代行」をうたう広告には応じないでください。

## 動かないときの切り分け

| 症状 | 確認すること |
| --- | --- |
| 「不明なデバイス」になる | ハードウェアIDを確認し、チップに合った公式ドライバを入れる |
| COMポートが出ない | USB-C端子がデータ通信に対応しているか、ハブを外して直差しにする |
| COM番号が他機器と重なる | ポートの設定から空いている番号に変更する |
| 文字化けする | ボーレート、パリティ、データビット、ストップビットを機器側と合わせる |
| 受信はできるが送信できない | TxDとRxDの入れ替え、GNDの共通化を確認する |
| しばらくすると切断する | USBの省電力設定、電源、ハブの給電を確認する |
| ドライバ更新後に認識しない | 旧版に戻す。模造チップの可能性も疑う |
| macOSでブロックされる | プライバシーとセキュリティで許可し、再起動する |

関連する記事として、[USB-C→RS-232アダプターのチップメーカー別の見分け方](/sns-affiliate-loop/2026/12/12/usb-c-to-rs232-adapter-brand-checklist/)も合わせて確認できます。

## まとめ

- ドライバを入れる前に、ハードウェアIDでチップを見分ける
- 入手先はチップメーカーの公式サイトに限定し、まとめサイトや更新ツールを避ける
- 署名と発行元を確認し、警告を消すためにセキュリティ設定を下げない
- 認識後はCOM番号を確認し、ループバックと通信設定の順に切り分ける

この記事にはアフィリエイト広告を含みます。

## 参考資料

- Wikipedia「RS-232」: [ページ](https://en.wikipedia.org/wiki/RS-232) (確認日: 2026-12-13)
- Wikipedia「USB communications device class」: [ページ](https://en.wikipedia.org/wiki/USB_communications_device_class) (確認日: 2026-12-13)
- FTDI「VCP Drivers」: [ページ](https://ftdichip.com/drivers/vcp-drivers/) (確認日: 2026-12-13)
- Silicon Labs「CP210x USB to UART Bridge VCP Drivers」: [ページ](https://www.silabs.com/software-and-tools/usb-to-uart-bridge-vcp-drivers) (確認日: 2026-12-13)
- WCH（沁恒）公式サイト: [ページ](https://www.wch.cn/) (確認日: 2026-12-13)
