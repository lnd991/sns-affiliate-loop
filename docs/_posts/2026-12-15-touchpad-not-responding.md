---
layout: post
title: "タッチパッドが反応しないときの確認 — 有効・無効の設定とドライバーから直す"
description: "タッチパッドが反応しないときに、Windowsの設定での有効状態、キーボード側の切り替え、マウスの接続状況、感度とドライバーの順で確認します。"
category: device
translation_key: touchpad-not-responding
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-53008.svg
affiliate: true
affiliate_link: "https://yahoo.jp/rgv2rw"
affiliate_advertiser: "Yahoo!ショッピング"
---

タッチパッドがまったく動かないときは、ハードウェアの故障だけでなく、「無効」の設定が残っている場合があります。まず設定での有効・無効を確認し、切り替えキーの状態を見ます。

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="タッチパッドが反応しないときは設定の有効状態、切り替え、マウス接続、ドライバーの順に確認する">
<defs><marker id="arr53008" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. 設定を確認</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr53008)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. 切り替えキー</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr53008)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. マウス接続</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr53008)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. ドライバー</text>
</svg>
<figcaption>設定で無効になっている場合は、ドライバーの前に戻せます。</figcaption>
</figure>

## Windowsの設定で有効かを見る

「設定」→「Bluetoothとデバイス」→「タッチパッド」で、タッチパッド自体のトグルがオンになっているかを確認します。タッチパッドが反応しない場合、マウスがなければキーボード操作で設定画面まで進む必要があります。画面に項目自体が見当たらない場合は、ドライバーの状態も合わせて確認します。

## キーボード側の切り替えを見る

ノートPCの機種によっては、ファンクションキーなどにタッチパッドの有効・無効を切り替えるキーが割り当てられています。タッチパッドのアイコンが描かれたキーがないか、取扱説明書で確認します。誤って切り替わっている場合は、もう一度押して有効に戻します。割り当ては機種で異なるため、説明書なしで推測しません。

## マウスの接続状況を見る

外付けマウスを接続しているときだけタッチパッドが無効になる設定が、機種やドライバーによって用意されている場合があります。マウスを外して再確認します。タッチパッドの設定項目に「マウス接続時にタッチパッドを無効にする」類の選択肢がある場合は、その状態も見ます。

## 症状から切り分ける

| 症状 | 疑う場所 | 確認すること |
| --- | --- | --- |
| 設定でオフになっている | Windowsの設定 | トグルをオンにする |
| 設定はオンだが動かない | 切り替えキー | 説明書でキーを確認 |
| マウスを外すと動く | マウス接続時の設定 | 接続時の無効設定 |
| 設定項目自体がない | ドライバー | Windows Update、再インストール |

## ドライバーを確認する

Microsoftの「Fix touchpad problems in Windows」では、タッチパッドが動かない場合にドライバーの更新や再インストールが案内されています。Windows Updateでの更新を基本とし、デバイスマネージャーでは「ヒューマンインターフェイスデバイス」や「マウスとそのほかのポインティングデバイス」の項目で状態を見ます。感度が低すぎる場合も同じ設定画面で調整します。

直らない場合は、キーボード操作で再起動し、メーカーのサポートで機種ごとの切り替え方法を確認します。

## まとめ

- Windowsのタッチパッド設定でトグルがオンか確認する
- 機種固有の切り替えキーが無効状態でないか説明書で見る
- マウス接続時に無効になる設定がないか比べる
- 設定で直らないときはドライバーの更新と再インストールを試す

PCの状態確認は[中古PCのWindows 11確認](/sns-affiliate-loop/2026/12/09/iteration-066-used-pc-windows11/)、維持の確認は[在宅ワークPCのメンテナンス](/sns-affiliate-loop/2026/12/09/iteration-079-home-office-pc-maintenance/)も参考にしてください。

この記事にはアフィリエイト広告を含みます。

## 参考資料

- Microsoft サポート「Fix touchpad problems in Windows」: [ページ](https://support.microsoft.com/en-us/windows/hardware/input-devices/fix-touchpad-problems-in-windows) (確認日: 2026-12-15)
- Microsoft サポート「Mouse and keyboard problems in Windows」: [ページ](https://support.microsoft.com/en-us/windows/hardware/input-devices/mouse-and-keyboard-problems-in-windows) (確認日: 2026-12-15)
- Microsoft サポート「Automatically get recommended and updated hardware drivers」: [ページ](https://support.microsoft.com/en-us/windows/hardware/drivers/automatically-get-recommended-and-updated-hardware-drivers) (確認日: 2026-12-15)
