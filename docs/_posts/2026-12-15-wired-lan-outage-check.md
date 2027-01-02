---
layout: post
title: "有線LANがつながらない、ケーブルか回線か順に切り分ける"
description: "有線LANでつながらないときに、症状の分け方から、ランプとリンク状態、ケーブルとポート、別端末・別経路での比較、回線事業者の障害情報まで順に確認する手順を整理します。"
category: network
translation_key: wired-lan-outage-check
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52078.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=LAN%E3%82%B1%E3%83%BC%E3%83%96%E3%83%AB&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

有線LANでインターネットが使えないとき、「ケーブルが悪い」「ルーターが壊れた」と決めつけると原因を見失います。障害は、物理的な接続、端末の設定、ルーター、回線事業者という層に分かれます。症状を分けて内側から確かめれば、買い替えずに直せる箇所が見えます。

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="有線LANの障害を確かめるときは、症状を分ける、ランプとリンク状態、ケーブルとポート、別端末と別経路での比較、回線事業者の障害情報の順に進む">
<defs><marker id="arr-wired-lan-outage-check" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="8" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="73" y="82" text-anchor="middle" fill="#ffffff" font-size="14">1. 症状を分ける</text>
<path d="M143 75H167" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-wired-lan-outage-check)"/>
<rect x="170" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="235" y="82" text-anchor="middle" fill="#ffffff" font-size="14">2. ランプ・リンク</text>
<path d="M305 75H329" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-wired-lan-outage-check)"/>
<rect x="332" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="397" y="82" text-anchor="middle" fill="#ffffff" font-size="14">3. ケーブル・ポート</text>
<path d="M467 75H491" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-wired-lan-outage-check)"/>
<rect x="494" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="559" y="82" text-anchor="middle" fill="#ffffff" font-size="14">4. 別経路で比較</text>
<path d="M629 75H653" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-wired-lan-outage-check)"/>
<rect x="656" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="721" y="82" text-anchor="middle" fill="#ffffff" font-size="14">5. 回線の障害情報</text>
</svg>
<figcaption>いきなり機器を替えず、症状の記録から始めて外側へ広げていきます。</figcaption>
</figure>

## 「つながらない」を症状で分ける

まず、何ができないのかを一文でメモします。ランプや他の端末の状況で疑う場所が変わります。

| 症状 | 先に疑う場所 | 確認のしかた |
| --- | --- | --- |
| LANポートのランプが消えている | ケーブル・ポート・端末のアダプター | 差し込み直す、別のケーブルと別のポートを試す |
| ランプは点くが通信できない | 端末の設定・ルーター〜回線 | アドレス取得の状態、別端末、障害情報を見る |
| Wi-Fiでは使えるが有線だけだめ | 有線区間 | 有線アダプターの状態、USB変換の有無を確認する |
| 時々切れる | ケーブル・コネクタ・省電力設定 | ケーブルを替える、アダプターの設定を見る |

時刻と、そのとき何をしていたかもメモすると、問い合わせの説明が短く済みます。

## ランプとリンク状態を見る

まず、ルーターやONU（回線終端装置）のLANポートのランプを見ます。リンクのランプが点いていれば、ケーブルとポートの電気的な接続はできています。点かない場合は、ケーブルかポート、端末側のアダプターを疑います。色や点滅の意味は機種ごとに違うため、取扱説明書と照らし合わせます。

パソコン側では、PowerShellで `Get-NetAdapter` を実行すると、アダプター名・状態・リンク速度を確認できます（Microsoft Learn）。状態が「切断」でないか、速度が低すぎないかを見ます。

## ケーブルとポートを一つずつ替える

ランプが点かない、または速度が低いときは、設定より先に物理的な接続を疑います。

- コネクタの爪が折れていないか、ケーブルが挟まれて傷んでいないか
- 別のLANケーブルに替えて比べる
- ルーターの別のLANポートに挿し替えて比べる
- 間にハブがある場合は一度外して直結する
- USBの有線LANアダプターなら、別のポートや別のアダプターでも試す

100Mbpsを超える通信には、ルーター、ハブ、LANケーブル、LANカードのすべてが1000BASE-T対応で、カテゴリー5e以上のストレートケーブルが必要です（NTT東日本）。どれか一つが10BASE-Tや100BASE-TXなら、上限は10Mbpsか100Mbpsになります。1Gbpsは規格上の理論値で、実際の処理速度とは異なります（NTT東日本）。

## 別の端末・別の経路で比較する

ケーブルを替えても改善しないときは、別の端末で比べます。1台だけなら端末側のアダプターや設定が候補です。

次に、Wi-Fiに切り替えて同じサイトを開きます。有線だけだめなら有線区間、どちらもだめならルーターより外側が濃厚です。Wi-Fi側の切り分けは[Wi-Fiの障害かどうかを確かめる記事](/sns-affiliate-loop/2026/12/15/wifi-outage-check/)も参考にしてください。

可能なら、パソコンをONUやモデムに直接つなぎ、同じサイトをルーター経由と比べます。TP-Linkも同じ比較方法を案内しています。直結で改善するならルーター側、だめなら回線側や端末側が残ります。ルーターの詳しい確認は[ルーターの障害かどうかを確かめる手順](/sns-affiliate-loop/2026/12/15/router-outage-check/)を参照してください。

遅いだけなら、[有線LANの速度が出ないときに確認すること](/sns-affiliate-loop/2026/12/15/wired-lan-slow-speed/)で測定条件のそろえ方を確認してください。

## 回線事業者の障害情報を見る

有線でもWi-Fiでもだめなときは、回線側を確認します。NTT東日本は故障・障害・災害の情報を公式サイトで公開しています。契約する回線事業者とプロバイダの両方の障害情報を、同じ時間帯に見てください。地域一括の障害やメンテナンス中は、設定を変えても解決しないため復旧を待ちます。

障害情報がなく、直結でも改善せず、複数の端末で同じ症状なら、プロバイダか回線事業者へ相談します。直結では使えてルーター経由だけ不調なら、メーカーサポートへ相談します。連絡前に、型番、発生時刻、ランプの状態、試した手順をまとめます。

## まとめ

- まず「ランプが点くか」「有線だけか」「1台だけか」を記録して症状を分ける
- ランプと `Get-NetAdapter` で状態・リンク速度を見て、物理側か設定側かを判断する
- ケーブル、ポート、ハブを一つずつ替えて比べる
- Wi-FiやONU直結と比較し、ルーター側か回線側かを絞る
- 障害情報を確認し、だめなら型番と経緯を添えて相談する

## あわせて読みたい

- [中継機の障害か回線か、親機から順に切り分ける](/sns-affiliate-loop/2026/12/15/repeater-outage-check/)
- [Wi-Fi障害は3つの層で分ける、無線・ルーター・回線](/sns-affiliate-loop/2026/12/15/wifi-outage-check/)
- [ルーターの障害かどうかを確かめる — 回線・ルーター・端末を順に切り分ける](/sns-affiliate-loop/2026/12/15/router-outage-check/)

## 参考資料

- NTT東日本「故障・障害・災害について」: [ページ](https://www.ntt-east.co.jp/info/trouble.html) (確認日: 2026-12-15)
- NTT東日本「通信速度の改善ポイント」: [ページ](https://web113.ntt-east.co.jp/selfcheck/internet/speed.html) (確認日: 2026-12-15)
- TP-Link「ルーターの速度に関して」: [ページ](https://www.tp-link.com/jp/support/faq/690/) (確認日: 2026-12-15)
- Microsoft Learn「Get-NetAdapter」: [ページ](https://learn.microsoft.com/ja-jp/powershell/module/netadapter/get-netadapter) (確認日: 2026-12-15)
