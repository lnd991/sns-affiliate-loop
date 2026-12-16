---
layout: post
title: "MLDv2のリスナー報告をSSMで確認するチェックリスト"
description: "MLDv2のListener Report（タイプ143）の構造とレコード種別の読み方、SSMでのINCLUDE/EXCLUDEの意味、複数送信元がどうまとめられるかを整理し、Wireshark・端末・ルーターでの確認手順と戻し方をまとめます。"
category: network
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-50060-router-ipv6-mld-ssm-listener-checklist.svg
translation_key: router-ipv6-mld-ssm-listener-checklist
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=Wi-Fi%20%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

SSMの映像が再生できないとき、端末が送っているMLDv2のリスナー報告（Listener Report）の中身まで見ると原因が分かることがあります。参加は出ているのに届かないなら、レコード種別と送信元リストの読み違いが疑わしいところです。SSMの基本は[MLDv2のSSMを確認するチェックリスト](/sns-affiliate-loop/2026/12/12/router-ipv6-mld-ssm-checklist/)、フィルタのまとまり方は[MLDv2のフィルタモードと送信元リストの変化](/sns-affiliate-loop/2026/12/12/router-ipv6-mld-ssm-filter-checklist/)、EXCLUDEの扱いは[EXCLUDEモードが無視される理由](/sns-affiliate-loop/2026/12/12/router-ipv6-mld-ssm-exclude-checklist/)で扱っています。

## リスナー報告とは

MLDv2のListener ReportはICMPv6タイプ143のメッセージで、端末が「このグループを、この送信元から受けたい」とルーターやスヌーピングスイッチに伝えるものです（RFC 3810）。IPv6ヘッダーはホップリミット1、送信元はリンクローカルアドレス、ルーターアラート付きで、宛先はMLDv2対応ルーターすべてを表す `ff02::16` です。リンクローカルアドレスを取得する前は送信元 `::` で送れますが、ルーターは `::` の報告を破棄します。

報告には、クエリに応答する「現在状態レコード」と、参加状態が変わったときの「状態変更レコード」があります。1つのメッセージに複数のレコードを入れられ、先頭のNr of Mcast Address Records（M）がその数を示します。

## レコードの読み方

各レコードは、Record Type、Aux Data Len、Number of Sources（N）、Multicast Address、N個の送信元アドレスで構成されます。MLDv2ではAux Dataは使わないため、Aux Data Lenは0です。

| 種別 | レコード名 | 意味 |
| --- | --- | --- |
| 1 | MODE_IS_INCLUDE | 現在のモードがINCLUDE（空リストでは送られない） |
| 2 | MODE_IS_EXCLUDE | 現在のモードがEXCLUDE |
| 3 | CHANGE_TO_INCLUDE_MODE | INCLUDEへ変更 |
| 4 | CHANGE_TO_EXCLUDE_MODE | EXCLUDEへ変更 |
| 5 | ALLOW_NEW_SOURCES | 送信元の追加（EXCLUDEでは除外リストから削除） |
| 6 | BLOCK_OLD_SOURCES | 送信元の遮断（EXCLUDEでは除外リストへ追加） |

1・2は今の状態、3・4はモードの変更、5・6はリストだけの変更です。追加と遮断が同時に起きた場合は、同じグループのレコードがALLOW用とBLOCK用の2つに分かれて入ります。未知の種別は無視されますが、同じ報告のほかのレコードは処理されます。

## SSMでのINCLUDE/EXCLUDE

ホストはインターフェースとグループごとに、フィルタモードと送信元リストを持ちます。INCLUDEは「リストの送信元だけを受信」、EXCLUDEは「リスト以外のすべてを受信」で、空リストの意味はINCLUDEが「受信しない」、EXCLUDEが「すべて受信」と逆になります。

SSMのアプリは通常INCLUDE(S)で参加します。IPv6のSSM範囲は `ff3x::/32` で、SSM対応ルーターはこの範囲宛てのMODE_IS_EXCLUDE（種別2）とCHANGE_TO_EXCLUDE_MODE（種別4）を無視するべきとされています（RFC 4604）。同じ報告に含まれる他のレコードは必ず処理されます。ホスト側もSSM範囲ではこれらのレコードを送るべきではありません。無視された結果、端末には参加が見えるのに転送状態が作られない、という状態になります。

## 複数送信元の扱い

Number of Sources（N）は1レコードに入る送信元の数です。同じグループに複数のアプリが参加していると、OSはソケットごとの状態をインターフェース単位にまとめます。すべてINCLUDEなら送信元リストは和集合、1つでもEXCLUDEがあれば共通部分からINCLUDE側の送信元を除いたものになります。そのため、アプリを1つ閉じてもリストが残ることがあります。

1レコードがリンクのMTUに収まらない場合、EXCLUDE以外のレコードは送信元を分割して複数の報告に分けて送られます。EXCLUDEのレコードは入る分だけが送られ、残りの送信元は報告されません（RFC 3810）。ルーター側はリンク全体のリスナーをまとめ、INCLUDE(A)ならAの各送信元にタイマーを持って転送します。レポートに載る送信元は順不同なので、並び順ではなく集合として比較してください。

## 確認方法

変更前に、対象インターフェース、S、G、使うアプリ、MLDのバージョン、SSM範囲、PIMのモードを記録します。

1. Wiresharkで `icmpv6.type == 143` を追い、M、Record Type、Number of Sources、Multicast Address、各送信元アドレスを読む
2. `ipv6.dst == ff02::16`、ホップリミット1、リンクローカル送信元になっているか確認する
3. データパケットの `ipv6.src` / `ipv6.dst` と、報告の送信元・グループを突き合わせる
4. 端末はWindowsの `netsh interface ipv6 show joins`、Linuxの `ip -6 maddr show` で参加を確認する（送信元の詳細はキャプチャや `/proc/net/igmp6` で補う）
5. ルーターは `show ipv6 mld groups detail`、`show ipv6 mroute`、`show ipv6 pim` に相当するコマンドで（S,G）とモードを見る（機種によって異なる）
6. 最後に実際に映像を再生し、参加表示と受信の両方で確かめる

## 戻し方

変更は一度に一つだけ戻し、日時と設定値をメモします。まず同じグループを使うタブやバックグラウンドプロセスをすべて終了し、報告がINCLUDE(S)に戻ったことを確認します。次にMLDのバージョン、SSM範囲、PIMのモードを記録した値に戻して保存し、必要なら機器を再起動して端末を再接続します。IPv6アドレスの取得、参加グループ、映像の再生を再確認し、報告を再取得してレコード種別と送信元が意図どおりかまで見ておくと再発を防げます。

関連する記事として、[MLDv2のSSMでRouter Alertを確認するチェックリスト](/sns-affiliate-loop/2026/12/12/router-ipv6-mld-ssm-router-alert-checklist/)、[MLDv2のレポート抑制がSSMでどう働くかを確認するチェックリスト](/sns-affiliate-loop/2026/12/12/router-ipv6-mld-ssm-suppress-checklist/)、[MLDv2メッセージのチェックサムを確認するチェックリスト](/sns-affiliate-loop/2026/12/12/router-ipv6-mld-ssm-checksum-checklist/)も合わせて確認できます。

## まとめ

- リスナー報告はタイプ143で、宛先 `ff02::16`、ホップリミット1、リンクローカル送信元が基本
- 1メッセージに複数レコード（M）が入り、種別1〜6で現在状態・モード変更・送信元の追加/遮断を表す
- SSM範囲（ff3x::/32）では種別2・4はルーターに無視され、他のレコードは処理される
- 複数送信元はソケット間でまとめられ、MTUを超えると複数の報告に分割される
- 報告・実データ・端末・ルーターの（S,G）を突き合わせ、戻すときはアプリを止めてから設定を戻す

この記事にはアフィリエイト広告を含みます。

## 参考資料

- IETF「RFC 3810: Multicast Listener Discovery Version 2 (MLDv2) for IPv6」: [ページ](https://datatracker.ietf.org/doc/rfc3810/) (確認日: 2026-12-13)
- IETF「RFC 4604: Using IGMPv3 and MLDv2 for Source-Specific Multicast」: [ページ](https://datatracker.ietf.org/doc/rfc4604/) (確認日: 2026-12-13)
- IETF「RFC 3678: Socket Interface Extensions for Multicast Source Filters」: [ページ](https://datatracker.ietf.org/doc/rfc3678/) (確認日: 2026-12-13)
