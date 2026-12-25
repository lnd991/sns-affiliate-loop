---
layout: post
title: "MLDv2のメッセージのホップリミットを確認するチェックリスト"
description: "MLDv2のクエリとレポートがホップリミット1で送られる理由、Router Alertとの関係、値が違うときに起きること、キャプチャでの確認手順と設定を戻す手順をまとめます。"
category: network
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-50146-router-ipv6-mld-ssm-hop-limit-checklist.svg
translation_key: router-ipv6-mld-ssm-hop-limit-checklist
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2FWi-Fi%20%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC%2F&ut=eyJwYWdlIjoidXJsIiwidHlwZSI6InRleHQiLCJjb2wiOjF9"
affiliate_advertiser: "楽天市場"
---

マルチキャストの映像が急に止まる、ルーターの参加一覧に端末が出ない、といった症状は、MLDv2メッセージのホップリミットが1以外になっていることが原因のことがあります。MLD全体は[IPv6のMLD確認チェックリスト](/sns-affiliate-loop/2026/12/12/router-ipv6-mld-checklist/)、SSMの受信は[MLDv2のSSM](/sns-affiliate-loop/2026/12/12/router-ipv6-mld-ssm-checklist/)、ルーター側の転送は[IPv6マルチキャストルーティング](/sns-affiliate-loop/2026/12/12/router-ipv6-multicast-routing-checklist/)、ホップリミットの基本は[IPv6のホップリミット確認](/sns-affiliate-loop/2026/12/12/router-ipv6-hop-limit-checklist/)で扱っています。

## ホップリミットとは

ホップリミットはIPv6ヘッダーにある8ビットの値です。ルーターがパケットを転送するたびに1減り、受け取った時点で0だった場合や、減らして0になった場合は破棄されます（RFC 8200）。IPv4のTTLに相当しますが、残り時間ではなく通過できるホップ数の上限を表します。

MLDの宛先はリンクローカルなマルチキャストアドレスなので、もともとルーターを越えません。そのためホップリミットは「遠くまで届かせるための値」ではなく、リンク内だけに閉じ込めるための値として使われます。

## MLDはホップリミット1

RFC 3810は、すべてのMLDv2メッセージをリンクローカル送信元、ホップリミット1、Hop-by-HopヘッダーのRouter Alertオプション付きで送るよう定めています。受信側は、送信元がリンクローカルアドレスか、ホップリミットが1か、Router Alertがあるかを検査し、どれかが欠けるとパケットを破棄します。

つまり、1以外の値にしても「広く届く」ようにはならず、同じリンク上でも捨てられます。

## クエリとレポートの違い

- クエリ（ICMPv6タイプ130）: ルーター（クエリア）が送る。全ノード（ff02::1）または対象グループ宛て。最大応答コード、QRV、QQIC、送信元リストを含む。
- レポート（ICMPv6タイプ143）: 受信端末が送る。全MLDv2ルーター（ff02::16）または対象グループ宛て。グループごとのレコード（種別、モード、送信元）を含む。
- MLDv1互換のレポート（131）とDone（132）もある。

クエリは「今の状態を応答して」、レポートは「参加状態の変更や現在の状態」を伝えるもので、向きが違うだけです。どちらもホップリミット1とRouter Alertが必要で、検査の考え方は同じです。

## ルーターアラート

Router AlertはHop-by-Hopオプションの一種で、ルーターに「自分が宛先でなくても中身を確認せよ」と伝えます。MLDの宛先は、ルーター自身が関心を持つとは限らないマルチキャストアドレスです。そのため、ホップリミット1だけでは足りず、Router Alertがないとルーターが処理しないことがあります。Wiresharkでは「IPv6 Hop-by-Hop Option: Router Alert」として表示されます。

## 間違った値だと何が起きるか

- 64や128など: 受信側の検査で破棄される。クエリが無視されれば端末は応答せず、レポートが無視されればルーター側の状態が期限切れになる。結果として映像やSSMの受信が止まる。
- 0: 送信直後か途中のルーターで破棄され、ICMPv6のTime Exceededが返ることがある。
- スヌーピングスイッチはL2で転送するため、ルーターに届いていなくても一時的に再生でき、症状に気づきにくい。

## 確認方法

変更前に、ホップリミット、Router Alertの有無、MLDのバージョン、参加グループを記録します。

| 確認項目 | 確認すること |
| --- | --- |
| ホップリミット | クエリとレポートがともに1か |
| Router Alert | Hop-by-Hopヘッダーに付いているか |
| 送信元 | リンクローカルか（レポートは::の場合もある） |
| 参加状態 | 端末とルーターの両方に同じグループがあるか |

1. Wiresharkで `icmpv6.type == 130 || icmpv6.type == 143` を追い、IPv6のHop Limit列とRouter Alertを読む
2. tcpdumpでは `tcpdump -i <インターフェース> -vv 'icmp6 and (ip6[40] == 130 or ip6[40] == 143)'` で `hlim 1` とrouter alertを確認する
3. 端末の参加はWindowsなら `netsh interface ipv6 show joins`、Linuxなら `ip -6 maddr show dev <インターフェース>`
4. ルーターは `show ipv6 mld groups detail` など（機種による）で参加を確認する
5. 値が違う場合は、ファイアウォールやマングルのHL/TTL書き換え、VPN・トンネル、仮想化やコンテナのネットワーク、NICドライバ、セキュリティソフトを疑う

## 戻し方

書き換えていたマングルルール、トンネル設定、ドライバ、セキュリティ設定を一つずつ戻し、保存して機器を再起動します。再接続後に、再度キャプチャしてホップリミット1とRouter Alert、端末とルーターの参加一覧、映像の再生を確認します。`ping -6 ff02::1%<インターフェース>` でリンクの到達性も見ておくと切り分けが楽です。

ホップリミットを上げて様子を見るのは逆効果です。MLDは1が正しい値なので、原因の設定を戻します。

## まとめ

- MLDv2のクエリとレポートは、リンクローカル送信元・ホップリミット1・Router Alert付きで送る
- 受信側はホップリミットが1でないと破棄する。値を上げても遠くには届かない
- Router Alertは、ルーターに関心のない宛先でも中身を調べさせるために必要
- 値が違うと参加が反映されず、映像やSSMが止まることがある
- 変更前の値を記録し、原因の設定を一つずつ戻して再確認する

## 参考資料

- IETF「RFC 3810: Multicast Listener Discovery Version 2 (MLDv2) for IPv6」: [ページ](https://datatracker.ietf.org/doc/rfc3810/) (確認日: 2026-12-13)
- IETF「RFC 8200: Internet Protocol, Version 6 (IPv6) Specification」: [ページ](https://datatracker.ietf.org/doc/rfc8200/) (確認日: 2026-12-13)
- IETF「RFC 2711: IPv6 Router Alert Option」: [ページ](https://datatracker.ietf.org/doc/rfc2711/) (確認日: 2026-12-13)
- IETF「RFC 4604: Using IGMPv3 and MLDv2 for Source-Specific Multicast」: [ページ](https://datatracker.ietf.org/doc/rfc4604/) (確認日: 2026-12-13)
