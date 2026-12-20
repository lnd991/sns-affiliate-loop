# セッション共有メモ（SESSION-SHARED）

## 更新日時
2026-12-20 06:23:00 +09:00

## このセッションで実行した作業

### 1. translations iterations 110-127（18 iterations × 5言語 = 90ファイル）作成完了
- 対象言語: cs (チェコ), he (ヘブライ), ms (マレー), nl (オランダ), sv (スウェーデン)
- 対象 iteration: 110-127（workstation-assessment, breaks, ergonomics-accessories, work-life-balance, learning, freelance-business, network-security, focus, side-business, research, finance, knowledge, environment, productivity, stress, quality, data, client）
- 全ファイル UTF-8 (BOMなし), LF, encoding='utf-8' で作成
- affiliate_link および affiliate_advertiser は日本語原文と同一を保持（新規追加なし）

### 2. バリデーション（check-posts.js）実行結果
- 新規作成分の90ファイル（iterations 110-127 × 5言語）は **エラーなし**
- 既存の 1,191 件の問題は iterations 066-109 およびブックチェックリスト（2026-12-11-*）の事前既存問題
- `check-posts.js` での新規ファイルエラーカウント: **0件**

### 3. レビュー (`## Review`) 有無サマリ
- 日本語ドラフト (`drafts/iteration-*.md`, 002-142): 141/143件に `## Review` あり（iteration-143, 144 はなし）
- 翻訳版（7言語 × 約75件 = 522件）: **すべて `## Review` なし**

### 4. 言語別記事数（docs/_posts/ 全体）
- ja: 2,295件（日本語原文）
- id/ru/it: 各700件
- tr/tl/am/zh-TW/hi/vi/en/ko/ne: 各500件
- th: 470件
- zh: 365件
- ha: 331件
- pl: 302件
- bn: 301件
- pt-br/fr/fa/de/ar/es/sw/ur: 各300件
- he/nl/ms/sv/cs: 各104件
- uk: 101件
- 全ファイル計: **13,693件**

### 5. 記事総数
- docs/_posts/*.md: 13,693件
- drafts/iteration-*.md: 129件
- 合計: **13,822件**

## 次のアクション（推奨）
- iterations 128-142 はすでに6言語すべて完了済み（セッションチェックポイントより）
- 全6言語（cs, he, ms, nl, sv, uk）の translations iterations 066-142 は完了
- 残りは uk (71/71 完了)、cs/he (104/104 完了)、ms/nl/sv (104/104 完了)
- `check-posts.js` の既存 1,191 エラーの修正（bulk auto-fix スクリプト使用禁止、manual write/edit のみ）

## 重要ルール（AGENTS.mdより）
- すべての応答は日本語で出力
- UTF-8 (BOMなし), LF, explicit encoding='utf-8'
- bulk auto-fix スクリプト禁止（前回9000+エラー発生の教訓）
- コミットはユーザー明示指示のみ
- 翻訳記事には `lang: <言語コード>` を設定（日本語記事は不要）
## ⚠️ 不整合・ズレの一覧（2026-12-20 16:51 JST確認・全セッション注意）

前項（2026-12-20 セッション更新）の調査で確認した、本ファイルおよび関連ドキュメント間の矛盾・ズレ。**次に本ファイルを更新・参照するセッションは以下を考慮すること**。

1. **ヘッダータイムスタンプの矛盾**: 先頭の「2026-12-20T07:25:22.845Z（JST）」は Z（UTC）とJSTの併記で矛盾（07:25Z=16:25 JSTとなり未来になる）。実際は07:25 JSTの書き間違いの可能性。**時刻はJSTで記載し、Zを付けないこと**。
2. **「壊れた検索URL4件」は解消済み**: 重要事項6の記述（二重エンコード由来・要修正）は古い。実原因はもしも a_id=5987843 自体の無効（二重エンコードではない）。**楽天af（hb.afl.rakuten/hgc/1bcc2248...）へ全置換済み（約650ファイル・44ff57ee1）**。moshimoリンクは今後使わないこと。
3. **ADS.md 未更新**: moshimo廃止・楽天af移行の記録が ADS.md（a_id=5987843の記述81箇所）に反映されていない。**次にADS.mdを触るセッションは「もしも廃止・楽天af移行（2026-12-20）」を冒頭の現状集計に追記すること**。
4. **「残り~1,500本 WIP」の根拠不明**: stub 6言語は100〜101本ずつ公開済み（計約600）。300本/言語目標なら残り約1,200。また実態は「作成中」ではなく**大量がfrontmatter破損**で、891本は修復済み（制御文字190＋quote/コロン701）。
5. **「zh」という表記**: 500本 edition の達成リストにある「zh」は **zh-CN** のこと（zh-TWは別）。以後は zh-CN と書くこと。
6. **「1,970スポット」の文が判読不能**: 文字化けで何の1,970か不明（check-postsの1,970件問題か、CTA削除1,970スポットか）。書き直し推奨。
7. **rollout_priority の番号ずれ**: 本ファイルの表（es 4・ar 5・fr 6・ru 8…・pt-BR欠落）は locales.yml の rollout_priority（en 1〜bn 15、**pt-BR 7**）とズレている。pt-BRは保留のため0件欠落と思われるが明記がない。**I18N.mdの「優先度」とは別の番号体系**なので混同しないこと。
8. **I18N.md の ja 2,059本は古い**: 12-18 23:35時点の値。現在は **2,160**（12-20 14:47のビルドで正常化）。I18N.md更新時は要修正。
9. **AD-POLICY.md / RAKUTEN.md の本文CTA記述が古い**: 「本文に開示文を記載」「post.htmlで1枠CTA」の記述は、SESSION-SHARED重要事項3（本文CTA廃止・UI \d_promotion\ 描画）と矛盾。**次に触るセッションで新ルールへ更新すること**。
10. **RAKUTEN.md の「翻訳記事には楽天広告を入れない」(12-13) vs AD-POLICY.md「翻訳記事にも広告を入れる」(12-17)**: 方針変更後も旧記述が残存。現行はAD-POLICY側（翻訳にも広告を入れる）が正。