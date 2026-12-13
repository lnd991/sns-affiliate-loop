---
layout: post
title: MLDv2のSSMでEXCLUDEモードが無視される理由と確認チェックリスト
description: "SSM受信で使うINCLUDEとEXCLUDEの違い、SSM範囲（ff3x::/32）でEXCLUDEが無視される理由とRFC上の扱い、INCLUDEへの切り替え方、Wiresharkや端末・ルーターでの確認手順、設定を戻すときの注意点を整理します。"
category: network
date: "2026-12-12 00:00:00 +0900"
image: /assets/img/post-50029-router-ipv6-mld-ssm-exclude-checklist.svg
translation_key: router-ipv6-mld-ssm-exclude-checklist
sponsor_unit: flets728
affiliate: true
affiliate_link: "https://rpx.a8.net/xxxxxxxx"
affiliate_advertiser: GMOとくとくBB光アクセス
affiliate_variant: fg2
affiliate_label: とくとくBB光 mini 公式サイトで確認する
head_cta_text: 詳細・申し込みはこちら →
head_cta_variant: variant_a
---




SSMで映像を再生しているのにパケットが届かないとき、端末が送っているMLDv2レポートがEXCLUDEモードになっていることがあります。EXCLUDEはASM向けの「除外」の意味を持ち、SSM範囲ではルーターに無視されます。ここでは、[MLDv2のSSMを確認するチェックリスト](/sns-affiliate-loop/2026/12/12/router-ipv6-mld-ssm-checklist/)、[(S,G)チャンネルの管理](/sns-affiliate-loop/2026/12/12/router-ipv6-mld-ssm-channel-checklist/)、[IPv6マルチキャストルーティングの確認](/sns-affiliate-loop/2026/12/12/router-ipv6-multicast-routing-checklist/)と合わせて、EXCLUDEに絞って整理します。

## EXCLUDEモードとは

MLDv2のホストは、インターフェースとグループごとにフィルタモードと送信元リストを持ちます。

- **INCLUDE**: リストの送信元だけを受信する。空のリストは「受信しない」（離脱）
- **EXCLUDE**: リストの送信元を除いて、すべての送信元を受信する。空のリストは「すべて受信」

EXCLUDEは「除外」の表現なので、送信元を指定しない通常の参加 `join(G)` はEXCLUDE（空）になります。APIで `IPv6MulticastListen(G, EXCLUDE(S))` のように明示的に作ることもあります。SSMのアプリはふつう `INCLUDE(S)` で参加します。

## SSM範囲でEXCLUDEが無視される理由

SSMは送信元SとグループGの組で受信する方式で、IPv6ではff3x::/32がSSM用の範囲です（RFC 4604）。EXCLUDEは「特定の送信元以外すべて」というASM的な意味を持つため、SSMの考え方と合いません。

RFC 4604の3.1節では、SSM対応ルーターはSSM宛先に対する `MODE_IS_EXCLUDE`（種別2）と `CHANGE_TO_EXCLUDE_MODE`（種別4）を無視すべき（SHOULD）とされています。エラーをログに残してもよい（MAY）とされ、同じレポートに含まれる他のレコードは必ず処理する（MUST）ことも定められています。2.2.2節では、SSM対応ホストもこれらのレコードを送るべきでない（SHOULD NOT）とされています。

無視された結果、そのグループの転送状態は作られないか、既存のINCLUDE状態は変わりません。そのため「端末は参加しているのに映像が来ない」という状態になります。

| 種別 | レコード | SSM範囲での扱い |
| --- | --- | --- |
| 1 | MODE_IS_INCLUDE | 処理される |
| 2 | MODE_IS_EXCLUDE | 無視される（ログに残ることがある） |
| 3 | CHANGE_TO_INCLUDE_MODE | 処理される |
| 4 | CHANGE_TO_EXCLUDE_MODE | 無視される |
| 5 | ALLOW_NEW_SOURCES | 処理される |
| 6 | BLOCK_OLD_SOURCES | 処理される |

## INCLUDEとの切り替え

- アプリが送信元指定APIを使っているか確認する（`IPV6_JOIN_SOURCE_GROUP`、`MCAST_JOIN_SOURCE_GROUP`、`IPv6MulticastListen(G, INCLUDE(S))` など）
- 同じ端末の同じGに、送信元を指定しない参加が残っていないか見る。OSはソケットごとの状態をまとめるため、INCLUDE(S)とEXCLUDE（空）が併存すると、まとめた結果はEXCLUDEになり、除外リストからSが外れます。アプリを一つ閉じても、別のアプリやタブが同じGを持てばEXCLUDEのままです
- 通常の切り替えは `BLOCK(S1)` と `ALLOW(S2)` の組み合わせ、または `CHANGE_TO_INCLUDE(S2)` で行う
- ホストとルーターのSSM範囲の設定が一致しているか確認する。ずれているとMLDv1のクエリを受けて互換モードに落ち、送信元指定のレポートが止まることがある（RFC 4604の2.2.3節）

## 確認方法

変更前に、対象インターフェース、S、G、使っているアプリ、MLDのバージョン、SSM範囲、PIMのモードを記録します。

1. Wiresharkで `icmpv6.type == 143`（レポート）を追い、Multicast Address Recordの種別と送信元リストを読む
2. `icmpv6.type == 130`（クエリ）で、MLDv2のクエリか（MLDv1ではないか）、Number of Sources、Sフラグを確認する
3. 端末ではWindowsの `netsh interface ipv6 show joins`、Linuxの `ip -6 maddr show` で参加グループを見る。送信元フィルタの詳細はWiresharkや `/proc/net/igmp6` で補う
4. ルーターでは `show ipv6 mld groups detail`、`show ipv6 mroute`、`show ipv6 pim` に相当するコマンドで（S,G）とグループのモードを見る（機種によって異なる）
5. 最後に実際に映像を再生し、受信とレポートの両方で確認する

| 症状 | 見る場所 | よくある原因 |
| --- | --- | --- |
| 参加表示はあるのに映像が来ない | レポート種別 | EXCLUDEになっている。SSM範囲の不一致 |
| MODE_IS_EXCLUDEが繰り返される | アプリ、ソケット | 送信元なしの参加が残っている |
| MLDv1のDone（種別132）が出る | クエリのバージョン | ルーターがMLDv1、または範囲の不一致 |
| ルーターに（S,G）がない | mld groups、mroute | EXCLUDEを無視した。RPFの失敗 |

## 戻し方

変更前の設定値を控え、変更は一度に一つだけ戻します。まず同じグループへ参加しているアプリ、バックグラウンドのタブ、確認用スクリプトをすべて終了し、Wiresharkで状態がINCLUDE(S)に戻ったことを確認します。SSM範囲を変更していた場合は、`CHANGE_TO_INCLUDE` が送られることがあります。

そのうえで、MLDのバージョン、SSM範囲、PIMのモードを記録した値に戻して保存し、必要なら機器を再起動します。端末を再接続した後、IPv6アドレスの取得、参加グループ、映像の再生を再確認し、レポートを再取得して種別と送信元が意図どおりかを見ます。

## まとめ

- EXCLUDEは「リスト以外のすべて」で、空のリストは全送信元受信を意味する
- SSM範囲（ff3x::/32）では、RFC 4604によりルーターは種別2と4を無視し、ホストも送るべきでない
- 無視されても、同じレポート内の他のレコードは処理される
- 切り替えはINCLUDE(S)へ行い、送信元なしの参加や別アプリが残っていないか確認する
- 戻すときはアプリを止めてから設定を戻し、レポートを再取得して確かめる

## 参考資料

- IETF「RFC 4604: Using IGMPv3 and MLDv2 for Source-Specific Multicast」: [ページ](https://datatracker.ietf.org/doc/rfc4604/) (確認日: 2026-12-13)
- IETF「RFC 3810: Multicast Listener Discovery Version 2 (MLDv2) for IPv6」: [ページ](https://datatracker.ietf.org/doc/rfc3810/) (確認日: 2026-12-13)
- IETF「RFC 4607: Source-Specific Multicast for IP」: [ページ](https://datatracker.ietf.org/doc/rfc4607/) (確認日: 2026-12-13)
- IETF「RFC 3678: Socket Interface Extensions for Multicast Source Filters」: [ページ](https://datatracker.ietf.org/doc/rfc3678/) (確認日: 2026-12-13)
