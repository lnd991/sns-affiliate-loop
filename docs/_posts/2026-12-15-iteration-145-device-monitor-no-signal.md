---
layout: post
title: "モニターに「信号なし」と出たら、PCと画面どちらが悪い？"
description: "モニターに信号が入らないとき、電源・入力切替・ケーブル・接続ポート・PC側の設定・モニター本体の順に確認し、原因がモニターかPCかを切り分ける手順を整理します。"
category: device
translation_key: iteration-145-device-monitor-no-signal
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-51001.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=HDMI%E3%82%B1%E3%83%BC%E3%83%96%E3%83%AB%204K%2060Hz%202m&tag=loopbg-22"
affiliate_advertiser: "Amazon（HDMIケーブル 4K 60Hz 2m）"
---

**結論：**信号なしの原因がケーブルの規格不足なら、設定では直りません。

「信号なし」「No Signal」「HDMIケーブルを確認」――モニターにこの表示が出ても、モニター本体が壊れているとは限りません。電源、入力切替、ケーブル、PC側の設定のどこかで映像信号が届いていないだけのこともあります。ここでは、メーカーのサポート情報をもとに、確認する順番を整理します。

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="信号なしの切り分けは電源、入力切替、ケーブル、別機器での確認、Windows設定の順に行う">
<defs><marker id="arr145" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="80" y="82" text-anchor="middle" fill="#ffffff" font-size="15">1. 電源・ランプ</text>
<path d="M155 75H165" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr145)"/>
<rect x="170" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="240" y="82" text-anchor="middle" fill="#ffffff" font-size="15">2. 入力切替</text>
<path d="M315 75H325" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr145)"/>
<rect x="330" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="400" y="82" text-anchor="middle" fill="#ffffff" font-size="15">3. ケーブル・端子</text>
<path d="M475 75H485" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr145)"/>
<rect x="490" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="560" y="82" text-anchor="middle" fill="#ffffff" font-size="15">4. 別機器で確認</text>
<path d="M635 75H645" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr145)"/>
<rect x="650" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="720" y="82" text-anchor="middle" fill="#ffffff" font-size="15">5. Windows設定</text>
</svg>
<figcaption>映らないときは、前の段階から順に確認し、問題が見つかった段階で対処します。</figcaption>
</figure>

## 表示されたメッセージと電源を確認する

まず、モニターに表示されている文言を読みます。「信号なし」は映像信号が届いていないこと、「HDMIケーブルを確認」は接続そのものを疑うメッセージです。どちらも電源が入っている前提の表示なので、まず電源まわりを見ます。

Dellのサポート情報では、電源ボタンなどのインジケーターライトが点灯していない場合は電源の問題が疑われるとされています。モニターが正常な電源コンセントに接続されているかを確認し、電源コードを抜いて数分待ってから差し直すと、電源まわりの状態をリセットできます。Microsoftのサポート情報でも、モニターが接続され、電源に接続され、電源が入っていることを確認するとされています。

## 入力切替とケーブル・ポートを確認する

次に、モニターの入力切替が、実際にケーブルを差している端子と一致しているかを見ます。HDMI 2に差しているのにモニター側がHDMI 1のままだと、信号は表示されません。

ケーブルは両端を一度抜いて差し直し、コネクタの曲がりや被覆の傷みがないかを確認します。別のケーブルに交換して映るなら、元のケーブルが原因だと分かります。デスクトップPCでは、マザーボード側ではなくグラフィックスカードの映像出力端子に差しているかも確認します。複数の映像出力端子があれば、別の端子も試します。

配線が乱れている場合は、ケーブル整理の記事も参考にしてください。

## モニター側かPC側かを切り分ける

ケーブルを変えても映らないときは、原因がモニター側かPC側かを見分けます。モニターを別のPCにつなぐ、別のモニターを同じPCにつなぐ、という2方向で確認します。

Microsoftのサポート情報でも、外部モニターを別のシステムで使うことで、モニター側かPC側かを切り分けられるとされています。Dellのサポート情報では、モニターを別のコンピューターに接続して映るならコンピューターのグラフィックスカード側、映らないならモニターのセルフテストを行います。表示されなければ、修理をサポートに相談するとされています。

切り分けの前に、ドック、ドングル、アダプターなどの周辺機器をいったん外すと、競合の可能性を減らせます。画面がちらつく、縞が出るといった症状がある場合は、画面のちらつきを切り分ける記事も合わせて確認してください。

## Windows側の設定を確認する

PCは動いているのに画面が出ないときは、Windows側も確認します。Windowsキー + Pで「拡張」が選ばれているかを見ます。別画面だけに出力されていることがあるためです。

Windowsキー + Ctrl + Shift + Bでグラフィックドライバーをリセットできる場合があります。変化がなければ再起動し、だめならディスプレイドライバーのロールバックや再インストールを検討します。デバイスマネージャーの「ディスプレイアダプター」で製造元と名前を確認できます。

画面の設定を見直すときは、リフレッシュレート設定の記事も参考になります。セーフモードで起動して表示されるなら、常駐プログラムやドライバーが原因の可能性があります。

## モニター設定のリセットと、それでも直らないとき

モニターの明るさが最小だと、電源が入っていても映っていないように見えます。Dellのサポート情報では、明るさを最大にする、OSDメニューから工場出荷時設定にリセットする、物理的な損傷がないか確認する、といった手順が紹介されています。

症状が残る場合は、型番、表示メッセージ、接続方式、始まった時期をメモしてメーカーに相談します。保証期間や修理窓口は公式サポートページで確認します。

## まとめ

- 「信号なし」は故障とは限らず、電源・入力切替・ケーブル・PC設定のどれかで信号が届いていない
- 電源ランプ、入力切替、ケーブルの差し直しと交換、別の端子の順に確認する
- 別のモニターとPCで試して、モニター側かPC側かを切り分ける
- Windowsの拡張表示とドライバーのリセット、明るさと工場出荷時設定を確認し、直らなければ型番と症状を記録して相談する

## 条件に合うものを探す（PR）

<!-- affiliate-cta-20270103 -->
この記事にはアフィリエイト広告を含みます。信号なしの原因がケーブルの規格不足なら、設定では直りません。4K・60Hz対応と明記されたHDMIケーブルに替えるのが安い失敗回避です。

<a href="https://www.amazon.co.jp/s?k=HDMI%E3%82%B1%E3%83%BC%E3%83%96%E3%83%AB%204K%2060Hz%202m&tag=loopbg-22" rel="sponsored nofollow noopener" target="_blank" data-affiliate="1" data-ad-name="article-cta-body">4K対応HDMIケーブルを見る →</a>

## あわせて読みたい

- [モバイルルーターが再接続を繰り返す、回線かWi-Fiか](/sns-affiliate-loop/2026/12/15/mobile-router-reconnects/)
- [Wi-Fiが何度も切れる、再接続と再起動はどう違う？](/sns-affiliate-loop/2026/12/15/router-reconnects/)
- [マイクが切れるのはUSBか省電力か、切れ方で切り分ける](/sns-affiliate-loop/2026/12/15/microphone-connection-drops/)

## 参考資料

- Microsoft「Windows での外部モニター接続のトラブルシューティング」: [ページ](https://support.microsoft.com/ja-jp/windows/hardware/display-graphics/troubleshoot-external-monitor-connections-in-windows) (確認日: 2026-12-15)
- Microsoft「Windows の空白の画面のトラブルシューティング」: [ページ](https://support.microsoft.com/ja-jp/windows/hardware/display-graphics/troubleshooting-blank-screens-in-windows) (確認日: 2026-12-15)
- Dell「デル製モニターのディスプレイまたはビデオの問題をトラブルシューティングする方法」: [ページ](https://www.dell.com/support/kbdoc/ja-jp/000132354) (確認日: 2026-12-15)
- Dell「コンピューターの電源は入るが表示されない：ディスプレイの問題のトラブルシューティング」: [ページ](https://www.dell.com/support/contents/ja-jp/article/product-support/self-support-knowledgebase/monitor-screen-video/monitors-and-screens) (確認日: 2026-12-15)
