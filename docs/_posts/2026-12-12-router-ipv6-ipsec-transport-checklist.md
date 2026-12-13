---
layout: post
title: IPv6のIPsec（トランスポートモード）を確認するチェックリスト
description: IPv6でIPsecのトランスポートモードを使うときに、AHとESPの違い、IKEv2とポリシー・SAの関係、許可しておくICMPv6、確認コマンド、元に戻す手順を順に整理します。
category: network
date: "2026-12-12 00:00:00 +0900"
image: /assets/img/post-1371.svg
translation_key: router-ipv6-ipsec-transport-checklist
sponsor_unit: flets728
affiliate: true
affiliate_link: "https://rpx.a8.net/xxxxxxxx"
affiliate_advertiser: GMOとくとくBB光アクセス
affiliate_variant: fg2
affiliate_label: とくとくBB光 mini 公式サイトで確認する
head_cta_text: 料金プランを比較する →
head_cta_variant: variant_c
---




トランスポートモードは、通信する2台の機器（ホスト同士）の間を保護する方式で、元のIPv6ヘッダはそのまま残り、AHまたはESPのヘッダがTCPやUDP、ICMPv6などの上位プロトコルの手前に挿入されます。拠点間VPNのように、パケット全体を新しいヘッダで包み直すのはトンネルモードです。導入前の全般的な準備は[IPsecをIPv6で使う前の確認](/sns-affiliate-loop/2026/12/12/router-ipv6-ipsec-checklist/)、ICMPv6の絞り込みは[IPv6のICMPフィルタ設定を変える前の確認](/sns-affiliate-loop/2026/12/12/router-ipv6-icmp-filter-checklist/)、自宅全体の方針は[自宅ネットワークの安全設定を導入前に確認するチェックリスト](/sns-affiliate-loop/2026/12/12/home-network-security-checklist/)が参考になります。

## AHとESPの違い

| 項目 | AH（プロトコル番号51） | ESP（プロトコル番号50） |
| --- | --- | --- |
| 守る範囲 | 認証と完全性。暗号化はしない | 暗号化。認証との組み合わせも可能 |
| 対象 | ペイロードに加え、IPv6ヘッダの不変部分も認証対象 | 主にペイロード（トランスポートモードでは上位プロトコル以下） |
| NATとの相性 | アドレスを含めて認証するため、NAT越えと相容れない | NAT-T（UDP 4500）で越えられる場合がある |
| 向く場面 | 改ざん検知だけを優先する限定的な用途 | 一般の暗号化通信 |

迷ったらESPを基本にし、AHは相手との取り決めと必要性がはっきりしている場合だけ検討します。両方を同時に使う構成もありますが、処理が二重になるため、本当に必要かを先に確認します。

## IKEv2・ポリシー・SAの関係

- IKEv2は、鍵交換とSAの生成を行う制御用の通信です。UDP 500を使い、NATの内側ではUDP 4500も使います。
- ポリシー（SPD）は「どの通信を保護するか」を、送信元・宛先アドレス、上位プロトコル、ポート、方向で決めます。
- SA（SAD）は、実際に確立された鍵・SPI・暗号方式を持ちます。

ポリシーに一致してもSAがなければ通信は保護されず、逆にSAがあってもポリシーの条件（例: ICMPv6を含めていない）から外れた通信は対象外になります。「ネゴシエーション成功」と「目的の通信が保護された」は別だと考え、両方を確認してください。

## 必要なICMPv6の許可

ICMPv6を止めると、名前解決以前に通信が成立しません。最低限、次の種類を確認します。

- 近隣要請・近隣広告（135・136）、ルーター要請・広告（133・134）: アドレス解決と経路情報に必要
- Packet Too Big（2）: 経路MTU探索に必要。止めると大きなパケットで接続が固まることがある
- 宛先到達不能（1）、Time Exceeded（3）: 失敗理由の通知
- Echo要求・応答（128・129）: 動作確認用

ポリシーの既定動作を「一致しない通信は破棄」にしている場合、ICMPv6を保護対象にするか、バイパスさせるかを決めておきます。ここを曖昧にすると「つながるはずの相手だけ切れる」症状になります。

## 確認コマンド

- Linux: `ip -6 xfrm state` と `ip -6 xfrm policy` でSAとポリシーを表示し、バイト数のカウンタが増えるかを見ます。`ping -6` で疎通、`tcpdump` やWiresharkでAH/ESPが見えるかを確認します。
- Windows: `Get-NetIPsecRule`、`Get-NetIPsecMainModeSA`、`Get-NetIPsecQuickModeSA` で設定とSAを確認します。疎通は `ping -6` などIPv6を明示できる手段を使います。
- ルーター: 画面の名称は機種で異なりますが、IKE/SAの状態、送受信カウンタ、ポリシーの方向（送信・受信）を同じように読みます。

片方向だけカウンタが増える場合は、相手側のポリシーや経路、ファイアウォールの許可漏れを疑います。

## 戻し方

- 変更前の設定を保存し、遠隔操作だけに頼らず、本体に直接つなぐ手段を用意しておきます。IPsecの設定ミスは管理画面への接続自体を断つことがあります。
- Linuxでの例: `ip -6 xfrm policy flush`、`ip -6 xfrm state flush`。IPv6のIPsecをまとめて消すため、他の用途で使っていないか確認してから実行します。
- Windowsでの例: `Remove-NetIPsecRule`（または `Set-NetIPsecRule -Enabled No`）。
- ルーター: 保存した設定に戻すか、設定前の状態に戻して再起動します。
- 戻した後は、NDPが動くか、`ping -6` が通るか、ポリシーとSAが消えたかを同じコマンドで確認します。

## まとめ

- トランスポートモードでは元のIPv6ヘッダが残り、AHかESPが上位プロトコルの手前に挿入される
- 暗号化が目的ならESPを基本にし、AHはNATとの相性と必要性を確認してから選ぶ
- ポリシーとSAを両方確認し、ICMPv6（NDP・Packet Too Big・Echo）を止めない
- 変更前に設定と現地操作の手段を残し、戻した後は同じコマンドで状態を確認する

## 参考資料

- RFC 8200「Internet Protocol, Version 6 (IPv6) Specification」: [ページ](https://www.rfc-editor.org/rfc/rfc8200) (確認日: 2026-12-13)
- RFC 4301「Security Architecture for the Internet Protocol」: [ページ](https://www.rfc-editor.org/rfc/rfc4301) (確認日: 2026-12-13)
- RFC 4302「IP Authentication Header」: [ページ](https://www.rfc-editor.org/rfc/rfc4302) (確認日: 2026-12-13)
- RFC 4303「IP Encapsulating Security Payload (ESP)」: [ページ](https://www.rfc-editor.org/rfc/rfc4303) (確認日: 2026-12-13)
- RFC 7296「Internet Key Exchange Protocol Version 2 (IKEv2)」: [ページ](https://www.rfc-editor.org/rfc/rfc7296) (確認日: 2026-12-13)
- RFC 4443「ICMPv6 for IPv6 Specification」: [ページ](https://www.rfc-editor.org/rfc/rfc4443) (確認日: 2026-12-13)
