---
layout: post
title: WireGuardのスプリットトンネルを設定する前の確認
description: WireGuardで自宅LANだけをトンネルに通すスプリットトンネルを設定する前に、目的、AllowedIPsの設計、DNSの扱い、確認方法、戻し方を整理します。
category: network
date: "2026-12-12 00:00:00 +0900"
image: /assets/img/post-1124.svg
translation_key: router-ipv6-wireguard-split-tunnel-checklist
sponsor_unit: flets728
affiliate: true
affiliate_link: "https://rpx.a8.net/xxxxxxxx"
affiliate_advertiser: GMOとくとくBB光アクセス
affiliate_variant: fg2
affiliate_label: とくとくBB光 mini 公式サイトで確認する
head_cta_text: 料金プランを比較する →
head_cta_variant: variant_c
---




外出先から自宅のNASやプリンターにはつなぎたいが、インターネットは普段の回線のまま使いたい、というときは、必要な行き先だけを通すスプリットトンネルが向いています。WireGuardでは、この振り分けをAllowedIPsで決めます。IPv6の入口は[WireGuardをIPv6で使う前の確認事項](/sns-affiliate-loop/2026/12/12/router-ipv6-wireguard-checklist/)、自宅側のアドレス設計は[自宅ネットワークのIPアドレスを設計する前の確認](/sns-affiliate-loop/2026/12/12/home-network-ip-planning-checklist/)、名前解決は[ルーターのIPv6 DNS設定を変える前の確認](/sns-affiliate-loop/2026/12/12/router-ipv6-dns-checklist/)で整理しています。

AllowedIPsは「どの行き先をトンネルに送るか」の一覧であり、同時に「その相手と通信してよいか」の条件でもあります。自宅LANだけを通すなら `192.168.1.0/24` のように実際の範囲を書き、インターネットも通すなら `0.0.0.0/0` と `::/0` を加えます。IPv6だけ通し、IPv4は直接使う、という分け方もできます。複数の相手で範囲が重なる場合は、より具体的な（プレフィックス長が大きい）範囲が優先されます。

DNSは、トンネルに入れないと自宅の機器名が引けず、入れると名前解決がすべてそのサーバーに向きます。ドメインごとにDNSを振り分けられないクライアントが多いため、公開DNSを併記するか、自宅の名前はIPアドレスで指定するのも一案です。

## 導入前の確認項目

| 確認項目 | 確認すること |
| --- | --- |
| 目的と範囲 | つなぎたい機器（NAS、プリンター、管理画面）を挙げ、インターネットも通すかを決める |
| AllowedIPs | 自宅LANの範囲を正確に書き、全通信なら `0.0.0.0/0` と `::/0` のどちらを入れるか決める |
| アドレスの重複 | 自宅LANと、外出先のWi-Fiやテザリングの範囲が重ならないか確認する |
| DNSの扱い | 自宅のDNSアドレスを指定するか公開DNSのままか決め、指定先がAllowedIPsに含まれるか確認する |
| 接続先の到達性 | 待ち受ける側のIPv6アドレスとポート、UDPの許可、帰りの経路（転送やNAT）を確認する |
| 戻し方 | 変更前の設定を保存し、トンネルの停止、DNSを戻す方法、遠隔から戻せない場合の入口を用意する |

## 設定後の確認

つないだら、コマンドが使える環境なら `wg show` を実行し、最新のハンドシェイクが更新され、転送量が増えるかを見ます。次に経路を確認します。Linuxなら `ip route`、Windowsなら `route print` で自宅LAN宛ての経路がトンネルのインターフェースを向いているかを見て、`tracert`（Windows）や `traceroute` で実際の通り道を確かめます。

自宅の機器にはpingや管理画面でつながるかも見ます。インターネットは外部IPを表示するサイトで確かめ、自宅回線のアドレスになっていれば全通信がトンネルに入っています。DNSは `nslookup 自宅機器名 192.168.1.1` のようにサーバーを明示すると、引けない原因を切り分けられます。IPv6は、`::/0` を入れたのに出口がないと不通になるので、IPv4と別々に確かめます。

戻すときは、トンネルを無効にし、DNSを自動取得に戻します。遠隔で作業するときは、サーバー側の変更で入れなくなるため、再起動で戻る設定や手元の入口を用意してから変更します。

## まとめ

- AllowedIPsは行き先の振り分けと通信の許可を兼ねる。自宅LANだけなら具体的な範囲を書き、全通信にするなら `0.0.0.0/0` と `::/0` を意識して選ぶ
- DNSは入れないと自宅の名前が引けず、入れるとすべての名前解決がそこに向く。AllowedIPsに含まれるか、切った後に戻るかを確認する
- 設定後は `wg show`、経路、ping、`nslookup` で確かめ、変更前の設定と遠隔時の戻し手段を用意する

## 参考資料

- 消費者庁「景品表示法等」: [ページ](https://www.caa.go.jp/policies/policy/representation/fair_labeling/) (確認日: 2026-12-12)
- 厚生労働省「テレワークの適切な導入及び実施の推進のためのガイドライン」: [ページ](https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/koyou_roudou/roudoukijun/shigoto/guideline.html) (確認日: 2026-12-12)
