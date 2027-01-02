---
layout: post
title: "IPv6のホップリミット確認チェックリスト"
description: "IPv6のホップリミットの役割、IPv4のTTLとの違い、tracerouteでの見方、値が原因で起きる症状、変更すべきかの判断、元に戻す手順を整理します。"
category: network
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-1052.svg
translation_key: router-ipv6-hop-limit-checklist
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2FWi-Fi%20%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC%2F&ut=eyJwYWdlIjoidXJsIiwidHlwZSI6InRleHQiLCJjb2wiOjF9"
affiliate_advertiser: "楽天市場"
published: false
---

在宅ワークでVPNやリモート接続を使うと、「LAN内は届くのにインターネットだけ届かない」「特定のサーバーにだけつながらない」ことがあります。原因の一つがIPv6のホップリミットです。経路の大きさは[IPv6のMTU・MSS確認チェックリスト](/sns-affiliate-loop/2026/12/12/router-ipv6-mtu-checklist/)、切り分けの順番は[自宅ネットワークの不調時の切り分け前チェックリスト](/sns-affiliate-loop/2026/12/12/home-network-troubleshooting-checklist/)、遅延とあわせて見たいときは[自宅ネットワークの遅延（ping値）の測り方と読み方の前確認](/sns-affiliate-loop/2026/12/12/home-network-latency-checklist/)も参考にしてください。

ホップリミットはIPv6ヘッダーにある8ビットの値です。ルーターを1台通過するたびに1減り、0になった時点でパケットは破棄されます。破棄したルーターは送信元へICMPv6の「Time Exceeded」（type 3）を返すため、経路がループしてもパケットが回り続けません。端末が最初に付ける値はOSごとに決まっており、LinuxやmacOSは64、Windowsは128が一般的です。ルーターはRA（ルーター広告）の「Cur Hop Limit」で、端末に既定値を伝えることもあります。

IPv4のTTL（Time To Live）と役割はほぼ同じです。元は秒を表す想定でしたが、実際には通過できるホップ数の上限として働いてきたため、IPv6ではホップリミットに改名されました。違うのは通知に使うICMPの種類（IPv4はTime Exceeded type 11、IPv6はtype 3）と、IPv6では途中のルーターがパケットを分割しない点です。MTUとは別の値なので混同しません。

traceroute（Windowsは`tracert -6`、Linuxは`traceroute -6`、macOSは`traceroute6`）は、この仕組みを利用した道具です。ホップリミットを1、2、3…と増やしたパケットを送り、各ルーターが返すTime Exceededから経路を1台ずつ描き出します。表示された行が経路上のルーター、最後の行が宛先です。`*`は応答がないホップで、そのルーターがICMPv6を返さない、あるいは途中で遮断されている場合にも出ます。`*`だけで経路が壊れているとは判断しません。

値が原因で起きる症状は次のとおりです。値が経路のホップ数より小さいと、近い相手には届いても遠い相手には届きません。同じルーターが繰り返し表示されるときは経路ループを疑います。通信は普通にできるのにtracerouteが`*`だらけなら、ホップリミットではなくICMPv6のTime Exceededが遮断されている可能性があります。近隣探索（NDP）のようにホップリミット255を前提に検査するプロトコルもあるため、極端に小さい値はLAN内のアドレス解決にも影響し得ます。

## 導入前の確認項目

| 確認項目 | 確認すること |
| --- | --- |
| 現在の値 | 端末の初期値（Linux・macOSは64、Windowsは128など）と、ルーターがRAで広告する値 |
| 症状の範囲 | LAN内は通りインターネットだけ失敗するか、特定の接続先だけか |
| 経路の長さ | tracerouteのホップ数が、設定されている値を超えていないか |
| ループの有無 | 同じルーターのアドレスが繰り返し表示されないか |
| ICMPv6 | Time Exceeded（type 3）がファイアウォールで遮断されていないか |
| 変更前の記録 | 元の値、変更した場所、戻し方、再起動やRAの再送が要るか |

## 設定後の確認

まず現状を記録します。Windowsは`netsh interface ipv6 show global`で既定値の一部を確認でき、`ping -6 宛先`の応答に表示されるTTLから、受信時点の値を推測できます。Linuxは`sysctl net.ipv6.conf.all.hop_limit`（0はOS既定の64を使う意味）と`ping -6`の`hlim=`、macOSは`ping6`と`traceroute6`の表示で確認できます。表記は環境によって異なるため、Hop Limit、hlim、TTLといった名前を手がかりに読み取ります。

変更すべきかは、症状と経路の長さで判断します。インターネット上の経路は通常数十ホップ以内に収まるため、64や128で足りないことはほとんどありません。tracerouteで確認したホップ数が明らかに設定値を超えている、VPNやトンネルで余分なホップが積み重なっている、といった根拠がある場合に限って検討します。「念のため255にする」ような変更は、速度も安全性も改善しないため避けます。値は端末側のOS設定とルーターのRA広告の両方にあるので、一度に一か所だけ変えます。

戻すときは、記録した元の値に戻し、必要なら端末やルーターを再起動するか、RAを再送させます。端末は広告された値を一定時間保持することがあるため、少し待ってから、LAN内の通信、インターネットへの通信、tracerouteの3つで確認します。`*`だけが残る場合は、ホップリミットではなくICMPv6の扱いを確認します。

## まとめ

- ホップリミットはルーター通過ごとに減る8ビットの値で、0になると破棄されICMPv6 Time Exceededが返る。IPv4のTTLと役割はほぼ同じ
- tracerouteは値を増やしながら経路を描く。`*`は応答なしの意味で、それだけで経路断とは判断しない
- 初期値で足りないことは少ない。変更は根拠があるときだけ一か所ずつ行い、元の値と戻し方を記録して、LAN・インターネット・tracerouteで確認する

## 参考資料

- 消費者庁「景品表示法等」: [ページ](https://www.caa.go.jp/policies/policy/representation/fair_labeling/) (確認日: 2026-12-12)
- 厚生労働省「テレワークの適切な導入及び実施の推進のためのガイドライン」: [ページ](https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/koyou_roudou/roudoukijun/shigoto/guideline.html) (確認日: 2026-12-12)
