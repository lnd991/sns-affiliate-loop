---
layout: post
title: "IPv6のRAでDNSを配る前の確認チェックリスト"
description: "IPv6のルーター広告（RA）に載せるRDNSSとDNSSLの考え方、端末が受け取る条件、DHCPv6との併用、設定後の確認と戻し方を整理します。"
category: network
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-1260.svg
translation_key: router-ipv6-ra-dns-checklist
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2FWi-Fi%20%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC%2F&ut=eyJwYWdlIjoidXJsIiwidHlwZSI6InRleHQiLCJjb2wiOjF9"
affiliate_advertiser: "楽天市場"
published: false
---

IPv6では、DNSサーバーの情報もルーター広告（RA）に載せて配れます。アドレスやゲートウェイと同じ広告にDNSを入れておくと、端末ごとの設定なしで名前解決の設定がそろう一方、意図しない値が広まると切り分けが難しくなります。RAの基本は[ルーターのIPv6ルーター広告（RA）を確認するチェックリスト](/sns-affiliate-loop/2026/12/12/router-ipv6-radvd-checklist/)、DNS全般は[ルーターのIPv6用DNS設定を変える前の確認チェックリスト](/sns-affiliate-loop/2026/12/12/router-ipv6-dns-checklist/)、アドレスの自動設定は[SLAACを有効にする前に確認するチェックリスト](/sns-affiliate-loop/2026/12/12/router-ipv6-slaac-checklist/)、DHCPv6側の設定は[ルーターのIPv6 DHCPv6設定を確認するチェックリスト](/sns-affiliate-loop/2026/12/12/router-ipv6-dhcpv6-checklist/)も参考にしてください。

## 導入前の確認項目

| 確認項目 | 確認すること |
| --- | --- |
| RDNSSとDNSSLの役割 | DNSサーバーのアドレスと有効期間、検索ドメインの一覧をそれぞれ配るもの。どちらを配るか |
| 配る値 | プロバイダのDNSか自前のDNSか。広告ブロックや社内名前解決を指す場合の影響範囲 |
| 端末が受け取る条件 | OSが対応しているか、手動設定やVPNが上書きしていないか、IoT機器やプリンターは無視しないか |
| DHCPv6との併用 | Mフラグ・Oフラグの現在値、DHCPv6でDNSを配っているか、違う値が重なっていないか |
| 現在値と設定場所 | WAN側の取得値、LAN側の配布値、RDNSS/DNSSLの有効・無効と有効期間 |
| 戻し方 | 元の値、RDNSS/DNSSLを切る手順、DHCPv6のDNS配布を戻す手順、端末の再起動 |

RDNSS（Recursive DNS Server）は、RAに載せる再帰DNSサーバーのアドレスと有効期間の組です。DNSSL（DNS Search List）は、example.lanのような検索対象ドメインを配るもので、短い名前を入力したときに補われるドメインを決めます。どちらもRAの拡張オプションで、配る値がプロバイダのDNSか、自前のDNS（広告ブロックや社内の名前解決）かで影響する範囲が変わります。

端末が受け取る条件は、RAを受け入れていること、OSがこの拡張に対応していること、手動のDNS設定やVPNが優先していないことです。対応状況はOSや世代で差があり、家電やIoT機器、古いプリンターは無視することがあります。主要なPCやスマートフォンだけ試して満足せず、普段使う機器を一覧にしておきます。

DHCPv6との併用では、RAのMフラグ（アドレスをDHCPv6で取る）とOフラグ（その他の情報をDHCPv6で取る）、そしてDHCPv6側でDNSを配っているかを見ます。RDNSSとDHCPv6の両方から違うDNSが配られると、端末はどちらかを選ぶため、意図したサーバーが使われるとは限りません。片方に寄せるか、同じ値を配るようにします。

現在値と設定場所は、WAN側で取得しているDNS、LAN側で配っているDNS、RDNSS/DNSSLの有効・無効、有効期間を分けて記録します。管理画面の項目名は機種で異なり、「RA」「IPv6 DNS」「RDNSS」などの場所に散っています。

戻し方は、元の値、RDNSS/DNSSLを切る手順、DHCPv6のDNS配布を戻す手順、IPv6を一時的に無効にする手順を控えます。変更後は古い情報が有効期間の残りだけ端末に残るため、Wi-Fiの接続し直しや端末の再起動も行います。

## 設定後の確認

1. 管理画面でRDNSS/DNSSLの値と有効期間、Oフラグを確認する。
2. Windowsは `netsh interface ipv6 show dnsservers` と `ipconfig /all`、macOSは `scutil --dns`、Linuxは `resolvectl status` で、端末が実際に使うDNSを見る。
3. Linuxなら `rdisc6` や `radvdump` でRAの中身を確認し、配っている値と端末の表示を比べる。
4. PC、スマートフォン、プリンター、テレビなど、普段使う機器で名前解決を試す。
5. IPv6だけ失敗するのか、IPv4でも失敗するのかを切り分ける。
6. 問題があれば元に戻し、再起動後に通信を確認する。

## まとめ

- RAのRDNSSはDNSサーバー、DNSSLは検索ドメインを配る拡張。有効期間があるため、配るのをやめても端末に残る
- 端末が受け取れるかはOSと機器次第。DHCPv6と併用するときは、どちらが配るDNSを使うか決める
- 変更前の値と戻し手順を控え、端末ごとに実際に使われているDNSを確認する

## 参考資料

- IETF「RFC 8106: IPv6 Router Advertisement Options for DNS Configuration」: [ページ](https://datatracker.ietf.org/doc/html/rfc8106) (確認日: 2026-12-13)
- IETF「RFC 4861: Neighbor Discovery for IP version 6 (IPv6)」: [ページ](https://datatracker.ietf.org/doc/html/rfc4861) (確認日: 2026-12-13)
