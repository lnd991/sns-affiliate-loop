---
layout: post
title: "IPv6のポリシーテーブル確認チェックリスト"
description: "IPv6アドレスが複数あるときに送信元がどう選ばれるか、ポリシーテーブルとラベルテーブルの役割、LinuxとWindowsの表示コマンド、変更すべき場面、元の設定の控え方と戻し方を整理します。"
category: network
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-1064.svg
translation_key: router-ipv6-policy-table-checklist
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2FWi-Fi%20%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC%2F&ut=eyJwYWdlIjoidXJsIiwidHlwZSI6InRleHQiLCJjb2wiOjF9"
affiliate_advertiser: "楽天市場"
published: false
---

PCにIPv6アドレスが複数付いていると、通信のたびにOSが送信元を一つ選び、宛先を試す順番も決めています。この振り分けの土台がポリシーテーブル（宛先の優先順位）とラベルテーブル（送信元との対応付け）です。まずは[SLAACの設定確認](/sns-affiliate-loop/2026/12/12/router-ipv6-slaac-checklist/)でアドレスの付き方を、[自宅ネットワークのIP設計](/sns-affiliate-loop/2026/12/12/home-network-ip-planning-checklist/)で全体の並びを、[自宅ネットワークの切り分け](/sns-affiliate-loop/2026/12/12/home-network-troubleshooting-checklist/)で症状の絞り込みを確認しておくと、触る必要があるかを判断しやすくなります。

## 導入前の確認項目

| 確認項目 | 確認すること |
| --- | --- |
| 今あるアドレスの種類 | グローバル・一時（プライバシー）・ULA・deprecated・リンクローカルが混在していないか |
| ポリシーテーブルの既定値 | 宛先の優先順位（precedence）が変更されていないか |
| ラベルテーブルの既定値 | 送信元と宛先を対応付けるラベルが変更されていないか |
| 実際に使われた送信元 | 通信中の接続で、どのアドレスが送信元になったか |
| 変更すべき場面か | VPN・マルチホーム・ULAとグローバルの併存など、表で解決すべき問題か |
| 控えと戻し方 | 変更前の出力と設定ファイルを保存し、戻す手順を決めたか |

ポリシーテーブルは、同じホスト名に複数の宛先アドレスがあるとき、どのアドレスから試すかを並べ替える表です。ラベルテーブルは、宛先と送信元の組み合わせを評価するときの分類で、同じラベルの宛先には同じラベルの送信元が優先されます。既定ではグローバル宛てにはグローバル、ULA宛てにはULAが選ばれ、一時アドレスは一定の条件下で優先されます。混同しやすいのが `ip -6 rule` で、こちらは送信元によって経路を変えるルーティングのポリシーであり、RFC 6724のポリシーテーブルとは別物です。

表示は、Linuxなら `ip addrlabel show` でラベルテーブル、`cat /etc/gai.conf` で名前解決時の優先順位、`ip -6 addr` で今のアドレスを確認します。Windowsは `netsh interface ipv6 show prefixpolicies` でポリシーテーブル、`ipconfig /all` か `Get-NetIPAddress -AddressFamily IPv6` でアドレス一覧を見ます。どのアドレスが使われたかは、通信中の接続を `ss -6 -tn` や `netstat -ano` で見ると分かります。

表を変えるのは、VPN接続中だけ特定のアドレスを使いたい、ULAとグローバルの両方がある環境で送信元を固定したい、一時アドレスではなく安定したアドレスを待ち受けに使いたい、といった限られた場面です。単に通信できないときは、まずルーター広告やファイアウォール、DNSを疑います。ポリシーの変更で解決する問題は多くありません。

変更前に、表示コマンドの出力を丸ごとテキストに保存し、Linuxなら `/etc/gai.conf` を複製しておきます。`ip addrlabel` での変更は再起動で消えるため、恒久化するなら設定ファイルか起動時のコマンドが必要です。Windowsは変更前の各行（precedence・label・prefix）を控え、`netsh interface ipv6 set prefixpolicy` で同じ値を戻します。まとめて初期化する手段もありますが、ほかのIPv6設定も戻るため、控えと照らし合わせてから実行します。

## 設定後の確認

1. 変更前後の `netsh interface ipv6 show prefixpolicies` と `ip addrlabel show` の出力を並べ、意図した行だけが変わったか確認する。
2. 宛先を1つに固定した通信を試し、`ss -6 -tn` などで送信元アドレスが期待どおりか見る。
3. 有線とWi-Fi、VPNのオンとオフを切り替えて、同じ結果になるか試す。
4. うまくいかないときは1行ずつ戻し、症状が戻るかで効果を切り分ける。
5. 再起動後も設定が残っているか確認する（一時変更は消える）。
6. 最終的な設定値と変更した理由をメモに残し、次に触る人が戻せるようにする。

## まとめ

- ポリシーテーブルは宛先の優先順位、ラベルテーブルは送信元の対応付け。まず表示コマンドで既定値を確認する
- 変更はVPN・ULAとグローバルの併存・待ち受けアドレスの固定など限られた場面に絞り、通信不良はまず広告やファイアウォール、DNSを疑う
- 変更前の出力と設定ファイルを控え、一行ずつ戻して切り分け、再起動後の永続性まで確認する

## 参考資料

- 消費者庁「景品表示法等」: [ページ](https://www.caa.go.jp/policies/policy/representation/fair_labeling/) (確認日: 2026-12-12)
- 厚生労働省「テレワークの適切な導入及び実施の推進のためのガイドライン」: [ページ](https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/koyou_roudou/roudoukijun/shigoto/guideline.html) (確認日: 2026-12-12)
