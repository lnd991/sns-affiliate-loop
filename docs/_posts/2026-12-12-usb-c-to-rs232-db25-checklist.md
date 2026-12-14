---
layout: post
title: "USB-C→RS-232（DB25）アダプターの選び方の導入前確認"
description: "USB-C端子からDB25のRS-232機器へつなぐ前に、DB25の用途、ピン配置、DTE/DCE、ストレート/クロス、変換チップ、対応OS、料金の7項目を、機器の説明書と製品の仕様で突き合わせる手順を整理します。"
category: device
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-50047-usb-c-to-rs232-db25-checklist.svg
translation_key: usb-c-to-rs232-db25-checklist
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=USB-C%20RS232%20DB25%20%E3%82%A2%E3%83%80%E3%83%97%E3%82%BF%E3%83%BC&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

古いモデム、シリアルプリンター、計測器、PLCの保守など、DB25のRS-232端子を持つ機器は在宅の作業でも使います。DB25は25ピンのD-subコネクタで、USB-Cからつなぐには変換アダプターやケーブルが必要です。見た目が似ていても内部の配線、変換チップ、対応OSは製品ごとに異なるため、つなぐ機器が決まった時点で仕様を突き合わせます。ケーブル全般は[USB-C→RS-232ケーブルの導入前確認](/sns-affiliate-loop/2026/12/12/usb-c-to-rs232-cable-checklist/)、シリアル接続の考え方は[USB-Cシリアル変換アダプターの導入前確認](/sns-affiliate-loop/2026/12/12/usb-c-to-serial-adapter-checklist/)、プロジェクター制御は[USB-C→RS-232（プロジェクター制御）の導入前確認](/sns-affiliate-loop/2026/12/12/usb-c-to-rs232-projector-checklist/)も参考にしてください。

## 導入前の確認項目

候補を絞ったら、次の7項目をメモし、機器の説明書と製品の仕様表を並べて確認します。埋められない項目は推測せず、販売店やメーカーに問い合わせます。

| 確認項目 | 確認すること |
| --- | --- |
| DB25の用途 | そのDB25がRS-232か、パラレルポートやSCSIなど別の用途でないか、端子の表記と説明書で確かめる |
| ピン配置 | 2番・3番・7番など信号の割り当て、オス・メス、ネジ止め、標準配線か独自配線か |
| DTE/DCE | 機器が端末（DTE）かモデム側（DCE）か、どちらに合わせた配線か |
| ストレート/クロス | TXとRXの入れ替えが必要か、RTS・CTS、DTR・DSRなどの制御線を使うか |
| 変換チップ | チップの型番が分かり、ドライバの入手元がチップメーカー公式か |
| 対応OS | 使うOSとバージョン、IntelかApple Siliconか、Linuxでの対応 |
| 料金 | 変換コネクタ、送料、返品・保証を含めた支払総額 |

## DB25は「25ピンならシリアル」とは限らない

DB25はRS-232のほかにも使われてきました。パソコンのプリンターパラレルポートはDB25メスで、旧MacのSCSIもDB25、機器によっては独自配線の制御端子です。端子の形だけで判断せず、本体の表記（RS-232C、SERIAL、COM、PRINTER、SCSIなど）と説明書の端子図で用途を確かめます。

ピン番号も形状ごとに意味が違います。DTE基準のDB25では、2番が送信（TXD）、3番が受信（RXD）、7番が信号グランド（GND）、4番がRTS、5番がCTS、6番がDSR、8番がDCD、20番がDTR、22番がRIです。一方、一般的なDB9では2番がRXD、3番がTXD、5番がGNDで、2番と3番、グランドの位置が入れ替わります。DB25とDB9の変換コネクタは、番号どうしをそのまま結ぶタイプと信号名に合わせて結線するタイプがあるため、結線図を確認します。オスとメスではピン番号の見え方が反転するため、基準の向きを決めて照合します。

## DTE/DCEとストレート/クロス

RS-232はDTE（パソコン、端末）とDCE（モデム、プリンター、計測器など）をつなぐ規格で、この組み合わせは信号名どおりのストレート配線で足ります。両方がDTE、または両方がDCEなら、TXとRXを入れ替えるクロス（ヌルモデム）配線が必要です。機器がどちらかは外観では分からないため、説明書のピン表で確認します。3線（TX・RX・GND）で動く機器もありますが、ハードウェアフロー制御を使うならRTS・CTSなどの制御線も配線され、交差されているかを見ます。

## 変換チップと対応OS

USB-C側は形だけを定めた規格で、内部にはUSB-シリアル変換チップが入っています。FTDI、Silicon Labs、Prolific、WCHなどが代表的で、ドライバの入手元と対応OSは型番ごとに異なります。製品ページでチップ型番を確認し、チップメーカー公式サイトの対応表で、使うOSのバージョンとCPU（IntelかApple Siliconか）への対応を確認します。互換品や模造品は、OS更新後に純正ドライバで認識しなくなることがあります。出所不明の配布サイトからはドライバを入れません。

## 料金

本体価格だけでなく、DB9やオス・メスの変換コネクタ、ヌルモデム、送料、返品条件、保証まで含めた総額で比べます。絶縁型やチップの異なる製品は高くなることがあるため、必要な機能を決めてから候補を絞ります。

## 購入後の確認

まず機器をつながずにアダプターだけをパソコンへ差し、シリアルポートとして認識されるかを確認します。次にDB25の2番と3番を短絡し、ターミナルソフトで送った文字がそのまま戻るかでアダプター単体を切り分けます。機器につなぐときは電源を切って配線し、ボーレート、データビット、パリティ、ストップビット、フロー制御を機器側と同じ値にします。文字化けはボーレートとパリティ、送信だけできないときはTXとRXの入れ替えやGNDの共通化を見直します。

関連する記事として、[USB-C→RS-232アダプター（DB9メス）の選び方の導入前確認](/sns-affiliate-loop/2026/12/12/usb-c-to-rs232-adapter-female-checklist/)、[USB-C→RS-232アダプター（DB9オス）の選び方の導入前確認](/sns-affiliate-loop/2026/12/12/usb-c-to-rs232-adapter-male-checklist/)、[USB-C→RS-232（Mini-DIN 8ピン）アダプターの選び方の導入前確認](/sns-affiliate-loop/2026/12/12/usb-c-to-rs232-mini-din8-checklist/)も合わせて確認できます。

## まとめ

- 導入前に、DB25の用途、ピン配置、DTE/DCE、ストレート/クロス、チップ、対応OS、料金の7項目を説明書と突き合わせる
- DB25は25ピンでもRS-232とは限らず、DB9とは2番・3番・グランドの意味が違うため結線図で確認する
- 購入後はポートの認識、ループバック、通信設定の順に確かめる

この記事にはアフィリエイト広告を含みます。

## 参考資料

- Wikipedia「RS-232」: [ページ](https://en.wikipedia.org/wiki/RS-232) (確認日: 2026-12-13)
- Wikipedia「Null modem」: [ページ](https://en.wikipedia.org/wiki/Null_modem) (確認日: 2026-12-13)
- Wikipedia「Serial port」: [ページ](https://en.wikipedia.org/wiki/Serial_port) (確認日: 2026-12-13)
- Wikipedia「D-subminiature」: [ページ](https://en.wikipedia.org/wiki/D-subminiature) (確認日: 2026-12-13)
- Silicon Labs「CP210x USB to UART Bridge VCP Drivers」: [ページ](https://www.silabs.com/software-and-tools/usb-to-uart-bridge-vcp-drivers) (確認日: 2026-12-13)
