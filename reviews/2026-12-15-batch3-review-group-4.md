# 独立レビュー: 2026-12-15 バッチ3 / Group 4（14本）

- 実施日: 2026-12-15
- 対象: `REVIEW_GROUPS_56.md` の Group 4 に列挙された14本
- 方法: 各記事の front matter・画像・内部リンク・本文CJK文字数を機械確認し、`## 参考資料` の全URL（記事横断の重複を除いて実fetch 47件、延べ53件）を実際に開いて本文の主要な記述と原文を突き合わせた。
- 記事本文は一切変更していない。

## 判定一覧

| # | 記事 | 判定 | 本文CJK字数（front matter・figure・参考資料を除く） |
|---|---|---|---|
| 1 | accounting-software-trouble | **PASS** | 1,477 |
| 2 | e-tax-trouble | **PASS** | 1,548 |
| 3 | ai-video-safety-check | **PASS** | 1,730 |
| 4 | ai-music-safety-check | **PASS** | 1,298 |
| 5 | ai-summary-safety-check | **PASS** | 1,332 |
| 6 | ai-video-verify-output | **PASS** | 1,475 |
| 7 | ai-music-verify-output | **PASS** | 1,665 |
| 8 | ai-summary-verify-output | **PASS** | 1,528 |
| 9 | ai-video-when-to-use | **PASS** | 1,330 |
| 10 | ai-music-when-to-use | **PASS** | 1,397 |
| 11 | ai-summary-when-to-use | **PASS** | 1,563 |
| 12 | accounting-software-migration | **PASS** | 1,163 |
| 13 | mobile-monitor-power | **PASS** | 1,327 |
| 14 | repeater-placement | **PASS** | 1,127 |

結果: **14/14 PASS**

## 共通の確認結果

- front matter: 14本すべてに layout / title / description / category / translation_key / date / image が揃っている。
- 画像: 参照されている `post-52243.svg`〜`post-52256.svg` はすべて `docs/assets/img/` に実在する。
- カテゴリ: business / ai / device / network は `docs/_data/editorial.yml` に設定済みで、内容とも一致する。
- 内部リンク: 本文・あわせて読みたい・関連記事の `/sns-affiliate-loop/...` を全件抽出し、対応する `docs/_posts/*.md` がすべて実在することを確認した（欠損0件）。
- 参考資料: 全URLが取得でき、内容は記事の主要な主張と一致した（下記の個別確認を参照）。
- 事実の捏造: 価格・在庫・ランキング・保証・体験談・統計値の捏造は見つからなかった。数値はすべて出典側に記載のある値か、規格の上限・目安として明示されている。
- 広告・PR: `/sns-affiliate-loop/` はサイト内パスであり広告リンクではない。外部の商品・広告リンクはなく、PR表記を要する記述はない。
- 構造・日本語: すべて導入・見出し・表またはリスト・まとめ・参考資料を備え、日本語の破綻は見つからなかった。
- タイトル: 今回の14本のタイトルに重複はない。

## 記事ごとの確認

### 1. accounting-software-trouble
- 参考資料4件を取得: e-Taxトップ（メンテナンス時間を除き24時間利用可）、e-Tax Q&A、マネーフォワード クラウド サポート（定期メンテナンスは毎週火曜 午前1:00〜5:00、祝日・年末年始で変更あり）、弥生製品・業務サポート。
- 本文のメンテナンス時間・e-Taxの利用可能時間の記述は出典と一致。
- 内部リンク（receipt-trouble / accounting-software-deadline / tax-filing-preparation-checklist）すべて実在。

### 2. e-tax-trouble
- 参考資料4件を取得。エラーコード表（12029 / 12031 / 12045 / 12057）は、参考資料のFAQ索引からリンクされる「受付システムとの接続に失敗しました」のFAQページで裏取りし、4件とも本文の確認先と一致した。
- パスワードの条件（英小文字・数字各1文字以上、使える記号）と再発行の案内は、e-TaxのログインFAQの記載と一致。
- 相談窓口の振り分け（ヘルプデスク／マイナンバー総合フリーダイヤル／JPKIヘルプデスク／税務署・電話相談センター）はお問い合わせページの記載と一致。
- 内部リンク3件すべて実在。

### 3. ai-video-safety-check
- 参考資料4件を取得: OpenAI Usage policies、Google Generative AI Prohibited Use Policy、YouTube「Disclosing use of GenAI content」、文化庁「AIと著作権について」。
- 似姿・声の同意、なりすまし、出所の誤認、安全装置の回避、個人データ・生体情報の各記述は出典と一致。
- YouTubeの開示対象・「開示しても収益化やオーディエンスが制限されるわけではない」・未開示時の措置も出典と一致。
- 文字数は figure を除く本文で1,730字。インラインSVGのラベルを含めると1,831字で上限を31字超えるため、厳密なCJK基準を採る場合はSVG内の日本語ラベルか一文を削るのが望ましい（本文の散文自体は範囲内なのでPASS）。

### 4. ai-music-safety-check
- 参考資料4件を取得: 文化庁2件、Suno Terms of Service、Suno Knowledge Base。
- ボイスモデルは自分の声のみ、無料・基本プランは非商用、商用利用は承認されたダウンロードに限る、Pro/Premierの権利譲渡、リミックスの商用不可、出力が一意でなく著作権発生の保証がない、の各記述は規約と一致。
- 文化庁の「令和6年3月」の取りまとめ時期も出典ページと一致。
- 内部リンク2件すべて実在。

### 5. ai-summary-safety-check
- 参考資料4件を取得: 個人情報保護委員会の注意喚起、IPA「AI利用者のためのセキュリティ豆知識」、OWASP LLM09、NIST AI RMF。
- OWASPの「幻覚」「過信」と対策、IPAの「クラウドAIに営業秘密は教えない」「AIブラウザは社内用と社外用を分ける」、NISTの任意フレームワークの記述は出典と一致。
- 内部リンク3件すべて実在。

### 6. ai-video-verify-output
- 参考資料4件を取得: Google Cloud「Video generation」、OpenAI「Video generation with Sora」、C2PA、Google DeepMind SynthID。
- Gemini Omniの「3〜15秒・360p〜4K・seedで再現」、OpenAIの「ショット種別・被写体・動作・場所・光を具体的に書く」、C2PAの由来と編集履歴、SynthIDの画像・音声・テキスト・動画と各種加工耐性は、いずれも出典と一致。
- なお OpenAI の動画APIは2026-09-24に終了済みで、当該ドキュメントは経緯参照用として残っている。記事は現在も利用可能とは断定していないため誤りではない。
- 内部リンク3件すべて実在。

### 7. ai-music-verify-output
- 参考資料4件を取得: Google Cloud「Lyria music generation」、SynthID、EBU R128、米国著作権局「Copyright and AI」。
- lyria-002のクリップ32.8秒・WAVダウンロード、EBU R128の-23 LUFS・ラウドネスレンジ・最大トゥルーピーク、SynthIDの音声透かし、Part 2が著作権性を扱う点はすべて出典と一致。
- 内部リンク3件＋あわせて読みたい3件すべて実在。

### 8. ai-summary-verify-output
- 参考資料4件を取得: Google Cloud「Check grounding」、Microsoft Learn「Groundedness detection」、Liu ら arXiv:2304.09848、Gao ら arXiv:2305.14627。
- 「完全なグラウンディング」の定義と部分的に正しい主張は未グラウンディング扱い、という記述は出典と一致。
- Microsoftの要約タスク指定と英語最適化の限界も出典と一致。
- Liu らの「4サービス・生成文の51.5%が完全支持・引用の74.5%が対応文を支持」は論文アブストラクトの数値と一致。
- 内部リンク3件すべて実在。

### 9. ai-video-when-to-use
- 参考資料3件を取得: Google Cloud「Generate videos」、DeepMind「Veo」、DeepMind「How to create effective prompts with Veo 3」。
- 3〜15秒・延長・参照画像生成、ネイティブ音声、カメラ制御、最初と最後のフレーム、プロンプト要素（構図・スタイル・照明・人物・場所・動作・セリフ）はすべて出典と一致。
- 内部リンク4件すべて実在。

### 10. ai-music-when-to-use
- 参考資料4件を取得: Lyria、YouTube Audio Library ヘルプ、文化庁、JASRAC。
- WAV出力・lyria-002は32.8秒・プロンプトは米国英語、Audio Libraryが著作権上安全とされる唯一の音源・Content IDで請求されない・Creative Commonsはクレジット必要・他社の「ロイヤリティフリー」音源には責任を負わない、の各記述は出典と一致。
- 文化庁の2資料の日付（2024-03-15 / 2024-07-31）も出典ページと一致。JASRACの役割も一致。
- 内部リンク5件すべて実在。

### 11. ai-summary-when-to-use
- 参考資料4件を取得: OpenAI Terms of Use、Gemini Apps Privacy Hub、Microsoft Copilot Chat、個人情報保護委員会トップ。
- 出力を唯一の事実の出典にしない・専門的助言の代わりにしない・人物に関する出力を重要判断に使わない、は利用規約と一致。
- Geminiの医療・法律・金融などの助言として頼らない案内、機密情報を入力しない注意、Copilotの要約用途と「間違えることがあるので確認する」注意も出典と一致。
- 内部リンク4件すべて実在。

### 12. accounting-software-migration
- 参考資料4件を取得: 国税庁 No.2070、電子帳簿保存法関係、電子帳簿等保存制度特設サイト、e-Tax。
- 青色申告特別控除が電子帳簿保存またはe-Tax電子申告で最高65万円、帳簿は原則7年・請求書等は5年でよいものがある、の記述はNo.2070の記載と一致。
- e-Taxの説明も公式ページと一致。内部リンク3件すべて実在。

### 13. mobile-monitor-power
- 参考資料3件を取得: USB-IF「USB Charger (USB PD)」、USB Type-C仕様、USB4。
- PDの電力方向が固定されないこと、モニターが表示しながらノートPCを充電できる例、最大240W（3.1、以前は100W）、USB4でデータと映像を同時に扱えること、は出典と一致。
- 内部リンク3件すべて実在。

### 14. repeater-placement
- 参考資料3件を取得: TP-Link FAQ 3103（設置場所）、TP-Link FAQ 3052（範囲が拡張できない場合）、バッファロー「Wi-Fiの電波の飛び方」。
- 「親機と使う部屋の中間・親機の電波圏内」、障害物がなく電波良好時の目安約12m（外付けアンテナ）/約10m（内蔵）、親機と同じ高さ・アンテナ垂直・正面を親機に向ける・金属棚を避ける、鏡・金属・壁・キャビネット・電子レンジ・コードレス電話・冷蔵庫を避ける、APモード＋LANケーブル、電源タップ、SSID分離、ローミングしないためメッシュ対応機器が必要、の各記述は出典と一致。
- バッファローの「電波は球状に広がるので家の中心が最適」も一致。
- 内部リンク3件すべて実在。

## 補足（Group 4 以外の所見）

- リポジトリ全体では `docs/_posts` に既存のタイトル重複がある（2026-12-12 の monitor riser 系の日本語記事が8本、4組）。今回の14本とは無関係だが、SEO上は解消が望ましい。
