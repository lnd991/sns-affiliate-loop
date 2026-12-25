---
layout: post
title: "MLDv2メッセージのチェックサムを確認するチェックリスト"
description: "MLDv2（ICMPv6タイプ143/130）のチェックサムが何を対象に計算されるか、Wiresharkで不正と表示されるときのオフロードの見分け方、壊れていた場合の症状、確認手順と設定の戻し方を整理します。"
category: network
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-50168-router-ipv6-mld-ssm-checksum-checklist.svg
translation_key: router-ipv6-mld-ssm-checksum-checklist
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2FWi-Fi%20%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC%2F&ut=eyJwYWdlIjoidXJsIiwidHlwZSI6InRleHQiLCJjb2wiOjF9"
affiliate_advertiser: "楽天市場"
---

マルチキャストの映像が数分で止まる、ルーターのグループ一覧に端末が出ない、といった症状は、MLDv2メッセージのチェックサム不正が原因のことがあります。MLDv2の基本は[MLDv2のSSM](/sns-affiliate-loop/2026/12/12/router-ipv6-mld-ssm-checklist/)、[MLDの確認項目](/sns-affiliate-loop/2026/12/12/router-ipv6-mld-checklist/)、snoopingは[MLD snooping](/sns-affiliate-loop/2026/12/12/router-ipv6-mld-snooping-checklist/)も参照してください。

## チェックサムが対象にする範囲

ICMPv6のチェックサムは、IPv6の擬似ヘッダーとICMPv6メッセージ全体の16ビットの1の補数和の、1の補数です（RFC 4443 2.3）。擬似ヘッダーは送信元アドレス16オクテット、宛先アドレス16オクテット、上位層パケット長4オクテット、ゼロ3オクテット、次ヘッダー（58）1オクテットで、IPv6ヘッダーの他のフィールドや拡張ヘッダーは含みません（RFC 8200 8.1）。MLDv2も同じで、チェックサム欄を0にして計算し、受信時は処理の前に検証することが必須です（RFC 3810 5.1.2、5.2.2）。

- Router Alertを含むホップバイホップヘッダーは対象外
- IPv6のPayload Lengthが示す末尾の余分なオクテットは検証に含める（RFC 3810 5.1.12、5.2.11）
- 送信元・宛先アドレスやICMPv6長が途中で変わると計算が合わなくなる（NAT66などを挟む場合に注意）

## 壊れているときの症状

- ルーターやsnooping対応スイッチがレポートを処理せず、黙って捨てる。宛先がマルチキャストのためICMPエラーも返らない（RFC 4443 2.4）
- 参加が一定時間で消える。クエリ間隔の既定は125秒、ロバストネス変数は2（RFC 3810 9）で、映像が数分で止まる・チャンネル切替で黒画面になる
- MLD snoopingのテーブルにポートが登録されず、配信が全ポートに流れるか、逆に届かない
- 端末の参加一覧とルーターのグループ一覧が食い違う

MLDv2レポートはICMPv6タイプ143で宛先はff02::16、クエリはタイプ130です（RFC 3810 5.2.14）。ルーターがMLDv1のみの場合はv2レポートが解釈されないので、互換性も切り分けに入れます。

## Wiresharkでの表示

`icmpv6.type == 143` や `icmpv6.type == 130` で絞り込み、詳細ツリーのChecksumに [correct] か [invalid] が出るか、`icmpv6.checksum.status` を見ます。エキスパート情報にはBad checksumとして表示されます。

ただし [invalid] がそのまま「配線上も壊れている」とは限りません。チェックサム計算をNICに任せるオフロードが有効だと、送信側でキャプチャした時点では欄が0やゴミのままで、Wiresharkが不正と表示しても、実際に流れるパケットは正しい（Wireshark User's Guide 7.10）。受信パケットは本来正しい値です。最近のWiresharkは既定で検証を無効にしていることがあり、その場合は表示自体が出ません。

## オフロードを一時的に切って比べる

- Linux: `ethtool -k eth0` で状態を確認し、`sudo ethtool -K eth0 tx off rx off` で無効化、戻しは `sudo ethtool -K eth0 tx on rx on`（ethtool(8)）
- Windows: `Get-NetAdapterChecksumOffload` で確認し、`Disable-NetAdapterChecksumOffload -Name "*" -NoRestart` で一時的に無効化。パラメーターはIPv4/TCP/UDPで、ICMPv6に対応するかはドライバー次第。無効化でRSSやRSC、LSOも止まることがあります（Microsoft Learn）
- Wiresharkのプロトコル設定で、検証だけを切る方法もある

## 確認方法

1. ミラーや端末など同一リンクで、報告とクエリの両方向をキャプチャする
2. 送信元がリンクローカル、宛先がff02::16、ホップリミットが1、Router Alertの有無を確認する
3. チェックサムを手計算して照合する

```python
import struct

def cksum(src, dst, icmp):
    pseudo = src + dst + struct.pack("!I", len(icmp)) + b"\x00\x00\x00\x3a"
    d = pseudo + icmp
    if len(d) % 2:
        d += b"\x00"
    s = sum(struct.unpack("!%dH" % (len(d) // 2), d))
    while s >> 16:
        s = (s & 0xFFFF) + (s >> 16)
    return ~s & 0xFFFF

# SRC/DSTはIPv6ヘッダーの値、ICMPはチェックサム欄を0にしたICMPv6全体
print(hex(cksum(bytes.fromhex(SRC), bytes.fromhex(DST), bytes.fromhex(ICMP))))
```

ICMPv6層を右クリックして16進ダンプをコピーすると、その層だけを取り出せます。あわせて端末側は `ip -6 maddr show` や `netsh interface ipv6 show joins`、ルーター側は `show ipv6 mld groups` など（機種による）で参加状態を見比べ、実際に映像を再生して確認します。

| 確認項目 | 見るもの |
| --- | --- |
| 宛先 | ff02::16（レポート） |
| チェックサム | 0でない、[invalid]がオフロード由来か |
| グループ | 端末の参加とルーターの一覧が一致 |
| 再現 | 再生が数分続く |

## 戻し方

ethtoolは `tx on rx on`、Windowsは `Enable-NetAdapterChecksumOffload`、Wiresharkは変更した設定を元に戻します。ルーターのMLDバージョンやsnoopingの設定も、控えた値に一つずつ戻して保存し、機器を再起動します。再起動後にIPv6アドレスの取得、参加グループ、映像の再生を再確認し、もう一度キャプチャしてチェックサムとグループが一致するか見ます。

## まとめ

- チェックサムは擬似ヘッダーとMLDv2全体が対象で、Router Alertは含まない
- 受信側は検証してから処理し、不正なら黙って捨てる
- [invalid]の多くは送信側のチェックサムオフロードによる見かけ
- オフロードを一時的に切って手計算と照合し、最後は設定を元に戻す

## 参考資料

- IETF「RFC 3810: Multicast Listener Discovery Version 2 (MLDv2) for IPv6」: [ページ](https://datatracker.ietf.org/doc/rfc3810/) (確認日: 2026-12-14)
- IETF「RFC 4443: Internet Control Message Protocol (ICMPv6) for the IPv6 Specification」: [ページ](https://datatracker.ietf.org/doc/rfc4443/) (確認日: 2026-12-14)
- IETF「RFC 8200: Internet Protocol, Version 6 (IPv6) Specification」: [ページ](https://datatracker.ietf.org/doc/rfc8200/) (確認日: 2026-12-14)
- Wireshark「User's Guide 7.10. Checksums」: [ページ](https://www.wireshark.org/docs/wsug_html_chunked/ChAdvChecksums.html) (確認日: 2026-12-14)
- man7.org「ethtool(8)」: [ページ](https://man7.org/linux/man-pages/man8/ethtool.8.html) (確認日: 2026-12-14)
- Microsoft Learn「Disable-NetAdapterChecksumOffload」: [ページ](https://learn.microsoft.com/en-us/powershell/module/netadapter/disable-netadapterchecksumoffload) (確認日: 2026-12-14)
