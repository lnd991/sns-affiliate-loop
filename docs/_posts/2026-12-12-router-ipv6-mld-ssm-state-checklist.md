---
layout: post
title: "MLDv2のSSMで（S,G）状態がどう作られ消えるかを確認するチェックリスト"
description: "SSMの（S,G）状態がホスト・スイッチ・ルーター・PIMのどこに作られ、レポートで作られクエリと応答で保持され、どのタイマーで消えるのかを整理します。確認コマンドと戻し方もまとめます。"
category: network
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-50079-router-ipv6-mld-ssm-state-checklist.svg
translation_key: router-ipv6-mld-ssm-state-checklist
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2FWi-Fi%20%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC%2F&ut=eyJwYWdlIjoidXJsIiwidHlwZSI6InRleHQiLCJjb2wiOjF9"
affiliate_advertiser: "楽天市場"
---

SSM（Source-Specific Multicast）で映像が急に止まる、または視聴をやめたのにルーターの転送がしばらく続く、といった症状は「（S,G）の状態がどの層で作られ、いつ消えるか」を知ると切り分けやすくなります。基本用語は[MLDv2のSSMを確認するチェックリスト](/sns-affiliate-loop/2026/12/12/router-ipv6-mld-ssm-checklist/)、送信元の指定は[MLDv2のSSM送信元指定を確認するチェックリスト](/sns-affiliate-loop/2026/12/12/router-ipv6-mld-ssm-source-checklist/)、ルーター間の転送は[IPv6マルチキャストルーティングの確認](/sns-affiliate-loop/2026/12/12/router-ipv6-multicast-routing-checklist/)と合わせて読むとつながります。

## 「状態」とは何か

（S,G）の状態は1か所ではなく、層ごとに別々に存在します。

| 層 | 状態の単位 | 主な持ち主 |
| --- | --- | --- |
| ホスト | インターフェース＋G＋送信元リスト（INCLUDE/EXCLUDEとタイマー） | PC・スマートフォン・STB |
| スヌーピングスイッチ | G（機種によってはSも）＋ポート | L2スイッチ |
| ルーターのMLD | インターフェース＋G＋送信元リスト | クエリア |
| PIM | （S,G）または（*,G）の転送エントリ | マルチキャストルーター |

MLDの参加状態とPIMの転送状態は別物で、それぞれにタイマーがあります。「アプリを閉じたのに残る」ときは、どの層の状態が残っているのかを分けて見ます。

## 報告で作られる

状態は、ホストが参加した時点でホスト側に作られ、すぐにMLDv2レポート（ICMPv6タイプ143）で通知されます。ルーターはレポートを受けて受信者リストを作り、スイッチはスヌーピングでポートを覚えます。SSMではINCLUDEのレコードが中心で、ALLOW_NEW_SOURCESやMODE_IS_INCLUDEが（S,G）を追加します。SSM範囲ではEXCLUDEは使われず、対応ルーターも無視します（RFC 4604）。

同じGに複数のアプリや端末が参加していれば、状態は1つにまとめられます。1つ閉じても、別の参加者がいれば（S,G）は消えません。

## クエリで保持される

クエリアは既定で約125秒ごとに一般クエリ（タイプ130）を送り、ホストは応答時間内にレポートを返します。この応答でルーター側のグループタイマーが更新され、状態が保持されます。つまり「クエリが状態を直接保持する」のではなく、クエリ→応答→タイマー更新という流れで保持されます。

送信元指定クエリでは、Sフラグが0なら送信元のタイマーを更新し、1なら更新しません。Sフラグはルーター側の処理を抑える1ビットで、ホストの送信元リストを書き換えるものではありません。

## タイマーで消える

最後の応答がなくなると、各層のタイマー切れで状態が消えます。代表的な既定値は次のとおりです（機器や設定で変えられます）。

| 項目 | 既定の目安 |
| --- | --- |
| グループメンバーシップ間隔（GMI） | 260秒（クエリ間隔125秒×ロバストネス2＋応答間隔10秒） |
| 送信元タイマー（LLQI） | 約2秒（LLQI 1秒×ロバストネス） |
| 旧バージョンのクエリア検出 | 260秒（MLDv1クエリを受けると互換動作になる） |
| PIMのJoin/Prune保持時間 | 210秒（RFC 7761の既定値） |
| スヌーピングのグループタイマー | 機種による（GMI相当が多い） |

PIMの（S,G）はデータが流れている間は残りやすく、MLDの参加が消えてもしばらく転送が続くことがあります。逆に、参加が残っていてもRPFチェックで落ちれば転送されません。

## PIMとの関係

MLDで受信者が確認されると、ルーターはPIMで（S,G）のJoinを上流へ送ります。SSMはRPを必要とせず、送信元への経路（RPF）に沿ってツリーを作ります。受信者がいなくなるとPruneが送られ、Join/Pruneの保持時間が過ぎて状態が消えます。データが流れ続けている間は、トラフィックによって状態が維持される点がMLDと異なります。

## 確認方法

変更前に、対象インターフェース、S、G、アプリ、MLDのバージョン、SSM範囲、PIMのモード、タイマー設定を記録します。

1. Wiresharkで `icmpv6.type == 143` を追い、レコード種別と送信元リストを読む
2. `icmpv6.type == 130` でクエリのNumber of SourcesとSフラグを見る
3. 端末ではLinuxの `ip -6 maddr show`、Windowsの `netsh interface ipv6 show joins` で参加を確認する（送信元の詳細は `/proc/net/igmp6` やキャプチャで補う）
4. スイッチでは `bridge mdb show` などでGとポートを見る
5. ルーターでは `show ipv6 mld groups detail`、`show ipv6 mroute`、`show ipv6 pim` に相当するコマンドで（S,G）と（*,G）を見る（機種によって異なる）
6. 視聴を止めてからエントリが消えるまでの時間を測り、既定の約260秒と比べる
7. 実際に再生し、参加表示と受信の両方で確かめる

## 戻し方

変更は一度に一つだけ戻し、日時と設定値をメモします。まず同じグループを使うタブやバックグラウンドプロセスを終了し、参加が消えることを確認します。そのうえで、MLDのバージョン、SSM範囲、PIMのモード、タイマーを記録した値に戻して保存し、必要なら機器を再起動します。

再起動後は、IPv6アドレスの取得、参加グループ、映像の再生を再確認し、レポートを再度キャプチャして種別と送信元が意図どおりかを見ます。設定のエクスポートができる機種では、変更前に取得しておくと切り分けが楽です。

## まとめ

- （S,G）の状態はホスト・スイッチ・MLD・PIMで別々に管理され、タイマーも別
- 状態は参加時のレポートで作られ、クエリへの応答でルーター側のタイマーが更新される
- 応答がなくなるとGMI（既定260秒）などで消え、PIMはJoin/Pruneの保持時間で消える
- 送信元指定クエリのSフラグはタイマー更新の抑止で、リストを書き換えるものではない
- 確認はレポート→端末→スイッチ→ルーターの順に行い、戻すときはプロセスを止めてから設定を戻す

## 参考資料

- IETF「RFC 3810: Multicast Listener Discovery Version 2 (MLDv2) for IPv6」: [ページ](https://datatracker.ietf.org/doc/rfc3810/) (確認日: 2026-12-13)
- IETF「RFC 4604: Using Internet Group Management Protocol Version 3 (IGMPv3) and Multicast Listener Discovery Protocol Version 2 (MLDv2) for Source-Specific Multicast」: [ページ](https://datatracker.ietf.org/doc/rfc4604/) (確認日: 2026-12-13)
- IETF「RFC 4607: Source-Specific Multicast for IP」: [ページ](https://datatracker.ietf.org/doc/rfc4607/) (確認日: 2026-12-13)
- IETF「RFC 7761: Protocol Independent Multicast - Sparse Mode (PIM-SM)」: [ページ](https://datatracker.ietf.org/doc/rfc7761/) (確認日: 2026-12-13)
- IETF「RFC 4541: Considerations for IGMP and MLD Snooping Switches」: [ページ](https://datatracker.ietf.org/doc/rfc4541/) (確認日: 2026-12-13)
