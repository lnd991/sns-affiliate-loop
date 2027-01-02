---
layout: post
title: "Teredoを使う前に確認するチェックリスト"
description: "TeredoでIPv6をつなぐ前に、UDPトンネルの仕組み、NAT越えの条件、使う場面、セキュリティ上の注意、無効化されている場合の考え方と戻し方を確認する項目を整理します。"
category: network
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-1281.svg
translation_key: router-ipv6-teredo-checklist
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2FWi-Fi%20%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC%2F&ut=eyJwYWdlIjoidXJsIiwidHlwZSI6InRleHQiLCJjb2wiOjF9"
affiliate_advertiser: "楽天市場"
published: false
---

Teredoは、IPv4のNAT（アドレス変換）の内側からIPv6通信を通すためのトンネル方式です。IPv6を直接提供していない回線でも使えますが、現在はIPoEなどネイティブIPv6が選べるため、まずそちらを確認します。トンネル全体は[IPv6トンネル接続を使う前に確認するチェックリスト](/sns-affiliate-loop/2026/12/12/router-ipv6-tunnel-checklist/)、上流機器に任せる方式は[IPv6パススルーを使う前に確認するチェックリスト](/sns-affiliate-loop/2026/12/12/router-ipv6-passthrough-checklist/)、自宅の防御は[自宅ネットワークの安全設定を導入前に確認するチェックリスト](/sns-affiliate-loop/2026/12/12/home-network-security-checklist/)も参考にしてください。

## Teredoとは

TeredoはIPv6パケットをUDPで包み、IPv4ネットワーク上で運びます（RFC 4380）。アドレスは2001:0000::/32のプレフィックスから作られ、UDPポート3544を使います。役割は三つです。クライアントは端末、サーバーは接続資格の確認を助ける存在、リレーはTeredoとIPv6インターネットを中継するIPv6ルーターです。サーバーはデータ通信を運びません。

## NAT越えの仕組み

クライアントはまずサーバーへ問い合わせ、NATで変換された後のIPv4アドレスとUDPポートを教えてもらいます。この値はTeredoアドレスに埋め込まれ（難読化され）、相手はそれで届け先を知ります。直接通信の前に「バブル」という小さなパケットを交換し、NATにマッピング（通信の穴）を開けます。NATがコーン型・制限付きコーン型・ポート制限型なら通りやすく、対称型NATでは通りにくいのが基本です（RFC 4380）。マッピングは一定時間で消えるため既定30秒で更新し、MTUは1280バイトが推奨されます。中継地点やNAT次第で、遅延・切断・大きなファイルの失敗が起きやすい方式です。

## 利用される場面

- ネイティブIPv6や6to4、トンネルブローカーが使えない
- IPv6でしか提供されないサービスや、ゲーム機の通信を試したい
- 学習・検証でNAT越えの仕組みを確認したい

逆に、会議・VPN・在宅勤務など安定性が重要な用途では、ネイティブIPv6やVPNを優先します。RFC 4380もTeredoを「最後の手段」と位置づけています。

## セキュリティ上の注意

TeredoはNATに穴を開けて通信を通すため、外部から届く経路が生まれます。RFC 4380のセキュリティ章ではNATの穴、中間者攻撃、サービス妨害が挙げられ、RFC 5991ではアドレス内フラグの扱いが更新されました。端末のファイアウォールを有効にし、不要なポートや共有を閉じ、OSとルーターの更新を適用します。

## 無効化されている場合の考え方

Windowsでは`netsh interface teredo show state`で状態を確認できます。状態がofflineで「管理されたネットワーク」と表示される場合は、ドメインやグループポリシーで制限されていることがあり、無理に有効化せず管理者の方針に従います。`enterpriseclient`は管理されたネットワークの検出をスキップしますが、組織の方針に反するため使いません。disabledの場合は、本当にTeredoが必要かを先に判断し、必要なければネイティブIPv6やVPNを検討します。

## 戻し方

変更前に`netsh interface teredo show state`の出力を控えます。無効化は`netsh interface teredo set state type=disabled`、元に戻す場合は控えた種類（clientなど）を指定して`netsh interface teredo set state type=client`を管理者権限で実行します。`type=default`はシステム既定（client）に戻す指定なので注意してください。ルーター側にも設定があれば管理画面で無効にし、再起動後にIPv4のWeb閲覧とメールを確認します。

関連する記事として、[ISATAPを使う・無効化する前に確認するチェックリスト](/sns-affiliate-loop/2026/12/12/router-ipv6-isatap-checklist/)、[Wake-on-LANを使う前の確認チェックリスト](/sns-affiliate-loop/2026/12/12/router-wake-on-lan-checklist/)も合わせて確認できます。

## まとめ

- まずネイティブIPv6の有無を確認し、Teredoは目的がある場合だけ使う
- NATの種類・MTU・更新間隔を理解し、安定性が要る用途では使わない
- 管理されたネットワークでは無理に有効化せず、変更前の状態を控えて戻せるようにする

## 参考資料

- RFC 4380「Teredo: Tunneling IPv6 over UDP through Network Address Translations (NATs)」: [ページ](https://www.rfc-editor.org/rfc/rfc4380) (確認日: 2026-12-13)
- RFC 5991「Teredo Security Updates」: [ページ](https://www.rfc-editor.org/rfc/rfc5991) (確認日: 2026-12-13)
- RFC 6081「Teredo Extensions」: [ページ](https://www.rfc-editor.org/rfc/rfc6081) (確認日: 2026-12-13)
