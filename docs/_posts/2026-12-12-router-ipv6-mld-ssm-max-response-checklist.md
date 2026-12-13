---
layout: post
title: MLDv2の最大応答コードとSSM応答を確認するチェックリスト
description: MLDv2クエリの最大応答コード（MRC）の意味と計算式、SSMの送信元固有クエリで使われるLLQI、QRVとの関係、応答がどう統合されるか、Wiresharkでの確認手順と設定の戻し方を整理します。
category: network
date: "2026-12-12 00:00:00 +0900"
image: /assets/img/post-50098-router-ipv6-mld-ssm-max-response-checklist.svg
translation_key: router-ipv6-mld-ssm-max-response-checklist
sponsor_unit: flets728
affiliate: true
affiliate_link: "https://rpx.a8.net/xxxxxxxx"
affiliate_advertiser: GMOとくとくBB光アクセス
affiliate_variant: fg2
affiliate_label: とくとくBB光 mini 公式サイトで確認する
head_cta_text: 料金プランを比較する →
head_cta_variant: variant_c
---




SSMで映像を止めたのに（S,G）が残る、といった症状は、MLDv2クエリの最大応答コード（MRC）と端末の待ち時間の関係で説明できることがあります。SSMの基本は[MLDv2のSSMを確認するチェックリスト](/sns-affiliate-loop/2026/12/12/router-ipv6-mld-ssm-checklist/)、クエリの読み方は[MLDv2クエリを受けたときのSSM確認チェックリスト](/sns-affiliate-loop/2026/12/12/router-ipv6-mld-ssm-query-checklist/)、タイマーは[MLDv2のSSMでMALIとLLQIのタイマーを確認するチェックリスト](/sns-affiliate-loop/2026/12/12/router-ipv6-mld-ssm-timer-checklist/)と合わせて読むとつながります。

## 最大応答コードとは

MRCは、MLDv2クエリ（ICMPv6タイプ130）の先頭付近にある16ビットのフィールドで、端末がレポート（タイプ143）を返すまでに待ってよい最大時間を表します。実際の値はミリ秒単位の「最大応答遅延（Maximum Response Delay）」に換算されます。端末はこの範囲でランダムに待つだけで、MRCはグループや送信元の数、SSMのフィルタ内容を変えるものではありません。

## MRCから最大応答遅延を計算する

換算は2通りです。

- 32768未満: MRCの値がそのままミリ秒になる（1000なら1秒）
- 32768以上: `(mant | 0x1000) << (exp+3)` ミリ秒。ここで `exp = (MRC >> 12) & 0x7`、`mant = MRC & 0xFFF`

| MRC | 計算 | 最大応答遅延 |
| --- | --- | --- |
| 0x03E8 (1000) | 32768未満なのでそのまま | 1秒 |
| 0x8000 (32768) | exp=0, mant=0 | 32.768秒 |
| 0x8001 (32769) | exp=0, mant=1 | 32.776秒 |
| 0xFFFF (65535) | exp=7, mant=0xFFF | 約140分 |

32768（0x8000）を境に式が切り替わりますが、境界ではどちらも32.768秒で連続します。超えると刻みが粗くなり、最初は8ミリ秒、最大付近では1024ミリ秒です。表現できない値は次に小さい値を使うのがRFC 3810の勧めです。

## SSMの応答と最大応答遅延

一般クエリのMRCはQRI（既定10秒）から、グループ固有・送信元固有クエリのMRCはLLQI（既定1秒）から作られます。SSMのアプリはINCLUDE(S)で参加するため、送信元固有クエリには、クエリの送信元と自分の受信元の共通部分があるときだけ応答します。MRCを短くすると離脱の検出は速くなりますが、複数端末のレポートが集中します。RFC 3810は、レポートの平均レートを「応答する端末数 ÷ 最大応答遅延」で見積もれるとしています。

## QRVとの関係

同じクエリには、クエリアのロバストネス変数を伝えるQRVが3ビットで入ります。値は0〜7で、0は未指定（受け手は既定の2などを使う）を意味し、8以上は表現できず0になります。MRC自体はQRVで変わりませんが、離脱までの合計はLLQT = RV × LLQI、状態の保持はMALI = RV × QI + QRI で決まるため、QRV（RV）を上げるほど判定は遅くなります。既定はRV 2、QI 125秒、QRI 10秒、LLQI 1秒で、MALIは260秒、LLQTは2秒です。一般クエリではQRIをQIより小さくします。

## 応答の統合

MLDv1と違い、MLDv2には他の端末のレポートを見て自分の応答を取りやめる「ホスト抑制」がありません。同じグループを受ける端末が複数いれば、それぞれがレポートを返します。統合されるのは1台の端末の中の保留応答です。一般クエリの応答が先に予定されていれば追加せず、同じグループへのクエリは残り時間と新しい待ち時間の早い方に一本化し、送信元固有クエリが続くと送信元リストを足して1回にまとめます。複数のレコードは1つのレポートに詰められます。

## 確認方法

変更前に、対象インターフェース、G、S、使うアプリ、MLDのバージョン、QRI・LLQI・RV、日時を記録します。

| 確認項目 | 確認すること |
| --- | --- |
| MRCと計算値 | クエリのMRCと、Wiresharkが示す最大応答遅延 |
| クエリ種別 | 一般か、グループ固有か、送信元固有か |
| QRVとQQIC | 0〜7の範囲か、QIとの大小関係 |
| 応答の時刻 | クエリからレポートまでが最大応答遅延以内か |
| 応答の内容 | INCLUDEの共通部分と送信元リスト |
| 消えるまで | 約2秒（LLQT）か約260秒（MALI）か |

1. Wiresharkで `icmpv6.type == 130` を追い、MRC、QRV、QQIC、送信元数を読む
2. `icmpv6.type == 143` のレポートと突き合わせ、クエリからの経過時間と応答数を数える
3. 端末は `ip -6 maddr show` や `netsh interface ipv6 show joins`、ルーターは `show ipv6 mld groups detail` 相当で（S,G）を見る（環境による）
4. 映像を止めて参加情報が消えるまでの時間を測り、LLQTかMALIかを切り分ける
5. チャンネル切り替えでも同じ手順を繰り返す

## 戻し方

変更前のQRI、LLQI、RVと対象インターフェースを控えます。問題が出たら一度に一つだけ戻し、既定（QRI 10秒、LLQI 1秒、RV 2）に近づけます。保存して再起動し、端末を再接続したら、IPv6アドレスの取得、`ping -6 ff02::1%<インターフェース>`、参加グループ、映像の再生を再確認します。再度キャプチャして、MRCと（S,G）が元どおりかまで見ておくと再発を防げます。

## まとめ

- MRCは応答までの最大待ち時間で、32768未満はミリ秒、以上は指数表現
- SSMの送信元固有クエリはLLQI（既定1秒）から作られ、INCLUDEの共通部分があるときだけ応答する
- MRCはQRVで変わらないが、LLQT = RV × LLQI、MALI = RV × QI + QRI はRVに比例する
- MLDv2にホスト抑制はなく、統合されるのは1台の中の保留応答だけ
- 変更前の値を記録し、一つずつ戻して参加と再生を再確認する

## 参考資料

- IETF「RFC 3810: Multicast Listener Discovery Version 2 (MLDv2) for IPv6」: [ページ](https://datatracker.ietf.org/doc/rfc3810/) (確認日: 2026-12-13)
- IETF「RFC 4604: Using IGMPv3 and MLDv2 for Source-Specific Multicast」: [ページ](https://datatracker.ietf.org/doc/rfc4604/) (確認日: 2026-12-13)
