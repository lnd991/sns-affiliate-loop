---
layout: post
title: DHCPv6ステートレスを設定する前の確認チェックリスト
description: ステートレスDHCPv6とステートフルの違い、RAのM/Oフラグとの役割分担、DNSだけ配る場面の判断、設定後の確認と戻し方を整理します。
category: network
date: "2026-12-12 00:00:00 +0900"
image: /assets/img/post-1289.svg
translation_key: router-ipv6-dhcpv6-stateless-checklist
sponsor_unit: flets728
affiliate: true
affiliate_link: "https://rpx.a8.net/xxxxxxxx"
affiliate_advertiser: GMOとくとくBB光アクセス
affiliate_variant: fg2
affiliate_label: とくとくBB光 mini 公式サイトで確認する
head_cta_text: 料金プランを比較する →
head_cta_variant: variant_c
---




IPv6でアドレスは自動設定のまま、DNSや検索ドメインだけを配りたいときに候補になるのがステートレスDHCPv6です。アドレスはSLAAC、その他の設定はDHCPv6という分担になりますが、RAのM/Oフラグとサーバー側の設定がかみ合わないと、端末によって受け取ったり受け取らなかったりします。DHCPv6全体の項目は[ルーターのDHCPv6を設定する前の確認チェックリスト](/sns-affiliate-loop/2026/12/12/router-ipv6-dhcpv6-checklist/)、RAでDNSを配る方法は[IPv6のRAでDNSを配る前の確認チェックリスト](/sns-affiliate-loop/2026/12/12/router-ipv6-ra-dns-checklist/)、アドレスの自動設定は[SLAACを有効にする前に確認するチェックリスト](/sns-affiliate-loop/2026/12/12/router-ipv6-slaac-checklist/)もあわせて確認してください。

## ステートレスとステートフルの違い

| 項目 | ステートフル | ステートレス |
| --- | --- | --- |
| アドレス | サーバーが配る（IA_NA） | SLAACで端末が作る |
| 配る情報 | アドレス、DNS、ドメイン名など | DNS、ドメイン名など |
| RAのフラグ | M=1（Oも1が一般的） | M=0、O=1 |
| 主なやり取り | Solicit/Advertise/Request/Reply | Information-request/Reply |
| サーバーの状態 | 貸し出しと期限を管理 | 貸し出しの管理は不要 |

ステートフルはサーバーがアドレスを割り当てて期限を管理します。ステートレスはアドレスを配らず、端末の問い合わせに設定だけを返します。名前は似ていますが、端末がアドレスをどこから得るかが根本的に違います。

## M/OフラグとRAの役割分担

Mフラグ（Managed）は「アドレスをDHCPv6で取る」、Oフラグ（Other）は「DNSなどその他の情報をDHCPv6で取る」という意図をRAで示すものです。ステートレスで使うならM=0・O=1、SLAAC用のプレフィックスはA=1、という組み合わせが基本になります。

M=1のままDHCPv6サーバーがアドレスを配れない状態だと、端末は来ないアドレスを待つことがあります。逆にO=0だと、フラグに従う端末はDNSを問い合わせません。ただしフラグはあくまで意図を示すもので、無視するOSや、DHCPv6を使わずRAのRDNSSに頼る端末（Androidなど）もあります。

## DNSだけ配る場面

- 検索ドメイン（DNSSL）など、RAのRDNSSだけでは配れない情報を渡したい
- RDNSSを無視する機器にもDNSを届けたい
- アドレス構成は変えず、DNSの値だけを切り替えたい

DNSサーバーの情報だけなら、RAのRDNSSのほうが対応端末が多く、Androidも受け取れます。ステートレスDHCPv6は「DHCPv6に対応する端末に、RDNSSとは別の情報を配る」補助と考えると整理しやすいです。RDNSSとDHCPv6で違うDNSを同時に配ると、端末がどちらを選ぶかは保証されません。値はそろえるか、片方に寄せます。

## 導入前の確認項目

| 確認項目 | 確認すること |
| --- | --- |
| 現在のモード | ステートフル・ステートレス・無効のどれか。アドレスを配っているか |
| M/O/Aフラグ | 現在値。M=0・O=1・A=1になっているか |
| 配るDNSとドメイン | RDNSS・DNSSLと重複していないか。WAN側の取得値と混同していないか |
| 対象端末 | PC、スマホ、プリンター、テレビ、IoT機器がDHCPv6やRDNSSを扱えるか |
| 設定場所 | LAN側のDHCPv6サーバーとRA。WAN側のDHCPv6（プレフィックス取得）と別か |
| 戻し方 | 元の値、Oフラグを戻す手順、端末の再接続と再起動 |

## 設定後の確認

1. 管理画面でステートレスDHCPv6が有効か、配るDNS、O=1・M=0を再確認する。
2. 端末のアドレスがSLAACのプレフィックスから作られているか見る（Windowsは `ipconfig /all`、Linuxは `ip -6 addr`）。
3. 実際に使うDNSを確認する（Windowsは `netsh interface ipv6 show dnsservers`、macOSは `scutil --dns`、Linuxは `resolvectl status`）。
4. Linuxなら `rdisc6` でRAの中身を見て、M/OフラグとRDNSSの有無を確認する。
5. パケットを採り、Information-requestにReplyが返っているか見る（`tcpdump -ni any 'udp port 546 or 547'`）。
6. PC、スマートフォン、プリンターなど普段使う機器で名前解決を試し、IPv6だけ失敗するのかIPv4も失敗するのか切り分ける。

## 戻し方

変更前に、DHCPv6のモード、配るDNS、RAのM/O/Aフラグの元の値を控えます。一度に一つだけ変え、問題があればその一つを戻します。Oフラグを0に戻すかステートレスDHCPv6を無効にし、必要ならRDNSSの設定に戻します。端末はWi-Fiか有線をつなぎ直し、Windowsなら `ipconfig /release6` と `/renew6` を試し、回線終端装置、ルーター、端末の順に再起動して、IPv4とIPv6の両方の通信を確認します。

## まとめ

- ステートレスDHCPv6はアドレスを配らず、SLAACを補助してDNSなどを配る
- M/OフラグはRA側、DNSの値はDHCPv6サーバー側。M=0・O=1・A=1の組み合わせを確認する
- AndroidなどDHCPv6を使わない端末もあるため、RDNSSとの併用と配る値の重複に注意する
- 変更前の値と戻し手順を控え、Information-request/Replyと端末表示の両方で確認する

## 参考資料

- IETF「RFC 8415: Dynamic Host Configuration Protocol for IPv6 (DHCPv6)」: [ページ](https://datatracker.ietf.org/doc/html/rfc8415) (確認日: 2026-12-13)
- IETF「RFC 4861: Neighbor Discovery for IP version 6 (IPv6)」: [ページ](https://datatracker.ietf.org/doc/html/rfc4861) (確認日: 2026-12-13)
- IETF「RFC 8106: IPv6 Router Advertisement Options for DNS Configuration」: [ページ](https://datatracker.ietf.org/doc/html/rfc8106) (確認日: 2026-12-13)
- IETF「RFC 4862: IPv6 Stateless Address Autoconfiguration」: [ページ](https://datatracker.ietf.org/doc/html/rfc4862) (確認日: 2026-12-13)
