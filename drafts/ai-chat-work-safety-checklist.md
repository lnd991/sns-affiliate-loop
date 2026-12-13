# 在宅ワークでAIチャットを安全に使うチェックリスト

- 要約: 在宅ワークでAIチャットを使うときに、入力してよい情報、データの学習利用と保持期間、設定の確認、出力の見直しを整理します。
- カテゴリ: ai

## Article

AIチャットは、文章の下書きや要約、調べ物に便利です。一方で、入力した内容がサービス側に保存・利用される可能性があります。在宅ワークでは、勤務先や取引先の情報を扱う機会も多いため、使う前にデータの扱いを確認してください。

## 1. 契約しているプランを確認する

- 個人向けプラン（無料・有料）と、法人向けプラン・APIでは、データの扱いの初期設定が異なる
- OpenAIの公式説明では、個人向けサービス（Free・Plus・Pro）は入力内容をモデルの学習に使う場合があり、設定からオプトアウトできる
- ChatGPT Business・Enterprise・EduやAPIは、既定では入力と出力をモデルの学習に使わない
- 自分がどのプランを使っているか、勤務先の契約か個人契約かを確認する

（[OpenAI Enterprise Privacy](https://openai.com/enterprise-privacy/)、[OpenAI ヘルプ「How your data is used to improve model performance」](https://help.openai.com/en/articles/5722486-how-your-data-is-used-to-improve-model-performance)）

## 2. 学習に使われない設定になっているか確認する

- 個人向けChatGPTでは「Settings > Data controls」の「Improve the model for everyone」をオフにする
- またはプライバシーポータルの「Do not train on my content」を選ぶ（どちらか一方でよい）
- 法人向けプランでは、管理者が保持期間を設定できる
- 設定を変えたら、スクリーンショットなどで記録を残す

## 3. 保持期間を確認する

- APIの入力と出力は、原則として30日後に削除される（法令上の保存義務がある場合を除く）
- 対象となる用途では、ゼロデータ保持（ZDR）を申請できる
- Enterpriseなどでは、管理者が保持期間を制御できる
- 削除した会話も、システムから完全に消えるまで最大30日かかることがある

（[OpenAI Enterprise Privacy](https://openai.com/enterprise-privacy/)）

## 4. 入力してはいけない情報

- 顧客の氏名・住所・連絡先・マイナンバー
- クレジットカード番号、銀行口座、パスワード、APIキー
- 未公開の契約書、源泉徴収票、健康情報
- 第三者が作成した文章の全文（権利の確認がないもの）
- 個人情報を扱うときは、[顧客データの扱い](/sns-affiliate-loop/2026/12/12/private-customer-data-handling-checklist/)も参考にする

## 5. 入力前に整える

- 固有名詞を「A社」「担当者X」などに置き換える
- 必要な部分だけを貼り、長い資料は要約してから使う
- 数値や日付は、後で原本と照合できるようにする
- どうしても必要な場合は、学習に使わない契約のツールを使う

## 6. 出力をそのまま使わない

- 事実の誤り（もっともらしいが根拠のない記述）がないか確認する
- 金額・法制度・医療・安全に関わる記述は、公式情報で裏取りする
- 既存の文章や画像に似ていないか確認する
- 引用元のない文章を、自分の成果物として提出しない

## 7. 業務ルールと記録

- 勤務先・取引先のAI利用ルールを確認する
- どのツールを、何の目的で使ったか記録する
- 生成物を納品する場合は、クライアントにAI利用の可否を確認する
- 契約プランと料金は、[サブスクリプションの棚卸し](/sns-affiliate-loop/2026/12/12/subscription-audit/)で定期的に見直す

## 8. 事故が起きたとき

- 誤って機密情報を入力した場合は、すぐに会話を削除する
- 管理者・勤務先に報告し、[セキュリティ事故の初動対応](/sns-affiliate-loop/2026/12/12/security-incident-first-response-checklist/)に沿って対応する
- 必要に応じて、パスワードやAPIキーを変更する
- 端末に保存されたログは、[ファイルの暗号化](/sns-affiliate-loop/2026/12/12/file-encryption-checklist/)も参考に管理する

## まとめ

- 個人向けと法人向け・APIでは、データの既定の扱いが違う
- 学習オプトアウトと保持期間の設定を確認する
- 顧客情報・秘密情報・認証情報は入力しない
- 出力は事実と権利を確認してから使う
- 不明な点は勤務先と各サービスの公式情報で確認する

## 参考資料

- OpenAI「Enterprise Privacy」: [ページ](https://openai.com/enterprise-privacy/) (確認日: 2026-12-13)
- OpenAI ヘルプ「How your data is used to improve model performance」: [ページ](https://help.openai.com/en/articles/5722486-how-your-data-is-used-to-improve-model-performance) (確認日: 2026-12-13)

## Review

- 判定: **PASS**
- 理由: 目的・テーマ・読者・扱う範囲が editorial.yml（在宅ワークの AI ツール活用）と一致し、カテゴリ ai も同ファイルに設定済み。内部リンク4件はすべて docs/_posts に対応する記事が実在し、baseurl（/sns-affiliate-loop）と各リンクのパスも一致する。参考資料の2 URL は実際に開け、内容とラベルが一致することを確認した。個人向けと法人向け・API の学習利用の既定差、オプトアウト設定名（Improve the model for everyone／Do not train on my content）、API の最大30日保持と ZDR、削除後の30日以内の消去、法人プランの保持期間設定は、OpenAI ヘルプと Enterprise Privacy ページの FAQ に沿っており、誇張は見られない。既存の AI 記事（AI記事作成ツールの確認手順）やプライバシー・セキュリティ系記事とは主題が重複せず、広告・個人情報・危険な助言もない。
- 修正案: なし
