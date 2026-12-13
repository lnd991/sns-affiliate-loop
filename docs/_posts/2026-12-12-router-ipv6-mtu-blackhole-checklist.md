---
layout: post
title: IPv6でMTUブラックホールを疑うときの確認
description: 小さい通信は通るのに大きい通信だけ止まるIPv6のMTUブラックホールについて、症状の見分け方、PMTUDとICMPv6が遮断される場合、pingで境目を測る方法、MSSクランプとの違い、ファイアウォールの許可、元に戻す手順を整理します。
category: network
date: "2026-12-12 00:00:00 +0900"
image: /assets/img/post-1263.svg
translation_key: router-ipv6-mtu-blackhole-checklist
sponsor_unit: flets728
affiliate: true
affiliate_link: "https://rpx.a8.net/xxxxxxxx"
affiliate_advertiser: GMOとくとくBB光アクセス
affiliate_variant: fg2
affiliate_label: とくとくBB光 mini 公式サイトで確認する
head_cta_text: 料金プランを比較する →
head_cta_variant: variant_c
---




IPv6では途中のルーターがパケットを分割せず、大きすぎるパケットは黙って捨てられます。捨てたことを知らせるICMPv6の「Packet Too Big」が届かないと、送信元は同じ大きさで送り続け、通信が止まります。これがMTUブラックホールです。MTUとMSSの基本は[IPv6のMTU・MSS確認チェックリスト](/sns-affiliate-loop/2026/12/12/router-ipv6-mtu-checklist/)、トンネル内の不調は[WireGuardの経路上のMTU探索を確認するチェックリスト](/sns-affiliate-loop/2026/12/12/router-ipv6-wireguard-mtu-discovery-checklist/)、ICMPv6の許可範囲は[IPv6のICMPv6フィルタを変える前の確認チェックリスト](/sns-affiliate-loop/2026/12/12/router-ipv6-icmp-filter-checklist/)で整理しています。

## 確認項目

| 確認項目 | 確認すること |
| --- | --- |
| 症状 | 小さい通信は通り、大きい通信だけ止まるか。Webの読み込み途中停止、TLSで固まる、SSHがログイン後に固まるなどが重なるか |
| 経路MTU | 分割禁止pingで通る最大サイズを測り、データ量に40＋8バイトを足した値が経路MTUと一致するか |
| Packet Too Big | ICMPv6 type 2 がファイアウォールや端末で遮断されていないか |
| MSSクランプ | クランプで症状が消えた場合も、経路MTUとICMPv6の問題が残っていないか |
| ファイアウォール | 近隣探索（133〜136）とtype 2、Echo（128・129）の扱いがRFC 4890と整合するか |
| 戻し方 | 変更前のMTU・MSS・ファイアウォール設定を控え、戻した後に小さい通信と大きい通信の両方を確認できるか |

## 症状の見分け方

ブラックホールは「小さい通信は通り、大きい通信だけが失敗する」形で現れます。pingが通りDNSも引けるのに、Webページの読み込みが途中で止まる、TLS接続で固まる、SSHはログイン後に固まる、大きなファイルやメール添付だけ失敗する、といった症状が重なります。サイトが「開きかけて止まる」ように見えるのが特徴です。VPNやトンネル利用時だけ起きるなら、カプセル化で経路のMTUが小さくなっている可能性があります。

## PMTUDとICMPv6が遮断される場合

PMTUD（経路MTU探索）は、通せないルーターが返すPacket Too Big（type 2）に頼る仕組みです。この通知がファイアウォールで遮断されると、送信元は経路の小ささを知る手段を失います。ありがちなのは、ICMPv6を丸ごと遮断する設定や、外から内向きを一律に落とすルールです。IPv6の最小MTUは1280なので、Packet Too Bigは1280より大きくても通す必要があります。届かないのか、出ていないのかは見分けにくいため、まず遮断の有無を確認します。

## pingで境目を測る

分割禁止のpingで、通る最大サイズを探します。Windowsは `ping -6 -l 1400 -f 相手`、Linuxは `ping -6 -M do -s 1400 相手`、macOSは `ping6 -D -s 1400 相手` です。`-l` や `-s` はデータ部分なので、実際のパケットはデータ量に40（IPv6ヘッダー）と8（ICMPv6）を足した値です。MTU1500なら上限は1452、PPPoEの1492なら1444です。1200から20〜50ずつ増やし、通らなくなる境目を記録します。1452が通り1453が通らなければ経路は1500、1444で止まれば1492以下です。`tracepath -6 相手` でも最小MTUを確認できます。

## MSSクランプとの違い

MSSクランプはTCPのSYNにあるMSSを書き換え、TCPのセグメントを小さくする仕組みです。TCPには効きますが、UDPを使うQUIC（HTTP/3）やICMPv6の通知には効きません。クランプで症状が消えても、それは隠れただけで、経路MTUやICMPv6の問題は残っています。応急処置としても、原因の確認は省きません。

## ファイアウォールで許可するもの

正確な方針はRFC 4890に沿って決めます。最低限、近隣探索（type 133〜136）とPacket Too Big（type 2）を双方向で通します。Echo（128・129）はRFC 4890で「落とすべきでない通信」に分類されるため、診断に必要な範囲で通し、常時開けたくない場合はレート制限などで抑えます。ルーターと端末の両方を見て、外向きの新規通信は遮断したまま応答を通す基本を崩さないようにします。

## 戻し方

変更前のMTU、MSSクランプのルール、ファイアウォールの設定を控えておきます。戻すときは元の値に戻して再起動し、小さい通信と大きい通信、名前解決、Web表示を確認します。トンネルなら内側のMTUを控えた値（例: WireGuardは1420）に戻します。遠隔作業では接続が切れる恐れがあるので、手元の入口や、再起動で元に戻る設定を用意してから変えます。直ったように見えても再発するなら、別の機器や回線のMTUが原因として残っています。

## まとめ

- 小さい通信は通り大きい通信だけ止まるなら、ICMPv6のPacket Too Bigが届いていないMTUブラックホールを疑う
- 分割禁止のpingで境目を測り、データ量に40＋8バイトを足してMTUと比べる
- MSSクランプはTCPだけに効く。変更は一度に一か所、元の値と戻し方を記録し、戻した後は両方の通信で確認する

## 参考資料

- IETF「RFC 8200: Internet Protocol, Version 6 (IPv6) Specification」: [ページ](https://www.rfc-editor.org/rfc/rfc8200.txt) (確認日: 2026-12-13)
- IETF「RFC 8201: Path MTU Discovery for IP version 6」: [ページ](https://www.rfc-editor.org/rfc/rfc8201.txt) (確認日: 2026-12-13)
- IETF「RFC 8899: Packetization Layer Path MTU Discovery for Datagram Transports」: [ページ](https://www.rfc-editor.org/rfc/rfc8899.txt) (確認日: 2026-12-13)
- IETF「RFC 4890: Recommendations for Filtering ICMPv6 Messages in Firewalls」: [ページ](https://www.rfc-editor.org/rfc/rfc4890.txt) (確認日: 2026-12-13)
