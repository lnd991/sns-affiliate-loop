---
layout: post
title: MLDv2クエリを受けたときのSSM確認チェックリスト
description: MLDv2クエリの一般・グループ固有・送信元固有の違いとQRVの読み方から、SSMで送信元が一致しないときの確認手順、設定を戻すときの注意点までを整理します。
category: network
date: "2026-12-12 00:00:00 +0900"
image: /assets/img/post-50046-router-ipv6-mld-ssm-query-checklist.svg
translation_key: router-ipv6-mld-ssm-query-checklist
sponsor_unit: flets728
affiliate: true
affiliate_link: "https://rpx.a8.net/xxxxxxxx"
affiliate_advertiser: GMOとくとくBB光アクセス
affiliate_variant: fg2
affiliate_label: とくとくBB光 mini 公式サイトで確認する
head_cta_text: 詳細・申し込みはこちら →
head_cta_variant: variant_a
---




SSM（送信元指定マルチキャスト）で映像が止まる、あるいは再生は続くのにルーターの（S,G）が消えるとき、原因はデータ経路ではなくMLDv2クエリへの応答にあることがあります。クエリは「誰が受けているか」を聞くだけで、SSMかどうかを直接伝えるものではありません。ここでは、クエリの種類とQRVの読み方、送信元固有クエリへの応答の決まり、確認と戻し方を整理します。SSMの基本は[MLDv2のSSMを確認するチェックリスト](/sns-affiliate-loop/2026/12/12/router-ipv6-mld-ssm-checklist/)、クエリの各フィールドは[IPv6のMLDv2クエリ（Listener Query）を確認するチェックリスト](/sns-affiliate-loop/2026/12/12/router-ipv6-mld-listener-query-checklist/)、用語は[IPv6のMLDを確認するチェックリスト](/sns-affiliate-loop/2026/12/12/router-ipv6-mld-checklist/)、転送は[IPv6マルチキャストルーティングの確認](/sns-affiliate-loop/2026/12/12/router-ipv6-multicast-routing-checklist/)と合わせて読むとつながります。

## クエリとは

MLDv2のクエリ（Listener Query）は、クエリアが送るICMPv6タイプ130のメッセージです。ホップリミット1、送信元はリンクローカルアドレス、ルーターアラート付きで送られ、これを満たさないものは端末側で破棄されます。端末はすぐには返さず、最大応答コードから決まる最大応答遅延の範囲でランダムに待ってから、MLDv2レポート（タイプ143）で応答します。SSMの文脈では、クエリに載るグループと送信元のリストが、端末が参加している（S,G）と一致するかが要点になります。

## 一般クエリとグループ固有クエリ

クエリはフィールドの組み合わせで3種類に分かれます。

- **一般クエリ**: Multicast Addressが0、Number of Sourcesも0。全グループについて定期的に問い合わせる（既定で約125秒間隔）
- **グループ固有クエリ**: Multicast AddressにグループGを入れ、送信元は0。Gをまだ受けたい端末がいるかを聞く
- **送信元固有クエリ**: Gに加えて送信元アドレスを並べる。（S,G）単位の関心を聞く

SSMでは、グループ固有クエリは「Gを受けたい端末がいるか」までしか分かりません。特定の送信元Sからの受信が続いているかは、送信元固有クエリでしか確認できません。一般クエリだけが流れている環境では、送信元の情報は端末のレポート側からしか得られないと理解しておきます。

## QRVとロバストネス変数

クエリには、クエリアのロバストネス変数を伝えるQRV（Querier's Robustness Variable）が3ビットで入ります。値は0〜7で、0は「未指定」を意味し、受け手は既定の2や自身の設定値を使います。8以上は表現できず、0として送られます。ロバストネス変数はレポートの再送回数と待ち時間の基準で、大きいほどパケットロスに強い一方、参加情報が消えるまでの時間（MALI = RV×QI+QRI、既定で260秒）が延び、離脱の反映が遅れます。

QRVはクエリア側の値で、端末自身の設定値とは別です。実装によっては0以外のQRVを自分のタイマーに取り込み、そうでなければローカル設定を使います。確認するときは、クエリのQRV、端末やルーターの設定値、QQIC（クエリ間隔）、最大応答コードを別々に記録し、どれを変えたのか分かるようにします。

## 送信元固有クエリの扱い

ホストは「インターフェース＋グループ」ごとにフィルタモードと送信元リストを持ちます（RFC 3810）。送信元固有クエリを受けたときの応答は次の決まりです。

- **INCLUDE**: 自分の受信元とクエリの送信元の共通部分があるときだけ応答し、レポートにもその共通部分を載せる。共通部分が空なら応答しない
- **EXCLUDE**: クエリの送信元に、除外リストにないものが含まれていれば応答する。ただしSSM範囲（ff3x::/32）ではEXCLUDEは使わず、ルーターも無視する（RFC 4604）

SSMのアプリは通常INCLUDE(S)で参加するため、クエリの送信元が実際のSとずれていると共通部分が空になり、応答が出ません。そのまま（S,G）のタイマーが切れ、再生は続いているのに転送が止まる、という状態になります。また、同じリンクにMLDv1のクエリアがいると、MLDv2ホストは互換モードに落ちて送信元リストを運ばなくなり、SSMが実質ASM扱いになります。クエリの長さ（24オクテット＝MLDv1、28オクテット以上＝MLDv2）も確認します。Sフラグはルーター側のタイマー更新を抑える1ビットで、ホストの送信元リストを書き換えるものではありません。

## 確認方法

変更前に、G、S、対象インターフェース、使うアプリ、MLDのバージョン、QRVとロバストネス変数、PIMのモード、SSM範囲を記録します。

| 確認項目 | 確認すること |
| --- | --- |
| クエリの種類 | 一般か、グループ固有か、送信元固有か。送信元リストの中身 |
| QRVとQQIC | クエリに載っている値と、端末・ルーターの設定値が一致しているか |
| 応答の有無 | INCLUDEの共通部分が空になっていないか |
| バージョン | MLDv1のクエリアが混在し、互換モードになっていないか |
| （S,G） | レポート、データ、ルーターのエントリが同じSとGを指しているか |
| 戻し方 | 変更前の値と日時を控え、戻した後に再生を確認できるか |

1. Wiresharkで `icmpv6.type == 130` を追い、Multicast Address、Number of Sources、送信元アドレス、QRV、QQIC、Sフラグ、オクテット長を読む
2. `icmpv6.type == 143` でレポートの種別と送信元リストを見て、クエリの送信元と突き合わせる
3. データパケットの `ipv6.src` と `ipv6.dst` が、レポートの（S,G）と一致するか比べる
4. 端末ではWindowsの `netsh interface ipv6 show joins`、Linuxの `ip -6 maddr show` で参加を確認する（送信元の詳細はキャプチャや `/proc/net/igmp6` で補う）
5. ルーターでは `show ipv6 mld groups`、`show ipv6 mroute`、`show ipv6 pim`、`show ipv6 rpf <S>` に相当するコマンドで（S,G）とSへの経路を見る（機種によって異なる）
6. 実際に映像を再生し、止めた後に参加情報が消えるまでの時間も測る

## 戻し方

変更前のQRV、ロバストネス変数、クエリ間隔、MLDのバージョン、PIMのモード、対象インターフェースと日時を記録します。問題が出たら変更を一度に一つだけ戻し、まずロバストネス変数を既定の2に、次にバージョンやPIMの設定を元に戻します。Sのずれが原因なら、ルーターより先にアプリ側の参加先（S,G）を直します。保存後に機器を再起動し、端末を再接続して、IPv6アドレスの取得、`ping -6 ff02::1%<インターフェース>`、参加グループ、映像の再生を再確認します。再度キャプチャし、送信元固有クエリに応答が出ているかまで見ておくと再発を防げます。

## まとめ

- クエリはICMPv6タイプ130で、SSMかどうかを直接伝えるものではない
- グループ固有クエリはGまで、送信元固有クエリは（S,G）を確認する
- QRVは0〜7のクエリア側の値で、0は未指定。大きいほど待ち時間が延びる
- INCLUDEのホストは、クエリの送信元との共通部分があるときだけ応答する
- MLDv1クエリアの混在は互換モードでSSMを崩すため、バージョンも確認する
- 変更前の値を記録し、一つずつ戻してから再生を再確認する

## 参考資料

- IETF「RFC 3810: Multicast Listener Discovery Version 2 (MLDv2) for IPv6」: [ページ](https://datatracker.ietf.org/doc/rfc3810/) (確認日: 2026-12-13)
- IETF「RFC 4604: Using IGMPv3 and MLDv2 for Source-Specific Multicast」: [ページ](https://datatracker.ietf.org/doc/rfc4604/) (確認日: 2026-12-13)
- IETF「RFC 4607: Source-Specific Multicast for IP」: [ページ](https://datatracker.ietf.org/doc/rfc4607/) (確認日: 2026-12-13)
- IETF「RFC 4541: Considerations for IGMP and MLD Snooping Switches」: [ページ](https://datatracker.ietf.org/doc/rfc4541/) (確認日: 2026-12-13)
