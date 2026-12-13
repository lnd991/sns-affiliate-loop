# AIで請求書の下書きを作るときの確認チェックリスト

- 要約: AIに請求書の下書きを作らせるときに、渡してよい情報、AIに任せる範囲、金額の検算、税と登録番号の確認先、宛先と振込先、送付前の確認、入金記録、保存を整理します。
- カテゴリ: ai

## Article

請求書の発行手続きや税の計算は、既存の記事と公式情報で確認してください。この記事は、AIに下書きを作らせるときの情報管理と検算に絞ります。

## 1. 渡してよい情報を決める

- 顧客名・住所・口座番号・登録番号はそのままAIに渡さない
- 社名は「A社」、金額はダミーの値に置き換える
- 学習に使われない設定か確認する
- 詳しくは[AIチャットを安全に使うチェックリスト](/sns-affiliate-loop/2026/12/13/ai-chat-work-safety-checklist/)と[データの匿名化](/sns-affiliate-loop/2026/12/13/ai-data-anonymization-checklist/)
- 個人情報の扱いは[個人情報保護委員会](https://www.ppc.go.jp/personalinfo/)の情報も確認する

## 2. AIに任せる範囲を決める

- 明細の文章を整える
- テンプレートの項目構成
- 抜けている項目の指摘
- 計算式の説明
- 金額・税・宛先・振込先の最終決定は人が行う

## 3. 請求書の必須項目を確認する

- 適格請求書発行事業者の登録番号（インボイス制度）
- 税率ごとの区分と金額
- 電子交付・保存の要件（電子帳簿保存法）
- これらの要件は[請求書の発行](/sns-affiliate-loop/2026/12/12/invoice-issuance-checklist/)と[消費税の端数処理](/sns-affiliate-loop/2026/12/13/invoice-rounding-tax-checklist/)の記事、国税庁などの公式情報で確認する

## 4. 金額を検算する

- 単価 × 数量
- 小計
- 割引
- 消費税
- 合計
- 表計算で別に計算し、AIの結果と比べる
- AIの出力は正確とは限らないため、必ず人が確認する（[OpenAI Terms of Use](https://openai.com/policies/terms-of-use/)）
- 源泉徴収がある場合は[源泉徴収の確認](/sns-affiliate-loop/2026/12/12/freelance-withholding-tax/)

## 5. 税の扱いを確認する

- 消費税の税率と端数処理
- 源泉徴収の有無
- 課税事業者か免税事業者か
- 判断は税理士・税務署に確認する

## 6. 宛先と振込先を確認する

- 顧客名と担当者
- 口座番号と名義
- 契約書の情報と一致するか

## 7. 送付前に確認する

- 請求書の番号
- 発行日
- 支払期限
- 見積書・納品物との対応
- PDF などの形式とファイル名
- 送付先と送付日時を記録する

## 8. 入金を記録する

- 入金日
- 入金額
- 振込手数料・源泉徴収による差
- 未入金の一覧と催促

## 9. 保存する

- 請求書の写し
- 入金の記録
- 契約書や納品物
- 保存期間を確認する
- ファイルは[暗号化](/sns-affiliate-loop/2026/12/12/file-encryption-checklist/)して管理する

## 10. テンプレートを見直す

- 項目の更新
- 年度ごとの集計
- 確定申告のスケジュール（[フリーランスの年間税務スケジュール](/sns-affiliate-loop/2026/12/12/freelance-annual-tax-schedule/)）
- 経費の整理は[AIで家計・経費を整理するチェックリスト](/sns-affiliate-loop/2026/12/13/ai-household-budget-checklist/)

## まとめ

- AIには個人情報・口座・登録番号を渡さない
- AIは明細の文章と項目の抜け確認に使う
- 金額と税は表計算で検算する
- 登録番号・電子保存・税の判断は公式情報と専門家に確認する
- 送付・入金・保存の記録を残す

## 参考資料

- 個人情報保護委員会「個人情報保護」: [ページ](https://www.ppc.go.jp/personalinfo/) (確認日: 2026-12-13)
- OpenAI「Terms of Use」: [ページ](https://openai.com/policies/terms-of-use/) (確認日: 2026-12-13)

## Review

- 判定: **PASS**
- 理由: タイトル・要約・見出し・本文が一致し、AIに渡してよい情報（第1章）、任せる範囲（第2章）、検算（第4章）というAI利用に固有の手順に絞られている。内部リンク8件はすべて docs/_posts に実在し、slug と日付も一致（invoice-issuance は 2026-12-12、invoice-rounding-tax・ai-chat-work-safety・ai-data-anonymization・ai-household-budget は 2026-12-13、freelance-withholding-tax・file-encryption・freelance-annual-tax-schedule は 2026-12-12）。baseurl は docs/_config.yml の /sns-affiliate-loop と一致する。参考資料の2 URL は webfetch で開き、PPC ページは個人情報保護の解説、OpenAI Terms of Use は出力の不正確さと人による確認を述べており、ラベルと本文の記述に対応する。具体的な税率・金額の断定はなく、税務・登録番号・電子保存の判断は公式情報と専門家に委ねており、危険な助言はない。カテゴリ ai は editorial.yml に設定済みで、invoice-issuance・invoice-rounding-tax（請求書の一般論）や ai-side-business・ai-household-budget（AI活用の別局面）とは観点が異なり重複しない。文字化け・誤字もない。
- 修正案: なし
