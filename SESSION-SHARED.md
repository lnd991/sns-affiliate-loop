# SESSION-SHARED — セッション間情報共有（直近更新1,000本の再読み込み結果）

- 生成: 2026-12-20T07:25:22.845Z（JST）
- 目的: セッション間の情報共有。優先度上位15言語（rollout_priority ≤ 15）のMDファイルのうち、**直近更新された1,000本**を再読み込みし、現在状態を集計した。
- 使い方: どちらのセッションも作業開始前に本ファイルを確認し、作業後は該当セクションを更新する。

## 現在の広告方針（全セッション共通・2026-12-20確定）

- 外国語記事にも広告（affiliate フィールド）を入れる。並行セッションの一括付与キャンペーンはこの方針の実施。
- 開示は本文中の文言ではなく、UI `ad_promotion` 文字列＋CTA/スポンサー枠で表示する（check-posts の本文開示要件は削除済み）。
- `affiliate_link` は ADS.md 登録済みであること（stub 言語の壊れた検索URL4種は未登録・並行セッションの修正待ち）。

## 再読み込み1,000本の状態（言語別）

| 言語 | 優先度 | スキャン | affiliate付き | リンク付き | マージ破損 | 誤注記残 |
|---|---|---|---|---|---|---|
| en | 1 | 2 | 2 | 2 | 0 | 0 |
| zh-CN | 2 | 135 | 135 | 135 | 0 | 0 |
| hi | 3 | 200 | 200 | 200 | 0 | 0 |
| es | 4 | 1 | 1 | 1 | 0 | 0 |
| ar | 5 | 1 | 1 | 1 | 0 | 0 |
| fr | 6 | 1 | 1 | 1 | 0 | 0 |
| ru | 8 | 26 | 26 | 26 | 0 | 0 |
| id | 9 | 26 | 26 | 26 | 0 | 0 |
| de | 10 | 1 | 1 | 1 | 0 | 0 |
| it | 11 | 26 | 26 | 26 | 0 | 0 |
| tr | 12 | 375 | 375 | 375 | 0 | 5 |
| ko | 13 | 204 | 204 | 204 | 0 | 7 |
| ur | 14 | 1 | 1 | 1 | 0 | 0 |
| bn | 15 | 1 | 1 | 1 | 0 | 0 |
| **計** | | **1000** | **1000** | **1000** | **0** | **12** |

## セッション間で共有すべき重要事項

1. **500本完成edition（ちょうど500）**: tr・am・zh-TW・tl・ne・zh・ko・hi・vi・th の10言語＋既存の en・id・it・ru。W1〜W3 完了。
2. **front matter マージ破損の修復ツール**: `scripts/fix-merged-frontmatter.js`（image行とaffiliate行の改行欠落を修復・冪等）。 bulk編集の後には必ず実行すること。
3. **本文中の開示文は廃止**: 旧「非含有」注記・暫定開示文は削除済み（1,970スポット）。新規記事にも本文開示を書かない（UIが表示する）。
4. **pt-BR は保留中**（300/500・ユーザー指示）。着手時はユーザー確認を取ること。
5. **stub 言語（cs・he・ms・nl・sv・uk）**: 並行セッションが作成中（100本×6）。残問題 ~1,500件はこちらの WIP。
6. **壊れた検索URL4種**（Rakuten/moshimo/Amazon の二重エンコード検索語）は ADS.md 未登録のまま — 並行セッションの修正待ち。

## 検出された要対応ファイル（12件）

- stale non-affiliate notice: 2026-12-17-telework-population-rate-2026-ko.md
- stale non-affiliate notice: 2026-12-13-ai-tool-migration-checklist-ko.md
- stale non-affiliate notice: 2026-12-13-ai-training-design-checklist-ko.md
- stale non-affiliate notice: 2026-12-13-ai-accessibility-work-checklist-ko.md
- stale non-affiliate notice: 2026-12-13-ai-agent-delegation-checklist-ko.md
- stale non-affiliate notice: 2026-12-13-ai-ai-tool-terms-review-checklist-ko.md
- stale non-affiliate notice: 2026-12-15-iteration-175-business-reissue-invoice-ko.md
- stale non-affiliate notice: 2026-12-11-monitor-cleaner-checklist-tr.md
- stale non-affiliate notice: 2026-12-11-monitor-checklist-tr.md
- stale non-affiliate notice: 2026-12-11-minutes-checklist-tr.md
- stale non-affiliate notice: 2026-12-11-memo-stand-checklist-tr.md
- stale non-affiliate notice: 2026-12-11-masking-film-tape-checklist-tr.md

## SEO / GSC インデックス登録状況（2026-12-20）

- 2026-12-20にGSC URL検査からインデックス登録リクエストを11件実施（クオータ上限に到達）
- 言語トップページ6件: /it/, /tr/, /ko/, /ur/, /bn/, /am/
- 言語別RSSフィード5件: /ar/feed.xml, /fr/feed.xml, /pt-br/feed.xml, /ru/feed.xml, /id/feed.xml
- 全11件「インデックス登録をリクエスト済み」を確認
- 残り対象: RSSフィード7件 + 言語別カテゴリーページ77件 = 84件
- 次回リセット: 日本時間夕方17時頃（1日約11件）
- プロパティ: https://lnd991.github.io/sns-affiliate-loop/（メインサイト、分割不要）

## 2026-12-20 セッション更新（サイト修復・リンク切れ・カウンター対応）

- 更新時刻: 2026-12-20T16:26:06+09:00
- 実施内容:
  1. **外部リンク切れ109件を修正**（全13,700記事から外部URL 2,253件を抽出してGET検証）: デジタル庁ガイドライン旧URL 404→現行 administrative_procedures_online（73本・92b1d0598）／総務省 kenkou/iccard 404→joho_tsusin/telework（29本・cb3277fce）／METI経営ガイドラインPDF 404→mng_guide.html（15本・a301471ad）／賃金構造・雇用均等・IPA・Microsoft・電波ポータルほか16URL（0c7e43b45）。
  2. **もしも広告リンク a_id=5987843 は無効**（実ブラウザで「無効な広告リンク」画面を確認）→ 動作確認済みの楽天af（\hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=\）へ全置換（約650ファイル・44ff57ee1）。**上記「壊れた検索URL4件」の対応はこれで完了**。
  3. **frontmatter YAML破損を修復**: 制御文字除去190本＋閉じquote欠け・コロン混入値701本（fix_yaml.py・fix_links2.py）。ゴミファイル \docs/_posts/.md\（3.7MB）を削除。これでファントム記事（title無し・lang無しでja誤カウントされるもの）は解消。
  4. **jaカウンター恒久対策**: index.html / search.html / search.json / llms.txt を \where: \"lang\", \"ja\" | where_exp: \"post\", \"post.title != nil\"\ に変更（e92a45352）。**注意: Jekyll 3.10（GH Pages）の where_exp は括弧・or/and 非対応（parse_conditionは単一比較のみ）— ローカルRuby/Liquid 4.0.4で検証済み。or/and を書くと \"Expected end_of_string but found id\" でビルド死**。
  5. **デプロイ凍結の解消**: 旧workflowのdebounceが「新push検知→スキップ→**成功扱い**」で、昨日朝からサイト内容が更新されていなかった（ジョブログにBuild/Upload/Deployステップが無いことで判明）。debounceを廃止し concurrency cancel-in-progress に一本化（f207fadaa）。
  6. **サイト反映完了**: 14:47 JSTにビルド成功（53分56秒・キャッシュ保存済み）。**カウンター 2,627 → 2,160** に正常化、リンク切れ修正も反映確認済み（STATE.md 詳細記録）。
  7. 別件: TikTokへmarket系ショート11本・IGリール1本を手動投稿（キャプション付き・誰でも公開）。