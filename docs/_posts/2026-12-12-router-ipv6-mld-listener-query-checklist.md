---
layout: post
title: "IPv6のMLDv2クエリ（Listener Query）を確認するチェックリスト"
description: "MLDv2のListener Queryについて、一般クエリと特定クエリの違い、送信元を指定するクエリ、Sフラグの意味、Wiresharkや端末での確認方法、元に戻す手順を整理します。"
category: network
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-9024.svg
translation_key: router-ipv6-mld-listener-query-checklist
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2FWi-Fi%20%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC%2F&ut=eyJwYWdlIjoidXJsIiwidHlwZSI6InRleHQiLCJjb2wiOjF9"
affiliate_advertiser: "楽天市場"
---

IPv6のマルチキャストでは、ルーター（クエリア）が「誰がどのグループを受けているか」を問い合わせ、端末がレポートで応答します。この問い合わせがMLDv2のListener Query（ICMPv6タイプ130）で、全体に聞く一般クエリと、グループや送信元を絞った特定クエリがあります。ここでは、クエリの種類、送信元指定、Sフラグ、確認方法、元に戻す手順を整理します。基本の用語は[IPv6のMLDを確認するチェックリスト](/sns-affiliate-loop/2026/12/12/router-ipv6-mld-checklist/)、問い合わせ役は[IPv6のMLDクエリアを確認するチェックリスト](/sns-affiliate-loop/2026/12/12/router-ipv6-mld-querier-checklist/)、応答時間は[IPv6のMLD最大応答時間を確認するチェックリスト](/sns-affiliate-loop/2026/12/12/router-ipv6-mld-max-response-checklist/)、再送回数は[IPv6のMLDロバストネス変数を確認するチェックリスト](/sns-affiliate-loop/2026/12/12/router-ipv6-mld-robustness-checklist/)、バージョン判定は[IPv6のMLDバージョンを確認するチェックリスト](/sns-affiliate-loop/2026/12/12/router-ipv6-mld-version-checklist/)も参考にしてください。

## 確認項目

| 確認項目 | 確認すること |
| --- | --- |
| クエリの種類 | 一般クエリか、アドレス特定か、送信元特定か |
| フィールド | Multicast Address、Number of Sources、Sフラグ、QRV、QQIC、最大応答コード |
| バージョン | MLDv1（24オクテット）とMLDv2（28オクテット以上）が混在していないか |
| 送信元とヘッダー | リンクローカル送信元か、ホップリミット1とルーターアラートがあるか |
| 変更前の記録と戻し方 | 設定値と観察結果を控え、戻した後に主要機能を再確認できるか |

## Listener Queryとは

MLDv2のListener Queryは、マルチキャストルーター（クエリア）がリンク上の受信者を把握するために送るICMPv6タイプ130のメッセージです。IPv6ヘッダーはホップリミット1で、送信元はリンクローカルアドレス、ルーターアラートオプション付きで送られます。これらを満たさないクエリは受信側で破棄されます。端末はクエリを受けるとすぐには返さず、最大応答コードから求めた最大応答遅延までの範囲でランダムに待ってから、MLDv2レポート（タイプ143）を返します。

## 一般クエリと特定クエリの違い

クエリはフィールドの組み合わせで3種類に分かれます。

- 一般クエリ: Multicast Addressを0、Number of Sourcesを0にする。定期的に送られ、リンク全体の参加状態を更新する
- マルチキャストアドレス特定クエリ: Multicast Addressに対象グループを入れ、Number of Sourcesは0
- マルチキャストアドレス・送信元特定クエリ: Multicast Addressに対象グループ、Source Addressに送信元を並べる

一般クエリは全ノード（ff02::1）宛、特定クエリは対象グループ宛に送られます。特定クエリは端末の状態変化レポートを受けたときだけ送られ、現在状態レポートには反応しません。最後の受信者が離脱したかを確かめる「ファストリーブ」に使われ、既定では最終リスナークエリ間隔（LLQI、1秒）で、ロバストネス変数から1を引いた回数（既定1回）再送され、合計2回送信されます。

## 送信元指定とNumber of Sources

送信元指定クエリでは、Number of Sources（N）とそれに続く送信元アドレスの数だけ、特定の送信元への関心を問い合わせます。NはリンクのMTUで制限され、MTU 1500のEthernetでは最大89個程度です。端末は自分の状態と問い合わせ内容を突き合わせて応答します。たとえばINCLUDE(A)の端末に送信元Bのクエリが来るとAとBの共通部分を、EXCLUDE(A)ならBからAを除いたものを返し、結果が空なら応答しません。送信元指定マルチキャスト（SSM）では特に重要です。

## Sフラグ（Suppress Router-Side Processing）

Sフラグは1ビットで、ルーター側のタイマー更新を抑える意味を持ちます。最初の特定クエリはSフラグが0で、送受信したルーターは対象のタイマーを最終リスナークエリ時間（LLQT）まで下げます。2回目以降の再送ではSフラグが1になり、タイマーは下げません。これは、クエリアが途中でレポートを受け取って正しい値を得た後に、非クエリアのルーターを同期させつつ二重に下げないようにするためです。Sフラグはクエリア選出やホスト側の処理は抑えません。クエリにはほかに、ロバストネス変数を伝えるQRV、クエリ間隔を伝えるQQICも含まれます。

## 確認方法

1. 変更前にルーターのMLD設定と対象インターフェースを記録する
2. Wiresharkで `icmpv6.type == 130` を追い、Multicast Address、Number of Sources、Sフラグ、QRV、QQIC、最大応答コードを読む
3. クエリの長さでバージョンを見分ける。24オクテットはMLDv1、28オクテット以上はMLDv2
4. 送信元がリンクローカルで、ホップリミット1とルーターアラートがあるか確認する
5. 端末側はWindowsの `netsh interface ipv6 show joins`、Linuxの `ip -6 maddr show` で参加グループを見る
6. 映像を止めてから参加情報が消えるまでの時間を測り、LLQTと照らし合わせる

## 戻し方

変更前のクエリア設定、ロバストネス変数、LLQIなどの値と、観察したクエリの内容・日時を記録します。問題が出たら一度に一つだけ戻し、保存して再起動、端末を再接続します。IPv6アドレスの取得、ping、映像・端末検出が戻ったことを確認し、参加情報が消えるまでの時間も測り直します。

## まとめ

- Listener QueryはICMPv6タイプ130で、クエリアが受信者を問い合わせる
- 一般クエリは全ノード宛、特定クエリはグループ宛で、送信元も指定できる
- Sフラグはルーターのタイマー更新を抑えるが、クエリア選出やホスト処理は抑えない
- 24オクテットと28オクテット以上でMLDv1とMLDv2を見分ける
- 変更前の値を記録し、戻した後に主要機能と離脱時間を再確認する

## 参考資料

- IETF「RFC 3810: Multicast Listener Discovery Version 2 (MLDv2) for IPv6」: [ページ](https://datatracker.ietf.org/doc/rfc3810/) (確認日: 2026-12-13)
- IETF「RFC 2710: Multicast Listener Discovery (MLD) for IPv6」: [ページ](https://datatracker.ietf.org/doc/rfc2710/) (確認日: 2026-12-13)
- IETF「RFC 4541: Considerations for IGMP and MLD Snooping Switches」: [ページ](https://datatracker.ietf.org/doc/rfc4541/) (確認日: 2026-12-13)
