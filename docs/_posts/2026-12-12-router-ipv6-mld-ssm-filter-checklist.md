---
layout: post
title: MLDv2のフィルタモードと送信元リストの変化を確認するチェックリスト
description: MLDv2のフィルタモード（INCLUDE/EXCLUDE）の意味、複数アプリの参加をまとめた送信元リストの決まり方、レコード種別1〜6との対応、ALLOW/BLOCKが現在のモードで逆の意味になる点、確認手順と戻し方を整理します。
category: network
date: "2026-12-12 00:00:00 +0900"
image: /assets/img/post-50040-router-ipv6-mld-ssm-filter-checklist.svg
translation_key: router-ipv6-mld-ssm-filter-checklist
sponsor_unit: flets728
affiliate: true
affiliate_link: "https://rpx.a8.net/xxxxxxxx"
affiliate_advertiser: GMOとくとくBB光アクセス
affiliate_variant: fg2
affiliate_label: とくとくBB光 mini 公式サイトで確認する
head_cta_text: 詳細・申し込みはこちら →
head_cta_variant: variant_a
---




SSMの映像が再生できないのに参加は出ている、というときは、フィルタモードと送信元リストをセットで確認します。関連は[MLDv2のSSM](/sns-affiliate-loop/2026/12/12/router-ipv6-mld-ssm-checklist/)、[送信元指定](/sns-affiliate-loop/2026/12/12/router-ipv6-mld-ssm-source-checklist/)、[EXCLUDEの扱い](/sns-affiliate-loop/2026/12/12/router-ipv6-mld-ssm-exclude-checklist/)です。

## フィルタモードとは

ホストはインターフェースとグループの組ごとにフィルタモードと送信元リストを持ちます（RFC 3810）。INCLUDEはリストの送信元だけを受信（空なら離脱）、EXCLUDEはリストを除くすべてを受信（空なら全受信）です。レポートは複数ソケットの指定をまとめた結果です。

## 送信元リストの変化

EXCLUDEが1つでもあればモードはEXCLUDEで、リストは「EXCLUDE各リストの共通部分」から「INCLUDE各リストの和」を除いたものです。すべてINCLUDEなら和を取ります。INCLUDE(S)とEXCLUDE（空）が併存すると結果はEXCLUDE（空）になり、Sも含めて全送信元を受ける扱いになります。

## レコード種別との対応

| 種別 | レコード | 意味 |
| --- | --- | --- |
| 1 | MODE_IS_INCLUDE | 状態がINCLUDE |
| 2 | MODE_IS_EXCLUDE | 状態がEXCLUDE |
| 3 | CHANGE_TO_INCLUDE_MODE | INCLUDEへ変更 |
| 4 | CHANGE_TO_EXCLUDE_MODE | EXCLUDEへ変更 |
| 5 | ALLOW_NEW_SOURCES | 送信元を追加許可 |
| 6 | BLOCK_OLD_SOURCES | 送信元を遮断 |

1・2は今の状態、3・4はモード変更、5・6はリストだけ変更です。ルーター側では5・6の効果は現在のモードによって逆になり、INCLUDEならALLOW=追加・BLOCK=削除、EXCLUDEならALLOW=除外リストから削除（受信可）・BLOCK=除外リストへ追加（遮断）です。SSM範囲（ff3x::/32）では種別2・4は無視されます。

## 確認方法

変更前に、インターフェース、S、G、アプリ、MLDのバージョン、SSM範囲、PIMのモードを記録します。

1. Wiresharkの `icmpv6.type == 143` でRecord Type、Number of Sources、送信元を読む
2. データの `ipv6.src` / `ipv6.dst` と実際のS・Gを比べ、映像も再生する
3. 端末は `netsh interface ipv6 show joins` や `ip -6 maddr show` で見る
4. ルーターは `show ipv6 mld groups detail` や `show ipv6 mroute` で（S,G）とモードを見る（機種による）

## 戻し方

一度に一つだけ戻し、日時と設定値をメモします。同じグループのアプリやタブを終了してINCLUDE(S)に戻ったことを確認し、MLDのバージョン、SSM範囲、PIMのモードを元に戻して保存します。再接続後に参加と映像再生を再確認します。

## まとめ

- フィルタモードはインターフェースとグループごとの状態で、空リストの意味がINCLUDEとEXCLUDEで逆になる
- ALLOW/BLOCKは現在のモードで効果が逆なので、モードとセットで読む

## 参考資料

- IETF「RFC 3810 (MLDv2)」: [ページ](https://datatracker.ietf.org/doc/rfc3810/) (確認日: 2026-12-13)
- IETF「RFC 4604 (SSM)」: [ページ](https://datatracker.ietf.org/doc/rfc4604/) (確認日: 2026-12-13)
