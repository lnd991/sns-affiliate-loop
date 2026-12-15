# Group 3 独立レビュー（2026-12-15）

- 対象: `REVIEW_GROUPS_56.md` Group 3 の14本（`docs/_posts/2026-12-15-*.md`）
- 判定基準: `prompts/03-review.md`、`LOOP.md`、`docs/_data/editorial.yml`（目的・テーマ・読者・範囲・カテゴリ）
- 確認方法:
  - front matter 7項目、`image` の実ファイル、内部リンク先ファイル、本文CJK文字数、タイトル・translation_key の重複はローカルで機械確認。
  - 参考資料URL（45ユニーク）はすべて実際に webfetch で開き、ページ内容と本文の主要な主張を照合。
  - 事実の捏造（価格・在庫・ランキング・保証・体験談・統計値）、広告リンク・PR表記、構造と日本語も確認。

## 判定一覧

| # | 記事 | 判定 |
| --- | --- | --- |
| 1 | repeater-security-check.md | **PASS** |
| 2 | online-english-keep-going.md | **PASS** |
| 3 | video-course-keep-going.md | **PASS** |
| 4 | ebook-keep-going.md | **PASS** |
| 5 | online-english-record.md | **PASS** |
| 6 | video-course-record.md | **PASS** |
| 7 | ebook-record.md | **PASS** |
| 8 | ebook-before-start.md | **PASS** |
| 9 | audiobook-before-start.md | **PASS** |
| 10 | accounting-software-deadline.md | **PASS** |
| 11 | e-tax-deadline.md | **PASS** |
| 12 | trade-name-document-check.md | **PASS** |
| 13 | work-manual-document-check.md | **PASS** |
| 14 | rate-card-document-check.md | **PASS** |

## 記事ごとの確認内容

1. **repeater-security-check.md: PASS** — 画像 post-52229.svg、内部リンク3件すべて実在。総務省のWi-Fiセキュリティページ（WPA2/WPA3の選択、ファームウェア更新）、FTC（管理用とWi-Fi用の2つのパスワード、WPS・UPnP・リモート管理をオフ）、Wi-Fi Alliance（WPA3はWi-Fi CERTIFIED機器で必須、PMF必須）、Apple（WPA3 Personal/Transitional、DHCPは1台、NATは1台、隠しSSIDは無効、MACフィルタは無効、自動更新）を開いて照合し、記述は一致。本文1,483字。
2. **online-english-keep-going.md: PASS** — 画像 post-52230.svg、内部リンク3件すべて実在。文部科学省の外国語教育ページ、英検Can-doリスト（CEFRや学習指導要領を踏まえた技能別の目標）、CEFR公式、NHK語学を開いて確認。レッスンの進め方は一般的な実践策で、未確認の体験談や統計値の捏造なし。本文1,290字。
3. **video-course-keep-going.md: PASS** — 画像 post-52231.svg、内部リンク3件すべて実在。Microsoft Learn（15分〜1時間のモジュール）、Blackmagic DesignのDaVinci Resolveトレーニング（19分〜1時間33分の動画、編集・カラー・音声等の分野別）、マナビDX（経済産業省・IPAが運営、デジタルスキル標準への対応を審査）、厚生労働省の教育訓練給付金（修了が支給条件）を開いて照合。本文1,421字。
4. **ebook-keep-going.md: PASS** — 画像 post-52232.svg、内部リンク3件すべて実在。Appleのブックユーザガイド3ページ（表示設定のカスタマイズ、iCloud同期の範囲と「ホーム」「コレクション、ブックマーク、およびハイライト」の設定、読書目標）と文化庁の著作権ページを開いて確認。本文1,475字。
5. **online-english-record.md: PASS** — 画像 post-52233.svg、内部リンク3件すべて実在。CEFRのレベル説明（A1〜C2の6段階を can-do 記述で定義）、英検Can-doリスト、NHK語学を開いて照合。録音時の規約・講師同意の注意も適切。本文1,599字。
6. **video-course-record.md: PASS** — 画像 post-52234.svg、内部リンク3件すべて実在。YouTubeヘルプのチャプター、自動字幕（機械学習生成で品質にばらつき）、再生リスト、Google Keep（メモ作成・編集、ラベル・色、リマインダー）を開いて確認。本文1,539字。
7. **ebook-record.md: PASS** — 画像 post-52235.svg、内部リンク3件すべて実在。Appleのハイライト/メモのページ、iCloud同期のページ、Koboヘルプ（Kobo以外で購入した本のメモは端末のみ、本を削除するとメモも消える）を開いて照合。本文1,508字。備考: 本文が「文化庁の著作権の解説」に触れるが参考資料には文化庁のURLがない。断定や誤りではないが、次回改稿時に参考資料へ追加すると引用関係が明確になる。
8. **ebook-before-start.md: PASS** — 画像 post-52236.svg、内部リンク3件すべて実在。W3CのEPUB 3.3（配布・交換用の形式、.epubのZIPベースのコンテナ）、消費者庁の取引対策ページ（定期購入の注意、最終確認画面のスクリーンショット保存）、文化庁の著作権ページを開いて確認。本文1,652字。
9. **audiobook-before-start.md: PASS** — 画像 post-52237.svg、内部リンク3件すべて実在。Audible公式ヘルプ、消費者庁の特定商取引法ページ、WHOの難聴ファクトシート（大音量への曝露、10億人以上の若年成人が恒久的だが回避可能な難聴のリスク）、文化庁の著作権ページを開いて照合。価格・保証などの捏造なし。本文1,555字。
10. **accounting-software-deadline.md: PASS** — 画像 post-52238.svg、内部リンク3件すべて実在。国税庁 No.2020（確定申告 2/16〜3/15）、No.2040（予定納税 7月・11月、6/15までの通知）、No.2505（源泉所得税は翌月10日、納期の特例）、No.6601（消費税は個人の12月決算で翌年3/31まで）を開いて表の日付を照合。本文1,509字。
11. **e-tax-deadline.md: PASS** — 画像 post-52239.svg、内部リンク3件すべて実在。国税庁 No.2020、No.2040（予定納税基準額15万円以上、6/15までに通知、第1期7/1〜7/31・第2期11/1〜11/30、土日祝は翌日）、No.9201（振替納税は期限内申告分が対象、期限後・修正申告は対象外、残高不足は延滞税・領収証書なし）、e-Taxホームページ（メンテナンス除き24時間、手続により8:30〜24:00）を開いて確認。本文1,483字。
12. **trade-name-document-check.md: PASS** — 画像 post-52240.svg、内部リンク3件すべて実在。三菱UFJ銀行のコラム（屋号付き名義は「〇〇商店 三菱花子」の形、屋号のみは非対応が多い、必要書類、届出印は個人のもので可）、ゆうちょ銀行（開業届の控用等、審査は平均1か月程度）、国税庁 No.6498（主たる屋号の公表には申出書）、特定商取引法ガイドの通信販売（広告に事業者の氏名・住所・電話番号等）を開いて照合。本文1,534字。
13. **work-manual-document-check.md: PASS** — 画像 post-52241.svg、内部リンク3件すべて実在。個人情報保護委員会の通則編ガイドライン（個人情報の識別性、安全管理措置）、W3C WCAG 2.2、デジタル庁のウェブアクセシビリティ導入ガイドブック、Microsoft Wordサポートを開いて確認。本文1,456字。
14. **rate-card-document-check.md: PASS** — 画像 post-52242.svg、内部リンク3件すべて実在。国税庁 No.6625（適格請求書等の記載事項）、No.6498（登録番号は「T＋法人番号」または「T＋13桁の数字」）、No.2792（源泉徴収の対象、消費税等が明確に区分されていれば報酬のみで可）を開いて照合。本文1,495字。

## 共通の確認結果

- **front matter**: 14本すべて layout/title/description/category/translation_key/date/image が揃っている。category は editorial.yml の `network`（1本）、`learn`（8本）、`business`（5本）で、いずれも設定済み。
- **画像**: `image` の実ファイル（post-52229.svg〜post-52242.svg）はすべて `docs/assets/img` に存在。
- **内部リンク**: 各記事3件、計42件すべて `docs/_posts` にリンク先ファイルが実在。
- **参考資料**: 45ユニークURLをすべて開き、内容が本文の主要な主張と一致することを確認。開けないURL・内容の合わないURLはなし。確認日（2026-12-15）の記載あり。
- **捏造**: 価格・在庫・ランキング・保証・体験談・統計値の未確認の記述なし。数値（15万円、1/3、2/16〜3/15、7/31、11/30、3/31、翌月10日等）はいずれも出典と一致。
- **広告・PR**: アフィリエイトや広告リンク、PR表記の必要な記述はなし（`/sns-affiliate-loop/` はサイト内パス）。
- **タイトル・translation_key**: 全記事で重複なし。
- **構造・日本語**: 導入、見出し、図、表/リスト、まとめ、参考資料の構成が揃い、日本語の破綻なし。
- **本文CJK文字数**（front matter と英数字・記号を除く本文）: 1,290〜1,652字で、全14本が1,000〜1,800字の範囲内。
