---
layout: post
title: "AIをローカル（オフライン）で使うチェックリスト"
description: "機密性の高い仕事でローカルAIを使うときに、目的、モデルの入手元とライセンス、PCの性能、保存場所、バックアップ、更新、出力の確認を整理します。"
category: ai
date: 2026-12-13 00:00:00 +0900
image: /assets/img/post-1350.svg
translation_key: ai-local-ai-privacy-checklist
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=%E3%82%B0%E3%83%A9%E3%83%95%E3%82%A3%E3%83%83%E3%82%AF%E3%83%9C%E3%83%BC%E3%83%89&tag=loopbg-22"
affiliate_advertiser: "Amazon"
published: false
---

クラウドのAIに送れない資料を扱うとき、自分のPCで動くローカルAIが選択肢になります。ただし、性能や安全性はモデルと設定に左右されます。導入前に確認してください。

## 1. 目的を決める

- 何をしたいか（要約、文章の整理、翻訳、コーディング補助）
- 機密性の高さ
- 精度がどれくらい必要か
- 出力を誰が確認するか

## 2. モデルの入手元を確認する

- 公式の配布元から入手する
- 作者と配布元を確認する
- 改変版や不明な配布元を避ける
- モデルのバージョンとハッシュを記録する

## 3. ライセンスを確認する

- 商用利用ができるか
- 再配布の条件
- 出力の利用条件
- クレジット表記
- 規約の原文を読む

## 4. PCの性能を確認する

- メモリ
- ストレージの空き容量
- GPU の有無とメモリ
- 発熱とファンの音
- 消費電力
- 性能が足りない場合は、モデルを小さくするか用途を絞る

## 5. 保存場所を決める

- モデルファイルの置き場所
- 会話ログの保存先
- バックアップ
- ディスクの[暗号化](/sns-affiliate-loop/2026/12/12/file-encryption-checklist/)
- 共有PCの場合は、他の利用者と分ける

## 6. ネットワークを確認する

- 完全にオフラインで使うか、更新時だけ接続するか
- 外部送信をしない設定
- テレメトリや自動更新の有無
- ファイアウォールで通信を制限する

## 7. バックアップと復元

- モデルと設定のバックアップ
- 定期的な復元テスト
- 壊れたときの再ダウンロード手順

## 8. 更新と脆弱性

- ランタイム（実行環境）の更新
- セキュリティ情報の確認
- 使わなくなったモデルの削除
- 更新後に設定が変わっていないか確認

## 9. 出力を確認する

- 小さいモデルは誤りが多い
- 数字・固有名詞・否定を確認する
- 重要な判断は人と一次情報で確認する
- 詳しくは[AIの出力を事実確認するチェックリスト](/sns-affiliate-loop/2026/12/13/ai-fact-checking-checklist/)

## 10. 仕事のルールに合わせる

- 機密情報の扱い
- 顧客データ
- 記録と保存期間
- 詳しくは[AIチャットを安全に使うチェックリスト](/sns-affiliate-loop/2026/12/13/ai-chat-work-safety-checklist/)と[顧客データの扱い](/sns-affiliate-loop/2026/12/12/private-customer-data-handling-checklist/)

（[経済産業省 AI事業者ガイドライン検討会](https://www.meti.go.jp/shingikai/mono_info_service/ai_shakai_jisso/index.html)、[個人情報保護委員会](https://www.ppc.go.jp/personalinfo/)）

## まとめ

- 目的と必要な精度を先に決める
- モデルの入手元とライセンスを確認する
- PCの性能・発熱・電力を確認する
- 保存場所・暗号化・バックアップ・更新を決める
- 出力は人と一次情報で確認する

## 参考資料

- 経済産業省「AI事業者ガイドライン検討会」: [ページ](https://www.meti.go.jp/shingikai/mono_info_service/ai_shakai_jisso/index.html) (確認日: 2026-12-13)
- 個人情報保護委員会「個人情報保護」: [ページ](https://www.ppc.go.jp/personalinfo/) (確認日: 2026-12-13)
