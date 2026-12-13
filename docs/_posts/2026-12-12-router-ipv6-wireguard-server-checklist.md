---
layout: post
title: WireGuardサーバーを自宅に立てる前の確認
description: 自宅にWireGuardサーバーを置く前に、設置場所、鍵の生成と保管、インターフェース設定、NATとファイアウォール、クライアント追加、戻し方を順に確認する手順を整理します。
category: network
date: "2026-12-12 00:00:00 +0900"
image: /assets/img/post-1160.svg
translation_key: router-ipv6-wireguard-server-checklist
sponsor_unit: flets728
affiliate: true
affiliate_link: "https://rpx.a8.net/xxxxxxxx"
affiliate_advertiser: GMOとくとくBB光アクセス
affiliate_variant: fg2
affiliate_label: とくとくBB光 mini 公式サイトで確認する
head_cta_text: 詳細・申し込みはこちら →
head_cta_variant: variant_a
---




自宅の外から端末を内部ネットワークにつなぐために、WireGuardサーバーを立てることがあります。設定前に「どこに置くか」「鍵をどう守るか」「失敗したらどう戻すか」を決めておくと迷いません。土台となる考え方は[WireGuardをIPv6で使う前の確認事項](/sns-affiliate-loop/2026/12/12/router-ipv6-wireguard-checklist/)、接続先の書き方は[WireGuardのEndpoint指定を変える前の確認](/sns-affiliate-loop/2026/12/12/router-ipv6-wireguard-endpoint-checklist/)、入口を開ける判断は[ポート開放（ポートフォワーディング）を設定する前の確認](/sns-affiliate-loop/2026/12/12/port-forwarding-basics-checklist/)にまとめています。

## 導入前の確認項目

立てる前に、次の項目を順に決めます。

| 確認項目 | 確認すること |
| --- | --- |
| 設置場所 | 常時給電・有線LAN・放熱を確保でき、家族がコンセントを抜かない場所か。LAN側のアドレスを固定できるか |
| 鍵の生成と保管 | 秘密鍵・公開鍵・事前共有鍵をどのコマンドで作り、ファイル権限と保管先をどこにするか。配る相手と方法は決まっているか |
| インターフェース設定 | トンネル内のアドレスが既存のLANと重複しないか。UDPの待ち受けポートとMTUは決まっているか |
| NATとファイアウォール | ルーターで許可するUDPを絞れるか。IPv6はピンホールで足りるか。中継するならIP転送とNATが必要か |
| クライアント追加 | 端末ごとに別の鍵と別のアドレスを割り当てる表を用意したか。QRコードを誰に見せないか |
| 戻し方 | 変更前の設定の控えはあるか。サービスを止める手順と、ルーターの許可を消す手順は分かっているか |

設置場所は、ルーター自身か常時稼働できるミニPCやNASが候補です。LAN側アドレスはDHCPのままだと再起動で変わるため、固定アドレスかDHCP予約にします。

鍵は `wg genkey` で秘密鍵、`wg pubkey` で公開鍵、`wg genpsk` で事前共有鍵を作れます。秘密鍵は所有者だけが読める権限（600）にし、パスワード管理アプリなど暗号化された場所に控えます。チャットやスクリーンショットへの貼り付けは避けます。

インターフェースは `[Interface]` に自機のトンネル内アドレス、UDPの `ListenPort`、秘密鍵を書きます。IPv6ではトンネル内にULA（`fd00::` など）を使うと、回線が変わっても設定を保ちやすいです。`[Peer]` には相手の公開鍵と、その端末に通す `AllowedIPs` を書きます。

ルーター側では、IPv4ならUDPポートの転送、IPv6ならファイアウォールで該当UDPだけを通すピンホールを設定します。サーバー経由でクライアントをインターネットに出させる場合は、IP転送とNATが加わり、`AllowedIPs` の範囲も広がります。ルーターの管理画面まで外に公開しないようにします。

クライアントは1台につき1組の鍵と1つのアドレスを割り当て、名前・公開鍵・割当アドレス・追加日を表に残します。QRコードは、画面を他人に見られない場所で表示します。

## 設置後の確認

設定を反映したら `wg show` でハンドシェイクの時刻を確認し、クライアントからトンネル内アドレスへ ping を送ります。つながらないときは、鍵の取り違え、ポートの許可漏れ、`AllowedIPs` の誤りを順に疑います。サーバーを再起動し、サービスが自動で立ち上がるかも試します。

戻すときは `wg-quick down wg0` や `systemctl stop wg-quick@wg0` でサービスを止め、ルーターに追加した許可を削除し、配った鍵を失効させます。動作確認が済むまで、古い設定と鍵はメモに残します。

## まとめ

- 設置場所は常時給電と有線LANを確保し、LAN側アドレスを固定する
- 鍵は端末ごとに分け、権限を絞って暗号化した場所に保管し、配布先を最小限にする
- 変更前に設定を控え、止める手順・許可の削除・鍵の失効まで決めてから作業する

## 参考資料

- 消費者庁「景品表示法等」: [ページ](https://www.caa.go.jp/policies/policy/representation/fair_labeling/) (確認日: 2026-12-12)
- 厚生労働省「テレワークの適切な導入及び実施の推進のためのガイドライン」: [ページ](https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/koyou_roudou/roudoukijun/shigoto/guideline.html) (確認日: 2026-12-12)
