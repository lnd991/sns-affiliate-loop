---
layout: post
title: DHCPv6 Rapid Commitを有効にする前の確認チェックリスト
description: DHCPv6 Rapid Commitの役割、通常の4メッセージ交換との違い、サーバーとクライアント双方の対応、有効化の確認、不具合時の切り分け、元に戻す手順を整理したチェックリストです。
category: network
date: "2026-12-12 00:00:00 +0900"
image: /assets/img/post-1270.svg
translation_key: router-ipv6-rapid-commit-checklist
sponsor_unit: flets728
affiliate: true
affiliate_link: "https://rpx.a8.net/xxxxxxxx"
affiliate_advertiser: GMOとくとくBB光アクセス
affiliate_variant: fg2
affiliate_label: とくとくBB光 mini 公式サイトで確認する
head_cta_text: 詳細・申し込みはこちら →
head_cta_variant: variant_a
---




IPv6アドレスの配布を短時間で終えたいときに候補になるのがDHCPv6のRapid Commitです。ただしこれはメッセージ交換を短縮する機能で、アドレスが取れない、DNSが届かないといった問題を解決するものではありません。DHCPv6全体の設定は[ルーターのDHCPv6を設定する前の確認チェックリスト](/sns-affiliate-loop/2026/12/12/router-ipv6-dhcpv6-checklist/)、貸出期間の考え方は[DHCPのリース期間を変更する前の確認](/sns-affiliate-loop/2026/12/12/router-dhcp-lease-time-checklist/)、つながらないときの切り分けは[自宅ネットワークの不調時のチェックリスト](/sns-affiliate-loop/2026/12/12/home-network-troubleshooting-checklist/)もあわせて読むと整理しやすくなります。

## Rapid Commitとは

通常のDHCPv6は4つのメッセージでアドレスを決めます。端末が「候補をください」とSolicitを送り、サーバーがAdvertiseで候補を返し、端末がRequestで1つを選び、サーバーがReplyで確定する流れです。

Rapid Commitは、端末がSolicitにRapid Commitオプションを含めたとき、対応するサーバーがAdvertiseとRequestを省いてReplyを直接返せる仕組みです。結果としてSolicitとReplyの2メッセージで完了します。配布される内容（アドレス、DNSなど）は通常の交換と同じで、変わるのは確定までの手順と待ち時間です。

## サーバーとクライアントの対応

| 確認項目 | 確認すること |
| --- | --- |
| サーバー側の対応 | ルーターやDHCPv6サーバーがRapid Commitを実装し、設定で有効にできるか |
| クライアント側の対応 | 端末のOSやDHCPクライアントがRapid Commitを送信・受信できるか |
| 両者の組み合わせ | 片方だけ対応していても2メッセージにはならず、通常の4メッセージに戻る |
| 複数サーバーの有無 | 同じLANにDHCPv6サーバーが複数あると、使われなかった割り当てが残る可能性がある |
| 現在の設定値 | サーバー・クライアント双方の有効／無効と、変更前の値 |

サーバーは、端末がRapid Commitを要求していないのに勝手に2メッセージで返すべきではありません。端末も、自分が要求していないReplyをRapid Commitとして扱うべきではありません。対応はOSや機器の世代で異なるため、設定画面の名称だけで判断せず、実際の通信を記録して確認します。

## 有効化前のチェック

1. 管理画面やサーバー設定でRapid Commitの項目名と現在値を控える（「Rapid Commit」「高速コミット」など表記は機種で異なる）。
2. 対象の端末ごとに、IPv6アドレスとDNSが現在取得できているか記録する。
3. 一度に変える設定を1つに絞る。DHCPv6のモードやRAのフラグを同時に変えない。
4. 変更前後を比較できるよう、サーバーのログを確認できる状態にしておく。
5. 元に戻す手順（設定を戻す、端末を再接続する、IPv6を一時的に無効にする）を決めておく。

## 不具合時の切り分け

- 端末にアドレスが付かない: Rapid Commitの有無だけでなく、DHCPv6サーバーの動作、配布範囲の枯渇、RAのM/Oフラグも確認する。
- DNSだけ取れない: アドレスはSLAACで付いている可能性がある。DHCPv6が配る情報とRAが配る情報を分けて見る。
- 2メッセージにならない: SolicitにRapid Commitオプションが入っているか、Replyに入っているかをパケットキャプチャ（WiresharkなどでDHCPv6を表示）で確認する。
- 端末によって挙動が違う: Wi-Fiと有線、PCとスマホ、IoT機器を分けて試し、それぞれの結果を記録する。
- 切り分けの基本: Rapid Commitを無効に戻して通常の4メッセージで動くか試す。動けばRapid Commit側、動かなければDHCPv6やIPv6全体の問題と判断できる。

Windowsなら `ipconfig /all`、macOSなら `ifconfig` と `scutil --dns`、Linuxなら `ip -6 addr` と `resolvectl status` で、アドレスとDNSの取得状況を確認できます。

## 戻し方

変更前の値を記録しておき、まずサーバー側のRapid Commitを無効に戻します。端末側に設定がある場合はそちらも戻し、Wi-Fiの再接続か再起動を行います。Windowsでは `ipconfig /release6` と `ipconfig /renew6` も試します。回線終端装置、ルーター、端末の順に再起動し、IPv6の通信とDNSが元どおりになったことを確認します。

## まとめ

- Rapid CommitはDHCPv6の交換を4メッセージから2メッセージに短縮する機能で、配布内容は変わらない。
- サーバーとクライアントの両方が対応し、端末が要求した場合にだけ成立する。
- 有効化前に現在値と戻し方を控え、不具合時は無効に戻して通常交換で動くかを比べる。

## 参考資料

- IETF「RFC 8415: Dynamic Host Configuration Protocol for IPv6 (DHCPv6)」: [ページ](https://datatracker.ietf.org/doc/html/rfc8415) (確認日: 2026-12-13)
