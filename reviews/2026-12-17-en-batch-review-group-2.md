# Group 2 英語版 独立レビュー結果（15本）

- レビュー日: 2026-12-17
- 対象: `R:\Temp\opencode\en_group_2.md` に列挙された15本の英語版（`docs/_posts/<原名>-en.md`）と日本語原文
- 判定: **15 PASS / 0 FAIL**
- 参照: `prompts/05-i18n-translation.md`（英語版の作成ルール）、`I18N.md`（記事の翻訳ルール）

## 共通チェック（全15本）

| 項目 | 結果 |
| --- | --- |
| front matter（title/description の英訳、category・date・image・translation_key が原文と一致） | 全15本で一致（機械照合） |
| `lang: en` / `permalink: /en/2026/12/15/<slug>/` | 全15本で正しい |
| affiliate 系・utm_campaign・sns_links の有無 | 全15本になし（原文の affiliate_link は引き継がれていない） |
| 見出し数（## / ###） | 全15本で原文と一致 |
| 表の行数 | 全15本で原文と一致 |
| 参考資料の見出し `## References`・全行 `(checked: 原文の確認日)` | 全15本で揃っている |
| URL（本文リンク・参考資料） | 全15本で原文と完全一致（差分なし） |
| 内部リンク | パケットどおり KEEP は指定URL、DROP はプレーンテキスト。日本語URLへのリンクなし |
| インラインSVGの構造（rect/text/path/marker 数、id、viewBox） | 全15本で原文と一致 |
| SVG内の aria-label・`<text>`、figcaption の英訳 | 全15本で英訳済み |
| 本文・SVG内の日本語の残存 | 全15本でなし |
| image の実ファイル（.svg） | 全15ファイルが存在 |

補足: 原文に `affiliate_link` がある15本では、導入文末尾に "This English edition does not carry the Japanese edition's affiliate link." が付き、原文のアフィリエイト開示文が省かれている。これは `prompts/05-i18n-translation.md` の定められた手順であり、原文にない主張の追加には当たらない。

## 記事ごとの判定

### docs/_posts/2026-12-15-ai-translation-review-check-en.md
- 判定: **PASS**
- 理由: front matter・図（id `arr52032`）・表・まとめが原文と対応。ai-article-writing-checklist は KEEP（/sns-affiliate-loop/en/2026/12/11/...）、ai-writing-revision-checklist は DROP でプレーンテキスト。参考資料のURL・確認日も一致。

### docs/_posts/2026-12-15-ai-translation-safety-check-en.md
- 判定: **PASS**
- 理由: 見出し7・表6行・図（id `arrow-ai-translation-safety-check`）が一致。when-to-use と review-check は KEEP、ai-chat-work-safety-checklist は DROP でプレーンテキスト。
- 軽微な留意点（PASSの支障にはしない）: 参考資料1行目が「Personal Information Protection Commission: [Page]」で、原文の資料名「生成AIサービスの利用に関する注意喚起等について」を英語で添えていない。URL・確認日は一致しており意味の欠落ではないが、資料名を併記すると追跡しやすい。

### docs/_posts/2026-12-15-ai-translation-verify-output-en.md
- 判定: **PASS**
- 理由: MQM の7次元、表4行、よくある落とし穴、まとめが原文と対応。review-checklist と review-check は KEEP、iteration-184-ai-check-table-numbers は DROP でプレーンテキスト。図の id `arr-ai-translation-verify-output` も保持。

### docs/_posts/2026-12-15-ai-translation-when-to-use-en.md
- 判定: **PASS**
- 理由: 3用途の説明、表3行、3分チェック5項目、まとめが一致。review-checklist と review-check は KEEP、ai-translation-work-checklist は DROP でプレーンテキスト。Azure Translator・DeepL・文化庁の記述も原文の範囲内。

### docs/_posts/2026-12-15-audio-output-device-switch-en.md
- 判定: **PASS**
- 理由: 既定デバイス・アプリ設定・接続タイミング・Bluetooth再接続の4節と症状表が一致。内部リンク3本（headset、microphone、web meeting audio）はすべて KEEP の指定URL。図の id `arr54006` を保持。

### docs/_posts/2026-12-15-audiobook-before-start-en.md
- 判定: **PASS**
- 理由: 目的・端末・料金・音量の4節、確認表5行、まとめが一致。reading-before-start・headphone-checklist・audiobook-learning-habit はすべて KEEP。WHO の記述、特定商取引法の外部リンク（caa.go.jp）、文化庁へのリンクも原文どおり。

### docs/_posts/2026-12-15-bluetooth-audio-delay-en.md
- 判定: **PASS**
- 理由: 場面比較・出力デバイス・再ペアリング・症状表が一致。speaker-hum-noise と web meeting audio は KEEP。Google Meet ヘルプの記述も原文どおり。図の id `arr54009` を保持。

### docs/_posts/2026-12-15-bookshelf-layout-en.md
- 判定: **PASS**
- 理由: 全6節、並べ替え表5行、まとめが一致。OSHA・NITE の記述は原文の範囲内。bookshelf-checklist・bookshelf-tip-prevention・iteration-087 はすべて KEEP。図（id `arrBookshelfLayout`）の座標・font-size も保持。

### docs/_posts/2026-12-15-bookshelf-load-limit-en.md
- 判定: **PASS**
- 理由: 耐荷重の探し方、総量と棚板1枚の区別（「各棚板50kg、総耐荷重200kg」）、重さの見積もり、偏り、兆候表4行、上限超過時の対処、まとめが原文と対応。bookshelf-checklist・storage-rack-load-limit・bookshelf-tip-prevention はすべて KEEP。数値・固有名詞（サンワサプライ、OSHA、NITE）も一致。

### docs/_posts/2026-12-15-bookshelf-long-life-en.md
- 判定: **PASS**
- 理由: 材質確認・乾拭き・湿気と直射日光・ネジ点検・季節点検の表4行、まとめが一致。bookshelf-checklist と bookshelf-tip-prevention は KEEP、storage-rack-long-life は DROP でプレーンテキスト。IKEA・NITE・サンワサプライの記述も原文どおり。

### docs/_posts/2026-12-15-bookshelf-tip-prevention-en.md
- 判定: **PASS**
- 理由: 設置場所・積み方・固定の要否・地震後の点検の4節、症状表4行、まとめが一致。パケットの storage-rack-load-limit（2箇所）と desk-drawer-stuck はすべて KEEP で指定URLにリンク。図の id `arr54018` を保持。

### docs/_posts/2026-12-15-cable-box-cleaning-en.md
- 判定: **PASS**
- 理由: 電源を切る・中身を出す・から拭き・点検の4節、点検表4行、置き方、まとめが一致。cable-box-checklist と iteration-085 は KEEP、keyboard-cleaning-kit-checklist は DROP でプレーンテキスト。東京消防庁・NITE の記述も原文どおり。図の font-size 15 と id `arr-cable-box-cleaning` を保持。

### docs/_posts/2026-12-15-cable-tray-cleaning-en.md
- 判定: **PASS**
- 理由: 5段の図（id `ctcArrow`、座標・幅を含む）、点検表5行、5節の本文、まとめが一致。cable-tray-checklist・iteration-085・cable-box-cleaning は KEEP、iteration-160-desk-static-electricity は DROP でプレーンテキスト。NITE のトラッキング現象の説明も原文の範囲内。

### docs/_posts/2026-12-15-chair-armrest-adjust-en.md
- 判定: **PASS**
- 理由: 高さ・幅・前後・座面との連動の4節、症状表4行、まとめが一致。iteration-106（姿勢）と iteration-122（作業環境）は KEEP。OSHA の記述も原文どおり。図の id `arr53014` を保持。

### docs/_posts/2026-12-15-chair-seat-layout-en.md
- 判定: **PASS**
- 理由: 高さ・奥行き・傾きと前縁・デスクと足置きの4節、症状表4行、まとめが一致。OSHA の数値的な目安（膝の裏が座面より少し高い、肘90〜120度）も保持。iteration-077・iteration-067・chair-squeak はすべて KEEP。参考資料4本のURL・確認日も一致。

## まとめ

- 15本すべて PASS。
- FAIL なし。
- 軽微な改善提案: ai-translation-safety-check の参考資料1行目に資料名を英語で併記する（必須ではない）。
