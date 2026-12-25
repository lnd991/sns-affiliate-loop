---
layout: post
title: "MLDv2のレポート抑制がSSMでどう働くかを確認するチェックリスト"
description: "レポート抑制の意味、MLDv2が原則行わない理由、応答遅延のランダム化、同じグループを複数インターフェースで受ける場合の扱い、確認手順と設定の戻し方を整理します。"
category: network
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-50124-router-ipv6-mld-ssm-suppress-checklist.svg
translation_key: router-ipv6-mld-ssm-suppress-checklist
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2FWi-Fi%20%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC%2F&ut=eyJwYWdlIjoidXJsIiwidHlwZSI6InRleHQiLCJjb2wiOjF9"
affiliate_advertiser: "楽天市場"
---

同じ(S,G)を受ける端末が2台あるのに片方のレポートしか見えないとき、レポート抑制を疑います。ただしMLDv2とSSMでは扱いがMLDv1と違います。基本は[IPv6のMLDを確認するチェックリスト](/sns-affiliate-loop/2026/12/12/router-ipv6-mld-checklist/)、抑制の概要は[IPv6のMLDレポート抑制を確認するチェックリスト](/sns-affiliate-loop/2026/12/12/router-ipv6-mld-report-suppression-checklist/)を参照してください。

## レポート抑制とは

MLDv1の端末は、Queryを受けるとグループごとにランダムな待ち時間を置き、期限が来たらレポートを送ります。待つ間に同じグループのレポートを別の端末が送ると、自分の送信を取りやめます。これがレポート抑制で、ルーターは「1台以上いるか」だけ知ればよいためリンク上のレポートがまとまります。MLDv2ではホスト側の抑制は廃止されました（RFC 3810 付録A.2）。クエリのSフラグはルーター向けの制御で、ホストの抑制とは別物です（RFC 3810 5.1.7）。

## MLDv2が原則しない理由

RFC 3810 付録A.2は、端末ごとの状態を追える可能性、ブリッジをまたぐと抑制が働かないこと、状態機械が簡単になること、複数レコードをまとめられることを挙げています。SSMではホストがINCLUDE(S)のように送信元を指定して参加し、同じGでも端末ごとに欲しい送信元が違うため、抑制すると情報が失われます。RFC 4604 2.2.1は、SSM対応ホストがMLDv1のレポートで自分のレポートを抑制することを禁止しています（攻撃者がSSM配信を妨害できるため）。

## 遅延とランダム化

抑制がなくても端末はすぐには送りません。Queryの最大応答コード（MRC）から最大応答遅延を計算し、その範囲でランダムに待ちます。全体QueryはQRI（既定10秒）、グループ・送信元指定QueryはLLQI（既定1秒）が基です。参加時の自発レポートは、初回の送信のあと、ロバストネス変数−1回（既定1回）を0〜1秒のランダムな間隔で再送します。

## 同じGを複数インターフェースで受けるとき

MLDv2のホストは、マルチキャストを受けるすべてのインターフェースでリスナー動作をします（RFC 3810 2章）。同じリンクに複数のインターフェースがつながっていても同様です。状態はインターフェースごとに管理され、一方のレポートが他方の送信を抑えることはありません。同じ(S,G)をWi-Fiと有線で参加すれば、それぞれのリンクにレポートが出ます。

## 確認方法

変更前に、対象インターフェース、G、S、アプリ、MLDのバージョン、スイッチの設定を記録します。

| 確認項目 | 見ること |
| --- | --- |
| レコード種別 | Listener Report（タイプ143）のレコード種別と送信元 |
| MRCとSフラグ | Query（タイプ130）の最大応答コード、送信元数、Sフラグ |
| MLDv1の混在 | MLDv1のレポート（131）やDone（132）がないか |
| 複数端末の参加 | 同じ(S,G)に2台で参加し、両方のレポートが出るか |
| スイッチの転送 | グループ一覧で両方のポートが出るか |

1. Wiresharkで `icmpv6.type == 143` を追い、レコード種別と送信元を読む
2. `icmpv6.type == 130` でMRC、送信元数、Sフラグを見る。v1ホストのレポート（131）やDone（132）がないかも見る（`icmpv6.type == 131` / `132`）
3. 同じ(S,G)に2台で参加し、両方のレポートを比べる。片方だけなら抑制ではなく参加方法やスヌーピングを疑う
4. `netsh interface ipv6 show joins` や `ip -6 maddr show` で端末の参加を確認する
5. スイッチのグループ一覧で両方のポートが出るか見て、映像も再生する

## 戻し方

変更前のMLDのバージョン、スヌーピング、抑制に関わる設定、対象VLAN、参加状態を控えます。問題が出たら一度に一つだけ戻し、日時と値をメモします。再起動して端末を再接続したら、IPv6アドレスの取得、参加グループ、映像の再生を再確認します。Wiresharkでレポートが元どおりかまで見ると安心です。

## まとめ

- レポート抑制はMLDv1の仕組みで、MLDv2はホスト側の抑制をしない
- SSMは端末ごとに送信元が違うため抑制で情報が失われ、SSM対応ホストはv1レポートでの抑制を禁止している
- 抑制がなくても、応答はMRC/LLQIの範囲でランダムに遅れる
- 抑制はインターフェース単位で、片方のレポートが見えないときは参加方法・バージョン・スヌーピングも分けて確認する

## 参考資料

- IETF「RFC 3810: Multicast Listener Discovery Version 2 (MLDv2) for IPv6」: [ページ](https://datatracker.ietf.org/doc/rfc3810/) (確認日: 2026-12-13)
- IETF「RFC 4604: Using IGMPv3 and MLDv2 for Source-Specific Multicast」: [ページ](https://datatracker.ietf.org/doc/rfc4604/) (確認日: 2026-12-13)
- IETF「RFC 4607: Source-Specific Multicast for IP」: [ページ](https://datatracker.ietf.org/doc/rfc4607/) (確認日: 2026-12-13)
