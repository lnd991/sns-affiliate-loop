---
layout: post
title: IPv6のICMPv6フィルタを変える前の確認チェックリスト
description: ICMPv6は近隣探索や経路MTU探索を支えるため、丸ごと遮断すると通信が不安定になります。許可する種別の考え方、ND・PMTUDとの関係、設定後の確認、戻し方を整理します。
category: network
date: "2026-12-12 00:00:00 +0900"
image: /assets/img/post-1060.svg
translation_key: router-ipv6-icmp-filter-checklist
sponsor_unit: flets728
affiliate: true
affiliate_link: "https://rpx.a8.net/xxxxxxxx"
affiliate_advertiser: GMOとくとくBB光アクセス
affiliate_variant: fg2
affiliate_label: とくとくBB光 mini 公式サイトで確認する
head_cta_text: 詳細・申し込みはこちら →
head_cta_variant: variant_a
---




ICMPv6はIPv4のICMPに相当しますが、単なる疎通確認のためだけのものではありません。IPv6ではアドレス解決の近隣探索（ND）、経路の大きさを調整するPMTUD、ルーターの発見、マルチキャストへの参加などがICMPv6のメッセージで行われます。フィルタを変える前に、IPv6ファイアウォールの既定方針は[ルーターのIPv6ファイアウォール設定を変える前の確認](/sns-affiliate-loop/2026/12/12/router-ipv6-firewall-checklist/)、大きい通信の不調は[IPv6のMTU・MSS確認チェックリスト](/sns-affiliate-loop/2026/12/12/router-ipv6-mtu-checklist/)、ルーター広告の役割は[ルーターのIPv6ルーター広告（RA）を確認するチェックリスト](/sns-affiliate-loop/2026/12/12/router-ipv6-radvd-checklist/)で整理しています。

遮断しすぎると起きることを先に知っておきます。近隣探索（type 133〜136）を止めると、同じリンク内の相手のアドレスを解決できず、ルーターにも届きません。Packet Too Big（type 2）を止めると、大きい通信だけが止まり、Webページの一部が読めない、暗号化の接続で固まるといった症状になります。Destination Unreachable（type 1）や Time Exceeded（type 3）を止めると、失敗の理由が送信元に伝わらず、再送が続きます。マルチキャスト参加（type 130〜132、143）を止めると、近隣探索や動画配信などに影響します。

許可する種別は「必要かどうか」ではなく「どこからどこへ、どの方向で必要か」で考えます。外向きの新規通信は既定で遮断したまま、その応答を通すのが基本です。ND関連（133〜136）はリンク内で必要なため通し、Packet Too Big（type 2）は必ず通します。Echo Request（type 128）は診断用に最小限とし、外から無制限には通しません。Redirect（type 137）は内側でも扱いに注意します。ICMPv6のフィルタ方針はRFC 4890で整理されているので、機種の初期ルールと照らすと判断しやすくなります。

## 導入前の確認項目

| 確認項目 | 確認すること |
| --- | --- |
| 現在のフィルタ設定 | 既定の方針（遮断か許可か）とICMPv6の個別ルール、画面の書き出しや保存ができるか |
| 必要な種別の洗い出し | ND（133〜136）、Packet Too Big（2）、Echo（128・129）など、用途ごとに許可するかを決めたか |
| 遮断の範囲と方向 | 外から内向きか、内側同士か、全端末か1台か、送受の方向を区別しているか |
| ND と RA の扱い | 内側のルーター広告をどう扱うか、RA GuardやNDプロキシの設定と矛盾しないか |
| PMTUD への影響 | Packet Too Bigを止めていないか、同時にMTUを変える予定がないか |
| 戻し方 | 設定のバックアップ、初期化の手順、変更前の値、再起動の要否を控えたか |

## 設定後の確認

変更したら、端末でIPv6アドレスと既定ゲートウェイが残っているかを確認します。Linuxは `ip -6 addr` と `ip -6 route`、Windowsは `ipconfig`、macOSは `ifconfig` で見られます。次に `ping -6`（macOSは `ping6`）で、同じリンクの機器、ルーター、外部の順に試します。小さい通信が通っても大きい通信が止まる場合は、`ping -6 -l 1400`（Linuxは `-s 1400`）のようにサイズを変えて、Packet Too Bigが通っているかを切り分けます。

Webページの表示や名前解決も確認し、ルーターのログでICMPv6のブロック件数と種別を見ます。つながらないときは、疑わしい種別だけを一時的に通して症状が変わるかを試すと、原因が許可漏れなのか経路なのかを分けられます。想定外のブロックが続くようなら、許可を一度すべて外して既定の遮断に戻し、元の設定と比べながらやり直します。

戻すときは、控えた値に管理画面で戻して再起動し、アドレス取得、ゲートウェイ、小さい通信、大きい通信の4点を最初の記録と照合します。直ったように見えても再発するなら、別の機器やMTUの変更が原因として残っています。

## まとめ

- ICMPv6はND・PMTUD・RAなどIPv6の基本動作に使われるため、丸ごと遮断せず種別と方向で絞る
- 特にND（133〜136）と Packet Too Big（2）は止めない。外からのEcho Requestなどは必要最小限にする
- 変更前後に設定を記録し、アドレス・ゲートウェイ・小さい通信・大きい通信を試して、問題があれば元に戻す

## 参考資料

- 消費者庁「景品表示法等」: [ページ](https://www.caa.go.jp/policies/policy/representation/fair_labeling/) (確認日: 2026-12-12)
- 厚生労働省「テレワークの適切な導入及び実施の推進のためのガイドライン」: [ページ](https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/koyou_roudou/roudoukijun/shigoto/guideline.html) (確認日: 2026-12-12)
