---
layout: post
title: "IPv6のMLDを確認するチェックリスト"
description: "IPv6のマルチキャスト制御に使われるMLDの役割とスヌーピングの影響を整理し、設定前の確認項目、設定後の確認方法、元に戻す手順をまとめます。"
category: network
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-1037.svg
translation_key: router-ipv6-mld-checklist
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2FWi-Fi%20%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC%2F&ut=eyJwYWdlIjoidXJsIiwidHlwZSI6InRleHQiLCJjb2wiOjF9"
affiliate_advertiser: "楽天市場"
published: false
---

IPv6では、アドレス解決やルーターの発見、DHCPv6のやり取りにもマルチキャストが使われます。MLD（Multicast Listener Discovery）は、端末が「このグループを受信したい」とルーターやスイッチに伝えるための仕組みで、IPv4のIGMPに相当します。MLDスヌーピングを有効にすると、スイッチは必要なポートにだけマルチキャストを転送しますが、設定を誤るとIPv6そのものがつながらなくなります。IPv4側の考え方は[IGMPスヌーピングの確認](/sns-affiliate-loop/2026/12/12/router-igmp-snooping-checklist/)、ルーター広告の設定は[IPv6ルーター広告の確認](/sns-affiliate-loop/2026/12/12/router-ipv6-radvd-checklist/)、有線の機器構成は[ネットワークスイッチの選び方](/sns-affiliate-loop/2026/12/12/network-switch-selection-checklist/)も参考にしてください。

IPv6の近隣探索（NDP）では、ff02::1（全ノード）、ff02::2（全ルーター）、要請ノードアドレスなどが常時使われます。スヌーピングがこれらの受信報告を取りこぼすと、同じセグメント内の機器同士でも応答が返らなくなります。一方、スヌーピングがないスイッチではIPv6のマルチキャストが全ポートへ複製され、映像配信や端末検出が多い環境では帯域とWi-Fiの電波を無駄に消費します。

## 導入前の確認項目

設定を変える前に、次の項目を順に確認します。

| 確認項目 | 確認すること |
| --- | --- |
| IPv6で止まると困る機能 | インターネット接続、プリンター検出、映像配信、オンライン会議など、マルチキャストに依存する機能を書き出したか |
| 機器の対応 | ルーター・スイッチ・アクセスポイントの管理画面にMLDスヌーピングやIPv6マルチキャストの項目があり、ファームウェアの版も確認したか |
| 設定する場所 | VLANごとか機器全体か、ルーター・スイッチ・アクセスポイントのどこで有効にするかを決め、二重に設定していないか |
| クエリアの有無 | MLDクエリアを出す機器が決まっているか。ルーターが出せない構成で、スイッチ側のクエリアを有効にしたか |
| 未知のマルチキャストの扱い | ff02::1、ff02::2、要請ノードアドレス、DHCPv6関連のグループを落とさない設定になっているか |
| 戻し方 | 変更前の有効・無効、対象VLAN、未知グループの転送設定を記録し、元に戻す手順を決めているか |

MLDクエリアは、受信者がまだ参加しているかを定期的に問い合わせる役割です。これがないと参加情報が期限切れになり、映像が途中で止まったり、端末が見つからなくなったりします。ルーターがクエリアを出せる場合はそれを有効にし、出せない場合はスイッチ側の設定を確認します。名称や項目の位置は機種によって異なるため、管理画面のヘルプや取扱説明書で読み替えてください。

## 設定後の確認

保存したら、まず各端末がIPv6アドレスを取得できているか、ルーター（ゲートウェイ）へpingが通るかを見ます。次に参加グループを確認します。Windowsでは `netsh interface ipv6 show joins`、Linuxでは `ip -6 maddr show` で、端末が受信しているIPv6マルチキャストアドレスを一覧できます。全ノード宛の `ping -6 ff02::1%<インターフェース>` への応答は、近隣探索が生きているかの目安になります。

続いて、映像の再生、プリンターやスマート家電の検出、オンライン会議など、止まると困る機能を一つずつ試します。スイッチやルーターの管理画面にグループ一覧や受信者一覧があれば、視聴中の機器が参加者として表示されるかも確認します。表示は参加メッセージの後に更新されるため、空でも対象機器を再接続してから見直します。Wiresharkでは `icmpv6.type == 130 || icmpv6.type == 131 || icmpv6.type == 132 || icmpv6.type == 143` で、MLDの問い合わせと受信報告を追えます。

問題が出たら、変更は一度に一つだけ戻し、日時と設定値をメモします。元に戻すときは記録した値に戻して保存し、機器を再起動して端末を再接続した後、IPv6アドレスの取得と主要機能の両方を再確認します。未知のマルチキャストを全ポートへ流す設定がある機種では、一時的にそれを有効にすると、スヌーピングの取りこぼしが原因かを切り分けやすくなります。

関連する記事として、[IPv6のMLDプロキシを確認するチェックリスト](/sns-affiliate-loop/2026/12/12/router-ipv6-mld-proxy-checklist/)、[IPv6のMLDファストリーブを確認するチェックリスト](/sns-affiliate-loop/2026/12/12/router-ipv6-mld-fast-leave-checklist/)、[IPv6のMLDと重複アドレス検出（DAD）を確認するチェックリスト](/sns-affiliate-loop/2026/12/12/router-ipv6-mld-dad-checklist/)、[IPv4 over IPv6方式の違いを確認するチェックリスト](/sns-affiliate-loop/2026/12/13/ipv4-over-ipv6-method-checklist/)、[IPv6のIPsec（トランスポートモード）を確認するチェックリスト](/sns-affiliate-loop/2026/12/12/router-ipv6-ipsec-transport-checklist/)、[MLDスヌーピングの転送テーブルを確認するチェックリスト](/sns-affiliate-loop/2026/12/12/router-ipv6-mld-snooping-table-checklist/)も合わせて確認できます。

## まとめ

- IPv6は近隣探索やDHCPv6でもマルチキャストを使うため、MLDスヌーピングはIPv4のとき以上に慎重に扱う
- 設定する場所とクエリアの有無、未知マルチキャストの扱いを事前に決め、止まると困る機能を書き出す
- 変更は一つずつ行い、端末の参加グループと主要機能を確認して、記録した値に戻せるようにする

## 参考資料

- 消費者庁「景品表示法等」: [ページ](https://www.caa.go.jp/policies/policy/representation/fair_labeling/) (確認日: 2026-12-12)
- 厚生労働省「テレワークの適切な導入及び実施の推進のためのガイドライン」: [ページ](https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/koyou_roudou/roudoukijun/shigoto/guideline.html) (確認日: 2026-12-12)
