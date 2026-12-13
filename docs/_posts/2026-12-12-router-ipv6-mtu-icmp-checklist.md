---
layout: post
title: IPv6のMTUとICMPv6の関係確認チェックリスト
description: IPv6でMTUを調整するとき、ICMPv6のPacket Too Bigがなぜ必要なのか、遮断すると何が起きるのか、最小MTU1280の意味、pingで境目を測る方法、許可するルール、元に戻す手順を整理します。
category: network
date: "2026-12-12 00:00:00 +0900"
image: /assets/img/post-1339.svg
translation_key: router-ipv6-mtu-icmp-checklist
sponsor_unit: flets728
affiliate: true
affiliate_link: "https://rpx.a8.net/xxxxxxxx"
affiliate_advertiser: GMOとくとくBB光アクセス
affiliate_variant: fg2
affiliate_label: とくとくBB光 mini 公式サイトで確認する
head_cta_text: 詳細・申し込みはこちら →
head_cta_variant: variant_a
---




IPv6では途中のルーターがパケットを分割しません。大きすぎるパケットを捨てたルーターは、ICMPv6の「Packet Too Big」（type 2）で送信元に知らせる決まりです。この通知が届かないと、送信元は同じ大きさで送り続け、通信が止まります。MTUとMSSの基本は[IPv6のMTU・MSS確認チェックリスト](/sns-affiliate-loop/2026/12/12/router-ipv6-mtu-checklist/)、止まる症状の切り分けは[IPv6でMTUブラックホールを疑うときの確認](/sns-affiliate-loop/2026/12/12/router-ipv6-mtu-blackhole-checklist/)、ICMPv6全体の許可範囲は[IPv6のICMPv6フィルタを変える前の確認チェックリスト](/sns-affiliate-loop/2026/12/12/router-ipv6-icmp-filter-checklist/)で整理しています。

## MTUとICMPv6の関係

MTUは1つのIPパケットの最大サイズで、IPv6ヘッダー40バイトを含みます。ルーターは分割しないため、経路上の最小MTU（経路MTU）より大きいパケットは通りません。経路MTUを調べるPMTUD（経路MTU探索）は、通せないルーターが返すPacket Too Bigに依存します。通知には「次はこの大きさまで小さくしてよい」というMTU値が入っており、送信元はそれに合わせて送る大きさを下げます。ICMPv6は診断用ではなく、MTUを決める仕組みです。

## 遮断すると起きること

Packet Too Bigを遮断すると、小さい通信は通るのに大きい通信だけが失敗します。pingは通り名前解決もできるのに、Webページが途中で止まる、TLS接続で固まる、SSHはログイン後に固まる、大きな添付ファイルだけ送れない、といった症状が重なります。ICMPv6のエラー通知はレート制限されることもあるため、失敗が断続的に見えることがあります。NATやステートフルなファイアウォールが、既存通信に関係するエラーを新規の内向き通信として落とす場合も同じです。

## 最小MTU 1280の意味

IPv6は、どのリンクも1280バイト以上のMTUを持つことを前提にしています。PMTUDが使えないときも、1280までは送れる必要があります。Packet Too Bigに入っているMTUが1280を下回る場合、IPv6の最小値より小さいので、これ以上小さくして解決する話にはなりません。pingのデータ量でいえば、1280 − 40 − 8 = 1232バイトが、IPv6ヘッダーとICMPv6ヘッダーを含めた最小パケットに対応します。

## pingで境目を測る

分割禁止のpingで、通る最大サイズを探します。Windowsは `ping -6 -f -l 1400 相手`、Linuxは `ping -6 -M do -s 1400 相手`、macOSは `ping6 -D -s 1400 相手` です。`-l` と `-s` はデータ部分なので、実際のパケットはデータ量＋40＋8です。MTU1500なら1452、PPPoEの1492なら1444、WireGuardの1420なら1372が上限の目安です。1200から増やして通らなくなる境目を記録し、`tracepath -6 相手` の表示と照合します。1280（データ1232）でも通らないなら、MTUではなくリンクやアドレス設定を先に疑います。

## 許可するルール

正確な方針はRFC 4890に沿って決めます。

| 種別 | 番号 | 扱い |
| --- | --- | --- |
| Packet Too Big | 2 | 落とさず双方向で通す。レート制限は可 |
| 近隣探索（ND） | 133〜136 | リンク内で通す |
| Echo Request / Reply | 128・129 | 診断に必要な範囲だけ。外から無制限には開けない |
| Destination Unreachable / Time Exceeded | 1・3 | 失敗の理由を伝えるため、関連する通信への応答を通す |

外向きの新規通信は遮断したまま、応答と関連エラーを通すのが基本です。

## 戻し方

変更前のMTU、MSSクランプ、ファイアウォールのルールを控えておきます。戻すときは元の値に戻して再起動し、小さい通信、大きい通信、名前解決、Web表示を確認します。遠隔作業では接続が切れる恐れがあるため、手元の入口や、再起動で元に戻る設定を用意してから変えます。直っても再発するなら、別の機器やトンネルのMTUが原因です。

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

- IPv6ではルーターが分割しないため、経路MTUはICMPv6のPacket Too Bigで送信元に伝わる。ICMPv6はMTU調整の本体の仕組み
- type 2 を遮断すると、小さい通信は通るのに大きい通信だけ止まる。NATやステートフルなファイアウォールでも同じ症状になる
- 最小MTUは1280（pingのデータで1232）。分割禁止pingで境目を測り、type 2 とNDを通し、変更は一度に一か所、元の値と戻し方を記録する

## 参考資料

- IETF「RFC 8200: Internet Protocol, Version 6 (IPv6) Specification」: [ページ](https://www.rfc-editor.org/rfc/rfc8200.txt) (確認日: 2026-12-13)
- IETF「RFC 8201: Path MTU Discovery for IP version 6」: [ページ](https://www.rfc-editor.org/rfc/rfc8201.txt) (確認日: 2026-12-13)
- IETF「RFC 4443: Internet Control Message Protocol (ICMPv6) for the Internet Protocol Version 6 (IPv6) Specification」: [ページ](https://www.rfc-editor.org/rfc/rfc4443.txt) (確認日: 2026-12-13)
- IETF「RFC 4890: Recommendations for Filtering ICMPv6 Messages in Firewalls」: [ページ](https://www.rfc-editor.org/rfc/rfc4890.txt) (確認日: 2026-12-13)
- IETF「RFC 8899: Packetization Layer Path MTU Discovery for Datagram Transports」: [ページ](https://www.rfc-editor.org/rfc/rfc8899.txt) (確認日: 2026-12-13)
