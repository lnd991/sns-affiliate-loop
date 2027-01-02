---
layout: post
title: "Wi-Fi障害は3つの層で分ける、無線・ルーター・回線"
description: "インターネットが止まったときに、Wi-Fi（無線区間）の障害か、ルーターや回線側の問題かを切り分ける確認手順を整理します。"
category: network
translation_key: wifi-outage-check
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52077.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=Wi-Fi%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

インターネットがつながらなくなると「Wi-Fiが壊れた」と感じますが、実際の原因は無線区間とは限りません。Wi-Fiはつながっているのに回線側が止まっていることも、逆に回線は生きていて端末だけが無線につながらないこともあります。まずは症状を層に分け、どこまで通信が届いているかを順に確かめます。

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="Wi-Fiの障害を確かめるときは、症状の分類、別端末での確認、電波と接続状態、ルーターの有線側、回線事業者の障害情報の順に進む">
<defs><marker id="arr-wifi-outage-check" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="8" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="73" y="82" text-anchor="middle" fill="#ffffff" font-size="14">1. 症状を分ける</text>
<path d="M143 75H167" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-wifi-outage-check)"/>
<rect x="170" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="235" y="82" text-anchor="middle" fill="#ffffff" font-size="14">2. 別端末で確認</text>
<path d="M305 75H329" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-wifi-outage-check)"/>
<rect x="332" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="397" y="82" text-anchor="middle" fill="#ffffff" font-size="14">3. 電波と接続状態</text>
<path d="M467 75H491" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-wifi-outage-check)"/>
<rect x="494" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="559" y="82" text-anchor="middle" fill="#ffffff" font-size="14">4. 有線側と管理画面</text>
<path d="M629 75H653" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-wifi-outage-check)"/>
<rect x="656" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="721" y="82" text-anchor="middle" fill="#ffffff" font-size="14">5. 回線の障害情報</text>
</svg>
<figcaption>無線区間から外側へ順に見ていくと、Wi-Fiの問題か回線の問題かを取り違えにくくなります。</figcaption>
</figure>

## 「つながらない」を3つの層に分ける

最初に、何ができないのかを一文でメモします。候補は大きく3つです。端末とルーターの間の無線区間、ルーターから回線終端装置（ONU・モデム）までの機器、回線事業者からプロバイダの回線側です。同じ「つながらない」でも、Webページが開けないのか、Wi-FiのSSIDが一覧に出ないのかで疑う場所が変わります。

| 症状 | 先に疑う場所 | 確認のしかた |
| --- | --- | --- |
| SSIDが一覧に出ない | 無線区間・ルーター | 距離を近づける、別の帯域を試す、ランプを見る |
| SSIDは出るが接続できない | 端末の設定・認証 | パスワード入力、一度削除して再接続 |
| 接続済みでも通信できない | ルーター〜回線 | 有線で試す、IPアドレス取得、障害情報 |
| 1台だけつながらない | 端末側 | 別端末で同じか比べる |

## 別の端末と別の帯域で試す

スマートフォンや別のPCでも同じ症状が出るかを見ます。全端末でだめなら無線区間より外側、1台だけならその端末の設定や受信状態が候補です。ルーターに近づいて改善するなら電波の届き方、2.4GHz帯と5GHz帯で結果が違うなら帯域ごとの設定や混雑を疑います。5GHzのSSIDだけが見えないときは、端末の対応とルーター側の設定を両方確認します。詳しくは[5GHzのSSIDが見えないときの確認](/sns-affiliate-loop/2026/12/15/wifi-5ghz-invisible/)にまとめています。

## 「接続できる」と「通信できる」を分ける

Wi-Fiにつながっている表示でも、インターネットに出られるとは限りません。端末がルーターからIPアドレスを受け取れているかを見ます。IPアドレスはDHCPで一定期間貸し出される仕組みで、応答がないと端末は古い設定のまま待つことがあります（RFC 2131）。再接続やルーターの再起動で変わることがありますが、何度も繰り返す前に、有線で同じ現象が出るかを確認したほうが早く切り分けられます。

## ルーター側か回線側か

可能ならLANケーブルでルーターにつなぎ、同じサイトを開けるか試します。有線では開けてWi-Fiだけだめなら無線区間、有線でもだめならルーターより外側が濃厚です。ルーターの管理画面では、回線側の接続状態やIPアドレスの取得状況を確認します。ONU側のランプも見ますが、色や点滅の意味は機種ごとに違うため取扱説明書と照らし合わせます。この切り分けは[ルーターの障害かどうかを確かめる手順](/sns-affiliate-loop/2026/12/15/router-outage-check/)で詳しく扱っています。

## 回線事業者の障害情報を見る

NTT東日本などは、通信サービスの故障・障害・災害に関する情報を公式サイトで公開しています。契約している回線事業者とプロバイダの両方の障害情報を、同じ時間帯に見てください。地域一括の障害やメンテナンス中であれば、Wi-Fiの設定を変えても解決しません。停電や工事の予定も併せて確認します。

## Wi-Fiだけ不調が続く場合

回線が正常で有線は使えるのに、Wi-Fiだけ切れる・遅いという場合は、電波の干渉、距離、接続先の帯域、端末の省電力設定などが候補になります。切断が頻発するときは[Wi-Fiが途切れるときの切り分け](/sns-affiliate-loop/2026/12/15/iteration-147-device-wifi-drops/)を参照し、一度に複数の設定を変えず、1つずつ試して結果を記録してください。

## まとめ

- 最初に「無線区間・ルーター・回線・端末」のどれかを症状から分ける
- 別端末と別の帯域で試し、1台だけか全部かを確かめる
- 接続済みでも、IPアドレス取得と有線での通信可否を見て外側かどうかを判断する
- 回線事業者とプロバイダの障害情報を確認し、Wi-Fiだけなら干渉と設定を1つずつ変える

## あわせて読みたい

- [ルーターの障害かどうかを確かめる — 回線・ルーター・端末を順に切り分ける](/sns-affiliate-loop/2026/12/15/router-outage-check/)
- [中継機の障害か回線か、親機から順に切り分ける](/sns-affiliate-loop/2026/12/15/repeater-outage-check/)
- [有線LANがつながらない、ケーブルか回線か順に切り分ける](/sns-affiliate-loop/2026/12/15/wired-lan-outage-check/)

## 参考資料

- 総務省「無線LAN（Wi-Fi）の安全な利用（セキュリティ確保）について」: [ページ](https://www.soumu.go.jp/main_sosiki/cybersecurity/wi-fi/) (確認日: 2026-12-15)
- NTT東日本「故障・障害・災害について」: [ページ](https://www.ntt-east.co.jp/info/trouble.html) (確認日: 2026-12-15)
- TP-Link「ルーターの速度に関して」: [ページ](https://www.tp-link.com/jp/support/faq/690/) (確認日: 2026-12-15)
- RFC 2131「Dynamic Host Configuration Protocol」: [ページ](https://www.rfc-editor.org/rfc/rfc2131) (確認日: 2026-12-15)
