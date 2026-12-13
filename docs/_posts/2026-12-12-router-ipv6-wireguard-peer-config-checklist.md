---
layout: post
title: WireGuardのピア設定を始める前の確認チェックリスト
description: WireGuardでピアを追加・変更する前に、PublicKey、Endpoint、AllowedIPs、PersistentKeepaliveを確認し、設定の適用後の検証と元に戻す手順までを整理します。
category: network
date: "2026-12-12 00:00:00 +0900"
image: /assets/img/post-1172.svg
translation_key: router-ipv6-wireguard-peer-config-checklist
sponsor_unit: flets728
affiliate: true
affiliate_link: "https://rpx.a8.net/xxxxxxxx"
affiliate_advertiser: GMOとくとくBB光アクセス
affiliate_variant: fg2
affiliate_label: とくとくBB光 mini 公式サイトで確認する
head_cta_text: 詳細・申し込みはこちら →
head_cta_variant: variant_a
---




WireGuardのピア設定は数行で書けますが、公開鍵を取り違えたり、AllowedIPsを広げすぎたりすると、つながらないだけでなく、意図しない通信までトンネルに入ることがあります。まず設定全体の考え方を[WireGuardをIPv6で使う前の確認事項](/sns-affiliate-loop/2026/12/12/router-ipv6-wireguard-checklist/)で、端末が増える場合は[複数ピアを管理する前の確認](/sns-affiliate-loop/2026/12/12/router-ipv6-wireguard-multiple-peers-checklist/)で、経路の範囲は[AllowedIPsを決める前の確認](/sns-affiliate-loop/2026/12/12/router-ipv6-wireguard-allowedips-checklist/)で押さえてください。

編集は一度にひとつのピアにします。変更前の設定ファイルを別名で保存し、どのピアに何を足したかをメモしておくと、切り分けと復旧が楽になります。秘密鍵は配らず、相手には公開鍵だけを渡します。

## 導入前の確認項目

| 確認項目 | 確認すること |
| --- | --- |
| PublicKey | 相手の公開鍵を、端末名・役割とセットで控えているか。秘密鍵をチャットやメモで送っていないか |
| Endpoint | 接続先のアドレスとポートを把握しているか。IPv6は`[2001:db8::1]:51820`のように角かっことポートで書く |
| AllowedIPs | トンネルに通す範囲を決め、同じ範囲を別のピアに重ねていないか |
| PersistentKeepalive | 本当に必要な場面か（NATの内側から外へ接続するなど）。値は0か25秒などを理由をもって決めたか |
| 設定の適用 | 変更前のファイルを保存し、適用方法と再読み込みの手順を確認したか |
| 戻し方 | つながらないときに戻す手順と、遠隔操作で戻せなくなる場合の現地での操作手段を用意したか |

## 設定後の確認

設定を保存したら、インターフェースを再読み込みして適用します。`wg show`で、対象ピアの公開鍵、Endpoint、AllowedIPs、PersistentKeepaliveが意図した値になっているかを確認します。IPv6のアドレスは回線や機器の再起動で変わることがあるため、Endpointが固定か動的かを把握し、変わったときに更新する方法も決めておきます。

次に、最新のハンドシェイクと送受信のカウンタを見ます。ハンドシェイクが進まない場合は、公開鍵の取り違え、Endpointのアドレスやポート、UDPを妨げるファイアウォールを順に疑います。ハンドシェイクは進むのに通信できない場合は、AllowedIPsの重なりや戻り経路を確認します。トンネル内のアドレスへの`ping`や実際の通信で確かめ、経路表に意図しない項目が増えていないかも見ておきます。

戻すときは、保存しておいた設定ファイルを元に戻して再読み込みし、`wg show`で以前のピア設定に戻ったことを確認します。遠隔から操作している場合は、戻した後に接続できなくなる可能性を考え、現地で操作できる手段を確保してから変更します。

## まとめ

- ピア設定の前に、公開鍵・Endpoint・AllowedIPs・Keepaliveを端末名と役割の対応表で確認する
- 秘密鍵は配らず、変更前の設定を保存してから一度にひとつのピアだけを編集する
- 適用後は`wg show`でハンドシェイクとカウンタを見て、戻す手順と現地操作の手段も用意しておく

## 参考資料

- 消費者庁「景品表示法等」: [ページ](https://www.caa.go.jp/policies/policy/representation/fair_labeling/) (確認日: 2026-12-12)
- 厚生労働省「テレワークの適切な導入及び実施の推進のためのガイドライン」: [ページ](https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/koyou_roudou/roudoukijun/shigoto/guideline.html) (確認日: 2026-12-12)
