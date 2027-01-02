---
layout: post
title: "プロバイダ障害かどうか、まずどこまでつながる？"
description: "インターネットがつながらないときに、自分側の機器・回線事業者・プロバイダの順で切り分け、公式の工事・故障情報を確認する手順を整理します。"
category: network
translation_key: iteration-161-network-provider-outage
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-51017.svg
affiliate: true
affiliate_link: "https://px.a8.net/svt/ejp?a8mat=4BIGBC+FG2VSI+50+6MC8W1"
affiliate_advertiser: "GMOとくとくBB"
---

在宅勤務中にインターネットがつながらなくなったとき、原因が自分の機器にあるのか、外の障害なのかを先に分けたいところです。原因はルーター、回線事業者、プロバイダなどに分かれるため、確認する順番と公式情報の見方を整理します。

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="つながらないときは症状の記録、自分側の機器、回線事業者の情報、プロバイダの情報の順に確認する">
<defs><marker id="arr161" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. 症状を記録</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr161)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. 自分側の機器</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr161)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. 回線事業者</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr161)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. プロバイダ</text>
</svg>
<figcaption>自宅の機器から外側へ順に確認すると、原因の範囲を絞りやすくなります。</figcaption>
</figure>

## まず「どこまでつながるか」を分ける

サポートへ連絡する前に、症状の範囲をメモします。範囲によって疑う場所が変わります。

| 症状 | 疑う場所 | 確認のしかた |
| --- | --- | --- |
| 特定の端末だけつながらない | 端末の設定 | 同じWi-Fiに別の端末をつなぐ |
| 家じゅうの機器がつながらない | ルーター・回線 | ランプを見る、有線で試す |
| 特定のサイトだけ開けない | サイト側 | 別のサイトを開く |
| 遅い・途切れる | 電波・混雑 | 有線や別の時間帯と比べる |

スマートフォンをモバイル回線にして同じサイトが開けるなら、自宅側に問題がある可能性が高いと言えます。

## 自分側の機器を先に確認する

- ルーターとONU（回線終端装置）のランプの状態
- LANケーブルの抜けがないか、差し込み直す
- ルーターの電源を抜いて数十秒待ち、再起動する
- 別の端末や有線接続でも試す

Wi-Fiだけが時々切れる場合は、電波や端末側の設定も疑います。詳しくは[Wi-Fiが時々切れるときの切り分け](/sns-affiliate-loop/2026/12/15/iteration-147-device-wifi-drops/)で整理しています。2.4GHzと5GHzの違いはWi-Fiの2.4GHzと5GHzを使い分けるチェックリストにまとめています。

## 回線事業者とプロバイダは別々に見る

光回線の回線部分（フレッツなど）とプロバイダは別の事業者であることが多く、工事・故障情報も別々に公開されています。東日本と西日本で回線事業者が違うため、自分のエリアで見る先が変わります。

- 東日本エリア: NTT東日本「故障・災害・地震について」
- 西日本エリア: NTT西日本「工事・故障情報」
- プロバイダ: 契約先の工事・故障情報（例: OCN）

NTT西日本のページでは、都道府県・市区町村とサービスを選んで検索でき、工事・故障お知らせメールも登録できます。OCNのページには「OCN以外の工事・故障情報」としてNTT東日本・西日本・ドコモ・ひかりTVへのリンクがまとまり、プロバイダのページから回線側の情報へ移動できます。

## 公式情報を読むときのポイント

- 工事と故障を区別する（メンテナンスによる停止は故障とは限らない）
- 「対応中」か「回復済み」か、地域とサービスが自分の契約と合うかを見る
- 同じ時間帯に家じゅうの機器が使えず、公式情報にも掲載があれば障害の可能性が高い

一方、公式情報に載っていないからといって障害ではないとは限りません。NTT西日本のページにも、工事・故障の状況により情報が掲載されない場合があると「すべての情報掲載を保証するものではない」と記載があります。速度が遅いだけのときは、Wi-Fiの電波や時間帯の混雑も影響します。回線選びの確認項目は[自宅の光回線を申し込む前に確認する4点](/sns-affiliate-loop/2026/12/09/iteration-068-home-internet-line/)にまとめています。

## 障害だったとき、そうでないとき

障害が掲載されている場合は、公式情報で復旧の見込みを確認し、作業を止めないためにスマートフォンのテザリングなど別回線へ切り替えるのも選択肢です。

掲載がない場合は機器・ケーブル・端末を順に確認し、直らなければプロバイダのサポートへ相談します。次の記録を用意しておくと話が早くなります。

- 発生日時と、症状が続いた時間
- 有線か無線か、影響する端末の範囲
- ルーターの型番と、表示されたエラー内容
- 公式の工事・故障情報を見た結果

## まとめ

- 端末・ルーター・回線のどこまでが影響範囲かを分けて記録する
- 回線事業者とプロバイダの公式情報は別々に確認する
- 情報がなくても断定せず、記録をそろえてサポートに相談する

## あわせて読みたい

- [中継機の障害か回線か、親機から順に切り分ける](/sns-affiliate-loop/2026/12/15/repeater-outage-check/)
- [VPN障害か回線か、切り分けで迷わない順番](/sns-affiliate-loop/2026/12/15/vpn-outage-check/)
- [メッシュWi-Fi、子機だけ落ちる？全部止まる？見分け方](/sns-affiliate-loop/2026/12/15/mesh-device-outage-check/)

## 参考資料

- NTT東日本「故障・災害・地震について」: [ページ](https://www.ntt-east.co.jp/info/trouble.html) (確認日: 2026-12-15)
- NTT西日本「工事・故障情報」: [ページ](https://outage.ntt-west.co.jp/info-report/ku010/kU010010/) (確認日: 2026-12-15)
- OCN「工事・故障情報」: [ページ](https://support.ocn.ne.jp/maintenance/) (確認日: 2026-12-15)
