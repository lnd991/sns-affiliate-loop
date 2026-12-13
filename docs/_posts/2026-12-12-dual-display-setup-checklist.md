---
layout: post
title: デュアルディスプレイの配置と接続の確認
description: 2台目のモニターを足すときの配線、入力切替、画面配置、解像度とリフレッシュレート、机の高さまでを順番に確認する手順をまとめます。
category: desk
date: "2026-12-12 00:00:00 +0900"
image: /assets/img/post-843.svg
translation_key: dual-display-setup-checklist
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=%E3%83%87%E3%83%A5%E3%82%A2%E3%83%AB%E3%83%87%E3%82%A3%E3%82%B9%E3%83%97%E3%83%AC%E3%82%A4%20%E3%82%A2%E3%83%BC%E3%83%A0&tag=loopbg-22"
affiliate_advertiser: Amazon
head_cta_text: 今すぐ公式サイトを見る →
head_cta_variant: variant_b
---


自宅の作業机にモニターを2台並べると作業領域は広がりますが、設定でつまずきやすいのもこのタイミングです。ケーブルを差したのに映らない、マウスが画面の間で止まる、片方だけ文字がにじむ、といった問題は「配線 → 認識 → 配置 → 表示設定 → 机の配置」の順に確認すると切り分けやすくなります。1台目の確認項目は[モニターの確認項目](/sns-affiliate-loop/2026/12/11/monitor-checklist/)にまとめています。

### 1. ポートとケーブルを確認する

- PC本体の映像出力端子の種類（HDMI / DisplayPort / USB-C など）と数を確認する
- モニター側の入力端子を確認し、同じ映像信号を扱えるケーブルを使う
- USB-Cポートは映像出力に対応しているか（データ転送専用のポートもある）
- 端子が足りないときはドッキングステーションやUSB映像アダプターを使う（Windowsサポート）
- 変換アダプターを使う場合は「PC側の端子 → モニター側の端子」の向きが合っているか確認する

### 2. 接続して認識されるか確認する

- モニターの入力切替（HDMI1・DisplayPort など）が、ケーブルを差した端子と一致しているか
- Windowsは`Win`+`P`を押し、「拡張」を選ぶ
- Windowsは「設定 > システム > ディスプレイ」で「識別」「検出」を試す
- Macは「システム設定 > ディスプレイ」を開き、Optionキーを押すと現れる「検出」を試す
- 映らないときは、差し直し、別のケーブル、別のポート、再起動の順で試す

### 3. 配置とメイン画面を決める

ディスプレイ設定の図でアイコンをドラッグし、実際の並びに合わせて「適用」を押します。マウスが画面の端で行き来できるか、メインにしたい画面がタスクバーやアプリの初期表示位置になっているかを確認します。ノートPCでは内蔵画面を含めるか、蓋を閉じても表示を維持する設定かを決めておきます。

### 4. 解像度・拡大率・リフレッシュレートを合わせる

- 解像度と拡大率はディスプレイごとに設定できる
- まず「推奨」を選び、文字の大きさを見ながら調整する
- リフレッシュレートは「詳細表示」から選ぶ。現在の解像度で対応しない値にはアスタリスクが付く（Windowsサポート）
- 2台の拡大率を大きく変えると、マウスの移動速度が画面ごとに違って感じる

### 5. 机の配置を整える

メイン画面は正面、サブ画面は左右どちらかに少し角度を付けて置くと首の向きが安定します。画面の上端が目の高さ程度になるように高さを調整し、文字が読みやすい距離まで体を寄せるのではなく、画面を手前に寄せて距離を詰めます。高さが足りないときは[モニター台の選び方](/sns-affiliate-loop/2026/12/11/monitor-riser-checklist/)が参考になります。

### 6. よくあるトラブル

- 分配器（スプリッター）は同じ映像の「複製」になり、別々の画面にはできない（Windowsサポート）
- 画面が固まったら`Win`+`Ctrl`+`Shift`+`B`でグラフィックドライバーをリセットする
- KVMスイッチは1組のモニター・キーボード・マウスを複数のPCで共有する道具。2画面を2台のPCで共有したいときは、対応するチャンネル数を確認する
- Macでは本体の技術仕様に記載された対応ディスプレイ数を超えないこと、正しいケーブルやアダプターを使うことが前提になる（Appleサポート）

2台目を足したら、1週間ほど使ってから配置と拡大率を見直すと、肩や目の疲れに気づきやすくなります。

この記事にはアフィリエイト広告を含みます。

## 参考資料

- [ページ](https://support.microsoft.com/ja-jp/windows/hardware/display-graphics/how-to-use-multiple-monitors-in-windows) (確認日: 2026-12-12)
- [ページ](https://support.microsoft.com/ja-jp/windows/hardware/display-graphics/troubleshoot-external-monitor-connections-in-windows) (確認日: 2026-12-12)
- [ページ](https://support.microsoft.com/ja-jp/windows/hardware/display-graphics/change-your-screen-resolution-and-layout-in-windows) (確認日: 2026-12-12)
- [ページ](https://support.microsoft.com/ja-jp/windows/hardware/display-graphics/change-the-refresh-rate-on-your-monitor-in-windows) (確認日: 2026-12-12)
- [ページ](https://support.apple.com/guide/mac-help/connect-an-external-display-mchl7c7ebe08/mac) (確認日: 2026-12-12)
- [ページ](https://support.apple.com/guide/mac-help/extend-mirror-mac-desktop-multiple-displays-mchlb5f905a1/mac) (確認日: 2026-12-12)
