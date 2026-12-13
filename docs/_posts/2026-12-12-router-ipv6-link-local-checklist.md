---
layout: post
title: IPv6のリンクローカルアドレスを確認するチェックリスト
description: "fe80::/10のリンクローカルアドレスの意味、ゾーンIDが必要な理由、RAとNDPでの役割、変わりやすいタイミング、pingでの確認手順と注意点を整理します。"
category: network
date: "2026-12-12 00:00:00 +0900"
image: /assets/img/post-1364.svg
translation_key: router-ipv6-link-local-checklist
sponsor_unit: flets728
affiliate: true
affiliate_link: "https://rpx.a8.net/xxxxxxxx"
affiliate_advertiser: GMOとくとくBB光アクセス
affiliate_variant: fg2
affiliate_label: とくとくBB光 mini 公式サイトで確認する
head_cta_text: 詳細・申し込みはこちら →
head_cta_variant: variant_a
---




IPv6には、インターネットに出なくても同じ回線内だけで使える「リンクローカルアドレス」があります。ルーターの管理画面や端末のアドレス一覧に `fe80::` で始まる行が並び、確認や設定のときに戸惑うことがあります。IPv6全体の設定は[ルーターのIPv6設定を変える前の確認チェックリスト](/sns-affiliate-loop/2026/12/12/router-ipv6-settings-checklist/)、アドレスの自動生成は[SLAACを有効にする前に確認するチェックリスト](/sns-affiliate-loop/2026/12/12/router-ipv6-slaac-checklist/)、近隣キャッシュの見方は[IPv6のNDPキャッシュを確認するチェックリスト](/sns-affiliate-loop/2026/12/12/router-ipv6-ndp-cache-checklist/)で整理しています。

## 確認項目

| 確認項目 | 確認すること |
| --- | --- |
| アドレスの確認 | `ipconfig`（Windows）や `ip -6 addr`（macOS/Linux）で自分のリンクローカルアドレスとゾーンIDを控えたか |
| ゾーンID | インターフェースを特定する番号や名前が、コピーしたアドレスと合っているか |
| RAとNDP | ルーター広告と近隣探索でリンクローカルがどう使われるか理解しているか |
| pingの対象 | 自分・ルーター・全ノードなど、対象ごとにアドレスを分けて指定しているか |
| 変化したとき | 再起動やインターフェース変更でアドレスが変わっていないか |

## fe80::/10とは

リンクローカルユニキャストアドレスは `fe80::/10`、つまり先頭10ビットが `11111110 10` のアドレスです。残りの構成は「54ビットの0」と「64ビットのインターフェース識別子」で、実際には `fe80::` のあとに端末ごとの識別子が入ります。同じリンク（LANやWi-Fiのセグメント）内だけで有効で、ルーターは別のリンクへ転送しません。

1つの端末でも、有線・Wi-Fi・VPNなどインターフェースごとに別のリンクローカルアドレスを持ちます。グローバルアドレスがなくても、IPv6を有効にしていれば通常は付与されます。

## ゾーンIDが必要な理由

`fe80::1` のようなアドレスは、どのインターフェースから出すかによって届く相手が変わります。そこで `fe80::1%12` のように `%` のあとへ「ゾーンID（スコープID）」を付けます。Windowsは `%12` のようなインターフェース番号、macOSやLinuxは `%en0`・`%eth0` のような名前を使うことが多いです。

ゾーンIDは端末内の表記を助けるもので、パケットに載って相手へ届くものではありません。ブラウザなどURLで指定する場合は `%25` にエスケープします（例: `http://[fe80::1%2512]/`）。ルーターの画面からコピーしたアドレスにゾーンIDがなく、pingやアクセスに失敗するのはよくあるつまずきです。

## RAとNDPでの役割

ルーター広告（RA）の送信元はリンクローカルアドレスで、端末はこれを既定ゲートウェイとして覚えます。ルーターを探すRS/RA、アドレス解決のNS/NA、重複アドレス検出も、リンクローカルの範囲でICMPv6を使って行われます。

## 変わるのはどんなとき

リンクローカルアドレスは、同じインターフェースを使っている限り基本的には安定していますが、次のようなときに変わります。

- ネットワークアダプターの交換、ドライバーの更新、インターフェースの作り直し
- Wi-FiのMACアドレスランダム化や、OSのプライバシー関連設定の変更
- VPNや仮想アダプターの追加・削除
- OSの再インストールや、インターフェース識別子の生成方式の変更

保持期間はOSや設定で異なるため、値は都度コマンドで確認します。

## pingで確認する手順

1. 端末でアドレスとゾーンIDを確認する。Windowsは `ipconfig`、macOS・Linuxは `ip -6 addr` または `ifconfig`。
2. ゾーンIDの番号や名前を調べる。Windowsは `netsh interface ipv6 show interfaces`、macOS・Linuxは `ip link` など。
3. 自分のアドレスへpingする。手順1で控えた自分のリンクローカルアドレスを使い、Windowsは `ping -6 fe80::abcd:1234%12`、macOS・Linuxは `ping6 fe80::abcd:1234%en0`（環境により `ping -6`）。
4. ルーターのリンクローカル（既定ゲートウェイ）へpingする。 `netstat -rn` や `ip -6 route` で確認できる。
5. 全ノード（`ff02::1`）や全ルーター（`ff02::2`）へpingすると、応答する機器の把握に役立つ。

ルーターへのpingが通っても、インターネット側の回線やDNSが正常とは限りません。切り分けは[自宅ネットワークの不調時の切り分け前チェックリスト](/sns-affiliate-loop/2026/12/12/home-network-troubleshooting-checklist/)と合わせて行います。

## 注意点

- リンクローカルアドレスはリンクの外へ出られない。NASやプリンターの接続先として固定するのは避け、必要ならグローバルアドレスやDHCPv6の予約を使う。
- WindowsファイアウォールなどがICMPv6のpingを遮断していると、応答なしでも機器が存在することがある。
- `ff02::1` へのpingは全機器が応答するため、結果の解釈に注意する。
- ルーターのリンクローカルは機種や再設定で変わることがある。設定の控えにはゾーンIDとセットで残す。

## まとめ

- リンクローカルは `fe80::/10` の、同じリンク内だけで有効なアドレス。インターフェースごとに付く
- ゾーンIDは端末内でインターフェースを指定する表記で、パケットには載らない
- RA・NDPの土台であり、ルーターへのpingで届いてもインターネット接続の証明にはならない
- アドレスの変化はMACアドレスやアダプター構成に左右される。現在値をコマンドで確認し、固定先には使わない

## 参考資料

- RFC 4291「IP Version 6 Addressing Architecture」: [ページ](https://www.rfc-editor.org/rfc/rfc4291) (確認日: 2026-12-13)
- RFC 4007「IPv6 Scoped Address Architecture」: [ページ](https://www.rfc-editor.org/rfc/rfc4007) (確認日: 2026-12-13)
- RFC 4861「Neighbor Discovery for IP version 6 (IPv6)」: [ページ](https://www.rfc-editor.org/rfc/rfc4861) (確認日: 2026-12-13)
- RFC 6874「Representing IPv6 Zone Identifiers in Address Literals and URIs」: [ページ](https://www.rfc-editor.org/rfc/rfc6874) (確認日: 2026-12-13)
