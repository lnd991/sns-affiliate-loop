---
layout: post
title: "WireGuardで外出先から自宅につなぐ前の確認事項"
description: "外出先の端末から自宅のWireGuardサーバーへつなぐロードウォリアー構成の前に、目的、サーバー側の待ち受け、クライアントの鍵、AllowedIPs、IPv6アドレスの扱い、戻し方を順に確認します。"
category: network
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-1120.svg
translation_key: router-ipv6-wireguard-roadwarrior-checklist
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2FWi-Fi%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC%2F&ut=eyJwYWdlIjoidXJsIiwidHlwZSI6InRleHQiLCJjb2wiOjF9"
affiliate_advertiser: "楽天市場"
published: false
---

外出先のノートPCやスマートフォンから自宅の機器へつなぐWireGuardの使い方を、ロードウォリアーと呼ぶことがあります。接続元のアドレスが決まらないため、自宅側は「待ち受ける」、外出先は「接続先を指定する」という役割の違いを意識すると、設定の見直しがしやすくなります。WireGuardの基本は[WireGuardをIPv6で使う前の確認事項](/sns-affiliate-loop/2026/12/12/router-ipv6-wireguard-checklist/)、入口の許可は[ルーターのIPv6ファイアウォール設定を変える前の確認](/sns-affiliate-loop/2026/12/12/router-ipv6-firewall-checklist/)、鍵の保管は[パスワード管理アプリの導入前確認](/sns-affiliate-loop/2026/12/12/password-manager-checklist/)で整理しています。

## 導入前の確認項目

設定を書き始める前に、次の項目を順に確認します。画面や項目名はルーターやOSによって異なるため、説明書の表示に合わせて読み替えてください。

| 確認項目 | 確認すること |
| --- | --- |
| 目的 | 何に、どこからつなぐか（自宅機器の管理、共有フォルダなど）を決め、必要な相手と範囲だけを通す |
| サーバー側の設定 | 待ち受けるポート（WireGuardの既定は51820/UDP）、公開鍵、接続を許可するピアの登録、IPv4とIPv6のどちらを受け付けるか |
| クライアントの鍵 | 端末ごとに鍵を作り、公開鍵だけをサーバーに登録する。秘密鍵は端末内と管理アプリに限定して保管する |
| AllowedIPs | サーバー側はクライアントのトンネル内アドレス、クライアント側は通したい宛先を指定する。全通信を通すなら `0.0.0.0/0, ::/0` |
| IPv6アドレスの扱い | 接続先は `[IPv6アドレス]:ポート` の形で書き、トンネル内のIPv6アドレス、全通信時の `::/0`、MTUを決めておく |
| 戻し方 | 変更前の設定を保存し、遠隔から戻せない場合に備えて現地で戻す手順も決めておく |

## 使用後の確認

つないだら、まずトンネル内の相手アドレスへ疎通があるかを確かめます。`wg show` などの状態表示で、直近のハンドシェイクが成立しているか、送受信のカウンタが増えているかを見ると、鍵やポートのずれに気づきやすくなります。つながらないときは、接続先のIPv6アドレスとポートが合っているか、サーバー側のファイアウォールでUDPが許可されているかを順に確認します。

AllowedIPs は「どの通信をトンネルに通すか」を決める項目です。全通信を通す設定にした場合は、DNSの設定もあわせて見直さないと、名前解決だけが外に出てしまうことがあります。IPv6は最小MTUが1280と決まっているため、極端に大きなパケットが通らないときはMTUを疑います。NATの背後から切れやすい場合は、キープアライブの設定も確認します。

接続先のIPv6アドレスは、ルーターの再起動や回線側の都合で変わることがあります。名前で指定している場合は解決結果が最新かを見直し、鍵を変えたときは古い公開鍵をサーバー側の設定からも削除します。使わなくなったピアは残さず、秘密鍵は共有のメモやチャットに貼らないようにします。

## まとめ

- 目的とつなぐ範囲を先に決め、端末ごとに鍵を作って公開鍵だけをサーバーに登録する
- 接続先は `[IPv6アドレス]:ポート` で書き、AllowedIPs とMTU、DNSの扱いを用途に合わせて決める
- ハンドシェイクと通信量で状態を確かめ、変更前の設定を残し、アドレスが変わったときの見直し手順も用意する

## 参考資料

- 消費者庁「景品表示法等」: [ページ](https://www.caa.go.jp/policies/policy/representation/fair_labeling/) (確認日: 2026-12-12)
- 厚生労働省「テレワークの適切な導入及び実施の推進のためのガイドライン」: [ページ](https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/koyou_roudou/roudoukijun/shigoto/guideline.html) (確認日: 2026-12-12)
