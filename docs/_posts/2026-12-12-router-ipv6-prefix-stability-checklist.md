---
layout: post
title: IPv6のプレフィックスが変わる・変わらない問題の前確認チェックリスト
description: IPv6のプレフィックスが変わる原因、PDの寿命、固定したいときの考え方、変化の確認方法、元に戻す手順を整理します。
category: network
date: "2026-12-12 00:00:00 +0900"
image: /assets/img/post-1327.svg
translation_key: router-ipv6-prefix-stability-checklist
sponsor_unit: flets728
affiliate: true
affiliate_link: "https://rpx.a8.net/xxxxxxxx"
affiliate_advertiser: GMOとくとくBB光アクセス
affiliate_variant: fg2
affiliate_label: とくとくBB光 mini 公式サイトで確認する
head_cta_text: 詳細・申し込みはこちら →
head_cta_variant: variant_a
---




自宅のIPv6アドレスが再起動のたびに変わったり、逆にいつまでも同じだったりすると、「どちらが正常なのか」が分かりにくくなります。ここでは、払い出しの仕組み、変わる原因、固定したい場合の考え方、確認と戻し方を順にまとめます。PDの設定手順は[IPv6のプレフィックス委任（PD）を設定する前の確認チェックリスト](/sns-affiliate-loop/2026/12/12/router-ipv6-prefix-delegation-checklist/)、RAの寿命は[IPv6のRAライフタイムを変える前の確認チェックリスト](/sns-affiliate-loop/2026/12/12/router-ipv6-ra-lifetime-checklist/)、IPv6設定全体は[ルーターのIPv6設定を変える前の確認チェックリスト](/sns-affiliate-loop/2026/12/12/router-ipv6-settings-checklist/)で整理しています。

## プレフィックスはどこから来るか

IPv6のグローバルなプレフィックスは、回線事業者からDHCPv6-PD（プレフィックス委任）でルーターに渡されます。ルーターは受け取った範囲をLANごとに/64へ分け、ルーター広告（RA）で端末に配ります。端末アドレスの上半分は、事業者とルーターの間の「リース」に依存しており、自分で自由に決められるものではありません。

## 変わる原因

| きっかけ | 何が起きるか |
| --- | --- |
| ルーターやONUの再起動・交換 | 同じプレフィックスが戻ることも、別になることもある |
| PDの要求長の変更 | /56から/60などに変えると割り当て範囲自体が変わる |
| ルーターのMAC・DUIDの変化 | DHCPv6の識別子が変わると別のリースになることがある |
| 下流ルーターの追加 | 下流がさらにPDを要求し、配下の割り当てが変わる |
| 事業者のメンテナンス・契約変更 | 事業者側の都合で変わることがある |

同じプレフィックスが長く続いても「保証」ではなく、同じリースが返っているだけです。固定プレフィックスの提供有無や料金は事業者ごとに異なるため、契約者向け案内で確認してください（ここでは確認できていません）。

## PDの寿命

PDのリースにも、RAと同様に preferred lifetime と valid lifetime があります（RFC 8415）。valid lifetime が切れると、そのプレフィックスは使えなくなります。RA側の寿命が長いと、プレフィックスが変わっても端末は古いアドレスを持ち続けます。すでに使っているアドレスのvalid lifetimeを2時間未満に短縮しても、認証されていないRAでは無視される点（RFC 4862の2時間ルール）にも注意が必要です。

## 固定したい場合の考え方

- **全体を固定する**: 事業者の固定プレフィックス提供や、ルーターのプレフィックス保持設定を確認する（提供・料金・仕様は要確認）。
- **識別子と要求長を変えない**: 入れ替えや初期化の前にDUID・MAC・リース情報を控え、要求長は一度に一つだけ変える。
- **内部は安定させる**: 端末登録やNASにはULA（RFC 4193）を併用し、外向きはDNSのAAAAレコードで追う。
- **名前で運用する**: ポート開放・VPN・アクセス制限は、固定アドレスではなくホスト名やDDNSに寄せる。
- **NPTv6は用途を限定**: 内部を固定したまま外部の変化を吸収できるが（RFC 6296）、対応機種が必要で、すべてのアプリが動くとは限らない。

## 確認方法

1. ルーターの状態画面で、WAN側の委任プレフィックスとリース期限を控える。
2. PCで `ip -6 addr show`（Windowsは `ipconfig /all`、macOSは `ifconfig`）を実行し、グローバルアドレスの上半分をメモする。
3. 再起動の前後、時間をおいた後で値を見比べる。
4. `ip -6 route show default` で既定ルート、`radvdump` やWireshark（`icmpv6.type == 134`）でRAのプレフィックスと寿命を見る。
5. DNSのAAAA、ポート開放、VPNが古いプレフィックスを指していないか照合する。

## 戻し方

変更前に、プレフィックス、要求長、寿命、DUID、影響する機器の設定を画面ごと控えます。一度に一つだけ変え、問題があれば元に戻して再起動します。端末側には古い寿命が残るため、Wi-Fiか有線を再接続してから再確認します。ルーター、ONU、端末の順に切り分けると原因を絞りやすくなります。

## まとめ

- プレフィックスは事業者からのPDリースであり、変わらない保証はない。
- 再起動、要求長、DUID、下流ルーター、事業者側の事情が変化の主な原因。
- 固定したいなら、事業者の提供有無を確認し、DUID・要求長を変えず、DNSやULAで名前と内部アドレスを安定させる。
- 変更前の値を控え、前後で比較し、端末を再接続してから戻す。

## 参考資料

- IETF「RFC 8415: Dynamic Host Configuration Protocol for IPv6 (DHCPv6)」: [ページ](https://datatracker.ietf.org/doc/html/rfc8415) (確認日: 2026-12-13)
- IETF「RFC 4862: IPv6 Stateless Address Autoconfiguration」: [ページ](https://datatracker.ietf.org/doc/html/rfc4862) (確認日: 2026-12-13)
- IETF「RFC 4861: Neighbor Discovery for IP version 6 (IPv6)」: [ページ](https://datatracker.ietf.org/doc/html/rfc4861) (確認日: 2026-12-13)
- IETF「RFC 4193: Unique Local IPv6 Unicast Addresses」: [ページ](https://datatracker.ietf.org/doc/html/rfc4193) (確認日: 2026-12-13)
- IETF「RFC 6296: IPv6-to-IPv6 Network Prefix Translation」: [ページ](https://datatracker.ietf.org/doc/html/rfc6296) (確認日: 2026-12-13)
