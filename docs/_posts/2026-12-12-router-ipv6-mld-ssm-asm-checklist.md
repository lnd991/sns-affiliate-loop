---
layout: post
title: "MLDv2でASMとSSMが混在するときの確認チェックリスト"
description: "ASMとSSMが同じネットワークに混在すると、グループごとにモードも転送経路も変わります。ff3x::/32の内側と外側の扱い、INCLUDE/EXCLUDE、レコードの単位、確認と戻し方の順序を整理します。"
category: network
date: 2026-12-12 00:00:00 +0900
image: /assets/img/post-50034-router-ipv6-mld-ssm-asm-checklist.svg
translation_key: router-ipv6-mld-ssm-asm-checklist
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2FWi-Fi%20%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC%2F&ut=eyJwYWdlIjoidXJsIiwidHlwZSI6InRleHQiLCJjb2wiOjF9"
affiliate_advertiser: "楽天市場"
published: false
---

MLDv2では、ASM（Any-Source Multicast）とSSM（Source-Specific Multicast）が混在すると、グループごとにモードも転送経路も変わります。アドレス範囲・レコード種別・ランデブーポイント（RP）の有無をグループごとに確認し、混線させないことが要点です。

## ASMとSSMの違いの整理

| 項目 | ASM | SSM |
| --- | --- | --- |
| 送信元の指定 | 指定しない（任意の送信元から受信） | 送信元とグループを組で指定する |
| レポートの形 | INCLUDE/EXCLUDEでグループ単位に表現する | INCLUDEに送信元アドレスを含めて報告する |
| RP | ランデブーポイントを経由するのが基本 | RP経由の登録は使わない |
| 向く用途 | 送信元が不定の配信 | 送信元が固定の配信 |

MLDv2の INCLUDE/EXCLUDE は MLDv1 の扱いと互換性がある一方、送信元一覧を含むレコードは MLDv2 固有です。機器が MLDv1 互換モードで動いていると、送信元情報が伝わらないことがあります。

## 確認の手順

1. グループアドレスが SSM の範囲（ff3x::/32 の内側）か、ASM の範囲かを、機器の資料と照らしてグループごとに書き出す。
2. 各グループについて、ホスト側が INCLUDE（送信元指定）で報告しているか、EXCLUDE で報告しているかを確認する。
3. ASM のグループは RP の設定先と到達性を確認する。SSM のグループに RP 設定が残っていないかも合わせて見る。
4. スヌーピング機器が MLDv2 のレコード（送信元一覧を含むもの）を保持できるか、機器の制限（エントリ数など）を確認する。
5. 送信元を切り替えたとき、受信側で転送が追随するかと、不要になった送信元のエントリが消えるかを試す。
6. 変更内容と結果を記録し、戻し方（RP 設定やモード設定の巻き戻し手順）をセットで残す。

## よくある失敗

- SSM 範囲のグループに RP 経由の設定を残し、経路が合わず受信できない
- MLDv1 互換の機器に送信元一覧つきレコードを送り、グループ単位の情報しか伝わらない
- スヌーピングのエントリ上限を超え、後から追加した送信元が保持されない
- ASM と SSM を同じ設定テンプレートで投入し、グループごとにモードが混線する

## まとめ

- アドレス範囲、レコード種別（INCLUDE/EXCLUDE と送信元一覧）、RP の要否をグループごとに切り分ける
- 機器側の MLD バージョンとスヌーピングのエントリ制限を確認してから設定を投入する
- 送信元切り替えとエントリの消去まで試し、戻し方を記録に残す

## 参考資料

- IETF「RFC 3810 Multicast Listener Discovery Version 2 (MLDv2) for IPv6」: [テキスト](https://www.rfc-editor.org/rfc/rfc3810.txt) (確認日: 2026-12-13)
- IETF「RFC 4604（IPv6における Source-Specific Multicast）」: [テキスト](https://www.rfc-editor.org/rfc/rfc4604.txt) (確認日: 2026-12-13)
