---
layout: post
title: "IPv6のホップバイホップオプションを確認するチェックリスト"
description: "IPv6のHop-by-Hopオプションの役割、Router Alertが必須になる場面、ジャンボペイロード、遮断したときに起きること、確認と戻し方を整理します。"
category: network
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-1363.svg
translation_key: router-ipv6-hop-by-hop-checklist
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2FWi-Fi%20%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC%2F&ut=eyJwYWdlIjoidXJsIiwidHlwZSI6InRleHQiLCJjb2wiOjF9"
affiliate_advertiser: "楽天市場"
---

在宅のLANでも、IPv6の拡張ヘッダーをファイアウォールで「まとめて遮断」することがあります。その先頭に来るのがHop-by-Hopオプションです。普段のWeb閲覧にはほとんど現れませんが、マルチキャストなど一部の仕組みが依存しています。設定を変える前に、経路の考え方は[IPv6のホップリミット確認チェックリスト](/sns-affiliate-loop/2026/12/12/router-ipv6-hop-limit-checklist/)、ICMPv6の扱いは[IPv6のICMPフィルタリング確認チェックリスト](/sns-affiliate-loop/2026/12/12/router-ipv6-icmp-filter-checklist/)、ヘッダー内の別フィールドは[IPv6のフローラベル確認チェックリスト](/sns-affiliate-loop/2026/12/12/router-ipv6-flow-label-checklist/)も参考にしてください。

## 確認項目

| 確認項目 | 確認すること |
| --- | --- |
| Hop-by-Hopの有無 | ファイアウォールや端末で拡張ヘッダーをまとめて遮断していないか。Next Header値0を通す必要がある通信がないか |
| Router Alert | MLDなどRouter Alert付きの通信が通るか。遮断するとマルチキャスト参加に影響しないか |
| Jumbo Payload | 65,575バイト超のパケットを扱う環境か。通常のMTUでは出番がないことを理解しているか |
| 遮断時の影響 | MLD、アドレス自動設定、既定ルート、IPTVなどのマルチキャストが止まらないか |
| 確認コマンド | tcpdump、Wireshark、`ip -6 maddr show`、ログやカウンターで実際の通信を見られるか |
| 戻し方 | 変更前の設定を控え、戻した後にマルチキャストと通常のWeb閲覧を確認できるか |

### Hop-by-Hopオプションとは

IPv6は基本ヘッダーの後に拡張ヘッダーを並べられます。Hop-by-HopはNext Header値0で示され、必ずIPv6ヘッダーの直後に置く決まりです（RFC 8200）。他の拡張ヘッダーは宛先だけが処理しますが、Hop-by-Hopは経路上の各ルーターが中身を見る対象です。ただしRFC 8200では、今は明示的に設定されたノードだけが処理すればよい、と注記されています。中身はTLV形式のオプションで、未知の型では上位2ビットによって「読み飛ばす」「破棄する」「ICMPv6 Parameter Problemを返して破棄する」が決まります。

### Router Alert（RA）が必須になる場面

Router Alertは、型番号5・長さ2のHop-by-Hopオプションで、途中のルーターに「中身をよく見てください」と伝えます。1つのHop-by-Hopヘッダーに1つだけ置けます（RFC 2711）。代表的な利用者がMLD（マルチキャスト受信の管理）です。MLDv2のメッセージはHop Limit 1とHop-by-HopヘッダーのRouter Alertを付けて送られ、受け取った側はRouter Alertが無いメッセージを破棄します（RFC 3810）。つまりHop-by-Hopを遮断すると、MLDが通らなくなります。MLD自体の確認は[IPv6のMLD確認チェックリスト](/sns-affiliate-loop/2026/12/12/router-ipv6-mld-checklist/)にまとめています。

なお、ルーター広告（Router Advertisement）はHop Limit 255を使う別の仕組みで、Hop-by-Hopヘッダーとは関係ありません（RFC 4861）。「RA」という略語がどちらを指すかは文脈で確かめてください。

### ジャンボペイロード

Jumbo Payloadオプション（型番号0xC2）は、16ビットのPayload Lengthでは表せない65,535バイト超のパケットを送るためのものです。使うときはPayload Lengthを0にし、リンクMTUが65,575バイトを超える環境に限られます（RFC 2675）。自宅の回線はMTUが1,500〜9,000バイト程度なので、通常は出番がありません。この型は上位2ビットが11のため、理解できないノードはパケットを破棄します。

### 遮断すると起きること

拡張ヘッダー付きのパケットは、インターネット上でも一定の割合で破棄されていることが計測されています（RFC 7872）。運用上の理由と影響はRFC 9098に整理されています。自宅側のファイアウォールで遮断した場合、まず影響が出るのはMLDです。スイッチのMLDスヌーピングが有効な環境では、MLDが届かないとマルチキャスト（ルーター広告の届くff02::1を含む）が届かなくなり、アドレス自動設定や既定ルートに影響する可能性があります。IPTVなどのマルチキャスト配信も同様です。一方、Web閲覧やメールはHop-by-Hopを付けないため、ほとんど影響を受けません。ジャンボペイロードを遮断して困るのは、65KB超のパケットを扱う特殊な環境だけです。

### 確認方法

実際のパケットを見るのが確実です。Linuxなら `tcpdump -ni eth0 -vv 'ip6 protochain 0'`、macOSなら `tcpdump -ni en0 -vv 'ip6[6] == 0'` のように指定します（Hop-by-Hopは必ず先頭なのでNext Headerの値0で拾えます）。Wiresharkでは表示フィルタ `ipv6.nxt == 0` や `ipv6.hopopts` で確認できます。手元でHop-by-Hopを付ける通信は少ないため、端末がマルチキャストグループに参加するときのMLDを撮るのが手軽です。`ip -6 maddr show` で参加状況も分かります。ルーターやファイアウォールのログでは、拡張ヘッダーやhop-by-hopを理由にした破棄を探します。Linuxは `nstat -6` や `/proc/net/snmp6` のエラー系カウンターも手がかりになりますが、項目名はカーネルの版で変わるため、増減を1つずつ比べてください。

### 戻し方

遮断を戻すときは、追加した規則をそのまま削除します。ip6tablesなら `ip6tables -A INPUT -m hbh -j DROP` に対して `ip6tables -D INPUT -m hbh -j DROP`、nftablesなら `ip6 nexthdr 0 drop` の行を削除します。ルーターの管理画面で「IPv6拡張ヘッダー」をまとめて遮断した場合は、その項目を元に戻して保存・適用します。設定は再起動で消えるものと残るものがあるため、一時的な規則は再起動で戻ることもあります。戻した後は、`ip -6 maddr show` でマルチキャストグループが再登録されるか、`ip -6 route` の既定ルートが戻るか、IPv6の通信とさきほどのtcpdumpで確認します。変化が見えないときは、数分待つか端末のインターフェースを一度down/upします。

## まとめ

- Hop-by-HopはIPv6ヘッダー直後の拡張ヘッダーで、経路上の各ルーターが処理の対象。今は明示設定されたノードだけが処理すればよい
- Router AlertはMLDで必須。遮断するとマルチキャストの登録が止まり、環境によってはルーター広告の受信にも影響し得る
- ジャンボペイロードはMTUが65,575バイト超の環境向けで、自宅では不要。遮断を戻すときは追加した規則を削除し、MLD・既定ルート・通信を確認する

## 参考資料

- IETF「RFC 8200 IPv6 Specification」: [RFC 8200](https://www.rfc-editor.org/rfc/rfc8200.txt) (確認日: 2026-12-13)
- IETF「RFC 2675 IPv6 Jumbograms」: [RFC 2675](https://www.rfc-editor.org/rfc/rfc2675.txt) (確認日: 2026-12-13)
- IETF「RFC 2711 IPv6 Router Alert Option」: [RFC 2711](https://www.rfc-editor.org/rfc/rfc2711.txt) (確認日: 2026-12-13)
- IETF「RFC 3810 Multicast Listener Discovery Version 2 (MLDv2) for IPv6」: [RFC 3810](https://www.rfc-editor.org/rfc/rfc3810.txt) (確認日: 2026-12-13)
- IETF「RFC 4861 Neighbor Discovery for IP version 6 (IPv6)」: [RFC 4861](https://www.rfc-editor.org/rfc/rfc4861.txt) (確認日: 2026-12-13)
- IETF「RFC 7872 Observations on the Dropping of Packets with IPv6 Extension Headers in the Real World」: [RFC 7872](https://www.rfc-editor.org/rfc/rfc7872.txt) (確認日: 2026-12-13)
- IETF「RFC 9098 Operational Implications of IPv6 Packets with Extension Headers」: [RFC 9098](https://www.rfc-editor.org/rfc/rfc9098.txt) (確認日: 2026-12-13)
