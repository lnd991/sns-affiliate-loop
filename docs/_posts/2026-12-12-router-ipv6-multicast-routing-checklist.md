---
layout: post
title: "IPv6マルチキャストルーティングを設定する前の確認チェックリスト"
description: "IPv6でマルチキャストを別セグメントへ転送する前に、PIM-SMとSSMの違い、MLDとの役割分担、RPの設定、必要な場面、確認方法、戻し方を整理します。"
category: network
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-1294.svg
translation_key: router-ipv6-multicast-routing-checklist
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2FWi-Fi%20%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC%2F&ut=eyJwYWdlIjoidXJsIiwidHlwZSI6InRleHQiLCJjb2wiOjF9"
affiliate_advertiser: "楽天市場"
published: false
---

IPv6のマルチキャストは、ff02::のリンクローカルな通信であればスイッチ内で完結し、ルーターをまたぐ必要はありません。しかし、VLANや別のサブネットを越えて映像配信を届けたい、離れたセグメントの端末検出を中継したい、といった場面では、ルーター側でマルチキャストルーティングを動かす必要が出てきます。ここでは、設定前後に確認したい項目を、[IPv6のMLDを確認するチェックリスト](/sns-affiliate-loop/2026/12/12/router-ipv6-mld-checklist/)、[IGMP/MLDプロキシの確認](/sns-affiliate-loop/2026/12/12/router-ipv6-igmp-proxy-checklist/)、[IGMPスヌーピングの確認](/sns-affiliate-loop/2026/12/12/router-igmp-snooping-checklist/)と合わせて整理します。

## PIM-SMとSSMの考え方

PIM（Protocol Independent Multicast）は、ルーター間で「どのグループのデータをどこへ流すか」を決めるプロトコルです。ユニキャストの経路表を前提に、送信元へ向かう逆方向の経路が正しいか（RPFチェック）で転送を判断します。

- **PIM-SM（Any-Source Multicast）**: まずRP（ランデブーポイント）に向けた共有ツリー（*,G）を作り、受信者のもとへデータを届けます。受信者が増えると最短経路ツリー（S,G）へ切り替わることがあります。RPが「待ち合わせ場所」になるため、その設定と到達性が重要です。
- **PIM-SSM（Source-Specific Multicast）**: 送信元アドレスとグループアドレスの組（S,G）でチャネルを受信します。RPは不要で、IPv6ではff3x::/32がSSM用に予約されています。受信者が送信元を指定できるMLDv2が前提です。

家庭内の小規模LANでは、PIMが必要ないことが大半です。1つのサブネット内の映像や端末検出は、MLDスヌーピングとクエリアで足ります。PIMを検討するのは、ルーターをまたいでマルチキャストを運ぶ必要があり、IGMP/MLDプロキシでは要件を満たせない場合です。

## MLDとの役割分担

MLDは「端末とルーターの間」の参加表明、PIMは「ルーターとルーターの間」の転送制御です。両者は役割が違い、片方だけでは越境できません。

| 役割 | 主な機能 |
| --- | --- |
| MLD（ICMPv6の130〜143） | 端末が「このグループを受信したい」と伝え、ルーターが参加を把握する |
| MLDスヌーピング | L2スイッチが参加情報を見て、必要なポートだけに転送する |
| PIM | ルーター間でツリーを作り、セグメントを越えて転送する |
| RP（SMのみ） | 共有ツリーの起点。設定値と到達性を全ルーターで揃える必要がある |

ルーターの下流インターフェースではMLDが、ルーター同士をつなぐインターフェースではPIMが動きます。PIMを有効にしただけでは端末の参加を拾えない場合があるため、下流のMLDクエリアもあわせて確認します。

## 導入前の確認項目

| 確認項目 | 確認すること |
| --- | --- |
| 本当に越境が必要か | 1つのサブネット内で済むなら、スヌーピングとクエリアで足りないか |
| 止まると困る機能 | 映像配信、端末検出、会議など、マルチキャストに依存する機能を書き出したか |
| 機器の対応 | ルーターやスイッチにPIM（SM/SSM）の項目があり、ファームウェアの版も確認したか |
| モードの選択 | ASM（SM）で始めるのか、送信元を指定できるSSMにするのか |
| RPの設定 | SMを使う場合、RPアドレスを全ルーターで統一し、BSRや静的RPなど設定方法を決めたか |
| SSMの範囲 | SSMを使う場合、グループ範囲とMLDv2の対応を確認したか |
| 戻し方 | 変更前のPIM無効・RP未設定の状態を記録し、復元手順を決めているか |

RPは、全ルーターで同じアドレスとグループ範囲を指している必要があります。誤ったRPや到達できないRPを設定すると、映像が出ないのにpingは通る、という分かりにくい症状になります。

## 設定後の確認方法

保存したら、まず通常のIPv6通信が壊れていないことを確認します。次にルーター側で、PIMの隣接やRPの対応、マルチキャスト経路を見ます。

- Linux: `ip -6 mroute show`、`ip -6 route get <送信元アドレス>` でRPFに使う経路を確認
- ネットワーク機器: `show ipv6 pim neighbor`、`show ipv6 pim rp mapping`、`show ipv6 mroute` に相当するコマンド（機種によって異なる）
- 端末: `netsh interface ipv6 show joins`（Windows）、`ip -6 maddr show`（Linux）で参加グループを確認
- パケット: Wiresharkで `pim` をフィルタし、Hello、Join/Prune、Register、RPの広告を追う。MLDv2のレポートは `icmpv6.type == 143` で確認

そのうえで、映像の再生や端末検出を実際に試します。表示が空でも、対象機器を再接続してから見直してください。

## 戻し方

問題が出たら、変更は一度に一つだけ戻します。PIMをインターフェースから無効化し、RPの設定を削除して保存、機器を再起動した後、IPv6アドレスの取得と主要機能の両方を再確認します。設定のエクスポートができる機種では変更前に取得し、日時と設定値をメモしておくと、切り分けが格段に楽になります。影響が広い作業は時間帯を決め、同居する人にも伝えてから行います。

## まとめ

- 1つのサブネット内ならPIMは不要で、MLDとクエリア、スヌーピングで足りることが多い
- PIMはルーター間、MLDは端末とルーターの間、と役割を分けて考える
- SMはRPの統一と到達性が要、SSMはMLDv2とグループ範囲の確認が要
- 設定後は隣接・RP対応・マルチキャスト経路・実機能の順に確認し、記録した値に戻せるようにする

## 参考資料

- IETF「RFC 7761: Protocol Independent Multicast - Sparse Mode (PIM-SM)」: [ページ](https://datatracker.ietf.org/doc/rfc7761/) (確認日: 2026-12-13)
- IETF「RFC 4607: Source-Specific Multicast for IP」: [ページ](https://datatracker.ietf.org/doc/rfc4607/) (確認日: 2026-12-13)
- IETF「RFC 3810: Multicast Listener Discovery Version 2 (MLDv2) for IPv6」: [ページ](https://datatracker.ietf.org/doc/rfc3810/) (確認日: 2026-12-13)
