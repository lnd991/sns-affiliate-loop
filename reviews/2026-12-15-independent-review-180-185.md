# 独立レビュー記録 — 2026-12-15 日本語記事6本（iteration 180–185）

独立レビュー担当（記事を書いた生成担当とは別セッション）が、`LOOP.md`、`prompts/03-review.md`、`docs/_data/editorial.yml` に従って判定した結果。

- 確認日: 2026-12-15
- 対象: `docs/_posts/2026-12-15-iteration-180-ai-image-composition.md` 〜 `2026-12-15-iteration-185-ai-good-bad-tasks.md`
- 静的チェック: `node scripts/check-posts.js` → 5,302本を検査し、全チェックPASS（front matter・画像実在・内部リンク・参考資料のURLと確認日）。

## 判定一覧

| 記事 | 判定 |
| --- | --- |
| 2026-12-15-iteration-180-ai-image-composition.md | PASS |
| 2026-12-15-iteration-181-ai-not-delegate.md | PASS |
| 2026-12-15-iteration-182-ai-price-review.md | PASS |
| 2026-12-15-iteration-183-ai-share-context.md | PASS |
| 2026-12-15-iteration-184-ai-check-table-numbers.md | PASS |
| 2026-12-15-iteration-185-ai-good-bad-tasks.md | PASS |

---

## 180. AI画像生成で構図を指定するコツ

**判定: PASS**

- front matter: `layout: post`、title/description/category: ai/date/image あり。`translation_key: iteration-180-ai-image-composition` はファイル名（日付を除く部分）と一致。`image: /assets/img/post-51036.svg` は実在（2,346バイト）。
- 出典（4/4 を実際に開いて確認）:
  - https://developers.openai.com/api/docs/guides/image-prompting … 構図・被写体・制約の記述順、「場面・被写体・詳細・制約」の見出し分け、カメラ仕様は「見え方の手がかり」で物理シミュレーションの保証ではないこと、一度に一つの変更・残す詳細の再掲、人物のポーズ指定の例を確認。
  - https://cloud.google.com/vertex-ai/generative-ai/docs/image/img-gen-prompt-guide … アスペクト比5種（1:1 既定、4:3、3:4、16:9、9:16）、カメラの近さ・位置・レンズ・照明の項目、ネガティブプロンプトは「wall, frame」のように素直に書き "no/don't" を避ける説明を確認。
  - https://docs.midjourney.com/hc/en-us/articles/32859204029709-Parameters … `--ar` / `--aspect` パラメーターを確認。
  - https://platform.openai.com/docs/guides/image-generation … `size` の 1024x1024・1536x1024・1024x1536、カスタムサイズは16の倍数・比率1:3〜3:1、および「Limitations」に文字の配置と可読性・レイアウトに敏感な構図での要素配置の難しさを確認。
- 捏造なし: 価格・在庫・ランキング・保証・体験談・統計値の記述なし。
- 内部リンク3本はすべて実在記事（ai-prompt-basics-checklist、ai-image-generation-work-checklist、ai-image-generation-safety-checklist）を指す。
- 構成: 導入 → 6見出し（表1つ）→ まとめ → 参考資料。日本語として破綻なし。
- アフィリエイトリンク・PR表記なし。
- 参考: 本文の「モデルの限界」の記述は、厳密にはプロンプトガイドではなく画像生成ガイドの「Limitations」に対応する。両方を参考資料に挙げているので誤りではないが、「OpenAIの画像生成ガイド」と区別するとより正確。文字数は約2,365字（下記「文字数」）で、ドラフト指針の上限1,800字を超える。内容に無駄な反復はないため「内容に必要な場合だけ長くする」の範囲と判断したが、次回は圧縮の余地を検討。

## 181. AIに任せてはいけない仕事の判断

**判定: PASS**

- front matter: `translation_key: iteration-181-ai-not-delegate` はファイル名と一致。`image: /assets/img/post-51037.svg` は実在（2,347バイト）。category: ai。
- 出典（4/4 を確認）:
  - https://www.ppc.go.jp/news/careful_information/230602_AI_utilize_alert … 生成AIサービスの利用に関する注意喚起と、OpenAIへの注意喚起の掲載を確認。
  - https://www.bunka.go.jp/seisaku/chosakuken/aiandcopyright.html … 「AIと著作権に関する考え方について」とチェックリスト＆ガイダンスの公開を確認。
  - https://www.meti.go.jp/shingikai/mono_info_service/ai_shakai_jisso/index.html … AI事業者ガイドライン検討会のページを確認。
  - https://www.ipa.go.jp/disc/committee/expert-group-on-aigfb.html … 「経済産業省及び総務省」が統一したAI事業者ガイドラインを公表し、開発者・提供者・利用者など立場別の指針であることを確認。
- 捏造なし: 価格・在庫・ランキング・保証・体験談・統計値なし。AIに任せてはいけない作業の例は一般的な注意であり、断定を装った出典の誇張はない。
- 内部リンク3本はすべて実在（ai-chat-work-safety-checklist、ai-agent-delegation-checklist、ai-fact-checking-checklist）。
- 構成: 導入 → 5見出し（確認表1つ）→ まとめ → 参考資料。破綻なし。
- アフィリエイト・PR表記なし。
- 参考: 185とテーマが重複（「任せる仕事／任せない仕事の分け方」）。個別には成立しているが、次回は統合や相互リンクによる差別化を検討。

## 182. AIツールの料金改定が届いたときの見直し手順

**判定: PASS**

- front matter: `translation_key: iteration-182-ai-price-review` はファイル名と一致。`image: /assets/img/post-51038.svg` は実在（2,347バイト）。category: ai。
- 出典（4/4 を確認）:
  - https://help.openai.com/en/articles/7232927-how-can-i-cancel-my-subscription … 購入したプラットフォームでの解約、アプリ削除では解約されないこと、次回請求日の24時間前までの解約、解約後も支払済み期間は利用できることを確認。
  - https://support.apple.com/ja-jp/118428 … キャンセルボタンがない・期限切れ表示は解約済みのことがある、トライアル終了24時間前までの解約、家族アカウント分は本人に依頼することを確認。
  - https://support.google.com/googleplay/answer/7018481?hl=ja … 定期購入は無期限で各請求期間の開始時に請求、アンインストールでは解約されないこと、支払済み期間は利用できることを確認。
  - https://www.caa.go.jp/policies/policy/consumer_transaction/specified_commercial_transactions/ … 特定商取引法のページを確認。
- 捏造なし: 個別サービスの価格や値上げ率は書かず、条件がサービスごとに異なる点は「未確認」と明記している。
- 内部リンク3本はすべて実在（ai-tool-cost-management-checklist、subscription-audit、ai-tool-migration-checklist）。
- 構成: 導入 → 5見出し（表1つ）→ まとめ → 参考資料。破綻なし。
- アフィリエイト・PR表記なし。
- 参考: 文字数は約2,099字でガイドラインよりやや長いが、本文は具体的な確認手順で、重複や水増しはない。

## 183. AIに前提を共有する頼み方

**判定: PASS**

- front matter: `translation_key: iteration-183-ai-share-context` はファイル名と一致。`image: /assets/img/post-51039.svg` は実在（2,347バイト）。category: ai。
- 出典（3/3 を確認）:
  - https://platform.openai.com/docs/guides/prompt-engineering … 役割・指示・例・文脈の構成、Markdown/XMLタグによる境界、文脈を後ろに置く説明を確認。
  - https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices … 明確で具体的な指示、XMLタグ、長い文書を先に・質問を後ろに、引用による根拠づけ、禁止より「どうしてほしいか」を書く方針を確認。
  - https://ai.google.dev/gemini-api/docs/prompting-strategies … モデルが知っている前提を置かず必要な情報を渡すこと、XML風タグかMarkdownの統一、大量の文脈を先に・指示を最後に・「上の情報をもとに」のつなぎを確認。
- 捏造なし: 価格・在庫・ランキング・保証・体験談・統計値なし。
- 内部リンク3本はすべて実在（ai-prompt-basics-checklist、ai-chat-work-safety-checklist、ai-prompt-library-checklist）。
- 構成: 導入 → 5見出し（表1つ）→ まとめ → 参考資料。破綻なし。
- アフィリエイト・PR表記なし。
- 参考: 文字数は約1,985字。具体的なプロンプト例があり、内容に対して過剰な水増しはない。

## 184. AIが作った表の数値を検算する手順

**判定: PASS**

- front matter: `translation_key: iteration-184-ai-check-table-numbers` はファイル名と一致。`image: /assets/img/post-51040.svg` は実在（2,346バイト）。category: ai。
- 出典（3/3 を確認）:
  - https://www.nist.gov/itl/ai-risk-management-framework … AI Risk Management Framework のページを確認（記事の背景となるAIリスク管理の資料）。
  - https://www.meti.go.jp/shingikai/mono_info_service/ai_shakai_jisso/index.html … AI事業者ガイドライン検討会のページを確認。
  - https://support.microsoft.com/en-us/office/sum-function-043e1c7d-7726-4e80-8f32-07b23e057f89 … SUM関数の書式・範囲指定・テキストを無視する挙動を確認。
- 捏造なし: 価格・在庫・ランキング・保証・体験談・統計値なし。SUM/COUNTA の使い方は一般知識の範囲で、特定サービスの仕様を断定していない。
- 内部リンク3本はすべて実在（spreadsheet-basics-checklist、ai-spreadsheet-formula-checklist、ai-data-analysis-checklist）。
- 構成: 導入 → 5見出し（表1つ）→ まとめ → 参考資料。破綻なし。
- アフィリエイト・PR表記なし。
- 参考: NIST と経産省の資料は本文から直接引用されておらず、検算手順の直接の根拠はMicrosoftのSUM関数のページ。背景資料として許容したが、記事の主張に近い出典（表計算の集計・データ検証の解説など）に置き換えるとより強い。

## 185. AIに任せる仕事と任せない仕事の分け方

**判定: PASS**

- front matter: `translation_key: iteration-185-ai-good-bad-tasks` はファイル名と一致。`image: /assets/img/post-51041.svg` は実在（2,346バイト）。category: ai。
- 出典（3/3 を確認）:
  - https://www.ppc.go.jp/news/careful_information/230602_AI_utilize_alert … 生成AI利用の注意喚起を確認。
  - https://www.bunka.go.jp/seisaku/chosakuken/aiandcopyright.html … AIと著作権の考え方とチェックリストを確認。
  - https://www.meti.go.jp/shingikai/mono_info_service/ai_shakai_jisso/index.html … AI事業者ガイドラインのページを確認。
- 捏造なし: 価格・在庫・ランキング・保証・体験談・統計値なし。
- 内部リンク3本はすべて実在（ai-work-automation-checklist、ai-local-ai-privacy-checklist、ai-agent-delegation-checklist）。
- 構成: 導入 → 5見出し（リストで整理）→ まとめ → 参考資料。破綻なし。
- アフィリエイト・PR表記なし。
- 参考: 181とテーマが重複。内容は独立して成立しているが、両記事の違い（181は判断基準、185は作業の分類）を冒頭で明示すると読者が使い分けやすい。

## 共通の確認結果

- front matter: 6本すべてに layout/title/description/category/date/image/translation_key があり、translation_key はファイル名の日付以降と一致。category は `editorial.yml` の `ai`。
- 画像: post-51036.svg〜post-51041.svg はすべて `docs/assets/img` に実在し、空ファイルではない。
- タイトル重複: `docs/_posts` 全体を検索し、6本のタイトルはいずれも1回ずつ（他記事と同一タイトルなし）。
- 内部リンク: 全18本の `/sns-affiliate-loop/...` は既存記事に解決（`scripts/check-posts.js` でもPASS）。
- アフィリエイト: 広告リンク・PR表記は6本ともなし（`/sns-affiliate-loop/` はサイト内パスのみ）。
- 事実の捏造: 価格・在庫・ランキング・保証・未確認の体験談・統計値の記述は6本ともなし。182は個別条件を「未確認」と明記している。
- 除外事項（`editorial.yml`）: 実際に確認していない使用体験・商品評価、根拠のない仕様・価格・在庫・ランキング・保証は含まれない。

## 文字数

本文（front matter・`<figure>` ブロック・URLを除き、空白を除いて数えた文字）:

| 記事 | 全体 | うち日本語（CJK）文字 | 目安1,000〜1,800字に対して |
| --- | --- | --- | --- |
| 180 | 約2,365 | 約1,594 | 上回る（内容量は多いが反復なし） |
| 181 | 約1,783 | 約1,316 | 範囲内 |
| 182 | 約2,099 | 約1,437 | やや上回る |
| 183 | 約1,985 | 約1,379 | やや上回る |
| 184 | 約1,726 | 約1,233 | 範囲内 |
| 185 | 約1,676 | 約1,255 | 範囲内 |

`prompts/02-draft.md` は「おおむね1,000〜1,800字とし、内容に必要な場合だけ長くする」としており、180・182・183は長めだが、具体的な手順・表・判断例が中心で、同じ内容の繰り返しによる水増しは見られないため、文字数だけを理由にFAILとはしない。180は次回圧縮の余地がある。

## 結果

- PASS: 6本
- FAIL: 0本
