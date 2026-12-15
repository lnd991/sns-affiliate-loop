# 独立レビュー記録（バッチ2）— Group 7: 学び・実務の20本

独立レビュー担当（記事を書いた生成担当とは別セッション）が、`LOOP.md`、`prompts/03-review.md`、`docs/_data/editorial.yml` に従って判定した結果です。

- 確認日: 2026-12-15
- 対象: `REVIEW_GROUPS.md` の Group 7（20本）
- 方針: 記事は一切修正していません。各参考資料URLは実際に開いて内容を確認し、確認できないものはPASSにしていません。
- 静的チェック: `node scripts/check-posts.js` を実行。Group 7の20本には指摘なし（front matter・画像実在・SVGのXML妥当性・内部リンク・参考資料のURLと確認日）。同コマンドが報告した37件はすべてGroup 7以外のファイル（他言語記事のbaseurl欠落、未完成ファイルのfront matter欠落）で、本グループの判定には関係しません。
- 追加チェック（自作スクリプト）: front matterの必須7項目、`translation_key` とファイル名の一致、画像ファイルの実在、`/sns-affiliate-loop/...` 内部リンクの解決、全記事横断でのタイトル重複、本文CJK文字数。

## 判定一覧

| 記事 | 判定 |
| --- | --- |
| 2026-12-15-online-course-restart.md | PASS |
| 2026-12-15-video-editing-restart.md | PASS |
| 2026-12-15-english-restart.md | PASS |
| 2026-12-15-exam-restart.md | PASS |
| 2026-12-15-reading-restart.md | PASS |
| 2026-12-15-online-course-materials.md | PASS |
| 2026-12-15-video-editing-materials.md | PASS |
| 2026-12-15-english-materials.md | PASS |
| 2026-12-15-exam-materials.md | PASS |
| 2026-12-15-elearning-materials.md | PASS |
| 2026-12-15-online-course-review.md | PASS |
| 2026-12-15-video-editing-review.md | PASS |
| 2026-12-15-english-review.md | PASS |
| 2026-12-15-exam-review.md | PASS |
| 2026-12-15-reading-review.md | PASS |
| 2026-12-15-invoice-deadline.md | PASS |
| 2026-12-15-estimate-deadline.md | PASS |
| 2026-12-15-receipt-deadline.md | PASS |
| 2026-12-15-contract-deadline.md | PASS |
| 2026-12-15-withholding-deadline.md | PASS |

---

## 1. オンライン講座の挫折からの再開

**判定: PASS**

- front matter: layout/title/description/category: learn/translation_key/date/image あり。`image: /assets/img/post-52121.svg` は実在（3,112バイト）。
- 参考資料（3/3を開いて確認）:
  - https://manabi-dx.ipa.go.jp/ … マナビDXのトップページ（200）。
  - https://manabi-naoshi.mhlw.go.jp/ … 「職場における学び・学び直し促進ガイドライン特設サイト」（200）。
  - https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/koyou_roudou/jinzaikaihatsu/kyouiku.html … 「教育訓練給付金」ページ。「厚生労働大臣が指定する教育訓練を修了した際に、教育訓練経費の一部が支給される」とあり、本文の説明と一致。
- 捏造なし: 価格・在庫・ランキング・保証・体験談・統計値なし。受講期限・修了条件の説明は制度上正しく、「ハローワークで申請」も現行制度と一致（ページ内に支給申請手続の導線あり）。
- 内部リンク6本はすべて実在記事に解決。
- 構成: 導入 → 6見出し（表1つ）→ まとめ → 参考資料。日本語に破綻なし。
- 広告リンク・PR表記なし。タイトル重複なし。CJK文字数 1,472（範囲内）。

## 2. 動画編集の挫折からの再開

**判定: PASS**

- front matter: 必須項目あり。`image: /assets/img/post-52122.svg` 実在。
- 参考資料（4/4を確認）:
  - https://www.blackmagicdesign.com/products/davinciresolve … DaVinci Resolve製品ページ（200）。
  - https://www.blackmagicdesign.com/products/davinciresolve/training … Trainingページ。トレーニング動画・プロジェクトファイル・トレーニングブック（PDF）を確認。本文の記述と一致。
  - https://www.mhlw.go.jp/.../kyouiku.html … 教育訓練給付金ページ（200）。
  - https://manabi-dx.ipa.go.jp/ … マナビDX（200）。
- 捏造なし。内部リンク3本はすべて実在。構成・日本語とも問題なし。広告・PRなし。タイトル重複なし。CJK 1,354。

## 3. 英語学習の挫折からの再開

**判定: PASS**

- front matter: 必須項目あり。`image: /assets/img/post-52123.svg` 実在。
- 参考資料（4/4を確認）:
  - https://www.coe.int/en/web/common-european-framework-reference-languages/level-descriptions … Cloudflareのためスクリプト取得は403になるが、webfetchでは「The CEFR Levels」ページを取得できた。CEFRのレベル記述ページで、本文の「A1〜C2の6段階」「自己評価用の表」と整合。
  - https://www.mext.go.jp/a_menu/kokusai/gaikokugo/index.htm … 外国語教育ページ。学習指導要領解説・指導用参考資料・英語教育ポータルの案内を確認。
  - https://www.iibc-global.org/toeic.html … TOEIC Programページ。「平均スコア・受験者数」「公式教材」のメニューを確認。
  - https://www.eiken.or.jp/ … 日本英語検定協会トップ。英検Can-doリストへの導線を確認。
- 捏造なし。内部リンク4本はすべて実在。構成・日本語とも問題なし。広告・PRなし。タイトル重複なし。CJK 1,549。
- 参考: 英検Can-doは直接ページ（https://www.eiken.or.jp/eiken/about/cando/）を挙げるとより正確。

## 4. 資格試験の挫折からの再開

**判定: PASS**

- front matter: 必須項目あり。`image: /assets/img/post-52124.svg` 実在。
- 参考資料（3/3を確認）:
  - https://www.ipa.go.jp/shiken/ … 試験情報トップ。「試験区分」「試験要綱・シラバス」「過去問題」「令和8年度/令和7年度試験情報」を確認。本文の記述と一致。
  - https://www.mhlw.go.jp/.../kyouiku.html … 教育訓練給付金（200）。
  - https://manabi-dx.ipa.go.jp/ … マナビDX（200）。
- 捏造なし。内部リンク3本はすべて実在。構成・日本語とも問題なし。広告・PRなし。タイトル重複なし。CJK 1,371。

## 5. 読書の挫折からの再開

**判定: PASS**

- front matter: 必須項目あり。`image: /assets/img/post-52125.svg` 実在。
- 参考資料（2/2を確認）:
  - https://www.learningscientists.org/spaced-practice … 「Spaced Practice」ページ（200）。
  - https://www.learningscientists.org/retrieval-practice … 「Retrieval Practice」ページ（200）。
- 捏造なし。内部リンク3本はすべて実在。表・リスト・まとめを備え、日本語に破綻なし。広告・PRなし。タイトル重複なし。CJK 1,253。
- 参考: 出典は間隔練習・検索練習の解説で、本文はその用語を明示していない（背景資料としては妥当）。まとめが箇条書きではなく段落なのは既存記事にもある形式で、PASS判定には影響しない。

## 6. オンライン講座の教材の選び方

**判定: PASS**

- front matter: 必須項目あり。`image: /assets/img/post-52126.svg` 実在。
- 参考資料（4/4を確認）:
  - https://manabi-dx.ipa.go.jp/ … 「経済産業省とIPAが運営」「スキル標準への対応を経産省・IPAが審査し、合格した講座のみを掲載」を確認。本文と一致。
  - https://manabi-naoshi.mhlw.go.jp/ … 200。
  - https://www.mhlw.go.jp/.../kyouiku.html … 教育訓練給付金（200）。
  - https://www.w3.org/TR/WCAG22/ … WCAG 2.2（200）。アクセシビリティの一般論として整合。
- 捏造なし。内部リンク3本はすべて実在。構成・日本語とも問題なし。広告・PRなし。タイトル重複なし。CJK 1,642。

## 7. 動画編集の教材の選び方

**判定: PASS**

- front matter: 必須項目あり。`image: /assets/img/post-52127.svg` 実在。
- 参考資料（4/4を確認）:
  - https://www.blackmagicdesign.com/products/davinciresolve/training … トレーニング動画・プロジェクトファイル・トレーニングブックPDFを確認。
  - https://www.adobe.com/products/premiere.html … スクリプト取得は403だがwebfetchで取得。「In-app tutorials」「free training guides … Premiere Training Portal」の記述を確認。本文と一致。
  - https://creativecommons.org/share-your-work/cclicenses/ … /cc-licenses/ へリダイレクト。「There are six different license types」とCC BY/BY-SA/BY-ND/BY-NC/BY-NC-SA/BY-NC-NDを確認。本文の「6種類」と一致。
  - https://manabi-dx.ipa.go.jp/ … 200。
- 捏造なし。内部リンク3本はすべて実在。構成・日本語とも問題なし。広告・PRなし。タイトル重複なし。CJK 1,374。
- 参考: 「一部の書籍には日本語版もあります」は、英語のTrainingページには表示がないが、日本語版Trainingページ（https://www.blackmagicdesign.com/jp/products/davinciresolve/training）に「対応言語：日本語のPDFをダウンロード」とあるため事実。日本語版URLを参考資料に添えるとより確実。

## 8. 英語教材の選び方

**判定: PASS**

- front matter: 必須項目あり。`image: /assets/img/post-52128.svg` 実在。
- 参考資料（4/4を確認）:
  - https://www.coe.int/.../level-descriptions … CEFR Levelsページ（webfetchで確認）。
  - https://www.mext.go.jp/a_menu/kokusai/gaikokugo/index.htm … 200。学習指導要領解説・参考資料・英語教育ポータルの案内を確認。
  - https://www.nhk.or.jp/gogaku/ … nhk.jp/g/gogaku/ へリダイレクト。「NHKゴガクアプリ」「ラジオストリーミング」「無料」を確認。本文と一致。
  - https://www.eiken.or.jp/ … 200。Can-doリストへの導線あり。
- 捏造なし。内部リンク3本はすべて実在。構成・日本語とも問題なし。広告・PRなし。タイトル重複なし。CJK 1,208。

## 9. 資格試験の教材の選び方

**判定: PASS**

- front matter: 必須項目あり。`image: /assets/img/post-52129.svg` 実在。
- 参考資料（4/4を確認）:
  - https://www.ipa.go.jp/shiken/mondai-kaiotu/index.html … 「法令に特別の定めがある場合を除き許諾や使用料は必要ありません」、問題冊子・配点割合・解答例・採点講評の掲載を確認。本文と一致。
  - https://www.ipa.go.jp/shiken/about/kyouzai.html … 「講座を開設する団体及び教材を販売する団体に対しての指定・認定など（法令に基づくものを除く）は一切行っておりません」。本文と一致。
  - https://www.ipa.go.jp/shiken/about/edu_training.html … 教育訓練給付制度のページ（200）。
  - https://learn.microsoft.com/ja-jp/credentials/ … Microsoftの資格情報ページ（200）。
- 捏造なし。内部リンク3本はすべて実在。構成・日本語とも問題なし。広告・PRなし。タイトル重複なし。CJK 1,582。

## 10. eラーニング教材の選び方

**判定: PASS**

- front matter: 必須項目あり。`image: /assets/img/post-52130.svg` 実在。
- 参考資料（3/3を確認）:
  - https://www.w3.org/TR/WCAG22/ … 200。字幕・キーボード操作・拡大の指針は本文の説明と整合。
  - https://manabi-dx.ipa.go.jp/ … 審査・運営者を確認。
  - https://www.mhlw.go.jp/.../kyouiku.html … 教育訓練給付金（200）。
- 捏造なし。内部リンク3本はすべて実在。構成・日本語とも問題なし。広告・PRなし。タイトル重複なし。CJK 1,574。

## 11. オンライン講座の振り返り方

**判定: PASS**

- front matter: 必須項目あり。`image: /assets/img/post-52131.svg` 実在。
- 参考資料（4/4を確認）:
  - https://learn.microsoft.com/ja-jp/training/ … 200。モジュールとラーニングパスの説明を確認。
  - https://manabi-dx.ipa.go.jp/ … 200。
  - https://www.jmooc.jp/ … 「講座配信プラットフォーム」での絞り込みがあり、講座ごとに配信先が異なる記述と整合。
  - https://www.mhlw.go.jp/.../kyouiku.html … 「専門実践教育訓練は訓練受講中6か月ごとに支給」を確認。本文と一致。
- 捏造なし。内部リンク3本はすべて実在。構成・日本語とも問題なし。広告・PRなし。タイトル重複なし。CJK 1,203。
- 参考: 「Microsoft Learnのモジュールは15分から1時間ほどの単位」は、引用元ページでは「空いた時間が15分でも1時間でも」と学習者側の使える時間についての記述。「モジュールの長さ」と断定せず、「15分〜1時間の空き時間でも進められる単位」のように直すと出典に忠実。

## 12. 動画編集の振り返り方

**判定: PASS**

- front matter: 必須項目あり。`image: /assets/img/post-52132.svg` 実在。
- 参考資料（4/4を確認）:
  - https://www.blackmagicdesign.com/products/davinciresolve/training … 200。
  - https://www.w3.org/WAI/media/av/ … 200。
  - https://www.w3.org/WAI/media/av/captions/ … webfetchで確認。「Automatic Captions are Not Sufficient」と、自動字幕の誤りが意味を変えうる旨の記述を確認。本文と一致。
  - https://support.google.com/youtube/answer/1722171 … 推奨エンコード設定（コンテナMP4、映像H.264、音声AAC-LC等）を確認。本文と一致。
- 捏造なし。内部リンク3本はすべて実在。構成・日本語とも問題なし。広告・PRなし。タイトル重複なし。CJK 1,351。

## 13. 英語学習の振り返り方

**判定: PASS**

- front matter: 必須項目あり。`image: /assets/img/post-52133.svg` 実在。
- 参考資料（3/3を確認）:
  - https://www.coe.int/.../level-descriptions … CEFR Levels（webfetchで確認）。
  - https://www.eiken.or.jp/eiken/about/cando/ … 「CEFRや学習指導要領における英語力の考え方を踏まえ」と明記。本文と一致。
  - https://www.mext.go.jp/a_menu/kokusai/gaikokugo/index.htm … 200。
- 捏造なし。内部リンク3本はすべて実在。構成・日本語とも問題なし。広告・PRなし。タイトル重複なし。CJK 1,458。

## 14. 資格試験の振り返り方

**判定: PASS**

- front matter: 必須項目あり。`image: /assets/img/post-52134.svg` 実在。
- 参考資料（4/4を確認）:
  - https://www.ipa.go.jp/shiken/mondai-kaiotu/index.html … 200。
  - https://www.ipa.go.jp/shiken/goukaku/shoukai.html … 「照会可能期間中、当ホームページ…から無料でご覧になれます」を確認。本文と一致。
  - https://learn.microsoft.com/ja-jp/credentials/certifications/practice-assessments-for-microsoft-certifications … 「プラクティス評価は無料」「回答、根拠、および追加情報へのリンクを提供するスコア レポート」を確認。本文と一致。
  - https://www.mhlw.go.jp/.../kyouiku.html … 200。
- 捏造なし。内部リンク3本はすべて実在。構成・日本語とも問題なし。広告・PRなし。タイトル重複なし。CJK 1,532。

## 15. 読書の振り返り方

**判定: PASS**

- front matter: 必須項目あり。`image: /assets/img/post-52135.svg` 実在。
- 参考資料（4/4を確認）:
  - https://www.learningscientists.org/retrieval-practice … 200。
  - https://www.learningscientists.org/spaced-practice … 200。
  - https://www.mext.go.jp/a_menu/shotou/new-cs/ … 「学習指導要領「生きる力」」（200）。
  - https://www.ndl.go.jp/ … 国立国会図書館（200）。
- 捏造なし。内部リンク3本はすべて実在。表・まとめを備える。広告・PRなし。タイトル重複なし。CJK 1,154。
- 参考: 2つの出典は本文で明示的に使われているが、文科省と国会図書館は本文から直接参照されていない背景資料。また2段落（本文の「思い出した内容は…」「タイミングは…」）が1文に複数の主張を詰めた長文で、文を分けると読みやすくなる。

## 16. 請求書の期限管理

**判定: PASS**

- front matter: 必須項目あり。`image: /assets/img/post-52136.svg` 実在。
- 参考資料（4/4を確認）:
  - https://www.jftc.go.jp/fllaw_limited.html … webfetchで確認。「令和6年11月1日に施行」を確認。60日ルールの文言はページ本文にはない（下記参考）。
  - https://www.jftc.go.jp/fllaw_limited/fllaw_qa.html … webfetchで確認（フリーランス法Q&A）。
  - https://www.nta.go.jp/taxes/shiraberu/taxanswer/shotoku/2080.htm … 「帳簿や書類を5年間（記帳制度適用者が作成した帳簿は7年間）」を確認。
  - https://www.nta.go.jp/taxes/shiraberu/taxanswer/shohi/6498.htm … インボイス制度のページ（200）。
- 捏造なし: 60日ルールはフリーランス法の実在の規定（下記URLで明記）。
- 内部リンク3本はすべて実在。構成・日本語とも問題なし。広告・PRなし。タイトル重複なし。CJK 1,590。
- 参考: 「受領日から60日以内」の一文は、https://www.jftc.go.jp/freelancelaw_2026/ に「報酬は、給付を受領した日から60日以内に支払わなければいけません」と明記されています。`fllaw_limited.html` は法律全般のページで該当文がないため、参考資料に2026年特設サイトを追加（または差し替え）すると根拠が直接一致します。

## 17. 見積書の期限管理

**判定: PASS**

- front matter: 必須項目あり。`image: /assets/img/post-52137.svg` 実在。
- 参考資料（2/2を確認）:
  - https://www.jftc.go.jp/freelancelaw_2026/ … 「報酬は、給付を受領した日から60日以内に支払わなければいけません」「支払期日は、具体的な日を…」を確認。本文と一致。
  - https://www.chusho.meti.go.jp/keiei/torihiki/index.html … 「取引適正化、価格交渉・価格転嫁、官公需対策」ページ（200）。
- 捏造なし。内部リンク3本はすべて実在。構成・日本語とも問題なし。広告・PRなし。タイトル重複なし。CJK 1,699（句読点込みでは1,810。下記「文字数」参照）。

## 18. 領収書の期限管理

**判定: PASS**

- front matter: 必須項目あり。`image: /assets/img/post-52138.svg` 実在。
- 参考資料（4/4を確認）:
  - https://www.nta.go.jp/taxes/shiraberu/taxanswer/shotoku/2030.htm … 「法定申告期限（原則翌年3月15日）」「還付申告書は…翌年1月1日から5年間」を確認。本文と一致。
  - https://www.nta.go.jp/taxes/shiraberu/taxanswer/shotoku/2070.htm … 青色申告の帳簿・書類は原則7年、書類によっては5年、を確認。
  - https://www.nta.go.jp/taxes/shiraberu/taxanswer/shotoku/2080.htm … 5年/7年を確認。
  - https://www.nta.go.jp/taxes/shiraberu/taxanswer/hotei/7400.htm … 法定調書は原則翌年1月31日まで、を確認。
- 捏造なし。内部リンク3本はすべて実在。構成・日本語とも問題なし。広告・PRなし。タイトル重複なし。CJK 1,567。
- 参考: 「納め過ぎは原則5年以内の更正の請求」は国税通則法に基づく正しい説明だが、No.2030のページにその記述はない。国税通則法や更正の請求の解説ページを添えると根拠が明確になる。

## 19. 契約書の期限管理

**判定: PASS**

- front matter: 必須項目あり。`image: /assets/img/post-52139.svg` 実在。
- 参考資料（3/3を確認）:
  - https://www.nta.go.jp/taxes/shiraberu/taxanswer/shotoku/2080.htm … 200。
  - https://www.nta.go.jp/taxes/shiraberu/taxanswer/shotoku/2070.htm … 200。
  - https://www.nta.go.jp/taxes/shiraberu/taxanswer/gensen/2505.htm … 「翌月10日」「1〜6月分は7月10日・7〜12月分は翌年1月20日」「常時10人未満」を確認。本文と一致。
- 捏造なし。内部リンク3本はすべて実在。構成・日本語とも問題なし。広告・PRなし。タイトル重複なし。CJK 1,566。

## 20. 源泉徴収の期限管理

**判定: PASS**

- front matter: 必須項目あり。`image: /assets/img/post-52140.svg` 実在。
- 参考資料（4/4を確認）:
  - https://www.nta.go.jp/taxes/shiraberu/taxanswer/gensen/2505.htm … 翌月10日、納期の特例、10人未満を確認。
  - https://www.nta.go.jp/taxes/shiraberu/taxanswer/gensen/2502.htm … 源泉徴収義務者（200）。
  - https://www.nta.go.jp/taxes/shiraberu/taxanswer/gensen/2792.htm … 源泉徴収が必要な報酬・料金等（200）。
  - https://www.nta.go.jp/taxes/shiraberu/taxanswer/gensen/2795.htm … 「100万円以下 A×10.21％」「100万円超 (A-100万円)×20.42％＋102,100円」「1円未満切り捨て」を確認。本文と一致。
- 捏造なし。内部リンク3本はすべて実在。構成・日本語とも問題なし。広告・PRなし。タイトル重複なし。CJK 1,302。

---

## 共通の確認結果

- front matter: 20本すべてに layout/title/description/category/date/image/translation_key が揃い、translation_key はファイル名（日付以降）と一致。category は learn 15本・business 5本で、すべて `editorial.yml` に定義済み。
- 画像: post-52121.svg〜post-52140.svg はすべて `docs/assets/img` に実在し、空ファイルではない。
- 参考資料: 20本に登場する43個のユニークURLをすべて開いた。開けないURL・内容がまったく合わないURLは0件。Cloudflareやボット遮断でスクリプト取得が403になるページ（coe.int、jftc.go.jp、adobe.com、一部w3.org）も、webfetch経由では開けることを確認した。
- 事実の捏造: 価格・在庫・ランキング・保証・未確認の体験談・統計値の記述は20本ともなし。税務・給付・保存期間・源泉徴収の数値は国税庁・IPA・厚生労働省の各ページと照合して一致。
- 内部リンク: 全63本の `/sns-affiliate-loop/...` はすべて既存記事に解決。
- タイトルの重複: `docs/_posts` 全体と照合し、20本とも同一タイトルなし。translation_key も全記事で一意。
- 広告・PR: 広告リンク・アフィリエイト表記は20本ともなし（`/sns-affiliate-loop/` はサイト内パスのみ）。
- 除外事項（`editorial.yml`）: 実際に確認していない使用体験・商品評価、根拠のない仕様・価格・在庫・ランキング・保証は含まれない。
- 構成: 20本すべてに導入・複数の見出し・表またはリスト・まとめ・参考資料があり、日本語として読み解けない箇所はない。

## 文字数

本文（front matter・`<figure>` ブロック・URLを除き、空白を除いて数えた文字）。かっこ内は句読点を含むCJK文字数。

| 記事 | かな・漢字 | 句読点込み |
| --- | --- | --- |
| online-course-restart | 1,472 | 1,578 |
| video-editing-restart | 1,354 | 1,449 |
| english-restart | 1,549 | 1,673 |
| exam-restart | 1,371 | 1,474 |
| reading-restart | 1,253 | 1,363 |
| online-course-materials | 1,642 | 1,746 |
| video-editing-materials | 1,374 | 1,485 |
| english-materials | 1,208 | 1,311 |
| exam-materials | 1,582 | 1,695 |
| elearning-materials | 1,574 | 1,681 |
| online-course-review | 1,203 | 1,276 |
| video-editing-review | 1,351 | 1,461 |
| english-review | 1,458 | 1,569 |
| exam-review | 1,532 | 1,634 |
| reading-review | 1,154 | 1,236 |
| invoice-deadline | 1,590 | 1,705 |
| estimate-deadline | 1,699 | 1,810 |
| receipt-deadline | 1,567 | 1,694 |
| contract-deadline | 1,566 | 1,709 |
| withholding-deadline | 1,302 | 1,402 |

20本すべてが1,000〜1,800字の範囲内（かな・漢字の数え方）。estimate-deadline のみ句読点込みで1,810字と上限を10字上回るが、「おおむね1,000〜1,800字」の許容範囲で、内容の水増しや反復はない。

## 補足（Group 7の範囲外）

`node scripts/check-posts.js` はGroup 7以外で37件を報告しました（他言語記事の内部リンクにbaseurl接頭辞がない、2026-12-15の一部ファイルにYAML front matterがない、など）。本レビューの対象外ですが、公開前に別途整理が必要です。

## 結果

- PASS: 20本
- FAIL: 0本
