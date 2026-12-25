---
layout: post
title: "IPv6のMLDと重複アドレス検出（DAD）を確認するチェックリスト"
description: "IPv6の重複アドレス検出（DAD）の仕組みを整理し、要請ノードマルチキャストとMLDスヌーピングの関係、DADが失敗・誤判定するときの見分け方、端末とルーターでの確認方法、設定を戻す手順をまとめます。"
category: network
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-9046.svg
translation_key: router-ipv6-mld-dad-checklist
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2FWi-Fi%20%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC%2F&ut=eyJwYWdlIjoidXJsIiwidHlwZSI6InRleHQiLCJjb2wiOjF9"
affiliate_advertiser: "楽天市場"
---

IPv6では、アドレスを使い始める前に「同じアドレスが他にないか」を確かめる重複アドレス検出（DAD）が動きます。DADが止まると、アドレスが付かない、または重複したまま通信が不安定になるため、マルチキャストの設定を変えたときは合わせて確認したい項目です。MLDの基本は[IPv6のMLDを確認するチェックリスト](/sns-affiliate-loop/2026/12/12/router-ipv6-mld-checklist/)、近隣テーブルは[IPv6のNDPキャッシュを確認するチェックリスト](/sns-affiliate-loop/2026/12/12/router-ipv6-ndp-cache-checklist/)、アドレスの自動生成は[SLAACを有効にする前に確認するチェックリスト](/sns-affiliate-loop/2026/12/12/router-ipv6-slaac-checklist/)も参考にしてください。

## DADとは

DADは、SLAAC・DHCPv6・手動設定のどの方法で得たユニキャストアドレスにも、割り当て前に行われます（RFC 4862）。端末は確認したいアドレスを対象にした近隣要請（NS、ICMPv6タイプ135）を、送信元を未指定（`::`）にして送ります。そのアドレスを既に使う機器がいれば、近隣広告（NA、タイプ136）で応答するため、端末は「重複」と判断してそのアドレスを使いません。確認が終わるまでのアドレスは「tentative（仮）」状態で、通常の通信には使われません。

## 要請ノードマルチキャストとMLDの関係

DADのNSは、宛先をブロードキャストではなく、要請ノードマルチキャストアドレス（`ff02::1:ff00:0/104` の下24ビットに、対象アドレスの下24ビットを載せたもの、RFC 4291）にして送ります。端末はこのグループに参加するためMLDレポートを送り、MLDスヌーピングを行うスイッチは、そのレポートを見て対象ポートへ転送します（RFC 4862）。

つまり、MLDレポートが届かない、抑制される、グループ情報が期限切れになる、といった状態では、スイッチがNSやNAを転送できず、DADは「重複なし」と誤って判断することがあります。逆に、宛先の機器からのNAだけが届けば「重複」と判定されます。無線では1パケットの取りこぼしでも誤判定しうるため、Enhanced DAD（RFC 7527）のような補強も提案されています。スイッチ側の設定は[IPv6のMLDスヌーピングを有効にする前の確認チェックリスト](/sns-affiliate-loop/2026/12/12/router-ipv6-mld-snooping-checklist/)、問い合わせ役は[IPv6のMLDクエリアを確認するチェックリスト](/sns-affiliate-loop/2026/12/12/router-ipv6-mld-querier-checklist/)で整理しています。

## DADが失敗するとき

「Duplicate」と表示されるときは、まず本当に重複しているかを疑います。同じ固定アドレスの二重設定、仮想マシンのクローン、DHCPv6の予約の重なり、同じMACアドレスを使うUSB-LANアダプタや中古機器、ルーター自身のアドレスとの衝突などが代表例です。

一方、重複がないのに失敗する、または重複があるのに成功する（後で通信が途切れる）場合は、マルチキャストの経路を疑います。MLDスヌーピングの未知グループ破棄、クエリア不在による期限切れ、レポート抑制、ファストリーブ、ICMPv6のNS/NA（タイプ135・136）を落とすファイアウォールやACL、Wi-Fiのクライアント分離やマルチキャスト→ユニキャスト変換が関わります。ICMPv6の通し方は[IPv6のICMPフィルタを確認するチェックリスト](/sns-affiliate-loop/2026/12/12/router-ipv6-icmp-filter-checklist/)も合わせて見てください。

## 切り分けの目安

| 症状 | 疑う原因 | 確認コマンドの例 |
| --- | --- | --- |
| アドレスがTentativeのまま → DADの応答待ち、または要請ノードマルチキャストが届かない | MLD/スヌーピングやファイアウォールの遮断 | `ip -6 addr show`、`Get-NetIPAddress -AddressFamily IPv6` |
| dadfailed／Duplicateと表示 → 同じアドレスを別の端末が使用 | 固定IPの重複、仮想マシンの複製 | `ip -6 neigh show`、`netsh interface ipv6 show neighbors` |
| アドレスはPreferredなのに通信できない → 近隣解決や経路の問題 | NDPキャッシュ、VLAN、端末分離 | `ping6 ff02::1:ffXX:XXXX%iface`、`dmesg | grep -i dad` |
| マルチキャストだけ届かない → MLDのクエリ／レポートの遮断 | クエリア不在、レポート抑制、ICMPv6フィルタ | `tcpdump -ni iface icmp6` |

## 確認方法

- Windows: `Get-NetIPAddress -AddressFamily IPv6 | Format-Table IPAddress, InterfaceAlias, AddressState` で、AddressStateがTentative／Duplicate／Preferredのどれかを見ます。近隣は `netsh interface ipv6 show neighbors`。
- Linux: `ip -6 addr show` で `tentative` や `dadfailed` の表示を、`ip -6 neigh show` で近隣を確認します。カーネルログは `dmesg | grep -i dad`。
- ルーター: 管理画面のIPv6アドレス一覧、またはCLIの `show ipv6 interface` などで、TENTATIVE／DUPLICATEの表示を見ます。
- パケット: Wiresharkで `icmpv6.type == 135 && ipv6.src == ::` を送信側、`icmpv6.type == 136` を応答側として追います。MLDレポート（タイプ131／143）が出ているかも確認します。
- 切り分け: 対象ポートを一つ外す、スヌーピングを一時的に無効化する、有線で直接つなぐ、の順に試し、症状が変わるかを記録します。

## 戻し方

変更前の値（スヌーピングの有効・無効、VLAN、未知グループの扱い、クエリア、ファストリーブ、ファイアウォール規則）をメモし、一度に一つだけ変更します。問題が出たら記録した値に戻して保存し、スイッチ・ルーターを再起動、端末を再接続してから、アドレス状態と主要機能を再確認します。

DADを無効化（`dad_transmits=0` など）して「つながった」ように見えても、重複が残れば通信は不安定になります。無効化は切り分けの一時手段にとどめ、重複の原因を直してください。

## まとめ

- DADはNS/NAと要請ノードマルチキャストでアドレスの重複を確かめる。MLDレポートが届かないと誤判定しうる
- Duplicate表示は、実際の重複とマルチキャスト経路の両方を疑う
- 変更は一つずつ、前の値を記録して行い、DADの無効化で終わらせず原因を直す

## 参考資料

- Internet Engineering Task Force「RFC 4862: IPv6 Stateless Address Autoconfiguration」: [ページ](https://www.rfc-editor.org/rfc/rfc4862) (確認日: 2026-12-13)
- Internet Engineering Task Force「RFC 4291: IP Version 6 Addressing Architecture」: [ページ](https://www.rfc-editor.org/rfc/rfc4291) (確認日: 2026-12-13)
- Internet Engineering Task Force「RFC 7527: Enhanced Duplicate Address Detection」: [ページ](https://www.rfc-editor.org/rfc/rfc7527) (確認日: 2026-12-13)
- Internet Engineering Task Force「RFC 4890: Recommendations for Filtering ICMPv6 Messages in Firewalls」: [ページ](https://www.rfc-editor.org/rfc/rfc4890) (確認日: 2026-12-13)
- Microsoft Learn「Get-NetIPAddress」: [ページ](https://learn.microsoft.com/en-us/powershell/module/nettcpip/get-netipaddress) (確認日: 2026-12-13)
- man7.org「ip-address(8)」: [ページ](https://man7.org/linux/man-pages/man8/ip-address.8.html) (確認日: 2026-12-13)
