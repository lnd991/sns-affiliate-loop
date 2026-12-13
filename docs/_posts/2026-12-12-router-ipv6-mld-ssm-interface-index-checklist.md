---
layout: post
title: MLDv2のSSMでインターフェース番号（zone ID）を確認するチェックリスト
description: MLDv2のSSMで使うインターフェース番号（zone ID）について、Windowsの%番号とLinuxの%名前、番号が変わる理由、指定を間違えたときの症状、OSごとの確認方法と戻し方を整理します。
category: network
date: "2026-12-12 00:00:00 +0900"
image: /assets/img/post-50156-router-ipv6-mld-ssm-interface-index-checklist.svg
translation_key: router-ipv6-mld-ssm-interface-index-checklist
sponsor_unit: flets728
affiliate: true
affiliate_link: "https://rpx.a8.net/xxxxxxxx"
affiliate_advertiser: GMOとくとくBB光アクセス
affiliate_variant: fg2
affiliate_label: とくとくBB光 mini 公式サイトで確認する
head_cta_text: 料金プランを比較する →
head_cta_variant: variant_c
---




SSMの参加やpingの確認で `fe80::1%12` や `fe80::1%eth0` の `%` 以降を指定したとき、「この番号は何を指すのか」「なぜ別の端末では違うのか」で迷うことがあります。MLDv2の基本は[MLDv2のSSMを確認するチェックリスト](/sns-affiliate-loop/2026/12/12/router-ipv6-mld-ssm-checklist/)、pingでの注意は[MLDv2のSSMでpingを使って疎通確認するときの注意](/sns-affiliate-loop/2026/12/12/router-ipv6-mld-ssm-ssm-ping-checklist/)、リンクローカルの基本は[IPv6のリンクローカルアドレスを確認するチェックリスト](/sns-affiliate-loop/2026/12/12/router-ipv6-link-local-checklist/)と合わせて読むとつながります。

## OS別の指定と確認

| OS | zone IDの指定 | 対応の確認 | 参加の確認 |
| --- | --- | --- | --- |
| Windows | `%12`（インターフェース番号） | `netsh interface ipv6 show interfaces` | `netsh interface ipv6 show joins` |
| Linux | `%eth0`（インターフェース名） | `ip -6 addr show` / `ip link show` | `ip -6 maddr show` |

## インターフェース番号（zone ID）とは

`fe80::` で始まるリンクローカルアドレスは、同じアドレスが複数のインターフェースに存在し得ます。そのため「どのインターフェースのfe80::1か」を補うのがzone ID（スコープID）です。RFC 4007は、リンクローカルアドレスのようにスコープを持つアドレスにはゾーンが必要だと定めています。ソケットでは `sin6_scope_id` がこれに当たり、実装ではインターフェース番号や名前が入ります。

zone IDはマルチキャストアドレスのスコープ値（`ff32::` の「2」など）とは別物です。値の意味は[MLDv2のSSMでマルチキャストアドレスのスコープを確認するチェックリスト](/sns-affiliate-loop/2026/12/12/router-ipv6-mld-ssm-scope-checklist/)で整理しています。

## Windowsの%番号

Windowsでは `%12` のような数値のインターフェース番号（Idx）を使います。

- `netsh interface ipv6 show interfaces` でIdxと名前を確認する
- PowerShellなら `Get-NetIPInterface -AddressFamily IPv6` や `Get-NetAdapter` でも対応を確認できる
- 例: `ping -6 fe80::1%12`、`ping -6 -S fe80::1111 ff32::1234%12`
- `%` はcmdやバッチで展開されることがある。バッチでは `%%`、PowerShellでは引用符で囲む

## Linuxの%名前

Linuxでは `%eth0` のようなインターフェース名で指定するのが一般的です。内部ではカーネルのifindexが使われます。

- `ip -6 addr show` と `ip link show` で名前と状態を確認する
- `ping -6 -I eth0 ff32::1234`、または `ping -6 fe80::1%eth0`
- `ip -6 maddr show dev eth0` でそのインターフェースの参加グループを見る
- `/proc/net/if_inet6` にはifindex、`/proc/net/igmp6` にはMLDの参加情報が並ぶ

## 番号が変わる理由

Windowsの番号は端末ごとに違い、VPN（Tailscale、WireGuard、OpenVPNなど）、Hyper-VやWSLの仮想アダプター、USB-Ethernet、ドッキングステーション、Bluetooth PANの増減で変わります。アダプターを削除して入れ直すと番号が変わることもあります。Linuxの名前も、ハードウェアの増減やudevの設定で変わり得ます。別のPCの `%12` をそのまま貼っても、同じインターフェースを指す保証はありません。

## 指定を間違えると何が起きるか

- pingが別のインターフェースから出る、または「No route to host」「Invalid argument」になる
- SSMの参加が意図したVLANのインターフェースに出ず、ルーターに（S,G）が見えない
- Wiresharkで別のインターフェースをキャプチャし、MLDレポートがないと誤判断する
- 送信元アドレスとzone IDが食い違い、送信自体が失敗する
- 映像は届かないのに、別インターフェースでは参加が見えて原因が分かりにくくなる

## 確認方法

1. 送信元と同じL2セグメントにつながるインターフェースを、名前・MACアドレス・IPv6アドレスで特定する
2. Windowsは `netsh interface ipv6 show interfaces`、Linuxは `ip -6 addr show` と `ip link show` で対応を控える
3. `netsh interface ipv6 show joins`（Windows）や `ip -6 maddr show`（Linux）で、参加がそのインターフェースにあるか見る
4. Wiresharkは同じインターフェースでキャプチャし、`icmpv6.type == 143` と `icmpv6.type == 130` を確認する
5. zone IDを付けたpingと付けないpingを比べ、経路と送信元が変わるかを見る

## 戻し方

- テスト用の受信アプリを終了し、参加が消えたことを `netsh interface ipv6 show joins` や `ip -6 maddr show` で確認する
- 一時的に追加したアドレス、ファイアウォールの許可、テスト用の経路を元に戻す
- スクリプトに `%12` を直接書かず、実行時にインターフェース名から番号を引くか、名前で指定できるツールを使う
- アダプターを増減した後は番号が変わっていないか再確認し、記録した値と照らし合わせる

## まとめ

- zone IDはリンクローカルアドレスの「どのインターフェースか」を補うもので、スコープ値とは別
- Windowsは%数値、Linuxは%名前が基本で、対応表はOSのコマンドで確認する
- 番号はVPNや仮想アダプターの増減で変わるため、別端末の値を流用しない
- 指定を誤ると、ping・参加・キャプチャのすべてが別インターフェースを指し得る
- 確認は「名前・アドレス・参加・キャプチャ」を同じインターフェースでそろえる

## 参考資料

- IETF「RFC 4007: IPv6 Scoped Address Architecture」: [ページ](https://datatracker.ietf.org/doc/rfc4007/) (確認日: 2026-12-14)
- IETF「RFC 3810: Multicast Listener Discovery Version 2 (MLDv2) for IPv6」: [ページ](https://datatracker.ietf.org/doc/rfc3810/) (確認日: 2026-12-14)
- IETF「RFC 3493: Basic Socket Interface Extensions for IPv6」: [ページ](https://datatracker.ietf.org/doc/rfc3493/) (確認日: 2026-12-14)
- Linux man-pages「ip-link(8)」: [ページ](https://man7.org/linux/man-pages/man8/ip-link.8.html) (確認日: 2026-12-14)
