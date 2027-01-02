---
layout: post
title: "自宅ネットワークの遅延（ping値）の測り方と読み方の前確認"
description: "自宅回線の遅延を測る前に、pingの向き先、有線と無線の比較、時間帯、ジッター、原因の切り分け、記録の6点を確認する手順を整理します。"
category: network
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-978.svg
translation_key: home-network-latency-checklist
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2FWi-Fi%20%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC%2F&ut=eyJwYWdlIjoidXJsIiwidHlwZSI6InRleHQiLCJjb2wiOjF9"
affiliate_advertiser: "楽天市場"
published: false
---

Web会議で声が途切れる、操作がワンテンポ遅れる、といった不調は、下り・上りの速度だけでは説明できません。ここで見るのが遅延（ping値）と、そのばらつき（ジッター）です。ping値は、小さなデータの往復時間をミリ秒（ms）で表したもので、小さいほど応答が速いことを意味します。速度を測る手順は[自宅ネットワークの速度測定の導入前チェックリスト](/sns-affiliate-loop/2026/12/12/home-network-speed-test-checklist/)、不調の切り分けは[自宅ネットワークの不調時の切り分け前チェックリスト](/sns-affiliate-loop/2026/12/12/home-network-troubleshooting-checklist/)、Wi-Fiが疑わしいときは[Wi-Fiの電波干渉の確認](/sns-affiliate-loop/2026/12/12/wifi-interference-check-checklist/)もあわせて読んでください。

測る前に決めたいのは、「何を測れば原因が分かるか」です。ping値を一度見ただけでは、原因がWi-Fiか回線かサーバーかは分かりません。向き先と条件をそろえると、数字が判断の材料になります。

## 導入前の確認項目

測る前に、次の6項目をメモや表に書き出しておきます。

| 確認項目 | 確認すること |
| --- | --- |
| 向き先 | 何に対してpingを打つか。ルーター、外部の安定したサーバー、利用するサービスの3段階を決めて控えたか |
| 有線と無線の比較 | LANケーブルの端末と、Wi-Fiの端末・周波数帯を決め、同じ向き先を測れるか |
| 時間帯 | 平日の昼、夜の混雑時間、休日など、測る時間帯を決めて同じ条件で比べられるか |
| ジッター | 平均値だけでなく、最大と最小の差、パケット損失も見ると決めたか |
| 原因の切り分け | 端末、ルーター、ONU（光回線終端装置）、回線、接続先サーバーのどこを疑うか順番を決めたか |
| 記録 | 日時、向き先、有線か無線か、平均・最大・最小、損失率を残す表を用意したか |

## 測定後の確認

測るときは回数を増やします。Windowsなら `ping -n 20 example.com`、macOSやLinuxなら `ping -c 20 example.com` です。まず `ping 192.168.1.1` で既定ゲートウェイへ、次に外部のサーバーへ打つと、遅延がどこから増えるかが見えます。経路をたどるなら、Windowsは `tracert example.com`、macOSやLinuxは `traceroute example.com` を使います。

読み方の基本は、差が出た場所を疑うことです。ゲートウェイ宛てが遅い、または損失が出るなら、端末とルーターの間（Wi-Fiかケーブル）を疑います。ゲートウェイは速いのに外部が遅いなら、ルーターより先（ONU、回線、プロバイダ、サーバー）が候補です。有線で改善するならWi-Fi側、特定の時間帯だけ悪化するなら回線や同時利用を疑います。

平均値が低くても、ジッターや損失が大きいと会議の音声は途切れます。平均だけでなく最悪値と損失率を見てください。必要な遅延は用途やアプリで変わるため、自分の利用場面で測るのが確実です。設定を変えるときは一度に一つだけ変え、同じ条件で測り直します。

## まとめ

- 向き先をルーター・外部サーバー・利用サービスの3段階に決め、条件をそろえてから測る
- 平均値だけでなく、最大・最小の差（ジッター）とパケット損失も見る
- 差が出た場所を疑い、設定は一つずつ変えて前後を同じ条件で比べ、記録を残す

## 参考資料

- 消費者庁「景品表示法等」: [ページ](https://www.caa.go.jp/policies/policy/representation/fair_labeling/) (確認日: 2026-12-12)
- 厚生労働省「テレワークの適切な導入及び実施の推進のためのガイドライン」: [ページ](https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/koyou_roudou/roudoukijun/shigoto/guideline.html) (確認日: 2026-12-12)
