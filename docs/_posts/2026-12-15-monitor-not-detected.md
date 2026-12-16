---
layout: post
title: "モニターが認識されないときの確認順"
description: "モニターがPCに認識されないときに、症状の分け方、ケーブルと端子、モニター側の入力切替、別機器での切り分け、Windowsの設定とドライバーの順で確認する手順を整理します。"
category: device
translation_key: monitor-not-detected
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-56025.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=%E3%83%A2%E3%83%8B%E3%82%BF%E3%83%BC&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

モニターをつないだのに Windows の画面設定に表示が出ない、2台目だけ認識されない――こうした状態は、故障とは限りません。ケーブルや端子、入力切替、PC側の設定のどこかで接続が成立していないだけのこともあります。上流から確認する順番を整理します。

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="モニターの認識確認は接続と端子、入力切替、別機器での確認、Windows設定、ドライバーの順に行う">
<defs><marker id="arr-monitor-not-detected" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="80" y="82" text-anchor="middle" fill="#ffffff" font-size="15">1. 接続・端子</text>
<path d="M155 75H165" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-monitor-not-detected)"/>
<rect x="170" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="240" y="82" text-anchor="middle" fill="#ffffff" font-size="15">2. 入力切替</text>
<path d="M315 75H325" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-monitor-not-detected)"/>
<rect x="330" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="400" y="82" text-anchor="middle" fill="#ffffff" font-size="15">3. 別機器で確認</text>
<path d="M475 75H485" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-monitor-not-detected)"/>
<rect x="490" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="560" y="82" text-anchor="middle" fill="#ffffff" font-size="15">4. Windows設定</text>
<path d="M635 75H645" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-monitor-not-detected)"/>
<rect x="650" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="720" y="82" text-anchor="middle" fill="#ffffff" font-size="15">5. ドライバー</text>
</svg>
<figcaption>接続から確認し、問題が見つかった段階でその箇所に対処します。</figcaption>
</figure>

## 症状を分けてから確認する

一口に「映らない」と言っても、止まっている場所は違います。先に症状を分けると、見るべき箇所を絞れます。

| 症状 | 疑う場所 | 最初に確認すること |
| --- | --- | --- |
| 画面が真っ暗 | 電源・ケーブル | 電源ランプと接続 |
| メニューは出るが、PCの設定に表示されない | 端子・入力切替・ドライバー | ケーブルの種類と差し込み先 |
| 2台目だけ認識されない | 映像出力の数・ドック | 端子の数と周辺機器 |

## ケーブルと端子を上流から確認する

まず、ドック、ドングル、アダプターなどの周辺機器を外します。Microsoftのサポート情報では、これらが接続されていると競合が生じることがあるとされています。ケーブルは両端を差し直し、コネクタの曲がりや被覆の傷みを見ます。交換して映るなら、元のケーブルが原因です。

デスクトップPCでは、グラフィックスカード側の端子に差しているかを確認し、複数の端子があれば別の端子も試します（Microsoft）。USB Type-Cは、すべてのポートが映像を出せるわけではありません。Dellのサポート情報では、コネクタの下のロゴで対応可否を確認でき、10Wや5WのUSBポートは映像非対応の例とされています。配線が乱れているときは、[ケーブル整理の記事](/sns-affiliate-loop/2026/12/09/iteration-085-home-office-cable-management/)も参考になります。

## モニター側の入力切替と設定を確認する

入力切替が、ケーブルを差している端子と一致しているかを見ます。HDMI 2に差しているのにモニター側がHDMI 1のままだと、信号は受け取れません。Dellのサポート情報では、オンスクリーンメニュー（OSD）から工場出荷時の設定にリセットする手順も案内されています。明るさが最小だと、映っていないように見えることもあります。

## 別のモニター・別のPCで切り分ける

ケーブルと端子を変えてもだめなら、モニターを別のPCにつなぐ、別のモニターを同じPCにつなぐ、という2方向で試します。Microsoftのサポート情報では、外部モニターを別のシステムで使うことで切り分けられるとされ、Dellも別のモニターとの交換を案内しています。別のPCで映るならPC側、映らないならモニター側の可能性が高いと判断できます。ドックやアダプターを挟んでいる場合は、外した状態でも確認します。モニターに「信号なし」と出ているだけなら、[信号なしの切り分け記事](/sns-affiliate-loop/2026/12/15/iteration-145-device-monitor-no-signal/)も参考になります。

## Windowsの設定とドライバーを確認する

PCは動いているのにモニターが出てこないときは、Windows側も見ます。Windowsキー + Pで「拡張」が選ばれているかを確認します（Microsoft）。ディスプレイ設定に「検出」ボタンがあれば、押して再検出も試します。デバイスマネージャーの「ディスプレイ アダプター」では、製造元と警告マークの有無を確認できます。

次に、Windowsキー + Ctrl + Shift + Bでグラフィックスドライバーをリセットできる場合があります（Microsoft）。変化がなければ再起動し、それでもだめならディスプレイ ドライバーのロールバックや再インストールを検討します。更新後に起きた問題ならロールバックが効くことがあり、そうでなければメーカー公式サイトの最新ドライバーを入れます（Microsoft、Dell）。表示の調整は、[リフレッシュレート設定の記事](/sns-affiliate-loop/2026/12/13/monitor-refresh-rate-checklist/)も参考になります。

それでも認識されない場合は、セーフモードで起動して表示を確認します。Dellのサポート情報では、セーフモードで正常に動くなら常駐プログラムやドライバーが原因の可能性があるとされています。型番、接続方式、症状が始まった時期、試した結果をメモしてメーカーに相談し、保証期間や修理窓口は公式サポートページで確認します。

## まとめ

- 症状を「映らない」「設定に出ない」「2台目だけ」に分ける
- ドックやアダプターを外し、ケーブルと端子（Type-Cの映像対応を含む）を見る
- 別のモニター・別のPCで、モニター側かPC側かを切り分ける
- Windowsキー + P、ドライバーのリセット・更新・再起動を試し、直らなければ記録してサポートへ

この記事にはアフィリエイト広告を含みます。

## 参考資料

- Microsoft「Windows での外部モニター接続のトラブルシューティング」: [ページ](https://support.microsoft.com/ja-jp/windows/hardware/display-graphics/troubleshoot-external-monitor-connections-in-windows) (確認日: 2026-12-15)
- Dell「デル製モニターのディスプレイまたはビデオの問題をトラブルシューティングする方法」: [ページ](https://www.dell.com/support/kbdoc/ja-jp/000132354) (確認日: 2026-12-15)
- Dell「USB Type-Cポートを使用してモニターを接続したときにディスプレイまたはビデオが表示されない」: [ページ](https://www.dell.com/support/kbdoc/ja-jp/000217958/no-display-or-video-when-connecting-monitor-using-a-usb-type-c-port) (確認日: 2026-12-15)
