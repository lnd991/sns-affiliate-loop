---
layout: post
title: "WireGuardの経路上のMTU探索を確認するチェックリスト"
description: "WireGuardのトンネル越しに大きい通信だけ止まるとき、PMTUDとICMPv6のPacket Too Bigがどこで途切れているか、分割禁止のpingで境目を測る方法、MSSクランプとの違い、元に戻す手順を整理します。"
category: network
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-1185.svg
translation_key: router-ipv6-wireguard-mtu-discovery-checklist
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=Wi-Fi%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

WireGuardは内側のパケットを暗号化して、外側のIPパケットで包んで送ります。包んだ後のパケットが経路上のMTUを超えると、通信はそこで止まります。IPv6では途中のルーターがパケットを分割しないため、経路の最小MTUを知らせるPMTUD（経路MTU探索）とICMPv6の「Packet Too Big」が重要な役割を持ちます。トンネルのMTU値そのものは[WireGuardのMTUを変える前の確認チェックリスト](/sns-affiliate-loop/2026/12/12/router-ipv6-wireguard-mtu-checklist/)、IPv6全体のMTUとMSSは[IPv6のMTU・MSS確認チェックリスト](/sns-affiliate-loop/2026/12/12/router-ipv6-mtu-checklist/)、不調の切り分けは[自宅ネットワークの不調時の切り分け前チェックリスト](/sns-affiliate-loop/2026/12/12/home-network-troubleshooting-checklist/)と合わせて読むと整理しやすいです。

PMTUDでは、送信元が最初は大きなパケットを送り、通せないルーターがICMPv6のPacket Too Big（type 2）を返します。この通知には通せるMTUが含まれ、送信元はそれに合わせてサイズを下げます。トンネルでは、外側の経路で発生した通知がWireGuardの端点に届き、端点が内側の送信元へ伝える必要があります。外側でICMPv6を遮断していたり、端点から内側への通知が届かなかったりすると、大きいパケットだけが消え、再送が繰り返されます。

MTUが原因の症状は特徴的です。`wg show` でハンドシェイクが更新され、小さいpingも通り、DNSも引けるのに、Webページの読み込みが途中で止まる、TLS接続で固まる、SSHはログイン後に固まる、大きいファイルだけ失敗する、といったことが起きます。TCPのMSSクランプが効いてTCPは通るのに、UDPを使うQUIC（HTTP/3）だけ不調、ということもあります。pingが通ってもアプリが止まる点を見落とさないようにします。

## 確認項目

| 確認項目 | 確認すること |
| --- | --- |
| 外側経路のMTU | PPPoE（1492）やモバイル回線など、1500未満の回線でないか |
| オーバーヘッドと内側MTU | 外側がIPv6なら80バイト（40＋8＋32）を引いた値が内側の上限になっているか |
| ICMPv6の通過 | Packet Too Big（type 2）を外側・内側の両方で遮断していないか |
| pingの境目 | 分割禁止のpingで、通る最大サイズを測れるか |
| MSSクランプの範囲 | TCPにしか効かないことを理解し、UDPの通信も試すか |
| 記録と戻し方 | 元のMTU、設定箇所、再起動の要否、戻す手順を控えたか |

## 設定後の確認

まず現状を記録します。Linuxなら `ip link show wg0` でMTU、`wg show` でハンドシェイクと転送量を見ます。Windowsは `netsh interface ipv6 show subinterfaces` でインターフェースごとのMTUを一覧できます。

大きさの境目は分割禁止のpingで探します。Linuxは `ping -6 -M do -s 1300 相手`、Windowsは `ping -6 -l 1300 -f 相手`、macOSは `ping6 -D -s 1300 相手` です。`-s` や `-l` はデータ部分なので、実際のパケットはデータ量にIPv6ヘッダーの40バイトとICMPv6の8バイトを足した値になります。1200から始めて100ずつ増やし、通らなくなる境目を記録します。1300が通り1400が通らないなら、内側のMTUはその間にあります。`tracepath -6 相手` で経路の最小MTUも確認できます。

MSSクランプはTCPのSYNにあるMSSを書き換える仕組みで、TCPにしか効きません。WireGuardはUDPなので、クランプを入れてもQUICやICMPv6の通知は救えません。まずMTUとICMPv6の通過を正し、クランプは補助として使います。クランプで症状が消えたとしても、MTUの問題が隠れているだけのことがあります。

戻すときは、控えた元の値に戻して再起動し、小さい通信と大きい通信の両方、ハンドシェイクの更新を確認します。Linuxなら `ip link set wg0 mtu 1420` のように戻し、wg-quickの設定ファイルにMTU行を書いた場合はその行も直します。遠隔作業では接続が切れる恐れがあるため、手元の入口や、再起動で元に戻る設定を用意してから変えます。

関連する記事として、[WireGuard接続時のDNS漏えいを確認するチェックリスト](/sns-affiliate-loop/2026/12/12/router-ipv6-wireguard-dns-leak-checklist/)、[WireGuardのハンドシェイクを確認する手順 — 表示の読み方とつながらないときの切り分け](/sns-affiliate-loop/2026/12/12/router-ipv6-wireguard-handshake-checklist/)も合わせて確認できます。

## まとめ

- IPv6ではルーターが分割しないため、Packet Too Big（type 2）が外側から端点、端点から内側の送信元へ届くかを確認する
- 分割禁止のpingで通る最大サイズを測り、データ量に40＋8バイトを足してMTUと比べる
- MSSクランプはTCPだけに効く。変更は一度に一か所、元の値と戻し方を記録し、戻した後は両方の通信で確認する

この記事にはアフィリエイト広告を含みます。

## 参考資料

- IETF「RFC 8200: Internet Protocol, Version 6 (IPv6) Specification」: [ページ](https://www.rfc-editor.org/rfc/rfc8200.txt) (確認日: 2026-12-12)
- IETF「RFC 8899: Packetization Layer Path MTU Discovery for Datagram Transports」: [ページ](https://www.rfc-editor.org/rfc/rfc8899.txt) (確認日: 2026-12-12)
- WireGuard「WireGuard - Fast, Modern, Secure VPN Tunnel」: [ページ](https://www.wireguard.com/) (確認日: 2026-12-12)
