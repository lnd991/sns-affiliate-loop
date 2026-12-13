---
layout: post
title: DHCPv6の応答が遅いときの前確認チェックリスト
description: DHCPv6でIPv6アドレスやDNSがなかなか届かないときに、Solicit/Advertise/Request/Replyの流れ、Rapid Commitとの違い、サーバー側の応答設定、端末側の待ち時間、切り分けと戻し方を順に確認します。
category: network
date: "2026-12-12 00:00:00 +0900"
image: /assets/img/post-1279.svg
translation_key: router-ipv6-dhcpv6-rapid-checklist
sponsor_unit: flets728
affiliate: true
affiliate_link: "https://rpx.a8.net/xxxxxxxx"
affiliate_advertiser: GMOとくとくBB光アクセス
affiliate_variant: fg2
affiliate_label: とくとくBB光 mini 公式サイトで確認する
head_cta_text: 詳細・申し込みはこちら →
head_cta_variant: variant_a
---




DHCPv6でIPv6アドレスやDNSが届くまでに時間がかかるときは、設定値を変える前に原因を切り分けます。まず「どのメッセージまで進んでいるか」を確認します。DHCPv6全体の設定項目は[ルーターのDHCPv6を設定する前の確認チェックリスト](/sns-affiliate-loop/2026/12/12/router-ipv6-dhcpv6-checklist/)、貸出期間は[DHCPのリース期間を変更する前の確認](/sns-affiliate-loop/2026/12/12/router-dhcp-lease-time-checklist/)、家庭内の切り分けは[自宅ネットワークのトラブルシューティング](/sns-affiliate-loop/2026/12/12/home-network-troubleshooting-checklist/)で整理しています。

## まず見るべきメッセージの流れ

通常のDHCPv6は、次の4つのやり取りでアドレスを決めます。

| メッセージ | 方向 | 役割 |
| --- | --- | --- |
| Solicit | 端末 → サーバー | 配布してくれるサーバーを探す。宛先は ff02::1:2、UDPは端末546・サーバー547 |
| Advertise | サーバー → 端末 | 配布できる候補として応答する |
| Request | 端末 → 選んだサーバー | このサーバーから受け取ると決めて要求する |
| Reply | サーバー → 端末 | アドレスやDNSなどの設定を確定して返す |

このうちAdvertiseが返らないと、端末はSolicitを再送し続けます。Replyが返らないと、Requestを再送します。後から行うRenew（更新）やRebind（再結合）も別の流れなので、「初回取得が遅い」のか「更新が遅い」のかを分けて見ます。

## Rapid Commitとの違い

Rapid Commitは、Solicitにその意思を示すオプションを入れたとき、サーバーがAdvertiseを省略して直接Replyを返せる仕組みです。4メッセージが2メッセージになり、待ち時間を短くできます。

ただし、端末が希望してもサーバーが対応していなければ通常の流れに戻ります。また、複数のサーバーがある環境では、Advertiseを比較せず最初に応答したサーバーに決まりやすくなります。速さだけでなく、どのサーバーに決まるかという違いもあります。設定を変える前に、端末が要求しているか、複数サーバーがいないかを確認します。

## 端末側の待ち時間

端末はSolicitを送る前に、最大1秒程度のランダムな待ち時間を置くことがあります（RFC 8415の既定値）。応答がなければ、待ち時間を伸ばしながら再送します。サーバーから上限時間のオプションが届けば、その範囲で再送します。

「数秒遅い」のか「数分待っても取れない」のかで意味が違います。前者は正常な範囲のことも多く、後者は応答が届いていないか、サーバーが配布できない状態です。タイマーを短くするのは最後の手段にし、まずどこで止まっているかを見ます。

## サーバー側の応答設定

- DHCPv6サービスがLAN側のインターフェースで有効か。WAN側のプレフィックス取得だけが動いていないか。
- 配布範囲が枯渇・重複していないか。
- Rapid Commitの現在値が意図と一致しているか。
- 複数のDHCPv6サーバーや中継（リレー）がいないか。優先度が競合していないか。
- RAのM/OフラグとDHCPv6のモードが矛盾していないか。M=1なのにサーバーが止まっていないか。
- ルーターや端末のファイアウォールでUDP 546/547、ICMPv6（近隣探索やRA）が遮断されていないか。
- サーバーのログに、端末のDUID/IAIDごとの応答が残っているか。

## 切り分けの手順

1. 端末のアドレスがRAのプレフィックスから作られたものか、DHCPv6の配布範囲から来たものかを確認する。Linuxは `ip -6 addr`、Windowsは `ipconfig /all`、macOSは `ifconfig` を見る。
2. アドレスはSLAACで取れていてDNSだけ遅いなら、ステートレスDHCPv6（Information-request）の経路として調べる。
3. RAのM/Oフラグを確認する。M=1ならアドレス、O=1ならDNSなどをDHCPv6で取る意図になる。
4. 端末とルーターの両方でパケットを採る。LinuxやmacOSは `tcpdump -ni any 'udp port 546 or 547'` などで、Solicitの再送、Advertiseの有無、RequestへのReplyの有無を見る。
5. 別の端末、有線とWi-Fi、別のOSで試す。特定端末だけなら端末側、全部ならサーバーか経路側を疑う。
6. VPN、ゲストネットワークの隔離、IPv6を遮るセキュリティソフトを一時的に外して比べる。
7. IPv4のDHCPが正常かを確認する。IPv4も遅いなら、物理接続やルーター全体の負荷を先に見る。
8. AndroidのようにSLAACでアドレスを作る端末もあり、DHCPv6を使うかは端末ごとに違う。

## 戻し方

変更前に、DHCPv6のモード、配布範囲、Rapid Commit、RAのM/Oフラグ、DNS、貸出期間の元の値を控えます。一度に一つだけ変え、問題があればその一つを戻します。戻したあとは端末のWi-Fiか有線を再接続し、Windowsなら `ipconfig /release6` と `/renew6` も試します。必要なら回線終端装置、ルーター、端末の順に再起動します。

DHCPv6を無効にする場合は、Mフラグを1のままにしないようにします。アドレスをSLAACで取れる状態に戻してから、IPv6とIPv4の両方の通信を確認します。

## まとめ

- 遅いときは設定値より先に、Solicit/Advertise/Request/Replyのどこで止まっているかを見る。
- Rapid Commitは2メッセージに短縮できるが、サーバー対応と複数サーバーの有無を確認する。
- 端末の待ち時間は再送で伸びる。数秒と数分を分けて考え、タイマー変更は最後にする。
- 変更前の値を控え、一度に一つだけ変えて戻せる状態にする。

## 参考資料

- IETF「RFC 8415: Dynamic Host Configuration Protocol for IPv6 (DHCPv6)」: [ページ](https://datatracker.ietf.org/doc/html/rfc8415) (確認日: 2026-12-13)
- IETF「RFC 4861: Neighbor Discovery for IP version 6 (IPv6)」: [ページ](https://datatracker.ietf.org/doc/html/rfc4861) (確認日: 2026-12-13)
- IETF「RFC 4862: IPv6 Stateless Address Autoconfiguration」: [ページ](https://datatracker.ietf.org/doc/html/rfc4862) (確認日: 2026-12-13)
