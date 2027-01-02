---
redirect_from:
  - /2026/12/12/usb-c-to-rs232-loopback-checklist/
  - /2026/12/12/usb-c-to-rs232-db25-checklist/
  - /2026/12/12/usb-c-to-iec-625-adapter-checklist/
  - /2026/12/12/usb-c-to-rs232-cable-checklist/
  - /2026/12/12/usb-c-to-rs232-null-modem-cable-checklist/
  - /2026/12/12/usb-c-to-rs232-driver-install-checklist/
  - /2026/12/12/usb-c-to-rs232-adapter-screw-checklist/
  - /2026/12/12/usb-c-to-rs232-shield-checklist/
layout: post
title: "USB-C→RS-232アダプターのチップメーカー別の見分け方"
description: "USB-C→RS-232アダプターの中身をFTDI・Silicon Labs・Prolific・WCHの4メーカー別に整理し、ハードウェアIDでの見分け方、公式ドライバの入手先、対応OS、相性の注意、偽チップ、料金の考え方をまとめます。"
category: device
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-50167-usb-c-to-rs232-adapter-brand-checklist.svg
translation_key: usb-c-to-rs232-adapter-brand-checklist
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=USB-C%20RS232%20%E5%A4%89%E6%8F%9B%E3%82%B1%E3%83%BC%E3%83%96%E3%83%AB%20FTDI%E3%83%81%E3%83%83%E3%83%97&tag=loopbg-22"
affiliate_advertiser: "Amazon（USB-C→RS-232・FTDIチップ）"
---
**結論：USB-C→RS-232アダプターは外観ではなく、ハードウェアIDでチップメーカーを見分けて選びます。** チップが違えばドライバと対応OSが変わるため、商品ページの文言だけで買うと動かないことがあります。

USB-C→RS-232アダプターは外観が同じでも、中のUSBシリアル変換チップが違うと、必要なドライバ、対応OS、通信の安定性が変わります。商品ページの「FTDI搭載」といった文言ではなく、ハードウェアIDで見分けるのが基本です。アダプターの選び方はUSB-C→RS-232アダプターの導入前確認、ケーブル型は[USB-C→RS-232ケーブルの導入前確認](/sns-affiliate-loop/2026/12/12/usb-c-to-rs232-adapter-brand-checklist/)、ドライバの入れ方は[USB-C→RS-232アダプターのドライバ導入前確認](/sns-affiliate-loop/2026/12/12/usb-c-to-rs232-adapter-brand-checklist/)、LEDはUSB-C→RS-232アダプターのLED表示の導入前確認も参考にしてください。

## ハードウェアIDで見分ける

同じ型番の商品でも、ロットによってチップが変わることがあります。パソコンに差した状態で次を確認します。

- Windows: デバイスマネージャー → 項目を右クリック → プロパティ → 詳細 → ハードウェアID（`VID_0403&PID_6001` の形）
- macOS: アップルメニュー → システム情報 → USB
- Linux: 端末で `lsusb`

| メーカー | ベンダーID | 代表的なチップ | 主な入手先 | 対応OSの傾向 |
| --- | --- | --- | --- | --- |
| FTDI | 0403 | FT232R、FT232H、FT2232 | ftdichip.com | OS標準で認識されやすい |
| Silicon Labs | 10C4 | CP2102、CP2102N、CP2104 | silabs.com | Windows・macOS・Linux（Androidは統合例） |
| Prolific | 067B | PL2303 シリーズ | prolific.com.tw | 世代ごとに型番とドライバが分かれる |
| WCH（沁恒） | 1A86 | CH340、CH341 | wch.cn | Windows・macOS・Linux。自動か手動かは環境次第 |

ベンダーIDはLinuxカーネルのUSBシリアルドライバの定義でも確認できます。ただし同じIDを互換品や模造品が名乗ることもあり、IDだけで正規品とは断定できません。

## メーカー別の注意

- **FTDI**: OS標準のドライバで認識されやすい。2014年のWindowsドライバは模造チップのプロダクトIDを「0000」に書き換え、2016年版は送受信データを「NON GENUINE DEVICE FOUND!」に置き換えたと報告されています（Wikipedia「FTDI」）。更新後に動かなくなったら、まずIDを確認します。
- **Silicon Labs**: CP210xは公式VCPページにWindows・macOS・Linux向けのドライバがあり（Androidは統合例のアプリケーションノート）、Linuxはカーネル内のドライバも使えます。
- **Prolific**: PL2303は世代が多く、ドライバも型番単位です。公式にはPL2303G/HXDのWindows 11 24H2向けWHQLドライバがありますが、古い世代は現行OS向けの案内がない場合があります。基板上の刻印と型番一覧を照合してください。
- **WCH**: CH340/CH341は多くの製品で使われ、macOSなどで追加ドライバが必要な場合があります（Wikipedia「USB-to-serial adapter」）。wch.cnでOSとCPU（Apple Siliconを含む）の対応を確認します。

## 相性の注意

- OS標準とメーカー版のドライバが同居すると、古い方が使われることがあります。入れる前にバージョンを控えます。
- WindowsではCOM10以上で `\\.\COM10` の表記が必要な古いソフトがあります。
- macOSではシステム拡張の許可と、Apple Siliconへの対応を確認します。
- 充電専用ケーブルや給電の弱いハブを避け、まず直差しで試します。
- チップが合っても、ピン配置、ボーレート、パリティ、フロー制御が相手と合わなければ通信できません。絶縁が必要な現場はUSB-C→RS-232絶縁型アダプターの導入前確認も参考にしてください。

## 偽チップと料金

ドライバはメーカー公式サイトから入手し、まとめサイトや「ドライバ更新ツール」は使いません。「正規品ではない」という警告が出たら、書き換えツールで戻そうとせず販売元へ相談します。価格の安さだけで模造品とは断定できませんが、返品条件と問い合わせ先は購入前に確認します。

チップメーカー公式のドライバは無償です。有料の「ドライバ」や「代行インストール」をうたう広告には応じないでください。アダプター本体の価格は、チップの種類、絶縁の有無、ケース、付属品、保証で変わります。金額は時期で変動するため、送料と返品条件を含む総額で比較します。

## 購入前チェックリスト

| 確認項目 | 確認すること |
| --- | --- |
| チップ | 型番の記載があるか。届いたらハードウェアIDで確認する |
| ドライバ | 公式サイトに、使うOS・CPUの記載があるか |
| 用途 | 制御線、フロー制御、絶縁が必要か |
| 料金 | 送料・付属品・保証・返品条件込みの総額 |

## まとめ

- 見た目ではなくベンダーIDで確認する（FTDI 0403、Silicon Labs 10C4、Prolific 067B、WCH 1A86）
- ドライバは各メーカーの公式サイトから入手し、更新ツールを使わない
- Prolificは世代、WCHはOS別ドライバ、FTDIは模造品対策の歴史に注意する
- 料金はチップ名だけで決めず、絶縁・付属品・保証込みで比較する


## 統合した関連記事の要点

関連する記事の要点をここにまとめました。

### USB-C→RS-232アダプターのループバックテスト確認

- ループバックテストとは
- 2番と3番を短絡する
- ターミナル設定
- フロー制御の扱い

### USB-C→RS-232（DB25）アダプターの選び方の導入前確認

- 導入前の確認項目
- DB25は「25ピンならシリアル」とは限らない
- DTE/DCEとストレート/クロス
- 変換チップと対応OS

### USB-C→IEEE 488（IEC 625/GPIB）変換アダプターの選び方の導入前確認

- 導入前の確認項目
- 購入後の確認

### USB-C→RS-232ケーブルの選び方の導入前確認

- 導入前の確認項目
- 購入後の確認

### USB-C→RS-232ヌルモデムケーブルの導入前確認

- ケーブル型とアダプター型の違い
- クロスの配線を確かめる
- 3線か、制御線まで使うか
- オス・メスの組み合わせ

### USB-C→RS-232アダプターのドライバ導入前確認

- まずチップを見分ける
- 公式の配布元を確認する
- OS別の手順
- 署名とセキュリティ警告

### USB-C→RS-232アダプターのネジ止めの導入前確認

- 4-40 UNCとは
- インチネジとミリネジ
- オス・メスの組み合わせ
- 抜け止めは必要か

### USB-C→RS-232アダプターのシールドとグランドの導入前確認

- シールドとは
- GNDとの接続
- グランドループ
- 絶縁型との違い


## 条件に合うものを探す（PR）

<!-- affiliate-cta-20270102 -->
この記事にはアフィリエイト広告を含みます。RS-232アダプターはチップメーカーでドライバの安定性が変わります。FTDIチップ搭載と明記されたUSB-C接続のものに絞るのが失敗回避です。

<a href="https://www.amazon.co.jp/s?k=USB-C%20RS232%20%E5%A4%89%E6%8F%9B%E3%82%B1%E3%83%BC%E3%83%96%E3%83%AB%20FTDI%E3%83%81%E3%83%83%E3%83%97&tag=loopbg-22" rel="sponsored nofollow noopener" target="_blank" data-affiliate="1" data-ad-name="article-cta-body">FTDIチップ搭載で絞って見る →</a>

## あわせて読みたい

- [モバイルモニターの電源をどう確保するか](/sns-affiliate-loop/2026/12/15/mobile-monitor-power/)

## 参考資料

- Wikipedia「FTDI」: [ページ](https://en.wikipedia.org/wiki/FTDI) (確認日: 2026-12-14)
- Wikipedia「USB-to-serial adapter」: [ページ](https://en.wikipedia.org/wiki/USB-to-serial_adapter) (確認日: 2026-12-14)
- Silicon Labs「CP210x USB to UART Bridge VCP Drivers」: [ページ](https://www.silabs.com/software-and-tools/usb-to-uart-bridge-vcp-drivers) (確認日: 2026-12-14)
- FTDI「VCP Drivers」: [ページ](https://ftdichip.com/drivers/vcp-drivers/) (確認日: 2026-12-14)
- Prolific「PL2303G/HXD Windows11 24H2 WHQL Driver Release」: [ページ](https://www.prolific.com.tw/pl2303g-hxd-windows11-24h2-whql-driver-release/) (確認日: 2026-12-14)
- WCH 公式サイト: [ページ](https://www.wch.cn/) (確認日: 2026-12-14)
- Linux kernel「USB serial drivers」: [ページ](https://github.com/torvalds/linux/tree/master/drivers/usb/serial) (確認日: 2026-12-14)
