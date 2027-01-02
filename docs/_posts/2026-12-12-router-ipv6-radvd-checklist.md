---
layout: post
title: "ルーターのIPv6ルーター広告（RA）を確認するチェックリスト"
description: "IPv6のルーター広告（RA）が端末に配る情報、Mフラグ・Oフラグの意味、プレフィックスの配布範囲、影響する端末、設定場所、元に戻す手順を確認するチェックリストです。"
category: network
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-1025.svg
translation_key: router-ipv6-radvd-checklist
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2FWi-Fi%20%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC%2F&ut=eyJwYWdlIjoidXJsIiwidHlwZSI6InRleHQiLCJjb2wiOjF9"
affiliate_advertiser: "楽天市場"
published: false
---

IPv6で端末がアドレスを自動設定するときの中心が、ルーター広告（RA）です。RAを変えると、スマートフォンや仕事用PC、IoT機器のつながり方がまとめて変わります。IPv6全体の設定は[IPv6設定の確認](/sns-affiliate-loop/2026/12/12/router-ipv6-settings-checklist/)、DNSは[DNS設定の確認](/sns-affiliate-loop/2026/12/12/router-ipv6-dns-checklist/)、上流のプレフィックスは[プレフィックス委任の確認](/sns-affiliate-loop/2026/12/12/router-ipv6-prefix-delegation-checklist/)も参考にしてください。

## 導入前の確認項目

| 確認項目 | 確認すること |
| --- | --- |
| RAの役割 | 配る情報（プレフィックス、ゲートウェイ、DNS、M/Oフラグ）と有効期間 |
| Mフラグ | 現在値。1ならDHCPv6でアドレスを配る意図か |
| Oフラグ | 現在値。1ならDNSなどをDHCPv6で配る意図か |
| プレフィックス配布 | プレフィックスと長さ（通常/64）、A・Lフラグ、有効期間 |
| 影響する端末 | PC、スマホ、IoT機器などがM/OフラグとSLAACをどう扱うか |
| 設定場所と戻し方 | LAN側のRA・DHCPv6設定、変更前の値、IPv6を切る手順 |

RAはルーターが定期的に送るほか、端末の要求（Router Solicitation）に応じても送られます。中身は、アドレスを自動生成するプレフィックス、デフォルトゲートウェイの寿命、DNS、M/Oフラグです。プレフィックス情報にはAフラグ（自動生成の許可）、Lフラグ（同一リンク）、有効期間と優先期間が付きます。ルーターの寿命（Router Lifetime）が0の広告は、そのルーターをデフォルトゲートウェイにしないという意味です。

Mフラグ（Managed）はアドレスをDHCPv6で取る印、Oフラグ（Other）はDNSなどアドレス以外をDHCPv6で取る印です。M=1ならOも1が一般的ですが、端末が必ず従うとは限りません。SLAACだけを使いMフラグを無視するOS（例: Android）もあるため、端末ごとに確認します。

影響するのはPC、スマホ、タブレット、ゲーム機、スマート家電、VPN、仮想マシンです。OSや世代でアドレスの作り方やDNSの受け取り方が違うため、Wi-Fiと有線、仕事用と私用に分けて一覧にします。変更後は端末ごとにアドレスとDNSを記録すると、切り分けが速くなります。

設定場所は多くの機種でLAN側の「IPv6設定」「RA」「DHCPv6サーバー」などです。WAN側の取得設定と混同せず、パススルーやプレフィックス委任と連動して配るプレフィックスが変わる機種もあります。項目名と現在値を画面ごと控えます。

戻し方は変更前に決めます。元の値、プロバイダ推奨値、初期値、IPv6を一時的に無効にする手順を控え、一度に一つだけ変えます。戻しても端末には古い情報が有効期間の残りだけ残るので、Wi-Fiの切り替え直しか再起動を行い、Windowsなら ipconfig /release6 と /renew6 も試します。回線終端装置、ルーター、端末の順の再起動が切り分けやすくなります。

## 設定後の確認

1. 管理画面でRAの送信状態、M/Oフラグ、配布プレフィックスを再確認する。
2. Windowsは ipconfig /all、macOSは ifconfig（アドレス）・netstat -rn（ゲートウェイ）・scutil --dns（DNS）、Linuxは ip -6 addr・ip -6 route・resolvectl status（または /etc/resolv.conf）でアドレス、ゲートウェイ、DNSを見る。
3. Wi-Fiと有線、PCとスマホ、IoT機器でそれぞれ接続を試す。
4. つながらない端末は、IPv6だけかIPv4でも失敗するかを切り分ける。
5. 問題があれば元に戻し、再起動後に通信を確認する。

## まとめ

- RAはプレフィックス、ゲートウェイ、DNS、M/Oフラグを配る。MはDHCPv6のアドレス、Oはその他の情報だが、従うかはOS次第。
- 設定場所はLAN側のRA・DHCPv6が中心。WAN側やパススルー、プレフィックス委任との連動も見る。
- 変更前の値と戻し手順を控え、端末をWi-Fiと有線で分けて確認する。

## 参考資料

- IETF「RFC 4861: Neighbor Discovery for IP version 6 (IPv6)」: [ページ](https://datatracker.ietf.org/doc/html/rfc4861) (確認日: 2026-12-12)
- IETF「RFC 4862: IPv6 Stateless Address Autoconfiguration」: [ページ](https://datatracker.ietf.org/doc/html/rfc4862) (確認日: 2026-12-12)
