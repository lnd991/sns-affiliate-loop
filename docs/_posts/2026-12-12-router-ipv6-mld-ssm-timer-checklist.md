---
layout: post
title: "MLDv2のSSMでMALIとLLQIのタイマーを確認するチェックリスト"
description: "MLDv2のSSMで状態の寿命を決めるMALIとLLQIの意味、既定値、QRVとの関係、タイマーが更新される条件、期限切れで何が消えるか、確認方法と戻し方を整理します。"
category: network
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-50086-router-ipv6-mld-ssm-timer-checklist.svg
translation_key: router-ipv6-mld-ssm-timer-checklist
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2FWi-Fi%20%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC%2F&ut=eyJwYWdlIjoidXJsIiwidHlwZSI6InRleHQiLCJjb2wiOjF9"
affiliate_advertiser: "楽天市場"
---

SSMでチャンネルを切り替えたのに前の映像が残る、視聴をやめたのに（S,G）がなかなか消えない、といった症状は、MLDv2の2種類のタイマーのどちらが効いているかで見方が変わります。SSMの基本は[MLDv2のSSMを確認するチェックリスト](/sns-affiliate-loop/2026/12/12/router-ipv6-mld-ssm-checklist/)、状態が作られ消える流れは[MLDv2のSSMで（S,G）状態を確認するチェックリスト](/sns-affiliate-loop/2026/12/12/router-ipv6-mld-ssm-state-checklist/)、ロバストネス変数の詳細は[MLDv2のロバストネス変数とSSMの状態保持を確認するチェックリスト](/sns-affiliate-loop/2026/12/12/router-ipv6-mld-ssm-robustness-checklist/)とあわせて読むとつながります。

## MALIとLLQIとは

MLDv2のルーターやスイッチは、グループ（マルチキャストアドレス）単位と送信元単位で別々のタイマーを持ちます。

- **MALI（Multicast Address Listening Interval）**: グループ単位の状態を保持する時間。受信者からの報告が届くたびに延び、切れるとグループの状態が丸ごと消えます。
- **LLQI（Last Listener Query Interval）**: 最後の受信者が離れたかを確かめる特定クエリ（グループ固有・送信元固有）の再送間隔。待ち時間の合計はLLQIにロバストネス変数（RV）を掛けた値（Last Listener Query Time、LLQT）で決まります。

MALIが「まだ誰か聞いているか」を長期で見るのに対し、LLQIは「今いなくなったか」を短時間で確認する役割です。

## 既定値

| 項目 | 式 | 既定 |
| --- | --- | --- |
| ロバストネス変数（RV） | — | 2 |
| クエリ間隔（QI） | — | 125秒 |
| クエリ応答間隔（QRI） | — | 10秒 |
| MALI | RV×QI+QRI | 260秒 |
| LLQI | — | 1秒 |
| 送信元タイマー（LLQT） | RV×LLQI | 2秒 |

同じ「タイマー切れ」でも、2秒と260秒では桁が2つ違います。消えるまでの時間を測れば、どちらが効いているかはほぼ切り分けられます。

## QRVとの関係

クエリには、クエリアのRVを伝えるQRV（Querier's Robustness Variable）が3ビットで入ります。値は0〜7で、0は「未指定」を意味し、受け手は既定の2など自身の値を使います。8以上は表現できず0として送られます。MALIもLLQTもRVに比例するため、QRVを上げると両方のタイマーが延び、離脱の反映が遅れます。

QRVはクエリア同士の同期のための値で、端末がそれを使うかは実装によります。設定したRVが実際に効いているかは、キャプチャのQRVと、消えるまでの実測時間を突き合わせて確かめます。QIはQQIC、QRIとLLQIは最大応答コードとして、同じクエリに載ります。

## タイマーはこう更新される

- グループ宛の報告（現在状態・状態変化のどちらも）を受けると、グループタイマーはMALIにリセットされる
- 特定クエリを送ると、対象の送信元タイマーがLLQTにセットされる
- 特定クエリのSフラグが1のとき、それに応じた報告ではルーター側のタイマーを更新しない（再送で二重に延ばさないため）
- 同じグループに別の受信者がいれば、自分の報告が1回失われても、その人の応答で状態は保持される

## 期限切れで何が消えるか

| 切れるタイマー | 消えるもの |
| --- | --- |
| グループタイマー（MALI） | そのグループの受信者状態すべて（送信元リストごと）。転送エントリも外れる |
| 送信元タイマー（LLQT） | その（S,G）だけ。グループに他の送信元や受信者がいれば残る |

SSMのINCLUDEでは、送信元をリストから外すブロックの報告を受けると、ルーターは送信元固有クエリを送り、応答がなければLLQT（既定2秒）で（S,G）を消します。それでも残るなら、タイマーではなく別の受信者、スヌーピング、PIMの保持時間を疑います。

## 確認方法

1. 変更前に、対象インターフェース、S、G、RV・QI・LLQIの現在値、日時を記録する
2. Wiresharkで `icmpv6.type == 130` を追い、QRV、QQIC、最大応答コードを読む。`icmpv6.type == 143` で報告の種別と送信元リストを見る
3. 視聴を止め、端末の `ip -6 maddr show`、`/proc/net/igmp6`、ルーターの `show ipv6 mld groups detail` 相当で、参加情報が消えるまでの時間を測る
4. 約2秒なら送信元タイマー、約260秒ならグループタイマーが効いていると判断する
5. チャンネル切り替えと離脱を一つずつ試し、切り替えの遅さと途中停止のどちらが出るか切り分ける

## 戻し方

変更前のRV、QI、LLQIと対象インターフェースを控えます。問題が出たら一度に一つだけ戻し、保存して再起動、端末を再接続します。IPv6アドレスの取得、`ping -6 ff02::1%<インターフェース>`、参加グループ、再生と切り替えを再確認し、再度キャプチャしてQRVと（S,G）が元どおりかまで見ます。

## まとめ

- MALIはグループ単位、LLQIは最後の受信者を確かめる特定クエリの間隔
- 既定はMALI 260秒（RV×QI+QRI）、LLQI 1秒、送信元タイマー2秒（RV×LLQI）
- QRVは0〜7で、0は未指定、上げると両方のタイマーが延びる
- 報告でグループタイマー、特定クエリで送信元タイマーが更新される
- 消えるまでの時間が2秒か260秒かで、どちらのタイマーかを切り分けられる

## 参考資料

- IETF「RFC 3810: Multicast Listener Discovery Version 2 (MLDv2) for IPv6」: [ページ](https://datatracker.ietf.org/doc/rfc3810/) (確認日: 2026-12-13)
- IETF「RFC 4604: Using IGMPv3 and MLDv2 for Source-Specific Multicast」: [ページ](https://datatracker.ietf.org/doc/rfc4604/) (確認日: 2026-12-13)
- IETF「RFC 4607: Source-Specific Multicast for IP」: [ページ](https://datatracker.ietf.org/doc/rfc4607/) (確認日: 2026-12-13)
- IETF「RFC 6636: Tuning the Behavior of IGMP and MLD for Routers in Mobile and Wireless Networks」: [ページ](https://datatracker.ietf.org/doc/rfc6636/) (確認日: 2026-12-13)
- Linux Kernel「IP Sysctl」: [ページ](https://www.kernel.org/doc/html/latest/networking/ip-sysctl.html) (確認日: 2026-12-13)
