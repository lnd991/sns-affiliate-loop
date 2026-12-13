---
layout: post
title: USB-C→RS-232アダプターでDTE/DCEを見分ける導入前確認
description: USB-C→RS-232アダプターを買う前に、つなぐ機器がDTEかDCEかを説明書・ピン配置・実測で見分け、ストレート/クロス、変換チップ、対応OS、料金を突き合わせる手順を整理します。
category: device
date: "2026-12-12 00:00:00 +0900"
image: /assets/img/post-50052-usb-c-to-rs232-dte-dce-checklist.svg
translation_key: usb-c-to-rs232-dte-dce-checklist
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=USB-C%20RS232%20DTE%20DCE&tag=loopbg-22"
affiliate_advertiser: Amazon
head_cta_text: 料金プランを比較する →
head_cta_variant: variant_c
---


ルーターのコンソール操作、PLCの保守、測定器のログ取りなど、RS-232機器は在宅の作業でも使います。USB-C→RS-232アダプターを選ぶ前に、つなぐ機器がDTE（端末側）かDCE（通信機器側）かを確定させます。ここを取り違えると、コネクタが合っていても送受信が入れ替わり、無応答や文字化けになります。ケーブル全般は[USB-C→RS-232ケーブルの導入前確認](/sns-affiliate-loop/2026/12/12/usb-c-to-rs232-cable-checklist/)、DB25の機器は[USB-C→RS-232（DB25）アダプターの導入前確認](/sns-affiliate-loop/2026/12/12/usb-c-to-rs232-db25-checklist/)、シリアル接続の基礎は[USB-Cシリアル変換アダプターの導入前確認](/sns-affiliate-loop/2026/12/12/usb-c-to-serial-adapter-checklist/)も参考にしてください。

## DTEとDCEの違い

RS-232はDTEとDCEを接続する前提の規格です。パソコンや端末はDTE、モデムはDCEが典型で、信号名はDTEから見た向きで定義されます。DTEのTxDは「出ていくデータ」、RxDは「入ってくるデータ」で、DCEは逆です。PLCや測定器、プリンターは製品ごとに実装が異なります。

## ピン配置で見分ける

DB9とDB25では、2番・3番の意味が入れ替わります。

| 信号 | DB9 | DB25 | DTE | DCE |
| --- | --- | --- | --- | --- |
| TxD | 3 | 2 | 送信 | 受信 |
| RxD | 2 | 3 | 受信 | 送信 |
| GND | 5 | 7 | 共通 | 共通 |
| RTS | 7 | 4 | 送信 | 受信 |
| CTS | 8 | 5 | 受信 | 送信 |

TxD/RxDはDB9・DB25とも2番・3番ですが、DB9では2番がRxD・3番がTxD、DB25では2番がTxD・3番がRxDです。コネクタを混在させるときは番号をそのまま合わせず、ピン配列表で信号名を確認します。

見分け方は、説明書や本体のDTE/DCE表記を探す、コネクタの雄雌を見る（規格上はオスがDTE、メスがDCEだが実装は様々）、機器の電源を入れてケーブルを外し、データ線とGNDの直流電圧を測る、の順です。DB9なら2番・3番と5番、DB25なら2番・3番と7番の組み合わせで見ます。待機状態（マーク）はマイナス電圧なので、安定してマイナスを示す側が送信線である可能性が高いです。ただし受信線も浮くため決め手にはならず、最終的にはLED付きブレークアウトボックスやオシロスコープで送信時の線を見るか、型番からデータシートを確認します。

## ストレートとクロス（ヌルモデム）

| アダプター側 | 機器側 | 基本の配線 |
| --- | --- | --- |
| DTE | DCE | ストレート |
| DTE | DTE | クロス（ヌルモデム） |
| DCE | DTE | ストレート |
| DCE | DCE | クロス（ヌルモデム） |

DTE同士をつなぐクロスをヌルモデムと呼びます。配線は規格で統一されておらず、TxD/RxDだけの3線、RTS/CTSを交差するタイプ、DTR/DSRやDCDも折り返すタイプがあります。ハードウェアフロー制御が必須の機器では、制御線の配線図も確認します。

## 変換チップと対応OS

USB-C側は形だけで、内部にはUSBシリアル変換チップが入り、RS-232出力の製品ではラインドライバも入っています。チップはFTDI、Silicon Labs（CP210x）、Prolific（PL2303）、WCH（CH340/CH341）などです。安価な製品にはRS-232の電圧変換がなく、3.3V/5VのTTLレベルで出ているものがあるため、「RS-232（±3〜±15V）」の表記を確認します。TTL出力をそのままつなぐと機器を傷める恐れがあります。

OSにはCOMポート（Windows）、`/dev/cu.*`（macOS）、`/dev/ttyUSB*`や`/dev/ttyACM*`（Linux）として見えます。対応はチップの型番とOSのバージョンで変わり、macOSはIntel版かApple Silicon版か、Windowsはドライバの署名、Linuxはカーネル内ドライバの有無が分かれ目です。ドライバはチップメーカーの公式配布元から入手します。

## 料金

価格はチップ、絶縁の有無、コネクタ、ケーブル長で変わります。本体だけでなく、変換コネクタ、送料、返品条件、保証を含めた総額で比べます。グランド電位の違う機器をつなぐ場合は、絶縁型も検討します。

## 購入前チェックリスト

- DTE/DCE、DB9/DB25、オス/メス、ピン配列が確定しているか
- ストレートかクロスか、制御線の要否まで分かっているか
- 真のRS-232出力で、チップとOSのドライバ対応が分かるか
- 変換コネクタ・送料・保証を含めた総額で比較したか

## 購入後の確認

機器をつながずにパソコンへ差し、COMポートとして認識されるかを確認します。次にアダプター側のTxDとRxD（DB9・DB25とも2番と3番）を短絡し、ターミナルで送った文字が戻るかを見ます。機器につなぐときは電源を切って配線し、ボーレート、データビット、パリティ、ストップビット、フロー制御を機器と同値にします。

## まとめ

- DTE/DCEは説明書、ピン配置、実測の順で確認し、DB9とDB25では2番・3番の信号が入れ替わる点に注意する
- 役割の組み合わせでストレートかヌルモデムかを決め、制御線の配線図まで確認する
- 真のRS-232出力か、チップとOSのドライバ対応、総額を購入前にそろえる

この記事にはアフィリエイト広告を含みます。

## 参考資料

- Wikipedia「RS-232」: [ページ](https://en.wikipedia.org/wiki/RS-232) (確認日: 2026-12-13)
- Wikipedia「Null modem」: [ページ](https://en.wikipedia.org/wiki/Null_modem) (確認日: 2026-12-13)
- Wikipedia「Serial port」: [ページ](https://en.wikipedia.org/wiki/Serial_port) (確認日: 2026-12-13)
- Silicon Labs「CP210x USB to UART Bridge VCP Drivers」: [ページ](https://www.silabs.com/software-and-tools/usb-to-uart-bridge-vcp-drivers) (確認日: 2026-12-13)
