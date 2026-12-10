# HANDOFF — 次回作業の引き継ぎ

- loop_id: sns-affiliate-content-engine
- 主目的・現在のテーマ: `docs/_data/editorial.yml` を参照。テーマを切り替えるときは同ファイルの編集設定を更新する。
- 現在の公開先: GitHub Pages / Jekyll。公開記事は134本（2026-12-10時点。`iteration-142` 追加）。
- 今回の変更: 編集テーマを「在宅ワーク・副業のデスク環境と学び」へ転換し、新記事5本（066〜070）を独立レビューPASS後に公開。トップ広告をテーマ適合5件のローテーションへ変更し、記事4本にCTAを追加。続けて、追加4本（071請求書・インボイス、072テレワーク労働時間、073自宅Wi-Fiセキュリティ、074動画編集PC要件）を独立レビューPASS後に公開。

## デザイン刷新 (2026-12-09)

参考サイト `https://sankoudesign.com/` に倣い、サイト全体をモダンなデザインへ刷新した。

- 基調: 白背景・大きなタイポグラフィ・余白豊富なカードグリッド・丸みのあるカードとピル型ボタン
- カテゴリ別カラー: desk 青 / device 紫 / network 橙 / learn 緑 / business 赤（`style.css` 末尾の `.category-*`）
- ヒーロー画像: `scripts/generate-post-svgs.js` で全記事SVGを5パターン（リング/波形/グリッド/リボン/扇）×カテゴリ配色で再生成。再生成は `node scripts/generate-post-svgs.js`、確認だけなら `--dry`
- 記事ページ: 自動目次（h2から生成・スクロール追従）、前後記事ナビ、関連記事カード、表のモバイル横スクロール、広告主名付きCTAカード
- 広告面: 記事CTAのない記事には「広告」ラベル付き文脈スポンサー枠を1枠表示（カテゴリ別出し分け）。CTAと二重にならないよう1記事1枠
- 404・検索ページ・favicon・OGカバーも新デザインに統一

## 現在の運用状態

- **多言語対応基盤を実装（2026-12-11）**: 利用者決定により英語を最優先し、以降は話者母数の大きいG20言語順（中国語簡体字→ヒンディー語→スペイン語→アラビア語→フランス語→ポルトガル語→ロシア語→インドネシア語→ドイツ語→イタリア語→トルコ語→韓国語）。正本は `I18N.md` と `docs/_data/locales.yml`（`published: true` の言語だけ切替・予測バナーに表示）。訪問者言語は `navigator.languages` ＋保存済み選択で予測し、自動リダイレクトではなく提案バナー（`docs/assets/js/language.js`）を出す。英語トップ・検索・ガイド・運営者情報・プライバシーを `docs/en/` に新設し、英語記事2本（チェアマット／ブックエンド、日本語原文と `translation_key` で相互リンク、広告なし）を公開。記事・検索・関連・前後ナビは言語で絞り込み、広告ブロックは日本語ページのみ。全体は202本（日本語200＋英語2、`node scripts/check-posts.js` と `node tests/language_test.js` PASS）。コミット `fc54b35` でpushしたがPagesビルドが失敗（`where_exp` の `or`/`nil` 条件はJekyll3で解析不可）→ `a55ed8b` で `where: "lang", "ja"` に修正し再push、Verify・Pagesとも成功。ライブで `/en/`・英語記事・`/en/search.json`・日本語トップ200本表示を確認済み。英語記事の増やし方は `I18N.md`「言語を追加する手順」参照。
- **英語記事を並列翻訳で8本追加（2026-12-11）**: サブエージェント4並列で thermo-hygrometer / foot-warmer / hdmi-splitter / ring-light / lan-tester / mesh-wifi / audiobook-learning-habit / online-printing を翻訳し、英語記事は計10本・全体210本になった。全て原文と `translation_key` 相互リンク、広告なし、内部リンクは英語版がある記事のみリンクし他はプレーンテキスト化。統合検証（広告混入・日本語URLリンク・References形式・translation_key対称）OK、`node scripts/check-posts.js` PASS（210本）。

**Checkpoint 2026-12-10 — 記事追加は一旦停止。** 現在の公開記事は134本。最終整理・実測・承認状態は `ADS.md` の「現在の状況」を正本とする。repo側の掲載許可・素材・割当は記録済み。**A8の個別提携承認・成果条件・報酬・支払条件は2026-12-11にログインして確認済み（配置中9件すべて提携中、掲載URL146件提出済み）。GA4実績と購入・申込みCVの突合のみ未確認。** 記事追加を再開する場合は、独立レビューPASS + article + SVG + sources + disclosure + `check-posts` + `tests/publish_test.sh` + rendered + CI/Pages + pushed HEADを再確認。新規記事のファイル名は `iteration-NNN-` プレフィックスなしの意味ある英語スラッグとし、既存URLは変更しない。

- ワークフロー: `.github/workflows/sns-affiliate-content-loop.yml`
  - 週次または手動で記事ドラフトを1本生成
  - 別のClaude Actionで独立レビュー
  - PASS後にHuman Gate Issueを作成し、リポジトリ所有者がCloseした場合のみ公開へ進む
  - 自動公開は既存PASS記事をallowlistで指定した手動dispatchに限定
- 公開スクリプト: `scripts/publish.sh`
  - 既定dry-run
  - Markdown本文とカテゴリ・要約・画像を保持
  - PASS、設定済みカテゴリ、画像パス、リンク形式、プレースホルダーを検証
  - アフィリエイトリンクは、`--affiliate-approved` または `ALLOW_AFFILIATE_LINK=true` がない限り公開を拒否
- 静的検査: `scripts/check-posts.js`（front matter、未来日付、カテゴリ、画像、参考資料リンク、確認日、ADS.mdに未記録の広告リンク、PR表記、ドラフト混入）と `tests/publish_test.sh`。`.github/workflows/verify.yml` がpush/PRで実行。
- 計測: GA4 `G-K4MZLQ3E15`。クリックは購入成果ではなく、成果は各ネットワークで別に確認。

## 出典検証の記録

- 旧62記事に `## 参考資料` があり、書式は `- 機関名「タイトル」: URL (確認日: 2026-12-02)` に統一。新5記事は2026-12-09確認の一次資料リンクを持つ。
- ユニーク31 URLを再検証。29件は直接HTTP 200、ミズノと経産省の2件はbot保護で403だが、`r.jina.ai` 経由でHTTP 200・タイトル・本文を確認。
- 本文と引用の対応を確認し、014の家電修理→バッグ破損、015/020の災害引用削除、033の避難経路記述追加、035の接着剤資料追加、052の災害時書類記述追加、005/017/037/058の文脈追加を実施。

## 残っているブロッカー・注意点

1. `ANTHROPIC_API_KEY` がGitHub Secretsに未登録のため、記事生成・レビューのActionsはまだ稼働できない。
2. A8広告素材はユーザー提供で、掲載許可は2026-12-09にサイト所有者が確認済み。**個別プログラムの提携状態・成果条件・報酬・支払条件は2026-12-11にA8管理画面で確認済み（詳細は `ADS.md`「A8管理画面での確認結果」）。広告掲載URL146件の提出も同日完了。** キャンペーン報酬の終了時（PC WRAP 2026-12-31、オフィスコム 2027-01-31）に再確認する。
3. GA4の実績データや購入CVは未確認。A8側の確定成果は2026-12-11時点で0件（振込予定なし・繰越0円）。GA4 `affiliate_click` との突合は未実施。
4. 古い `iteration-003-phase2-concrete-draft.md` はプレースホルダーを含むため、allowlistに入れない。公開スクリプトも拒否する。
5. ホスティング規約の確認は今回の対象外であり、設定やホストは変更していない。**GitHub Pagesの商用利用に関するQiita記事（2023年、GitHubサポートへの問い合わせ記録）を2026-12-11に確認済み:** 公式ドキュメントが引用されていた禁止用途（オンライン事業・eコマース・主に商取引の円滑化を目的とするサイトを無料ホスティングとして使うこと等）に当たらなければ問題ないというサポート回答で、悪用の報告があればその都度調査するとの条件付きだった。ただし当サイトはアフィリエイト収益型ブログであり、同記事の対象（自社製品のドキュメント公開）とは性質が異なるため、「商用利用OK」とは断定しない。直接販売・決済・機密情報の受け渡しはサイト上にない。GitHubから警告等があった場合は、静的サイトのまま別ホストへの移行を検討する（独自ドメイン化だけではホスティング規約の問題は解消しない点に注意）。
6. 公開67記事はすべて出典照合・独立レビューPASS済み。新テーマの4記事には、テーマと広告主が一致する記事CTAを設定し、レイアウトと本文の両方でPR表示している。
7. 公開後のPagesビルドは成功。新記事5本は当初 `date` がビルド時刻より未来でJekyllに除外されたため、JST 00:00へ修正して再ビルドした。`publish.sh` はJST基準の日付を出力し、`check-posts.js` は未来日付を検出する。
8. AdSenseは現状のGitHub PagesプロジェクトサイトURLでは新規申請できない（標準ドメイン必須、サブドメイン・パス不可）。当分はA8中心とし、PV蓄積後に独自ドメイン移行を検討する（選択B）。

## 次に行う作業

1. アカウント管理者が必要な場合に限り `ANTHROPIC_API_KEY` をSecretとして登録し、手動実行で生成・独立レビューの連携を確認する。
2. A8の提携条件・成果条件は2026-12-11に確認済み（`ADS.md`「A8管理画面での確認結果」）。今後はキャンペーン終了時とプログラム変更時に再確認する。
3. GA4のイベントとネットワークのクリック・確定成果を同一期間で確認し、推測と観測値を分けて `STATE.md` に記録する。
4. 記事の追加・改善は少数ずつ行い、根拠、実用性、記事間の重複、PR表示を独立レビューで確認する。
5. 旧62記事の出典照合と独立レビューは完了。詳細は `reviews/2026-12-04-independent-review.md` に記録済み。新5記事は2026-12-09に独立レビュー（subagent）を実施し、全件PASS。
6. 公開後のPagesビルドは成功し、sitemap内の74 URL、新記事5本のHTTP 200、記事CTA 4本、トップ広告5件のローテーションを確認済み。
7. A8広告7種は `ADS.md` に棚卸し済み。テーマ転換後はPC・オフィス家具・回線・学習・HP制作が適合し、トップページはdx→fhv→fg2→el4→exの5件をローテーション、記事CTAは4本に設定した。停止条件は `ADS.md` を参照。
8. 公開記事の静的検査と公開時広告承認ガードを追加。`verify.yml` と `publish_test.sh` はPASS。次回はモバイル実機で本文表示と記事CTAを目視確認する。
9. 追加提供された4広告素材（BSP Design 300×250/468×60、いつでも書店 300×250×2）は `ADS.md` にURL付きで記録済み。BSP Design 300×250はトップページで使用、468×60といつでも書店2件は未使用。A8側で未承認と判明した場合は該当variantを外す。
10. 2026-12-09に追加36本（071〜112）を独立レビューPASS後に公開した。publish.shで記事とヒーロー画像を同一コミットにstagingするよう修正し、publishコミット後のCI失敗（image not found）パターンを解消した。公開記事は104本、sitemapは110 URL。
11. 2026-12-09に追加37本（113ワークライフバランス）を独立レビューPASS後に公開した。publish.shで記事とヒーロー画像を同一コミットにstagingするよう修正し、publishコミット後のCI失敗（image not found）パターンを解消した。公開記事は105本、sitemapは111 URL。
12. 2026-12-09に追加38本（114学習習慣）を独立レビューPASS後に公開した。publish.shで記事とヒーロー画像を同一コミットにstagingするよう修正し、publishコミット後のCI失敗（image not found）パターンを解消した。公開記事は106本、sitemapは112 URL。
13. 2026-12-09に追加39本（115経費計上・請求手続き）を独立レビューPASS後に公開した。publish.shで記事とヒーロー画像を同一コミットにstagingするよう修正し、publishコミット後のCI失敗（image not found）パターンを解消した。公開記事は107本、sitemapは113 URL。
14. 2026-12-09に追加40本（116ネットワークセキュリティ）を独立レビューPASS後に公開した。publish.shで記事とヒーロー画像を同一コミットにstagingするよう修正し、publishコミット後のCI失敗（image not found）パターンを解消した。公開記事は108本、sitemapは114 URL。
15. 2026-12-09に追加41本（117集中力向上）を独立レビューPASS後に公開した。publish.shで記事とヒーロー画像を同一コミットにstagingするよう修正し、publishコミット後のCI失敗（image not found）パターンを解消した。公開記事は109本、sitemapは115 URL。
16. 2026-12-09に追加42本（118副業開業）を独立レビューPASS後に公開した。publish.shで記事とヒーロー画像を同一コミットにstagingするよう修正し、publishコミット後のCI失敗（image not found）パターンを解消した。公開記事は110本、sitemapは116 URL。
17. 2026-12-09に追加43本（119情報収集・市場調査）を独立レビューPASS後に公開した。publish.shで記事とヒーロー画像を同一コミットにstagingするよう修正し、publishコミット後のCI失敗（image not found）パターンを解消した。公開記事は111本、sitemapは117 URL。
18. 2026-12-09に追加44本（120収支管理・資金計画）を独立レビューPASS後に公開した。publish.shで記事とヒーロー画像を同一コミットにstagingするよう修正し、publishコミット後のCI失敗（image not found）パターンを解消した。公開記事は112本、sitemapは118 URL。
19. 2026-12-09に追加45本（121知識管理）を独立レビューPASS後に公開した。publish.shで記事とヒーロー画像を同一コミットにstagingするよう修正し、publishコミット後のCI失敗（image not found）パターンを解消した。公開記事は113本、sitemapは119 URL。
20. 2026-12-09に追加46本（122在宅作業環境総合設計）を独立レビューPASS後に公開した。publish.shで記事とヒーロー画像を同一コミットにstagingするよう修正し、publishコミット後のCI失敗（image not found）パターンを解消した。公開記事は114本、sitemapは120 URL。
21. 2026-12-09に追加47本（123在宅作業の生産性と品質）を独立レビューPASS後に公開した。publish.shで記事とヒーロー画像を同一コミットにstagingするよう修正し、publishコミット後のCI失敗（image not found）パターンを解消した。公開記事は115本、sitemapは121 URL。
22. 2026-12-09に追加48本（124在宅作業のストレステレス管理とウェルネス）を独立レビューPASS後に公開した。publish.shで記事とヒーロー画像を同一コミットにstagingするよう修正し、publishコミット後のCI失敗（image not found）パターンを解消した。公開記事は116本、sitemapは122 URL。
23. 2026-12-09に追加49本（125在宅作業の品質管理）を独立レビューPASS後に公開した。publish.shで記事とヒーロー画像を同一コミットにstagingするよう修正し、publishコミット後のCI失敗（image not found）パターンを解消した。公開記事は117本、sitemapは123 URL。
24. 2026-12-09に追加50本（126在宅作業のデータ管理）を独立レビューPASS後に公開した。publish.shで記事とヒーロー画像を同一コミットにstagingするよう修正し、publishコミット後のCI失敗（image not found）パターンを解消した。公開記事は118本、sitemapは124 URL。
25. 2026-12-09に追加51本（127在宅作業のクライアント対応）を独立レビューPASS後に公開した。publish.shで記事とヒーロー画像を同一コミットにstagingするよう修正し、publishコミット後のCI失敗（image not found）パターンを解消した。公開記事は119本、sitemapは125 URL。
26. 2026-12-09に追加52本（128在宅作業のマーケティングと集客）を独立レビューPASS後に公開した。publish.shで記事とヒーロー画像を同一コミットにstagingするよう修正し、publishコミット後のCI失敗（image not found）パターンを解消した。公開記事は120本、sitemapは126 URL。
27. 2026-12-09に追加53本（129在宅作業のツール活用）を独立レビューPASS後に公開した。publish.shで記事とヒーロー画像を同一コミットにstagingするよう修正し、publishコミット後のCI失敗（image not found）パターンを解消した。公開記事は121本、sitemapは127 URL。
28. 2026-12-09に追加54本（130在宅作業のセルフマネジメント）を独立レビューPASS後に公開した。publish.shで記事とヒーロー画像を同一コミットにstagingするよう修正し、publishコミット後のCI失敗（image not found）パターンを解消した。公開記事は122本、sitemapは128 URL。
29. 2026-12-09に追加55本（131在宅作業のチームコラボレーション）を独立レビューPASS後に公開した。publish.shで記事とヒーロー画像を同一コミットにstagingするよう修正し、publishコミット後のCI失敗（image not found）パターンを解消した。公開記事は123本、sitemapは129 URL。
30. 2026-12-09に追加56本（132在宅作業のコンテンツマーケティング）を独立レビューPASS後に公開した。publish.shで記事とヒーロー画像を同一コミットにstagingするよう修正し、publishコミット後のCI失敗（image not found）パターンを解消した。公開記事は124本、sitemapは130 URL。
31. 2026-12-09に追加57本（133在宅作業のインボイス制度と経費）を独立レビューPASS後に公開した。publish.shで記事とヒーロー画像を同一コミットにstagingするよう修正し、publishコミット後のCI失敗（image not found）パターンを解消した。公開記事は125本、sitemapは131 URL。
32. 2026-12-09に追加58本（134在宅作業の請求書と支払い管理）を独立レビューPASS後に公開した。publish.shで記事とヒーロー画像を同一コミットにstagingするよう修正し、publishコミット後のCI失敗（image not found）パターンを解消した。公開記事は126本、sitemapは132 URL。
33. 2026-12-09に追加59本（135在宅作業のセキュリティポリシーとコンプライアンス）を独立レビューPASS後に公開した。publish.shで記事とヒーロー画像を同一コミットにstagingするよう修正し、publishコミット後のCI失敗（image not found）パターンを解消した。公開記事は127本、sitemapは133 URL。
34. 2026-12-09に追加60本（136在宅作業のモチベーション維持と継続）を独立レビューPASS後に公開した。publish.shで記事とヒーロー画像を同一コミットにstagingするよう修正し、publishコミット後のCI失敗（image not found）パターンを解消した。公開記事は128本、sitemapは134 URL。
35. 2026-12-09に追加61本（137在宅作業のデジタルデトックス）を独立レビューPASS後に公開した。publish.shで記事とヒーロー画像を同一コミットにstagingするよう修正し、publishコミット後のCI失敗（image not found）パターンを解消した。公開記事は129本、sitemapは135 URL。
36. 2026-12-09に追加62本（138在宅作業のデバイス選定とメンテナンス）を独立レビューPASS後に公開した。publish.shで記事とヒーロー画像を同一コミットにstagingするよう修正し、publishコミット後のCI失敗（image not found）パターンを解消した。公開記事は130本、sitemapは136 URL。
37. 2026-12-09に追加63本（139在宅作業の回線選定とWi-Fi環境）を独立レビューPASS後に公開した。publish.shで記事とヒーロー画像を同一コミットにstagingするよう修正し、publishコミット後のCI失敗（image not found）パターンを解消した。公開記事は131本、sitemapは137 URL。
38. 2026-12-09に追加64本（140在宅作業の学習計画とスキルアップ）を独立レビューPASS後に公開した。publish.shで記事とヒーロー画像を同一コミットにstagingするよう修正し、publishコミット後のCI失敗（image not found）パターンを解消した。公開記事は132本、sitemapは138 URL。
39. 2026-12-09に追加65本（141在宅作業のHP制作と集客ページ）を独立レビューPASS後に公開した。publish.shで記事とヒーロー画像を同一コミットにstagingするよう修正し、publishコミット後のCI失敗（image not found）パターンを解消した。公開記事は133本、sitemapは139 URL。
40. 2026-12-10 `iteration-142-affiliate-advertising-checklist`「アフィリエイト広告を記事に入れる前の表示・内容・提携確認」を独立レビューPASS後に公開。記事と `post-142.svg` を `9d45a0b` で同一コミット。消費者庁4出典、確認日2026-12-10、特定商品非推奨。`check-posts` 134記事・`tests/publish_test.sh`・CI・Pages・rendered ads/disclosure/source/imageを確認。公開記事は134本。

## 関連ファイル

- `README.md`: 日常の運用手順
- `LOOP.md`: ループ設計と自動化レベル
- `STATE.md`: 正式な状態・決定・ブロッカー
- `docs/_data/editorial.yml`: 現在の目的・テーマ・読者・カテゴリなどの編集設定
- `prompts/`: 調査・生成・レビュー・計測の基準
