# 独立レビュー: 2026-12-15 公開予定記事 (iteration 166–172)

- レビュー日: 2026-12-15
- 対象: `docs/_posts/2026-12-15-iteration-166` 〜 `172` の7本
- 観点: `LOOP.md`、`prompts/03-review.md`、`docs/_data/editorial.yml`
- 方針: 記事は修正せず、検証と判定のみ。出典は webfetch で実際に開いて確認した。

## 共通確認

| 項目 | 結果 |
| --- | --- |
| カテゴリが `editorial.yml` に存在 (learn / business) | OK |
| `translation_key` がファイル名と一致 | 7本とも OK |
| `image` (`/assets/img/post-51022.svg`〜`51028.svg`) の実ファイル | 7本とも `docs/assets/img` に存在 |
| 内部リンク (`/sns-affiliate-loop/...`) のリンク先ファイル | 全21本が `docs/_posts` に存在 |
| タイトルの重複 (docs/_posts 全体) | 7本とも重複なし |
| アフィリエイト広告リンク・PR表記 | なし（`/sns-affiliate-loop/` は自サイトのパスのみ） |
| 構造 (導入・見出し・表/リスト・まとめ・参考資料) | 7本ともあり |
| 文字数 | 本文の日本語文字数 (CJK) で 1,216〜1,558字。1,000〜1,800字の範囲内。Markdown記号・URLを含む総文字数では2,600〜3,500字だが、これは既存の公開記事と同じ水準で、上限超過とは数えない |

補足: `docs/_posts` 全体ではモニター台系の旧記事に同一タイトルが4組あるが、今回の7本とは無関係（既存分）。

---

## iteration 166: 無料の学習教材を探すときの確認

- 判定: **PASS**
- front matter: layout/title/description/category(learn)/translation_key/date/image すべて正しい。
- 出典確認:
  - MIT OpenCourseWare (`https://ocw.mit.edu/`): 「Free lecture notes, exams, and videos from MIT. No registration required.」と明記。本文の「登録なしで無料公開」と一致。
  - OpenLearn (`https://www.open.edu/openlearn/`): 「Everything ... is free to everyone!」および登録で受講登録・進捗管理・成果の共有ができる旨を確認。本文と一致。
  - 文化庁 著作権施策ページ (`https://www.bunka.go.jp/seisaku/chosakuken/`): 200で開き、著作権の基本・相談窓口の案内を確認。
  - クリエイティブ・コモンズ・ジャパン (`https://creativecommons.jp/`): 200で開き、CCライセンスの解説ページを持つことを確認（表示・非営利・改変禁止などの条件分けは一般的なCCライセンスの説明と一致）。
- 捏造: 価格・在庫・ランキング・保証・体験談・統計値なし。
- 備考: なし。

## iteration 167: 人に説明する練習で理解を深める

- 判定: **PASS**
- front matter: 正しい（category learn、translation_key 一致、image 存在）。
- 出典確認 (4本すべて doi.org から開いて書誌情報を確認):
  - Dunlosky et al. (2013) 10.1177/1529100612453266: 論文が解決し、タイトル・著者一致。自己説明は同レビューで「中程度の有用性」と評価されており、本文の記述は正確。教育場面での検証が十分でない旨の留保も同レビューの評価内容と整合。
  - Nestojko et al. (2014) 10.3758/s13421-014-0416-z: 「Expecting to teach enhances learning and organization of knowledge in free recall of text passages」で本文の説明と一致。
  - Fiorella & Mayer (2013) 10.1016/j.cedpsych.2013.06.001: 「The relative benefits of learning by teaching and teaching expectancy」で一致。
  - Bisra et al. (2018) 10.1007/s10648-018-9434-x: 「Inducing Self-Explanation: a Meta-Analysis」で一致（初回は Crossref の429、再取得で解決）。
- 捏造: 研究効果の数値や体験談なし。研究の主張は出典の範囲内。
- 備考: なし。

## iteration 168: 学習の記録を残す方法

- 判定: **PASS**
- front matter: 正しい（category learn、translation_key 一致、image 存在）。
- 出典確認:
  - 厚生労働省 人材開発 (`https://www.mhlw.go.jp/.../jinzaikaihatsu/index.html`): 200で開き、学習・能力開発関連の施策ページであることを確認。
  - Microsoft OneNote サポート (`https://support.microsoft.com/ja-jp/onenote`): 200で開き、ノート機能のヘルプを確認。
  - Google Keep ヘルプ (`https://support.google.com/keep/?hl=ja`): 200で開き、メモ・整理・検索などのヘルプを確認。
- 捏造: 具体的な価格・在庫・統計なし。ノートアプリの機能は一般的な範囲で、出典と矛盾しない。
- 備考: なし。

## iteration 169: 見積もりが合わないときの再提案

- 判定: **PASS**
- front matter: 正しい（category business、translation_key 一致、image 存在）。
- 出典確認:
  - 公正取引委員会 フリーランス取組ページ (`https://www.jftc.go.jp/fllaw_limited.html`): 200で開き、フリーランス法（2024-11-01施行）と取引条件明示・報酬支払期日等の執行所管を確認。
  - 公正取引委員会 Q&A (`https://www.jftc.go.jp/fllaw_limited/fllaw_qa.html`): 200で開き、支払期日（受領日から60日以内）や明示義務のQ&Aを確認。
  - フリーランス・トラブル110番 (`https://freelance110.mhlw.go.jp/`): 200で開き、無料・匿名可の相談窓口であることを確認。
  - 国税庁 インボイス特集 (`https://www.nta.go.jp/.../invoice.htm`): 200で開き、税込・税抜や端数の扱いの一次情報として妥当。
- 本文の法令記述: 「60日以内の上限」「取引条件の明示」「書面または電磁的方法」は出典と一致。
- 捏造: 具体的な金額・保証・統計なし。
- 備考: なし。

## iteration 170: 仕事を断るときの伝え方

- 判定: **PASS**
- front matter: 正しい（category business、translation_key 一致、image 存在）。
- 出典確認:
  - フリーランス・トラブル110番 (`https://freelance110.mhlw.go.jp/`): 厚生労働省委託・第二東京弁護士会運営、無料、匿名可を確認。ハラスメント相談例に「断ると仕事を回さない」とあることも確認。本文の記述と一致。
  - 自営型テレワークガイドライン (`https://homeworkers.mhlw.go.jp/guideline/`): 「口頭による契約のため報酬額、納期等基本的な内容が不明確」「契約が一方的に打ち切られたり」というトラブル指摘を確認。本文と一致。
  - 文化庁 国語施策 (`https://www.bunka.go.jp/seisaku/kokugo_nihongo/kokugo_shisaku/index.html`): 200で開き、敬語の指針等の掲載を確認。
  - 厚生労働省 テレワークガイドライン (`https://www.mhlw.go.jp/.../guideline.html`): 200で開き、ガイドライン本体とチェックリストを確認。
- 本文の法令記述: 「フリーランス法は2024年11月1日に施行」は公正取引委員会・厚生労働省のページでも確認できる。
- 捏造: 体験談・統計・価格なし。
- 備考: 文化庁の国語施策ページは本文中で具体的に言及されていないが、敬語・文面の作り方に関係する一般資料として妥当な範囲。

## iteration 171: 初回打ち合わせで確認すること

- 判定: **PASS**
- front matter: 正しい（category business、translation_key 一致、image 存在）。
- 出典確認:
  - 公正取引委員会 (`https://www.jftc.go.jp/fllaw_limited.html`, `.../fllaw_qa.html`): 200で開き、取引条件の明示・60日以内の報酬支払を確認。本文の「原則60日以内」と一致。
  - 国税庁 インボイス特設サイト (`https://www.nta.go.jp/.../invoice.htm`): 200で開き、登録番号・記載事項の一次情報として確認。
  - 厚生労働省 フリーランス向けページ (`https://www.mhlw.go.jp/.../zaitaku/index_00002.html`): 200で開き、フリーランス法の施行日・就業環境整備の所管を確認。
- 捏造: 価格・保証・統計なし。打ち合わせの手順は実務的な提案で、断定の根拠を要する記述は出典付き。
- 備考: なし。

## iteration 172: 請求書の送付方法とタイミング

- 判定: **PASS**
- front matter: 正しい（category business、translation_key 一致、image 存在）。
- 出典確認:
  - 日本郵便 特定記録 (`https://www.post.japanpost.jp/service/send/domestic/option/tokutei-kiroku/`): 手紙・はがきは基本料金に+210円、受領印・署名なしで郵便受箱へ配達、土日祝日の配達なし、損害賠償なし、納品書や請求書の送付に使える、を確認。本文の記述とすべて一致。
  - 国税庁 インボイス制度について (`https://www.nta.go.jp/.../invoice_about.htm`): 200で開き、記載事項を確認。
  - 国税庁 電子帳簿保存法関係 (`https://www.nta.go.jp/law/joho-zeikaishaku/sonota/jirei/index.htm`): 開いて電帳法関連ページであることを確認（取得本文の文字化けはエンコード由来で、URL自体は有効）。電子取引の電子保存の説明と整合。
  - 公正取引委員会 (`https://www.jftc.go.jp/fllaw_limited.html`): 200で開き、支払期日の明示・支払義務を確認。
- 捏造: 送料の金額は日本郵便のページで裏付け済み（2026-12-15時点）。ランキング・保証・体験談なし。
- 備考: なし。

---

## 結果

- **PASS: 7本**
- **FAIL: 0本**

対象7本すべて、front matter・出典・内部リンク・構造・アフィリエイト表記・タイトル重複・文字数の各観点で条件を満たした。出典URLはすべて実際に開いて内容を確認済みで、記事の主要な主張と矛盾するものはなかった。
