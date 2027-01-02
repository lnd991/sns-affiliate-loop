---
layout: post
title: "IPv6ファイアウォールのゾーン設定を変える前の確認チェックリスト"
description: "IPv6のファイアウォールでゾーンを分け、LAN・WAN・Guestを割り当てる前に、ゾーンの考え方、既定ポリシー、許可ルールの絞り方、変更後の確認方法と戻し方を整理します。"
category: network
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-1188.svg
translation_key: router-ipv6-firewall-zone-checklist
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2FWi-Fi%20%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC%2F&ut=eyJwYWdlIjoidXJsIiwidHlwZSI6InRleHQiLCJjb2wiOjF9"
affiliate_advertiser: "楽天市場"
published: false
---

IPv6ではNATによる住所変換が減り、PCやスマートフォンなどの機器がそれぞれグローバルアドレスを持つことがあります。住所が機器に直接届くぶん、どのネットワークからどこへ通信を通すかを決めるファイアウォールの役割が大きくなります。ゾーンは、インターフェースを「同じ扱いをするまとまり」に分けたもので、ゾーンとゾーンの間を通信が通れるかどうかをルールで決めます。IPv6側の入口の考え方は[ルーターのIPv6ファイアウォール設定を変える前の確認](/sns-affiliate-loop/2026/12/12/router-ipv6-firewall-checklist/)、ルールの読み方は[ルーターのファイアウォール設定を変える前の確認チェックリスト](/sns-affiliate-loop/2026/12/12/router-firewall-rules-checklist/)、宅内全体の安全設定は[自宅ネットワークの安全設定を導入前に確認するチェックリスト](/sns-affiliate-loop/2026/12/12/home-network-security-checklist/)もあわせて参考にしてください。

典型的なゾーンは、インターネット側のWAN、仕事用や自宅の端末がつながるLAN、来客用のGuestです。向きごとに方針を決めるのが基本で、WANからLANへの新規通信は拒否、LANからWANは許可、GuestからLANは拒否、という組み合わせがよく使われます。ゾーン名や並び順、ルールの書き方は機種によって異なるため、以下は一般的な手順として、実際の画面の表示に合わせて読み替えてください。

## 導入前の確認項目

設定に手を付ける前に、次の項目を順に確認します。

| 確認項目 | 確認すること |
| --- | --- |
| ゾーンの割り当て | 各インターフェースがどのゾーンに入っているか。Wi-FiのSSIDやLANポート、ゲスト用ネットワークが意図したゾーンか |
| 既定ポリシー | ゾーン間の初期動作が拒否か許可か。WAN→LANとGuest→LANが拒否になっているか |
| 許可ルールの最小化 | 許可するサービス、送信元、宛先、ポートを特定できるか。全許可や全端末への開放になっていないか |
| ICMPv6の扱い | 近隣探索や経路MTUの調整に必要なICMPv6を丸ごと止めていないか |
| 現在の設定の記録 | ゾーン、ルール、既定ポリシーを書き出し機能やスクリーンショットで残したか |
| 戻し方 | 設定のバックアップがあるか、初期化の手順と変更前の値に戻す順番を決めているか |

許可ルールは、目的が説明できるものだけに絞ります。「必要になったら全許可」ではなく、使う端末とサービスを書き出し、一時的に開く場合も期限と閉じる手順を決めておくと、あとで不要な穴が残りません。

## 設定変更後の確認

変更したら、まず管理画面でゾーンの割り当てと既定ポリシーを読み直し、WAN→LANやGuest→LANが拒否のままか、許可ルールが意図した1台・1ポートだけに絞られているかを確かめます。次にLAN内の端末から通常のWeb閲覧や会議アプリを使い、問題なく通信できるかを見ます。Guest用のSSIDにつないだ端末から、LAN内のNASやプリンター、ルーターの管理画面に到達できないことも確認してください。外からの到達を試すときは、スマートフォンの回線など別の経路から行います。つながらない場合は、ファイアウォールのログで拒否の記録を見て、ゾーンの取り違えか、許可漏れか、ICMPv6の制限かを切り分けます。切り分けが終わったら一時的に開いたルールを閉じ、設定を元に戻すときはバックアップを復元するか、控えた値を逆の順番で戻し、再起動後に再度通信を確認します。

## まとめ

- 変更前に、ゾーンの割り当て、既定ポリシー、許可ルールの範囲、ICMPv6の扱い、設定の記録、戻し方を確認する
- 変更後は、LANからの通常通信、GuestからLANへの遮断、外からの到達を順に確かめる
- つながらないときはログで原因を切り分け、一時的な許可を閉じてから、控えた値に戻して再確認する

## 参考資料

- IETF「RFC 4890: Recommendations for Filtering ICMPv6 Messages in Firewalls」: [ページ](https://www.rfc-editor.org/rfc/rfc4890.txt) (確認日: 2026-12-13)
- IETF「RFC 8200: Internet Protocol, Version 6 (IPv6) Specification」: [ページ](https://www.rfc-editor.org/rfc/rfc8200.txt) (確認日: 2026-12-13)
- NIST「SP 800-41 Rev. 1: Guidelines on Firewalls and Firewall Policy」: [ページ](https://csrc.nist.gov/publications/detail/sp/800-41/rev-1/final) (確認日: 2026-12-13)
