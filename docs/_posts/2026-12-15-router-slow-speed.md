---
layout: post
title: "ルーターの速度が出ないときに確認すること"
description: "ルーターの「1200」などの数字はインターネット速度ではないことがあります。リンク速度と実速度の違い、有線のボトルネック、Wi-Fi設定、二重ルーターの順に確認する手順をまとめます。"
category: network
translation_key: router-slow-speed
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52086.svg
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2FWi-Fi%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC%2F&ut=eyJwYWdlIjoidXJsIiwidHlwZSI6InRleHQiLCJjb2wiOjF9"
affiliate_advertiser: "楽天市場"
---

ルーターの箱に「1200」や「3000」と書いてあるのに、速度テストではその数字に届かない。これは故障とは限りません。表示されている数字と、実際のインターネット速度が別物であることが多いためです。ここでは、ルーターの速度が出ないときに確認する順番を整理します。

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="ルーターの速度が出ないときは数字の意味、リンク速度、有線の上限、Wi-Fi設定の順に確認する">
<defs><marker id="arrRouterSlowSpeed" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. 数字の意味</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arrRouterSlowSpeed)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. リンク速度</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arrRouterSlowSpeed)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. 有線の上限</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arrRouterSlowSpeed)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. Wi-Fi設定</text>
</svg>
<figcaption>速い順ではなく、数字の意味を確認してから、実際の上限がどこにあるかを絞っていきます。</figcaption>
</figure>

## ルーターの「1200」はインターネットの速さではない

TP-Linkは、パッケージにある「300Mbps」や「AC1200」はルーターとコンピューター間の最大リンクスピードであり、インターネットの速度ではないと説明しています。インターネット側の速度は、契約しているISP（プロバイダー）で決まります。また、速度テストの表示はMbps（メガビット毎秒）、ダウンロード画面はMB/s（メガバイト毎秒）であることが多く、両者は8倍違います。数字を比べるときは単位をそろえます。

## リンク速度は「遅いほう」に合わせられる

Wi-Fiのリンク速度は、ルーターと接続する端末の両方が同じ規格に対応している必要があります。TP-Linkは、802.11nの300Mbpsを得るには両方が対応する必要があり、片方が11aや11gなら最大54Mbpsになると説明しています。acやaxでも同じで、速いほうの機器だけを新しくしても、遅い側が上限になります。パソコンやスマートフォンの対応規格も確認します。

## 有線の上限を確認する

NTT東日本は、フレッツ光の速度を活かすにはパソコンのLANポートが1000BASE-Tに対応している必要があると案内しています。ルーター、ハブ、LANケーブル、LANカードのどれかが10BASE-Tや100BASE-TXだけなら、最大は10Mbpsまたは100Mbpsです。ケーブルはカテゴリー5e以上のストレートを使用します。1000BASE-Tの速度も規格上の理論値で、実際の処理速度とは異なります。

| 確認する場所 | 見ること | よくある見落とし |
| --- | --- | --- |
| ルーターのLANポート | 1000BASE-Tか | 古い機種は100Mbpsまで |
| LANケーブル | カテゴリー5e以上か | 古い・細いケーブル |
| パソコンのLANポート | 1000BASE-Tか | USB変換アダプターが100Mbps |
| Wi-Fiの規格 | ルーターと端末の両方 | 片方だけ新しい |

## Wi-Fi側の設定を見直す

TP-Linkは、2.4GHzなら1・6・11チャンネルでチャンネル幅を20MHz、5GHzなら36〜44チャンネルを試す例を挙げています。52以上のチャンネルはDFSと呼ばれる帯域で、レーダーを避けるため停波することがあります。スマートコネクト（バンドステアリング）が原因で、5GHzが使える場所でも2.4GHzにつながり不安定になる場合もあります。設置場所を大型家電や窓辺から離すことも確認します。測定方法は[速度測定の導入前チェックリスト](/sns-affiliate-loop/2026/12/12/home-network-speed-test-checklist/)にまとめています。

## 二重ルーターとファームウェアを確認する

プロバイダーの機器と自前のルーターが二重になっていないかも確認します。TP-Linkは、プロバイダーのルーターが外せない場合は、自前のルーターをブリッジモードにしてWi-Fiのアクセスポイントとして使う方法を案内しています。ファームウェアが最新でないと速度に影響することがあり、NTT東日本も更新を勧めています。

## それでも遅いときは記録して相談する

総務省の資料では、1Gbpsの固定回線の実測値は、2021年度の調査で規格上の最大速度に対して平均2〜3割程度とされています。時間帯でも変動し、下りは4〜7時に最大、20〜24時に最小になりました。数字が低いことがすぐに故障とは言えません。日時、有線かWi-Fiか、端末、測定サイト、結果を記録してから相談します。切り分けの全体像は[回線が遅いときの切り分け手順](/sns-affiliate-loop/2026/12/12/home-network-slow-troubleshooting/)も参考にしてください。

## まとめ

- 「AC1200」などはルーターと端末間の最大リンク速度で、インターネット速度ではない
- MbpsとMB/sは8倍違う。Wi-Fiはルーターと端末の遅いほうに合わせられる
- 有線はLANポート・ケーブル・パソコン側の規格が100Mbps上限になっていないか確認する
- 2.4GHzは1・6・11、5GHzは36〜44、二重ルーターとファームウェアも確認する
- 実測値は最大速度の2〜3割程度のことがある。条件を記録して相談する

あわせて読みたい: [自宅の光回線を申し込む前に確認する4点](/sns-affiliate-loop/2026/12/09/iteration-068-home-internet-line/)

## 参考資料

- TP-Link「ルーターの速度に関して」: [ページ](https://www.tp-link.com/jp/support/faq/690/) (確認日: 2026-12-15)
- TP-Link「ルーターのWi-Fiが不安定な時はどうすればいいですか？」: [ページ](https://www.tp-link.com/jp/support/faq/722/) (確認日: 2026-12-15)
- NTT東日本「通信速度の改善ポイント」: [ページ](https://web113.ntt-east.co.jp/selfcheck/internet/speed.html) (確認日: 2026-12-15)
- 総務省「インターネット接続サービスの品質の測定等に関すること」: [ページ](https://www.soumu.go.jp/menu_seisaku/ictseisaku/quality_measurement/02kiban04_04000347.html) (確認日: 2026-12-15)
