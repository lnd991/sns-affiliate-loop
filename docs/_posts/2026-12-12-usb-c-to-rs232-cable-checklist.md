---
layout: post
title: "USB-C→RS-232ケーブルの選び方の導入前確認"
description: "USB-C端子からRS-232機器をつなぐケーブルを買う前に、ストレートとクロスの違い、DB9・DB25の形状、変換チップの互換性、対応OS、給電、料金の6項目を、つなぐ機器の説明書とケーブルの仕様で突き合わせる手順を整理します。"
category: device
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-1384.svg
translation_key: usb-c-to-rs232-cable-checklist
affiliate: true
affiliate_link: "https://www.amazon.co.jp/dp/B08B5M1KBZ/?tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

ルーターのコンソール操作、測定器のログ取り、PLCの制御など、RS-232の機器は在宅の作業環境でもまだ使われます。USB-CからRS-232へ変換するケーブルは、内部の配線、コネクタの形、変換チップが製品ごとに異なるため、つなぐ機器が決まった時点で仕様を突き合わせます。アダプター型は[USB-C→RS-232変換アダプターの導入前確認](/sns-affiliate-loop/2026/12/12/usb-c-to-rs232-adapter-checklist/)、シリアル接続全般は[USB-Cシリアル変換アダプターの導入前確認](/sns-affiliate-loop/2026/12/12/usb-c-to-serial-adapter-checklist/)、ルーター側は[ルーターの管理画面で初期設定を確認するチェックリスト](/sns-affiliate-loop/2026/12/12/router-admin-settings-checklist/)も参考にしてください。

## 導入前の確認項目

候補を絞ったら、次の6項目をメモし、機器の説明書とケーブルの仕様表を並べて確認します。埋められない項目は推測せず、販売店やメーカーに問い合わせます。

| 確認項目 | 確認すること |
| --- | --- |
| ストレート/クロス | 機器がDTEかDCEか、TXとRXの入れ替えが必要か、RTS・CTSを使うか |
| コネクタ形状 | DB9かDB25か、オス・メス、ピン数、ネジ止めの有無 |
| 変換チップ | 型番の記載があるか、ドライバの入手元はチップメーカーか |
| 対応OS | 使うOSとバージョン、チップメーカーの対応表、Apple Silicon Macへの対応 |
| 給電 | USB側から給電されるか、機器側へ電圧を送らないか、絶縁の有無 |
| 料金 | 変換コネクタ・送料・返品・保証を含めた支払総額 |

ストレートとクロスは最初に確認します。RS-232はもともとDTE（パソコン）とDCE（モデム）をつなぐ規格で、この組み合わせは同じピン番号どうしのストレートケーブルで足ります。両方がDTEの機器同士なら、送信（TX）と受信（RX）を入れ替えるクロス（ヌルモデム）配線が必要です。RTSとCTS、DTRとDSRを交差させるタイプもあるため、使う制御線は機器のピン配列で確認します。

コネクタはDB9とDB25があります。規格上はDB25が定められていますが、パソコンでは小型のDB9（DE-9）が一般的です。同じピン番号でも両者では信号の割り当てが違うので、番号だけで判断せずピン配列表を見ます。オス・メスも機器によって異なるため、差し込み口を確認し、必要なら変換コネクタを用意します。

変換チップは、FTDI、Silicon Labs、Prolific、WCHなど複数のメーカーがあり、ドライバの入手元と対応OSはチップごとに異なります。型番は商品ページか、購入後のデバイスのプロパティで確認します。互換品や模造品はOS更新後に純正ドライバで認識しなくなることがあるため、チップメーカー公式のドライバを使えるかを先に見ます。

対応OSは、Windows、macOS、Linuxのそれぞれで、使うバージョンへの対応をチップメーカーの表で確認します。macOSはIntel版とApple Silicon版で対応が分かれることがあり、Linuxはカーネルにドライバが含まれる場合があります。

給電について、RS-232の信号線は電源ではありません。DTRやRTSから小さな電流を取る機器もありますが、ケーブルが機器側へ電圧を送るタイプは、入力仕様を超えないか確認します。グランドが別系統になる環境では絶縁型が安全です。USB-C側の端子が充電専用でなくデータ通信に対応するかも、パソコンの仕様で見ます。

料金は、本体価格だけでなく、変換コネクタ、送料、返品条件、保証まで含めて比べます。

## 購入後の確認

機器をつながずにケーブルだけをパソコンへ差し、COMポートとして認識されるかを確認します。次にTXとRXを短絡し、送った文字がそのまま戻るかでケーブル単体を切り分けます。機器につなぐときは電源を切って配線し、ボーレート、データビット、パリティ、ストップビット、フロー制御を機器側と同じ値にします。文字化けはボーレートとパリティ、送信だけできないときはTXとRXの入れ替えやGNDの共通化を見直します。

関連する記事として、[USB-C→RS-232 Yケーブル（分岐）の選び方の導入前確認](/sns-affiliate-loop/2026/12/12/usb-c-to-rs232-y-cable-checklist/)、[USB-C→RS-232（RJ45）コンソールケーブルの選び方の導入前確認](/sns-affiliate-loop/2026/12/12/usb-c-to-rs232-rj45-checklist/)、[USB-C→RS-232ヌルモデムケーブルの導入前確認](/sns-affiliate-loop/2026/12/12/usb-c-to-rs232-null-modem-cable-checklist/)、[USB-C→RS-232プロッター接続の選び方の導入前確認](/sns-affiliate-loop/2026/12/12/usb-c-to-rs232-plotter-checklist/)、[USB-C→RS-232アダプターのケーブル長の選び方の導入前確認](/sns-affiliate-loop/2026/12/12/usb-c-to-rs232-adapter-length-checklist/)、[USB-C→RS-232アダプターとケーブルの使い分けの導入前確認](/sns-affiliate-loop/2026/12/12/usb-c-to-rs232-adapter-vs-cable-checklist/)、[USB-C→RS-232スキャナー接続の導入前確認](/sns-affiliate-loop/2026/12/12/usb-c-to-rs232-scanner-checklist/)、[USB-C→RS-232のケーブルテスター・ブレークアウトボードの導入前確認](/sns-affiliate-loop/2026/12/12/usb-c-to-rs232-tester-checklist/)も合わせて確認できます。

## まとめ

- 導入前に、ストレート/クロス、コネクタ形状、チップ、対応OS、給電、料金の6項目を説明書と突き合わせる
- クロスの要否は機器がDTEかDCEかと使う制御線で決め、DB9とDB25はピン配列表で確認する
- 購入後はCOMポートの認識、ループバック、通信設定の順に確かめる

この記事にはアフィリエイト広告を含みます。

## 参考資料

- Wikipedia「RS-232」: [ページ](https://en.wikipedia.org/wiki/RS-232) (確認日: 2026-12-13)
- Wikipedia「Null modem」: [ページ](https://en.wikipedia.org/wiki/Null_modem) (確認日: 2026-12-13)
- Silicon Labs「CP210x USB to UART Bridge VCP Drivers」: [ページ](https://www.silabs.com/software-and-tools/usb-to-uart-bridge-vcp-drivers) (確認日: 2026-12-13)
