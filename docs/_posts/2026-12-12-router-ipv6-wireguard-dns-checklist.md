---
layout: post
title: WireGuard接続時のDNS設定を変える前の確認
description: WireGuardで接続する前に、DNSをどこで指定するか、トンネル内を通るか、漏えいをどう確かめるか、自宅DNSと外部DNSをどう使い分けるか、元に戻す手順までを整理します。
category: network
date: "2026-12-12 00:00:00 +0900"
image: /assets/img/post-1128.svg
translation_key: router-ipv6-wireguard-dns-checklist
sponsor_unit: flets728
affiliate: true
affiliate_link: "https://rpx.a8.net/xxxxxxxx"
affiliate_advertiser: GMOとくとくBB光アクセス
affiliate_variant: fg2
affiliate_label: とくとくBB光 mini 公式サイトで確認する
head_cta_text: 詳細・申し込みはこちら →
head_cta_variant: variant_a
---




WireGuardで自宅や拠点のネットワークにつなぐとき、DNSの設定は「つながるかどうか」だけでなく「名前解決がどこで行われているか」を左右します。トンネルが上がっていてもDNSの問い合わせが外に出てしまうと、社内や自宅の機器名が引けなかったり、意図したのとは別のリゾルバを使ったりします。接続そのものの確認は[WireGuardをIPv6で使う前の確認事項](/sns-affiliate-loop/2026/12/12/router-ipv6-wireguard-checklist/)、DNSを切り替える目的と戻し方は[ルーターのDNS設定を変える前の確認チェックリスト](/sns-affiliate-loop/2026/12/12/router-dns-settings-checklist/)にまとめています。ここでは、接続の前後でDNSをどう確かめるかに絞って整理します。

## 導入前の確認項目

設定を書き換える前に、次の項目を順に確認します。画面や項目名はルーターやOSによって異なるため、説明書の表示に合わせて読み替えてください。

| 確認項目 | 確認すること |
| --- | --- |
| DNSの指定方法 | 設定ファイルのDNS欄に書くのか、端末のOS側で指定するのか。使うクライアントがその欄を反映するか |
| DNSサーバーの経路 | 指定するDNSサーバーのアドレスがAllowedIPsに含まれ、トンネルの中を通るか |
| 自宅DNSと外部DNSの使い分け | 内部の機器名を引く必要があるか、フィルタリングやプライバシーを優先するか |
| 漏えいの確認方法 | 接続前後のDNSサーバーの値と、漏えいテストで表示されるリゾルバを比べられるか |
| 名前解決の確認 | 外部の名前と内部の名前をどちらも引けるか。IPv6のDNSが優先されていないか |
| 戻し方 | 元のDNSの値、設定ファイルの控え、DNSキャッシュの消し方を用意したか |

DNSの指定は、WireGuardの設定ファイルのDNS欄に書く方法と、端末のOS側で指定する方法があります。DNS欄は対応しているクライアントでは自動で適用されますが、すべての環境で同じように動くわけではないため、接続後に実際の値を見て確かめます。また、DNSサーバーのアドレスがAllowedIPsの範囲外だと、問い合わせはトンネルの外を普通に通り、接続しているのに名前解決だけ漏れる状態になります。

自宅DNSは、NASやプリンターなど内部の機器名を引ける点が利点です。一方で、トンネルを切ると引けなくなるため、外部DNSを併用するか、接続中だけ使うかを決めておきます。外部DNSは、どこから接続しても同じフィルタリングや応答を得やすい反面、内部の名前は引けません。

## 設置後の確認

接続したら、端末でDNSの値を表示して、意図したサーバーになっているかを確認します。Windowsなら `ipconfig /all`、macOSなら `scutil --dns`、Linuxなら `resolvectl status` で現在のリゾルバを見られます。次に `nslookup example.com` を実行し、表示されるサーバーが設定したDNSかを確かめます。特定のサーバーに直接聞くときは `nslookup example.com <DNSサーバーのアドレス>` のように指定します。

内部の名前は、自宅や拠点の機器名を実際に引いて確かめます。外部の名前だけが引けて内部の名前が引けない場合は、DNSサーバーがトンネル内を通っていないか、検索ドメインが足りていないかを疑います。ブラウザのDNS漏えいテストのページで、表示されるリゾルバのIPと場所が想定どおりかも見ておくと、IPv6経由の漏えいに気づきやすくなります。IPv6のDNSアドレスがルーターのお知らせ（RA）から端末に入っていると、トンネルがIPv4中心のときにそちらが優先されることがあります。

戻すときは、先にトンネルを切断し、控えておいた元のDNSの値に戻します。その後、Windowsは `ipconfig /flushdns`、macOSは `sudo dscacheutil -flushcache` と `sudo killall -HUP mDNSResponder`、Linuxは `sudo resolvectl flush-caches` でキャッシュを消し、`nslookup` で元のサーバーが使われていることを確認します。

## まとめ

- 変更前に、DNSの指定場所、AllowedIPsとの関係、自宅DNSと外部DNSの役割、戻し方を決める
- 接続後は、端末のDNSの値、`nslookup` のサーバー表示、内部名の解決、漏えいテストを順に確かめる
- IPv6のDNSが優先されていないかを見て、切り戻しでは元の値に戻してからキャッシュを消す

## 参考資料

- 消費者庁「景品表示法等」: [ページ](https://www.caa.go.jp/policies/policy/representation/fair_labeling/) (確認日: 2026-12-12)
- 厚生労働省「テレワークの適切な導入及び実施の推進のためのガイドライン」: [ページ](https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/koyou_roudou/roudoukijun/shigoto/guideline.html) (確認日: 2026-12-12)
