---
layout: post
title: "MLDv1とMLDv2が共存するときのSSM確認チェックリスト"
description: "MLDv1とMLDv2が同じリンクに混在したとき、互換モードでSSMのレコードがどう変わるか、SSMにv2が必要な理由、Wiresharkとルーターでの確認方法、設定を戻す手順を整理します。"
category: network
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-50050-router-ipv6-mld-ssm-query-version-checklist.svg
translation_key: router-ipv6-mld-ssm-query-version-checklist
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2FWi-Fi%20%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC%2F&ut=eyJwYWdlIjoidXJsIiwidHlwZSI6InRleHQiLCJjb2wiOjF9"
affiliate_advertiser: "楽天市場"
---

SSM（送信元指定マルチキャスト）で映像が届かないとき、アプリや経路ではなく「同じリンクにMLDv1の機器がいる」ことが原因になっている場合があります。MLDv2のホストはMLDv1のクエリを受けると互換モードに入り、送信元リストを運ばない報告に切り替わるためです。ここでは、両バージョンの違い、互換モードでのレコードの扱い、SSMにv2が必要な理由、確認と戻し方をまとめます。バージョンの基本は[IPv6のMLDバージョンを確認するチェックリスト](/sns-affiliate-loop/2026/12/12/router-ipv6-mld-version-checklist/)、クエリの読み方は[MLDv2クエリを受けたときのSSM確認チェックリスト](/sns-affiliate-loop/2026/12/12/router-ipv6-mld-ssm-query-checklist/)、SSMの基本は[MLDv2のSSMを確認するチェックリスト](/sns-affiliate-loop/2026/12/12/router-ipv6-mld-ssm-checklist/)も参照してください。

## MLDv1とMLDv2が運べる情報の違い

| 項目 | MLDv1 | MLDv2 |
| --- | --- | --- |
| 仕様 | RFC 2710 | RFC 3810 |
| 報告 | タイプ131（グループのみ） | タイプ143（レコードの集まり） |
| 送信元リスト | なし | あり |
| 離脱 | タイプ132（Done） | レコードで表現（Doneなし） |
| フィルタモード | 概念なし | INCLUDE／EXCLUDE |
| 報告の抑制 | 他端末の報告を聞くと抑制 | 抑制しない |

MLDv1の報告は「このグループを受信したい」という一行の情報です。MLDv2は1つの報告の中に複数の「Multicast Address Record」を入れ、グループごとのモードと送信元リストを運べます。SSMはこの送信元リストに依存します。

## 互換モードでレコードはどうなるか

同じリンクにMLDv1のクエリアがいると、MLDv2ホストはそのインターフェースで「古いバージョンのクエリアが存在する」タイマーを動かし、互換モードに入ります。タイマーは「ロバスト性変数×クエリ間隔＋クエリ応答間隔」で、既定値では2×125秒＋10秒＝約260秒です。

- 互換モード中はMLDv2のレコード（タイプ143）を止め、タイプ131の報告と、最後の受信者が去るときのタイプ132を送ります。
- タイプ131には送信元の欄がないため、INCLUDE(S)の参加も「グループGを受信」に丸められます。
- タイマーが切れるとMLDv2の動作に戻り、現在の状態をv2のレコードで通知し直します。

丸められた後の扱いはルーターによって変わります。SSM範囲（ff3x::/32）では、SSM対応ルーターはMLDv1の報告を無視し、転送状態を作らないことが推奨されています（RFC 4604）。SSMに対応していないルーターならグループ全体の受信（ASM）として扱われます。前者では再生が止まり、後者ではネットワークに意図しない送信元まで流れる、と症状が分かれます。

## SSMにMLDv2が必要な理由

SSMは（S,G）という送信元とグループの組で受信を指定します。この「Sだけに絞る」情報を表現できるのは、送信元リストを持つMLDv2のレコードだけです。MLDv1には欄自体がないため、どう解釈しても（S,G）にはなりません。またSSM範囲では、EXCLUDE系のレコード（MODE_IS_EXCLUDE、CHANGE_TO_EXCLUDE）はルーター側で無視され、同じ報告内の他のレコードは処理されます（RFC 4604）。

## レコードの種類

MLDv2レポートのレコードには次の種別があります。

| 値 | レコード | 意味 |
| --- | --- | --- |
| 1 | MODE_IS_INCLUDE | 現在の状態。リストの送信元だけ受信 |
| 2 | MODE_IS_EXCLUDE | 現在の状態。リスト以外を受信 |
| 3 | CHANGE_TO_INCLUDE | モードをINCLUDEへ変更 |
| 4 | CHANGE_TO_EXCLUDE | モードをEXCLUDEへ変更 |
| 5 | ALLOW_NEW_SOURCES | 送信元を追加 |
| 6 | BLOCK_OLD_SOURCES | 送信元を削除 |

Wiresharkでは「Multicast Address Record」を開くと、Record Type、Multicast Address、Source Addressの一覧が読めます。SSMの参加は、通常MODE_IS_INCLUDEかALLOW_NEW_SOURCESにSが入った形で現れます。

## 確認方法

変更前に、対象インターフェース、G、S、MLDのバージョン設定、QRV、ルーターのPIMモードを記録します。

1. Wiresharkで `icmpv6.type == 130` を追い、クエリの長さを見る（24オクテットはMLDv1、28オクテット以上はMLDv2）。
2. `icmpv6.type == 131 || icmpv6.type == 132 || icmpv6.type == 143` で報告を絞り、131／132が目立てば互換モード、143とレコード種別が出ていればv2。
3. `icmpv6.type == 143` のレコードで、Record Typeと送信元リストが（S,G）と一致するか見る。
4. 端末ではWindowsの `netsh interface ipv6 show joins`、Linuxの `ip -6 maddr show` で参加を確認する（送信元は `/proc/net/igmp6` やキャプチャで補う）。
5. ルーターでは `show ipv6 mld groups` などで、(*,G)だけでなく(S,G)があるかを見る。
6. 映像を再生し、止めた後に参加が消えるまでの時間も測る。

Linuxでは `net.ipv6.conf.<インターフェース>.force_mld_version` で一時的にバージョンを固定できます（0は自動、1または2で固定）。

## 戻し方

変更前のバージョン設定、対象VLAN・インターフェース、アプリの参加先、日時を記録します。問題が出たら一度に一つだけ戻し、まずMLDのバージョン、次にスヌーピングやPIMの設定を元に戻して保存し、機器を再起動して端末を再接続します。最後に、IPv6アドレスの取得、参加グループ、(S,G)の有無、映像の再生を再確認し、キャプチャでタイプ143のレコードが戻っているかまで見ておくと再発を防げます。

## まとめ

- MLDv1の報告はグループだけで、送信元リストもレコードもない
- v1クエリアがいるとv2ホストは約260秒互換モードに入り、タイプ131／132を送る
- SSM範囲でSSM対応ルーターはv1報告を無視するため、再生が止まることがある
- SSMの（S,G）はMLDv2のレコードでしか表現できない
- 131／132／143とレコード種別をキャプチャで確認し、変更は一つずつ戻す

## 参考資料

- IETF「RFC 2710: Multicast Listener Discovery (MLD) for IPv6」: [ページ](https://datatracker.ietf.org/doc/rfc2710/) (確認日: 2026-12-13)
- IETF「RFC 3810: Multicast Listener Discovery Version 2 (MLDv2) for IPv6」: [ページ](https://datatracker.ietf.org/doc/rfc3810/) (確認日: 2026-12-13)
- IETF「RFC 4604: Using IGMPv3 and MLDv2 for Source-Specific Multicast」: [ページ](https://datatracker.ietf.org/doc/rfc4604/) (確認日: 2026-12-13)
- IETF「RFC 4607: Source-Specific Multicast for IP」: [ページ](https://datatracker.ietf.org/doc/rfc4607/) (確認日: 2026-12-13)
