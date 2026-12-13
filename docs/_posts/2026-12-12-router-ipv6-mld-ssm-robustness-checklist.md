---
layout: post
title: MLDv2のロバストネス変数とSSMの状態保持を確認するチェックリスト
description: MLDv2のロバストネス変数の意味と既定値2、QRVとの関係、再送間隔、SSMの状態が保持される時間、変更時の注意、確認手順、戻し方を整理します。
category: network
date: "2026-12-12 00:00:00 +0900"
image: /assets/img/post-50056-router-ipv6-mld-ssm-robustness-checklist.svg
translation_key: router-ipv6-mld-ssm-robustness-checklist
sponsor_unit: flets728
affiliate: true
affiliate_link: "https://rpx.a8.net/xxxxxxxx"
affiliate_advertiser: GMOとくとくBB光アクセス
affiliate_variant: fg2
affiliate_label: とくとくBB光 mini 公式サイトで確認する
head_cta_text: 詳細・申し込みはこちら →
head_cta_variant: variant_a
---




SSMでチャンネルを切り替えても前の映像が残る、逆に1回の取りこぼしで再生が止まる、といった症状は、MLDv2のロバストネス変数（RV）が関係していることがあります。RVは再送回数の基準であると同時に、状態を保持するタイマーの式に入るため、SSMの（S,G）の寿命に直接影響します。SSMの基本は[MLDv2のSSMの確認](/sns-affiliate-loop/2026/12/12/router-ipv6-mld-ssm-checklist/)、送信元固有クエリは[MLDv2クエリとSSMの確認](/sns-affiliate-loop/2026/12/12/router-ipv6-mld-ssm-query-checklist/)、RV単体の詳細は[MLDのロバストネス変数の確認](/sns-affiliate-loop/2026/12/12/router-ipv6-mld-robustness-checklist/)、用語は[IPv6のMLDの確認](/sns-affiliate-loop/2026/12/12/router-ipv6-mld-checklist/)とあわせて読むとつながります。

## ロバストネス変数とは

MLDv2は、参加・離脱のレポートや特定のクエリを1回で終えず、ロスを想定して複数回送ります。その回数の基準がRVです。RFC 3810では「RV-1回のパケットロスに耐える」と説明され、既定値は2です。既定では1回の取りこぼしは再送でカバーできますが、2回続けて失われると状態がずれます。0は禁止、1は推奨されません。

## 既定値と関係するタイマー

| 項目 | 既定値 | 意味 |
| --- | --- | --- |
| ロバストネス変数（RV） | 2 | 再送回数と待ち時間の基準 |
| クエリ間隔（QI） | 125秒 | 定期的な一般クエリの間隔 |
| クエリ応答間隔（QRI） | 10秒 | 端末が応答を分散させる最大時間 |
| マルチキャストアドレス受信間隔（MALI） | RV×QI+QRI（260秒） | 報告が途絶えてから状態が消えるまで |
| 最後の受信者向けクエリ間隔（LLQI） | 1秒 | 特定クエリの再送間隔 |
| 最後の受信者向けタイムアウト | RV×LLQI（2秒） | 応答がなければ状態を落とすまで |

再送間隔は一律ではありません。定期的な一般クエリは125秒ごとに1回で再送されませんが、起動時はQI/4間隔でRV回、グループ固有・送信元固有クエリは1秒間隔でRV回送られます。RVを上げると効くのは主に後者で、MALIはQIと掛け算で効きます。

## QRVとの関係

クエリにはクエリアのRVを伝えるQRVが3ビットで入ります。0〜7の値で、0は「未指定」を意味し、受け手は既定の2や自身の設定値を使います。8以上は表現できず0として送られます。QRVはクエリア間の同期用で、端末がどちらを使うかは実装によります。SSMの送信元固有クエリへの応答では、QRVと端末自身のRVを別々に記録します。

## SSMで状態が保持される時間

ルーターやスイッチは（S,G）ごとに状態とタイマーを持ち、レポートが届くたびに更新されます。報告が途絶えるとMALI（既定260秒）で消え、最後の受信者向けクエリに応答がなければRV×LLQI（既定2秒）で落ちます。

- RVを上げる: ロスに強いが、離脱後の（S,G）が残って前のチャンネルが流れ続け、切り替えが遅く感じる
- RVを下げる: 離脱は早いが、レポートが1回失われただけで（S,G）が消え、再生中でも転送が止まることがある
- MLDv1のクエリアが混在する: 互換モードで送信元リストが運ばれず、SSMが実質ASM扱いになる

## 変更するときの注意

- 変更は一度に一つ。RVとQIを同時に変えると、どちらが効いたか分からなくなる
- 安定した有線なら2のまま。ロスの多い無線では3程度を検討し、1はロスがほぼないと確認できた場合だけにする
- QRVは最大7。8以上を設定すると0として送られる
- クエリア側か端末側か、インターフェースやVLANも記録する
- ファストリーブやスヌーピングと組み合わさると効果が変わる。MLDは制御用で、映像そのものの欠けは直らない

## 確認方法

1. 変更前に現在値を読む。ルーターの管理画面、またはLinux系なら `sysctl net.ipv6.conf.<インターフェース名>.mld_qrv`（既定は2）で確認し、QI・LLQIとあわせて控える
2. Wiresharkで `icmpv6.type == 130` を追い、QRV、QQIC、最大応答コードを読む。`icmpv6.type == 143` でレポートの種別と送信元リストを見る
3. 映像を止め、`ip -6 maddr show`、`/proc/net/igmp6`、ルーターの `show ipv6 mld groups` 相当で、参加情報が消えるまでの時間を測る
4. SSMのチャンネル切り替えと離脱を一つずつ試し、切り替えの遅さと途中停止のどちらが出るか切り分ける

## 戻し方

変更前のRV、QI、QRV、対象インターフェース、日時を記録します。問題が出たら一つずつ戻し、まずRVを2に、次にQIを元に戻します。保存して再起動し、端末を再接続して、IPv6アドレスの取得、`ping -6 ff02::1%<インターフェース>`、参加グループ、再生と切り替えを再確認します。再度キャプチャし、QRVと（S,G）が元どおりかまで見ておくと再発を防げます。

## まとめ

- ロバストネス変数は再送回数とタイマーの基準で、既定は2、0は禁止、1は非推奨
- MALIはRV×QI+QRI（既定260秒）、最後の受信者向けはRV×LLQI（既定2秒）
- 定期的な一般クエリは再送されず、再送されるのは起動時と特定クエリ
- QRVは0〜7で、0は未指定、8以上は0として送られる
- RVを上げるとSSMの離脱が遅れ、下げると1回のロスで（S,G）が消えやすい
- 変更前の値を記録し、一つずつ戻してから再生と切り替えを再確認する

## 参考資料

- IETF「RFC 3810: Multicast Listener Discovery Version 2 (MLDv2) for IPv6」: [ページ](https://datatracker.ietf.org/doc/rfc3810/) (確認日: 2026-12-13)
- IETF「RFC 4604: Using IGMPv3 and MLDv2 for Source-Specific Multicast」: [ページ](https://datatracker.ietf.org/doc/rfc4604/) (確認日: 2026-12-13)
- IETF「RFC 4607: Source-Specific Multicast for IP」: [ページ](https://datatracker.ietf.org/doc/rfc4607/) (確認日: 2026-12-13)
- IETF「RFC 6636: Tuning the Behavior of IGMP and MLD for Routers in Mobile and Wireless Networks」: [ページ](https://datatracker.ietf.org/doc/rfc6636/) (確認日: 2026-12-13)
- Linux Kernel「IP Sysctl」: [ページ](https://www.kernel.org/doc/html/latest/networking/ip-sysctl.html) (確認日: 2026-12-13)
