---
layout: post
title: WireGuard接続時のDNS漏えいを確認するチェックリスト
description: WireGuardで接続したときにDNSの問い合わせがトンネルの外へ出る仕組みと、接続前後の確認方法、漏えいを防ぐ設定、自宅DNSと外部DNSの使い分け、確認後の見直しを整理します。
category: network
date: "2026-12-12 00:00:00 +0900"
image: /assets/img/post-1176.svg
translation_key: router-ipv6-wireguard-dns-leak-checklist
sponsor_unit: flets728
affiliate: true
affiliate_link: "https://rpx.a8.net/xxxxxxxx"
affiliate_advertiser: GMOとくとくBB光アクセス
affiliate_variant: fg2
affiliate_label: とくとくBB光 mini 公式サイトで確認する
head_cta_text: 料金プランを比較する →
head_cta_variant: variant_c
---




WireGuardでトンネルを張れていても、DNSの問い合わせだけがトンネルの外へ出ることがあります。これをDNS漏えいと呼び、名前解決に使われたサーバーが意図したものと違う状態です。接続前にDNSの指定場所を整理するなら[WireGuard接続時のDNS設定を変える前の確認](/sns-affiliate-loop/2026/12/12/router-ipv6-wireguard-dns-checklist/)、ルーター側の変更は[ルーターのDNS設定を変える前の確認チェックリスト](/sns-affiliate-loop/2026/12/12/router-dns-settings-checklist/)、回線全体の安全設定は[自宅ネットワークの安全設定を導入前に確認するチェックリスト](/sns-affiliate-loop/2026/12/12/home-network-security-checklist/)をあわせて参考にしてください。

## 導入前の確認項目

| 確認項目 | 確認すること |
| --- | --- |
| DNSの指定場所 | WireGuardの設定ファイルのDNS欄、端末のOS、ブラウザの安全なDNS（DoH）のどれが優先されるか |
| AllowedIPsとの関係 | 指定するDNSサーバーのアドレスが、トンネルを通す範囲に含まれているか |
| IPv6のDNS | ルーターのお知らせ（RA）やDHCPv6で配られたIPv6のDNSアドレスが端末に残っていないか |
| 自宅DNSと外部DNS | 内部の機器名を引く必要があるか、漏えいを避けることを優先するか |
| 確認する端末とブラウザ | PC・スマートフォン、ブラウザごとに設定が違うことを把握しているか |
| 戻し方 | 元のDNSの値、設定ファイルの控え、DNSキャッシュの消し方を用意したか |

漏えいは、トンネルが通信全体ではなく決めた範囲だけを通す仕組みから起きます。DNSの問い合わせは通常、端末からDNSサーバーのIPアドレスへ送られる小さな通信です。そのアドレスがAllowedIPsに含まれていればトンネル内を通りますが、含まれていなければ端末は物理的なWi-Fiや有線の経路から送ります。分割トンネルで社内や自宅の範囲だけを通している場合や、トンネルがIPv4中心でIPv6の経路が残っている場合に起こりやすくなります。また、ブラウザが独自の安全なDNSを使っていると、OSのDNS設定を迂回してブラウザが直接名前を解決します。

自宅DNSは、NASやプリンターなど内部の機器名を引ける点が利点です。外部DNSは、どこから接続しても同じフィルタリングや応答を得やすい反面、内部の名前は引けません。漏えいを避けたいのか、内部名を引きたいのかを先に決めておくと、確認する項目が絞れます。

## 接続後の確認

1. 接続前と接続後に、端末のDNSの値を記録する。Windowsは `ipconfig /all`、macOSは `scutil --dns`、Linuxは `resolvectl status` で表示できる。
2. `nslookup example.com` を実行し、応答しているサーバーが設定したDNSかを確かめる。特定のサーバーに直接聞くときは `nslookup example.com <DNSサーバーのアドレス>` のように指定する。
3. IPv6の名前も引く。`nslookup -type=AAAA example.com` を実行し、IPv6のDNSが使われていないかを見る。
4. ブラウザでDNS漏えいテストのページを開き、表示されるリゾルバのIPと場所が想定どおりか確認する。契約中の回線やVPN事業者のDNSが見えたら、漏えいを疑う。ただしCDNの都合で場所が近く表示されることがあるため、IPを優先して見る。
5. 自宅や拠点の機器名を引いて、内部名が解決できるか確かめる。
6. ブラウザの設定で安全なDNS（DoH）が有効になっていないか確認する。有効なら、OSのDNS設定は使われていない。
7. トンネルを切断して同じテストを行い、接続中の結果と比べる。

## 漏えいを防ぐ設定

- WireGuardの設定ファイルのDNS欄に、トンネル内から届くDNSサーバーを書く。
- そのDNSサーバーのアドレスをAllowedIPsに含める。分割トンネルなら、DNSのアドレスだけでも通す。
- IPv6のDNSが不要なら、端末のIPv6のDNSを無効にするか、ルーターのRAでDNSを配らない設定にする。
- ブラウザのDoHをオフにするか、トンネル内のDNSを使う設定にそろえる。
- 端末側で手動指定したDNSが残っていないか確認する。

## 確認後の見直し

テストの結果は、時間をおくと変わることもあります。回線の切り替え、ルーターのファームウェア更新、ブラウザの更新のあとは、もう一度同じ手順で確認します。漏えいが見つかったときは、一度に一つだけ設定を変え、そのたびに `nslookup` とテストをやり直すと、原因を切り分けやすくなります。

## まとめ

- 漏えいは、DNSサーバーのアドレスがトンネルの範囲外にあるときや、IPv6・ブラウザのDoHが残っているときに起こる
- 接続前後で端末のDNSの値、`nslookup` の応答元、IPv6の名前解決、漏えいテストを順に比べる
- 防ぐ設定を入れたあとも、回線や機器の変更のたびに同じ手順で見直す

## 参考資料

- 消費者庁「景品表示法等」: [ページ](https://www.caa.go.jp/policies/policy/representation/fair_labeling/) (確認日: 2026-12-12)
- 厚生労働省「テレワークの適切な導入及び実施の推進のためのガイドライン」: [ページ](https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/koyou_roudou/roudoukijun/shigoto/guideline.html) (確認日: 2026-12-12)
