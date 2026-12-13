---
layout: post
title: IPv6のマルチキャストDNS（mDNS）を設定する前の確認チェックリスト
description: "プリンターやNASが見えないときに設定をいじる前に、mDNSと通常のDNSの違い、ff02::fbの届く範囲、ファイアウォールとMLDスヌーピングの見どころ、戻し方を順に確認します。"
category: network
date: "2026-12-12 00:00:00 +0900"
image: /assets/img/post-1303.svg
translation_key: router-ipv6-multicast-dns-checklist
sponsor_unit: flets728
affiliate: true
affiliate_link: "https://rpx.a8.net/xxxxxxxx"
affiliate_advertiser: GMOとくとくBB光アクセス
affiliate_variant: fg2
affiliate_label: とくとくBB光 mini 公式サイトで確認する
head_cta_text: 詳細・申し込みはこちら →
head_cta_variant: variant_a
---




プリンターやNAS、スマートスピーカーが見つからないとき、IPv6を有効にした直後ならmDNS（マルチキャストDNS）の通信を疑う場面があります。ただし、いきなりルーターやファイアウォールの設定を変える前に、「mDNSは何をする仕組みで、どこまで届くのか」を押さえておくと、切り分けが早くなります。mDNSの基本的な確認項目は[IPv6環境でmDNSを設定する前に確認するチェックリスト](/sns-affiliate-loop/2026/12/12/router-ipv6-mdns-checklist/)、マルチキャスト制御は[IPv6のMLDを確認するチェックリスト](/sns-affiliate-loop/2026/12/12/router-ipv6-mld-checklist/)、全体的な切り分けは[自宅ネットワークの不調時の切り分け前チェックリスト](/sns-affiliate-loop/2026/12/12/home-network-troubleshooting-checklist/)も参考にしてください。

## mDNSとDNSの違い

名前を引くという目的は同じでも、問い合わせの向き先と届く範囲が違います。

| 項目 | 通常のDNS | mDNS |
| --- | --- | --- |
| 問い合わせ先 | 設定したDNSサーバー | 同じリンク内の全ノード（マルチキャスト） |
| ポート | UDP/TCP 53 | UDP 5353 |
| 名前の例 | example.com | printer.local |
| サーバー | 必要 | 不要（各機器が自分で応答） |
| 届く範囲 | インターネットを含む広い範囲 | 同一リンク（ルーターを越えない） |

通常のDNSはサーバーに尋ねて答えを受け取ります。mDNSは`.local`のような名前を、同じネットワークに「誰か知らないか」と一斉に問い合わせ、該当する機器が自分で応答します。Webサイトの表示はmDNSが止まっていても動くため、「インターネットは繋がるのに機器だけ見えない」場合はmDNSを疑う価値があります。

## ff02::fbの役割

mDNSが使うIPv6のマルチキャストアドレスが `ff02::fb` です。先頭の `ff02::/16` は「リンク内限定」のスコープを持つマルチキャスト（RFC 4291）で、ルーターは通常これを別のネットワークへ転送しません。末尾の `fb` は16進数の251で、IPv4の `224.0.0.251` と同じ下位バイトにそろえられています。

mDNSを使う機器は、このグループに参加（join）して問い合わせと応答を `ff02::fb:5353` 宛に送ります。Ethernet上の宛先MACアドレスは `33:33:00:00:00:fb` です。リンク内限定アドレスなので、`ping` を試すときもインターフェース（ゾーン）の指定が必要です（例: `ping ff02::fb%eth0`）。参加者を管理するのがMLD（RFC 3810）で、スイッチのスヌーピングはこの参加情報を使って転送先を絞ります。

## 必要になる場面

- プリンターや複合機を自動検出するとき
- NASの管理画面や共有フォルダを名前で開くとき
- AirPlay、Chromecast、スマートスピーカーなどの機器検出
- 会議アプリやファイル共有アプリの相手探索

逆に、Web閲覧、メール、インターネット越しのビデオ会議は、mDNSが止まっていても多くは動きます。IPアドレスを直接指定して使えるなら、mDNSに依存せずに運用する方法もあります。

## ファイアウォールとスヌーピング

LAN側でUDP 5353の受信が塞がれるとmDNSは動きません。WAN側で5353を開放する必要はなく、ポート転送もしません。IPv6のファイアウォールは既定で内向きを拒否することが多いため、リンク内マルチキャストや5353が例外になっているかを確認します。

Windowsではネットワークの種類が「プライベート」か、探索が許可されているかを見ます（`Get-NetConnectionProfile` で分類を確認）。加えて、プライバシーセパレーター、APアイソレーション、ゲストWi-Fi、中継機やメッシュ経由かどうかも確認します。

MLDスヌーピングは、未知のマルチキャストを落とす設定だと `ff02::fb` が届かないことがあります。ただしスヌーピングを丸ごと無効にするとIPv6の近隣探索にも影響するため、状態とクエリアの有無を記録し、未知グループの扱いだけを一時的に変えて比較するのが安全です。

## プリンターやNASが見えないとき

1. 端末と機器が同じSSID・同じVLANか確認する。
2. 機器の管理画面でIPアドレスと`.local`名を控える。
3. 名前解決を試す（macOS: `dns-sd -B _ipp._tcp`、Linux: `avahi-browse -a`、Windows: `ping ホスト名.local`）。
4. UDP 5353の待ち受けを確認する（Windows: `netstat -ano | findstr 5353`、Linux: `ss -ulpn | grep 5353`）。
5. Wiresharkで `udp.port == 5353` を指定し、問い合わせと応答が出ているか見る。
6. IPv4では見つかりIPv6だけ失敗するなら、1台だけIPv6を一時的に無効にして比べる。元の設定は必ず記録する。
7. NASはIPアドレス直指定やSMBなど、mDNS以外の共有方法もある。名前で見えないだけで故障とは限らない。

## 戻し方

変更前に、管理画面の値、対象VLAN、ファイアウォール規則、日時をメモします。変更は一度に一つだけ行い、失敗したら最後の変更から戻します。

戻したあとは、ルーターと端末を再起動し、IPv6アドレスの取得、機器の検出、インターネット接続を再確認します。名前解決の状態は、macOSなら `sudo killall -HUP mDNSResponder`、Linuxなら `sudo systemctl restart avahi-daemon` でリセットできます。Windowsの `ipconfig /flushdns` は通常のDNS用のキャッシュを消すもので、mDNSには効かない点に注意してください。

## まとめ

- mDNSはUDP 5353とマルチキャスト（IPv6はff02::fb）を使う、リンク内限定の名前解決
- ff02::fbはリンク内スコープで、ルーターを越えない。MACは33:33:00:00:00:fb
- 変える前に、同一セグメント、端末分離、MLDスヌーピング、UDP 5353の許可を確認する
- 見えないときは名前解決、5353の待ち受け、パケットの順で切り分ける
- 設定は一つずつ変え、記録した値に戻して再起動後に再確認する

## 参考資料

- IETF「RFC 6762 Multicast DNS」: [ページ](https://www.rfc-editor.org/rfc/rfc6762) (確認日: 2026-12-13)
- IETF「RFC 6763 DNS-Based Service Discovery」: [ページ](https://www.rfc-editor.org/rfc/rfc6763) (確認日: 2026-12-13)
- IETF「RFC 4291 IP Version 6 Addressing Architecture」: [ページ](https://www.rfc-editor.org/rfc/rfc4291) (確認日: 2026-12-13)
- IETF「RFC 3810 Multicast Listener Discovery Version 2」: [ページ](https://www.rfc-editor.org/rfc/rfc3810) (確認日: 2026-12-13)
- IANA「Service Name and Transport Protocol Port Number Registry」: [ページ](https://www.iana.org/assignments/service-names-port-numbers/service-names-port-numbers.xhtml) (確認日: 2026-12-13)
- Apple「Bonjour」: [ページ](https://developer.apple.com/bonjour/) (確認日: 2026-12-13)
