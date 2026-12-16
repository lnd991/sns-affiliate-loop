---
layout: post
title: "ノートPCが充電されないとき — 電源・ケーブル・温度・設定の順に切り分ける"
description: "ノートPCが充電されない、残量が増えないときに、電源とアダプター、ケーブルと端子、温度、OSの設定と電池の状態を順に確認する手順を整理します。"
category: device
translation_key: iteration-148-device-laptop-not-charging
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-51004.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=AC%E3%82%A2%E3%83%80%E3%83%97%E3%82%BF%E3%83%BC&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

「電源に接続しています、充電していません」と表示される、ランプが点かない、残量が増えない。ノートPCの充電トラブルは、バッテリーの寿命とは限りません。電源とアダプター、ケーブルと端子、温度、OSの設定に分けて確認すると、買い替える前に原因を絞れます。作業中のデータは先に保存します。

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="充電されないときは電源、ケーブル、温度、設定の順に確認する">
<defs><marker id="arr148" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="15">1. 電源・アダプター</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr148)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="15">2. ケーブル・端子</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr148)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="15">3. 温度</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr148)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="15">4. 設定・電池</text>
</svg>
<figcaption>上から順に確認し、問題が見つかった段階でその層に対処します。</figcaption>
</figure>

## まず症状を書き分ける

症状の型によって、見るべき場所が変わります。

| 症状 | 疑う場所 | まず見ること |
| --- | --- | --- |
| ランプが点かない、認識しない | 電源・アダプター・ケーブル | 別の機器で通電を確かめ、付属アダプターで試す |
| 認識するが残量が増えない | 温度・充電上限・電池 | 本体の熱、充電上限、電池の状態を記録する |
| 残量が上下する、途中で止まる | 端子・ケーブルの接触 | ケーブル、差す向き、端子の汚れ |
| 特定の場所だけ充電できない | 電源タップ・配線 | 壁のコンセントに直接差して比べる |

## 電源とアダプターを確認する

同じコンセントに別の機器を差して通電を確かめ、電源タップ経由なら壁に直接差します。ノートPCは付属アダプターを使い、型番を確かめます。USB-C給電の機種では充電器とPCが電力を交渉して決めます。USB-IFの説明にあるように、最大240Wは対応ケーブルの定格があってこそなので、形が合うだけで十分とは限りません。異常に熱い、変形している、匂いがあるアダプターは使用をやめます。

## ケーブルと端子を替えて試す

USB Type-Cは向きを気にせず差せますが、同じ形でも給電できる能力は同じではありません。付属ケーブル、給電対応の表示があるケーブル、別の機器のケーブルを順に試します。端子のほこりは金属のピンで突つかず、乾いた布やエアで取り除きます。給電対応の端子が決まっている機種もあるため、複数ある場合はすべて試します。充電器の選び方は[USB-C充電器の導入前確認](/sns-affiliate-loop/2026/12/11/usb-charger-checklist/)も参考になります。

## 温度を疑う

充電中は本体もアダプターも熱を持ち、布団や密閉したケースの上では熱がこもります。Appleの案内では、極端な温度では充電が一時的に止まることがあり、35°Cを超える環境は電池の容量を損なうおそれがあるとされています。同社は快適な室温を16〜22°C、MacBookの動作範囲を10〜35°Cとしています。範囲はメーカーごとに違いますが、熱がこもる場所を避けるのは共通の基本です。熱いときは充電を止め、風通しのよい机の上で常温に戻します。扱い方の全般は[ノートPCバッテリーの扱い方の導入前確認](/sns-affiliate-loop/2026/12/12/laptop-battery-care-checklist/)で整理しています。

## 設定と電池の状態を記録する

Windowsでは、`powercfg /batteryreport` でバッテリーの使用状況のレポートがHTMLで出力され、`powercfg /energy` は電力効率とバッテリー寿命に関わる問題を分析します。レポートはサポートに相談するときの材料になります。メーカーのユーティリティで充電上限が低く設定されていないかも確認します。残量表示の読み方は[ノートPCのバッテリー残量表示を確かめるチェックリスト](/sns-affiliate-loop/2026/12/13/laptop-battery-gauge-checklist/)にまとめています。OSやドライバー、BIOS/UEFIの更新はメーカーの公式サイトに沿って行います。

## 自分で分解せず相談する目安

次の症状があるときは、充電を続けずメーカーのサポートへ相談します。

- 底面やパームレストが膨らんでいる、画面が閉じにくい
- 焦げたような匂い、変色、煙
- 素手で触れないほど熱い
- 充電中に電源が落ちる、再起動を繰り返す

相談時は、型番、アダプターとケーブル、症状が出る条件、試したこと、`powercfg /batteryreport` の結果を伝えます。保証期間や修理の受付は公式サイトと購入時の書類で確認します。

## まとめ

- 充電できないときは「電源・アダプター → ケーブル・端子 → 温度 → 設定・電池」の順に切り分ける
- 同じ形のUSB-Cでも、充電器とケーブルの給電能力は同じではない
- 極端な温度では充電が止まることがある
- 膨らみ、異臭、異常な発熱があれば、使用をやめてサポートに相談する

あわせて読みたい: [モニターの電源が入らないとき — 電源ケーブルと入力切替から確認する](/sns-affiliate-loop/2026/12/15/monitor-no-power/)

この記事にはアフィリエイト広告を含みます。

## 参考資料

- USB Implementers Forum「USB Charger (USB Power Delivery)」: [ページ](https://www.usb.org/usb-charger-pd) (確認日: 2026-12-15)
- USB Implementers Forum「USB Type-C® Cable and Connector Specification」: [ページ](https://www.usb.org/usb-type-cr-cable-and-connector-specification) (確認日: 2026-12-15)
- Microsoft Learn「Powercfg command-line options」: [ページ](https://learn.microsoft.com/en-us/windows-hardware/design/device-experiences/powercfg-command-line-options) (確認日: 2026-12-15)
- Apple「Maximizing Battery Life and Lifespan」: [ページ](https://www.apple.com/batteries/maximizing-performance/) (確認日: 2026-12-15)
