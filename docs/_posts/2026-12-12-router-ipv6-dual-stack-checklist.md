---
layout: post
title: "IPv4/IPv6デュアルスタックの前確認チェックリスト"
description: "デュアルスタック環境でIPv4とIPv6のどちらが使われるかを知り、Happy Eyeballsの動き、片方だけ失敗するときの切り分け、確認コマンド、元に戻す手順をまとめます。"
category: network
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-1334.svg
translation_key: router-ipv6-dual-stack-checklist
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2FWi-Fi%20%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC%2F&ut=eyJwYWdlIjoidXJsIiwidHlwZSI6InRleHQiLCJjb2wiOjF9"
affiliate_advertiser: "楽天市場"
published: false
---

IPv4とIPv6を同時に使える状態を「デュアルスタック」と呼びます。自宅の回線がIPv6に対応していると、PCやスマートフォンは多くの場合、両方のアドレスを持ちます。ただし両方が使えるからといって常に安定するとは限らず、片方だけが失敗すると「サイトによってつながる・つながらない」という分かりにくい症状になります。IPv6自体の設定は[ルーターのIPv6設定を変える前の確認チェックリスト](/sns-affiliate-loop/2026/12/12/router-ipv6-settings-checklist/)、名前解決の確認は[ルーターのIPv6用DNS設定を変える前の確認チェックリスト](/sns-affiliate-loop/2026/12/12/router-ipv6-dns-checklist/)、全般的な切り分けは[自宅ネットワークのトラブル切り分けチェックリスト](/sns-affiliate-loop/2026/12/12/home-network-troubleshooting-checklist/)も参考にしてください。

## 導入前の確認項目

| 確認項目 | 確認すること |
| --- | --- |
| デュアルスタックの意味 | 1台の端末がIPv4とIPv6の両方のアドレスを持ち、両方の経路で通信できる状態。IPv4が使えることとIPv6が使えることは別に確認する |
| 優先順位の決まり方 | OSが名前解決の結果を並べ替える仕組み（RFC 6724のアドレス選択）があり、初期設定ではグローバルIPv6がIPv4より優先されやすい。アプリがすべてその順に従うわけではない |
| Happy Eyeballs | ブラウザなどはIPv6とIPv4の接続を少し時間差で並行して試し、先に成功した方を使う（RFC 8305）。片方が遅い・失敗する場合に備えた仕組みで、待ち時間はアプリごとに異なる |
| 片方だけ失敗する兆候 | 一部のサイトだけ遅い・開かない、IPv6のテストページは通るのにアプリがだめ、逆にIPv4だけ失敗する、などの症状がないか |
| 現在の状態の記録 | 端末のIPv4/IPv6アドレス、デフォルトゲートウェイ、DNS、ルーターのWAN側の状態、変更前の画面のスクリーンショット |
| 戻し方 | ルーターのIPv6を無効にする手順、端末側でIPv6を一時的に切る手順、再起動の順番、元の設定値 |

優先順位は「IPv6の方が速いから」といった単純な話ではなく、OSのアドレス選択規則とアプリの実装の組み合わせで決まります。OSは通常、到達性やスコープ、アドレスの種類を考慮して候補を並べ替えるため、同じ回線でもアプリによってIPv4を使ったりIPv6を使ったりします。

Happy Eyeballsは、IPv6の接続を待ち続けず、一定時間でIPv4の接続も始める仕組みです。これがあるため、IPv6が壊れていても多くのブラウザは表示できますが、待ち時間が生じて「遅い」と感じることがあります。ブラウザ以外のアプリやVPNのように独自実装のアプリでは、この仕組みがなくIPv6の失敗をそのまま待つことがあります。

## 片方だけ失敗するときの切り分け

1. まず名前解決を確認する。`nslookup -type=A example.com` と `nslookup -type=AAAA example.com`（macOS/Linuxは `dig example.com A` / `dig example.com AAAA`）で、IPv4とIPv6の両方のアドレスが返るかを見る。AAAAだけ返って経路がないと、IPv6側だけ失敗する。
2. 経路を分けて試す。`ping -4` と `ping -6`、`curl -4 https://example.com` と `curl -6 https://example.com` のように、使うプロトコルを指定して比較する。
3. 端末のアドレスとゲートウェイを見る。Windowsは `ipconfig /all` と `netsh interface ipv6 show route`、macOS/Linuxは `ip addr` と `ip -6 route` で、IPv6のアドレスとデフォルトルートがあるか確認する。
4. IPv6のテストページで、端末がIPv6で通信できているかを見る。表示されるIPv6アドレスが端末のものと一致するかも確かめる。
5. 怪しい場合は、端末側だけでIPv6を一時的に無効にし、症状が消えるかを見る。消えればIPv6経路、消えなければIPv4側やアプリ、DNSを疑う。
6. ルーターのファイアウォール、MTU、IPv6パススルーの設定を見直す。一度に一つだけ変える。

## 戻し方と確認

- 変更前の値と画面を保存し、ルーターのIPv6を無効にする、端末側だけ切る、の両方の手順を決めておく。
- 戻した後はルーターを再起動し、IPv4で通常のサイトと仕事で使うサービス（メール、VPN、会議）が使えるかを確認する。
- 再度有効にする場合は、有効化した状態でIPv4専用・IPv6専用の通信をそれぞれ試し、遅いサイトがないかを時間帯を変えて見る。

## まとめ

- デュアルスタックはIPv4とIPv6を別々に確認する。優先順位はOSのアドレス選択とアプリの実装で決まる
- Happy Eyeballsは失敗を隠すことがあるため、遅さの原因はプロトコルを指定して切り分ける
- 変更前の値と戻し手順を控え、A/AAAAの名前解決、経路、テストページ、アプリごとの通信を順に確かめる

## 参考資料

- RFC 6724「Default Address Selection for Internet Protocol Version 6 (IPv6)」: [ページ](https://www.rfc-editor.org/rfc/rfc6724) (確認日: 2026-12-13)
- RFC 8305「Happy Eyeballs Version 2: Better Connectivity Using Concurrency」: [ページ](https://www.rfc-editor.org/rfc/rfc8305) (確認日: 2026-12-13)
- IETF「RFC 8200: Internet Protocol, Version 6 (IPv6) Specification」: [ページ](https://www.rfc-editor.org/rfc/rfc8200.txt) (確認日: 2026-12-13)
