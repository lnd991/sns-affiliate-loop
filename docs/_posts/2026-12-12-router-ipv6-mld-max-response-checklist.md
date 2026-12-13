---
layout: post
title: IPv6のMLD最大応答時間（Max Response Code）を確認するチェックリスト
description: MLDの問い合わせに含まれる最大応答時間（Max Response Code）の意味と既定値、端末が待つ時間、短く・長くしたときの影響、Wiresharkやルーター画面での確認方法、元に戻す手順を整理します。
category: network
date: "2026-12-12 00:00:00 +0900"
image: /assets/img/post-9011.svg
translation_key: router-ipv6-mld-max-response-checklist
sponsor_unit: flets728
affiliate: true
affiliate_link: "https://rpx.a8.net/xxxxxxxx"
affiliate_advertiser: GMOとくとくBB光アクセス
affiliate_variant: fg2
affiliate_label: とくとくBB光 mini 公式サイトで確認する
head_cta_text: 料金プランを比較する →
head_cta_variant: variant_c
---




MLD（Multicast Listener Discovery）の問い合わせ（Query）には、「応答までの最大待ち時間」を表すMax Response Codeというフィールドがあります。端末はこれを見てすぐには応答せず、ランダムな待ち時間の後にレポートを返します。この値を変えると、離脱の反映速度とレポートの集中具合が変わります。ここでは、意味と既定値、端末の待ち方、短く・長くしたときの影響、確認方法、戻し方を整理します。基本の用語は[IPv6のMLDを確認するチェックリスト](/sns-affiliate-loop/2026/12/12/router-ipv6-mld-checklist/)、問い合わせ役は[IPv6のMLDクエリアを確認するチェックリスト](/sns-affiliate-loop/2026/12/12/router-ipv6-mld-querier-checklist/)、再送回数との関係は[IPv6のMLDロバストネス変数を確認するチェックリスト](/sns-affiliate-loop/2026/12/12/router-ipv6-mld-robustness-checklist/)も参考にしてください。

## 確認項目

| 確認項目 | 確認すること |
| --- | --- |
| 症状の切り分け | 離脱が遅いのか、レポートが集中して一時的に重いのか、どちらを直したいのか |
| 現在値 | ルーターの「Query Response Interval」「Last Listener Query Interval」と、キャプチャ上のMax Response Code |
| クエリの種類 | 全体向け（General）はQRI、特定アドレス向けはLLQIと、別の値で決まる |
| クエリ間隔との関係 | QRIがQuery Interval（既定125秒）より小さいか。MALI（RV×QI+QRI）も変わる |
| MLDバージョン | MLDv1互換の問い合わせは、指数表現ではなくミリ秒の直線値になる |
| 戻し方 | 元の値と対象インターフェースを記録し、戻した後に主要機能を確認できるか |

## Max Response Codeとは

Max Response Codeは、問い合わせ（ICMPv6タイプ130）の先頭付近にある16ビットのフィールドで、「応答を返すまでに待ってよい最大時間」を表します。MLDv2（RFC 3810）では、値が32768未満ならそのままミリ秒の最大応答遅延になり、32768以上なら浮動小数点として `(mant | 0x1000) << (exp+3)` ミリ秒で計算します。32.768秒以上は指数部で表すため、値が大きくなるほど刻みが粗くなります（小さい範囲では8ミリ秒刻み）。MLDv1（RFC 2710）の問い合わせは指数表現を使わず、同じフィールドをミリ秒の直線値として扱います。

## クエリに含まれる値

値はクエリア（通常はルーター）が決め、端末はそれに従うだけです。全体向けの問い合わせにはQuery Response Interval（QRI、既定10秒）が入り、特定のアドレスや送信元を確認する問い合わせにはLast Listener Query Interval（LLQI、既定1秒）が入ります。QRIはQuery Interval（QI、既定125秒）より小さくする必要があり、離脱を判断するまでのMALI（Multicast Address Listening Interval）は RV×QI+QRI で決まります。つまりMax Response Codeを短くすると、MALIもその分だけ短くなります。

## 端末が待つ時間

端末は最大応答遅延を受け取ると、0より大きく最大値以下の範囲でランダムなタイマーを選び、期限が来たらレポートを返します。全員が一斉に返さないよう分散させる仕組みで、待つ時間が最大値ぴったりになるとは限りません。MLDv1では、他の端末のレポートを先に聞くと自分の応答を取りやめる（抑制する）ため、台数が多いほど実際に返るレポートは少なくなります。

## 短く・長くしたときの影響

- 短くする: 最後の受信者の離脱を早く検出でき、チャンネル切り替えが速くなる。一方でレポートが短時間に集中し、リンクとスイッチに一時的な負荷がかかる
- 長くする: レポートが時間的に分散し、トラフィックの山が小さくなる。一方で離脱の反映が遅れ、MALIも延びる
- 全体向けクエリでは「山の大きさ」、特定アドレス向けクエリでは「離脱の速さ」に主に効く
- 値を極端に短くしても、端末の処理や回線の速さが追いつかなければ効果は限られる

RFC 3810も、レポートの平均レートは「応答する端末数÷最大応答遅延」で見積もれると説明しています。

## 確認方法

1. ルーターの管理画面で「MLD Query Response Interval」「MLD Last Listener Query Interval」などの現在値を確認する
2. Wiresharkで `icmpv6.type == 130` を追い、問い合わせごとにMax Response Codeと計算後のMaximum Response Delayを読む
3. 関連する端末側の値は、Linuxなら `sysctl net.ipv6.conf.<インターフェース名>.mld_qrv` や `mld_qi` で見る（Max Response自体はクエリア側の設定）
4. 映像の受信を止め、`ip -6 maddr show` やスイッチの一覧から参加情報が消えるまでの時間を測り、MALIと照らし合わせる

## 戻し方

変更前のQRI・LLQI、対象インターフェースやVLAN、日時を記録します。問題が出たら変更を一つずつ戻し、保存後に機器を再起動して端末を再接続します。IPv6アドレスの取得、`ping -6 ff02::1%<インターフェース>`、映像・端末検出・会議アプリを再確認し、参加情報が消えるまでの時間も測り直します。

## まとめ

- Max Response Codeは問い合わせに含まれる「応答までの最大待ち時間」で、端末はその範囲でランダムに待つ
- 全体向けはQRI（既定10秒）、特定アドレス向けはLLQI（既定1秒）が入る
- 短くすると離脱は速いがレポートが集中し、長くすると分散するが離脱が遅れる
- 値が大きくなるほど刻みが粗くなり、MALI＝RV×QI+QRIも連動する
- 変更前の値を記録し、一つずつ戻して主要機能を再確認する

## 参考資料

- IETF「RFC 3810: Multicast Listener Discovery Version 2 (MLDv2) for IPv6」: [ページ](https://datatracker.ietf.org/doc/rfc3810/) (確認日: 2026-12-13)
- IETF「RFC 2710: Multicast Listener Discovery (MLD) for IPv6」: [ページ](https://datatracker.ietf.org/doc/rfc2710/) (確認日: 2026-12-13)
