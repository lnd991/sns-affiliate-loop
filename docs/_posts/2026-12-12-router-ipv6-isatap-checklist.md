---
layout: post
title: ISATAPを使う・無効化する前に確認するチェックリスト
description: ISATAPの仕組みと社内IPv4ネットワークでのIPv6移行、ルーター広告（RA）の扱い、使う場面と注意点、Windowsでの無効化と元に戻す手順を整理します。
category: network
date: "2026-12-12 00:00:00 +0900"
image: /assets/img/post-1286.svg
translation_key: router-ipv6-isatap-checklist
sponsor_unit: flets728
affiliate: true
affiliate_link: "https://rpx.a8.net/xxxxxxxx"
affiliate_advertiser: GMOとくとくBB光アクセス
affiliate_variant: fg2
affiliate_label: とくとくBB光 mini 公式サイトで確認する
head_cta_text: 詳細・申し込みはこちら →
head_cta_variant: variant_a
---




ISATAP（Intra-Site Automatic Tunnel Addressing Protocol）は、社内のIPv4ネットワークの上にIPv6を通す仕組みです。インターネット接続ではなく、IPv4網をIPv6のリンクに見立てて端末とルーターをつなぎます。トンネル全般は[IPv6トンネル接続を使う前に確認するチェックリスト](/sns-affiliate-loop/2026/12/12/router-ipv6-tunnel-checklist/)、ネットワークの安全設定は[自宅ネットワークの安全設定を導入前に確認するチェックリスト](/sns-affiliate-loop/2026/12/12/home-network-security-checklist/)も参考にしてください。

## ISATAPとは

RFC 5214で情報（Informational）として仕様化され、デュアルスタックのノードをIPv4ネットワーク越しにつなぎます。IPv4網をリンク層とみなし、IPv6パケットをIPv4で包んで（プロトコル番号41）転送します。プライベートIPv4でも動作する点が、公開IPv4アドレスを必要とする6in4などの固定トンネルと異なります。

## 社内IPv4ネットワークでのIPv6移行の仕組み

ISATAPアドレスは後半64ビットにIPv4アドレスを埋め込み、インターフェース識別子は `0000:5EFE:w.x.y.z`（プライベートIPv4）または `0200:5EFE:w.x.y.z`（グローバルに一意なIPv4）になります（RFC 5214）。

端末はポテンシャルルーターリスト（PRL）からISATAPルーターのIPv4アドレスを知ります。PRLは手動設定、DNS名（慣例は `isatap.example.com`）、DHCPv4のベンダー固有オプションなどから得られます。端末は各アドレスへ直接ルーター要請（RS）を送り、返ってくるルーター広告（RA）からプレフィックスを得てアドレスを自動設定します。

## ルーター広告の考え方

通常のRAはリンク内へマルチキャストされますが、ISATAPのリンクはIPv4網全体に広がるNBMA（非ブロードキャスト多重アクセス）で、マルチキャストを使えません（RFC 5214）。そのためRAは要請した端末へ直接（ユニキャスト）送られ、端末は送信元がPRLのIPv4アドレスを埋め込んだリンクローカルISATAPアドレスかどうかを検査します。PRLは「信頼するルーターの一覧」であり、書き換えられると偽のルーターを受け入れてしまいます。RAの項目は[ルーターのIPv6ルーター広告（RA）を確認するチェックリスト](/sns-affiliate-loop/2026/12/12/router-ipv6-radvd-checklist/)、スイッチ側の受信制限は[ルーターのIPv6 RA Guard設定を確認するチェックリスト](/sns-affiliate-loop/2026/12/12/router-ipv6-ra-guard-checklist/)で整理しています。

## 使う場面と注意

向くのは、IPv6を直接流せない社内IPv4網で、IPv6対応の社内サービスや管理システムへ段階的に移行する場合や検証環境です。インターネットへのIPv6接続には向きません。

- リンクが社内全体に広がるため、境界でIPv4の入力フィルタとプロトコル41のフィルタを行う（RFC 5214）。
- PRLのDNSや設定を保護し、古いエントリを残さない。
- カプセル化でMTUが実質的に小さくなるため、大きなパケットで不具合が出ないか確認する。
- WindowsではISATAPもTeredoも既定で無効（Microsoft）。正当なルーターがない限り有効化しない。

## 導入前の確認項目

| 確認項目 | 確認すること |
| --- | --- |
| 目的 | 社内のどのIPv6サービスに、どの端末から接続するのか |
| ルーター | ISATAPルーターのIPv4アドレス、PRLのDNS登録名、管理者 |
| プレフィックス | RAで配るプレフィックス、寿命、既定ルート |
| IPv4の状態 | 固定かDHCPか、プライベートかグローバルか（識別子の形が変わる） |
| 境界の防御 | プロトコル41の通過制限、IPv4入力フィルタ、不要な外向き接続 |
| 現状値と戻し方 | `netsh interface isatap show state`、ルーター設定、レジストリやグループポリシーの値、元の状態 |

## 無効化の手順（Windows）

状態を確認します。

```powershell
netsh interface isatap show state
netsh interface isatap show router
```

無効化するには次を実行します。

```powershell
netsh interface isatap set state disabled
```

全体のポリシーで止める場合は、グループポリシーの「コンピューターの構成 > 管理用テンプレート > ネットワーク > TCP/IP 設定 > IPv6 移行テクノロジ」で「ISATAP の状態」を「無効」にします。レジストリの `DisabledComponents`（`Tcpip6\Parameters`）にもISATAP用のビットがありますが、数値の意味はOS版で変わりうるため、Microsoftの表を確認して変更前の値を控えます。MicrosoftはIPv6自体の無効化やアダプターからのバインド解除を推奨していません。ISATAPだけを止めます。反映は `ipconfig /all` のisatapトンネルアダプター、`netsh interface ipv6 show interfaces`、IPv4のWeb閲覧で確認します。

## 戻し方

1. `netsh interface isatap set state default` を実行する（もともと有効だったなら `enabled`）。グループポリシーやレジストリを変えた場合は元の値に戻して再起動する。
2. ルーター設定を戻す: `netsh interface isatap set router <名前> state=enabled`（`<名前>` は `show router` の表示名）。
3. Wi-Fiか有線を再接続し、`ipconfig /all` と `ping -6` で社内のIPv6アドレスへの到達と名前解決を確認する。
4. Web閲覧、メール、VPNなどIPv4が壊れていないか確認する。
5. 戻らないときはルーター、回線終端装置、端末の順に再起動し、変更内容を履歴に残す。

## まとめ

- ISATAPはIPv4網をIPv6のリンクとして使う社内向けトンネルで、インターネット接続用ではない
- アドレスにIPv4が埋め込まれ、PRLでルーターを発見してRAを直接受け取る
- PRLと境界のプロトコル41フィルタを守り、MTUとIPv4への影響を確認する
- Windowsは既定で無効。有効化・無効化の前に現状値と戻し方を控える

## 参考資料

- IETF「RFC 5214: Intra-Site Automatic Tunnel Addressing Protocol (ISATAP)」: [ページ](https://datatracker.ietf.org/doc/html/rfc5214) (確認日: 2026-12-13)
- IETF「RFC 4861: Neighbor Discovery for IP version 6 (IPv6)」: [ページ](https://datatracker.ietf.org/doc/html/rfc4861) (確認日: 2026-12-13)
- Microsoft Learn「Configure IPv6 for advanced users - Windows Server」: [ページ](https://learn.microsoft.com/en-us/troubleshoot/windows-server/networking/configure-ipv6-in-windows) (確認日: 2026-12-13)
- Microsoft Learn「netsh interface」: [ページ](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/netsh-interface) (確認日: 2026-12-13)
