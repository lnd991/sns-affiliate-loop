---
layout: post
title: "モニターの接続が切れるときの切り分け — 一瞬消える・繰り返す場合の確認順"
description: "モニターの映像が一瞬消える、ケーブルに触れると切れる、特定の作業で接続が落ちるときに、切れ方の記録、ケーブルと端子、電源と周辺機器、ドライバーと表示設定、モニター側かPC側かの切り分けの順で確認する手順を整理します。"
category: device
translation_key: monitor-connection-drops
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52006.svg
---

モニターの映像が一瞬消えてすぐ戻る、ケーブルに触れると切れる、特定の作業でだけ落ちる――この「切れる」症状は、画面がまったく映らないときとは原因の見当が違います。繰り返し切れる場合は、ケーブル、電源と周辺機器、ドライバー、モニター側かPC側か、の順に切り分けると絞り込みやすくなります。作業を止めずに確認できる順番を整理します。

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="接続が切れるときは症状の記録、ケーブルと端子、電源と周辺機器、ドライバー、別機器での確認の順に行う">
<defs><marker id="arr-monitor-connection-drops" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="80" y="82" text-anchor="middle" fill="#ffffff" font-size="15">1. 切れ方を記録</text>
<path d="M155 75H165" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-monitor-connection-drops)"/>
<rect x="170" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="240" y="82" text-anchor="middle" fill="#ffffff" font-size="15">2. ケーブル・端子</text>
<path d="M315 75H325" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-monitor-connection-drops)"/>
<rect x="330" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="400" y="82" text-anchor="middle" fill="#ffffff" font-size="15">3. 電源・周辺機器</text>
<path d="M475 75H485" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-monitor-connection-drops)"/>
<rect x="490" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="560" y="82" text-anchor="middle" fill="#ffffff" font-size="15">4. ドライバー</text>
<path d="M635 75H645" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-monitor-connection-drops)"/>
<rect x="650" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="720" y="82" text-anchor="middle" fill="#ffffff" font-size="15">5. 別機器で確認</text>
</svg>
<figcaption>切れ方を記録してから、負担の少ない順に確認します。</figcaption>
</figure>

## まず「切れ方」を記録する

同じ「切れる」でも、きっかけで見る場所が変わります。再現した状況を数回メモすると、次に試す場所が決まります。

| 切れ方 | 疑う場所 | まず試すこと |
| --- | --- | --- |
| ケーブルや机に触れると切れる | 端子・ケーブル | 両端を差し直し、別ケーブルと交換する |
| 特定のアプリや作業で切れる | ドライバー・アプリ | ドライバーをリセットし、アプリを止めて比べる |
| スリープ復帰後や電源の変化で切れる | 電源・省電力設定 | 別のコンセントに変え、省電力の設定を見直す |
| 何もしなくても数秒おきに切れる | モニター・PC本体 | 別モニター・別PCで切り分ける |

## ケーブルと端子を先に疑う

最初に見るのは、映像ケーブルと端子です。両端を抜いて差し直し、コネクタの曲がりや被覆の傷みを確認します。ケーブルが引っ張られて端子に力がかかると接触が不安定になりやすいので、余裕をもたせて配線します。整理の仕方は[ケーブル整理の記事](/sns-affiliate-loop/2026/12/09/iteration-085-home-office-cable-management/)も参考になります。

交換用のケーブルがある場合は、それで映るかを比べます。Microsoftのサポート情報では、ケーブルを交換して動作するなら、以前のケーブルに問題があったと判断できるとされています。HDMIケーブルの選び方は[HDMIケーブルの導入前確認](/sns-affiliate-loop/2026/12/11/hdmi-cable-checklist/)に整理しています。ドック、ドングル、アダプターなどの周辺機器は競合の原因になることがあるため、いったん外して直接つなぐのも有効です。VESAのDisplayPortのFAQでは、USB-CからDisplayPortの受け口に変換するアダプターは、画質の低下や間欠的な動作、映像が出ない原因になりうるため推奨されないと説明されています。

## 電源と周辺機器の影響を外す

次に、映像以外の要素を外します。外付けハードディスク、USB機器、プリンターなどを1つずつ外すと、原因の候補を減らせます（Dellのサポート情報）。モニターの電源は別のコンセントに変えてみます。明るさやエコ設定、スリープ移行の時間も、切れるタイミングと重なっていないか見ておきます。

## ドライバーと表示設定を確認する

ケーブルと周辺機器に問題がなければ、Windows側を確認します。まずWindowsキー + Ctrl + Shift + Bでグラフィックスドライバーをリセットします。これで直らない場合は再起動し、最近の更新後に始まったなら、デバイスマネージャーの「ディスプレイ アダプター」からドライバーを元に戻します（Microsoft、Dell）。

ちらつきが続く場合、Microsoftのサポート情報では、タスクマネージャー自体がちらつくかで原因を分けています。全体と一緒にちらつくならディスプレイ ドライバー、マネージャーは正常で他の画面だけちらつくなら、互換性のないアプリが原因の可能性があります。解像度と拡大率は推奨値に戻し、更新後ならドライバーの再インストールも試します。安定しない場合は、セーフモードで同じ症状が出るかを見ます（Dell）。

## モニター側かPC側かを切り分ける

最後に、原因がモニター側かPC側かを決めます。ケーブルを変える、PCの別の映像出力端子に差す、モニターを別のPCで使う、別のモニターを同じPCで使う、の4つを順に試します。Microsoftのサポート情報でも、外部モニターを別のシステムで使うことで切り分けられるとされています。

モニター単体で切れるなら、OSDから工場出荷時の設定に戻す手順も案内されています（Dell）。PC側で切れるなら、複数モニターの構成を見直し、グラフィックスカード側の端子に差しているかも確認します。型番、接続方式、症状が始まった時期、試したことをメモすると、メーカーへの相談が早く進みます。モニターがまったく認識されない場合は[モニターが認識されないときの確認順](/sns-affiliate-loop/2026/12/15/monitor-not-detected/)も参考にしてください。

## まとめ

- 切れ方はきっかけごとに分けて記録する
- 最初はケーブルと端子を差し直し、交換して比べる
- ドック・アダプター・周辺機器を外して変化を見る
- ドライバーのリセット・ロールバック・再インストールを試す
- 別ケーブル・別端子・別モニター・別PCで、モニター側かPC側かを決める

あわせて読みたい: [キーボードの接続が切れるときの切り分け — 有線・無線・省電力の順に確認する](/sns-affiliate-loop/2026/12/15/keyboard-connection-drops/), [ヘッドセットの接続が切れるときの切り分け](/sns-affiliate-loop/2026/12/15/headset-connection-drops/)、[マウスの接続が切れるときの切り分け — 切れ方と接続方式から原因を絞る](/sns-affiliate-loop/2026/12/15/mouse-connection-drops/)

## 参考資料

- Microsoft サポート「Windows での画面のちらつきのトラブルシューティング」: [ページ](https://support.microsoft.com/ja-jp/windows/hardware/display-graphics/troubleshoot-screen-flickering-in-windows) (確認日: 2026-12-15)
- Microsoft サポート「Windows での外部モニター接続のトラブルシューティング」: [ページ](https://support.microsoft.com/ja-jp/windows/hardware/display-graphics/troubleshoot-external-monitor-connections-in-windows) (確認日: 2026-12-15)
- Dell「デル製モニターのディスプレイまたはビデオの問題をトラブルシューティングする方法」: [ページ](https://www.dell.com/support/kbdoc/ja-jp/000132354) (確認日: 2026-12-15)
- VESA「FAQ - DisplayPort」: [ページ](https://www.displayport.org/faq/) (確認日: 2026-12-15)
