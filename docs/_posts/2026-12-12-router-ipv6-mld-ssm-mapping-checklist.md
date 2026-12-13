---
layout: post
title: MLDv2のSSMとマルチキャストアドレスの対応を確認するチェックリスト
description: "SSMで使うIPv6マルチキャストアドレスの範囲（ff3x::/32）とff3x::/96内の割り当て区分、送信元SとグループGの対応、MLDv2レポートの送信元指定の読み取り、確認手順、設定を戻すときの注意点を整理します。"
category: network
date: "2026-12-12 00:00:00 +0900"
image: /assets/img/post-50004.svg
translation_key: router-ipv6-mld-ssm-mapping-checklist
sponsor_unit: flets728
affiliate: true
affiliate_link: "https://rpx.a8.net/xxxxxxxx"
affiliate_advertiser: GMOとくとくBB光アクセス
affiliate_variant: fg2
affiliate_label: とくとくBB光 mini 公式サイトで確認する
head_cta_text: 料金プランを比較する →
head_cta_variant: variant_c
---




SSM（Source-Specific Multicast）は、マルチキャストグループGだけでなく、送信元Sとの組（S,G）をチャネルとして受信する方式です。IPv6ではMLDv2が送信元リストを運びますが、実際に詰まるのは「アドレスがSSM用になっているか」「SとGの対応が意図どおりか」の確認です。SSMの基本用語は[MLDv2のSSMを確認するチェックリスト](/sns-affiliate-loop/2026/12/12/router-ipv6-mld-ssm-checklist/)、MLD全般は[IPv6のMLDを確認するチェックリスト](/sns-affiliate-loop/2026/12/12/router-ipv6-mld-checklist/)、ルーター間の転送は[IPv6マルチキャストルーティングの確認](/sns-affiliate-loop/2026/12/12/router-ipv6-multicast-routing-checklist/)と合わせて読むとつながります。

## SSMのアドレス範囲と構造

IPv6でSSM用に予約されているのは `ff3x::/32` です（RFC 4607）。`x` はリテラルの文字ではなくスコープ識別子を表す記号で、リンクローカルは `ff32::/32`、サイトローカルは `ff35::/32`、グローバルは `ff3e::/32` になります。スコープが小さいとルーターを越えられないため、別セグメントへ届けたいのに `ff32::` を使っていないかを確認します。

IPv6マルチキャストアドレスは、`FF`（8ビット）＋フラグ4ビット＋スコープ4ビット＋予約8ビット＋プレフィックス長8ビット＋ネットワークプレフィックス64ビット＋グループID32ビットで構成されます。SSMアドレスはフラグが `0011`（P=1、T=1）、プレフィックス長0、ネットワークプレフィックス0でなければならず、実質的に `ff3x::/96` のグループIDで識別されます。ただし機器は互換性のため `ff3x::/32` 全体をSSMとして扱います。

`ff3x::/96` の中はさらに分かれています。

| 範囲 | 扱い |
| --- | --- |
| `ff3x::0000:0000` 〜 `ff3x::3fff:ffff` | 不正なSSMアドレス（P/Tが合わない）。破棄されてもよい |
| `ff3x::4000:0000` | 予約（無効値を表す用途） |
| `ff3x::4000:0001` 〜 `ff3x::7fff:ffff` | IANAが用途を割り当てる範囲 |
| `ff3x::8000:0000` 〜 `ff3x::ffff:ffff` | ホストが動的に割り当てられる範囲 |

ホストがアドレスを動的に決める場合、下位31ビットをランダム化することが推奨されています。同じグループアドレスを複数のアプリが使い回すと、受信側で取り違えが起きやすくなります。

## （S,G）の対応

SSMのチャネルは、ユニキャストの送信元アドレスSとSSMグループGの組で識別されます。同じGでもSが違えば別のチャネルです。確認では次の点を分けて見ます。

- Gが `ff3x::/32` に入り、スコープが届けたい範囲に合っているか
- Sがユニキャストアドレスで、ルーターから見て経路（RPF）が正しいか
- アプリが指定しているSが、実際にパケットを送っている送信元アドレスと一致しているか
- 端末に複数のIPv6アドレスがある場合、送信元選択の結果と参加時のSがずれていないか

リンク層のマルチキャストMACアドレスは宛先IPアドレスから決まり、Sは使われません。そのため同じGを受信する別ホストにもフレームは届き、IP層でSを見て捨てる仕組みになっています（RFC 4607）。「スイッチには届いているのにアプリで受信できない」ときは、このIP層のフィルタとSの一致を疑います。

## 送信元指定の扱い

MLDv2のレポートは、グループごとの「Multicast Address Record」に種別と送信元リストを持ちます。

| 種別 | 名前 | 意味 |
| --- | --- | --- |
| 1 | MODE_IS_INCLUDE | リストの送信元だけを受信 |
| 2 | MODE_IS_EXCLUDE | リストの送信元を除いて受信 |
| 3 | CHANGE_TO_INCLUDE | INCLUDEモードへ変更 |
| 4 | CHANGE_TO_EXCLUDE | EXCLUDEモードへ変更 |
| 5 | ALLOW_NEW_SOURCES | リストの送信元を追加許可 |
| 6 | BLOCK_OLD_SOURCES | リストの送信元を遮断 |

SSMのアプリは通常、対象Sだけを入れたINCLUDEで参加します。INCLUDEの空リストは「受信しない」（離脱）、EXCLUDEの空リストは「すべて受信」を意味するため、空リストの扱いを取り違えないようにします。また、SSM範囲への送信元指定でない参加（`(*,G)`）はルーターが転送状態を作らず、MLDv1のレポートもSSM範囲では無視されます（RFC 4607）。アプリが `MCAST_JOIN_SOURCE_GROUP`（RFC 3678）相当のAPIで参加しているかも確認します。

## 確認方法

変更前に、対象インターフェース、G、S、スコープ、MLDのバージョン、ルーターのSSM範囲設定を記録します。そのうえで次の順に確認します。

1. 端末で参加グループを見る（Windowsは `netsh interface ipv6 show joins`、Linuxは `ip -6 maddr show`）。ここではグループしか分からないため、送信元は次の手順で補う
2. Wiresharkで `icmpv6.type == 143` を追い、Multicast Address Recordの種別、Number of Sources、送信元アドレスを読む
3. `icmpv6.type == 130` のクエリに送信元が並ぶ場合は、Number of Sourcesも確認する
4. ルーターで `show ipv6 mld groups detail`、`show ipv6 mroute`、`show ipv6 pim`、SSM範囲の設定に相当するコマンドを見て、（S,G）のエントリと `(*,G)` が作られていないことを確認する（機種によって異なる）
5. Linuxなら `ip -6 mroute show` と `ip -6 route get <S>` で、マルチキャスト経路とSへのRPF経路を確認する
6. 実際に映像や配信を再生し、参加表示と再生の両方で確かめる

「pingは通るのに再生できない」場合は、Gのスコープ、Sの一致、RPF、SSM範囲の設定をこの順で切り分けます。

## 戻し方

問題が出たら、変更は一度に一つだけ戻し、日時と設定値をメモします。MLDのバージョンを固定していた場合は記録した値に戻し、PIMのモードやSSM範囲、アプリの参加先（S,G）も元に戻して保存します。機器を再起動し、端末を再接続した後、IPv6アドレスの取得、参加グループ、再生を再確認します。設定のエクスポートができる機種では、変更前に取得しておくと切り分けが楽になります。

## まとめ

- SSMのIPv6アドレス範囲は `ff3x::/32` で、`x` はスコープ。割り当ては `ff3x::/96` 内で行う
- `ff3x::/96` には不正・予約・IANA・動的割り当ての区分があり、Gがどれに入るかを確認する
- チャネルは（S,G）で識別され、同じGでもSが違えば別。アプリが指定するSと実際の送信元を一致させる
- MLDv2レポートは種別と送信元リストで状態を表し、空のINCLUDEとEXCLUDEは意味が逆
- 確認はGの範囲とスコープ、Sの一致、RPF、ルーターの（S,G）エントリの順に行い、変更は記録して一つずつ戻す

## 参考資料

- IETF「RFC 4607: Source-Specific Multicast for IP」: [ページ](https://datatracker.ietf.org/doc/rfc4607/) (確認日: 2026-12-13)
- IETF「RFC 3810: Multicast Listener Discovery Version 2 (MLDv2) for IPv6」: [ページ](https://datatracker.ietf.org/doc/rfc3810/) (確認日: 2026-12-13)
- IETF「RFC 3678: Socket Interface Extensions for Multicast Source Filters」: [ページ](https://datatracker.ietf.org/doc/rfc3678/) (確認日: 2026-12-13)
- IETF「RFC 3306: Unicast-Prefix-based IPv6 Multicast Addresses」: [ページ](https://datatracker.ietf.org/doc/rfc3306/) (確認日: 2026-12-13)
- IETF「RFC 3307: Allocation Guidelines for IPv6 Multicast Addresses」: [ページ](https://datatracker.ietf.org/doc/rfc3307/) (確認日: 2026-12-13)
- IETF「RFC 4007: IPv6 Scoped Address Architecture」: [ページ](https://datatracker.ietf.org/doc/rfc4007/) (確認日: 2026-12-13)
