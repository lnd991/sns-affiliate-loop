---
layout: post
title: "AIで表計算の数式を作るチェックリスト"
description: "AIに表計算の関数や数式を作ってもらうときに、目的、元データの形式、数式の説明、検算、エラーの確認、範囲指定、コピー時の注意、機密情報を整理します。"
category: ai
date: 2026-12-13 00:00:00 +0900
image: /assets/img/post-1426.svg
translation_key: ai-spreadsheet-formula-checklist
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2F%E3%83%8E%E3%83%BC%E3%83%88%E3%83%91%E3%82%BD%E3%82%B3%E3%83%B3%2F&ut=eyJwYWdlIjoidXJsIiwidHlwZSI6InRleHQiLCJjb2wiOjF9"
affiliate_advertiser: "楽天市場"
published: false
---

AIは、やりたい集計を伝えると関数や数式の候補を出してくれます。ただし、列の範囲や条件を間違えることがあります。数式は必ず小さな範囲で検算してください。

## 1. 目的を決める

- 何を集計したいか（合計、平均、件数、抽出、照合）
- 条件（期間、担当者、分類）
- 出力をどこに使うか

## 2. 元データの形式を確認する

- 1行1件になっているか
- 見出し行があるか
- 空白行や合計行が混ざっていないか
- 数字が文字列になっていないか
- 日付の形式がそろっているか

## 3. AIに依頼する

- やりたいことを日本語で伝える
- 列名と範囲を伝える
- 使っているソフト（Excel、Google スプレッドシート）を伝える
- 数式の意味の説明も求める

## 4. 数式を読む

- 参照している範囲が正しいか
- 条件の向き（以上／より大きい、含む／含まない）
- 絶対参照と相対参照
- エラー処理が入っているか

## 5. 小さな範囲で試す

- 数行のサンプルで試す
- 手計算と比べる
- 条件に合う行が1件だけの場合も試す
- 空白や文字列が混ざった場合を試す

## 6. 検算する

- 合計と内訳が合うか
- 件数が想定と合うか
- 別の方法（並べ替え、フィルタ）で確認する
- 極端に大きい値や小さい値がないか

## 7. エラーを確認する

- 参照先の列がずれていないか
- 数値と文字列の混在
- 範囲の末端が抜けていないか
- 非表示の行の扱い
- エラーの意味をAIに説明させる

## 8. コピーと貼り付けに注意する

- 行を追加したときに範囲が広がるか
- 数式をコピーしたときに参照がずれないか
- シートをまたぐ参照
- 固定したいセルは絶対参照にする

## 9. 機密情報を確認する

- 顧客名や金額をそのままAIに入れない
- ダミーデータに置き換える
- 学習に使われない設定か確認する
- 詳しくは[AIチャットを安全に使うチェックリスト](/sns-affiliate-loop/2026/12/13/ai-chat-work-safety-checklist/)と[データの匿名化](/sns-affiliate-loop/2026/12/13/ai-data-anonymization-checklist/)

（[OpenAI Enterprise Privacy](https://openai.com/enterprise-privacy/)）

## 10. 保存と記録

- 数式の目的をコメントやメモに残す
- 元データと結果を分けて保存する
- 変更履歴を残す
- 表計算の基本は[表計算の基本チェックリスト](/sns-affiliate-loop/2026/12/12/spreadsheet-basics-checklist/)も参考にする

（[OpenAI Terms of Use](https://openai.com/policies/terms-of-use/)）

## まとめ

- 元データの形式を整える
- ソフト名と範囲をAIに伝える
- 数式の意味を確認し、小さな範囲で試す
- 手計算や別の方法で検算する
- 個人情報は置き換える

## 参考資料

- OpenAI「Terms of Use」: [ページ](https://openai.com/policies/terms-of-use/) (確認日: 2026-12-13)
- OpenAI「Enterprise Privacy」: [ページ](https://openai.com/enterprise-privacy/) (確認日: 2026-12-13)
