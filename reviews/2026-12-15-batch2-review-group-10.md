# Group 10 独立レビュー（20本）

- 実施日: 2026-12-15
- 対象: `REVIEW_GROUPS.md` の Group 10（AI活用カテゴリ 20本）
- 照合先の設定: `docs/_data/editorial.yml`（AIツールの選び方と在宅ワークでの使い方、カテゴリ `ai`）
- 方法: 各記事の front matter・画像・内部リンク・文字数を機械確認し、`## 参考資料` の全URLを実際に取得して、本文の主要な記述と原文を突き合わせた。

## 全体集計

- 結果: **20本中 17本 PASS / 3本 FAIL**
- 全記事共通で問題なし:
  - front matter 7項目（layout / title / description / category / translation_key / date / image）が揃っている。`translation_key` は日付を除いたslugで、既存記事の慣例と一致。
  - `image:` の実ファイルが `docs/assets/img` に存在（post-52181〜52200.svg）。
  - 内部リンク `/sns-affiliate-loop/...` のリンク先記事がすべて `docs/_posts` に存在。
  - 本文CJK文字数がすべて1,000〜1,800字の範囲内。
  - タイトルの重複なし。
  - 広告リンク・アフィリエイトリンク・PR表記が必要な記述なし。

| 記事 | 判定 | CJK字数 |
|---|---|---|
| ai-chat-when-to-use | PASS | 1676 |
| ai-image-when-to-use | **FAIL** | 1625 |
| ai-minutes-when-to-use | PASS | 1606 |
| ai-translation-when-to-use | PASS | 1713 |
| ai-coding-when-to-use | PASS | 1509 |
| ai-chat-data-prep | PASS | 1366 |
| ai-image-data-prep | **FAIL** | 1796 |
| ai-minutes-data-prep | PASS | 1623 |
| ai-translation-data-prep | PASS | 1782 |
| ai-coding-data-prep | PASS | 1487 |
| ai-chat-free-tier | PASS | 1429 |
| ai-image-free-tier | PASS | 1544 |
| ai-minutes-free-tier | PASS | 1535 |
| ai-translation-free-tier | PASS | 1487 |
| ai-coding-free-tier | PASS | 1558 |
| ai-chat-find-errors | PASS | 1242 |
| ai-image-find-errors | PASS | 1304 |
| ai-minutes-find-errors | **FAIL** | 1474 |
| ai-translation-find-errors | PASS | 1583 |
| ai-coding-find-errors | PASS | 1596 |

---

## 2026-12-15-ai-chat-when-to-use.md

- 判定: **PASS**
- 根拠: OpenAI「Prompt engineering」はメッセージロールによる指示、few-shotの例、コンテキストウィンドウ、評価スイートを作りながら反復する進め方を扱っており、本文の要約と一致。Anthropic「Prompt engineering overview」も成功条件を先に定義することを明記。個人情報保護委員会・文化庁のURLも開けることを確認。
- 修正案: なし

## 2026-12-15-ai-image-when-to-use.md

- 判定: **FAIL**
- 問題点: 参考資料の OpenAI「Image prompting」の記述と合わない。記事は「スライドの数値は生成後に一つずつ確かめるよう注意しています」と書くが、同ガイドの実際の記述は「スライド・図表では、数値とラベルをプロンプトに直接含める」であり、生成後の数値検証を求めていない。図解について「ラベルと事実関係を検証する」点は原文どおりで問題ない。
- 修正案: 次のように原文に沿って書き分ける。
  - 「OpenAIのガイドも、図解では見た目だけでなくラベルと事実関係を検証するよう求め、スライドや図表では数値とラベルをプロンプトに明記するよう勧めています。生成後は、数値とラベルを人が照合してください。」
  - または、数値の一件ずつの確認を裏付ける一次資料を探して引用する。
- 再レビュー（2026-12-15 修正後）: **PASS**
  - 再確認: 「スライドや図表では数値とラベルをプロンプトに明記する」は OpenAI「Image prompting」の原文どおり。生成後の照合は著者の推奨として書かれ、出典への誤った帰属は解消した。CJK 1651字で範囲内。

## 2026-12-15-ai-minutes-when-to-use.md

- 判定: **PASS**
- 根拠: Google Meet ヘルプで「参加者の明示的な同意を求める設定は既定でオフ、管理者が有効化」を確認。OpenAI「Enterprise privacy」で既定では学習に使わないこと・保持期間を選べることを確認。Notta公式サイト、個人情報保護委員会トップも開ける。
- 修正案: なし

## 2026-12-15-ai-translation-when-to-use.md

- 判定: **PASS**
- 根拠: Google Translate Help（文書・ウェブサイト翻訳）、Azure Translator（文書翻訳・Custom Translator）、DeepLプライバシーポリシー（無料版は一定期間学習・改善に利用、個人データを含む翻訳はPro限定）、文化庁「AIと著作権について」の内容が本文と一致。
- 修正案: なし

## 2026-12-15-ai-coding-when-to-use.md

- 判定: **PASS**
- 根拠: GitHub Copilotのベストプラクティスで「Copilotは専門性の代わりにはならない」を確認。AIツール選択ページ（インライン補完・チャット・エージェント）、Claude Codeベストプラクティス（コードを読んでも分からない情報を伝える、合否確認を与える）、Codex Prompting（Goal / Context / Output / Boundaries）も一致。
- 修正案: なし

## 2026-12-15-ai-chat-data-prep.md

- 判定: **PASS**
- 根拠: 個人情報保護委員会の注意喚起、Anthropic（XMLタグで指示・文脈・入力を囲む）、Gemini「Prompt design strategies」（XML風タグかMarkdown見出しのどちらかに統一）が本文と一致。
- 修正案: なし

## 2026-12-15-ai-image-data-prep.md

- 判定: **FAIL**
- 問題点: 参考資料の範囲では確認できない技術的断定が複数ある。
  1. 「Imagenではseedを指定すると同じ出力を再現できますが、透かしが有効なときはseedを使えない」: Imagenプロンプトガイドにseedパラメータや透かしとの排他条件の記載を確認できない（本文中に「seed」はロゴ例の文字列としてのみ出現）。
  2. 「編集する画像とマスクは同じ形式・同じサイズにする必要があります」: OpenAI画像生成ガイドではGPT Imageのマスクはプロンプトベースと説明されており、同形式・同サイズの要件は確認できない。
  3. 「OpenAIのガイドは、移行や比較の前に、代表的なプロンプト、参照画像、出力を基準として保存することを勧めています」: 該当する推奨を確認できない。
- 参考: それ以外の主要記述（1024x1024 / 1536x1024 / 1024x1536、辺は16の倍数、比率1:3〜3:1、注釈は16,777,216画素・50MB、Imagenの5比率、参照画像の役割指定、権利・記録の節）は原文と一致し、全体の骨格は妥当。
- 修正案:
  - 各断定を該当URLの原文で再確認し、原文どおりに言い換える。確認できなければ削除する。
  - seedの再現性・透かしの制約は、確認できるまで「設定できる場合があるので公式ページを確認する」など断定を弱める。
  - マスクの条件は、実際に対応するモデル・エンドポイントの仕様を引用する。
  - 生成記録の保存は「比較のため記録を残すとよい」という自分の運用提案として書く。
- 再レビュー（2026-12-15 修正後）: **FAIL**
  - 再確認: 指摘した3点（マスクの形式・サイズ、seed と透かし、基準出力の保存）は、仕様確認への弱め方と運用提案への言い換えで解消し、参考資料との矛盾はなくなった。
  - 新たな問題: 本文CJK文字数が1,839字（インラインSVGを除いても1,777字）で、上限1,800字を超える。
  - 修正案: 40字程度を削る（例: 「生成の記録を残す」の最後の文を短くする、「形式とサイズをそろえる」の重複した説明を削る、SVG内のラベルを短くする）。

## 2026-12-15-ai-minutes-data-prep.md

- 判定: **PASS**
- 根拠: Google Meet（文字起こしは発話のみでチャットは含まない、主催者のDriveに保存、一時停止不可、開始ごとに別ファイル、長い会議ほど処理に時間、録画は8時間上限）、OpenAI「Enterprise privacy」、個人情報保護委員会「個人情報保護法等」のページが本文と一致。
- 修正案: なし

## 2026-12-15-ai-translation-data-prep.md

- 判定: **PASS**
- 根拠: Cloud Translation用語集（1語または通常5語未満、TSV/CSV/TMX、既定は大文字小文字を区別）、DeepL用語集（TSV/CSVと上限）、Azure文書翻訳の用語集対応（CSV/XLIFF/TSV）を確認。個人情報保護委員会の注意喚起も一致。
- 修正案: なし

## 2026-12-15-ai-coding-data-prep.md

- 判定: **PASS**
- 根拠: GitHub Docsで「関連するファイルを開き、無関係なファイルを閉じる」を確認。OWASP Top 10 for LLM 2025のLLM01（プロンプトインジェクション）・LLM02（機密情報の漏えい）も番号どおり。Claude Codeベストプラクティス、OpenAI・Geminiの区切り方も一致。
- 修正案: なし

## 2026-12-15-ai-chat-free-tier.md

- 判定: **PASS**
- 根拠: ChatGPT料金ページ（無料はGPT-6のテキスト無制限、アップロード・画像・音声・詳細リサーチ・メモリ・Codexは限定、学習オプトアウトあり）、Anthropic料金（無料は5時間ごと・週次の制限、Web検索・メモリ・Artifacts・Sonnet/Haiku）、Gemini定期購入（15GB、計算量ベースで5時間ごとにリセット・週上限、有料は2倍/4倍）を確認。
- 修正案: なし（軽微な留意: Codexは「デスクトップで限定」とあるので、必要なら「デスクトップのCodex」と補足するとより正確）

## 2026-12-15-ai-image-free-tier.md

- 判定: **PASS**
- 根拠: ChatGPT料金（Limited image creation、上位は More image creation / More complex and accurate / Faster）、Gemini画像生成ページ（無料でも生成・編集、SynthID透かし、18歳以上・状況によりサブスクが必要）、Gemini定期購入（2倍/4倍、5時間リセット）を確認。
- 修正案: なし

## 2026-12-15-ai-minutes-free-tier.md

- 判定: **PASS**
- 根拠: Notta料金（120分/月、1回3分、50ファイル/月、AI要約10回/月、カード不要、1アカウント、3日トライアル後は年間プランへ自動更新）、Otter料金（300分/月、1回30分、生涯3ファイル取り込み、履歴25件、ワークスペース5人）、Zoom AIページ（要約・質問は主催会議3回/月、AIメモ3回/月、会議40分、100人）、Google Meet録画（対象の有料エディション・2TB以上のGoogle One、録画8時間）を確認。
- 修正案: なし

## 2026-12-15-ai-translation-free-tier.md

- 判定: **PASS**
- 根拠: DeepL Pro比較（無料版は5万文字/月、ファイル1回/月・5MB、用語集1・言語ペア5項目、保存訳1）、Cloud Translation料金（月50万文字まで無料＝月10ドル枠、Basic/Advanced合算・繰り越しなし・整形済み文書は対象外、コードポイント数えで未翻訳・空白も対象）、Azure Translator料金（F0は月200万文字）とService limits（F0は時間200万・1リクエスト5万文字）を確認。
- 修正案: なし

## 2026-12-15-ai-coding-free-tier.md

- 判定: **PASS**
- 根拠: GitHub Copilotプラン（Freeは月2,000補完、自動モデル選択のみ、AIクレジット枠、Proは月10ドル）、Codex料金（Free $0、GPT-6 Luna・標準速度・展開状況による、無料プランは画像生成を含まない）、Anthropic料金（無料は5時間・週次制限、Proは月20ドル／年払い17ドル相当）、Gemini Code Assist割当（コード生成・補完6,000/日、チャット等960、Standardの1日上限1,500）を確認。
- 留意（PASS）: 1,500は「Standardエディションの1ユーザー1日あたり上限」で、エージェントモード/Gemini CLI固有の値ではない。両者は日次上限を共有するため、「エージェントモードとGemini CLIのリクエストは合算され、Standardの1日上限1,500に含まれる」と書くとより正確。
- 修正案: 上記の表現調整のみ。

## 2026-12-15-ai-chat-find-errors.md

- 判定: **PASS**
- 根拠: OpenAI利用規約（出力は唯一の情報源や専門的助言の代わりにせず、人が正確さを評価する）、NIST AI RMF（信頼性を高める枠組み）、経済産業省「AI事業者ガイドライン検討会」のページが開け、記述と一致。
- 修正案: なし

## 2026-12-15-ai-image-find-errors.md

- 判定: **PASS**
- 根拠: OpenAI画像生成ガイド（文字描画は改善したが正確な配置と鮮明さに課題）、Gemini API「Nano Banana image generation」（生成画像にSynthID）、Google DeepMind SynthID（目に見えない透かし）を確認。参考資料のタイトルと実ページ名も一致。
- 修正案: なし

## 2026-12-15-ai-minutes-find-errors.md

- 判定: **FAIL**
- 問題点: 「OpenAIのドキュメントも、話していない語が出力に現れないか確認するよう促しています」が、参考資料の OpenAI「Speech to text」に一致しない。同ページは prompt・keywords・languages で認識精度を上げられると説明するのみで、ヒント語による誤出力への注意は確認できない。WhisperのGitHub/arXivも同じ注意の根拠としては示せていない。
- 参考: 他の記述（Google Cloud Speech-to-Textのノイズ・エコー・圧縮・辞書外の固有名詞、MQM、各チェック項目）は妥当。
- 修正案:
  - 帰属を外し、「ヒント語を渡したら、話していない語が混ざっていないか必ず出力を確認する」という一般的手順として書く。
  - または、この注意を実際に述べている一次資料（例: Whisper論文の幻覚に関する記述や他社の公式ドキュメント）を探し、URLを差し替える。
- 再レビュー（2026-12-15 修正後）: **PASS**
  - 再確認: OpenAIへの帰属は外れ、「ヒント語を渡したときは話していない語が混ざっていないか確認する」という一般手順になっている。参考資料の記述と矛盾しない。CJK 1477字で範囲内。

## 2026-12-15-ai-translation-find-errors.md

- 判定: **PASS**
- 根拠: MQM Error Typology（7分類、AccuracyにAddition / Mistranslation / Omission）、Google Translateヘルプ（ヒントとアドバイス、誤解を招くおそれのある表現）、Azure Translatorドキュメント（文書翻訳、Custom Translator）を確認。
- 修正案: なし

## 2026-12-15-ai-coding-find-errors.md

- 判定: **PASS**
- 根拠: GitHub Copilotベストプラクティス（機能だけでなくセキュリティ・可読性・保守性も確認し、テストとツールで検証する）、OWASP LLM Top 10 2025（LLM03 Supply Chain、LLM05 Improper Output Handling、LLM06 Excessive Agencyの番号が一致）、Claude Code Security（承認前にコードとコマンドを確認するのは利用者の責任）を確認。
- 修正案: なし
