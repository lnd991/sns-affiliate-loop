---
layout: post
title: "USBハブ経由で機器が切れるときの確認 — ハブを外して直接つなぐ切り分け"
description: "USBハブ経由でキーボードやストレージなどの機器が切れるときに、ハブを外して直接つなぐ確認、ポートとケーブル、給電、デバイスマネージャーの順で切り分けます。"
category: device
translation_key: usb-hub-device-drop
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-53007.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=USB%E3%83%8F%E3%83%96&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

ハブにつないだ機器だけが途中で切れるときは、機器本体の故障とは限りません。ハブ経由の接続が、給電や転送の面で不安定になっている場合があります。まずハブを外して、PC本体に直接つなぐ切り分けをします。

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="USBハブ経由で機器が切れるときはハブ外し、ポート・ケーブル、給電、エラーの順に確認する">
<defs><marker id="arr53007" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. ハブを外す</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr53007)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. ポート・ケーブル</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr53007)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. 給電を確認</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr53007)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. エラーを見る</text>
</svg>
<figcaption>ハブを外す一手で、ハブ側の問題か機器側の問題かを分けられます。</figcaption>
</figure>

## ハブを外して直接つなぐ

問題の機器を、ハブを介さずPC本体のポートに直接つなぎます。ストレージなどの機器は、データの安全のため、取り外し手順を確認してからつなぎ直します。直接つないで安定する場合は、ハブ、ケーブル、給電のいずれかが疑われます。直接つないでも切れる場合は、機器やケーブル側を疑います。

## ポートとケーブルを変える

PC本体の別のポートに変え、ケーブルも別のものに替えて比べます。Microsoftの「Fix USB-C problems in Windows」では、USB-C機器の接続確認としてポートやケーブルの見直しが案内されています。コネクタの緩みや汚れは、電源を切った状態で目視確認します。金属物を差し込んで清掃しません。

## ハブの給電と接続機器を見る

ACアダプター付きのハブでは、アダプターが正しく接続されているかを確認します。ハブに消費電力の大きい機器を複数つないでいると、特定の機器だけ切れることがあります。接続機器を1つずつ外して、どの組み合わせで切れるかを見ます。スリープからの復帰直後に切れる場合は、つなぎ直しで戻るかも記録します。

## 症状から切り分ける

| 症状 | 疑う場所 | 確認すること |
| --- | --- | --- |
| 直接つなぐと安定する | ハブ・給電 | ハブ単体、ACアダプター |
| ポートを変えると安定する | ポート・ケーブル | 別ポート、別ケーブル |
| 特定の機器だけ切れる | その機器 | 直接接続、別PC |
| 復帰直後だけ切れる | 接続状態 | つなぎ直し、再起動 |

## デバイスマネージャーでエラーを見る

「デバイスマネージャー」で、黄色の警告マークや不明なデバイスがないか見ます。Microsoftの「Error codes in Device Manager in Windows」に、エラーコードの意味が案内されています。Windows Updateで推奨ドライバーを確認し、直らない場合は機器の型番と、直接接続でも再現するかメモしてメーカーに相談します。

## まとめ

- まずハブを外し、PC本体に直接つないで比べる
- ポートとケーブルを変えて、接続側の問題を分ける
- ハブの給電と接続機器の組み合わせを確認する
- デバイスマネージャーのエラーを確認し、再現条件をメモする

周辺機器の選び方は[在宅ワークの周辺機器選び](/sns-affiliate-loop/2026/12/09/iteration-105-home-office-peripherals/)、PC側の確認は[在宅ワークPCのメンテナンス](/sns-affiliate-loop/2026/12/09/iteration-079-home-office-pc-maintenance/)も参考にしてください。

この記事にはアフィリエイト広告を含みます。

## 参考資料

- Microsoft サポート「Fix USB-C problems in Windows」: [ページ](https://support.microsoft.com/en-us/windows/hardware/usb/fix-usb-c-problems-in-windows) (確認日: 2026-12-15)
- Microsoft サポート「Error codes in Device Manager in Windows」: [ページ](https://support.microsoft.com/en-us/windows/hardware/drivers/error-codes-in-device-manager-in-windows) (確認日: 2026-12-15)
- Microsoft サポート「Automatically get recommended and updated hardware drivers」: [ページ](https://support.microsoft.com/en-us/windows/hardware/drivers/automatically-get-recommended-and-updated-hardware-drivers) (確認日: 2026-12-15)
