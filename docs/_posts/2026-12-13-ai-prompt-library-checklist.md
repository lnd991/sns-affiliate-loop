---
layout: post
title: "AIでプロンプトを管理・再利用するチェックリスト"
description: "うまくいったAIへの指示を再利用するために、目的、記録する項目、変数の置き方、禁止事項、バージョン管理、共有範囲、個人情報、見直し、チームでの運用をまとめます。"
category: ai
date: 2026-12-13 00:00:00 +0900
image: /assets/img/post-9078.svg
translation_key: ai-prompt-library-checklist
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2F%25E3%2583%25A1%25E3%2583%25A2%25E5%25B8%25B3%2F&link_type=text&ut=eyJwYWdlIjoidXJsIiwidHlwZSI6InRleHQiLCJjb2wiOjF9"
affiliate_advertiser: "楽天市場"
---


同じ指示を毎回書き直すと、結果がばらつきます。うまくいった指示を型として残すと、同じ品質で再利用できます。ただし、入力に個人情報や機密情報を入れないようにしてください。

## 1. 目的を決める

- 何を繰り返しやりたいか
- 誰が使うか
- 出力をどう使うか
- どのくらいの品質が必要か

## 2. うまくいった例を保存する

- 指示の全文
- 入力の例
- 出力の例
- 良かった理由
- うまくいかなかった例

## 3. 記録する項目を決める

- 名前
- 目的
- 使う場面
- モデルやツール
- 入力の形式
- 出力の形式
- 注意点
- 作成日・更新日

## 4. 変数を置き換えられるようにする

- 顧客名や日付は {% raw %}`{{会社名}}`{% endraw %}、{% raw %}`{{日付}}`{% endraw %} のようにする
- 変える部分と固定する部分を分ける
- 例を一つ入れる
- 入力が空のときにどうするか決める

## 5. 禁止事項を書く

- してはいけないこと
- 出してはいけない情報
- 断定してはいけない内容
- 古い情報を使わない
- 長さの上限

## 6. バージョン管理をする

- 変更したら番号を付ける
- 変更した理由を残す
- 前の版も保存する
- 使う版を一つに決める

## 7. 共有範囲を決める

- 自分だけ
- チーム
- 顧客と共有するか
- 権限を確認する
- 社内ルールは[在宅ワークでAI利用ルールを決めるチェックリスト](/sns-affiliate-loop/2026/12/13/ai-workplace-rules-checklist/)

## 8. 個人情報を入れない

- 顧客名・連絡先・契約情報は例から除く
- ダミーのデータを使う
- 学習に使われない設定か確認する
- 詳しくは[AIチャットを安全に使うチェックリスト](/sns-affiliate-loop/2026/12/13/ai-chat-work-safety-checklist/)

## 9. 定期的に見直す

- 出力が劣化していないか
- モデルが変わっていないか
- 料金や制限が変わっていないか
- 使われていないプロンプトを整理する

## 10. チームで運用する

- 命名ルール
- 置き場所
- 誰が更新するか
- 使い方の説明
- 困ったときの相談先
- 業務マニュアルは[AIで業務マニュアルを作るチェックリスト](/sns-affiliate-loop/2026/12/13/ai-work-manual-checklist/)、自動化への組み込みは[AIで定型作業を自動化するチェックリスト](/sns-affiliate-loop/2026/12/13/ai-work-automation-checklist/)も参考にする

関連する記事として、[AIへのプロンプトを書く前に確認する6つのこと](/sns-affiliate-loop/2026/12/12/ai-prompt-basics-checklist/)も合わせて確認できます。

## まとめ

- うまくいった指示と入出力を保存する
- 変わる部分を変数にする
- 禁止事項と出力の形式を書く
- 版と共有範囲を管理する
- 個人情報を例に入れず、定期的に見直す

この記事にはアフィリエイト広告を含みます。

## 参考資料

- OpenAI「Terms of Use」: [ページ](https://openai.com/policies/terms-of-use/) (確認日: 2026-12-13)
- OpenAI「Enterprise Privacy」: [ページ](https://openai.com/enterprise-privacy/) (確認日: 2026-12-13)
