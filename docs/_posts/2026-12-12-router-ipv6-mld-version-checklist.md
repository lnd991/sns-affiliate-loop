---
layout: post
title: IPv6のMLDバージョン（MLDv1・MLDv2）を確認するチェックリスト
description: IPv6のマルチキャスト管理に使うMLDv1とMLDv2の違い、混在環境での互換動作とフォールバック、クエリアと端末の組み合わせ、バージョンの確認方法、元に戻す手順を整理します。
category: network
date: "2026-12-12 00:00:00 +0900"
image: /assets/img/post-1398.svg
translation_key: router-ipv6-mld-version-checklist
sponsor_unit: flets728
affiliate: true
affiliate_link: "https://rpx.a8.net/xxxxxxxx"
affiliate_advertiser: GMOとくとくBB光アクセス
affiliate_variant: fg2
affiliate_label: とくとくBB光 mini 公式サイトで確認する
head_cta_text: 料金プランを比較する →
head_cta_variant: variant_c
---




IPv6のマルチキャスト受信を管理するMLDには、MLDv1（RFC 2710）とMLDv2（RFC 3810）の2つのバージョンがあります。家庭内の機器では自動で選ばれることが多く、普段は意識しませんが、ルーターやスイッチの管理画面に「MLD Version」の項目があると、切り替えで映像配信や端末検出が変わる可能性があります。ここでは、両者の違い、混在したときの動き、確認方法、戻し方を整理します。基本の用語は[IPv6のMLDを確認するチェックリスト](/sns-affiliate-loop/2026/12/12/router-ipv6-mld-checklist/)、問い合わせ役の設定は[IPv6のMLDクエリアを確認するチェックリスト](/sns-affiliate-loop/2026/12/12/router-ipv6-mld-querier-checklist/)、スイッチ側は[IPv6のMLDスヌーピングを有効にする前の確認チェックリスト](/sns-affiliate-loop/2026/12/12/router-ipv6-mld-snooping-checklist/)も参考にしてください。

## MLDv1とMLDv2の違い

| 項目 | MLDv1 | MLDv2 |
| --- | --- | --- |
| 仕様 | RFC 2710 | RFC 3810 |
| 問い合わせ | ICMPv6タイプ130 | タイプ130（同じ番号だが中身が拡張） |
| 受信報告 | タイプ131（Report） | タイプ143（Version 2 Report） |
| 離脱 | タイプ132（Done） | Doneなし（Report内の「除外」で表現） |
| 送信元の指定 | できない | できる（特定の送信元だけ受信するSSMに対応） |
| 報告の抑制 | 他の端末の報告を聞くと自分の報告を止める | 抑制しない |

MLDv1は「このグループを受けたい」という単純な参加表明です。MLDv2はグループごとに「この送信元は受信する・しない」を記録できるため、同じグループを使うアプリが増えても無駄なトラフィックを減らせます。ストリーミングや監視カメラなど、送信元が決まっている配信ではMLDv2が有利です。

## 互換性とフォールバック

同じリンクに両方のバージョンが混ざっても、通常は通信が止まりません。決め手はクエリア（問い合わせを出す機器）のバージョンです。

- MLDv2の端末は、MLDv1のクエリアからの問い合わせを受けると、一定時間MLDv1互換モードに戻り、タイプ131で応答します。この待機時間は「ロバスト性変数×問い合わせ間隔＋応答間隔」で計算され、既定値では約260秒です。
- MLDv1の端末は、MLDv2のクエリアからの問い合わせもMLDv1形式として解釈して応答します。
- MLDv2のクエリアは、MLDv1の端末がいる環境でも動作しますが、SSMのようなv2の機能は生かせません。

つまり、全体をv1にすると「動くが機能は減る」、全体をv2にしても古い端末が1台あればその端末向けの互換動作が残ります。バージョンを変える目的を「問題の切り分け」か「機能を使いたい」かに分けて考えると判断しやすくなります。

## クエリアと端末の組み合わせ

| クエリア | 端末 | おおよその動き |
| --- | --- | --- |
| MLDv2 | MLDv2 | 本来の動作。SSMも利用可能 |
| MLDv2 | MLDv1 | v1端末はv1報告で参加。v2特有の機能は使えない |
| MLDv1 | MLDv2 | v2端末は互換モードへ。約260秒はv1として動作 |
| MLDv1 | MLDv1 | 最も古い組み合わせ。報告抑制やDoneによる切断の影響が出やすい |

## 確認項目

| 確認項目 | 確認すること |
| --- | --- |
| 現在のバージョン | ルーター・スイッチの設定値と、端末が実際に送っている報告のタイプ |
| 古い端末の有無 | 古いスマート家電、プリンター、ゲーム機など、v1しか出さない機器があるか |
| 使いたい機能 | SSMや映像配信など、v2が必要な機能を使う予定があるか |
| 止まると困る機能 | 端末検出、プリンター、会議アプリなど、変更後に必ず試す機能を書き出したか |
| 戻し方 | 変更前のバージョン設定と対象インターフェース・VLANを記録したか |

## 確認方法

1. 管理画面で、MLDスヌーピングやクエリアの項目にあるバージョン（v1／v2／自動）を確認する。
2. Wiresharkで `icmpv6.type == 130 || icmpv6.type == 131 || icmpv6.type == 132 || icmpv6.type == 143` を追う。131や132が目立てばv1、143が主体ならv2です。
3. 問い合わせのパケットを開き、v2形式の問い合わせかどうか（送信元リストの項目があるか）を見る。
4. 端末側はWindowsの `netsh interface ipv6 show joins`、Linuxの `ip -6 maddr show` で参加グループを一覧する。
5. 映像再生、プリンター検出、会議アプリを一つずつ試し、変更前と同じように動くか確認する。

Linuxでは `net.ipv6.conf.<インターフェース>.force_mld_version` で強制的にバージョンを固定でき、0が自動、1または2が固定です。検証時だけ一時的に変え、確認後に戻します。

## 戻し方

変更前のバージョン設定（自動／v1／v2）、対象インターフェースやVLAN、確認した機能を記録します。問題が出たら、日時と設定値をメモし、変更を一つずつ戻します。保存後に機器を再起動し、端末を再接続して、IPv6アドレスの取得、参加グループ、主要機能の3点を再確認します。Wiresharkの記録を残しておくと、戻した後に報告タイプが元へ戻ったかを比べられます。

## まとめ

- MLDv1は単純な参加表明、MLDv2は送信元を指定でき、SSMに向く
- 混在環境ではクエリアのバージョンが決め手で、v2端末はv1クエリアに合わせて約260秒互換モードになる
- バージョン項目を変える前に、古い端末の有無と使いたい機能を整理する
- Wiresharkの報告タイプ（131・132・143）と端末の参加グループで実際の動作を確認する
- 変更前の値を記録し、一つずつ戻して主要機能を再確認する

## 参考資料

- IETF「RFC 2710: Multicast Listener Discovery (MLD) for IPv6」: [ページ](https://datatracker.ietf.org/doc/rfc2710/) (確認日: 2026-12-13)
- IETF「RFC 3810: Multicast Listener Discovery Version 2 (MLDv2) for IPv6」: [ページ](https://datatracker.ietf.org/doc/rfc3810/) (確認日: 2026-12-13)
- IETF「RFC 4604: Using IGMPv3 and MLDv2 for Source-Specific Multicast」: [ページ](https://datatracker.ietf.org/doc/rfc4604/) (確認日: 2026-12-13)
- IETF「RFC 4541: Considerations for IGMP and MLD Snooping Switches」: [ページ](https://datatracker.ietf.org/doc/rfc4541/) (確認日: 2026-12-13)
