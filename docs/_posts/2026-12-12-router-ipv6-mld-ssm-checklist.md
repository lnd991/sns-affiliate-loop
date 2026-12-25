---
layout: post
title: "MLDv2のSSM（送信元指定マルチキャスト）を確認するチェックリスト"
description: "SSMの仕組みとINCLUDE/EXCLUDEモード、送信元指定クエリとSフラグの読み方を整理し、Wiresharkや端末・ルーターでの確認手順、設定を戻すときの注意点をまとめます。"
category: network
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-9031.svg
translation_key: router-ipv6-mld-ssm-checklist
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2FWi-Fi%20%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC%2F&ut=eyJwYWdlIjoidXJsIiwidHlwZSI6InRleHQiLCJjb2wiOjF9"
affiliate_advertiser: "楽天市場"
---

SSM（Source-Specific Multicast、送信元指定マルチキャスト）は、「このグループ」だけでなく「この送信元からのこのグループ」を指定して受信する方式です。IPv4のIGMPv3と同じく、IPv6ではMLDv2が送信元の指定を運びます。ホームネットワークでは映像配信や社内配信で使われることが多く、設定を誤ると再生できないのにpingは通る、という分かりにくい状態になります。基本の用語は[IPv6のMLDを確認するチェックリスト](/sns-affiliate-loop/2026/12/12/router-ipv6-mld-checklist/)、クエリの詳細は[IPv6のMLDv2クエリを確認するチェックリスト](/sns-affiliate-loop/2026/12/12/router-ipv6-mld-listener-query-checklist/)、ルーター間の転送は[IPv6マルチキャストルーティングの確認](/sns-affiliate-loop/2026/12/12/router-ipv6-multicast-routing-checklist/)と合わせて読むとつながります。

## SSMとは

SSMは、送信元アドレスSとグループアドレスGの組（S,G）を「チャネル」として受信します。従来のASM（Any-Source Multicast）は、誰が送っているかを問わずグループに参加し、RP（ランデブーポイント）を経由してツリーを作りますが、SSMは送信元が最初から分かっているためRPが不要です。IPv6ではff3x::/32がSSM用のグループ範囲として予約されており、xはスコープを表します（リンクローカルスコープならff32::/32の範囲になります）。

SSMが成立するには、端末側が送信元を指定して参加できること（MLDv2）、スイッチがその情報を見られること（MLDv2スヌーピング）、別セグメントへ運ぶならルーターがPIM-SSMで転送できることがそろっている必要があります。どれか一つがMLDv1相当に落ちると、端末はグループに全送信元で参加した扱いになり、SSMの意図どおりに絞り込めません。

## INCLUDE/EXCLUDEモード

MLDv2のホストは、グループごとに「受信したい送信元のリスト」とモードを持ちます。

- **INCLUDE**: リストにある送信元だけを受信する。空のリストは「受信しない」（離脱）
- **EXCLUDE**: リストにある送信元を除いて、すべての送信元を受信する。空のリストは「すべて受信」

SSMのアプリは通常、対象の送信元だけを入れたINCLUDEで参加します（例: INCLUDE(S)）。レポートにはこの状態に加え、モード変更（To_IN/To_EX）や送信元の追加許可（Allow）・遮断（Block）のレコードが含まれ、Wiresharkでは「Multicast Address Record」の種別として読めます。EXCLUDEに空リストを入れると全送信元を受けるため、意図せずブロードな受信になっていないか確認します。

## 送信元指定クエリとSフラグ

クエリアは、グループだけを指定するクエリに加えて、送信元を並べた送信元指定クエリを出すことがあります。Number of Sourcesが1以上で、その後に送信元アドレスが続く形です。ホストは自分のモードと照らし合わせ、INCLUDEなら自分の受信元とクエリの送信元の共通部分を、EXCLUDEならクエリの送信元を除いたものが空でなければ応答します。

Sフラグ（Suppress Router-Side Processing）は、クエリ内の1ビットで、ルーター側のタイマー更新を抑えるためのものです。最初の特定クエリは0で、再送時に1になります。ホストの応答処理やクエリア選出を止めるフラグではない点に注意し、SSMが動かない原因をこれだけに求めないようにします。

## 確認方法

変更前に、MLDのバージョン設定、PIMのモード、アプリの参加先（S,G）、対象インターフェースを記録します。そのうえで次の順に確認します。

| 確認項目 | 確認すること |
| --- | --- |
| 端末のMLDv2 | 端末がMLDv2で、送信元指定の参加を出せるか |
| グループ範囲 | グループがff3x::/32に入っているか |
| アプリの指定 | 送信元を指定して参加しているか（未指定だとASM扱い） |
| スヌーピング | MLDv2のレポート種別をスイッチが見ているか |
| 経路とRPF | 送信元への経路があり、ルーターのRPFチェックが通るか |
| 戻し方 | 変更前の設定値と参加状態を控えたか |

1. Wiresharkで `icmpv6.type == 143` を追い、レコード種別（INCLUDE/EXCLUDE、Allow/Block）と送信元アドレスを読む
2. `icmpv6.type == 130` でクエリを見て、Number of SourcesとSフラグを確認する
3. 端末ではWindowsの `netsh interface ipv6 show joins`、Linuxの `ip -6 maddr show` で参加グループを確認する（送信元の詳細はWiresharkや `/proc/net/igmp6` などで補う）
4. ルーターでは `show ipv6 mld groups`、`show ipv6 mroute`、`show ipv6 pim` に相当するコマンドで（S,G）のエントリを見る（機種によって異なる）
5. 実際に映像を再生し、参加表示と再生の両方で確認する

## 戻し方

問題が出たら、変更は一度に一つだけ戻し、日時と設定値をメモします。MLDのバージョンを固定していた場合は記録した値に戻し、PIMのモードやSSM範囲の設定も元に戻して保存、機器を再起動して端末を再接続します。その後、IPv6アドレスの取得、参加グループ、映像再生を再確認します。スヌーピングが原因かを切り分けたいときは、一時的に未知のマルチキャストを全ポートへ流す設定がある機種もあります。

## まとめ

- SSMは（S,G）で受信する方式で、IPv6ではff3x::/32が範囲、RP不要
- ホストはINCLUDE/EXCLUDEのモードと送信元リストを持ち、空リストの意味が逆になる
- 送信元指定クエリとSフラグはルーター側の制御に関わり、ホスト処理を止めるものではない
- MLDv2・スヌーピング・PIM-SSM・RPFのどこが欠けているかを分けて確認する
- 変更前の値を記録し、一度に一つ戻してから再確認する

## 参考資料

- IETF「RFC 3810: Multicast Listener Discovery Version 2 (MLDv2) for IPv6」: [ページ](https://datatracker.ietf.org/doc/rfc3810/) (確認日: 2026-12-13)
- IETF「RFC 4607: Source-Specific Multicast for IP」: [ページ](https://datatracker.ietf.org/doc/rfc4607/) (確認日: 2026-12-13)
- IETF「RFC 3678: Socket Interface Extensions for Multicast Source Filters」: [ページ](https://datatracker.ietf.org/doc/rfc3678/) (確認日: 2026-12-13)
- IETF「RFC 3306: Unicast-Prefix-based IPv6 Multicast Addresses」: [ページ](https://datatracker.ietf.org/doc/rfc3306/) (確認日: 2026-12-13)
