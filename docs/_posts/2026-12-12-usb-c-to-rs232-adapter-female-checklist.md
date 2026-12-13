---
layout: post
title: USB-C→RS-232アダプター（DB9メス）の選び方の導入前確認
description: USB-C端子からRS-232機器へつなぐDB9メス端子のアダプターを買う前に、アダプターとケーブルの違い、雌雄、ストレート/クロス、変換チップ、対応OS、料金の6項目を、機器の説明書と商品の仕様で突き合わせる手順を整理します。
category: device
date: "2026-12-12 00:00:00 +0900"
image: /assets/img/post-9006.svg
translation_key: usb-c-to-rs232-adapter-female-checklist
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=USB-C%20RS232%20%E3%83%A1%E3%82%B9&tag=loopbg-22"
affiliate_advertiser: Amazon
head_cta_text: 料金プランを比較する →
head_cta_variant: variant_c
---


ルーターのコンソール操作、測定器のログ取り、PLCの保守など、RS-232の機器は在宅の作業でも使います。DB9メスのアダプターは、機器側のオス（ピン）端子に差し込む形です。アダプター全般は[USB-C→RS-232変換アダプターの導入前確認](/sns-affiliate-loop/2026/12/12/usb-c-to-rs232-adapter-checklist/)、DB9メスのケーブルは[USB-C→RS-232（DB9メス）ケーブルの導入前確認](/sns-affiliate-loop/2026/12/12/usb-c-to-rs232-female-checklist/)、シリアル接続全般は[USB-Cシリアル変換アダプターの導入前確認](/sns-affiliate-loop/2026/12/12/usb-c-to-serial-adapter-checklist/)も参考にしてください。

## アダプターとケーブルの違い

アダプターは小さな筐体に変換基板とDB9コネクタを収めた形で、ケーブルはUSB-CからDB9までが1本につながっています。アダプターはDB9側を交換できる反面、接続点と長さの合計が増えます。複数の機器を切り替える、短い配線で据え置くといった場面に向き、接続相手が1台で距離が決まっているなら一体型ケーブルのほうが構成は単純です。

## 導入前の確認項目

| 確認項目 | 確認すること |
| --- | --- |
| アダプター/ケーブル | DB9側が一体型か着脱式か、必要な長さ、接続点が増えることを許容できるか |
| 雌雄 | 機器側のDB9がオスかメスか、端子が合うか、ネジ止めできるか |
| ストレート/クロス | 機器がDTEかDCEか、TXとRXの入れ替えが必要か、切替スイッチの有無 |
| チップ | 変換チップの型番が分かり、ドライバの入手元がチップメーカーか |
| 対応OS | 使うOSとバージョン、IntelかApple Siliconか、Linuxの対応 |
| 料金 | 本体・DB9ケーブル・変換コネクタ・送料・返品・保証を含めた総額 |

## 雌雄と配線

メスは穴（ソケット）、オスはピンを持つ側です。相手の機器もメスならオス-オスの変換が必要で、ジェンダーチェンジャーにはストレートとクロスの両方があるため、変換後のTXとRXの対応まで確かめます。

RS-232はDTE（パソコンなど）とDCE（モデムなど）の組み合わせならストレート、両方がDTEならTXとRXを入れ替えるクロス（ヌルモデム）配線が必要です。一般的なDE-9（DTE基準）は2番が受信、3番が送信、5番がグラウンドです。切替スイッチ付きのアダプターも、商品名だけで判断せず配線図か導通チェックで確認します。

## チップと対応OS

USB-C側は形だけで、内部のUSB-シリアル変換チップで対応OSが決まります。FTDI、Silicon Labs、Prolific、WCHなどが代表的です。WindowsではCOMポート、macOSでは `/dev/cu.*`、Linuxでは `/dev/ttyUSB0` などとして見えます。使うOSのバージョンとCPUをチップメーカーの対応表で確認し、互換品や模造品がOS更新後に認識しなくなる点にも注意します。

## 料金

アダプター単体の価格だけでなく、DB9ケーブル、変換コネクター、送料、返品条件、保証まで含めて比べます。型番と配線図、ドライバの入手元が明記された製品を優先します。

## 購入後の確認

まず機器をつながずにアダプターだけをパソコンへ差し、シリアルポートとして認識されるかを確認します。次にDB9メスの2番と3番を短絡し、ターミナルソフトで送った文字が戻るか試して、アダプター単体を切り分けます。機器につなぐときは電源を切ってから配線し、ボーレート、データビット、パリティ、ストップビット、フロー制御を機器側と同じ値にします。文字化けはボーレートとパリティ、送信だけできないときはTXとRXの入れ替えやGNDの共通化を見直します。

## まとめ

- 導入前に、アダプター/ケーブル、雌雄、ストレート/クロス、チップ、対応OS、料金の6項目を説明書と突き合わせる
- アダプターはDB9側を交換できるが、接続点と長さの合計が増える
- DB9メスは穴のある側で、相手もメスなら変換の配線まで確認する
- 購入後はポートの認識、ループバック、通信設定の順に確かめる

この記事にはアフィリエイト広告を含みます。

## 参考資料

- Wikipedia「Serial port」: [ページ](https://en.wikipedia.org/wiki/Serial_port) (確認日: 2026-12-13)
- Wikipedia「RS-232」: [ページ](https://en.wikipedia.org/wiki/RS-232) (確認日: 2026-12-13)
- Wikipedia「Null modem」: [ページ](https://en.wikipedia.org/wiki/Null_modem) (確認日: 2026-12-13)
- Wikipedia「D-subminiature」: [ページ](https://en.wikipedia.org/wiki/D-subminiature) (確認日: 2026-12-13)
- Silicon Labs「CP210x USB to UART Bridge VCP Drivers」: [ページ](https://www.silabs.com/software-and-tools/usb-to-uart-bridge-vcp-drivers) (確認日: 2026-12-13)
