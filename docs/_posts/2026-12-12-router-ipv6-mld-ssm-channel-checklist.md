---
layout: post
title: "MLDv2のSSMチャンネル（S,G）の管理を確認するチェックリスト"
description: "SSMのチャンネル（S,G）がどの単位で作られ、INCLUDE/EXCLUDEの切り替えでどう変わるかを整理し、アプリを止めてもチャンネルが残る症状の原因と、Wireshark・端末・スイッチ・ルーターでの確認手順、戻し方をまとめます。"
category: network
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-50007.svg
translation_key: router-ipv6-mld-ssm-channel-checklist
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2FWi-Fi%20%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC%2F&ut=eyJwYWdlIjoidXJsIiwidHlwZSI6InRleHQiLCJjb2wiOjF9"
affiliate_advertiser: "楽天市場"
---

SSM（Source-Specific Multicast）では、送信元SとグループGの組（S,G）を「チャンネル」として受信します。参加と離脱が思ったように反映されないときは、どの層に状態が残っているかを見分けるのが近道です。SSMの基本は[MLDv2のSSMを確認するチェックリスト](/sns-affiliate-loop/2026/12/12/router-ipv6-mld-ssm-checklist/)、アドレスと(S,G)の対応は[MLDv2のSSMとマルチキャストアドレスの対応](/sns-affiliate-loop/2026/12/12/router-ipv6-mld-ssm-mapping-checklist/)、ルーター間の転送は[IPv6マルチキャストルーティングの確認](/sns-affiliate-loop/2026/12/12/router-ipv6-multicast-routing-checklist/)と合わせて読むとつながります。

## チャンネル（S,G）とは

チャンネルは、ユニキャストの送信元アドレスSとマルチキャストグループGの組です。同じGでもSが違えば別のチャンネルで、受信側の状態は「インターフェース＋G＋受信したい送信元のリスト」で管理されます。端末はMLDv2のレポートでこれを伝え、ルーターは（S,G）単位の転送エントリを作ります。スイッチはスヌーピングでGとポートを単位に覚えることが多く、Sまでは見ない機種もあります。

SSMでは（S,G）を直接使うため、ASMのような（*,G）は作りません。また、MLDの参加状態とPIMの転送状態は別物です。端末の参加が消えても、データが流れていればルーターの転送エントリはしばらく残ることがあり、逆に転送が止まっていても参加だけが残ることもあります。切り分けではこの2つを分けて確認します。

## INCLUDE/EXCLUDEの切り替え

ホストはグループごとに、モード（INCLUDE/EXCLUDE）と送信元リストを持ちます。レポートの主なレコード種別は次のとおりです。

| 種別 | 名前 | 意味 |
| --- | --- | --- |
| 1 | MODE_IS_INCLUDE | リストの送信元だけを受信 |
| 3 | CHANGE_TO_INCLUDE | INCLUDEモードへ変更 |
| 4 | CHANGE_TO_EXCLUDE | EXCLUDEモードへ変更 |
| 5 | ALLOW_NEW_SOURCES | リストの送信元を追加許可 |
| 6 | BLOCK_OLD_SOURCES | リストの送信元を遮断 |

SSM範囲ではEXCLUDEは使わず、SSM対応のルーターはMODE_IS_EXCLUDE（種別2）とCHANGE_TO_EXCLUDEを無視します（RFC 4604）。通常の切り替えはINCLUDE(S1)からINCLUDE(S2)で、S1をBLOCKしS2をALLOWするか、CHANGE_TO_INCLUDEで新しいリストを送ります。BLOCKを受けたルーターはグループ・送信元指定クエリを送り、他に受信者がいなければ（S,G）を消します。

同じ端末の同じグループに複数のアプリが参加している場合、OSはそれらを1つの状態にまとめて報告します。どれか1つがEXCLUDEで参加しているとまとめた結果もEXCLUDEになり、EXCLUDEの除外リストからINCLUDE側の送信元が外れる形になります。1つのアプリを閉じても、別のアプリやタブが同じGを握っていればチャンネルは残ります。

## チャンネルが残る症状

| 症状 | よくある原因 | 見る場所 |
| --- | --- | --- |
| アプリを閉じても（S,G）が残る | 別のアプリ・端末が同じGを受信中。EXCLUDEの参加が残っている | 端末の参加一覧、レポート |
| 前のSの映像が続く | BLOCKが届いていない。スイッチがMLDv1互換。PIMの転送状態が残っている | レポート種別、mroute |
| チャンネルを切り替えても受信できない | アプリが指定するSと実際の送信元が違う。送信元選択が別アドレス | S,Gの一致、RPF |
| 参加し直しても状態が変わらない | ソケットやバックグラウンドプロセスが残っている | プロセス、ソケット |
| 数分待つと自然に消える | グループメンバーシップ間隔（既定約260秒）のタイマー待ち | 経過時間 |

最後の受信者が離脱したときは、ルーターが送信元指定クエリを送り、応答がなければ（S,G）を消します。この待ち時間はLLQI（既定1秒）とロバストネス変数で決まり、既定ではおよそ2秒です。それでも残る場合は、タイマーではなく別の受信者か別の層の状態を疑います。

## 確認方法

変更前に、対象インターフェース、S、G、使っているアプリ、MLDのバージョン、SSM範囲、PIMのモード、タイマー値を記録します。

1. Wiresharkで `icmpv6.type == 143`（レポート）を追い、レコード種別と送信元リストを読む。`icmpv6.type == 130`（クエリ）ではNumber of Sourcesを確認する。MLDv1のDoneは種別132
2. 端末ではLinuxの `ip -6 maddr show`、Windowsの `netsh interface ipv6 show joins` で参加グループを見る。送信元の詳細はWiresharkや `/proc/net/igmp6` などで補う
3. スイッチでは `bridge mdb show`（Linux）や、機種のMLDスヌーピングテーブルでGとポートを見る
4. ルーターでは `show ipv6 mld groups detail`、`show ipv6 mroute`、`show ipv6 pim` に相当するコマンドで（S,G）と（*,G）の有無を見る（機種によって異なる）
5. 映像を止めてからエントリが消えるまでの時間を測り、既定の約260秒と比べる
6. 最後に実際に再生し、参加表示と受信の両方で確かめる

「pingは通るのに再生できない」ときは、Gのスコープ、Sの一致、RPF、SSM範囲の設定をこの順で切り分けます。

## 戻し方

変更は一度に一つだけ戻し、日時と設定値をメモします。まず映像アプリだけでなく、同じグループを使うタブやバックグラウンドプロセスをすべて終了し、参加が消えることを確認します。テスト用のEXCLUDE参加や確認スクリプトが残っていれば、それも片付けます。

そのうえで、MLDのバージョン、SSM範囲、PIMのモード、タイマーを記録した値に戻して保存し、必要なら機器を再起動します。参加が残っていても、アプリのソケットが生きていれば手で消してもすぐ作り直されるため、先にプロセスを止めるのが順序です。再起動後は、IPv6アドレスの取得、参加グループ、映像の再生を再確認し、レポートを再度キャプチャして種別と送信元が意図どおりかを見ます。設定のエクスポートができる機種では、変更前に取得しておくと切り分けが楽になります。

## まとめ

- チャンネルは（S,G）で、受信状態はインターフェース＋G＋送信元リストで管理される
- SSM範囲ではEXCLUDEは使わず、ルーターもEXCLUDEのレコードを無視する（RFC 4604）
- 切り替えはBLOCK/ALLOWかCHANGE_TO_INCLUDEで行い、BLOCK後は送信元指定クエリで残りの受信者を確認する
- チャンネルが残る原因は、別の受信者、EXCLUDEの参加、ソケットの残り、MLDとPIMの別々のタイマーに分けて考える
- 確認はレポート→端末→スイッチ→ルーターの順に行い、戻すときはアプリを止めてから設定を戻す

## 参考資料

- IETF「RFC 3810: Multicast Listener Discovery Version 2 (MLDv2) for IPv6」: [ページ](https://datatracker.ietf.org/doc/rfc3810/) (確認日: 2026-12-13)
- IETF「RFC 4604: Using IGMPv3 and MLDv2 for Source-Specific Multicast」: [ページ](https://datatracker.ietf.org/doc/rfc4604/) (確認日: 2026-12-13)
- IETF「RFC 4607: Source-Specific Multicast for IP」: [ページ](https://datatracker.ietf.org/doc/rfc4607/) (確認日: 2026-12-13)
- IETF「RFC 3678: Socket Interface Extensions for Multicast Source Filters」: [ページ](https://datatracker.ietf.org/doc/rfc3678/) (確認日: 2026-12-13)
