---
layout: post
title: ZeroTierをIPv6で使う前の確認（用途・ネットワークID・IPv6の扱い・ファイアウォール・速度・戻し方）
description: ZeroTierをIPv6環境で使う前に、用途、ネットワークIDと権限、IPv6の扱い、ファイアウォールの許可、速度の目安、戻し方を確認する手順を整理します。
category: network
date: "2026-12-12 00:00:00 +0900"
image: /assets/img/post-1108.svg
translation_key: router-ipv6-zerotier-checklist
sponsor_unit: flets728
affiliate: true
affiliate_link: "https://rpx.a8.net/xxxxxxxx"
affiliate_advertiser: GMOとくとくBB光アクセス
affiliate_variant: fg2
affiliate_label: とくとくBB光 mini 公式サイトで確認する
head_cta_text: 料金プランを比較する →
head_cta_variant: variant_c
---




在宅勤務で自宅の機器や別拠点のネットワークにつなぐとき、ZeroTierは仮想的なLANを作る選択肢のひとつです。IPv6では、インターネット側の経路と、ZeroTier内で端末に割り当てるアドレスの両方を見る必要があります。VPNの入口をどう扱うかは[ルーターのIPv6ファイアウォール設定を変える前の確認](/sns-affiliate-loop/2026/12/12/router-ipv6-firewall-checklist/)で整理しています。WireGuardとの違いは[WireGuardをIPv6で使う前の確認事項](/sns-affiliate-loop/2026/12/12/router-ipv6-wireguard-checklist/)、OpenVPNの証明書管理は[OpenVPN over IPv6の前確認](/sns-affiliate-loop/2026/12/12/router-ipv6-openvpn-checklist/)も参考にしてください。

## 導入前の確認項目

設定を始める前に、次の6項目を順に確認します。

| 確認項目 | 確認すること |
| --- | --- |
| 用途 | 何のために使うか（自宅機器への接続、拠点どうしの接続、家族や仕事仲間との共有など）、接続する端末、必要な期間を決める |
| ネットワークIDの管理 | 16桁の十六進で表されるネットワークIDを記録し、管理者、メンバーの承認者、APIトークンの保管場所を決める |
| IPv6の扱い | インターネット側の経路にIPv6を使うのか、ZeroTier内の端末にIPv6アドレスを割り当てるのか、既存のIPv6アドレスと重ならないかを決める |
| ファイアウォールの許可 | 通信に使うUDPポート（既定は9993）を、必要な端末と方向に絞って許可する |
| 速度の目安 | 導入前の通信速度を同じ端末・同じ時間帯で記録し、直接通信か中継経由かの違いも見分けられるようにする |
| 戻し方 | 変更前の設定、参加しているネットワーク、許可したルールを控え、元に戻す順番を決めておく |

## 設置後の確認

まず、管理画面でネットワークIDと参加メンバーを照合します。ZeroTierのネットワークIDは接続先を識別する番号で、参加には管理者の承認が必要です。IDを知っているだけでは入れない設定になっているか、不要な端末が承認されていないかを確認します。APIトークンは第三者に渡さず、使った画面や共有メモから消しておきます。

次にIPv6です。端末側でZeroTierの仮想インターフェースに付いたアドレスを確認し、自宅LANのIPv6アドレスと重複していないかを見ます。管理画面でIPv6のアドレスを配る設定にした場合、ルーターの広告と二重にならないようにします。インターネット側がIPv6でも、相手との通信がIPv4になることがあるため、実際に使っている経路を端末の状態表示で確認します。

ファイアウォールでは、UDP 9993をむやみに全開放せず、ZeroTierを使う端末に限定します。直接通信できないときは中継サーバーを経由することがあり、許可を広げても速くなるとは限りません。速度は、導入前と同じ条件で測り、直接通信と中継の場合を分けて記録します。遅いときは、回線、端末の性能、経由するネットワークの順に切り分けます。

最後に戻し方です。問題が出たらZeroTierのネットワークから端末を外し、仮想インターフェースの設定と追加したファイアウォールルールを元に戻します。既存の通信、IPv6アドレスの取得、管理画面へのログインが元どおりか確認し、不要になったネットワークは管理画面から整理します。

## まとめ

- 用途とつなぐ端末を先に決め、ネットワークID、承認者、APIトークンの保管場所を管理する
- インターネット側のIPv6とZeroTier内のIPv6を分けて確認し、アドレスの重複を作らない
- UDP 9993の許可を必要な端末に絞り、速度は直接通信と中継を分けて測り、戻す順番を用意する

## 参考資料

- 消費者庁「景品表示法等」: [ページ](https://www.caa.go.jp/policies/policy/representation/fair_labeling/) (確認日: 2026-12-12)
- 厚生労働省「テレワークの適切な導入及び実施の推進のためのガイドライン」: [ページ](https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/koyou_roudou/roudoukijun/shigoto/guideline.html) (確認日: 2026-12-12)
