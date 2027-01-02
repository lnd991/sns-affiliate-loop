---
layout: post
title: "MLDv2のクエリア選出とSSMを確認するチェックリスト"
description: "MLDv2のクエリアの役割、リンクローカルアドレスによる選出の規則、クエリの送信、QRVの決まり、複数クエリアやMLDv1機器が混在するときの注意、確認方法と戻し方を整理します。"
category: network
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-50111-router-ipv6-mld-ssm-querier-checklist.svg
translation_key: router-ipv6-mld-ssm-querier-checklist
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2FWi-Fi%20%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC%2F&ut=eyJwYWdlIjoidXJsIiwidHlwZSI6InRleHQiLCJjb2wiOjF9"
affiliate_advertiser: "楽天市場"
published: false
---

SSMの映像が急に止まる、または（S,G）が消えるときは、クエリアが1台に定まっているかを疑います。関連は[MLDv2のSSM](/sns-affiliate-loop/2026/12/12/router-ipv6-mld-ssm-checklist/)、[MLDv2クエリとSSMの確認](/sns-affiliate-loop/2026/12/12/router-ipv6-mld-ssm-query-checklist/)です。

## クエリアとは

MLDv2のクエリアは、リンクごとに1台だけ選ばれる問い合わせ役です。一般クエリで参加者を確認し、状態変化があればグループ固有・送信元固有クエリを送ります。クエリアが止まるとタイマーが更新されず、SSMの（S,G）が期限切れで消えます。

## 選出の規則

- 起動直後は自分がクエリアだと考え、一般クエリを連続で送る
- 自分より小さいIPv6アドレスのクエリを受けると非クエリアになり、Other Querier Presentタイマーを設定して送信を止める
- タイマー切れで復帰する
- 比較はFE80::/64の下64ビットの大小で行う（RFC 3810）

MLDv1ルーターがいてアドレスが小さければ、ホストは互換モードに落ち、SSMが実質ASM扱いになります（RFC 4604）。

## クエリの送信

一般クエリは既定で約125秒間隔、最大応答時間は10秒です。端末の離脱時などは、グループや送信元を絞ったクエリを短い間隔で複数回送ります。

## QRVの決まり

QRVはクエリアのロバストネス変数を伝える3ビット（0〜7）です。

- 8以上は表現できず0として送られる
- 0は「未指定」で、受け手は既定値2か静的設定を使う。ルーターは直近のクエリのQRVを自分のRVに採用する
- RVを大きくするとMALI（RV×クエリ間隔＋最大応答時間）が延び、離脱の反映が遅れる

SSMでは離脱が遅れると不要な（S,G）転送が残るため、設定値は別々に記録します。

## 複数クエリアの注意

ルーターとスイッチの両方でクエリアを有効にすると、クエリが二重に流れてテーブルが不安定になります。スイッチ側を使うときは、ルーター側を無効にするかアドレスを大きくして待機させます。

## 確認方法

変更前に、対象インターフェース、G、S、クエリアの担い手、MLDのバージョン、QRV、QQICを記録します。

1. 管理画面でクエリアの有効・無効と設定アドレスを見る
2. Wiresharkで `icmpv6.type == 130` を追い、送信元リンクローカルアドレス、QRV、QQIC、オクテット長を読む
3. `icmpv6.type == 143` でレポートの種別と送信元リストをクエリと突き合わせる
4. 端末は `netsh interface ipv6 show joins` や `ip -6 maddr show`、ルーターは `show ipv6 mld groups` で確認する（機種による）
5. 映像を再生し、止めた後に参加情報が消えるまでの時間も測る

## 戻し方

変更前のクエリア設定、アドレス、QRV、クエリ間隔、MLDのバージョン、対象VLANと日時を控えます。問題が出たら一度に一つだけ戻し、保存後に再起動します。端末を再接続し、`ping -6 ff02::1%<インターフェース>`、参加グループ、映像の再生を再確認します。

## まとめ

- クエリアはリンクごとに1台の問い合わせ役で、止まるとSSMの（S,G）が期限切れになる
- QRVは0〜7で、0は未指定。大きいほどMALIが延び離脱の反映が遅れる
- MLDv1クエリアが混在すると互換モードになり、SSMの送信元情報が失われる

## 参考資料

- IETF「RFC 3810: Multicast Listener Discovery Version 2 (MLDv2) for IPv6」: [ページ](https://datatracker.ietf.org/doc/rfc3810/) (確認日: 2026-12-13)
- IETF「RFC 4604: Using IGMPv3 and MLDv2 for Source-Specific Multicast」: [ページ](https://datatracker.ietf.org/doc/rfc4604/) (確認日: 2026-12-13)
