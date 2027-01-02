---
layout: post
title: "USB-C→RS-232スキャナー接続の導入前確認"
description: "シリアル（RS-232）接続のスキャナーをUSB-CのノートPCで使う前に、スキャナーのシリアル仕様、必要なケーブル、ボーレートとパリティ、ドライバー、給電、料金の6項目を、スキャナーの説明書とPCの仕様で突き合わせる手順を整理します。"
category: device
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-50001.svg
translation_key: usb-c-to-rs232-scanner-checklist
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=USB-C%20RS232%20%E3%82%B9%E3%82%AD%E3%83%A3%E3%83%8A%E3%83%BC&tag=loopbg-22"
affiliate_advertiser: "Amazon"
published: false
---

ハンディスキャナー、固定式の読み取り機、ラベルプリンター内蔵のスキャナなど、現場向けの機器はRS-232（シリアル）で通信するものが少なくありません。USB-C端子しかないノートPCにつなぐときは、アダプターを挟むだけで動くとは限らず、スキャナー側の通信設定とPC側の受け口を先に確認する必要があります。USB-CからRS-232への変換そのものの考え方は[USB-C→RS-232ケーブルの選び方の導入前確認](/sns-affiliate-loop/2026/12/12/usb-c-to-rs232-adapter-brand-checklist/)、読み取った書類の電子化は[書類スキャナーアプリの導入前確認](/sns-affiliate-loop/2026/12/12/document-scanner-app-checklist/)、出力先の印刷は[在宅ワーク用プリンターの選び方の導入前確認](/sns-affiliate-loop/2026/12/12/printer-selection-checklist/)も参考にしてください。

## 導入前の確認項目

候補のスキャナーと変換アダプターが決まったら、次の6項目をメモに書き出し、説明書の仕様表と突き合わせます。埋められない項目は推測せず、メーカーの問い合わせ窓口で確認します。

| 確認項目 | 確認すること |
| --- | --- |
| スキャナーのシリアル仕様 | RS-232CかTTLか、DTEかDCEか、DB9のオス・メス、TX・RX・GNDと制御線のピン配置、必要な電圧レベル |
| 必要なケーブル | ストレートかクロス（ヌルモデム）か、DB9→USB-Cの一体型かアダプター型か、ケーブル長、ネジ止めの有無 |
| ボーレートとパリティ | ボーレート、データビット、パリティ、ストップビット、フロー制御、送信後の終端文字（CR/LFなど） |
| ドライバー | 変換チップの型番、使うOSとバージョン向けのドライバが公式サイトにあるか、COMポート番号の固定方法 |
| 給電 | スキャナーがバスパワーかACアダプターか、USB-C側の給電能力、ハブ経由時の合計電力、絶縁の要否 |
| 料金 | 本体、変換アダプター、電源、予備ケーブル、送料、返品・保証・サポート期限を含めた総額 |

「スキャナーのシリアル仕様」は最初に確認します。RS-232Cはプラスとマイナスの電圧で信号を表すため、3.3Vや5Vの論理レベルを使うTTLの機器とはそのままではつながりません。また、スキャナーが端末（DTE）かモデム（DCE）かで、ストレートとクロスのどちらが必要かが変わります。一般的なDB9では2番が受信（RXD）、3番が送信（TXD）、5番がグランド（GND）ですが、機器によって割り当ては異なるため、説明書の配線図で確認します。

「必要なケーブル」は、TXとRXを入れ替えるクロス接続の要否を先に決めてから選びます。「ボーレートとパリティ」は、スキャナーの初期値と、受け取るアプリ側の設定を同じ値に揃えます。よく使われる8N1（データ8ビット、パリティなし、ストップ1ビット）でも、機器が違えば値は変わるため、説明書の記載をそのまま控えます。文字化けの多くはボーレートかパリティの不一致が原因です。

「ドライバー」は、変換チップがFTDI、Silicon Labs、Prolific、WCHなどどれかで、対応OSのドライバが公式サイトから入手できるかを見ます。「給電」は、RS-232のケーブル自体は電力を供給しないため、スキャナーの電源方式を確認します。PCとスキャナーの電源が別系統なら、絶縁型のアダプターが安全です。「料金」は本体だけでなく、付属品とサポートまで含めて比べます。

## 購入後の確認

届いたら、まずスキャナーをつながずにアダプターだけをPCへ差し、デバイスとして認識されるかを確かめます。次に通信ソフトでTXとRXを短絡させ、送った文字がそのまま戻るかを試して、アダプター単体の送受信を切り分けます。その後、電源を切った状態でスキャナーを配線し、ボーレート・データビット・パリティ・ストップビット・フロー制御を説明書どおりに設定します。実際のバーコードやラベルを読み、桁数、先頭のゼロ、終端文字がアプリに入るかを確認します。読めないときは、設定値、TXとRXの入れ替え、GNDの共通化の順に見直します。

関連する記事として、[USB-C→バーコードスキャナーの導入前確認](/sns-affiliate-loop/2026/12/12/usb-c-to-barcode-scanner-checklist/)も合わせて確認できます。

## まとめ

- 導入前に、シリアル仕様、ケーブル、ボーレートとパリティ、ドライバー、給電、料金の6項目を説明書と突き合わせる
- RS-232CかTTLか、DTEかDCEかを確認し、ストレートとクロスのどちらが必要かを決める
- 通信設定はスキャナーとアプリで同じ値に揃え、購入後はアダプター単体のループバックから試す

## 参考資料

- USB Implementers Forum「USB Type-C® Cable and Connector Specification」: [ページ](https://www.usb.org/usb-type-cr-cable-and-connector-specification) (確認日: 2026-12-13)
- USB Implementers Forum「USB Charger (USB Power Delivery)」: [ページ](https://www.usb.org/usb-charger-pd) (確認日: 2026-12-13)
- FTDI「VCP Drivers」: [ページ](https://ftdichip.com/drivers/vcp-drivers/) (確認日: 2026-12-13)
- Silicon Labs「USB to UART Bridge VCP Drivers」: [ページ](https://www.silabs.com/developers/usb-to-uart-bridge-vcp-drivers) (確認日: 2026-12-13)
- Microsoft「SerialPort クラス」: [ページ](https://learn.microsoft.com/en-us/dotnet/api/system.io.ports.serialport) (確認日: 2026-12-13)
