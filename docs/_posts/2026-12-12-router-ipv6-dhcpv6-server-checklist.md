---
layout: post
title: "DHCPv6サーバー設定を変える前の確認チェックリスト"
description: "DHCPv6サーバーの設定を変える前に、配布プールとRAのプレフィックスの関係、M/Oフラグとの整合、リース時間、DUID単位の予約、DNS配布の重複、戻し手順を順に確認します。"
category: network
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-1314.svg
translation_key: router-ipv6-dhcpv6-server-checklist
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2FWi-Fi%20%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC%2F&ut=eyJwYWdlIjoidXJsIiwidHlwZSI6InRleHQiLCJjb2wiOjF9"
affiliate_advertiser: "楽天市場"
---

DHCPv6サーバーの設定は、プール、RAのフラグ、リース時間、予約、DNS配布が別画面に分かれ、一つ変えたつもりが別の設定と食い違うことがあります。DHCPv6全体の役割は[ルーターのDHCPv6を設定する前の確認チェックリスト](/sns-affiliate-loop/2026/12/12/router-ipv6-dhcpv6-checklist/)、固定割り当ては[DHCPの固定割り当て（予約）を設定する前の確認](/sns-affiliate-loop/2026/12/12/router-dhcp-reservation-checklist/)、RAでのDNS配布は[IPv6のRAでDNSを配る前の確認チェックリスト](/sns-affiliate-loop/2026/12/12/router-ipv6-ra-dns-checklist/)で整理しています。

## 導入前の確認項目

| 確認項目 | 確認すること |
| --- | --- |
| プレフィックスとプール | RAで広告するLAN側の/64と、DHCPv6の配布範囲が同じネットワーク内にあるか |
| RAのM/Oフラグ | 現在値とDHCPv6のモード（ステートフル／ステートレス／無効）が一致しているか |
| リース時間 | 優先・有効期間、T1・T2、RAのプレフィックス有効期間との大小関係 |
| 予約 | DUIDとIAIDで登録されているか、動的プールの外にあるか |
| DNS配布 | DHCPv6とRAのRDNSS/DNSSLで違う値を配っていないか |
| 戻し方 | 変更前の値、プロバイダ推奨値、IPv6を無効にする手順を控えたか |

## プールはRAのプレフィックスと揃える

DHCPv6が配るアドレスは、原則としてLANインターフェースと同じ/64（RAで広告しているプレフィックス）の一部にします。別の/64にすると、端末はルーターと同じリンクにいないと判断され、経路がない限り通信できません。ISPからプレフィックス委任で/56や/60を受けている場合も、LANにはそのうち1つの/64を割り当ててプールを収めます。ISP側でプレフィックスが変わると古いプールは無効になるため、取得値と突き合わせます。

ルーター自身のアドレスと予約用アドレスはプールの外に置きます。同じ/64ではSLAACとDHCPv6が併存するため完全には分離できませんが、衝突は重複アドレス検出（DAD）のログで気づけます。

## M/Oフラグとモードを一致させる

Mフラグはアドレスを、OフラグはDNSなどその他の情報をDHCPv6で取る意図をRAで示します。M=1なのにサーバーがIA_NAを配れない、O=1なのにDNSの設定がない、という状態では端末が待ち続けたり、名前解決だけ失敗したりします。AフラグはSLAAC用で、AndroidのようにSLAACしか使わない端末もあるため機器ごとに確認します。

WAN側のDHCPv6（プレフィックス取得、IA_PD）とLAN側のサーバーは別の機能なので、LAN側を触るときはWAN側の値を変えないよう画面を分けて控えます。

## リース時間はRAの有効期間と比べる

IA_NAには優先期間、有効期間、更新を始めるT1、別サーバーを探すT2があります。DHCPv6の有効期間がRAのプレフィックス有効期間より長いと、プレフィックスが変わった後も古いアドレスが残ります。長いほど安定しますが変更が反映されにくく、短いほど更新の通信が増えます。配布済みのリースは、端末が更新するまで古い期限のままです。

## 予約はDUID単位で考える

IPv6の予約はMACアドレスではなく、DUID（とIAID）で端末を識別するのが一般的です。DUIDにはMACアドレスが含まれることが多いものの、OSの再インストールや仮想マシンの複製で変わります。プライバシー用の一時アドレスは予約とは別に生成されるため、予約は安定アドレスに限られ、動的プールの外側に取ります。

## DNSは一箇所にそろう

DHCPv6ではDNSサーバー（オプション23）と検索ドメイン（オプション24）を配れます。RAのRDNSS/DNSSLと同時に違う値を配ると、端末がどちらを使うかは保証されません。両方を配るなら同じ値にするか、片方に寄せます。

## 戻し方

変更前に、モード、プール、M/O/Aフラグ、リース時間、予約、DNSの現在値を画面ごとに控え、プロバイダ推奨値と初期値もメモします。一度に一つだけ変え、問題があればその一つを戻します。M=1のままサーバーを止めないようにします。

端末はWi-Fiか有線をつなぎ直し、Windowsなら `ipconfig /release6` と `/renew6` を試します。回線終端装置、ルーター、端末の順の再起動が切り分けやすくなります。

## 設定後の確認

1. 管理画面でDHCPv6の動作状態、プール、M/Oフラグ、リース一覧を再確認する。
2. Windowsは `ipconfig /all` と `netsh interface ipv6 show dnsservers`、macOSは `scutil --dns`、Linuxは `ip -6 addr` と `resolvectl status` でアドレスとDNSを見る。Linuxなら `rdisc6` でRAのフラグとRDNSSも比べる。
3. PC、スマートフォン、プリンター、IoT機器で試し、アドレスが取れないのかDNSだけ失敗するのか、IPv4は通るのかを切り分ける。問題があれば元に戻し、再起動後に通信を確認する。

## まとめ

- プールはRAで広告する/64の中に収め、ISPのプレフィックス変更に追従させる。
- M/OフラグはRA側、モードと配布内容はサーバー側。リース時間はRAの有効期間と比較する。
- 予約はDUID単位で動的プールの外に置き、DNSはDHCPv6とRDNSS/DNSSLで値をそろえる。変更前の値と戻し手順を控える。

## 参考資料

- IETF「RFC 8415: Dynamic Host Configuration Protocol for IPv6 (DHCPv6)」: [ページ](https://datatracker.ietf.org/doc/html/rfc8415) (確認日: 2026-12-13)
- IETF「RFC 4861: Neighbor Discovery for IP version 6 (IPv6)」: [ページ](https://datatracker.ietf.org/doc/html/rfc4861) (確認日: 2026-12-13)
- IETF「RFC 4862: IPv6 Stateless Address Autoconfiguration」: [ページ](https://datatracker.ietf.org/doc/html/rfc4862) (確認日: 2026-12-13)
- IETF「RFC 8106: IPv6 Router Advertisement Options for DNS Configuration」: [ページ](https://datatracker.ietf.org/doc/html/rfc8106) (確認日: 2026-12-13)
- IETF「RFC 8981: Temporary Address Extensions for Stateless Address Autoconfiguration in IPv6」: [ページ](https://datatracker.ietf.org/doc/html/rfc8981) (確認日: 2026-12-13)
- IETF「RFC 3633: IPv6 Prefix Options for Dynamic Host Configuration Protocol (DHCP) version 6」: [ページ](https://datatracker.ietf.org/doc/html/rfc3633) (確認日: 2026-12-13)
