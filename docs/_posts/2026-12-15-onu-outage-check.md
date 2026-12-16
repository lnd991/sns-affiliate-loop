---
layout: post
title: "ONUの障害かどうかを確かめる — 電源・ランプ・ケーブルを順に点検する"
description: "光回線がつながらないときに、ONU本体の不調か、ケーブルや回線側の問題かを順に切り分ける手順を整理します。電源の再起動、ランプの状態別の動き、差し込みの確認、相談先までをまとめます。"
category: network
translation_key: onu-outage-check
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52222.svg
affiliate: true
affiliate_link: "https://px.a8.net/svt/ejp?a8mat=4BIGBC+FG2VSI+50+6MC8W1"
affiliate_advertiser: "GMOとくとくBB"
---

ONU（光回線終端装置）は、光ケーブルを終端し、家のインターネットやひかり電話をまとめる入口の機器です。NTT西日本も、ONUやホームゲートウェイは同社が提供する機器だと説明しています。つながらなくなるとONUを疑いたくなりますが、原因は電源、ケーブル、回線側、ルーター以降に分かれます。ONU本体の障害かどうかを確かめる順番を整理します。

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="ONUの障害を確かめるときは、症状のメモ、電源とランプ、ケーブルの差し込み、回線の障害情報、交換や修理の相談の順に進む">
<defs><marker id="arr-onu-outage-check" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="8" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="73" y="82" text-anchor="middle" fill="#ffffff" font-size="14">1. 症状をメモ</text>
<path d="M143 75H167" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-onu-outage-check)"/>
<rect x="170" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="235" y="82" text-anchor="middle" fill="#ffffff" font-size="14">2. 電源・ランプ</text>
<path d="M305 75H329" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-onu-outage-check)"/>
<rect x="332" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="397" y="82" text-anchor="middle" fill="#ffffff" font-size="14">3. ケーブル</text>
<path d="M467 75H491" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-onu-outage-check)"/>
<rect x="494" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="559" y="82" text-anchor="middle" fill="#ffffff" font-size="14">4. 回線の情報</text>
<path d="M629 75H653" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-onu-outage-check)"/>
<rect x="656" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="721" y="82" text-anchor="middle" fill="#ffffff" font-size="14">5. 交換・修理</text>
</svg>
<figcaption>ONUの内側から順に確認し、回線側の情報を見てから修理や交換の相談へ進みます。</figcaption>
</figure>

## ONUの役割から疑う範囲を決める

ONUは、光ケーブルまたは電話線と接続する「回線終端装置」で、ホームゲートウェイやルーターはその先の別の機器です（NTT西日本）。まず「いつから、どの端末で、何ができないか」を一文でメモします。全端末で同じならONUか回線側、1台だけなら端末側を疑います。Wi-Fiだけがおかしい場合は、ONUより内側の問題です。

## 電源とランプを最初に確認する

NTT西日本は、まず再起動を案内しています。電源プラグの外れやゆるみを確認し、抜いて10秒ほど待ってから差し直します。ランプが安定するまで2分ほど待ち、つながるか確認します。一度に一つずつ試し、結果をメモします。

電源を入れた直後はアラームランプが点灯することがあります。NTT西日本は、一体型ホームゲートウェイの電源接続時、アラームランプ点灯中（約5分間）は電源コードを抜き差ししないよう注意を促しています。この間に電源を切ると、機器が使用できなくなる場合があるためです。ランプの意味は機種ごとに違うので、取扱説明書と照らし合わせます。

## 光ケーブルとLANケーブルを見る

配線の抜けやゆるみを確認し、差し込み直します。NTT西日本は、光配線コード、LANケーブル、電話機コードを「カチッ」と音がするまで差し込むよう案内しています。壁から来る光ケーブルと、ONUからルーターへ向かうLANケーブルは役割が違うので、どちらが外れているかを分けて確認します。LAN側は、ケーブルを替える、別のポートに差す、といった比較が有効です。

## ランプの状態から次にすることを決める

ランプが正常なのに使えないのか、異常を示しているのかで、次にすることが変わります。NTT西日本は、ランプの状態を次の3つに分けて案内しています。

| 見た状態 | 考えられること | 次にすること |
| --- | --- | --- |
| 消えている・赤・確認できない | 光回線・電源・機器の異常 | 電源と配線を確認し、直らなければ相談 |
| 点灯しているがつながらない | 光回線は生きている可能性 | 工事・故障情報、設定、プロバイダを確認 |
| 点灯しているが遅い | 混雑・Wi-Fi・機器の性能 | 有線で測る、時間帯を変える |

どのランプが当たるかは機種によって違います。説明書の図と突き合わせて、消灯や赤のランプを特定します。

## 回線側の情報と相談先を確認する

ランプが点灯していてもつながらない場合、NTT西日本は、同社が提供する範囲の通信は正常と考えられるとして、メンテナンス情報、お客さまの機器の設定・接続、プロバイダの状況を順に確認するよう案内しています。NTT東日本もWeb113で、契約情報から回線の接続状況を確認し、修理や機器交換を24時間予約できます。工事・故障情報とプロバイダのお知らせは別に確認します。

落雷や停電のあとにつながらない場合も、まず電源の入れ直しを試します（NTT東日本）。それでも改善せず、ONU本体の不調を疑うときは、機器の不具合の届け出や故障受付に相談します。ONUは事業者が提供する機器なので、分解や買い替えはせず、案内に従います。連絡前に、型番、ランプの状態、発生日時、試した手順、契約している回線とプロバイダをまとめておくと話が早く進みます。

## まとめ

- ONUは回線の入口。全端末か1台だけかで疑う範囲を分ける
- 電源を10秒抜いて差し直し、2分待ってランプを確認する
- ケーブルは「カチッ」と音がするまで差し込み、LAN側は差し替えて比べる
- ランプが消灯・赤なら事業者へ、点灯していてもつながらないなら障害情報と設定を確認する

あわせて読みたい: [光回線の障害かどうかを確かめる](/sns-affiliate-loop/2026/12/15/fiber-line-outage-check/)、[ルーターの障害かどうかを確かめる](/sns-affiliate-loop/2026/12/15/router-outage-check/)、[光回線のセキュリティ確認](/sns-affiliate-loop/2026/12/15/fiber-line-security-check/)

この記事にはアフィリエイト広告を含みます。

## 参考資料

- NTT西日本「インターネットの接続に関するトラブル解決」: [ページ](https://www.ntt-west.co.jp/trouble/notconnect_selfcheck/) (確認日: 2026-12-15)
- NTT西日本「設定・トラブルサポート」: [ページ](https://flets-w.com/user/support/) (確認日: 2026-12-15)
- NTT東日本「故障受付 Web113」: [ページ](https://web113.ntt-east.co.jp/) (確認日: 2026-12-15)
- NTT東日本「故障・障害・災害について」: [ページ](https://www.ntt-east.co.jp/info/trouble.html) (確認日: 2026-12-15)
