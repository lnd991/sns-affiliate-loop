---
layout: post
title: SLAACを有効にする前に確認するチェックリスト
description: SLAACの仕組みとRAのAフラグ、プライバシーアドレス、固定アドレスとの使い分け、設定場所、元に戻す手順を整理します。
category: network
date: "2026-12-12 00:00:00 +0900"
image: /assets/img/post-1045.svg
translation_key: router-ipv6-slaac-checklist
sponsor_unit: flets728
affiliate: true
affiliate_link: "https://rpx.a8.net/xxxxxxxx"
affiliate_advertiser: GMOとくとくBB光アクセス
affiliate_variant: fg2
affiliate_label: とくとくBB光 mini 公式サイトで確認する
head_cta_text: 詳細・申し込みはこちら →
head_cta_variant: variant_a
---




SLAACは、IPv6で端末がルーターの広告するプレフィックスから自分のアドレスを自動で作る仕組みです。配布サーバーなしでつながる反面、広告と端末設定がかみ合わないと通信できません。触る前に[ルーターのIPv6設定を変える前の確認チェックリスト](/sns-affiliate-loop/2026/12/12/router-ipv6-settings-checklist/)で全体像を、[IPv6接続になっているか確認するチェックリスト](/sns-affiliate-loop/2026/12/12/ipv6-connection-checklist/)で現状を確認し、固定割り当ては[ルーターのDHCP固定割り当ての確認](/sns-affiliate-loop/2026/12/12/router-dhcp-reservation-checklist/)も見ておきます。

## 導入前の確認項目

| 確認項目 | 確認すること |
| --- | --- |
| 使う目的 | 端末を自動でつなぐのか、NASやサーバーに決まったアドレスを持たせるのか |
| RAのAフラグ | プレフィックスのA（Autonomous）フラグが1か0か。0ならSLAACでアドレスを作らない |
| M・Oフラグ | M（DHCPv6でアドレス）とO（DNS等の追加情報）の指示が立っていないか。Aとは別物 |
| プライバシーアドレス | 端末が一時アドレスを使う設定か。定期的に変わるためアクセス制限やログに影響する |
| 固定アドレスとの使い分け | NAS・プリンター・サーバーはDHCPv6の予約か静的設定。PCやスマートフォンはSLAACでよい |
| 設定場所と戻し方 | ルーターのRA設定と端末のOS設定のどちらを変えるか。変更前の値とバックアップを控えたか |

AフラグはRAのプレフィックス情報に含まれ、「このプレフィックスから端末が自分でアドレスを作ってよいか」を示します。Lはリンク到達性、MはDHCPv6でアドレス、OはDNS等をDHCPv6で取る指示で、意味が異なります。Aが0なのに端末側だけSLAACを期待すると、アドレスが付かない原因になります。

プライバシーアドレスは、MACアドレスから作る識別子を固定せず一定期間で変える仕組みです。追跡は減りますが、アドレスが変わるとアクセス制限やログの突き合わせが難しくなります。OSごとに設定場所が違うため、使う端末を決めておきます。

固定アドレスが必要な機器には、SLAACではなくDHCPv6の予約か端末側の静的設定を使います。

設定場所は、ルーターのRA設定と端末のOS設定に分かれます。片方だけ変えると意図した動作にならないため、どちらを触るかを先に決めます。変更前の画面と設定ファイルを控え、復元手順も読み返します。

## 設定後の確認

1. 端末でアドレス一覧を表示し、SLAACのグローバルアドレスが付いているか見る（Windowsは `ipconfig`、Linuxは `ip -6 addr`）。
2. 一時アドレスと固定アドレスが併存する場合、どちらが通信に使われているか確認する。
3. RAを受け取り、プレフィックスがルーターの設定と一致しているか見る。
4. IPv6のテストページで通信を試し、有線とWi-Fiの両方で確認する。
5. IPv6用ファイアウォールが有効か、外部から不要なポートが見えないか見直す。
6. 問題があればA・M・Oフラグを元に戻し、再起動して通信を確かめる。

一度に複数のフラグを変えず、一つずつ試すと原因を切り分けやすくなります。

## まとめ

- SLAACはRAのプレフィックスとAフラグに依存するため、A・M・Oフラグの組み合わせを先に確認する
- プライバシーアドレスは追跡を減らすがアドレスが変わる。固定が必要な機器はDHCPv6の予約か静的設定にする
- 変更前の値とバックアップを控え、設定後の通信確認と元に戻す手順まで決めてから作業する

## 参考資料

- 消費者庁「景品表示法等」: [ページ](https://www.caa.go.jp/policies/policy/representation/fair_labeling/) (確認日: 2026-12-12)
- 厚生労働省「テレワークの適切な導入及び実施の推進のためのガイドライン」: [ページ](https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/koyou_roudou/roudoukijun/shigoto/guideline.html) (確認日: 2026-12-12)
