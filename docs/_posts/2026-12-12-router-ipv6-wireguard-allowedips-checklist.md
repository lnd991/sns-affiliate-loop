---
layout: post
title: "WireGuardのAllowedIPsを決める前の確認"
description: "WireGuardのAllowedIPsが何を決める項目なのか、経路との関係、全通信と分割の違い、範囲が重なったときの優先順位、設定の控えと戻し方を、書き始める前に確認する手順にまとめます。"
category: network
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-1148.svg
translation_key: router-ipv6-wireguard-allowedips-checklist
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2FWi-Fi%20%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC%2F&ut=eyJwYWdlIjoidXJsIiwidHlwZSI6InRleHQiLCJjb2wiOjF9"
affiliate_advertiser: "楽天市場"
published: false
---

外出先や別拠点から自宅につなぐとき、WireGuardの設定で迷うのがAllowedIPsです。「つなぎたい相手」だけでなく「どの通信をトンネルに通すか」が入るため、間違えると、つながらない、あるいは意図しない通信までトンネルに入ります。方式は[スプリットトンネル](/sns-affiliate-loop/2026/12/12/router-ipv6-wireguard-split-tunnel-checklist/)、外出先からの構成は[外出先からの接続](/sns-affiliate-loop/2026/12/12/router-ipv6-wireguard-roadwarrior-checklist/)、自宅側のアドレスは[IPアドレス設計](/sns-affiliate-loop/2026/12/12/home-network-ip-planning-checklist/)で整理しています。

AllowedIPsは、ピアごとに持つIP範囲の一覧で、役割は2つあります。送信時は、宛先が範囲に入る通信をそのピアへ振り分け、受信時は、そのピアから来た通信の送信元が範囲内かを検査します。経路表と入場門を兼ねています。`wg-quick`を使うと、OSの経路もここから作られます。

全通信なら`0.0.0.0/0`と`::/0`、自宅LANだけなら`192.168.1.0/24`のような範囲を書きます。IPv6だけ通す場合は、回線側でIPv6が使えるかを先に確かめます。DNSサーバーを指定するなら、そのアドレスをAllowedIPsに含めます。含めないと、名前解決だけ外に出て、つながらない原因になります。

複数のピアで範囲が重なると、プレフィックス長が大きい、より具体的な範囲が優先されます。`0.0.0.0/0`と`192.168.1.0/24`を別のピアに書けば、後者が選ばれます。ただし意図して重ねると、どちらに出るか分かりにくいので、まず重ねない設計にします。サーバー側はクライアントのトンネル内アドレスを`/32`や`/128`で書き、クライアント側と同じ全範囲を書くと戻りの通信がおかしくなります。

## 導入前の確認項目

| 確認項目 | 確認すること |
| --- | --- |
| AllowedIPsの意味 | 振り分けと検査を兼ね、クライアント側では経路にもなるか |
| 全通信か分割か | `0.0.0.0/0`と`::/0`か、自宅LANだけか、IPv6だけ通すかを決めたか |
| 範囲の重複 | 自宅LAN、外出先のWi-Fi、テザリングの範囲が重ならないか。重なる場合の優先順位を説明できるか |
| DNSの範囲 | 指定するDNSのアドレスがAllowedIPsに含まれているか |
| 設定の控え | 変更前の設定ファイル、`wg showconf`の出力、管理画面のエクスポートを残したか |
| 戻し方 | 止める手順、残った経路の消し方、遠隔時の入口を用意したか |

## 設定後の確認

つないだら`wg show`で、`allowed ips`の表示が意図どおりか、ハンドシェイクが更新され、転送量が増えているかを見ます。次に`ip route`（Linux）や`route print`（Windows）で、書いた範囲がトンネルのインターフェースを向いているかを確認します。`wg-quick strip`で適用前の設定を読み直せます。

宛先ごとに確かめます。自宅の機器にはpingと管理画面、IPv6は`ping -6`や`tracert -6`、名前解決は`nslookup 機器名 DNSサーバー`のようにサーバーを明示します。トンネル経由かは、外部IPを表示するサイトで確認します。

戻すときは`wg-quick down`を使えば経路も一緒に消えます。`ip link del`で手動で消した場合は経路が残ることがあるので、`ip route`で見て消します。ルーターの設定は、再起動で戻るか、控えから書き戻せるかを変更前に確かめます。

## まとめ

- AllowedIPsは振り分けと検査を兼ね、クライアント側では経路にもなる。範囲は用途から決める
- 全通信は`0.0.0.0/0`と`::/0`、分割は実際のLAN範囲。DNSが範囲に入っているかも確かめる
- 範囲は重ねず、優先順位を説明できるようにする。控えと経路を含む戻し方を用意する

## 参考資料

- 消費者庁「景品表示法等」: [ページ](https://www.caa.go.jp/policies/policy/representation/fair_labeling/) (確認日: 2026-12-12)
- 厚生労働省「テレワークの適切な導入及び実施の推進のためのガイドライン」: [ページ](https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/koyou_roudou/roudoukijun/shigoto/guideline.html) (確認日: 2026-12-12)
