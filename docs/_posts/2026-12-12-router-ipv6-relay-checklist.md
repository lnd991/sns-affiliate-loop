---
layout: post
title: "DHCPv6リレーを設定する前の確認チェックリスト"
description: "DHCPv6リレーの役割、サーバーが別にある構成、インターフェースの指定、optionの扱い、2台上がったときの注意、元に戻す手順を整理します。"
category: network
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-1322.svg
translation_key: router-ipv6-relay-checklist
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2FWi-Fi%20%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC%2F&ut=eyJwYWdlIjoidXJsIiwidHlwZSI6InRleHQiLCJjb2wiOjF9"
affiliate_advertiser: "楽天市場"
published: false
---

端末とDHCPv6サーバーが別のネットワークにあるとき、間で転送するのがリレーです。設定を誤ると、端末だけアドレスが取れない、別のサブネットのアドレスが配られることがあります。基礎は[ルーターのDHCPv6を設定する前の確認チェックリスト](/sns-affiliate-loop/2026/12/12/router-ipv6-dhcpv6-checklist/)で確認できます。

## リレーの役割

クライアントは `ff02::1:2` に送り、同じリンクにサーバーがいなければリレーがRelay-forwardに包んで転送します。サーバーはRelay-replyで返します。リレーは中身を変えず、自分の階層の包みとoptionだけを追加します。hop-countは経由ごとに1増え、RFC 8415では上限8を超えると破棄されます。

## サーバーが別にある構成

どの機器がサーバーで、どれがリレーかを図にします。サーバーのアドレスと経路、両側のインターフェース、link-address、プールの一致、UDP 547の許可を確認します。link-addressはクライアント側リンクのGUAかULAで、サーバーはこれで配布先を決めます。0は無視されるため、誤るとプールが一致しません。

## インターフェースの指定

下流（クライアント側）と上流（サーバー側）を分け、link-addressには下流のリンクアドレスを入れます。下流が複数あり戻り先を判断できないときは、Interface-ID optionで受信インターフェースを識別します。項目名は機種で違うので、名前と現在値を控えます。

## optionの扱い

| option | 役割と注意 |
| --- | --- |
| Relay Message (9) | 元のメッセージを包む。中身は変えない |
| Interface-ID (18) | 受信IFの識別。不透明な値で安定させ、サーバーはそのまま返す |
| Remote-ID (37) | 契約者・回線の識別。戻り経路の判断には使わない |
| Preference (7) | Advertiseの優先度。サーバー2台の選択に影響する |

## 2台上がったとき

サーバーが2台あるときは、プールの重複を確認します。同じ範囲を別々に管理すると、同じアドレスが別の端末に配られる可能性があります。AdvertiseはPreferenceで選ばれます。RFC 8415には同期手順がないため、プールや優先度を分ける、片方を止めるなどの設計が必要です。

リレーが2台あるときは、両方が転送してRelay-forwardが重複します。片方のlink-addressが誤っていると、別のサブネットのアドレスが配られます。直列接続ではhop-countが増えるため、ループ配線にも注意します。

## 戻し方

変更前にlink-address、インターフェース名、option、プール、Preferenceを控え、一度に一つだけ変えます。端末には古い情報が有効期間の残りだけ残るため、接続し直すか再起動し、Windowsなら `ipconfig /release6` と `/renew6` も試します。再起動はサーバー、リレー、端末の順です。直らなければパケットキャプチャでRelay-forwardとRelay-reply、hop-count、link-addressを見ます。

関連する記事として、[DHCPv6 Rapid Commitを有効にする前の確認チェックリスト](/sns-affiliate-loop/2026/12/12/router-ipv6-rapid-commit-checklist/)、[DHCPv6の応答が遅いときの前確認チェックリスト](/sns-affiliate-loop/2026/12/12/router-ipv6-dhcpv6-rapid-checklist/)も合わせて確認できます。

## まとめ

- リレーは中身を変えずに包みを足す。hop-countの上限は8
- link-addressはクライアント側リンク。プールとサブネットを一致させる
- 2台構成はプールの重複・重複転送・link-addressの誤りに注意する

## 参考資料

- IETF「RFC 8415: Dynamic Host Configuration Protocol for IPv6 (DHCPv6)」: [ページ](https://www.rfc-editor.org/rfc/rfc8415.html) (確認日: 2026-12-13)
- IETF「RFC 4649: Dynamic Host Configuration Protocol for IPv6 (DHCPv6) Relay Agent Remote-ID Option」: [ページ](https://www.rfc-editor.org/rfc/rfc4649.html) (確認日: 2026-12-13)
- IETF「RFC 6221: Lightweight DHCPv6 Relay Agent」: [ページ](https://www.rfc-editor.org/rfc/rfc6221.html) (確認日: 2026-12-13)
