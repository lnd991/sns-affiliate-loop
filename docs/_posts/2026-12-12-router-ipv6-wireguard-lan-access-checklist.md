---
layout: post
title: "WireGuardで自宅LAN全体にアクセスする前の確認"
description: "WireGuard経由で自宅LANの全機器に届くようにする前に、LANのプレフィックス、サーバー側のAllowedIPs、IP転送、ファイアウォール、経路、戻し方を順に確認する手順を整理します。"
category: network
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-1164.svg
translation_key: router-ipv6-wireguard-lan-access-checklist
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2FWi-Fi%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC%2F&ut=eyJwYWdlIjoidXJsIiwidHlwZSI6InRleHQiLCJjb2wiOjF9"
affiliate_advertiser: "楽天市場"
---

外出先から自宅のNAS、プリンター、ルーターの管理画面までまとめて使いたいときは、LAN全体へのアクセスを許可します。通信が通らない原因はクライアント側だけにあるとは限らず、サーバー側のピア設定、IP転送、ファイアウォールの転送許可がそろって初めて届きます。行き先の振り分けは[WireGuardのスプリットトンネルを設定する前の確認](/sns-affiliate-loop/2026/12/12/router-ipv6-wireguard-split-tunnel-checklist/)、AllowedIPsの考え方は[WireGuardのAllowedIPsを決める前の確認](/sns-affiliate-loop/2026/12/12/router-ipv6-wireguard-allowedips-checklist/)、自宅側のアドレス設計は[自宅ネットワークのIPアドレスを設計する前の確認](/sns-affiliate-loop/2026/12/12/home-network-ip-planning-checklist/)で整理しています。

LAN全体に届かせるには、行きと帰りの両方の経路が必要です。クライアントは「LAN宛てをトンネルへ送る」設定、サーバーは「トンネルから来た通信をLANへ転送してよい」設定、LANの機器は「返事をサーバーへ返す」経路がそろって初めて往復します。どこかが欠けると、pingは届いても管理画面が開かない、逆に片方向だけ通る、といった症状になります。

IPv6では、転送を有効にするとルーター広告（RA）の受信が止まることがあるため、上流からプレフィックスを受け取る構成では `accept_ra` の扱いも確認します。

## 導入前の確認項目

| 確認項目 | 確認すること |
| --- | --- |
| LANのプレフィックス | 管理画面や `ip addr` で実際の範囲（例: `192.168.1.0/24`、IPv6はULAやGUAのプレフィックス）を確かめ、外出先のWi-Fiやテザリングの範囲と重ならないか |
| サーバー側のAllowedIPs | サーバーのピア設定で、クライアントにはクライアントのトンネルアドレス（`/32` または `/128`）を書くのが基本。LANの範囲を書くと戻り通信が崩れることがある |
| クライアント側のAllowedIPs | 通したいLANの範囲を正確に書き、全通信にするなら `0.0.0.0/0` と `::/0` を入れるかを決める |
| IP転送 | IPv4は `net.ipv4.ip_forward`、IPv6は `net.ipv6.conf.all.forwarding` が有効か。ルーター機器では管理画面の該当項目を確認する |
| ファイアウォール | WAN側でWireGuardのUDPポートを許可し、wgインターフェースからLANへの転送を許可する。NAT（Masquerade）が必要かを決める |
| 経路と戻し方 | サーバーの経路表にLANへの経路があるか、変更前の設定を保存したか、遠隔からつながらなくなったときの入口を用意したか |

## 設定後の確認

つないだら、まず `wg show` で最新のハンドシェイクが更新され、転送量が増えるかを見ます。次に経路を確認し、Linuxなら `ip route`、Windowsなら `route print` でLAN宛ての経路がトンネルのインターフェースを向いているかを確かめます。

到達性は両方向で試します。クライアントからLANの機器へpingを送り、LANの機器からクライアントのトンネルアドレスへもpingを返します。IPv6は `ping6`（または `ping -6`）で別に確かめます。片方向だけ通るときは、サーバーの転送設定かファイアウォールの戻り許可、NATの要否を疑います。管理画面が開かないのにpingが通る場合は、ポート番号と宛先アドレスを確認します。

戻すときは、トンネルを無効にしてから保存した設定に戻します。遠隔で作業しているときは、サーバー側の変更で入れなくなる可能性があるため、一定時間後に元へ戻す予約や、手元の入口を用意してから変更します。

関連する記事として、[WireGuardサーバーを自宅に立てる前の確認](/sns-affiliate-loop/2026/12/12/router-ipv6-wireguard-server-checklist/)も合わせて確認できます。

## まとめ

- LAN全体へのアクセスは、クライアントのAllowedIPs、サーバー側のピア設定、IP転送、ファイアウォールの転送許可がそろって初めて通る
- サーバー側にはクライアントのトンネルアドレスを書き、LANの範囲はクライアント側に書く。IPv6はRAと転送の干渉も確認する
- 設定後は `wg show`、経路表、両方向のpingで確かめ、変更前の設定と遠隔時の戻し手段を用意する

## 参考資料

- WireGuard「WireGuard - Fast, Modern, Secure VPN Tunnel」: [ページ](https://www.wireguard.com/) (確認日: 2026-12-12)
- Linux Kernel Documentation「IP Sysctl」: [ページ](https://www.kernel.org/doc/html/latest/networking/ip-sysctl.html) (確認日: 2026-12-12)
