---
layout: post
title: "MLDv2のSSMとMTUを確認するチェックリスト"
description: "MLDv2のレポートがMTUを超えたときの分割の決まり、送信元数の実質的な上限、最大応答コードとの役割の違い、MTUが小さい環境での注意点、確認手順と戻し方を整理します。"
category: network
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-50092-router-ipv6-mld-ssm-mtu-checklist.svg
translation_key: router-ipv6-mld-ssm-mtu-checklist
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=Wi-Fi%20%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

SSMで一部の送信元だけ受信される、ルーターの（S,G）が欠ける、といった症状は、MLDv2のメッセージがリンクのMTUに収まらないことが原因のことがあります。関連は[MLDv2のSSM](/sns-affiliate-loop/2026/12/12/router-ipv6-mld-ssm-checklist/)、[MLDv2クエリとSSM](/sns-affiliate-loop/2026/12/12/router-ipv6-mld-ssm-query-checklist/)、[IPv6のMTU・MSS](/sns-affiliate-loop/2026/12/12/router-ipv6-mtu-checklist/)です。

## MTUとは（MLDに効く範囲）

MTUは1つのIPパケットがリンク上を流せる最大サイズです。IPv6は全リンクで1280以上が必須で、イーサネットは1500が一般的です（RFC 8200）。MLDはホップリミット1のリンクローカル通信なので、経路全体ではなくそのリンクのMTUが効きます。

MLDv2レポート（ICMPv6タイプ143）は、IPv6ヘッダー40、ホップバイホップ8、ICMPv6ヘッダー8の56オクテットにレコードを並べます。レコード1件はヘッダー20オクテット（種別、補助データ長、送信元数、グループアドレス）に、送信元1件あたり16オクテットです。1レコードの目安は `(MTU - 56 - 20) ÷ 16` 件で、MTU 1500なら約89件、1280なら約75件です（計算上の目安）。クエリでは、RFC 3810がMTU 1500で送信元89件という例を示しています。

## レポートの分割

RFC 3810は、レコードが1つのレポートに収まらない場合、複数のレポートに分けて送ると定めています（5.2.15）。1レコード自体が大きすぎるときは、IS_EXとTO_EX以外は送信元を部分集合に分けて別々に送り、IS_EXとTO_EXは入る分だけ載せて残りを報告しません。

SSMのアプリは通常INCLUDEなので後者にはなりませんが、ASMのアプリが同じ端末にいるとEXCLUDEのレコードが生まれ、送信元が黙って欠けることがあります。SSM範囲（ff3x::/32）ではEXCLUDEを使わない決まりもあり（RFC 4604）、モードを混在させないことが大切です。分割されたレポートは別々のパケットなので、1つ失われるとルーター側の状態も一部だけ欠けます。

## 送信元数の上限

送信元数は16ビットで理論上65535件まで表せますが、実際の上限はずっと小さく、MTUで決まります。RFC 3810は実装が送信元リストに制限を設けてよいともしており、数千件を一度に購読するとレポートが多数に分かれ、ロスと処理負荷が増えます。

## 最大応答コードとの関係

クエリの最大応答コード（MRC）は応答までの最大待ち時間を表す16ビットで、32768未満はミリ秒の直線値、それ以上は `(mant | 0x1000) << (exp+3)` ミリ秒の指数表現です。端末は0から最大応答遅延の間でランダムに待ってからレポートを返します。

MRCはタイミングの値で、MTUや送信元数の上限を変えるものではありません。短くするとレポートが集中し、長くすると分散する代わりに離脱の反映が遅れます。クエリ自身もMTUの制約を受け、送信元固有クエリに載る送信元は一部だけのことがあるため、端末は自分の受信元との共通部分があるときだけ応答します。MRCを小さくしても、切り捨てられたレコードは戻りません。

## MTUが小さいときの注意

MTUが1280まで小さいと1レコードの送信元は約75件まで減り、同じ購読でもレポートが増えます。トンネルやPPPoE、VPNではMTUが小さくなりやすいので、MLDを使うリンクが1280を下回っていないか確認します。

## 確認方法

変更前に、MTU、MLDのバージョン、SとG、使うアプリ、MRCとQRVを記録します。

| 確認項目 | 確認すること |
| --- | --- |
| MTU | 端末とルーターの各インターフェースの値（1280未満がないか） |
| レポート長 | フレーム長がMTUに近すぎないか |
| レコード | 1レコードの送信元数、同じグループのレポート数、EXCLUDEでの欠落 |
| MRC | クエリの値と、レポートが集中していないか |

1. Wiresharkで `icmpv6.type == 143` を追い、フレーム長、レコード種別、送信元数を読む
2. `icmpv6.type == 130` でクエリのMRC、送信元数、QRVを確認する
3. 端末は `netsh interface ipv6 show subinterfaces` や `ip link show`、ルーターは `show ipv6 mld groups detail` などで（S,G）を見る（機種による）
4. 実際に映像を再生し、参加表示と再生の両方で確認する

## 戻し方

MTUやMLDの設定を変えていたら、控えた値に一つずつ戻し、保存して機器を再起動します。再接続後にIPv6アドレスの取得、`ping -6 ff02::1%<インターフェース>`、参加グループ、映像の再生を再確認し、再度キャプチャして欠落がないかを見ます。

関連する記事として、[MLDv2のクエリア選出とSSMを確認するチェックリスト](/sns-affiliate-loop/2026/12/12/router-ipv6-mld-ssm-querier-checklist/)、[MLDv2の最大応答コードとSSM応答を確認するチェックリスト](/sns-affiliate-loop/2026/12/12/router-ipv6-mld-ssm-max-response-checklist/)、[MLDv2のリスナー報告をSSMで確認するチェックリスト](/sns-affiliate-loop/2026/12/12/router-ipv6-mld-ssm-listener-checklist/)、[MLDv2のSSMでインターフェース番号（zone ID）を確認するチェックリスト](/sns-affiliate-loop/2026/12/12/router-ipv6-mld-ssm-interface-index-checklist/)、[MLDv1とMLDv2が共存するときのSSM確認チェックリスト](/sns-affiliate-loop/2026/12/12/router-ipv6-mld-ssm-query-version-checklist/)、[MLDv2でASMとSSMが混在するときの確認チェックリスト](/sns-affiliate-loop/2026/12/12/router-ipv6-mld-ssm-asm-checklist/)も合わせて確認できます。

## まとめ

- レポートの実質的な送信元上限はMTUで決まり、1500で約89件、1280で約75件が1レコードの目安
- 収まらないレコードは分割されるが、IS_EXとTO_EXは切り捨てられる
- MRCは応答を分散するタイミングの値で、MTUや送信元数の上限を変えない
- 変更前の値を記録し、一つずつ戻して参加と再生を再確認する

この記事にはアフィリエイト広告を含みます。

## 参考資料

- IETF「RFC 3810: Multicast Listener Discovery Version 2 (MLDv2) for IPv6」: [ページ](https://datatracker.ietf.org/doc/rfc3810/) (確認日: 2026-12-13)
- IETF「RFC 4604: Using IGMPv3 and MLDv2 for Source-Specific Multicast」: [ページ](https://datatracker.ietf.org/doc/rfc4604/) (確認日: 2026-12-13)
- IETF「RFC 8200: Internet Protocol, Version 6 (IPv6) Specification」: [ページ](https://datatracker.ietf.org/doc/rfc8200/) (確認日: 2026-12-13)
