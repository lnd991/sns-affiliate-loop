---
layout: post
title: "ルーターのDHCPv6を設定する前の確認チェックリスト"
description: "DHCPv6の役割、ステートフルとステートレスの違い、RAのM/Oフラグとの関係、設定場所、影響する端末、元に戻す手順を確認するチェックリストです。"
category: network
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-1041.svg
translation_key: router-ipv6-dhcpv6-checklist
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2FWi-Fi%20%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC%2F&ut=eyJwYWdlIjoidXJsIiwidHlwZSI6InRleHQiLCJjb2wiOjF9"
affiliate_advertiser: "楽天市場"
published: false
---

IPv6のアドレスやDNSを端末に配るとき、ルーター広告（RA）と並んで関係するのがDHCPv6です。どちらが何を配るのかを決めずに設定を変えると、端末によってアドレスが取れない、DNSだけ届かないといった差が出ます。RAの意味は[IPv6ルーター広告（RA）の確認](/sns-affiliate-loop/2026/12/12/router-ipv6-radvd-checklist/)、DNSの配布方法は[IPv6用DNS設定の確認](/sns-affiliate-loop/2026/12/12/router-ipv6-dns-checklist/)、アドレス範囲の考え方は[自宅ネットワークのIPアドレス設計の確認](/sns-affiliate-loop/2026/12/12/home-network-ip-planning-checklist/)もあわせて読むと、変更する場所が整理できます。

## 導入前の確認項目

| 確認項目 | 確認すること |
| --- | --- |
| DHCPv6の役割 | アドレスやDNS、ドメイン名などを端末に配る仕組み。RAが配る情報との分担 |
| ステートフルかステートレスか | 現在のモード。アドレスも配る（ステートフル）か、DNSなどだけ配る（ステートレス）か |
| RAのM/Oフラグ | 現在値。M=1でアドレス、O=1でその他情報をDHCPv6で取る意図になっているか |
| アドレスプールと貸出期間 | 配る範囲、重複や枯渇がないか、優先・有効期間の設定 |
| 影響する端末 | PC、スマホ、IoT機器がM/OフラグとSLAACをどう扱うか |
| 設定場所と戻し方 | LAN側のDHCPv6・RA設定、変更前の値、IPv6を切る手順 |

DHCPv6は、端末にIPv6アドレスやDNSサーバー、ドメイン名などを配る仕組みです。RAもプレフィックスやゲートウェイ、DNSを配れるため、どちらが何を担当するかを決めておかないと、二重に配ったり片方だけ届いたりします。DHCPv6はサーバーが配布状態（貸し出したアドレスや期限）を持つ点が、RAだけの自動設定（SLAAC）と違います。

ステートフルDHCPv6は、サーバーがアドレスそのものを配り、端末はそれを使います。Mフラグ（Managed）が1の広告は、この方式でアドレスを取る意図を示します。ステートレスDHCPv6は、アドレスはSLAACで端末が自分で作り、DNSなどアドレス以外の情報だけを受け取る方式で、Oフラグ（Other）が対応します。M=1ならOも1にする設定が一般的ですが、実際に従うかはOS次第です。

MフラグとOフラグはRAに入っており、DHCPv6サーバー側の設定というよりRAの設定です。M=1でもDHCPv6サーバーが動いていない、プールが空、サーバー側でアドレスを配る設定になっていない、といった状態ではアドレスが取れません。なおAフラグはSLAACでアドレスを自動生成するためのもので、DHCPv6のIA_NAとは別の仕組みです。フラグとサーバーの両方を確認します。

影響するのはPC、スマートフォン、タブレット、ゲーム機、スマート家電、プリンター、VPN、仮想マシンです。OSや世代でM/Oフラグの扱いが違い、AndroidのようにアドレスをSLAACで構成するものもあります。Wi-Fiと有線、仕事用と私用、サーバー的な機器を分けて一覧にし、それぞれがどの方法でアドレスとDNSを得ているかを記録します。

設定場所は多くの機種でLAN側の「IPv6設定」「DHCPv6サーバー」「RA」などです。DHCPv6のモード（ステートフル／ステートレス／無効）、配布範囲、DNS、貸出期間、RAのM/Oフラグは別の画面にあることがあります。WAN側のDHCPv6（プレフィックス委任の取得）と混同せず、項目名と現在値を画面ごと控えます。

戻し方は変更前に決めます。元の値、プロバイダ推奨値、初期値、IPv6を一時的に無効にする手順を記録し、一度に一つだけ変えます。戻しても端末には古い情報が有効期間の残りだけ残るため、Wi-Fiの切り替え直しか再起動を行い、Windowsなら ipconfig /release6 と /renew6 も試します。回線終端装置、ルーター、端末の順の再起動が切り分けやすくなります。

## 設定後の確認

1. 管理画面でDHCPv6の動作状態、配布範囲、M/Oフラグを再確認する。
2. Windowsは ipconfig /all、macOSは ifconfig（アドレス）・netstat -rn（ゲートウェイ）・scutil --dns（DNS）、Linuxは ip -6 addr・ip -6 route・resolvectl status でアドレス、ゲートウェイ、DNSを見る。
3. Wi-Fiと有線、PCとスマホ、IoT機器でそれぞれ接続を試す。
4. つながらない端末は、IPv6だけかIPv4でも失敗するか、アドレスが取れないのかDNSだけ失敗するのかを切り分ける。
5. 問題があれば元に戻し、再起動後に通信を確認する。

関連する記事として、[DHCPv6ステートレスを設定する前の確認チェックリスト](/sns-affiliate-loop/2026/12/12/router-ipv6-dhcpv6-stateless-checklist/)、[DHCPv6リレーを設定する前の確認チェックリスト](/sns-affiliate-loop/2026/12/12/router-ipv6-relay-checklist/)、[ルーターの静的ルートを設定する前の確認チェックリスト](/sns-affiliate-loop/2026/12/12/router-static-route-checklist/)も合わせて確認できます。

## まとめ

- DHCPv6はアドレスやDNSを配る仕組み。RAとの分担を決め、ステートフル（Mフラグ）とステートレス（Oフラグ）のどちらを使うか明確にする。
- M/OフラグはRA側、配布範囲や貸出期間はDHCPv6サーバー側。フラグとサーバーの両方を確認する。
- 変更前の値と戻し手順を控え、端末をWi-Fiと有線で分けて確認する。

## 参考資料

- IETF「RFC 8415: Dynamic Host Configuration Protocol for IPv6 (DHCPv6)」: [ページ](https://datatracker.ietf.org/doc/html/rfc8415) (確認日: 2026-12-12)
- IETF「RFC 4862: IPv6 Stateless Address Autoconfiguration」: [ページ](https://datatracker.ietf.org/doc/html/rfc4862) (確認日: 2026-12-12)
