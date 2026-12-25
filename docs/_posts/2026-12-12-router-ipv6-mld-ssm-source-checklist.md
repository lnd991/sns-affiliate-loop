---
layout: post
title: "MLDv2のSSM送信元指定を確認するチェックリスト"
description: "MLDv2レポートの送信元リストの意味とINCLUDE/EXCLUDEの読み方、送信元アドレスが変わったときに参加が一致しなくなる原因、Sフラグとの関係、Wiresharkや端末・ルーターでの確認手順、設定を戻すときの注意点を整理します。"
category: network
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-50019-router-ipv6-mld-ssm-source-checklist.svg
translation_key: router-ipv6-mld-ssm-source-checklist
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2FWi-Fi%20%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC%2F&ut=eyJwYWdlIjoidXJsIiwidHlwZSI6InRleHQiLCJjb2wiOjF9"
affiliate_advertiser: "楽天市場"
---

SSM（Source-Specific Multicast）で映像が再生できないとき、グループへの参加自体はできているのに「指定した送信元」だけが実際の送信元とずれていることがあります。ここでは送信元指定の読み方と、送信元アドレスが変わった場合の確認に絞って整理します。SSMの基本は[MLDv2のSSMを確認するチェックリスト](/sns-affiliate-loop/2026/12/12/router-ipv6-mld-ssm-checklist/)、チャンネル状態の残り方は[MLDv2のSSMチャンネル（S,G）の管理を確認するチェックリスト](/sns-affiliate-loop/2026/12/12/router-ipv6-mld-ssm-channel-checklist/)、ルーター間の転送は[IPv6マルチキャストルーティングの確認](/sns-affiliate-loop/2026/12/12/router-ipv6-multicast-routing-checklist/)と合わせて読むとつながります。

## 確認項目

| 確認項目 | 確認すること |
| --- | --- |
| 送信元リスト | INCLUDE/EXCLUDE のどちらで、どの送信元が入っているか |
| 送信元が変わる場合 | DHCPv6やSLAACで端末のアドレスが変わっていないか |
| Sフラグ | クエリ単位の1ビットで、0なら送信元タイマーを更新することを理解しているか |
| 確認方法 | Wireshark・端末・ルーターで同じ (S,G) を見ているか |
| 戻し方 | 変更前の値を控え、戻した後に参加状態を確認できるか |

## 送信元リストの意味

ホストは「インターフェース＋グループ」ごとに、フィルタモードと送信元リストを持ちます（RFC 3810）。このリストに入るのは、受信したいマルチキャストの送信元アドレスです。MLDメッセージのIPv6ヘッダーに入る送信元アドレス（通常はリンクローカルアドレス）とは別物なので、Wiresharkで両方を混同しないようにします。

- **INCLUDE**: リストの送信元だけを受信する。空なら「受信しない」
- **EXCLUDE**: リストの送信元を除いてすべて受信する。空なら「すべて受信」

SSMではINCLUDEを使い、SSM範囲（ff3x::/32）ではホストはEXCLUDEを使わず、ルーターもEXCLUDEのレコードを無視します（RFC 4604）。レポートにはモードそのもの（MODE_IS_INCLUDEなど）に加え、送信元の追加許可（ALLOW_NEW_SOURCES）や遮断（BLOCK_OLD_SOURCES）が入ります。同じグループに複数のアプリが参加していると、OSはそれらをまとめて1つのリストとして報告するため、1つ閉じてもリストは残ることがあります。

## 送信元アドレスが変わる場合

送信元Sは固定とは限りません。次のような変化で、アプリが覚えているSと実際の送信元がずれます。

- サーバーのプレフィックスが変わる（プレフィックス委任の更新、回線の再接続）
- サーバーが再起動して複数のアドレスから送るようになる（グローバルとリンクローカル、IPv4とIPv6の併用）
- フェイルオーバーやCDNで別のアドレスから配信される
- VPNや別インターフェースを経由して、送信元が意図と違うアドレスになる

送信側も宛先に応じて使う送信元アドレスを選びます（RFC 6724）。受信側が古いSをINCLUDEしたままだと、参加は出ているのにデータが届きません。逆に、ルーターのRPFチェックはSが実際に到達できる経路かを見るため、Sが変われば転送経路も変わります。「pingは通るのに再生できない」ときは、まずSの一致を疑います。

## Sフラグとの関係

Sフラグ（Suppress Router-Side Processing）はクエリ単位の1ビットで、ルーター側のタイマー更新を抑えるためのものです。送信元指定クエリでは、Sフラグが0のときにクエリに含まれる各送信元のタイマーを更新し、1のときは更新しません。ホストの送信元リストを書き換えるものではありません。Sフラグが1だから「送信元が抑止された」と解釈せず、リストの中身と実際の送信元を別々に確認します。

## 確認方法

変更前に、S、G、対象インターフェース、使うアプリ、MLDのバージョン、SSM範囲、PIMのモードを記録します。

1. Wiresharkで `icmpv6.type == 143` を追い、レコード種別とNumber of Sources、各送信元アドレスを読む
2. データパケットの `ipv6.src` と `ipv6.dst` を見て、実際のSとGがレポートの指定と一致するか比べる
3. クエリ（`icmpv6.type == 130`）でNumber of SourcesとSフラグを確認する
4. 端末ではWindowsの `netsh interface ipv6 show joins`、Linuxの `ip -6 maddr show` で参加を確認する（送信元の詳細はキャプチャや `/proc/net/igmp6` で補う）
5. ルーターでは `show ipv6 mld groups detail`、`show ipv6 mroute`、`show ipv6 pim`、`show ipv6 rpf <S>` に相当するコマンドで（S,G）とSへの経路を見る（機種によって異なる）
6. 最後に実際の映像を再生し、参加表示と受信の両方で確かめる

## 戻し方

変更は一度に一つだけ戻し、日時と設定値をメモします。Sが変わったことが原因なら、ルーターの設定ではなくアプリ側の参加先（S,G）や設定ファイルを更新するのが先です。同じグループを使うタブやバックグラウンドプロセスをすべて終了して参加が消えるのを確認してから、MLDのバージョン、SSM範囲、PIMのモードを記録した値に戻します。

保存後は機器を再起動し、IPv6アドレスの取得、参加グループ、映像の再生を再確認します。レポートを再度キャプチャし、送信元リストが意図したSだけになっているかまで見ておくと、同じ症状の再発を防げます。

関連する記事として、[MLDv2のSSMとMTUを確認するチェックリスト](/sns-affiliate-loop/2026/12/12/router-ipv6-mld-ssm-mtu-checklist/)、[MLDv2の送信元固有クエリとSSMの応答条件を確認するチェックリスト](/sns-affiliate-loop/2026/12/12/router-ipv6-mld-ssm-source-specific-checklist/)、[MLDv2のリスナー報告をSSMで確認するチェックリスト](/sns-affiliate-loop/2026/12/12/router-ipv6-mld-ssm-listener-checklist/)、[MLDv2レポートの送信元アドレス選択を確認するチェックリスト](/sns-affiliate-loop/2026/12/12/router-ipv6-mld-ssm-address-selection-checklist/)も合わせて確認できます。

## まとめ

- 送信元リストは「受信したいマルチキャスト送信元」で、MLDメッセージ自身の送信元アドレスとは別物
- SSMではINCLUDEを使い、EXCLUDEはルーターにも無視される（RFC 4604）
- プレフィックス変更、サーバー再起動、CDN、VPNでSは変わり、古いSのINCLUDEは届かなくなる
- Sフラグはルーター側のタイマー制御で、送信元リストを書き換えるものではない
- 確認はレポートと実データのSを突き合わせ、戻すときはアプリの参加先を先に直す

## 参考資料

- IETF「RFC 3810: Multicast Listener Discovery Version 2 (MLDv2) for IPv6」: [ページ](https://datatracker.ietf.org/doc/rfc3810/) (確認日: 2026-12-13)
- IETF「RFC 4604: Using IGMPv3 and MLDv2 for Source-Specific Multicast」: [ページ](https://datatracker.ietf.org/doc/rfc4604/) (確認日: 2026-12-13)
- IETF「RFC 4607: Source-Specific Multicast for IP」: [ページ](https://datatracker.ietf.org/doc/rfc4607/) (確認日: 2026-12-13)
- IETF「RFC 6724: Default Address Selection for Internet Protocol Version 6 (IPv6)」: [ページ](https://datatracker.ietf.org/doc/rfc6724/) (確認日: 2026-12-13)
