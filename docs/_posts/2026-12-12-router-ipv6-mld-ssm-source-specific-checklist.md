---
layout: post
title: MLDv2の送信元固有クエリとSSMの応答条件を確認するチェックリスト
description: 送信元固有クエリ（Multicast Address and Source Specific Query）が送られる場面、一般クエリとの違い、SSMのホストがINCLUDE/EXCLUDEで応答する条件、Wiresharkと端末・ルーターでの確認手順、設定を戻すときの注意点を整理します。
category: network
date: "2026-12-12 00:00:00 +0900"
image: /assets/img/post-50073-router-ipv6-mld-ssm-source-specific-checklist.svg
translation_key: router-ipv6-mld-ssm-source-specific-checklist
sponsor_unit: flets728
affiliate: true
affiliate_link: "https://rpx.a8.net/xxxxxxxx"
affiliate_advertiser: GMOとくとくBB光アクセス
affiliate_variant: fg2
affiliate_label: とくとくBB光 mini 公式サイトで確認する
head_cta_text: 料金プランを比較する →
head_cta_variant: variant_c
---




SSM（送信元指定マルチキャスト）で映像が止まる、または再生は続くのにルーターの（S,G）が消えるとき、送信元固有クエリへの応答が関係していることがあります。このクエリは「その送信元をまだ受けたい端末がいるか」を確認するためにクエリアが送るもので、応答が出ない原因はクエリの送信元とホストの受信元の不一致などです。SSMの基本は[MLDv2のSSMを確認するチェックリスト](/sns-affiliate-loop/2026/12/12/router-ipv6-mld-ssm-checklist/)、クエリ全体の読み方は[MLDv2クエリを受けたときのSSM確認チェックリスト](/sns-affiliate-loop/2026/12/12/router-ipv6-mld-ssm-query-checklist/)、送信元リストの意味は[MLDv2のSSM送信元指定を確認するチェックリスト](/sns-affiliate-loop/2026/12/12/router-ipv6-mld-ssm-source-checklist/)と合わせて読むとつながります。

## 送信元固有クエリとは

MLDv2のクエリはICMPv6タイプ130で、Multicast AddressとNumber of Sources（N）の組み合わせによって3種類に分かれます（RFC 3810）。送信元固有クエリは「Multicast Address and Source Specific Query」で、Multicast AddressにグループG、Number of Sourcesに1以上、その後に送信元アドレスが並びます。

- 宛先はG（一般クエリはff02::1）、ホップリミット1、送信元はリンクローカルアドレス、Router Alert付き。端末は、送信元がリンクローカルでない・ホップリミットが1でない・Router Alertがないクエリを破棄します（宛先はインターフェースに割り当てられたアドレス宛てなら受け付けます）
- クエリアがState Change Reportを受けたとき、たとえばホストが特定の送信元の受信をやめるときに送られます（fast leave・fast blocking）。定期送信は一般クエリだけで、送信元固有クエリは必要に応じて再送されます
- クエリはロバストネス変数の回数（既定2回）送信され、初回のあとロバストネス変数−1回（既定1回）再送されます。初回はSフラグ0、再送はSフラグ1です。Sフラグはルーター側のタイマー更新を抑える1ビットで、ホストの送信元リストを書き換えるものではありません

## 一般クエリとの違い

| 項目 | 一般クエリ | 送信元固有クエリ |
| --- | --- | --- |
| Multicast Address | 0 | G |
| Number of Sources | 0 | 1以上（Ethernet MTU 1500で最大89） |
| 宛先 | ff02::1 | G |
| 送る契機 | 定期的（既定125秒間隔） | State Change Reportへの応答（再送あり） |
| 目的 | 全グループの状態を更新する | （S,G）をまだ受けたい端末がいるか確認する |
| 応答 | 全グループの現在状態 | 一致した送信元だけを現在状態レコードで |

グループ固有クエリ（Gを指定しN=0）はG単位で問い合わせ、応答にはそのグループのフィルタモードと送信元リストが含まれます。特定の送信元を指定して確認するときは送信元固有クエリを使います。

## SSMで答える条件（INCLUDE/EXCLUDEとの関係）

ホストは「インターフェース＋グループ」ごとにフィルタモードと送信元リストを持ちます。クエリの送信元の集合をB、ホストのリストをAとすると、送信元固有クエリへの応答は次の決まりです（RFC 3810 6.3）。

- **状態がない**: Gへの受信状態がなければ応答しません
- **INCLUDE(A)**: AとBの共通部分（A∩B）をMODE_IS_INCLUDEの現在状態レコードで返します。共通部分が空なら応答しません
- **EXCLUDE(A)**: BからAを除いたもの（B−A）を返します。空なら応答しません
- **SSM範囲（ff3x::/32）**: ホストはEXCLUDEを送らないことが推奨され（SHOULD NOT）、ルーターはEXCLUDEのレコードを無視します（SHOULD）（RFC 4604）。実質はINCLUDE(A)∩Bで判断することになります

応答はすぐには送られず、最大応答コードから決まる最大応答遅延の範囲でランダムに待ちます。同じGへの送信元固有クエリが続くと送信元リストはまとめられ、1回の応答になることがあります。また、一般クエリへの応答がより早く予定されていると、追加の応答はスケジュールされません。応答が無いように見えても、この統合の結果である場合があります。

## 確認方法

変更前に、G、S、対象インターフェース、使うアプリ、MLDのバージョン、SSM範囲、PIMのモード、QRVとロバストネス変数、最大応答コード、日時を記録します。

1. Wiresharkで `icmpv6.type == 130` を追い、Multicast Address、Number of Sources、各送信元、Sフラグ、最大応答コード、QRVを読む
2. `icmpv6.type == 143` でレコード種別と送信元リストを見て、MODE_IS_INCLUDEの送信元がクエリとの共通部分になっているか突き合わせる
3. データパケットの `ipv6.src` と `ipv6.dst` が、レポートの（S,G）と一致するか比べる
4. 端末ではWindowsの `netsh interface ipv6 show joins`、Linuxの `ip -6 maddr show` で参加を確認する（送信元の詳細はキャプチャや `/proc/net/igmp6` で補う）
5. ルーターでは `show ipv6 mld groups detail`、`show ipv6 mroute`、`show ipv6 pim`、`show ipv6 rpf <S>` に相当するコマンドで（S,G）とSへの経路を見る（機種によって異なる）
6. 実際に映像を再生し、アプリを1つ止めたときのクエリと応答、参加情報が消えるまでの時間を測る

MLDメッセージ自身のIPv6送信元アドレス（通常はリンクローカル）と、クエリやレポートに載る送信元リストは別物です。Wiresharkで両方を混同しないようにします。

## 戻し方

変更前の値と日時を控え、変更は一度に一つだけ戻します。Sのずれが原因なら、ルーターより先にアプリ側の参加先（S,G）を直します。ロバストネス変数を上げていた場合は既定の2に戻し、次にMLDのバージョンやPIMのモードを元に戻します。MLDv1の機器が混在して互換モードになっている場合は、設定を下げるのではなく、その機器の隔離や無効化を検討します。

保存後に機器を再起動し、端末を再接続して、IPv6アドレスの取得、`ping -6 ff02::1%<インターフェース>`、参加グループ、映像の再生を再確認します。再度キャプチャし、送信元固有クエリに共通部分のある送信元が返っているかまで見ておくと再発を防げます。

## まとめ

- 送信元固有クエリはGと送信元のリストを持つタイプ130で、宛先はG、State Change Reportへの応答として送られる
- 一般クエリは全グループの更新、送信元固有クエリは（S,G）単位の関心確認
- INCLUDE(A)はA∩B、EXCLUDE(A)はB−Aを返し、空なら応答しない。SSM範囲ではEXCLUDEを送らないのが推奨
- 応答はMODE_IS_INCLUDEの現在状態レコードで、遅延と統合により「無応答に見える」ことがある
- Sフラグはルーター側のタイマー制御で、ホストの送信元リストとは別
- 変更前の値を記録し、一つずつ戻してから再生を再確認する

## 参考資料

- IETF「RFC 3810: Multicast Listener Discovery Version 2 (MLDv2) for IPv6」: [ページ](https://datatracker.ietf.org/doc/rfc3810/) (確認日: 2026-12-13)
- IETF「RFC 4604: Using IGMPv3 and MLDv2 for Source-Specific Multicast」: [ページ](https://datatracker.ietf.org/doc/rfc4604/) (確認日: 2026-12-13)
- IETF「RFC 4607: Source-Specific Multicast for IP」: [ページ](https://datatracker.ietf.org/doc/rfc4607/) (確認日: 2026-12-13)
- IETF「RFC 4541: Considerations for IGMP and MLD Snooping Switches」: [ページ](https://datatracker.ietf.org/doc/rfc4541/) (確認日: 2026-12-13)
