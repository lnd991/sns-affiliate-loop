---
layout: post
title: "IPv6のMLDスヌーピングを有効にする前の確認チェックリスト"
description: "MLDスヌーピングの仕組みとスイッチでの役割、MLDクエリアとの関係、有効にしたときの副作用、端末がマルチキャストを受けられているかの確認方法、元に戻す手順を整理します。"
category: network
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-1379.svg
translation_key: router-ipv6-mld-snooping-checklist
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2FWi-Fi%20%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC%2F&ut=eyJwYWdlIjoidXJsIiwidHlwZSI6InRleHQiLCJjb2wiOjF9"
affiliate_advertiser: "楽天市場"
published: false
---

IPv6のマルチキャストを扱うスイッチには「MLD Snooping」という項目があります。有効にすると不要な複製を減らせる一方、設定を取りこぼすとIPv6の基本通信まで止まることがあります。触る前に、[IPv6のMLDを確認するチェックリスト](/sns-affiliate-loop/2026/12/12/router-ipv6-mld-checklist/)、[IGMPスヌーピングを有効にする前の確認チェックリスト](/sns-affiliate-loop/2026/12/12/router-igmp-snooping-checklist/)、無線側の帯域の考え方は[Wi-Fiのエアタイムを見直す前の確認](/sns-affiliate-loop/2026/12/12/wifi-airtime-fairness-checklist/)も合わせて読んでおくと、変更する目的がはっきりします。

## スヌーピングとは

スイッチは通常、行き先の分からないマルチキャストを全ポートへ複製します。スヌーピングは、端末が送るMLDの参加・離脱メッセージをスイッチが横から聞き取り、受信を希望しているポートにだけ転送する機能です。宛先MACアドレスは `33:33:` で始まり、IPv6のグループアドレスの下位ビットがそのまま使われます。

## スイッチでの役割

- VLANごとに参加情報のテーブルを持ち、ポート単位で転送先を絞る
- 参加者がいないグループは、設定に応じて破棄するか全ポートへ流す
- ルーターや端末が出すレポートを基にテーブルを更新し、一定時間で期限切れにする

スイッチはあくまで同じセグメント内の転送を最適化するもので、グループを越えて配信する役割はありません。

## MLDクエリアとの関係

クエリアは「まだ受信したいか」を定期的に問い合わせる機器で、ICMPv6のタイプ130を使います。クエリアがいないと、参加情報が期限切れになり、映像が途中で止まったり端末が見つからなくなったりします。ルーターがクエリアを出せる構成ならそれを優先し、出せない場合はスイッチ側のクエリア設定を確認します。複数の機器がクエリアを名乗ると、ふつうはIPv6アドレスの小さい方が選ばれます。スヌーピングとクエリアは別の設定なので、片方だけ有効になっていないかを見ます。

## 有効にしたときの副作用

IPv6は近隣探索（NDP）やDHCPv6でもマルチキャストを使うため、影響がIPv4より広く出ます。

| 依存している機能 | 関係するグループの例 |
| --- | --- |
| 近隣探索・ルーター発見 | ff02::1（全ノード）、ff02::2（全ルーター）、要請ノードアドレス |
| DHCPv6 | ff02::1:2、ff02::1:3 |
| 端末検出・名前解決 | mDNSなどのローカルマルチキャスト |
| 映像配信・会議 | 用途ごとのグループアドレス |

未知のグループを破棄する設定にすると、要請ノード宛の応答が届かず、同じセグメント内でもPingが通らないことがあります。無線区間では、マルチキャストをユニキャストに変換する機能との組み合わせで届かなくなることもあります。

## 端末がマルチキャストを受けられるか確認する

1. 端末がIPv6アドレスを取得でき、ゲートウェイへPingが通るか見る。
2. Windowsは `netsh interface ipv6 show joins`、Linuxは `ip -6 maddr show` で参加グループを一覧する。
3. `ping -6 ff02::1%<インターフェース>` へ応答が返るか試す。
4. Wiresharkで `icmpv6.type == 130 || icmpv6.type == 131 || icmpv6.type == 132 || icmpv6.type == 143` を追い、クエリとレポートが流れているか見る。
5. 映像の再生、プリンターやスマート家電の検出、会議アプリを一つずつ試す。
6. スイッチの管理画面にグループ一覧があれば、視聴中の機器が参加者として表示されるか見る。

一覧が空でも、参加メッセージの後に更新されるため、対象機器を再接続してから見直します。

## 戻し方

変更前の有効・無効、対象VLAN、未知グループの扱いを記録してから作業します。問題が出たら、日時と設定値をメモし、変更を一つずつ戻します。戻したら保存して機器を再起動し、端末を再接続した後、IPv6アドレスの取得と主要機能の両方を再確認します。設定のバックアップが取れる機種では、変更前に保存しておきます。

## まとめ

- MLDスヌーピングはスイッチが受信希望を聞き取り、必要なポートにだけマルチキャストを流す機能
- クエリアの有無と重複を確認し、NDPやDHCPv6が使うグループを落とさない設定にする
- 端末の参加グループと主要機能を確認し、変更は一つずつ戻せるよう記録する

## 参考資料

- IETF「RFC 4541: Considerations for IGMP and MLD Snooping Switches」: [ページ](https://datatracker.ietf.org/doc/rfc4541/) (確認日: 2026-12-13)
- IETF「RFC 3810: Multicast Listener Discovery Version 2 (MLDv2) for IPv6」: [ページ](https://datatracker.ietf.org/doc/rfc3810/) (確認日: 2026-12-13)
- IETF「RFC 2710: Multicast Listener Discovery (MLD) for IPv6」: [ページ](https://datatracker.ietf.org/doc/rfc2710/) (確認日: 2026-12-13)
