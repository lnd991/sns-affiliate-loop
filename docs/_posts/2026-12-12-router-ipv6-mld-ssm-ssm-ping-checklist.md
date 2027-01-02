---
layout: post
title: "MLDv2のSSMでpingが返らない理由と注意点"
description: "MLDv2のSSMでpingを疎通確認に使うと誤判定しやすい理由と、送信元・インターフェース・zone IDの指定、ff3x::/32への送信、応答が返らないときの確認手順、設定を戻すときの注意点を整理します。"
category: network
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-50135-router-ipv6-mld-ssm-ssm-ping-checklist.svg
translation_key: router-ipv6-mld-ssm-ssm-ping-checklist
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=Wi-Fi%20%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

SSM（Source-Specific Multicast）の動作確認で `ping` を使うと、「応答がある＝届いている」「応答がない＝壊れている」と早合点しやすくなります。しかしpingは受信アプリの (S,G) 参加を作らず、マルチキャスト宛てのICMPv6にはエラーも返りにくいため、疎通確認としては補助的な位置づけです。SSMの基本は[MLDv2のSSMを確認するチェックリスト](/sns-affiliate-loop/2026/12/12/router-ipv6-mld-ssm-checklist/)、転送経路はIPv6マルチキャストルーティングの確認、MLDの基礎はIPv6のMLDを確認するチェックリストと合わせて読むとつながります。

## pingはSSMの受信確認ではない

`ping ff3x::1234` はグループ宛てのEcho Requestを送るだけで、受信側の (S,G) 状態を作りません。

- pingは通常、受信アプリのような参加を出さないため、MLDレポートが生成されず、スヌーピングするスイッチでは落ちることがある
- RFC 4443では、マルチキャスト宛てのEcho RequestへのEcho Replyは「SHOULD」で、応答する実装もあれば応答しない実装・設定もある。応答する場合も複数ホストから返り、`DUP!` になり得る
- マルチキャスト宛てのICMPv6エラーは原則として生成されない（Packet Too BigとParameter Problemの例外を除く）。「Destination unreachable」が返らないのは異常とは限らない
- 応答は受信したインターフェースのユニキャストアドレスから返る。送信元へ戻れる経路がないと応答は届かない

## 送信元指定のping

SSMのSは受信側が参加した送信元です。端末にリンクローカル・グローバル・一時アドレス（privacy）など複数あると、pingが選ぶ送信元がSと一致しないことがあります。

```text
# Linux（-I はインターフェース名でも送信元アドレスでも指定できる）
ping -6 -I eth0 ff32::1234
ping -6 -I fe80::1111%eth0 ff32::1234

# Windows（-S は送信元アドレス、%12 はインターフェース番号）
ping -6 -S fe80::1111 ff32::1234%12
```

- 送信元の指定方法はOSで異なり、Linuxは `-I`、Windowsは `-S` を使います。オプションの意味はOSごとに違うため、同じ文字でも同じ意味とは限りません
- リンクローカル宛てなら、同じインターフェースのリンクローカル送信元を使うのが確実
- 未割り当てのアドレスや別インターフェースのアドレスを指定すると送信できない

## ff3x::/32への送信

IPv6のSSM範囲は `ff3x::/32`（xはスコープ）です。`ff32::/32` はリンクローカル、`ff3e::/32` はグローバルに相当します。`ff02::`（全ノードなど）はSSM用ではありません。

- スコープで到達範囲が決まる。`ff32::` はルーターを越えない
- グローバルスコープはPIM-SSMの (S,G) 経路とRPFが必要
- pingが通っても、SSMの転送ができている証拠にはならない

## 応答が返らない理由

| 確認項目 | よくある原因 |
| --- | --- |
| 参加状態 | 受信アプリが (S,G) に参加していない（MLDレポートがない） |
| スイッチ | MLDスヌーピングで落ちている |
| ルーター | mrouteがない、PIM-SSMでない、RPFに失敗している |
| 送信元 | Sが実際の送信元と違う |
| 指定 | インターフェースやzone IDが違う |
| フィルター | ファイアウォールがICMPv6 EchoやMLDを落とす |
| ホスト | マルチキャストEchoに応答しない設定になっている |
| 戻り経路 | 応答の宛先（送信元）へ戻れない |

## インターフェース指定

- Linux: `-I eth0`、またはアドレスに zone ID を付けて `fe80::1%eth0` のように指定する（`%eth0` だけではインターフェースを指定できない）
- Windows: `%12` のような数値インデックス。`netsh interface ipv6 show interfaces` のIdx、PowerShellなら `Get-NetIPInterface -AddressFamily IPv6` で確認する
- macOS: `-I en0`
- インターフェース名と番号は環境で変わる。送信元の指定はOSで違い（Linuxは `-I`、Windowsは `-S`）、同じオプション文字でも意味が異なる点に注意する

## ロケールとzone ID

- zone IDの数値は端末ごとに違う。別PCの `%12` を貼っても別のインターフェースを指す
- VPNやアダプターの増減でインデックスは変わる
- cmdでは `%` が展開される。バッチファイルでは `%%`、PowerShellでは引用符で囲む
- pingの表示は言語設定で変わる。英語の「Reply from」をgrepするより、終了コードやタイムアウトで判断する（タイムアウトはLinux `-W`、Windows `-w`）。逆引きを止める `-n` はLinuxのオプションで、Windowsでは送信回数の指定なので、OSごとに意味が違う点に注意する

## 確認方法

変更前に、インターフェース、S、G、MLDのバージョン、PIMのモード、ファイアウォールの一時変更を記録します。

1. Sと受信端末へユニキャストpingを送り、基本の疎通を確認する
2. 受信アプリを起動して (S,G) に参加させ、Wiresharkの `icmpv6.type == 143`、`ip -6 maddr show`、`netsh interface ipv6 show joins` で参加を確認する
3. `show ipv6 mroute`、`show ipv6 pim`、`show ipv6 rpf <S>` に相当するコマンドで (S,G) とSへの経路を見る
4. 一致するSとインターフェースを指定してpingを送る
5. 両端で `icmpv6.type == 128 || icmpv6.type == 129` と `ipv6.dst` をキャプチャし、実際のSとGを確認する
6. 最後は実際のマルチキャスト受信（映像やテスト用の送受信）で確認する

## 戻し方

一時的に開けたファイアウォール、追加したアドレス、テスト用の参加を元に戻します。

- テスト用の受信を止め、`ip -6 maddr show` などで参加が消えたことを確認する
- MLDのバージョン、SSM範囲、PIMのモード、hop limitなどを記録した値に戻して保存する
- 機器を再起動し、IPv6アドレスの取得、参加グループ、実際の受信を再確認する
- ICMPv6やMLDを開けたままにしない

## まとめ

- pingは (S,G) 参加を作らないため、SSMの受信確認にはならない
- マルチキャストEchoへの応答はSHOULDで、返らないこと自体は故障の証拠ではない
- 送信元・インターフェース・zone IDをSと一致させ、`ff3x::/32` のスコープを意識する
- 応答がないときは、参加、スヌーピング、mroute、RPF、フィルター、戻り経路を分けて確認する
- 変更前の値を記録し、一時変更は必ず戻してから再確認する

## あわせて読みたい

- [5GHzのSSIDが見えない、端末が対応していないだけかも？](/sns-affiliate-loop/2026/12/15/wifi-5ghz-invisible/)
- [光回線の速度が出ない｜原因の切り分けと対処](/sns-affiliate-loop/2026/12/15/fiber-line-slow-speed/)
- [有線LAN速度が出ない、ケーブルかポートか設定か](/sns-affiliate-loop/2026/12/15/wired-lan-slow-speed/)

## 参考資料

- IETF「RFC 4443: Internet Control Message Protocol (ICMPv6) for the Internet Protocol Version 6 (IPv6) Specification」: [ページ](https://datatracker.ietf.org/doc/rfc4443/) (確認日: 2026-12-13)
- IETF「RFC 3810: Multicast Listener Discovery Version 2 (MLDv2) for IPv6」: [ページ](https://datatracker.ietf.org/doc/rfc3810/) (確認日: 2026-12-13)
- IETF「RFC 4604: Using Internet Group Management Protocol Version 3 (IGMPv3) and Multicast Listener Discovery Protocol Version 2 (MLDv2) for Source-Specific Multicast」: [ページ](https://datatracker.ietf.org/doc/rfc4604/) (確認日: 2026-12-13)
- IETF「RFC 4007: IPv6 Scoped Address Architecture」: [ページ](https://datatracker.ietf.org/doc/rfc4007/) (確認日: 2026-12-13)
- IETF「RFC 6724: Default Address Selection for Internet Protocol Version 6 (IPv6)」: [ページ](https://datatracker.ietf.org/doc/rfc6724/) (確認日: 2026-12-13)
