---
layout: post
title: UPnPの安全設定を変える前の確認チェックリスト
description: UPnPを切る前に、何のために使われているか、どの機器がポートを開いているか、切った後の影響と戻し方を確認する手順を整理します。
category: network
date: "2026-12-12 00:00:00 +0900"
image: /assets/img/post-755.svg
translation_key: upnp-security-checklist
sponsor_unit: flets728
affiliate: true
affiliate_link: "https://rpx.a8.net/xxxxxxxx"
affiliate_advertiser: GMOとくとくBB光アクセス
affiliate_variant: fg2
affiliate_label: とくとくBB光 mini 公式サイトで確認する
head_cta_text: 詳細・申し込みはこちら →
head_cta_variant: variant_a
---




UPnPは、家庭内の機器がルーターに「このポートを開けてほしい」と自動で依頼できる仕組みです。設定なしで通信を始められる一方、何が開いているかを把握しにくい面もあります。ルーター全体の安全設定は[自宅ネットワークの安全設定の導入前確認](/sns-affiliate-loop/2026/12/12/home-network-security-checklist/)、管理画面の初期設定は[ルーターの管理画面で初期設定を確認するチェックリスト](/sns-affiliate-loop/2026/12/12/router-admin-settings-checklist/)を参考にしてください。

使っていない機器がポートを開いたままになると、外部から接続できる入口を残すことになります。切る前に、誰が何のために使っているかを書き出し、必要なら個別にポートを開放する方法へ切り替えます。画面の名称は機種で異なるため、説明書に合わせて読み替えてください。

## 導入前の確認項目

次の項目を順に確認します。

| 確認項目 | 確認すること |
| --- | --- |
| UPnPを使う目的 | 必要な機器やアプリがあるか、使わないなら切ってよいか |
| 管理画面での現在の設定 | 有効か無効か、メニューの名称と場所 |
| ポートを開けている機器 | 一覧の機器名に見覚えのない項目がないか |
| 止まると困る通信 | オンライン対戦、リモートアクセス、機器連携のどれか |
| 切った場合の影響 | 使えなくなる機能と、個別設定の可否 |
| 戻し方 | 変更前の値を控え、戻す手順を確認したか |

## 設定を変えた後の確認

UPnPを切ったら、一覧が空か、想定した機器だけになっているかを確認します。普段使う通信を一つずつ試し、止まった機能があれば説明書で必要なポートを調べます。特定のポートだけを開放するポートフォワーディングに切り替えれば、UPnPを戻さずに済む場合もあります。再起動後に設定が戻ることがあるため、再起動後の状態も確かめ、変更前の値は控えておきます。

## まとめ

- 変える前に、UPnPを使っている機器とアプリ、開いているポートを書き出す
- 切った後は、必要な通信を一つずつ試し、止まった機能の代替設定を確認する
- 変更前の値を控え、再起動後の設定と戻し方を確かめる

## 参考資料

- 消費者庁「景品表示法等」: [ページ](https://www.caa.go.jp/policies/policy/representation/fair_labeling/) (確認日: 2026-12-12)
- 厚生労働省「テレワークの適切な導入及び実施の推進のためのガイドライン」: [ページ](https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/koyou_roudou/roudoukijun/shigoto/guideline.html) (確認日: 2026-12-12)
