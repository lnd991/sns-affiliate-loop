---
layout: post
title: マウスのDPIとポーリングレートの設定確認 — 用途で決めて、実際の操作で確かめる
description: DPIはカーソルの移動量、ポーリングレートは位置情報を送る回数です。仕事とゲームで目標値を分け、設定画面と実際の操作で確認する手順、DPI変更時の感度のずれ、ワイヤレスレシーバーの置き場所、高ポーリングとバッテリーの関係を整理します。
category: device
date: "2026-12-12 00:00:00 +0900"
image: /assets/img/post-866.svg
translation_key: mouse-dpi-polling-checklist
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2F%25E3%2583%259E%25E3%2582%25A6%25E3%2582%25B9%2F&link_type=text&ut=eyJwYWdlIjoidXJsIiwidHlwZSI6InRleHQiLCJjb2wiOjF9"
affiliate_advertiser: 楽天市場
head_cta_text: 公式サイトで料金・在庫を確認する →
head_cta_variant: default
---


マウスの設定画面に並ぶDPIとポーリングレートは、どちらも「マウスの速さ」に見えて混同しやすい項目です。しかし役割は別で、DPIはカーソルがどれだけ動くかを、ポーリングレートは位置情報をどれだけ頻繁にPCへ送るかを決めます。まずはそれぞれの意味を分けてから、自分の用途に合う値を決めます。

## DPIとポーリングレートの違い

DPI（CPIとも呼ばれます）はマウスの感度です。同じ手の動きでも、値が高いほどカーソルは長い距離を移動します。ポーリングレートは、マウスが位置やボタンの状態をPCへ報告する回数で、ヘルツ（Hz）で表します。125Hzなら1秒に125回（8ミリ秒ごと）、1000Hzなら1,000回（1ミリ秒ごと）です。値が高いほど動きは滑らかになりますが、ワイヤレスでは電池の消費が早まり、CPU使用率もわずかに増える可能性があります。

## 用途別の目安

| 用途 | DPIの考え方 | ポーリングレートの目安 |
| --- | --- | --- |
| 文書作成・ブラウザ・メール | 画面の端まで届く範囲で低めから | 125Hz前後（ロジクールの設定では下限の目安） |
| 画像編集・動画編集 | 細かい操作を優先して低め | 250Hz前後 |
| 本格的なゲーム | ゲーム内感度と合わせて調整 | 500Hz |
| 競技性の高いゲーム | ゲーム内感度と合わせて調整 | 1000Hz。電池とFPSを見ながら |

DPIは高ければ精度が上がるわけではなく、単にカーソルが速くなるだけです。まず低めの値で「手首を無理なく動かして画面の端から端まで届くか」を基準にし、複数画面や高解像度で届かないときだけ上げます。設定できる上限は製品ごとに異なります。ポーリングレートも高いほど良いとは限らず、1000Hzを超える設定は高速なモニターを使う競技プレイ向けで、実用上の体感差は小さく、消費電力は大きくなるとされています。

## 設定の確認手順

1. 変更前に、現在のDPI、OSのポインター速度、ゲーム内感度をメモします。
2. Windowsなら「設定」→「Bluetoothとデバイス」→「マウス」→「その他のマウス設定」→「ポインターオプション」で速度を確認します。macOSなら「システム設定」→「マウス」→「ポイント＆クリック」です。
3. ロジクール製ならLogi Options+の「ポイント＆スクロール」、ゲーミングマウスならG HUBのDPI設定を見ます。
4. 一度に一項目だけ変え、同じ作業（ウィンドウのドラッグ、ゆっくりした円描き、ゲーム内の180度旋回）で前後を比べます。
5. 気に入った組み合わせを「DPI＋ポインター速度＋ゲーム内感度」の3点セットで記録し、戻せるようにします。

マウス本体のサイズや握り方は[マウスの導入前確認](/sns-affiliate-loop/2026/12/11/mouse-checklist/)、買い替え前の比較は[在宅ワーク用マウスの選び方](/sns-affiliate-loop/2026/12/12/mouse-selection-checklist/)も参考にしてください。

## 見落としやすい落とし穴

- **DPIを変えると操作感が変わる**: DPIを上げるとカーソルが速くなります。同じ感覚を保ちたいなら、OSのポインター速度やゲーム内感度を下げて調整します。
- **デスクトップとゲーム内は別**: ゲームは独自の感度設定を持ちます。デスクトップの設定を変えてもゲーム内の操作感が同じになるとは限らないため、両方を確認します。
- **ワイヤレスレシーバーの置き場所**: レシーバーはマウスに近づけ、USB 3.0のポートや外付けHDD・USBメモリの近くを避けます。干渉すると、反応の遅れや入力の取りこぼし、通信距離の低下が起きることがあります。改善しないときはUSB延長ケーブルでレシーバーを離します。
- **高ポーリングとバッテリー**: ポーリングレートを上げるとワイヤレスマウスの電池消費が増えます。仕事用は低め、ゲーム用は高め、とプロファイルを分けると両立しやすくなります。
- **計測ツールの数値だけで判断しない**: ブラウザ型のテストは数値が低く出たり変動したりします。ロジクール Gマウスには電池を節約するために状況に応じてレートを調整するものもあり、表示が低い＝故障とは限りません。単体の計測ツールと実際の操作感を合わせて判断します。

## まとめ

- DPIはカーソルの移動量、ポーリングレートは位置情報の更新回数と分けて考える
- 仕事は低めのポーリング、ゲームは高めから始め、電池とFPSを見て下げる
- DPIを変えたらOSとゲーム内感度もセットで調整し、3点セットで記録する
- レシーバーはマウスの近く、USB 3.0から離して置く
- 計測値はオンラインツールだけでなく、実際の操作で確かめる

この記事にはアフィリエイト広告を含みます。

## 参考資料

- ロジクール「WindowsおよびMacでマウスの感度を変更する方法」: [ページ](https://www.logicool.co.jp/ja-jp/discover/a/change-mouse-sensitivity) (確認日: 2026-12-12)
- ロジクール「マウスのポーリングレートとは？知っておくべきことのすべて」: [ページ](https://www.logicool.co.jp/ja-jp/discover/a/polling-rate-on-a-mouse) (確認日: 2026-12-12)
- ロジクール「ロジクールのバッテリー寿命と省電力のヒント」: [ページ](https://www.logicool.co.jp/ja-jp/discover/a/battery-life-and-power) (確認日: 2026-12-12)
- Logitech「Wireless product not working properly when also using a USB 3.0 device」: [ページ](https://hub.sync.logitech.com/mk270/post/wireless-product-not-working-properly-when-also-using-a-usb-3-0-device-hjnVHMNr5GmCLh6) (確認日: 2026-12-12)
- Logitech G「Gaming Mouse Guide: DPI, Sensors & Buying Tips」: [ページ](https://www.logitech.com/en-us/discover/a/gaming-mouse-guide) (確認日: 2026-12-12)
- Logitech Support「How do I adjust the sensitivity(DPI) of my mouse in Logitech G HUB?」: [ページ](https://support.logi.com/hc/en-hk/articles/40913316018839-How-do-I-adjust-the-sensitivity-DPI-of-my-mouse-in-Logitech-G-HUB) (確認日: 2026-12-12)
