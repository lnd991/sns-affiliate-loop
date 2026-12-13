---
layout: post
title: MLDv2のSSMでマルチキャストアドレスのスコープを確認するチェックリスト
description: "SSMのグループアドレスに含まれるスコープ（ff3x::/32のx）の意味、インターフェースや送信元アドレスとの一致、スコープIDとの混同、MLDv2の参加確認と設定を戻す手順を整理します。"
category: network
date: "2026-12-12 00:00:00 +0900"
image: /assets/img/post-50138-router-ipv6-mld-ssm-scope-checklist.svg
translation_key: router-ipv6-mld-ssm-scope-checklist
sponsor_unit: flets728
affiliate: true
affiliate_link: "https://rpx.a8.net/xxxxxxxx"
affiliate_advertiser: GMOとくとくBB光アクセス
affiliate_variant: fg2
affiliate_label: とくとくBB光 mini 公式サイトで確認する
head_cta_text: 料金プランを比較する →
head_cta_variant: variant_c
---




SSMで映像が別セグメントに届かない、あるいは逆に想定より広い範囲に流れているとき、原因がグループアドレスの「スコープ」にあることがあります。スコープはアドレスの1桁に過ぎませんが、ルーターはその境界を越えて転送しません。SSMの基本は[MLDv2のSSMを確認するチェックリスト](/sns-affiliate-loop/2026/12/12/router-ipv6-mld-ssm-checklist/)、転送経路は[IPv6マルチキャストルーティングの確認](/sns-affiliate-loop/2026/12/12/router-ipv6-multicast-routing-checklist/)、MLD全体は[IPv6のMLDを確認するチェックリスト](/sns-affiliate-loop/2026/12/12/router-ipv6-mld-checklist/)と合わせて読むとつながります。

## スコープとは

IPv6マルチキャストアドレスはff00::/8で、2オクテット目が「4ビットのフラグ＋4ビットのスコープ」です。つまりffの次の16進1桁がスコープで、ff32::なら「2」、ff3e::なら「e」です。ルーターはこの値が示す範囲の外へパケットを転送しません。

| 値 | 名前 | 届く範囲の目安 |
| --- | --- | --- |
| 1 | interface-local | 同一ノードの1インターフェース内 |
| 2 | link-local | 同一リンク（ルーターを越えない） |
| 3 | realm-local | 管理者が定めるレルム |
| 4 | admin-local | 管理者が定める範囲 |
| 5 | site-local | サイト内 |
| 8 | organization-local | 組織内 |
| e | global | 全体（ポリシー次第） |

0とfは予約です。MLDの制御通信もスコープの例で、クエリの宛先ff02::1（全ノード）とMLDv2レポートの宛先ff02::16（全MLDv2ルーター）はいずれもリンクローカルです。SSMの参加レポートそのものはリンク内で完結し、データの転送だけがグループのスコープに従います。

## ff3x::/32と他のスコープ

SSM用のアドレス範囲はff3x::/32で、xにスコープが入ります（RFC 4607）。リンクローカルならff32::/32、サイトローカルならff35::/32、グローバルならff3e::/32です。同じグループIDでもスコープを変えると届く範囲が変わるため、「ff32::1234で社内配信」のような使い方は、同じリンク内だけが前提になります。

SSMアドレスは現在すべてff3x::/96に入り、先頭96ビットは固定で、意味を持つのは下位32ビットです。下位32ビットは0x4000:0001〜0x7fff:ffffがIANA割り当て、0x8000:0000〜0xffff:ffffがホストの動的割り当て、0x0000:0000〜0x3fff:ffffは無効なSSMアドレスとされます。スコープだけでなく、この範囲にも入っているかを確認してください。なおff02::16は2桁目が「0」なのでSSM範囲ではなく、あくまで制御用の既知グループです。

## インターフェースとスコープの一致

SSMの参加はインターフェース単位です（RFC 4607のSubscribeはinterfaces指定を持ちます）。ホストに複数のNICがあると、同じグループでも参加しているNICと送受信するNICがずれることがあります。

- リンクローカル（ff32::）: 送信元と同じリンクに受信者がいる必要がある
- サイトローカル（ff35::）: サイト境界を越えない
- グローバル（ff3e::）: 経路とPIM-SSMの転送状態があれば越えられる

もう一つの落とし穴は送信元アドレスのスコープです。IPv6ではパケットの到達範囲は送信元と宛先の両方のスコープに制限されます（RFC 4007）。送信元がfe80::のリンクローカルのまま、宛先がff3e::のグローバルだと、グループだけ見て「グローバルのはず」と判断すると誤ります。

## スコープIDとの違い

スコープID（sin6_scope_idやゾーンID）は、リンクローカルアドレスがどのインターフェースを指すかを示す「インターフェース番号」で、スコープの4ビット値ではありません。`ff32::1234%12`の12はゾーン（インターフェース）番号で、「2」のスコープ値とは無関係です。`netsh interface ipv6 show joins`のInterface列や、Linuxの`ip -6 maddr show`のデバイス名がこれにあたります。スコープを2にしたいからscope_idを2にする、という設定の仕方は間違いです。

## 確認方法

1. アドレスの2桁目の16進1桁を読み、意図したスコープ（2/5/eなど）と一致するか確認する
2. 先頭12ビットがff3で、下位32ビットが有効なSSM範囲に入っているか確認する
3. 端末で`ip -6 maddr show`（Linux）や`netsh interface ipv6 show joins`（Windows）を実行し、期待するNICの下にグループが出ているか見る
4. Wiresharkで`icmpv6.type == 143`（MLDv2レポート）を追い、Multicast Address Recordのグループアドレスと送信元を読む
5. ルーターで`show ipv6 mld groups`、`show ipv6 mroute`、`show ipv6 pim`に相当するコマンドを実行し、（S,G）と入力インターフェースを確認する（機種によって異なる）
6. 別セグメントの端末から再生し、ff32::なら届かないのが正常、ff3e::なら届くべき、と期待値を分けて判断する
7. 送信元のアドレスを`ip -6 addr show`などで確認し、リンクローカルしかないのにグローバルグループを使っていないか見る

## 戻し方

変更前に、アプリのグループアドレス、参加インターフェース、ルーターのMLDバージョン、PIM-SSM範囲、スコープ境界のフィルター設定を記録します。戻すときは一度に一つだけ戻し、アプリを再起動して参加を取り直します。旧アドレスの参加が消え、新アドレスで参加し直したことを端末側で確認し、ルーターの（S,G）エントリが消える（またはクリアする）のを待ってから再生を再確認します。スコープ境界のフィルターを一時的に入れた場合は、必ず元の設定に戻し、境界の内外で届き方が戻ったことを確認します。テスト用にグローバルスコープのグループを残すと、意図しない範囲へ流れ続けるので注意してください。

## まとめ

- スコープはff00::/8の2オクテット目、ffの次の1桁。ルーターはその境界を越えない
- SSMはff3x::/32で、xがスコープ。有効なSSMアドレスは下位32ビットの範囲も確認する
- スコープIDはインターフェース番号であって、スコープ値ではない
- 送信元アドレスのスコープも到達範囲を狭める
- 変更前の値を記録し、一つずつ戻して参加と再生を再確認する

## 参考資料

- IETF「RFC 4607: Source-Specific Multicast for IP」: [ページ](https://datatracker.ietf.org/doc/rfc4607/) (確認日: 2026-12-13)
- IETF「RFC 3810: Multicast Listener Discovery Version 2 (MLDv2) for IPv6」: [ページ](https://datatracker.ietf.org/doc/rfc3810/) (確認日: 2026-12-13)
- IETF「RFC 4007: IPv6 Scoped Address Architecture」: [ページ](https://datatracker.ietf.org/doc/rfc4007/) (確認日: 2026-12-13)
- IANA「IPv6 Multicast Address Space Registry」: [ページ](https://www.iana.org/assignments/ipv6-multicast-addresses) (確認日: 2026-12-13)
