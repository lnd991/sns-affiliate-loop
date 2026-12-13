---
layout: post
title: IPv6優先の環境でWireGuard経由のIPv4 DNSを使う前の確認
description: IPv6が優先される端末で、WireGuardのトンネル内にあるIPv4のDNSを使うときに、優先順位・DNSの指定場所・漏えい・名前解決・戻し方を順に確かめる手順を整理します。
category: network
date: "2026-12-12 00:00:00 +0900"
image: /assets/img/post-1179.svg
translation_key: router-ipv6-wireguard-ipv4-dns-checklist
sponsor_unit: flets728
affiliate: true
affiliate_link: "https://rpx.a8.net/xxxxxxxx"
affiliate_advertiser: GMOとくとくBB光アクセス
affiliate_variant: fg2
affiliate_label: とくとくBB光 mini 公式サイトで確認する
head_cta_text: 詳細・申し込みはこちら →
head_cta_variant: variant_a
---




IPv6が使える回線では、端末は名前解決の結果やDNSサーバーの選択でIPv6を優先しがちです。そこへWireGuardで接続し、トンネル内のIPv4 DNSを使おうとすると、設定したはずのDNSではなく、ルーターのお知らせ（RA）で配られたIPv6のDNSに問い合わせが流れることがあります。DNS全般の切り替え手順は[WireGuard接続時のDNS設定を変える前の確認](/sns-affiliate-loop/2026/12/12/router-ipv6-wireguard-dns-checklist/)、ルーター側の値の見直しは[ルーターのDNS設定を変える前の確認チェックリスト](/sns-affiliate-loop/2026/12/12/router-dns-settings-checklist/)にまとめています。ここではIPv6とIPv4が混在する環境に絞って、作業前後で見る項目を整理します。

## 導入前の確認項目

| 確認項目 | 確認すること |
| --- | --- |
| 端末の優先順位 | 名前解決でIPv6アドレスが先に返る設定か。RAやDHCPv6でIPv6のDNSが配られていないか |
| DNSの指定場所 | WireGuardの設定ファイルのDNS欄か、OS側か。両方に別の値を入れていないか |
| トンネルの対象 | 使うIPv4 DNSのアドレスがAllowedIPsに含まれ、トンネル内を通るか |
| 漏えいの確認方法 | 接続前後のリゾルバ表示を比べ、IPv6のリゾルバが出ていないか |
| 名前解決の確認 | 外部名のAとAAAA、内部の機器名をそれぞれ引けるか |
| 戻し方 | 元のDNSの値、IPv6側の設定、DNSキャッシュの消し方を控えたか |

端末の優先順位は、OSが複数の宛先やDNSサーバーをどう選ぶかの話です。IPv6アドレスを持つDNSサーバーが同じネットワークに存在すると、IPv4のDNSを明示していてもそちらが使われる場合があります。まずは現在のリゾルバを一覧で確認し、IPv6の項目が残っていないかを見ます。Windowsなら `Get-DnsClientServerAddress`、macOSなら `scutil --dns`、Linuxなら `resolvectl status` で確認できます。

DNSの指定は、WireGuardの設定ファイルのDNS欄に書く方法と、OS側で指定する方法があります。DNS欄は対応クライアントでは接続時に適用されますが、すべての環境で同じ動きになるとは限りません。両方に別の値を入れると、どちらが効いているのか分からなくなるため、片方に寄せてから確認します。

トンネルの対象は、IPv4 DNSのアドレスがAllowedIPsに入っているかどうかです。IPv6のDNSはトンネルの外にあることが多く、ここが漏えいの入口になります。IPv6を完全に止めるのか、DNSだけIPv4に固定するのかを先に決めておきます。

## 接続後の確認

1. 接続直後に、端末が使っているDNSサーバーを一覧で表示し、IPv6の項目が残っていないか確認する。
2. `nslookup example.com` で応答元のサーバーが意図したIPv4 DNSになっているか見る。`nslookup example.com <IPv4 DNSのアドレス>` のように指定して直接聞き、応答の有無も比べる。
3. 外部名はAとAAAAの両方を引き、AAAAだけが想定外の経路で解決されていないか確認する。
4. 内部の機器名を引き、自宅や拠点の名前が解決できるか見る。引けないときは検索ドメインの不足も疑う。
5. ブラウザのDNS漏えいテストで、表示されるリゾルバのIPと場所にIPv6が含まれていないか確認する。
6. 問題があればトンネルを切断し、控えた元の値に戻してから、Windowsは `ipconfig /flushdns`、macOSは `sudo dscacheutil -flushcache` と `sudo killall -HUP mDNSResponder`、Linuxは `sudo resolvectl flush-caches` でキャッシュを消す。再度 `nslookup` で元のサーバーが使われていることを確かめる。

切り分けでは一度に一つの項目だけを変えます。IPv6のDNSを無効にしたときにだけ直るなら、優先順位か漏えい、IPv4のDNSを直接指定したときだけ引けるなら、トンネルの経路かAllowedIPsを疑います。

## まとめ

- 作業前に、端末の優先順位、DNSの指定場所、AllowedIPs、戻し方を確認する
- 接続後は、リゾルバ一覧、`nslookup` の応答元、AとAAAA、内部名、漏えいテストを順に見る
- IPv6のDNSが残る場合は、優先順位か漏えいを疑い、切り戻しでは元の値に戻してからキャッシュを消す

## 参考資料

- 消費者庁「景品表示法等」: [ページ](https://www.caa.go.jp/policies/policy/representation/fair_labeling/) (確認日: 2026-12-12)
- 厚生労働省「テレワークの適切な導入及び実施の推進のためのガイドライン」: [ページ](https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/koyou_roudou/roudoukijun/shigoto/guideline.html) (確認日: 2026-12-12)
