---
layout: post
title: "IPv6の「Neighbor Unreachable」を調べるときのチェックリスト"
description: "IPv6で「Neighbor Unreachable（到達不能）」が出たときに、NDPの仕組みとキャッシュ、MACアドレス解決、スヌーピングや端末分離との関係を順に確認する手順をまとめます。切り分けコマンドと設定の戻し方も掲載します。"
category: network
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-1346.svg
translation_key: router-ipv6-neighbor-unreachable-checklist
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2FWi-Fi%20%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC%2F&ut=eyJwYWdlIjoidXJsIiwidHlwZSI6InRleHQiLCJjb2wiOjF9"
affiliate_advertiser: "楽天市場"
---

IPv6で「Neighbor Unreachable」と表示されるとき、多くは宛先のMACアドレスを解決できていないか、解決の応答が途中で捨てられています。キャッシュの見方は[IPv6のNDPキャッシュを確認するチェックリスト](/sns-affiliate-loop/2026/12/12/router-ipv6-ndp-cache-checklist/)、マルチキャストは[IPv6のMLDを確認するチェックリスト](/sns-affiliate-loop/2026/12/12/router-ipv6-mld-checklist/)、家庭内の切り分け全体は[自宅ネットワークの不調時の切り分け前チェックリスト](/sns-affiliate-loop/2026/12/12/home-network-troubleshooting-checklist/)で整理しています。

## 「Neighbor Unreachable」が意味すること

ICMPv6の「Address Unreachable」（Type 1、Code 3）は、次に届ける相手のリンク層アドレス（MACアドレス）を解決できなかった、と端末やルーターが知らせるメッセージです。経路がない「Network Unreachable」とは違い、宛先のIPv6アドレスは分かっているが、同じリンク上の相手が見つからない状態を表します。

NDP（近隣探索）は、ルーター発見（RS/RA）、アドレス解決（NS/NA）、重複アドレス検出、リダイレクトをICMPv6で行います。アドレス解決では、solicited-nodeマルチキャスト（ff02::1:ffXX:XXXX）へNeighbor Solicitation（Type 135）を送り、返るNeighbor Advertisement（Type 136）からMACアドレスを得ます。この往復が成立しないと「Neighbor Unreachable」になります。

## 調べる前の確認項目

| 確認項目 | 確認すること |
| --- | --- |
| エラーの出た場所 | 端末のpingか、ルーターか、アプリか。宛先はどのIPv6アドレスか |
| アドレスと経路 | リンクローカル・グローバルアドレス、インターフェース、オンリンクか、デフォルトゲートウェイ |
| NDPキャッシュ | 状態（INCOMPLETE・FAILED・STALEなど）、MACアドレス、インターフェース |
| 同一セグメントと分離 | 同じSSID・VLANか、中継機をまたいでいないか、端末分離・MLDスヌーピング |
| フィルタと機器 | ICMPv6のType 135・136、MACアドレスフィルタ、機器の電源・スリープ |

## キャッシュとMACアドレスを確認する

Windowsは `netsh interface ipv6 show neighbors`（PowerShellなら `Get-NetNeighbor -AddressFamily IPv6`）、macOSは `ndp -an`、Linuxは `ip -6 neigh show` で近隣テーブルを表示できます。ルーターは管理画面の「IPv6近隣テーブル」「NDPテーブル」などを見ます。

REACHABLEは最近応答を確認できた項目、STALEは再確認が必要な項目、DELAYとPROBEは確認中です。INCOMPLETEはMACアドレスが未解決、FAILED（Linuxなど）は応答が得られない状態で、どちらもNeighbor Advertisementが返っていません。MACアドレスが機器の表示と一致するか、正しいインターフェースかも見ます。

リンクローカルへのpingにはゾーンIDが必要です。Windowsは `ping -6 fe80::1%12`、macOSやLinuxは `ping6 fe80::1%en0` のようにインターフェース番号か名前を付けます。

## スヌーピングや端末分離との関係

- **MLDスヌーピング**: NDPはリンクローカルマルチキャストを使うため、未知のマルチキャストを落とす設定やクエリア不在のスイッチではNS/NAが届かないことがあります。RFC 4541は重要なマルチキャストの転送を求めていますが実装差があるため、設定を記録して一時的に比較します。
- **端末分離**: プライバシーセパレーター、APアイソレーション、ゲストWi-Fiは、同じサブネットでも端末どうしの通信を遮断します。ゲートウェイには届くのに、プリンターやNAS、別のPCにだけ届かないときはこれが疑わしいです。スイッチのポート分離やプライベートVLANも同様です。
- **ICMPv6フィルタ**: pingを許可していても、Type 135・136を塞ぐとNDP自体が失敗します。LAN側では通すのが基本です。

## 切り分けの順番

1. エラーの出た端末と宛先、時刻をメモする。
2. `ipconfig /all`（Windows）、`ifconfig`（macOS）、`ip -6 addr`（Linux）でアドレスとインターフェースを、`route print -6`、`netstat -rn -f inet6`、`ip -6 route` で経路とゲートウェイを確認する。
3. ゲートウェイへpingする。失敗すれば端末とAP・スイッチの間、成功して宛先だけ失敗すれば宛先か分離を疑う。
4. IPv4で同じ相手にpingし、IPv6だけ失敗するか比べる。
5. Wiresharkで `icmpv6.type == 135 || icmpv6.type == 136` を指定し、NSが出てNAが返るか見る。NAがなければ、宛先の停止、フィルタ、分離を順に疑う。
6. 有線とWi-Fi、別の端末、別のSSIDでも試す。
7. 怪しい項目だけ消す。Windowsは `netsh interface ipv6 delete neighbors <番号> <アドレス>`、Linuxは `ip -6 neigh del <アドレス> dev <インターフェース>` を使う。

## 戻し方

変更前に、管理画面の値、対象SSID・VLAN、フィルタ規則、日時をメモします。変更は一度に一つだけ行い、結果を記録します。確認後はスヌーピングや端末分離を元に戻し、Wi-Fiの再接続やルーター・APの再起動でリセットします。静的な近隣エントリは削除し、最後にアドレス取得、ゲートウェイと宛先へのping、インターネット接続を再確認します。

## まとめ

- Neighbor UnreachableはICMPv6 Type 1 Code 3で、経路がなくてもMACアドレス解決に失敗すると出る
- 近隣テーブルの状態とMACアドレス、インターフェース、リンクローカルのゾーンIDを確認する
- スヌーピング、端末分離、ICMPv6の135・136のフィルタはNS/NAを静かに落とす
- NS/NAのパケット、IPv4との比較、有線との比較で切り分け、変更は一つずつ戻す

## 参考資料

- IETF「RFC 4861 Neighbor Discovery for IPv6」: [ページ](https://www.rfc-editor.org/rfc/rfc4861) (確認日: 2026-12-13)
- IETF「RFC 4443 ICMPv6 for IPv6」: [ページ](https://www.rfc-editor.org/rfc/rfc4443) (確認日: 2026-12-13)
- IETF「RFC 4541 IGMP and MLD Snooping Switches」: [ページ](https://www.rfc-editor.org/rfc/rfc4541) (確認日: 2026-12-13)
- Microsoft「netsh」: [ページ](https://learn.microsoft.com/windows-server/administration/windows-commands/netsh) (確認日: 2026-12-13)
- Microsoft「Get-NetNeighbor」: [ページ](https://learn.microsoft.com/powershell/module/nettcpip/get-netneighbor) (確認日: 2026-12-13)
- man7「ip-neighbour」: [ページ](https://man7.org/linux/man-pages/man8/ip-neighbour.8.html) (確認日: 2026-12-13)
- Wireshark「Display Filter Reference: ICMPv6」: [ページ](https://www.wireshark.org/docs/dfref/i/icmpv6.html) (確認日: 2026-12-13)
