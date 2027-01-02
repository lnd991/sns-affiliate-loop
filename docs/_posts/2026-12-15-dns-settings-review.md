---
layout: post
title: "DNSの設定見直し、戻せるように控えてから点検する"
description: "DNSの設定を見直すときに、現在値の記録、PC・ルーター・端末のどこで指定されているかの確認、優先して見る項目、変更後のテストと戻し方を整理します。"
category: network
translation_key: dns-settings-review
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52085.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=Wi-Fi%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

回線の乗り換え、ルーターの買い替え、仕事用の端末の追加。こうした機会の前後で、DNSの設定だけが古いまま残ることがあります。見直しの目的は「速くなる設定」を入れることではなく、いまどこで何が指定されているかを把握し、説明できない上書きを減らすことです。変更する前に戻せる状態を作っておくのが前提になります。

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="DNSの設定見直しは記録、現状確認、優先項目、一つずつ変更、確認と記録の順に進める">
<defs><marker id="arr-dns-settings-review" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="8" y="45" width="136" height="60" rx="10" fill="#312e81"/>
<text x="76" y="82" text-anchor="middle" fill="#ffffff" font-size="15">1. 記録</text>
<path d="M144 75H168" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-dns-settings-review)"/>
<rect x="168" y="45" width="136" height="60" rx="10" fill="#312e81"/>
<text x="236" y="82" text-anchor="middle" fill="#ffffff" font-size="15">2. 現状確認</text>
<path d="M304 75H328" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-dns-settings-review)"/>
<rect x="328" y="45" width="136" height="60" rx="10" fill="#312e81"/>
<text x="396" y="82" text-anchor="middle" fill="#ffffff" font-size="15">3. 優先項目</text>
<path d="M464 75H488" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-dns-settings-review)"/>
<rect x="488" y="45" width="136" height="60" rx="10" fill="#312e81"/>
<text x="556" y="82" text-anchor="middle" fill="#ffffff" font-size="15">4. 一つずつ変更</text>
<path d="M624 75H648" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-dns-settings-review)"/>
<rect x="648" y="45" width="136" height="60" rx="10" fill="#312e81"/>
<text x="716" y="82" text-anchor="middle" fill="#ffffff" font-size="15">5. 確認と記録</text>
</svg>
<figcaption>変更する前に記録し、優先度の高い項目から一つずつ進め、終わったら記録を更新します。</figcaption>
</figure>

## 見直す前に現在の設定を控える

Windowsならコマンドプロンプトで `ipconfig /all` を実行すると、各アダプターのDNSサーバーのアドレスまで含めた設定を一覧できます。Microsoft Learnの解説にも、ipconfigはTCP/IPの設定値の表示やDNS設定の更新に使うコマンドと記載されています。ルーターの管理画面、スマートフォンのWi-Fi設定も開き、同じように現在値を控えます。Google Public DNSの手順でも、変更前に現在のサーバーアドレスを書き留めることが推奨されています。日付・理由・元の値の3点をメモに残しておけば、不調になったときに戻す判断が早くなります。

## 設定は「PC・ルーター・端末」に分かれる

DNSの指定は一か所だけではありません。ルーターがDHCPで全端末に配る値、PCに手動で入れた値、スマートフォンの「プライベートDNS」やブラウザのDoH（HTTPS経由のDNS）など、複数の層があります。Cloudflareの1.1.1.1の案内でも、既定ではISPのDNSサーバーが使われ、端末やルーターごとに変更先を選べると説明されています。PCに手動設定が残っていると、ルーター側の値より優先されることがあります。まずは層ごとに「自動か手動か」を整理し、同じDNSアドレスをプライマリとセカンダリの両方に入れていないかも確認します。Googleも、信頼性のため少なくとも2つのアドレスを設定し、同じ値は指定しないよう案内しています。

## 優先して見る項目

全部を一度に変えず、次の順で確認します。

- 理由のない手動設定が残っていないか（基本は自動取得に戻して様子を見る）
- 前のプロバイダや古いルーターのアドレスが、IPv4・IPv6のどちらかに残っていないか
- セカンダリが未設定、またはプライマリと同じ値になっていないか
- VPN、ブラウザ、端末の設定がDNSを上書きしていないか
- 家族の端末も含めて、同じ症状が出ているか

ルーター側の点検項目は[ルーターの設定を見直す記事](/sns-affiliate-loop/2026/12/15/router-settings-review/)、Wi-Fi側の設定は[Wi-Fiの設定を見直す記事](/sns-affiliate-loop/2026/12/15/wifi-settings-review/)で扱っています。

## 症状から見る場所を決める

DNSは、問い合わせを代行するリゾルバーと、ドメインの情報を持つ権威サーバーに役割が分かれます（RFC 1034）。あるサイトだけおかしい場合と、全部の名前が引けない場合とでは、疑う場所が違います。

| 症状 | まず見る場所 | 確認すること |
| --- | --- | --- |
| すべての端末で名前が引けない | ルーター | 上流のDNS、再起動 |
| 特定のPCだけ | PCの設定 | 手動DNS、VPN、hosts |
| 特定のサイトだけ開けない | 端末・ブラウザ | キャッシュ、DoH、プライベートDNS |
| 設定を変えた直後から不調 | 直前の変更 | 元の値に戻す |
| 外出先でだけ開けない | 端末 | ネットワークごとの個別設定 |

## 変更は一つずつ、確認と記録まで

変更したら、`ipconfig /flushdns` でDNSのキャッシュを消し、ブラウザで開き直します。Microsoft Learnも、DNSのトラブル時にキャッシュを消去する用途を説明しています。Googleの手順では、名前で開けるか、IPアドレスで開けるかを試す方法が案内されています。IPで開けるのに名前で開けない場合は、DNSの設定を疑います。逆にどちらも開けないなら、回線やWi-Fi側を先に確認します。名前解決の切り分けは[名前解決ができないときの記事](/sns-affiliate-loop/2026/12/15/dns-not-resolving/)にまとめています。しばらく使って問題があれば元に戻し、最後に変更日・値・理由を記録し直します。

## まとめ

- 見直しは変更ではなく、PC・ルーター・端末の現在値を記録するところから始める
- 手動設定は理由がなければ自動取得に戻し、IPv4とIPv6の両方を見る
- プライマリとセカンダリは別のアドレスにし、上書き元を層ごとに確認する
- 変更は一つずつ行い、キャッシュ消去と名前・IPの両方での確認をセットにする
- 問題があれば元の値に戻し、変更日・値・理由を更新する

## あわせて読みたい

- [VPN設定の見直し、接続先・認証・通信範囲を点検](/sns-affiliate-loop/2026/12/15/vpn-settings-review/)
- [ルーター設定の見直し、残す設定と消す設定を分ける理由](/sns-affiliate-loop/2026/12/15/router-settings-review/)
- [メッシュWi-Fi、ノード配置でローミングは変わる？](/sns-affiliate-loop/2026/12/15/mesh-device-settings-review/)

## 参考資料

- Google for Developers「Get Started | Public DNS」: [ページ](https://developers.google.com/speed/public-dns/docs/using) (確認日: 2026-12-15)
- Cloudflare Docs「Set up | 1.1.1.1」: [ページ](https://developers.cloudflare.com/1.1.1.1/setup/) (確認日: 2026-12-15)
- Microsoft Learn「ipconfig」: [ページ](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/ipconfig) (確認日: 2026-12-15)
- RFC 1034「Domain Names - Concepts and Facilities」: [ページ](https://www.rfc-editor.org/rfc/rfc1034.html) (確認日: 2026-12-15)
