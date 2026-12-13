---
layout: post
title: WireGuardのEndpoint指定を変える前の確認
description: WireGuardの接続先をIPv6で書くときの表記ルール、ポート番号、DDNSとの組み合わせ、動的アドレスの扱い、疎通確認と切り戻しの手順をまとめます。
category: network
date: "2026-12-12 00:00:00 +0900"
image: /assets/img/post-1151.svg
translation_key: router-ipv6-wireguard-endpoint-checklist
sponsor_unit: flets728
affiliate: true
affiliate_link: "https://rpx.a8.net/xxxxxxxx"
affiliate_advertiser: GMOとくとくBB光アクセス
affiliate_variant: fg2
affiliate_label: とくとくBB光 mini 公式サイトで確認する
head_cta_text: 詳細・申し込みはこちら →
head_cta_variant: variant_a
---




WireGuardの接続先を決めるのが Endpoint です。IPv6ではアドレスにコロンが含まれるため、ポートを付けるときは `[2001:db8::1]:51820` のように角かっこで囲みます。基本の確認項目は[WireGuardをIPv6で使う前の確認事項](/sns-affiliate-loop/2026/12/12/router-ipv6-wireguard-checklist/)、待ち受ける側の許可は[ルーターのIPv6ファイアウォール設定を変える前の確認](/sns-affiliate-loop/2026/12/12/router-ipv6-firewall-checklist/)、接続関係は[自宅ネットワーク構成図を作る前の確認](/sns-affiliate-loop/2026/12/12/home-network-diagram-checklist/)にまとめています。

## 導入前の確認項目

| 確認項目 | 確認すること |
| --- | --- |
| IPv6アドレスの表記 | `::` は1回だけか。ポート付きは角かっこで囲んでいるか |
| ポート番号 | UDPの番号が両側で同じか。他のサービスと重複していないか |
| DDNSとの組み合わせ | ホスト名がAAAAレコードで今のアドレスを返すか。TTLと更新間隔は |
| 動的アドレスの扱い | 再起動でアドレスが変わったとき、名前を更新する方法と気づく方法 |
| 疎通確認の方法 | ハンドシェイク、ping、待ち受けをどのコマンドで見るか |
| 戻し方 | 変更前の設定、古いEndpoint、ファイアウォールの許可を控えたか |

`::` は連続する0を1回だけ省略できます。`fe80::` で始まるリンクローカルアドレスはルーターを越えて届かないため、Endpointには向きません。ポートはUDPで、待ち受ける側でも同じ番号を開けます。`51820` は例で決まった番号ではなく、IPv6ではポート転送ではなくファイアウォールで該当のUDPを許可する形が基本です。

ホスト名で指定する場合、AAAAレコードが現在のアドレスを指しているか確認します。Aレコードしかない名前や複数アドレスの名前は、意図しない接続先になることがあります。DDNSの更新主体を決め、更新後は接続をやり直す手順も用意します。

## 設定後の確認

変更したら `wg show` でEndpointと latest handshake を確認します。空のままなら、アドレスやポートの誤り、許可漏れ、公開鍵の不一致を疑います。Linuxは `ss -ulpn`、Windowsは `netstat -ano` でUDPの待ち受けを確認できます。

次にトンネル内のアドレスへ `ping -6`（Windows）または `ping6`（macOS・Linux）を送ります。グローバルアドレスはICMPが遮断されると失敗します。名前で指定している場合は `nslookup -type=AAAA ホスト名` や `dig AAAA ホスト名 +short` で解決結果を確かめます。

ルーターを再起動してアドレスが変わっても接続できるか試し、だめならDDNSの更新状況と `wg show` の表示を比べて設定を読み込み直します。

戻すときは接続を切断し、控えた設定を戻して、追加したファイアウォールの許可を削除します。DDNSの登録も元に戻すか削除し、古いEndpointの値は接続確認までメモに残します。

## まとめ

- Endpointは `[IPv6アドレス]:ポート` と書き、`::` とリンクローカルアドレスに注意する
- ポートはUDPで両側を揃え、IPv6ではファイアウォールの許可として扱う
- ホスト名はAAAAレコードとDDNSの更新主体を確認し、変更後の再読み込みと切り戻しを用意する

## 参考資料

- 消費者庁「景品表示法等」: [ページ](https://www.caa.go.jp/policies/policy/representation/fair_labeling/) (確認日: 2026-12-12)
- 厚生労働省「テレワークの適切な導入及び実施の推進のためのガイドライン」: [ページ](https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/koyou_roudou/roudoukijun/shigoto/guideline.html) (確認日: 2026-12-12)
