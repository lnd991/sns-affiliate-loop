---
layout: post
title: "IPv6のMTU・MSS確認チェックリスト"
description: "IPv6で大きい通信だけ止まるときに、MTUとMSSの意味、PMTUDの仕組み、確認コマンド、変更時の注意、元に戻す手順を整理します。"
category: network
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-1021.svg
translation_key: router-ipv6-mtu-checklist
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=Wi-Fi%20%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

IPv6では途中のルーターがパケットを分割しません。経路上で通せる大きさを超えた通信は、送信元が自分で小さくしない限り届かないため、PMTUD（経路MTU探索）が重要になります。設定を触る前に[ルーターのIPv6設定を変える前の確認チェックリスト](/sns-affiliate-loop/2026/12/12/router-ipv6-settings-checklist/)、不調の切り分けは[自宅ネットワークの不調時の切り分け前チェックリスト](/sns-affiliate-loop/2026/12/12/home-network-troubleshooting-checklist/)、遅延は[自宅ネットワークの遅延（ping値）の測り方と読み方の前確認](/sns-affiliate-loop/2026/12/12/home-network-latency-checklist/)も参考にしてください。

MTU（Maximum Transmission Unit）は、1つのIPパケットとして送れる最大サイズです。イーサネットでは1500が一般的で、IPヘッダーを含みます。IPv6のヘッダーは40バイトなので、IPv4よりデータに使える余裕が20バイト少なくなります。MSS（Maximum Segment Size）はTCPが1セグメントで運べるデータ量の上限で、MTUが1500なら40と20を引いた1440前後が目安です。

PMTUDは、途中のルーターが「これ以上は通せない」と判断するとICMPv6の「Packet Too Big」を送信元へ返し、送信元がサイズを下げる仕組みです。IPv6ではルーターが分割しないため、この通知が届かないと通信が止まります。ファイアウォールでICMPv6をすべて遮断すると、この通知だけが失われることがあります。症状は特徴的で、pingのような小さい通信は通りDNSも引けるのに、Webページの読み込みが途中で止まる、TLS接続で固まる、大きなファイルやメール添付だけ失敗する、といった具合です。VPNやトンネル利用時だけ不調なら、カプセル化でMTUがさらに小さい可能性があります。UDPを使うQUIC（HTTP/3）にはTCPのMSS調整が効かない点にも注意します。

## 導入前の確認項目

| 確認項目 | 確認すること |
| --- | --- |
| 現在のMTU | 端末とルーターの各インターフェースの値（1500か、PPPoEやトンネルで小さいか） |
| 経路の最小MTU | tracepathなどで経路上の最小値とPMTUDの結果を確認できるか |
| MSS | TCP接続のMSSがMTUから見て妥当か（MTU1500なら1440前後） |
| ICMPv6 | Packet Too Big（type 2）を遮断していないか |
| 症状の範囲 | 小さい通信は通り大きい通信だけ止まるか、UDPにも影響するか |
| 変更前の記録 | 元の値、スクリーンショット、戻し方、再起動の要否 |

## 設定後の確認

まず現状を記録します。Windowsは `netsh interface ipv6 show subinterfaces` でMTUを一覧でき、`ping -6 -l 1400 example.com` のようにサイズを変えて通る範囲を試せます。Linuxは `ip link show` でMTUを見て、`ping -6 -M do -s 1400 example.com` と `tracepath -6 example.com` で分割禁止のまま経路を確認できます。macOSは `ifconfig` と `ping6 -D -s 1400 example.com` です。`-l` や `-s` はヘッダーを除いたデータ量なので、MTUとの対応は「データ量＋40（IPv6）＋8（ICMP）」で考えます。MSSはLinuxなら `ss -i` で確認できます。

変更は一度に一か所だけにします。ルーターのMTUを下げても端末が古い値を保持していることがあるため、変更後は端末側も確認します。MSSクランプはTCPには効きますがUDPには効きません。極端に小さい値はヘッダーの割合を増やして実効速度を落とすので、経路で確認できた最小値に合わせます。

戻すときは、控えた元の値に管理画面で戻し、必要なら再起動して、小さい通信と大きい通信の両方を試します。ICMPv6を変えた場合は、Packet Too Bigが通る状態かも確認します。直ったように見えても数日で再発するなら、別の機器やトンネルが原因として残っています。

関連する記事として、[IPv6のポリシーテーブル確認チェックリスト](/sns-affiliate-loop/2026/12/12/router-ipv6-policy-table-checklist/)、[IPv4/IPv6デュアルスタックの前確認チェックリスト](/sns-affiliate-loop/2026/12/12/router-ipv6-dual-stack-checklist/)、[IPv6のプレフィックスが変わる・変わらない問題の前確認チェックリスト](/sns-affiliate-loop/2026/12/12/router-ipv6-prefix-stability-checklist/)、[ICMPv6「Packet Too Big」の確認チェックリスト](/sns-affiliate-loop/2026/12/12/router-ipv6-packet-too-big-checklist/)、[光回線の工事・開通確認チェックリスト](/sns-affiliate-loop/2026/12/12/fiber-optic-installation-checklist/)も合わせて確認できます。

## まとめ

- MTUは1つのIPパケットの上限、MSSはTCPのデータ量の上限。IPv6はヘッダーが40バイトなので、MTU1500でもMSSは1440前後になる
- 大きい通信だけ止まるときは、ICMPv6のPacket Too Bigが遮断されていないかを疑い、pingのサイズとtracepathで確かめる
- 変更は一度に一か所、元の値と戻し方を記録し、戻したあとは小さい通信と大きい通信の両方で確認する

この記事にはアフィリエイト広告を含みます。

## 参考資料

- 消費者庁「景品表示法等」: [ページ](https://www.caa.go.jp/policies/policy/representation/fair_labeling/) (確認日: 2026-12-12)
- 厚生労働省「テレワークの適切な導入及び実施の推進のためのガイドライン」: [ページ](https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/koyou_roudou/roudoukijun/shigoto/guideline.html) (確認日: 2026-12-12)
