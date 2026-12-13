---
layout: post
title: USB-C→RS-232ヌルモデムアダプターの導入前確認
description: ヌルモデム（クロス）アダプターを買う前に、何をつなぐか、3線で足りるか制御線が要るか、クロスの配線、DB9のオス・メス、変換チップと対応OS、料金の6項目を、機器の説明書と商品の仕様で突き合わせる手順を整理します。
category: device
date: "2026-12-12 00:00:00 +0900"
image: /assets/img/post-50065-usb-c-to-rs232-null-modem-adapter-checklist.svg
translation_key: usb-c-to-rs232-null-modem-adapter-checklist
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=RS232%20%E3%82%AF%E3%83%AD%E3%82%B9%E3%82%A2%E3%83%80%E3%83%97%E3%82%BF%E3%83%BC&tag=loopbg-22"
affiliate_advertiser: Amazon
head_cta_text: 料金プランを比較する →
head_cta_variant: variant_c
---


ルーターのコンソール操作、測定器のログ取り、PLCの保守など、RS-232の機器は在宅の作業でも使います。USB-C→RS-232のヌルモデムアダプターは、同じ「クロス」でもTXとRXだけを入れ替えるもの、制御線まで交差させるもの、折り返すものが混在しています。ケーブル全般は[USB-C→RS-232ケーブルの導入前確認](/sns-affiliate-loop/2026/12/12/usb-c-to-rs232-cable-checklist/)、DTE/DCEの見分けは[USB-C→RS-232アダプターでDTE/DCEを見分ける導入前確認](/sns-affiliate-loop/2026/12/12/usb-c-to-rs232-dte-dce-checklist/)、購入後の切り分けは[USB-C→RS-232アダプターのループバックテスト確認](/sns-affiliate-loop/2026/12/12/usb-c-to-rs232-loopback-checklist/)も参考にしてください。

## ヌルモデムアダプターの用途

RS-232はDTE（パソコンなど）とDCE（モデムなど）をつなぐ前提の規格で、この組み合わせはストレートで足ります。パソコン同士、PCと機器、機器同士などDTE同士をつなぐときに、送信と受信を入れ替えるのがヌルモデム（クロス）です。ネットワークのクロスケーブルとは別物で、配線方法は規格で統一されていません。機器の説明書でDTEかDCEかを確認し、DCE相手にはクロスを使いません。

## 3線か、制御線まで使うか

もっとも単純なのはTX・RX・GNDだけの3線です。文字の送受信だけならこれで動くことが多く、フロー制御が「なし」やXON/XOFFの機器にも向きます。一方、RTS/CTSやDTR/DSR・DCDを必須にする機器では、制御線を交差・折り返すタイプが必要です。アダプターが「フルハンドシェイク対応」「3線」のどちらかを商品仕様で確かめ、機器側のフロー制御設定と揃えます。RS-232の信号線は電源ではないため、DTRやRTSから電流を取る機器では電圧の扱いも確認します。

## クロスの配線を確かめる

DB9の主な信号の割り当ては次のとおりです。

| 信号 | DB9ピン |
| --- | --- |
| DCD | 1 |
| RxD（受信） | 2 |
| TxD（送信） | 3 |
| DTR | 4 |
| GND | 5 |
| DSR | 6 |
| RTS | 7 |
| CTS | 8 |

ヌルモデムでは2番と3番を入れ替えます。さらにRTSとCTS（7と8）、DTRとDSR（4と6）を交差させるか、各コネクタ側で折り返すかが製品で異なります。番号だけで判断せず、商品の配線図を機器のピン配列と並べて確認します。

## オス・メスの確認

DB9にはオス（ピン）とメス（ソケット）があります。規格上はDTE（パソコンなど）がオス、DCE（モデムなど）がメスですが、機器によって実装は異なるため、両端の組み合わせが合うかを現物で見ます。合わないときは変換コネクタを挟みますが、変換でTXとRXの対応が変わることもあるため、変換後の配線も仕様で確かめます。ネジ止めの有無も、抜けやすい据え置き環境では確認します。

## 変換チップと対応OS

USB-C側は形だけで、内部にUSB-シリアル変換チップとRS-232のラインドライバが入っています。チップはFTDI、Silicon Labs、Prolific、WCHなどがあり、Windows・macOS・Linuxへの対応は型番ごとに異なります。OSにはCOMポート（Windows）、`/dev/cu.*`（macOS）、`/dev/ttyUSB*`（Linux）として見えます。Apple SiliconかIntelか、Windowsのドライバ署名、Linuxのカーネル内ドライバの有無で対応が分かれることがあり、ドライバはチップメーカーの公式配布元から入手します。安価な製品には真のRS-232電圧（±3〜±15V）ではなくTTLレベルで出るものがあり、「RS-232」の表記と型番を確認します。

## 料金

本体だけでなく、変換コネクタ、送料、返品条件、保証まで含めた総額で比べます。型番と配線図、ドライバの入手元が明記された製品を優先し、特定の商品や価格を前提にせず仕様表で判断します。

## 購入後の確認

まず機器をつながずにPCへ差し、シリアルポートとして認識されるかを見ます。次にアダプター側で2番と3番を短絡し、ターミナルで送った文字が戻るかを確認します（ローカルエコーとフロー制御はオフ）。機器につなぐときは電源を切って配線し、ボーレート、データビット、パリティ、ストップビット、フロー制御を機器と同値にします。

## まとめ

- ヌルモデムはDTE同士で使うクロスで、DCE相手には使わない
- 3線で足りるか制御線が要るかを機器の設定で決め、配線図と突き合わせる
- オス・メス、変換チップとOS対応、総額を購入前に確認する

この記事にはアフィリエイト広告を含みます。

## 参考資料

- Wikipedia「Null modem」: <https://en.wikipedia.org/wiki/Null_modem> (確認日: 2026-12-13)
- Wikipedia「RS-232」: <https://en.wikipedia.org/wiki/RS-232> (確認日: 2026-12-13)
- Wikipedia「Serial port」: <https://en.wikipedia.org/wiki/Serial_port> (確認日: 2026-12-13)
- Silicon Labs「CP210x USB to UART Bridge VCP Drivers」: <https://www.silabs.com/software-and-tools/usb-to-uart-bridge-vcp-drivers> (確認日: 2026-12-13)
