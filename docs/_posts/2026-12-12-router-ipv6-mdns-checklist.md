---
layout: post
title: IPv6環境でmDNSを設定する前に確認するチェックリスト
description: プリンターやNASが見つからないとき、IPv6を有効にした前後で何を確認すべきかを整理します。mDNSの仕組み、マルチキャストの許可、ファイアウォールとの関係、見えないときの切り分け、設定の戻し方までを順にまとめました。
category: network
date: "2026-12-12 00:00:00 +0900"
image: /assets/img/post-1249.svg
translation_key: router-ipv6-mdns-checklist
sponsor_unit: flets728
affiliate: true
affiliate_link: "https://rpx.a8.net/xxxxxxxx"
affiliate_advertiser: GMOとくとくBB光アクセス
affiliate_variant: fg2
affiliate_label: とくとくBB光 mini 公式サイトで確認する
head_cta_text: 詳細・申し込みはこちら →
head_cta_variant: variant_a
---




プリンターやNAS、スマート家電が見つからないとき、IPv6を有効にした直後なら、mDNS（マルチキャストDNS）の通信が止まっている可能性があります。mDNSは同じネットワーク内で機器の名前を解決する仕組みで、インターネット接続そのものとは別です。IPv6のマルチキャスト設定は[IPv6のMLDを確認するチェックリスト](/sns-affiliate-loop/2026/12/12/router-ipv6-mld-checklist/)、ルーター側の入口は[ルーターのIPv6ファイアウォール設定を変える前の確認](/sns-affiliate-loop/2026/12/12/router-ipv6-firewall-checklist/)、全体の切り分けは[自宅ネットワークの不調時の切り分け前チェックリスト](/sns-affiliate-loop/2026/12/12/home-network-troubleshooting-checklist/)も参考にしてください。

## mDNSとは

mDNSは、DNSサーバーを使わずに、同じリンク内の機器へ「この名前はこのアドレス」と問い合わせる仕組みです。仕様はRFC 6762、サービス名の一覧はRFC 6763で定められ、UDPの5353番ポートを使います。IPv4では224.0.0.251、IPv6ではff02::fbというマルチキャストアドレス宛に送られます。

`printer.local` のような `.local` で終わる名前が代表例です。IPv6のマルチキャストはリンク内にとどまるため、ルーターを越えて別のネットワークへ転送されることは通常ありません。インターネット上の通常のDNSとは別物で、Webサイトの表示には関係しません。

## 必要になる場面

- プリンターや複合機を自動で見つけるとき
- NASの共有フォルダや管理画面を名前で探すとき
- AirPlay、Chromecast、スマートスピーカーなどの機器検出
- ビデオ会議やファイル共有アプリの相手探索

普段のWeb閲覧はmDNSが止まっていても動きます。一方、同じLAN内の機器どうしが名前で見つからないときは、mDNSを疑う価値があります。

## マルチキャストの許可

mDNSはマルチキャストなので、マルチキャストの制限やスヌーピングの影響を受けます。設定を変える前に次を確認します。

| 確認項目 | 確認すること |
| --- | --- |
| 同じセグメントか | 端末と機器が同じSSID・同じVLANにつながっているか |
| 端末分離 | プライバシーセパレーターやAPアイソレーションが有効になっていないか |
| ゲストWi-Fi | ゲスト用ネットワークでは機器どうしの通信が遮断されていないか |
| MLDスヌーピング | ff02::fbを含む未知のマルチキャストを落としていないか |
| 中継機・メッシュ | 中継機を経由したときにだけ失敗しないか |
| mDNSリピーター | サブネットを分けている場合に転送機能が必要か |

MLDスヌーピングを丸ごと無効にすると、IPv6の近隣探索まで影響が出ることがあります。まずスヌーピングの状態とクエリアの有無を記録し、未知のマルチキャストの扱いだけを一時的に変えて比較するのが安全です。

## ファイアウォールとの関係

LAN側でUDP 5353の受信を塞ぐと、mDNSは動きません。WAN側で5353を開放する必要はなく、ポート転送もしません。

Windowsでは、ネットワークの種類が「プライベート」になっているか、ファイアウォールで「ネットワーク探索」が許可されているかを確認します。`Get-NetConnectionProfile` で現在の分類を確認でき、公共ネットワークのままだと探索が制限されます。IPv6のファイアウォール規則がLAN内のマルチキャストまで遮断していないかも見ます。

## プリンターやNASが見えないとき

1. 端末と機器が同じSSID・同じネットワークか確認する。
2. プリンターやNASの管理画面でIPアドレスと`.local`名を控える。
3. 名前解決を試す。macOSは `dns-sd -B _ipp._tcp`、Linuxは `avahi-browse -a`、Windowsは対応していれば `ping ホスト名.local` を使う。
4. UDP 5353を誰が待ち受けているか見る。Windowsは `netstat -ano | findstr 5353`、Linuxは `ss -ulpn | grep 5353`。
5. Wiresharkで `udp.port == 5353` を指定し、問い合わせと応答が出ているか確認する。
6. IPv4では見つかりIPv6だけ失敗するなら、1台だけIPv6を一時的に無効にして比べる。元の設定は必ず記録する。
7. NASはmDNSを使わない共有方法（IPアドレス直指定やSMB）もあるため、名前で見えないだけで機器が壊れているとは限らない。

プリンター側の接続手順は[プリンターをWi-Fiにつなぐチェックリスト](/sns-affiliate-loop/2026/12/13/printer-wifi-setup-checklist/)、機種の選び方は[在宅ワーク用プリンターの選び方の導入前確認](/sns-affiliate-loop/2026/12/12/printer-selection-checklist/)も参考になります。

## 戻し方

変更前に、管理画面の値、対象VLAN、ファイアウォール規則、日時をメモします。変更は一度に一つだけ行い、失敗したら最後の変更から戻します。

戻したあとは、ルーターと端末を再起動し、IPv6アドレスの取得、主要な機器の検出、インターネット接続を再確認します。macOSは `sudo killall -HUP mDNSResponder`、Linuxは `sudo systemctl restart avahi-daemon` で名前解決の状態をリセットできます。Windowsの `ipconfig /flushdns` は通常のDNS用で、mDNSのキャッシュには効かない点に注意してください。

## まとめ

- mDNSはUDP 5353とマルチキャスト（IPv6はff02::fb）を使う、リンク内限定の名前解決
- 変える前に、同一セグメントか、端末分離、MLDスヌーピング、ファイアウォールを確認する
- 見えないときは名前解決、5353の待ち受け、パケットの順で切り分ける
- 設定は一つずつ変え、記録した値に戻して再起動後に再確認する

## 参考資料

- IETF「RFC 6762 Multicast DNS」: [ページ](https://www.rfc-editor.org/rfc/rfc6762) (確認日: 2026-12-13)
- IETF「RFC 6763 DNS-Based Service Discovery」: [ページ](https://www.rfc-editor.org/rfc/rfc6763) (確認日: 2026-12-13)
- Apple「Bonjour」: [ページ](https://developer.apple.com/bonjour/) (確認日: 2026-12-13)
- Microsoft「ipconfig」: [ページ](https://learn.microsoft.com/ja-jp/windows-server/administration/windows-commands/ipconfig) (確認日: 2026-12-13)
- Microsoft「Windows のヘルプとラーニング」: [ページ](https://support.microsoft.com/ja-jp/windows) (確認日: 2026-12-13)
- 総務省「無線LAN（Wi-Fi）の安全な利用」: [ページ](https://www.soumu.go.jp/main_sosiki/cybersecurity/wi-fi/) (確認日: 2026-12-13)
- IANA「Service Name and Transport Protocol Port Number Registry」: [ページ](https://www.iana.org/assignments/service-names-port-numbers/service-names-port-numbers.xhtml) (確認日: 2026-12-13)
