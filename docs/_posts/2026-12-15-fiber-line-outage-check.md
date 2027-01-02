---
layout: post
title: "光回線がつながらない｜ONUランプで障害を切り分ける"
description: "光回線がつながらないときに、宅内のONUや配線の問題か、回線事業者・プロバイダの障害かを順に切り分ける手順を整理します。ランプの状態別の動きと、公式の工事・故障情報の見方もまとめます。"
category: network
translation_key: fiber-line-outage-check
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52080.svg
affiliate: true
affiliate_link: "https://px.a8.net/svt/ejp?a8mat=4BIGBC+FG2VSI+50+6MC8W1"
affiliate_advertiser: "GMOとくとくBB"
---

光回線が止まると、ケーブルが悪いのか、プロバイダが落ちているのか分からず、あれこれ触ってしまいがちです。回線はONU（光回線終端装置）、ルーター、回線事業者、プロバイダの層に分かれます。症状を記録し、ランプ、公式情報、直結比較の順に確かめれば、触る場所と待つ場所を分けられます。

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="光回線の障害を確かめるときは、症状の記録、ONUのランプ、工事・故障情報、ONU直結での比較、相談と記録の順に進む">
<defs><marker id="arr-fiber-line-outage-check" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="8" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="73" y="82" text-anchor="middle" fill="#ffffff" font-size="14">1. 症状を記録</text>
<path d="M143 75H167" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-fiber-line-outage-check)"/>
<rect x="170" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="235" y="82" text-anchor="middle" fill="#ffffff" font-size="14">2. ONUのランプ</text>
<path d="M305 75H329" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-fiber-line-outage-check)"/>
<rect x="332" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="397" y="82" text-anchor="middle" fill="#ffffff" font-size="14">3. 工事・故障情報</text>
<path d="M467 75H491" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-fiber-line-outage-check)"/>
<rect x="494" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="559" y="82" text-anchor="middle" fill="#ffffff" font-size="14">4. ONU直結で比較</text>
<path d="M629 75H653" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-fiber-line-outage-check)"/>
<rect x="656" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="721" y="82" text-anchor="middle" fill="#ffffff" font-size="14">5. 相談・記録</text>
</svg>
<figcaption>内側の機器から外側の回線へ順に確認すると、原因の範囲を絞りやすくなります。</figcaption>
</figure>

## 症状を記録して範囲を分ける

最初に「いつから、どの端末で、何ができないか」を一文でメモします。家じゅうか1台だけかで疑う場所が変わります。スマートフォンのモバイル回線で同じサイトが開けるなら、自宅側の問題の可能性が高いです。1台だけなら、その端末の設定やWi-Fiを先に見ます。時刻とランプの状態も残します。

## ONUのランプで宅内か回線側かを分ける

ONUには電源、光回線、認証、LAN、電話などのランプがあり、意味は機種ごとに違います。NTT西日本のサポートは、ランプの状態を3つに分けています。「点灯しているがつながらない」「点灯しているが通信速度が遅い」「消えている・赤・確認できない」です。

| ランプの状態 | 考えられること | 次にすること |
| --- | --- | --- |
| 点灯しているがつながらない | 光回線は生きている可能性 | 工事・故障情報、機器の設定、プロバイダを確認 |
| 点灯しているが遅い | 混雑・Wi-Fi・機器の性能 | 有線で測る、時間帯を変える |
| 消えている・赤・確認できない | 光回線・電源・機器の異常 | 電源と配線を確認し、事業者に相談 |

点滅や色の意味は機種で違うため、取扱説明書で確認します。

## 電源と配線を一つずつ確認する

NTT西日本は、まず再起動を案内しています。接続機器の電源プラグを抜き、10秒ほど待って差し直し、数分後に接続を確かめます。配線の抜けやゆるみも確認し、差し込み直します。光ケーブルは細いので、コネクタを持って静かに扱い、無理に引っ張らないでください。繰り返さず、1回ずつ結果を記録します。

## 工事・故障情報を回線事業者とプロバイダで別々に見る

回線事業者とプロバイダは別のことが多く、情報も別に公開されています。NTT東日本は故障・障害・災害のお知らせを、NTT西日本は地域とサービスを選んで検索できる工事・故障情報を公開しています。光クロス、光ネクスト、ひかり電話で情報が分かれるため、契約に合うサービスを選びます。

工事・故障情報は、工事（メンテナンス）と故障を区別し、対応中か回復済みか、自分の地域が含まれるかを確認します。載っていないからといって、障害ではないとは限りません。NTT西日本のページにも「工事状況・故障状況により情報掲載されない場合があります」とあります。お知らせメールやRSSがあれば登録すると、変化に気づけます。情報の読み分けは[プロバイダ障害かどうかを確かめる手順](/sns-affiliate-loop/2026/12/15/iteration-161-network-provider-outage/)でも扱っています。

## 有線でONU直結と比べる

Wi-Fi経由の結果だけで判断しないのがコツです。ルーター経由とONU直結で同じサイトを比べます。直結で改善するならルーター側、だめなら回線か端末です。NTT西日本は、フレッツ光ネクストならカテゴリー5e以上、光クロスならカテゴリー6A以上のLANケーブルとポートを推奨しています。速度が出ない場合は[光回線の速度が出ないときに確認すること](/sns-affiliate-loop/2026/12/15/fiber-line-slow-speed/)が、ルーター側の疑いは[ルーターの障害かどうかを確かめる手順](/sns-affiliate-loop/2026/12/15/router-outage-check/)が参考になります。

## 障害だったとき・そうでないとき

掲載があれば復旧の見込みを確認し、スマートフォンのテザリングなど別回線への切り替えも選択肢です。なければ機器・配線・設定を順に確認し、直らなければプロバイダか回線事業者へ相談します。連絡前に次の記録を用意すると話が早くなります。

- 発生日時と、症状が続いた時間
- 有線か無線か、影響する端末の範囲
- ONUとルーターの型番、ランプの状態
- 公式の工事・故障情報を見た結果と、試した手順

## まとめ

- 症状と時刻を記録し、家じゅうか1台だけかを分ける
- ONUのランプは「つながらない・遅い・消灯や赤」で分け、意味は説明書で確認する
- 電源の再起動と配線の差し込み直しを1回ずつ試す
- 回線事業者とプロバイダの情報は別々に、地域とサービスを合わせて見る
- ONU直結と比較し、直らなければ型番と経緯を添えて相談する

## あわせて読みたい

- [中継機の障害かどうかを確かめる — 親機・中継機・回線を順に切り分ける](/sns-affiliate-loop/2026/12/15/repeater-outage-check/)
- [ルーターの障害かどうかを確かめる — 回線・ルーター・端末を順に切り分ける](/sns-affiliate-loop/2026/12/15/router-outage-check/)
- [ONUの障害かどうかを確かめる — 電源・ランプ・ケーブルを順に点検する](/sns-affiliate-loop/2026/12/15/onu-outage-check/)

## 参考資料

- NTT西日本「インターネットの接続に関するトラブル解決」: [ページ](https://www.ntt-west.co.jp/trouble/notconnect_selfcheck/) (確認日: 2026-12-15)
- NTT西日本「工事・故障情報」: [ページ](https://outage.ntt-west.co.jp/info-report/ku010/kU010010/) (確認日: 2026-12-15)
- NTT東日本「故障・障害・災害について」: [ページ](https://www.ntt-east.co.jp/info/trouble.html) (確認日: 2026-12-15)
- NTT西日本「設定・トラブルサポート」: [ページ](https://flets-w.com/user/support/) (確認日: 2026-12-15)
