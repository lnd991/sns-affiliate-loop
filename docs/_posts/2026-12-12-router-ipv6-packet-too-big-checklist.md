---
layout: post
title: ICMPv6「Packet Too Big」の確認チェックリスト
description: IPv6で大きい通信だけ止まるときに、ICMPv6のPacket Too Big（type 2）が何を伝えるメッセージなのか、MTUとの関係、届かないと起きること、ファイアウォールでの許可、pingでの確かめ方、元に戻す手順を整理します。
category: network
date: "2026-12-12 00:00:00 +0900"
image: /assets/img/post-1375.svg
translation_key: router-ipv6-packet-too-big-checklist
sponsor_unit: flets728
affiliate: true
affiliate_link: "https://rpx.a8.net/xxxxxxxx"
affiliate_advertiser: GMOとくとくBB光アクセス
affiliate_variant: fg2
affiliate_label: とくとくBB光 mini 公式サイトで確認する
head_cta_text: 詳細・申し込みはこちら →
head_cta_variant: variant_a
---




IPv6では途中のルーターがパケットを分割しません。通せない大きさのパケットを受け取ったルーターは、ICMPv6の「Packet Too Big」（type 2）で送信元に知らせます。MTUとMSSの基本は[IPv6のMTU・MSS確認チェックリスト](/sns-affiliate-loop/2026/12/12/router-ipv6-mtu-checklist/)、ICMPv6とMTUの関係は[IPv6のMTUとICMPv6の関係確認チェックリスト](/sns-affiliate-loop/2026/12/12/router-ipv6-mtu-icmp-checklist/)、フィルタ全体の見直しは[IPv6のICMPv6フィルタを変える前の確認チェックリスト](/sns-affiliate-loop/2026/12/12/router-ipv6-icmp-filter-checklist/)で整理しています。

## メッセージの意味

Packet Too Bigは「この先はこの大きさまでしか通せない」という通知です。ICMPv6ヘッダーの後に、32ビットのMTUフィールド（次に送れる最大サイズ）と、問題になった元のパケットの一部が入ります。送信元はそのMTU値を見て、以降の送信サイズを下げます。typeは2、codeは通常0です。ICMPv6のエラー通知にはレート制限がかかることがあり、同じ通知が毎回届くとは限りません。

## MTUとの関係

MTUは1つのIPパケットの上限で、IPv6ヘッダー40バイトを含みます。経路上でもっとも小さいリンクのMTUが経路MTUになり、これを調べるPMTUD（経路MTU探索）はPacket Too Bigに依存します。IPv6はどのリンクも1280バイト以上を前提とするため、通知のMTUが1280を下回る場合は、これ以上小さくして解決する話ではありません。

## 届かないと起きること

Packet Too Bigを遮断すると、小さい通信は通るのに大きい通信だけが失敗します。pingは通り名前解決もできるのに、Webページが途中で止まる、TLS接続で固まる、SSHはログイン後に固まる、大きな添付ファイルだけ送れない、といった症状が重なります。失敗が断続的に見えるのは、通知のレート制限や、NAT・ステートフルなファイアウォールが既存通信に関係するエラーを新規の内向き通信として落とすことが理由です。この状態をMTUブラックホールと呼びます。

## ファイアウォールの許可

方針はRFC 4890に沿って決めます。Packet Too Big（type 2）は双方向で落とさず、レート制限は許容します。外向きの新規通信は遮断したまま、応答と関連するエラーを通すのが基本です。近隣探索（133〜136）を止めると別の通信断につながるため、同時に見直します。

## pingでの確かめ方

分割禁止のpingで通る最大サイズを探します。Windowsは `ping -6 -f -l 1400 相手`、Linuxは `ping -6 -M do -s 1400 相手`、macOSは `ping6 -D -s 1400 相手` です。指定するのはデータ量なので、実際のパケットはデータ量＋40（IPv6）＋8（ICMPv6）です。MTU1500なら1452、PPPoEの1492なら1444、WireGuardの1420なら1372が目安です。1200から増やして通らなくなる境目を記録し、`tracepath -6 相手` と照合します。1280（データ1232）でも通らないなら、MTUではなくリンクやアドレス設定を先に疑います。

端末やルーターで通知そのものを見たいときは、`tcpdump -ni any 'icmp6 and ip6[40] == 2'`（WindowsはNpcap入りの `tshark` で `icmp6.type == 2`）で、送信元・宛先とMTU値を確認できます。現在のMTUは、Windowsは `netsh interface ipv6 show subinterfaces`、Linuxは `ip link show`、macOSは `ifconfig` で見られます。

## 戻し方

変更前のMTU、MSSクランプ、ファイアウォールのルールを控えておきます。戻すときは元の値に戻して再起動し、小さい通信、大きい通信、名前解決、Web表示の4点を確認します。遠隔作業では接続が切れる恐れがあるため、手元の入口や、再起動で元に戻る設定を用意してから変えます。直っても再発するなら、別の機器やトンネルのMTUが原因です。

## 導入前の確認項目

| 確認項目 | 確認すること |
| --- | --- |
| 経路MTU | 分割禁止pingの境目と `tracepath` の値が一致するか |
| Packet Too Big | type 2 を端末・ルーターの両方で遮断していないか |
| 最小MTU | 1280（データ1232）で通るか。1280を下回る値を強制していないか |
| 症状の範囲 | 小さい通信は通り大きい通信だけ止まるか、断続的か |
| エラーと既存通信の対応付け | NATやファイアウォールが関連エラーを落としていないか |
| 変更前の記録 | 元のMTU・MSS・ルール、戻し方、再起動の要否 |

## まとめ

- Packet Too Big（type 2）は、通せないルーターがMTU値とともに返す通知で、IPv6の経路MTUはこれで決まる
- 遮断すると、小さい通信は通るのに大きい通信だけ止まる。NATやステートフルなファイアウォールでも同じ症状になる
- 分割禁止pingで境目を測り、type 2 とNDを通し、変更は一度に一か所、元の値と戻し方を記録して4点で確認する

## 参考資料

- IETF「RFC 8200: Internet Protocol, Version 6 (IPv6) Specification」: [ページ](https://www.rfc-editor.org/rfc/rfc8200.txt) (確認日: 2026-12-13)
- IETF「RFC 8201: Path MTU Discovery for IP version 6」: [ページ](https://www.rfc-editor.org/rfc/rfc8201.txt) (確認日: 2026-12-13)
- IETF「RFC 4443: Internet Control Message Protocol (ICMPv6) for the Internet Protocol Version 6 (IPv6) Specification」: [ページ](https://www.rfc-editor.org/rfc/rfc4443.txt) (確認日: 2026-12-13)
- IETF「RFC 4890: Recommendations for Filtering ICMPv6 Messages in Firewalls」: [ページ](https://www.rfc-editor.org/rfc/rfc4890.txt) (確認日: 2026-12-13)
