---
layout: post
title: USB-C→シリアルコンソールアダプターの選び方の導入前確認
description: USB-C端子からルーターやスイッチのコンソールポートへつなぐアダプターを買う前に、コンソールの用途、RS-232とTTLの電圧差、ピン配置、変換チップ、対応OSとターミナル設定、料金の6項目を、接続する機器の説明書と突き合わせる手順を整理します。
category: device
date: "2026-12-12 00:00:00 +0900"
image: /assets/img/post-50035-usb-c-to-rs232-serial-console-checklist.svg
translation_key: usb-c-to-rs232-serial-console-checklist
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=USB-C%20RS232%20%E3%82%B3%E3%83%B3%E3%82%BD%E3%83%BC%E3%83%AB&tag=loopbg-22"
affiliate_advertiser: Amazon
head_cta_text: 詳細・申し込みはこちら →
head_cta_variant: variant_a
---


ルーターやスイッチ、サーバー、NASの設定は、ネットワークが使えないときでもシリアルコンソールから行えます。USB-C→RS-232アダプターは見た目が似ていても、電圧、ピン配置、チップ、対応OSが異なります。全体像は[USB-Cシリアル変換アダプターの導入前確認](/sns-affiliate-loop/2026/12/12/usb-c-to-serial-adapter-checklist/)、ケーブル型は[USB-C→RS-232ケーブルの選び方の導入前確認](/sns-affiliate-loop/2026/12/12/usb-c-to-rs232-cable-checklist/)、ルーター側は[ルーターの管理画面で初期設定を確認するチェックリスト](/sns-affiliate-loop/2026/12/12/router-admin-settings-checklist/)も参考にしてください。

## 導入前の確認項目

候補を絞ったら、次の6項目をメモし、機器の説明書とアダプターの仕様表を並べて確認します。埋められない項目は推測せず、メーカーや販売店に問い合わせます。

| 確認項目 | 確認すること |
| --- | --- |
| コンソールの用途 | 操作する機器、端子の形（DB9、RJ45、USB、ピンヘッダ）、必要なケーブル |
| 電圧の違い | 機器がRS-232（±3〜±15V）かTTL（3.3V/5V）か、アダプターの表記、絶縁の有無 |
| ピン配置 | DB9のオス・メス、TX・RX・GND、DTE/DCE、ストレートかヌルモデムか、制御線 |
| チップ | 型番、ドライバの入手元、模造品でないか、各OSへの対応 |
| 対応OSと設定 | OSとバージョン、ポート名、ボーレート、8N1、フロー制御、VT100/ANSI、Break |
| 料金 | 本体、付属品、送料、税、返品・保証を含めた総額 |

### コンソールの用途と端子

最初に、何の機器をどの端子から操作するかを決めます。DB9やRJ45のコンソールポートはRS-232、基板上のピンヘッダはTTLとして設計されている例がありますが、必ず説明書で確認します。RJ45コンソールはEthernetではないので、LANポートに挿さず、ロールオーバー（コンソール）ケーブルを使います。

### 電圧の違い

RS-232は+3〜+15Vと−3〜−15Vで0と1を表し、TTLは0Vと3.3Vまたは5Vの論理レベルを使います。TTLのコンソールにRS-232アダプターをつなぐと機器を壊すおそれがあり、逆にRS-232機器へTTLアダプターをつないでも通信できません。商品名の「RS-232」「TTL」「UART」を機器側の表記と一致させます。パソコンと機器の電源が別系統でグランドに電位差がある環境では絶縁型を検討します。

### ピン配置

DE-9では、DTEから見て2番ピンがTxD、3番ピンがRxD、5番ピンがGNDです。相手がDCEならストレート、両方がDTEならTXとRXを入れ替えるヌルモデムが必要です。コンソールポートは機器によってDTEとDCEが異なるため、説明書のピン表とアダプターのオス・メスを照合します。RTS・CTSを使う機器では、アダプターが制御線を引き出しているかも確認します。

### チップ

変換チップはFTDI、Silicon Labs（CP210x）、Prolific（PL2303）、WCH（CH340/CH343）などです。型番が分かると、公式ドライバと対応OSを確認できます。FTDIのチップは模造品を巡るドライバ問題の歴史があるため、購入後にVID/PIDを確認し、怪しい場合は返品を検討します。Apple SiliconのmacOS、Windowsの署名付きドライバ、Linuxのカーネルドライバへの対応は、購入前にメーカーの案内で確認します。

### 対応OSとターミナル設定

ポート名はOSごとに異なり、WindowsはCOM3など、macOSは/dev/cu.*、Linuxは/dev/ttyUSB0などで見えます。ターミナルソフトはPuTTY、Tera Term、minicomなどを使い、シリアルモードでボーレート、データビット8、ストップビット1、パリティなし、フロー制御なし（8N1）を初期値にします。ボーレートは説明書の値（9600や115200など）に合わせ、文字化けする場合は見直します。表示はVT100/ANSI、ローカルエコーはオフにし、起動時に割り込みたい機器ではBreakを送れるかも確認します。

### 料金

料金は本体価格だけで比べず、DB9→RJ45変換やロールオーバーケーブル、USB-Cケーブル、送料、税、返品・保証を合わせた総額で見ます。絶縁型や制御線を引き出したモデルは部品が多く、一般に高価です。安価な製品ほどチップやドライバの情報が不足しがちなので、型番と対応OSが確認できるかを優先します。

## 購入後の確認

届いたら、まず機器をつながずにアダプターだけをパソコンへ差し、ポートが増えるかを確認します。次にDB9の2番と3番を短絡してループバックし、送った文字がそのまま戻るかを見ます。機器につなぐときは電源を切り、ボーレートを合わせてから電源を入れ、Enterを押します。文字化けはボーレートとパリティ、無反応はTX/RXの入れ替え、フロー制御、GND、DTR/RTSを順に見直します。

## まとめ

- コンソールの用途、電圧、ピン配置、チップ、対応OS、料金を説明書と突き合わせる
- RS-232とTTLは混同せず、機器とアダプターの表記を一致させる
- 購入後はポートの認識、ループバック、通信設定の順に確かめる

この記事にはアフィリエイト広告を含みます。

## 参考資料

- Wikipedia「RS-232」: [ページ](https://en.wikipedia.org/wiki/RS-232) (確認日: 2026-12-13)
- Wikipedia「Null modem」: [ページ](https://en.wikipedia.org/wiki/Null_modem) (確認日: 2026-12-13)
- Wikipedia「Rollover cable」: [ページ](https://en.wikipedia.org/wiki/Rollover_cable) (確認日: 2026-12-13)
- Wikipedia「USB-C」: [ページ](https://en.wikipedia.org/wiki/USB-C) (確認日: 2026-12-13)
- Wikipedia「FTDI」: [ページ](https://en.wikipedia.org/wiki/FTDI) (確認日: 2026-12-13)
- PuTTY Documentation「Connecting to a local serial line」: [ページ](https://documentation.help/PuTTY/using-serial.html) (確認日: 2026-12-13)
