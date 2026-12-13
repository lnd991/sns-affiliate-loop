---
layout: post
title: USB-C→RS-232（Mini-DIN 8ピン）アダプターの選び方の導入前確認
description: USB-C端子から8ピンmini-DINのシリアル機器へつなぐ前に、端子のオス・メス、ピン配置、RS-232とRS-422の違い、変換チップ、対応OS、総額を機器の説明書と突き合わせる手順を整理します。
category: device
date: "2026-12-12 00:00:00 +0900"
image: /assets/img/post-50041-usb-c-to-rs232-mini-din8-checklist.svg
translation_key: usb-c-to-rs232-mini-din8-checklist
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=USB-C%20RS232%20Mini%20DIN8&tag=loopbg-22"
affiliate_advertiser: Amazon
head_cta_text: 今すぐ公式サイトを見る →
head_cta_variant: variant_b
---


8ピンmini-DINは見た目が同じでも、信号の割り当ては機器ごとに違います。USB-C→RS-232アダプターは形だけで選ばず、機器の説明書にある信号規格とピン配置を確認します。8ピンmini-DINの確認項目は[ミニDIN（8ピン）アダプターの導入前確認](/sns-affiliate-loop/2026/12/12/usb-c-to-rs232-mini-checklist/)、シリアル変換の基本は[シリアル変換アダプターの導入前確認](/sns-affiliate-loop/2026/12/12/usb-c-to-serial-adapter-checklist/)、ルーター設定の控えは[ルーター管理画面のチェックリスト](/sns-affiliate-loop/2026/12/12/router-admin-settings-checklist/)も参考にしてください。

## 導入前に書き出す6項目

| 確認項目 | 確認すること |
| --- | --- |
| 端子形状 | 8ピンmini-DINのオス・メスとキーの向きが機器側と合うか |
| ピン配置 | TXD・RXD・GND・制御線が説明書の配線図と一致するか |
| 信号規格 | RS-232か、RS-422・RS-423か。アダプターは対応するか |
| 変換チップ | 型番とメーカー公式のドライバ入手先が分かるか |
| 対応OS | バージョンとCPU（Intel／Apple Silicon）が対応表にあるか |
| 料金 | 付属品、送料、保証・返品を含めた総額はいくらか |

## Mini-DIN 8ピンはシリアル専用ではない

mini-DIN 8はMacやSunのシリアル端子のほか、モデム、無線機、測定器、PLCなどにも使われ、シリアル専用ではありません。DTE（端末側）かDCE（モデム側）かを確認し、DTE同士ならTXDとRXDを入れ替えるクロス接続が必要な場合があります。

## 同じ8ピンでもピン配置は違う

| ピン | Macのシリアルケーブルの一例 | Sun IPC/IPXのDIN8ケーブル |
| --- | --- | --- |
| 1 | HSKo | DTR |
| 2 | HSKi/CLK | CTS |
| 3 | TxD− | TXD |
| 4 | GND | GND |
| 5 | RxD− | RXD |
| 6 | TxD+ | RTS |
| 7 | 未接続（ケーブルによる） | DCD |
| 8 | RxD+ | RTXC |

Macは3番TxD−、5番RxD−、6番TxD+、8番RxD+の差動、Sunは3番TXD、5番RXDの単線で7番にDCDがあります。同じ3番でも意味が違うため、「8ピン」「Mac用」の表記だけで判断せず配線図を照合してください。

## RS-422との混同に注意

Macの8ピンはRS-422が代表的です。RS-422は2線の電圧差、RS-232は信号線とグラウンドの電圧で表す単線方式で、仕組みが違います。MacのポートはRS-232モードにも切り替えられ、Sunも機種によりRS-232（±12V）とRS-423（±5V）をジャンパで選べます。パッシブな変換では信号レベルが変わらないため、規格対応のアダプターか変換器が必要です。

## 変換チップと対応OS

チップはFTDI、CP210x、CH340、PL2303などです。ドライバがOSに含まれる場合とメーカー入手の場合があるため、型番から公式対応表を確認します。ポート名はWindowsのCOM番号、macOSの/dev/cu.*、Linuxの/dev/ttyUSB*などで、OSの版とCPUの種類まで照合します。USB-Cがデータ通信に対応しているかも確認します。

## 料金と購入後の確認

料金は本体だけでなく、USB-Cケーブル、変換コネクタ、絶縁、送料、保証、返品条件を含めた総額で比べます。

届いたらアダプター単体をPCへ差してポート認識を確かめ、TXDとRXDを短絡してループバックを試します。機器の電源を切って配線し、ボーレート、パリティ、フロー制御などを機器側と合わせてください。文字化けはボーレートとパリティ、片方向のみならTXD／RXDとGNDを疑います。

## まとめ

- 8ピンmini-DINは形が共通でも、ピン配置は機器ごとに違う
- MacはRS-422が代表的で、RS-232とは信号規格が合わないことがある
- チップの型番から公式ドライバの対応表を確認し、料金は総額で比べる

この記事にはアフィリエイト広告を含みます。

## 参考資料

- Wikipedia「Mini-DIN connector」: [ページ](https://en.wikipedia.org/wiki/Mini-DIN_connector) (確認日: 2026-12-13)
- Wikipedia「Serial port」: [ページ](https://en.wikipedia.org/wiki/Serial_port) (確認日: 2026-12-13)
- Wikipedia「RS-422」: [ページ](https://en.wikipedia.org/wiki/RS-422) (確認日: 2026-12-13)
- Wikipedia「USB-to-serial adapter」: [ページ](https://en.wikipedia.org/wiki/USB-to-serial_adapter) (確認日: 2026-12-13)
- SunHELP「Serial Port & Cable Pinouts」: [ページ](https://web.archive.org/web/20130515114924/http://www.sunhelp.org/unix-serial-port-resources/serial-pinouts/) (確認日: 2026-12-13)
