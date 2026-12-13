---
layout: post
title: MLDv2のSSMでRouter Alertを確認するチェックリスト
description: MLDv2のSSMクエリとレポートに付くRouter Alertの意味、ホップリミット1との関係、ファイアウォールやスイッチで落とされたときの症状、Wiresharkでの確認と設定を戻す手順をまとめます。
category: network
date: "2026-12-12 00:00:00 +0900"
image: /assets/img/post-50163-router-ipv6-mld-ssm-router-alert-checklist.svg
translation_key: router-ipv6-mld-ssm-router-alert-checklist
sponsor_unit: flets728
affiliate: true
affiliate_link: "https://rpx.a8.net/xxxxxxxx"
affiliate_advertiser: GMOとくとくBB光アクセス
affiliate_variant: fg2
affiliate_label: とくとくBB光 mini 公式サイトで確認する
head_cta_text: 料金プランを比較する →
head_cta_variant: variant_c
---




SSM（送信元指定マルチキャスト）の映像が急に止まる、端末は参加しているのにルーターの一覧に出ない、といったとき、ホップリミットや送信元アドレスばかりを見てRouter Alertを見落とすことがあります。MLD全体は[IPv6のMLD確認チェックリスト](/sns-affiliate-loop/2026/12/12/router-ipv6-mld-checklist/)、SSMの基本は[MLDv2のSSM確認チェックリスト](/sns-affiliate-loop/2026/12/12/router-ipv6-mld-ssm-checklist/)、ホップリミットとの関係は[MLDv2のホップリミット確認チェックリスト](/sns-affiliate-loop/2026/12/12/router-ipv6-mld-ssm-hop-limit-checklist/)、拡張ヘッダー全体は[IPv6のHop-by-Hop確認チェックリスト](/sns-affiliate-loop/2026/12/12/router-ipv6-hop-by-hop-checklist/)で扱っています。

## Router Alertとは

Router Alertは、IPv6のHop-by-Hopオプションの一種です。オプション型番号は5、長さは2で、値が0なら「マルチキャストリスナー探索（MLD）のメッセージ」を意味します（RFC 2711）。ルーターは、自分宛てでないパケットでもこのオプションがあれば中身を確認します。反対に、オプションがなければ、宛先でないパケットをわざわざ解析する必要はありません。

決まりごとは次のとおりです。

- 1つのHop-by-Hopヘッダーに置けるRouter Alertは1つだけ
- Hop-by-HopヘッダーはIPv6基本ヘッダーの直後にある
- 最終的な宛先のホストはRouter Alertを無視する
- ルーターが値0以外を知らない場合、その値は黙って読み飛ばされる

なお、Router Advertisement（ルーター広告）とは別物です。略すとどちらも「RA」になるため、ログや設定項目を読むときは文脈で確かめます。

## MLDv2での扱い

RFC 3810は、MLDv2のすべてのメッセージを「リンクローカル送信元」「ホップリミット1」「Hop-by-HopヘッダーのRouter Alert付き」で送るよう定めています。Router Alertが必要な理由は、ルーター自身が関心を持たないマルチキャストアドレス宛てのメッセージでも、ルーターに中身を見せるためです。

受け取る側は、クエリでもレポートでも、送信元がリンクローカルアドレスか、ホップリミットが1か、Router Alertがあるかを検査し、どれかが欠けるとパケットを破棄します。レポートは、まだリンクローカルアドレスがない場合に送信元を未指定（::）にできますが、クエリは有効なリンクローカル送信元でなければなりません。

SSMでは、レポート（ICMPv6タイプ143）にINCLUDE(S)などのレコードが入り、クエリ（タイプ130）には送信元リストが入ることがあります。種別が違っても、Router Alertとホップリミットの検査は共通です。

## ホップリミットとの関係

ホップリミット1は、パケットをリンクの外へ出さないための値です。Router Alertは、ルーターに「宛先でなくても中身を見る」よう促すためのオプションです。この二つは役割が違い、両方そろって初めてMLDが成立します。

- ホップリミットだけ1でも、Router Alertがなければ仕様上は破棄される
- Router Alertだけあっても、ホップリミットが1でなければ破棄される
- 送信元がリンクローカルでなければ、これも破棄される

ホップリミットを64や128に上げて様子を見るのは逆効果です。遠くまで届くようにはならず、同じリンク上でも捨てられます。

## ファイアウォールやスイッチでの扱い

Router AlertはHop-by-Hopヘッダーの中にあるため、IPv6拡張ヘッダーをまとめて遮断する設定の影響を受けます。

- ファイアウォール: Hop-by-HopやICMPv6の130・143を落としていないか。nftablesやip6tablesで`ip6 nexthdr 0 drop`、`-m hbh -j DROP`のような規則があると止まる
- スイッチ: MLDスヌーピングはL2でICMPv6の種別とレコードを見るため、Router Alertそのものを必要としない。ただしL3機能やACL、IPv6ファーストホップセキュリティでHop-by-Hopを落とす設定があると影響する
- 仮想環境: 仮想スイッチ、コンテナのネットワーク、VPNやトンネルが拡張ヘッダーを落とす、あるいは書き換えることがある
- ルーター: Router Alert付きパケットの処理をレート制限している機種がある（RFC 2711のセキュリティ考慮）

スヌーピングスイッチはL2で転送するため、ルーターに届いていなくても一時的に映像が再生でき、症状を隠すことがあります。「再生できる＝MLDが正しい」とは限りません。

## 確認方法

変更前に、ホップリミット、Router Alertの有無と値、送信元、MLDのバージョン、参加グループと（S,G）を記録します。

| 確認項目 | 確認すること |
| --- | --- |
| Router Alertの有無 | Hop-by-Hopヘッダーに型5・値0があるか |
| Router Alertの位置 | Hop-by-HopがIPv6基本ヘッダーの直後にあるか |
| ホップリミット | クエリとレポートがともに1か |
| 送信元 | クエリはリンクローカル、レポートはリンクローカルまたは::か |
| MLDの種別 | 130と143、SSMのレコード種別（INCLUDE/EXCLUDE） |
| 経路機器 | ファイアウォール、スイッチ、仮想NICが遮断していないか |
| 戻し方 | 変更前の設定値と参加状態を控えたか |

1. Wiresharkで `icmpv6.type == 130 || icmpv6.type == 143` を追い、IPv6のHop Limitと送信元を読む
2. パケット詳細で「IPv6 Hop-by-Hop Option: Router Alert」を開き、値が0（MLD）か確認する
3. tcpdumpでは `tcpdump -i <インターフェース> -n -vv 'ip6 protochain 58'` を使い、`router alert` と `hlim 1` を確認する
4. 端末の参加はWindowsなら `netsh interface ipv6 show joins`、Linuxなら `ip -6 maddr show dev <インターフェース>`
5. ルーターは `show ipv6 mld groups detail`、`show ipv6 mroute`、`show ipv6 pim` など（機種による）で（S,G）を見る
6. 実際に映像を再生し、参加表示と再生の両方で確認する

Router Alertが付いているのに止まる場合は、値が0か、Hop-by-Hopが先頭にあるか、ファイアウォールのログに破棄が出ていないかを順に見ます。

## 戻し方

変更は一度に一つだけ戻し、日時と設定値をメモします。追加したファイアウォール規則は同じ内容で削除し、スイッチのACLや拡張ヘッダー遮断を元に戻して保存、機器を再起動して端末を再接続します。

戻した後は、再度キャプチャしてRouter Alertとホップリミット1、端末とルーターの参加一覧、映像の再生を確認します。スヌーピングが原因かを切り分けたいときは、一時的に未知のマルチキャストを全ポートへ流す設定がある機種もあります。レート制限が疑わしい場合は、設定値を確認してから戻します。

## まとめ

- Router AlertはHop-by-Hopオプションで、MLDでは値0を使う
- MLDv2はリンクローカル送信元・ホップリミット1・Router Alert付きで送る
- 受け取る側は三つを検査し、どれかが欠けると破棄する
- ファイアウォールやスイッチがHop-by-Hopを落とすと、映像が止まることがある
- 変更前の値を記録し、一度に一つ戻してから再確認する

## 参考資料

- IETF「RFC 3810: Multicast Listener Discovery Version 2 (MLDv2) for IPv6」: [ページ](https://www.rfc-editor.org/rfc/rfc3810.txt) (確認日: 2026-12-14)
- IETF「RFC 2711: IPv6 Router Alert Option」: [ページ](https://www.rfc-editor.org/rfc/rfc2711.txt) (確認日: 2026-12-14)
- IETF「RFC 8200: Internet Protocol, Version 6 (IPv6) Specification」: [ページ](https://www.rfc-editor.org/rfc/rfc8200.txt) (確認日: 2026-12-14)
- IETF「RFC 4604: Using IGMPv3 and MLDv2 for Source-Specific Multicast」: [ページ](https://www.rfc-editor.org/rfc/rfc4604.txt) (確認日: 2026-12-14)
- IETF「RFC 4541: Considerations for IGMP and MLD Snooping Switches」: [ページ](https://www.rfc-editor.org/rfc/rfc4541.txt) (確認日: 2026-12-14)
- IETF「RFC 9098: Operational Implications of IPv6 Packets with Extension Headers」: [ページ](https://www.rfc-editor.org/rfc/rfc9098.txt) (確認日: 2026-12-14)
