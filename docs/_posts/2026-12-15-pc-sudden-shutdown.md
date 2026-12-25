---
layout: post
title: "PCが勝手にシャットダウンするとき — 異常な熱やにおいがある場合の対応から順に確認する"
description: "PCが勝手にシャットダウンするときに、異常な熱・におい・膨らみがないかの安全確認、電源と接続、熱と通風、症状による切り分けの順で確認する手順を整理します。"
category: device
translation_key: pc-sudden-shutdown
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-54008.svg
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2F%E3%83%91%E3%82%BD%E3%82%B3%E3%83%B3%2F&ut=eyJwYWdlIjoidXJsIiwidHlwZSI6InRleHQiLCJjb2wiOjF9"
affiliate_advertiser: "楽天市場"
---

作業中に電源が落ちると、保存前のデータを失うだけでなく、機器の異常が疑われます。原因は電源まわりから熱、ドライバーや更新まで幅広いため、順番に切り分けることが大切です。ただし本体が異常に熱い、焦げたようなにおいがする、バッテリーが膨らんでいるなどの症状がある場合は、確認を続ける前に使用を中止してください。

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="PCが勝手にシャットダウンするときは異常の有無、電源と接続、熱と通風、症状による切り分けの順に確認する">
<defs><marker id="arr54008" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. 異常の有無</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr54008)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. 電源・接続</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr54008)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. 熱と通風</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr54008)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. 症状で絞る</text>
</svg>
<figcaption>機器の異常が疑われる場合は、原因の切り分けより使用中止とメーカーへの相談を優先します。</figcaption>
</figure>

## 異常な熱・におい・膨らみがないか見る

最初に、本体やACアダプターが触れないほど異常に熱くなっていないか、焦げたようなにおいや煙がないか、バッテリー部分が膨らんだり本体が変形したりしていないかを確認します。該当する場合は無理に起動せず、使用を中止して電源コードを抜き、メーカーのサポートに相談してください。膨らみを押したり、本体を分解したりしないでください。異常がない場合も、においや膨らみが後から現れたらすぐに使用を止めます。

## 電源まわりと接続を確認する

ACアダプターや電源ケーブルが本体とコンセントの両方にしっかり挿さっているか、ケーブルに断線や被覆の損傷がないかを見ます。電源タップを使っている場合は、他の機器を外して直接コンセントにつなぐ切り分けも有効です。ノートPCでは充電ランプの点灯と残量を確認し、残量低下で切れているだけではないかを区別します。デスクトップPCの電源ユニット内部は分解せず、異常が疑われるときはメーカーに相談します。また、シャットダウンではなくスリープから戻らないだけの場合は、症状自体が異なるため切り分けて考えます。

## 熱と通風、起動時の状態を見る

通風口が壁や布でふさがれていないか、柔らかいものの上で使っていないか、ファンの音が普段より大きい状態が続いていないかを確認します。高温になると保護のために電源が落ちる場合があるため、負荷の高い作業中や長時間使用後に落ちる場合は熱も疑います。ほこりの掃除などは機器の説明書に従い、本体を開ける分解は行わないでください。再起動後すぐに落ちる場合や、起動途中で止まる場合は、電源まわりと熱の両方を疑い、繰り返し起動を試さずメーカーの案内に従います。

## 症状から切り分ける

| 症状 | 疑う場所 | 確認すること |
| --- | --- | --- |
| 負荷の高い作業中だけ落ちる | 熱・通風 | 通風口、設置場所、ファンの音 |
| ケーブルに触れると切れる | 電源・接続 | ケーブルの挿入と損傷、別コンセント |
| 更新の後から落ちるようになった | 更新・ドライバー | 更新履歴とエラーの記録 |
| 青い画面の後に再起動する | システムのエラー | イベントビューアーの時刻前後の記録 |

Windowsのイベントビューアーで、電源が落ちた時刻の前後にエラーが記録されていないかを確認すると、熱の問題かソフトウェアの問題かを絞りやすくなります。Microsoftの案内でも、予期せぬ再起動や停止エラーは発生時の状況を記録して切り分けることが勧められています。

## まとめ

- 異常な熱、におい、煙、膨らみがあれば使用を中止し、メーカーに相談する
- ACアダプター、ケーブル、コンセントへの接続を確認する
- 通風口のふさぎや設置場所など、熱がこもる条件を見直す
- 落ちた時刻と症状から疑う場所を絞り、繰り返す場合はサポートに問い合わせる

スリープからの復帰で止まる場合は[PCがスリープから復帰しないときの確認](/sns-affiliate-loop/2026/12/15/pc-sleep-wake-fail/)、作業環境全体の見直しは[周辺機器の整理とUSBハブの選び方](/sns-affiliate-loop/2026/12/09/iteration-105-home-office-peripherals/)も参考にしてください。

## 参考資料

- Microsoft サポート「Troubleshooting Windows unexpected restarts and stop code errors」: [ページ](https://support.microsoft.com/windows/resolving-blue-screen-errors-in-windows-60b01860-58f2-be66-7516-5c45a66ae3c6) (確認日: 2026-12-15)
- Microsoft サポート「Shut down, sleep, or hibernate your PC」: [ページ](https://support.microsoft.com/en-us/windows/experience/power-battery/shut-down-sleep-or-hibernate-your-pc) (確認日: 2026-12-15)
- Microsoft サポート「Caring for your battery in Windows」: [ページ](https://support.microsoft.com/en-us/windows/experience/power-battery/caring-for-your-battery-in-windows) (確認日: 2026-12-15)
