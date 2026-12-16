---
layout: post
title: "タッチパッドのジェスチャーが効かないとき — 設定のオン・オフからドライバまで順に確認する"
description: "タッチパッドのジェスチャーが効かないときに、ジェスチャー設定のオン・オフ、マウス接続時の無効化、感度、ドライバと再起動の順で確認する手順を整理します。"
category: device
translation_key: touchpad-gesture-not-working
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-54004.svg
affiliate: true
affiliate_link: "https://yahoo.jp/rgv2rw"
affiliate_advertiser: "Yahoo!ショッピング"
---

2本指スクロールや3本指スワイプが効かなくなると、タッチパッドの移動だけでは作業が進みにくくなります。原因はジェスチャー自体がオフになっている場合もあれば、マウスを接続したときに無効化される設定の場合もあります。設定から順に確認します。

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="タッチパッドのジェスチャーが効かないときは設定のオン・オフ、マウス接続時の扱い、感度、ドライバの順に確認する">
<defs><marker id="arr54004" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. 設定のオン・オフ</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr54004)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. マウス接続時の扱い</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr54004)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. 感度</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr54004)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. ドライバ・再起動</text>
</svg>
<figcaption>ジェスチャーは設定で切れていることが多いので、まずオン・オフを確認します。</figcaption>
</figure>

## ジェスチャー設定のオン・オフを見る

最初に「設定」→「Bluetoothとデバイス」→「タッチパッド」を開き、タッチパッド自体がオンか、各ジェスチャーが有効かを見ます。Windowsのタッチジェスチャーでは、指の本数や動きによって実行される動作が変わります。Microsoftの「Windowsのタッチ ジェスチャ」も、ジェスチャーの種類と設定の場所を案内しています。機種によってはタッチパッドの角をダブルタップしてオン・オフを切り替えるものもあります。

## マウス接続時の扱いを見る

マウスを接続しているときだけジェスチャーが効かない場合は、マウス接続時の設定を確認します。Windowsのタッチパッド設定には、マウス接続時にタッチパッドを有効のままにするかどうかの項目があります。普段マウスを使う作業で無効化がオンになっていると、マウスを外した直後も効かないように見えます。ノートPCのファンクションキーでタッチパッド自体が無効になっている機種もあるため、キーの表示も見ます。

## 感度と手の置き方を見る

ジェスチャーがたまにしか効かない場合は、感度を見直します。設定の「タッチパッドの感度」を少し上げると、軽く触れただけの操作も拾いやすくなります。逆に、キーボードに手が触れて誤動作する場合は感度を下げます。Microsoftの「Windowsのタッチパッドの問題を修正する」でも、感度と設定の確認が基本手順に挙げられています。また、乾いた手で試す、保護シートやケースがタッチパッドに触れていないか見る、といった素朴な確認も有効です。

## ドライバと再起動で確認する

設定を戻しても直らない場合は、PCを再起動してから同じジェスチャーを試します。それでもだめなら、デバイスマネージャーでタッチパッドのドライバーを確認し、Windows Updateで更新がないか見ます。メーカーのユーティリティがジェスチャーを上書きしている機種もあるため、最近入れたユーティリティがあれば止めて確認します。最終的には、移動だけ効くか、クリックだけ効くかで症状を分けてメーカーに伝えます。

## 症状から切り分ける

| 症状 | 疑う場所 | 確認すること |
| --- | --- | --- |
| すべてのジェスチャーが効かない | 設定のオン・オフ | タッチパッドと各ジェスチャーの項目 |
| マウス接続中だけ効かない | マウス接続時の設定 | 接続時に有効にする項目 |
| たまに効かない | 感度 | 感度を上げて手の置き方も確認 |
| 移動も効かない | 本体・ドライバ | 再起動、更新、別入力で切り分け |

## まとめ

- タッチパッドとジェスチャー設定がオンか確認する
- マウス接続時の無効化設定とファンクションキーを見る
- 感度を調整し、手の置き方と保護シートを確認する
- 再起動とドライバ更新でも直らなければメーカーへ

周辺機器全体の見直しは[在宅ワークの周辺機器選び](/sns-affiliate-loop/2026/12/09/iteration-105-home-office-peripherals/)、カーソルの不安定さは[マウスポインターがdriftするとき](/sns-affiliate-loop/2026/12/15/mouse-pointer-drift/)も参考にしてください。

この記事にはアフィリエイト広告を含みます。

## 参考資料

- Microsoft サポート「Touch gestures for Windows」: [ページ](https://support.microsoft.com/en-us/windows/hardware/input-devices/touch-gestures-for-windows) (確認日: 2026-12-15)
- Microsoft サポート「Fix touchpad problems in Windows」: [ページ](https://support.microsoft.com/en-us/windows/hardware/input-devices/fix-touchpad-problems-in-windows) (確認日: 2026-12-15)
