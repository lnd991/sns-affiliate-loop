---
layout: post
title: "WireGuardで複数ピアを管理する前の確認"
description: "WireGuardで複数の端末や拠点をつなぐ前に、ピアごとの鍵、AllowedIPsの重複、ハブ＆スポーク構成、設定の分割、追加時の確認、戻し方を整理します。"
category: network
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-1156.svg
translation_key: router-ipv6-wireguard-multiple-peers-checklist
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2FWi-Fi%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC%2F&ut=eyJwYWdlIjoidXJsIiwidHlwZSI6InRleHQiLCJjb2wiOjF9"
affiliate_advertiser: "楽天市場"
published: false
---

1台の端末をつなぐだけなら設定は短く済みますが、ノートPC、スマホ、事務所のルーターと相手が増えると、どのピアに何を書いたか分からなくなりがちです。基本は[WireGuardをIPv6で使う前の確認事項](/sns-affiliate-loop/2026/12/12/router-ipv6-wireguard-checklist/)、経路の範囲は[AllowedIPsを決める前の確認](/sns-affiliate-loop/2026/12/12/router-ipv6-wireguard-allowedips-checklist/)、拠点をまたぐ場合は[拠点間接続を組む前の確認](/sns-affiliate-loop/2026/12/12/router-ipv6-wireguard-site-to-site-checklist/)で整理しています。

複数ピア管理で最初に決めるのは、鍵の持ち方です。WireGuardはピアごとに公開鍵で相手を識別するため、1つの秘密鍵を複数の端末にコピーすると、1台を紛失したときに全部を作り直すことになります。端末ごとに鍵ペアを作り、公開鍵・端末名・役割・トンネル内アドレスの対応表を残します。不要になったピアは、ハブ側の設定からその公開鍵の項目を消すだけで切り離せます。

次にAllowedIPsの重複です。ハブ側では、各ピアのトンネル内アドレスを`/32`（IPv4）や`/128`（IPv6）で書き、同じ範囲を2つのピアに書かないようにします。LAN同士を通す場合も、拠点ごとの範囲を重ねないのが原則です。重なるとプレフィックス長が長い範囲が優先され、通信が意図しないピアへ出ることがあります。

構成は、中央のハブが全ピアとつながるハブ＆スポークが管理しやすい形です。スポーク同士は直接つながらず、必要ならハブで転送を有効にします。ハブ側のAllowedIPsには各スポークのトンネルアドレスを、スポーク側にはハブのアドレスと、必要なLAN範囲だけを書きます。NATの内側にあるスポークには、PersistentKeepaliveを入れておくと状態を保ちやすくなります。

設定はピア単位に分けます。1つのファイルに全部を書くと、1台追加するたびに全体を触ることになります。端末名と役割が分かるファイル名や断片にし、ハブは固定のListenPortを使います。

## 導入前の確認項目

| 確認項目 | 確認すること |
| --- | --- |
| ピアごとの鍵 | 端末ごとに別の鍵ペアを作り、公開鍵・端末名・役割の対応表を残したか |
| AllowedIPsの重複 | ハブ側は各ピアのアドレスを`/32`・`/128`で書き、同じ範囲を複数ピアに書いていないか |
| 構成 | ハブ＆スポークか拠点メッシュか。スポーク同士の通信をハブで転送するかを決めたか |
| 設定の分割 | ピア単位にファイルや断片を分け、名前から端末と役割が分かるか |
| 追加前の記録 | 既存ピアのハンドシェイク時刻・転送量・経路を控えたか |
| 戻し方 | 変更前の控え、切り分け手順、遠隔時の復旧の入口を用意したか |

## 設定後の確認

追加は一度に1台だけ行います。追加前に`wg show`のハンドシェイク時刻と転送量を控え、追加後に既存ピアが止まっていないかを見ます。新しいピアは、`wg show`でallowed ipsが意図どおりか、ハンドシェイクが成立するか、pingと名前解決が通るかを順に確かめます。応答がないときは、鍵の取り違え、AllowedIPsの重複、経路、ファイアウォールの順で切り分けます。

戻すときは、変更前の設定ファイルと`wg showconf`の出力を保管しておきます。`wg-quick down`で経路ごと止められるので、切り分け中は元のファイルに戻して再適用するのが確実です。遠隔から設定する場合は、戻せなくならないよう、作業者と連絡手段、復旧の入口を先に決めておきます。

関連する記事として、[WireGuardクライアントを設定する前の確認事項](/sns-affiliate-loop/2026/12/12/router-ipv6-wireguard-client-checklist/)、[WireGuardで自宅LAN全体にアクセスする前の確認](/sns-affiliate-loop/2026/12/12/router-ipv6-wireguard-lan-access-checklist/)、[WireGuardのピア設定を始める前の確認チェックリスト](/sns-affiliate-loop/2026/12/12/router-ipv6-wireguard-peer-config-checklist/)も合わせて確認できます。

## まとめ

- ピアごとに鍵を分け、公開鍵・端末名・アドレスの対応表を残す
- AllowedIPsは重ねず、ハブ＆スポークでは各ピアのアドレスを`/32`・`/128`で書く
- 設定はピア単位に分け、1台ずつ追加し、控えと戻し方を用意する

## 参考資料

- 消費者庁「景品表示法等」: [ページ](https://www.caa.go.jp/policies/policy/representation/fair_labeling/) (確認日: 2026-12-12)
- 厚生労働省「テレワークの適切な導入及び実施の推進のためのガイドライン」: [ページ](https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/koyou_roudou/roudoukijun/shigoto/guideline.html) (確認日: 2026-12-12)
