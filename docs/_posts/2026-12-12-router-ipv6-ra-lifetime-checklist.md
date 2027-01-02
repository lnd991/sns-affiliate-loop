---
layout: post
title: "IPv6のRAライフタイムを変える前の確認チェックリスト"
description: "IPv6のルーター広告（RA）に含まれるRouter LifetimeとValid/Preferred Lifetimeの意味、短すぎ・長すぎの影響、端末への反映と確認コマンド、元に戻す手順をまとめます。"
category: network
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-1266.svg
translation_key: router-ipv6-ra-lifetime-checklist
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2FWi-Fi%20%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC%2F&ut=eyJwYWdlIjoidXJsIiwidHlwZSI6InRleHQiLCJjb2wiOjF9"
affiliate_advertiser: "楽天市場"
published: false
---

IPv6のルーター広告（RA）には「寿命（ライフタイム）」がいくつか入っています。これを変えると、スマートフォンや仕事用PCのアドレスや既定ルーターが、いつまで有効かがまとめて変わります。RA全体の項目は[ルーターのIPv6ルーター広告（RA）を確認するチェックリスト](/sns-affiliate-loop/2026/12/12/router-ipv6-radvd-checklist/)、アドレス自動生成は[SLAACを有効にする前に確認するチェックリスト](/sns-affiliate-loop/2026/12/12/router-ipv6-slaac-checklist/)で整理しています。

## 導入前の確認項目

| 確認項目 | 確認すること |
| --- | --- |
| Router Lifetime | 現在値。既定ルーターとして使ってよい秒数か。0になっていないか |
| Valid Lifetime | プレフィックスの有効期間。切れるとアドレスはinvalidになる |
| Preferred Lifetime | 新規通信に使える期間。Valid以下になっているか |
| RAの送信間隔 | MaxRtrAdvInterval。Router Lifetimeとの大小関係 |
| 影響する端末 | PC、スマホ、IoT機器が寿命をどう受け取るか |
| 設定場所と戻し方 | 変更前の値、初期値、プロバイダ推奨値、端末の更新手順 |

## 3つの寿命の意味

**Router Lifetime** は、そのルーターを既定ルーターとして使う期間です。RFC 4861では、0は「既定ルーターにしない」、送信側の値は0か「MaxRtrAdvInterval以上、9000秒以下」とされています。既定は送信間隔の3倍（間隔600秒なら1800秒）です。これはプレフィックスの寿命とは別物です。

**Valid Lifetime** はアドレスが有効でいられる期間、**Preferred Lifetime** は新規通信に使える期間です。Preferredが切れるとアドレスは「deprecated（非推奨）」になり、既存の接続は続けられても新しい接続には使われにくくなります。Validが切れるとinvalidになり、そのアドレス上の通信は失敗します。PreferredがValidを超える広告は端末に無視されるため、必ずValid以下にします。

端末側には**2時間ルール**があります。すでに使っているプレフィックスのValid Lifetimeを2時間未満にしても、認証されていないRAでは無視されます（RFC 4862）。短くするつもりなら、この点を先に知っておきます。Preferredはこの制限がなく、短くすればすぐ非推奨にできます。

## 短すぎ・長すぎの影響

短すぎると、アドレスが頻繁に変わり、deprecatedからinvalidへ進む間に接続が切れます。DNS、アクセス制限、ログの突き合わせも崩れ、RAの処理も増えます。Router Lifetimeが送信間隔より短いと、既定ルートが途切れて通信が不安定になります。

長すぎると、プロバイダ変更やプレフィックス変更のあとも古いアドレスが残り、端末が古い経路を使い続けます。Router Lifetimeが長い場合は、ルーターが落ちても古い既定ルートが残ります。通常はルーターの自動計算やプロバイダ推奨値を使い、短縮は切り分けのときだけにします。

## 端末のアドレス更新

RAは定期的に届き、受信のたびに寿命がリセットされます。設定を変えても端末には前の情報が寿命の残りだけ残ります。早く反映したいときは、Wi-Fiか有線を再接続します。Windowsは `ipconfig /release6` と `/renew6`、Linuxは `ip -6 addr flush dev <インターフェース>` などの方法がありますが、既存の接続は切れます。

## 確認方法

1. ルーターの管理画面でRouter Lifetime、Valid/Preferred、送信間隔を控える。
2. Linuxは `ip -6 addr show`（valid_lft・preferred_lft・deprecated表示）と `ip -6 route show default` を見る。
3. Windowsは `ipconfig /all`、`netsh interface ipv6 show addresses`、`netsh interface ipv6 show route` を使う（表示はOS版で異なる）。
4. macOSは `ifconfig`（pltime・vltime）と `netstat -rn -f inet6` で確認する。
5. RAの中身は、Linuxなら `radvdump` や `rdisc6`、またはWiresharkの `icmpv6.type == 134` で見る。
6. Wi-Fiと有線、PCとスマホで分けて通信を確かめる。

## 戻し方

変更前に、元の値・初期値・プロバイダ推奨値と、端末を更新する手順を控えます。一度に一つだけ変え、問題があれば元に戻します。戻したあとも端末には古い寿命が残るため、再接続か再起動を行い、ルーター、回線終端装置、端末の順に確認します。最後に元の値へ戻して通信を再確認します。

## まとめ

- Router Lifetimeは既定ルーターの寿命、Valid/Preferredはアドレスの寿命で、意味が異なる。
- Preferredが切れると非推奨、Validが切れると通信不可。Validを短くするときは2時間ルールに注意する。
- 短すぎは接続断と不安定、長すぎは古い情報の残存につながる。
- 変更前の値と戻し方を控え、端末ごとに確認してから元に戻す。

## 参考資料

- IETF「RFC 4861: Neighbor Discovery for IP version 6 (IPv6)」: [ページ](https://datatracker.ietf.org/doc/html/rfc4861) (確認日: 2026-12-13)
- IETF「RFC 4862: IPv6 Stateless Address Autoconfiguration」: [ページ](https://datatracker.ietf.org/doc/html/rfc4862) (確認日: 2026-12-13)
- Debian Manpages「radvd.conf(5)」: [ページ](https://manpages.debian.org/bookworm/radvd/radvd.conf.5.en.html) (確認日: 2026-12-13)
