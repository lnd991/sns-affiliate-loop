---
layout: post
title: "6to4を使う前に確認するチェックリスト"
description: "6to4でIPv6をつなぐ前に、2002::/16の仕組み、リレーに依存する理由、避けるべき場面、代替のトンネル方式、戻し方を確認する項目を整理します。"
category: network
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-1278.svg
translation_key: router-ipv6-6to4-checklist
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2FWi-Fi%20%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC%2F&ut=eyJwYWdlIjoidXJsIiwidHlwZSI6InRleHQiLCJjb2wiOjF9"
affiliate_advertiser: "楽天市場"
published: false
---

6to4はIPv4回線でIPv6を通す初期の移行方式です。現在は多くの回線でネイティブIPv6が使えるため、まずその有無を確認し、目的がある場合だけ使います。トンネル全体は[IPv6トンネル接続を使う前に確認するチェックリスト](/sns-affiliate-loop/2026/12/12/router-ipv6-tunnel-checklist/)、上流機器に任せる方式は[IPv6パススルーを使う前に確認するチェックリスト](/sns-affiliate-loop/2026/12/12/router-ipv6-passthrough-checklist/)、自宅の防御は[自宅ネットワークの安全設定を導入前に確認するチェックリスト](/sns-affiliate-loop/2026/12/12/home-network-security-checklist/)も参考にしてください。

## 6to4とは

6to4は、IPv6パケットをIPv4で包んで運ぶ方式で、RFC 3056で定義されました。プロトコル番号41を使い、両端の設定なしに6to4同士が通信でき、ネイティブIPv6へはリレー（中継）ルーターを経由します。一時的な移行手段で、自分専用のグローバルIPv4アドレスが必要です。プライベートアドレスや共有のCGNATアドレスでは前提を満たしません。

## 2002::/16の仕組み

6to4用のプレフィックスは2002::/16です。16ビットの固定部分の後ろにIPv4アドレス32ビットを埋め込み、2002:V4ADDR::/48になります。たとえば192.0.2.1なら2002:c000:0201::/48です。IPv6アドレスからIPv4アドレスが読み取れるうえ、IPv4アドレスが変わればプレフィックスも変わります。

## リレー任せになる理由

6to4同士はIPv4アドレス宛に直接やり取りできますが、ネイティブIPv6の相手とは、両方を中継するリレールーターが必要です。リレーは第三者の運用で、往路と復路が別になることもあります。最寄りのリレーへanycastアドレス（192.88.99.1）で届ける方式はRFC 3068で定義されましたが、障害率の高さなどからRFC 7526で廃止され、新規実装は非推奨で既定で無効にすべきとされています。リレーの停止や品質低下、経路の非対称は利用者側では制御できません。

## 使わない方がよい場面

- ネイティブIPv6（IPoEなど）が使える回線
- 会議、VPN、ゲームなど遅延や切断が困る用途
- 公開IPv4アドレスがない、またはCGNAT・二重NATの内側
- 在宅勤務で安定した通信が必要な環境
- 固定接続やサーバー公開を前提とする場合

## 代替のトンネル方式

| 方式 | 特徴 |
| --- | --- |
| ネイティブIPv6 | プロバイダのIPoEやIPv6オプション。最優先 |
| 6in4（トンネルブローカー） | 相手先固定で、公開IPv4アドレスを使う |
| WireGuard / OpenVPN / IPsec | VPN上でIPv6を運び、暗号化できる |
| Tailscale / ZeroTier | メッシュ型の仮想ネットワーク |
| IPv6パススルー | 上流のHGWがIPv6を終端している場合 |

## 戻し方

変更前に、管理画面のスクリーンショットと入力値を控えます。ルーターの「6to4」「IPv6トンネル」設定を無効にし、PC側にも設定があればあわせて無効にします。再起動後、IPv4のWeb閲覧とメールが使えること、端末に2002::で始まるアドレスが残っていないことを確認します。

## まとめ

- 6to4は2002::/16にIPv4アドレスを埋め込む一時的な移行方式で、自分専用のグローバルIPv4アドレスが必要
- ネイティブIPv6への通信はリレー任せで、anycastリレーはRFC 7526で廃止されている
- 代替を先に検討し、使った場合は変更前の値と戻し方を控える

## 参考資料

- RFC 3056「Connection of IPv6 Domains via IPv4 Clouds」: [ページ](https://www.rfc-editor.org/rfc/rfc3056) (確認日: 2026-12-13)
- RFC 7526「Deprecating the Anycast Prefix for 6to4 Relay Routers」: [ページ](https://www.rfc-editor.org/rfc/rfc7526) (確認日: 2026-12-13)
