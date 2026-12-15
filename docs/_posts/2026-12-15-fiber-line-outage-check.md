---
layout: post
title: "光回線の障害かどうかを確かめる — ONUのランプと工事・故障情報で切り分ける"
description: "光回線がつながらないときに、宅内のONUや配線の問題か、回線事業者・プロバイダの障害かを順に切り分ける手順を整理します。ランプの状態別の動きと、公式の工事・故障情報の見方もまとめます。"
category: network
translation_key: fiber-line-outage-check
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52080.svg
---

光回線が止まると、ケーブルが悪いのか、プロバイダが落ちているのかの区別がつかず、あれこれ触ってしまいがちです。回線はONU（光回線終端装置）、ルーター、回線事業者、プロバイダと層に分かれます。症状を記録し、ランプ、公式情報、直結比較の順に確かめると、触るべき場所と待つべき場所を分けられます。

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

最初に「いつから、どの端末で、何ができないか」を一文でメモします。家じゅうの機器でだめなのか、1台だけなのかで疑う場所が変わります。スマートフォンをモバイル回線にして同じサイトが開けるなら、自宅側の問題の可能性が高いです。1台だけなら、その端末の設定やWi-Fiの状態を先に見ます。時刻とランプの状態も残しておきます。

## ONUのランプで宅内か回線側かを分ける

ONUには電源、光回線、認証、LAN、電話などのランプがあり、意味は機種ごとに違います。NTT西日本のサポートでは、ランプの状態を「点灯しているがつながらない」「点灯しているが通信速度が遅い」「消えている・赤・確認できない」の3つに分けて案内しています。

| ランプの状態 | 考えられること | 次にすること |
| --- | --- | --- |
| 点灯しているがつながらない | 光回線は生きている可能性 | 工事・故障情報、機器の設定、プロバイダを確認 |
| 点灯しているが遅い | 混雑・Wi-Fi・機器の性能 | 有線で測る、時間帯を変える |
| 消えている・赤・確認できない | 光回線・電源・機器の異常 | 電源と配線を確認し、事業者に相談 |

点滅や色の意味は機種で違うため、取扱説明書で確認します。

## 電源と配線を一つずつ確認する

NTT西日本は、まず再起動を案内しています。インターネット接続機器の電源プラグを抜き、10秒ほど待ってから差し直し、数分待って接続を確かめます。あわせて配線の抜けやゆるみを確認し、差し込み直します。光ケーブルは細いので、コネクタを持って静かに扱い、無理に引っ張らないようにします。何度も繰り返さず、1回ずつ結果を記録します。

## 工事・故障情報を回線事業者とプロバイダで別々に見る

回線事業者とプロバイダは別の会社であることが多く、情報も別に公開されています。NTT東日本は故障・障害・災害に関するお知らせを、NTT西日本はエリア・市区町村・サービスを選んで検索できる工事・故障情報を公開しています。光クロスと光ネクスト、ひかり電話で情報が分かれるため、自分の契約と合うサービスを選びます。

工事・故障情報は、工事（メンテナンス）と故障を区別し、対応中か回復済みか、自分の地域が含まれるかを見ます。NTT西日本のページには「工事状況・故障状況により情報掲載されない場合があります」とあり、載っていないからといって障害ではないとは限りません。お知らせメールやRSSがあれば登録しておくと、変化に気づけます。情報の読み分けは[プロバイダ障害かどうかを確かめる手順](/sns-affiliate-loop/2026/12/15/iteration-161-network-provider-outage/)でも扱っています。

## 有線でONU直結と比べる

Wi-Fi経由の結果だけで判断しないのがコツです。ルーター経由と、ONUに直接つないだ場合で、同じサイトを比べます。直結で改善するならルーター側、どちらもだめなら回線か端末が残ります。NTT西日本は、フレッツ光ネクストではカテゴリー5e以上、光クロスではカテゴリー6A以上のLANケーブルとLANポートを推奨しています。速度だけが出ない場合は[光回線の速度が出ないときに確認すること](/sns-affiliate-loop/2026/12/15/fiber-line-slow-speed/)が、ルーター側の疑いは[ルーターの障害かどうかを確かめる手順](/sns-affiliate-loop/2026/12/15/router-outage-check/)が参考になります。

## 障害だったとき・そうでないとき

工事・故障情報に掲載されている場合は、復旧の見込みを確認し、スマートフォンのテザリングなど別回線へ切り替えるのも選択肢です。掲載がない場合は、機器・配線・設定を順に確認し、直らなければプロバイダか回線事業者へ相談します。連絡前に次の記録を用意しておくと話が早くなります。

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

## 参考資料

- NTT西日本「インターネットの接続に関するトラブル解決」: [ページ](https://www.ntt-west.co.jp/trouble/notconnect_selfcheck/) (確認日: 2026-12-15)
- NTT西日本「工事・故障情報」: [ページ](https://outage.ntt-west.co.jp/info-report/ku010/kU010010/) (確認日: 2026-12-15)
- NTT東日本「故障・障害・災害について」: [ページ](https://www.ntt-east.co.jp/info/trouble.html) (確認日: 2026-12-15)
- NTT西日本「設定・トラブルサポート」: [ページ](https://flets-w.com/user/support/) (確認日: 2026-12-15)
