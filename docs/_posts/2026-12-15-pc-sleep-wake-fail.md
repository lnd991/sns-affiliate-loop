---
layout: post
title: "PCがスリープから復帰しないときの確認 — 電源状態と外付け機器から順に見る"
description: "PCがスリープから復帰しないときに、電源と画面の状態、復帰方法の違い、外付け機器、電源設定とドライバーの順で安全に確認する手順を整理します。"
category: device
translation_key: pc-sleep-wake-fail
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-53006.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=%E3%83%91%E3%82%BD%E3%82%B3%E3%83%B3&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

スリープから戻らないように見えるときは、完全に停止している場合と、画面だけ映っていない場合があります。データが残っている可能性もあるため、長押しで強制終了する前に、電源状態と復帰方法から順に確認します。

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="PCがスリープから復帰しないときは電源状態、復帰方法、外付け機器、設定・ドライバーの順に確認する">
<defs><marker id="arr53006" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. 電源・画面</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr53006)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. 復帰方法</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr53006)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. 外付け機器</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr53006)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. 設定・ドライバー</text>
</svg>
<figcaption>強制終了の前に電源状態と復帰方法を確認すると、作業中のデータを失わずに済みやすくなります。</figcaption>
</figure>

## 電源と画面の状態を見る

電源ランプやファンの音、キーボードのランプで、PCに電源が入っているかを見ます。ノートPCはACアダプターが接続されているか、バッテリーが切れていないかを確認します。モニターだけが映らない場合は、モニター側の入力切替と明るさも見ます。ファンが回っているのに画面が真っ暗な場合は、しばらく待ってから次の確認に進みます。

## 復帰の方法を確認する

Microsoftの「Shut down, sleep, or hibernate your PC」では、多くのPCでは電源ボタンを押すと復帰し、機種によってはキーボードのキーやマウスのクリック、ノートPCの蓋を開けることで復帰する場合があると案内されています。自分の機種の復帰方法は取扱説明書やメーカーのページで確認します。

## 外付け機器を切り分ける

復帰しないときは、USBハブや外付けドライブなどの機器を外し、接続し直すことで症状が変わるかを見ます。同ページでも、スリープや休止状態からの復帰後に機器が動かない場合は、切断と再接続や再起動で確認するよう案内されています。外した状態で復帰する場合は、次に機器を1つずつ戻して比べます。

## 電源設定とドライバーを確認する

復帰するようになったら、同じ条件で再現するかを確認します。コマンドプロンプトで `powercfg /devicequery wake_armed` を実行すると、復帰できるデバイスの一覧を確認できます。また `powercfg /lastwake` は前回の復帰情報を示します。Microsoft Learnの「Powercfg command-line options」に各オプションが説明されています。

Windows Updateで推奨ドライバーを確認し、ディスプレイやチップセット周りの更新がある場合はメーカー手順に従います。設定を変える場合は、変更内容をメモしておきます。

## 症状から切り分ける

| 症状 | 疑う場所 | 確認すること |
| --- | --- | --- |
| ランプも音もない | 電源・バッテリー | AC接続、充電、電源ボタン |
| ファンは回るが画面が暗い | 画面・復帰方法 | 入力切替、機種の復帰方法 |
| 外付け機器を外すと復帰する | 外付け機器 | 1つずつ戻して比べる |
| 特定の条件でのみ起きる | 電源設定・ドライバー | powercfg、Windows Update |

## まとめ

- 電源ランプ、AC接続、モニターの入力状態から確認する
- 強制終了の前に、機種ごとに異なる復帰方法を試す
- 外付け機器を外して復帰するか比べ、1つずつ戻す
- 再現する条件を記録し、powercfgとドライバーを確認してから相談する

PCの維持確認は[在宅ワークPCのメンテナンス](/sns-affiliate-loop/2026/12/09/iteration-079-home-office-pc-maintenance/)、PCの状態確認は[中古PCのWindows 11確認](/sns-affiliate-loop/2026/12/09/iteration-066-used-pc-windows11/)も参考にしてください。

この記事にはアフィリエイト広告を含みます。

## 参考資料

- Microsoft サポート「Shut down, sleep, or hibernate your PC」: [ページ](https://support.microsoft.com/en-us/windows/experience/power-battery/shut-down-sleep-or-hibernate-your-pc) (確認日: 2026-12-15)
- Microsoft Learn「Powercfg command-line options」: [ページ](https://learn.microsoft.com/en-us/windows-hardware/design/device-experiences/powercfg-command-line-options) (確認日: 2026-12-15)
- Microsoft サポート「Automatically get recommended and updated hardware drivers」: [ページ](https://support.microsoft.com/en-us/windows/hardware/drivers/automatically-get-recommended-and-updated-hardware-drivers) (確認日: 2026-12-15)
