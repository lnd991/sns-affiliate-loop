---
layout: post
title: "マウスのスクロールが飛ぶとき — 設定と接続、ホイール周りから順に確認する"
description: "マウスのスクロールが飛ぶときに、1回のスクロール量の設定、アプリごとの違い、電池と接続、ホイール周りの汚れ、ドライバの順で確認する手順を整理します。"
category: device
translation_key: mouse-scroll-jump
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-54003.svg
affiliate: true
affiliate_link: "https://yahoo.jp/rgv2rw"
affiliate_advertiser: "Yahoo!ショッピング"
---

ホイールを少し回しただけなのに画面が大きく飛ぶと、読みかけの位置を見失います。原因は設定が大きすぎる場合もあれば、電池や接続が不安定な場合、ホイール周りの汚れの場合もあります。設定から順に確認します。

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="マウスのスクロールが飛ぶときはスクロール量の設定、アプリごとの違い、電池と接続、ホイール周りの順に確認する">
<defs><marker id="arr54003" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. スクロール設定</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr54003)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. アプリの違い</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr54003)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. 電池・接続</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr54003)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. ホイール周り</text>
</svg>
<figcaption>設定で直ることが最も多いので、まずそちらから確認します。</figcaption>
</figure>

## 1回のスクロール量を見る

Windowsでは「設定」→「Bluetoothとデバイス」→「マウス」で、ホイールの1回あたりのスクロール量を調整できます。行数を少なくするか、「1画面ずつスクロール」ではなく行数指定に変えると、飛びが抑えられます。Microsoftの「マウス設定の変更」も、この画面からホイールの動作を調整できると説明しています。設定を変えたら、ブラウザと文書アプリの両方で感触を確認します。

## アプリごとの違いを見る

スクロールが飛ぶのが特定のアプリだけなら、そのアプリ側の設定や表示の問題です。ブラウザの拡張機能や、PDFビューアなどアプリ独自のスクロール設定がないか見ます。すべてのアプリで起きる場合は、マウス側の設定や接続を疑います。新しいアプリを入れた直後から起きるなら、そのアプリの常駐や拡張機能を止めて確認するのも有効です。

## 電池と接続を確認する

ワイヤレスマウスでは、電池が弱くなると信号が途切れて飛躍して見えることがあります。電池を交換するか充電してから確認します。USBレシーバーを使うタイプは、レシーバーを別のUSBポートに挿し直したり、延長ケーブルでPCから離したりすると安定することがあります。Bluetoothマウスは、再接続し直すと直ることがあります。Microsoftの「Windowsのマウスとキーボードの問題」も、電池、接続、別のポートでの確認を基本手順に挙げています。

## ホイール周りの汚れを見る

ホイールの回転が引っかかる、止まらずに進む、といった症状は汚れや異物が原因のことがあります。電源を切り（ワイヤレスは電源オフ、有線はUSBを抜いて）から、ホイール周りを乾いた柔らかい布で拭きます。分解や水洗いはしません。ホイールをゆっくり回して、引っかかりが残るか確認します。直らない場合は別のマウスでPC側かマウス側か切り分けます。

## 症状から切り分ける

| 症状 | 疑う場所 | 確認すること |
| --- | --- | --- |
| 少し回すと大きく飛ぶ | スクロール設定 | 1回のスクロール量を下げる |
| 特定のアプリだけ飛ぶ | アプリ側 | アプリの設定と拡張機能 |
| 途切れ途切れに飛ぶ | 電池・接続 | 交換、充電、ポート変更 |
| ホイールが引っかかる | 汚れ・異物 | 電源オフで拭く、別マウスで確認 |

## まとめ

- マウス設定で1回のスクロール量を調整する
- アプリ限定かどうかで、疑う場所を分ける
- 電池とUSBポート、Bluetoothの再接続を確認する
- ホイールは電源を切って乾拭きし、分解しない

ポインターの動きの不安定さは[マウスポインターがdriftするとき](/sns-affiliate-loop/2026/12/15/mouse-pointer-drift/)、認識しない場合は[マウスが認識されないとき](/sns-affiliate-loop/2026/12/15/mouse-not-detected/)も参考にしてください。

この記事にはアフィリエイト広告を含みます。

## 参考資料

- Microsoft サポート「Change mouse settings」: [ページ](https://support.microsoft.com/en-us/windows/hardware/input-devices/change-mouse-settings) (確認日: 2026-12-15)
- Microsoft サポート「Mouse and keyboard problems in Windows」: [ページ](https://support.microsoft.com/en-us/windows/hardware/input-devices/mouse-and-keyboard-problems-in-windows) (確認日: 2026-12-15)
