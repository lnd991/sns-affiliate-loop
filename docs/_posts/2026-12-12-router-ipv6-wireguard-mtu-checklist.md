---
layout: post
title: "WireGuardのMTUを変える前の確認チェックリスト"
description: "WireGuardはカプセル化で使えるパケットが小さくなるため、大きい通信だけ止まるときは、外側回線のMTU、オーバーヘッド、トンネルの既定値、MSSクランプとの関係を順に確認します。"
category: network
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-1132.svg
translation_key: router-ipv6-wireguard-mtu-checklist
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2FWi-Fi%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC%2F&ut=eyJwYWdlIjoidXJsIiwidHlwZSI6InRleHQiLCJjb2wiOjF9"
affiliate_advertiser: "楽天市場"
published: false
---

WireGuardはUDPのVPNで、パケットを暗号化して包むため、トンネル内で使える大きさが小さくなります。包んだ後のパケットが経路上のMTUを超えると、ハンドシェイクや小さいpingは通るのに、Webページの読み込みやファイル転送だけが途中で止まることがあります。また、[WireGuardをIPv6で使う前の確認事項](/sns-affiliate-loop/2026/12/12/router-ipv6-wireguard-checklist/)、[IPv6のMTU・MSS確認チェックリスト](/sns-affiliate-loop/2026/12/12/router-ipv6-mtu-checklist/)、[WireGuardのスプリットトンネルを設定する前の確認](/sns-affiliate-loop/2026/12/12/router-ipv6-wireguard-split-tunnel-checklist/)も参考にしてください。

オーバーヘッドは、外側のIPヘッダー、UDPの8バイト、WireGuardの32バイトなどの合計です。外側がIPv6なら40＋8＋32で80、IPv4なら20＋8＋32で60バイトが目安です。外側が1500なら、トンネル内はIPv6で1420、IPv4で1440前後です。wg-quickなどの既定値1420は外側1500前提で、PPPoE（1492）やモバイル回線のように外側のMTUが小さい環境では大きすぎることがあります。外側のMTUからオーバーヘッドを引いた値で上限を決めます。

症状は特徴的です。`wg show` でハンドシェイクが更新され、小さいpingも通るのに、SSHがログイン後に固まる、大きいファイルだけ失敗する、TLS接続で止まるならMTUを疑います。MSSクランプはTCPのMSSを書き換える仕組みで、TCPにしか効きません。WireGuardはUDPなのでQUICなどは救えません。まずMTUを正しくし、クランプは補助と考えます。

## 導入前の確認項目

| 確認項目 | 確認すること |
| --- | --- |
| 外側の回線のMTU | 自宅回線がPPPoE（1492）やモバイルなど1500未満でないか |
| オーバーヘッド | 外側がIPv6なら80バイト、IPv4なら60バイトを引いた値になっているか |
| トンネルのMTU | 既定値（1420など）が回線に合っているか、現在値を見られるか |
| MSS | MTUからIPv6なら60、IPv4なら40を引いた値と整合するか |
| 症状の範囲 | 小さいpingは通り、大きい通信だけ止まらないか |
| 記録と戻し方 | 元の値、設定箇所、再起動の要否、戻し方を用意したか |

## 設定後の確認

まず現状を記録します。Linuxなら `ip link show wg0` でMTU、`wg show` でハンドシェイクと転送量を見ます。Windowsは `netsh interface ipv6 show subinterfaces` で一覧できます。

大きい通信は分割禁止のpingで試します。Linuxは `ping -6 -M do -s 1300 相手`、Windowsは `ping -6 -l 1300 -f 相手`、macOSは `ping6 -D -s 1300 相手` です。`-s` や `-l` はデータ部分なので、比べるときはICMPv6の8バイトとIPv6ヘッダーの40バイトを足します。1300が通り1400が通らないなら境目を探してMTUを少し下げます。`tracepath -6 相手` で経路の最小MTUも確認できます。

変更は一度に一か所だけにし、下げすぎません。小さくしすぎると速度が落ちます。MSSはLinuxなら `ss -i` で確認でき、クランプを入れてもUDPの通信が通るか試します。

戻すときは、記録した元のMTUに戻して再起動し、小さい通信と大きい通信の両方、ハンドシェイクの更新を確認します。遠隔作業では接続できなくなる恐れがあるため、手元の入口や再起動で戻る設定を用意してから変えます。

関連する記事として、[WireGuardのPersistentKeepaliveを設定する前の確認チェックリスト](/sns-affiliate-loop/2026/12/12/router-ipv6-wireguard-keepalive-checklist/)、[WireGuard接続時のDNS漏えいを確認するチェックリスト](/sns-affiliate-loop/2026/12/12/router-ipv6-wireguard-dns-leak-checklist/)も合わせて確認できます。

## まとめ

- 外側回線のMTUからIPv6なら80、IPv4なら60バイトを引いた値がトンネルの上限。既定の1420は外側1500が前提
- 小さいpingが通り大きい通信だけ止まるならMTUを疑い、分割禁止のpingと `tracepath` で境目を探す
- MSSクランプはTCPだけに効く。変更は一度に一か所、元の値と戻し方を記録し、戻した後は両方の通信で確認する

## 参考資料

- WireGuard「WireGuard - Fast, Modern, Secure VPN Tunnel」: [ページ](https://www.wireguard.com/) (確認日: 2026-12-12)
