---
layout: post
title: "中継機の障害かどうかを確かめる — 親機・中継機・回線を順に切り分ける"
description: "Wi-Fiの中継機が不調なときに、接続先の確認、設置場所、中継機の設定、親機や回線側の障害を順に切り分ける手順を整理します。"
category: network
translation_key: repeater-outage-check
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52223.svg
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2FWi-Fi%E4%B8%AD%E7%B6%99%E6%A9%9F%2F&ut=eyJwYWdlIjoidXJsIiwidHlwZSI6InRleHQiLCJjb2wiOjF9"
affiliate_advertiser: "楽天市場"
---

家中のWi-Fiを延ばすために置いた中継機が不調になると、親機も回線も疑いたくなります。しかし中継機は「親機と端末の間」に挟まった1ホップにすぎません。切り分けは、中継機につながっているのか、親機から電波を受けられているのか、回線側なのか、の順に進めると近道です。

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="中継機の障害を確かめるときは、接続先の確認、症状の記録、設置場所、設定と親機、回線と相談の順に進む">
<defs><marker id="arr-repeater-outage-check" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="8" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="73" y="82" text-anchor="middle" fill="#ffffff" font-size="14">1. 接続先を確認</text>
<path d="M143 75H167" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-repeater-outage-check)"/>
<rect x="170" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="235" y="82" text-anchor="middle" fill="#ffffff" font-size="14">2. 症状を記録</text>
<path d="M305 75H329" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-repeater-outage-check)"/>
<rect x="332" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="397" y="82" text-anchor="middle" fill="#ffffff" font-size="14">3. 設置場所</text>
<path d="M467 75H491" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-repeater-outage-check)"/>
<rect x="494" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="559" y="82" text-anchor="middle" fill="#ffffff" font-size="14">4. 設定・親機</text>
<path d="M629 75H653" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-repeater-outage-check)"/>
<rect x="656" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="721" y="82" text-anchor="middle" fill="#ffffff" font-size="14">5. 回線・相談</text>
</svg>
<figcaption>中継機は間に入る機器なので、端末側と親機側の両方を順に確かめます。</figcaption>
</figure>

## まず「中継機につながっているか」を確かめる

端末が表示しているSSIDを確認します。親機と中継機が同じSSIDだと、どちらにつながっているのか見分けられません。TP-Linkの設定手順でも、親機と中継機を確実に区別するため、中継機側のSSIDを書き換えることが勧められています。SSIDを分けておけば、「中継機にはつながるが通信できない」「中継機のSSID自体が見えない」を分けて考えられます。

## 症状を記録し、疑う場所を分ける

「いつから、どの端末で、何ができないか」を一文でメモします。同じ「つながらない」でも、疑う場所は症状によって変わります。

| 症状 | 先に疑う場所 | 確認のしかた |
| --- | --- | --- |
| 中継機のSSIDが出ない | 中継機の電源・故障 | 電源、ランプ、管理画面 |
| 中継機にはつながるが遅い・切れる | 設置場所・電波の受け方 | 親機との距離、障害物、帯域 |
| 中継機経由だけ通信できない | 中継機の設定・親機との相性 | 管理画面、親機のDHCPやMACフィルタ |
| 親機に直接つないでもだめ | 親機・回線 | 有線で試す、障害情報を見る |
| 特定の端末だけだめ | 端末側 | 別の端末で同じか比べる |

## 設置場所と電波の受け方を確認する

中継機は親機の電波を受け取って再送します。親機から遠すぎると受け取る電波が弱く、中継しても品質は上がりません。親機と、電波の届かない場所の中間あたりに置き、障害物や電子レンジなどの干渉源から離します。位置を変えたら、同じ場所・同じ端末で同じ確認をして結果を比べ、一度に複数の条件を変えないようにします。切断が頻発する場合は[Wi-Fiが途切れるときの切り分け](/sns-affiliate-loop/2026/12/15/iteration-147-device-wifi-drops/)も参考になります。

## 中継機の管理画面と設定を見る

中継機の管理画面で、親機への接続状態、SSID、セキュリティ方式、ファームウェアの版を確認します。初期設定は、中継機のSSIDにつないでから管理画面を開き、親機のSSIDをスキャンしてパスワードを入力する流れが一般的です（TP-Linkの手順）。親機側でMACアドレスフィルタリングが有効、DHCPサーバーが無効、ステルスSSIDが有効になっていると、中継機が親機につながらないことがある、と同社は注意を挙げています。設定を変えたら1つずつ試します。

## 親機・回線側の可能性を消す

中継機の近くで親機のSSIDに直接つなぎ、同じサイトを開けるか試します。親機直結では使えて中継機経由だけだめなら中継機側、どちらでもだめなら親機か回線側です。有線LANでも同じ症状なら、中継機より外側が濃厚です。回線事業者（NTT東日本など）の障害情報を同じ時間帯に確認します。端末が「接続済み」でもDHCPでアドレスを受け取れず通信できないことがあり、リースが切れるまでは古いアドレスを使い続けることがあります（RFC 2131）。切り分けの全体像は[Wi-Fiの障害かどうかを確かめる](/sns-affiliate-loop/2026/12/15/wifi-outage-check/)、親機側は[ルーターの障害かどうかを確かめる](/sns-affiliate-loop/2026/12/15/router-outage-check/)にまとめています。

## まとめ

- 最初にSSIDで「中継機につながっているか」を確かめ、親機と中継機のSSIDは分けておく
- 症状を記録し、設置場所を変えたら同じ条件で比べて1つずつ試す
- 親機直結・有線・障害情報の順で外側の可能性を消していく
- 直らなければ型番、ファームウェアの版、発生時刻、試した手順を添えて相談する

あわせて読みたい: [中継機の置き場所を決める — 親機との距離・高さ・障害物を順に確認](/sns-affiliate-loop/2026/12/15/repeater-placement/)

## 参考資料

- TP-Link「中継器の初期設定に関して（ウェブブラウザ）」: [ページ](https://www.tp-link.com/jp/support/faq/1577/) (確認日: 2026-12-15)
- TP-Link「無線LAN中継器の初期設定の手順について」: [ページ](https://www.tp-link.com/jp/support/faq/1699/) (確認日: 2026-12-15)
- NTT東日本「故障・障害・災害について」: [ページ](https://www.ntt-east.co.jp/info/trouble.html) (確認日: 2026-12-15)
- RFC 2131「Dynamic Host Configuration Protocol」: [ページ](https://www.rfc-editor.org/rfc/rfc2131) (確認日: 2026-12-15)
