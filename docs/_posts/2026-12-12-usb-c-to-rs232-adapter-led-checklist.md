---
layout: post
title: USB-C→RS-232アダプターのLED表示の導入前確認
description: USB-C→RS-232アダプターのTX・RX・PWRのLEDが何を表し、点滅から分かることと分からないことを、RS-232の負論理、対応OS、料金とあわせて整理します。
category: device
date: "2026-12-12 00:00:00 +0900"
image: /assets/img/post-50169-usb-c-to-rs232-adapter-led-checklist.svg
translation_key: usb-c-to-rs232-adapter-led-checklist
sponsor_unit: dx
affiliate: true
affiliate_link: "https://rpx.a8.net/xxxxxxxx"
affiliate_advertiser: PC WRAP
affiliate_variant: dx
affiliate_label: PC WRAP 公式サイトで在庫・価格を確認する
head_cta_text: 今すぐ公式サイトを見る →
head_cta_variant: variant_b
---




USB-C→RS-232アダプターのLEDは、ルーターのコンソールや測定器のログ取りの切り分けに役立ちますが、「通信できている」証明にはなりません。ケーブル型は[USB-C→RS-232ケーブルの導入前確認](/sns-affiliate-loop/2026/12/12/usb-c-to-rs232-cable-checklist/)、ループバックは[USB-C→RS-232アダプターのループバックテスト確認](/sns-affiliate-loop/2026/12/12/usb-c-to-rs232-loopback-checklist/)も参考にしてください。

## LEDの種類

よくある表示はPWR（電源）、TX（送信）、RX（受信）で、RTS・CTS・DTR・DSR・DCDなどの制御線が付く機種もあります。TX・RXが「どちら側から見た名前か」は製品ごとに異なるため説明書の表記を確認します。直結時、アダプターのTXは機器のRXに入ります。

## PWRで分かること

PWRの点灯は、アダプターに電気が来ていることの目安です。点かないときは、ケーブル、USBポート、ハブの給電を疑います。ただし、ドライバが読み込まれた、COMポートが開いた、通信設定が合っている、といったことまでは示しません。OS上で通信リソースとして認識されているかは、デバイスマネージャーやターミナルソフトのポート一覧で確認します。

## TX/RXの点滅で分かること

データを送るとTXが、受け取るとRXが点滅します。ループバック（TXとRXを短絡）で文字を送り、TXとRXの両方が反応すれば、アダプター、ドライバ、ポート、ターミナル設定が一通り動いている目安になります。片方だけなら、配線の向きや相手側の設定を疑います。SparkFunの解説でも、TX/RXのLEDはシリアル通信の流れを一目で見るためのものとされています。

## 点滅で分からないこと

- 通信速度・データ長・パリティ・フロー制御が相手と合っているか
- 届いたデータの中身が正しいか（化け、欠け、エラー）
- 信号電圧が規格の範囲にあるか、グランド間の電位差がないか
- 配線が正しいか（TX/RXが入れ替わっていても点滅はする）

LEDは「流れている」ことを示すだけで、「正しく届いている」ことは示しません。速い通信では常時点灯に見え、短いバーストは見えないこともあります。切り分けはループバック、テスター、ターミナルのログを組み合わせます。

## 負論理との関係

RS-232は負論理で、データ線は待機（マーク＝論理1）がマイナス、アクティブ（スペース＝論理0）がプラス電圧です。制御線は逆で、アサートがプラス、非アサートがマイナスです（Wikipedia「RS-232」）。「LEDが点いた＝信号線がプラス」とは限らず、LEDは電圧や極性を測る代わりになりません。テスターやオシロスコープで確かめます。

## 対応OS

LEDとは別に、使えるかどうかはUSBシリアル変換チップとドライバで決まります。代表的なチップにはFTDI、CP210x、CH340、PL2303などがあり、対応OSはチップごとに異なります。商品ページの「Windows対応」だけでなく、チップの型番からメーカー公式の対応表で、OS名・版・CPUの種類（IntelかApple Siliconか）を確認します。

## 料金

LEDの数、絶縁型かどうか、正規品のチップを積むか、ケースや付属ケーブルの有無で価格は変わります。送料、保証、返品条件を含めた支払総額で比較します。

## 購入前チェックリスト

| 確認項目 | 確認すること |
| --- | --- |
| LEDの種類 | PWR・TX・RX以外に制御線の表示があるか |
| 表記の基準 | TX/RXがどちら側から見た名前か |
| 用途 | 目視で足りるか、テスターやループバックも要るか |
| 対応OS | チップ型番、OSと版、CPU、ドライバの権限 |
| 料金 | 付属品、送料、保証、返品条件を含む総額 |

## まとめ

- PWRは給電の目安で、ドライバやCOMポートの状態までは示さない
- TX/RXの点滅はデータの流れの目安。速いと常時点灯に見え、中身の正しさは分からない
- RS-232は負論理で、LEDの点灯を信号線の電圧や極性の判断に使わない
- 対応OSはチップ型番から公式対応表で確認し、料金は付属品・送料込みで比べる

## 参考資料

- Wikipedia「RS-232」: [ページ](https://en.wikipedia.org/wiki/RS-232) (確認日: 2026-12-14)
- SparkFun「Serial Basic Hookup Guide」: [ページ](https://learn.sparkfun.com/tutorials/serial-basic-hookup-guide/all) (確認日: 2026-12-14)
- Microsoft Learn「Communications Resources」: [ページ](https://learn.microsoft.com/en-us/windows/win32/devio/communications-resources) (確認日: 2026-12-14)
