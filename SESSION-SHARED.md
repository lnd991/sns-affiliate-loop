# セッション共有メモ（SESSION-SHARED）

## 更新日時
2026-12-29 09:00:00 +09:00

## サイト全体チェック修正 完遂（2026-12-29 セッション）

サイト全体チェックで指摘された問題の修正一式（未コミット分はコミット済み扱いにする前にローカルJekyllビルド＋check-links.pyで検証）。

- **posts_index 完全正常化**: 2段ソートバグ修正（日付降順が崩れる重大バグ）、言語サフィックス付きファイル名の lang 推定、permalink 正規化（ハイフン日付 254本修正）、URL重複 0、全言語日付降順。pt-br（小文字）と pt-BR を統合（head 900→3000 文字拡大で lang 検出漏れ解消）
- **lang-switch.html**: 相手ページ不在時はその言語トップへフォールバック
- **category.html**: nav/footer/統計/広告を ui 辞書化、実在＋記事1本以上のカテゴリーだけリンク、不足82ページ生成・空6ページ削除、全言語 remaining problems: 0
- **31言語に categories/index.md 新設**（/en/categories/ 等の404解消）
- **トップページ軽量化**: 全32言語で記事カードは先頭12件のみ HTML 出力、残りは `home-pagination.js`（新規）が search.json から読み込み。`?page=N` を history.pushState で管理
- **fa/sw feed.xml 新設**（ar 複製・言語コード書換）
- **scripts/check-links.py 新規＋deploy.yml 組み込み**（ビルド直後に全内部リンク検査、壊れリンクで非ゼロ終了）
- **_posts 整理**: サブディレクトリ（2026-12-11/2026-12-12/32）を解消。33本重複削除・6本（tr）はトップへ移動・5本（ha・日本語本文だったもの）は翻訳版で上書き修復
- **破損 front matter 11本修復**（pt-br 9本は末尾 ``` を --- に、ar 1本は title/description 再生成、zh-CN 1本は FM 閉じ修復）
- **341本の未追跡翻訳ドラフトに lang+permalink 補完**（fr153/ko88/pt-br51/hi49・全て同key重複なしの新規翻訳）
- **Cookie抽出スクリプト5本を git 管理から退避**: `check_session_cookies.py`・`debug_cookies.py`・`debug_decrypt.py`・`decrypt_brave_cookies.py`・`extract_brave_cookies.py` → `C:\Users\chi\Documents\private-scripts\`（※git履歴には残るため必要なら履歴除去を検討）
- **トルコ語6本・tr サブディレクトリ6本を公開化**（tr 709本に）

次のアクション: ローカルJekyllビルド完了後 `python scripts/check-links.py` を実行して壊れリンクを実測 → コミット＆プッシュ。

## 動画生成ルール（共通・必読 / 2026-12-23 記録）

動画を作るセッションは必ずこのルールに従うこと。別セッションで作った動画のデザインが微妙に違う事故があったため共有する。

- **正本パイプライン**: OpenMontage Remotion の `ExplainerVertical`（簡易パイプラインは使わない）。スクリプトは `C:\Users\chi\Downloads\blog-videos\scripts\`:
  - `build_guide_batch.py` … 動画仕様（short_spec / long_spec / build_video）
  - `build_missing_videos.py` … 動画が無い記事の追記生成（既存マニフェスト保持）
  - `render_queue.py` / `render_all.ps1` … 5本ずつ連続レンダリング
- **マニフェスト** `guide_render_manifest.json` は**追記で管理**（上書きしない）。既存動画は再生成しない
- **キャラクター**: マスコット23種（動物20＋ロボット・人間・AI）。1動画2体まで・大きめ（scale 1.42）。喜怒哀楽・振り向き・まばたきの動きあり
- **背景**: 1動画1枚（動画ごとに変える）。**BGM**も動画ごとにバリエーション
- **字幕**: 元記事テキストのまま（切り詰めない・誤字脱字のみ修正）。自然な文節で改行
- **レイアウト**: 頭上吹き出し＋字幕は少し上（bottomOffset 720〜760）
- **BGMの `src`** は `public/` 直下の `bgm-*.wav`（サブフォルダに入れると MediaError）
- **レンダリング**: `npx remotion render ExplainerVertical <out> --props=<json> --gl=angle --hardware-acceleration if-possible --overwrite`（1本ずつ）。出力は `OpenMontage\projects\blog-videos\<slug>\<slug>_final.mp4`
- **アップロード順**: YouTube → TikTok → Instagram（TT/IGは実ブラウザ）。投稿したら在庫から除外
- **縦型は3分以内**: YouTubeのショート上限。超過すると通常動画扱いになるため、`build_guide_batch.py` は180秒超で警告し、マニフェストに `over_short_limit: true` を記録する（2026-12-23追加）
- 記事は**新しい順**に動画化する（2026-12-23 ユーザー指示）
- **エンディングのモーション（2026-12-25 ユーザー指示・次回制作から）**: 動画の最後でキャラクターが手を振る（wave）または一礼（bow）する感じにすること。現在は静止表示のエンディングカードのみのため、制作前に Remotion 側（`PresenterMascot.tsx`）へ wave/bow モーションを追加し、最終シーンの presenter overlay に適用すること


## en パリティ完全化 完遂（2026-12-21 00:46・W1〜W3担当セッション）

- **9言語が en 500キーを完全カバー**: hi・tr・am・ko・zh-CN・vi・th・ne・tl・zh-TW（tr 540・am 535・ko 519・他 501〜504 = en全キー＋ボーナス維持・**削除なし**）。コミット `67e108cfb`・`5edf5d130`。
- **check-posts: サイト全体（14,041記事）で問題 0**。
- 修復した並行事故: tr ワーカーが既存5本に旧「非含有」注記を再追記（`3bd343930` で削除）、ko の破損スタブ多数（空白化けタイトル・日本語残留・permalink 欠落55本）を書き直し・補完、am の baseurl 欠落リンク7本。
- **plan-remaining.js を修正**: translation_key の引用符付き（`"key"`）を正しく照合するように（ko は引用符付き慣習が混在）。
- サイト全体 14,041記事（ja 2,160 / 外国語 11,881）。500本以上の言語 15言語＋完全パリティ 9言語。

## pt-BR 500本完遂（2026-12-20 22:33・W1〜W3担当セッション）

- **pt-BR: 300 → ちょうど500本**（+200本・5並列ワーカー・コミット `4f8dc55d1`・push済み）。サイト全体 **13,907記事**。
- 新方針どおり: affiliate フィールドは ja 原文からコピー（ADS.md登録済みリンク）、本文中の開示文は書かない（UI `ad_promotion` が表示）。
- 表記は既存慣習に統一: アクセント付きポルトガル語・`## Referências` 見出し（当初無アクセントで作った80本→120本を書き直し済み）。
- check-posts: **pt-BR 0問題**（ja URLリンク0・文字化け0・開示文0）。
- 教訓: PowerShell の無BOM UTF-8 置換スクリプトは CP932 誤読で文字化けする → 言語ファイル書き直しは必ず write ツール直書きで。

## check-posts.js エラー完全解消（2026-12-20 完了）

**1,528件 → 0件**（完走）。訳注: 翻訳セッションによる全エラー修正の内訳:

1. **ADS.md 登録（539件解消）**: もしも→楽天af移行に伴う未登録URL 90件（二重エンコード検索語を含む）を新セクション「2026-12-20 楽天アフィリエイト（hb.afl.rakuten・もしも廃止に伴う検索リンク一括登録）」として登録。検索語の文字化け（シュュュ等）は現状のまま登録・実データ修正は別途
2. **ms/nl checked-date 文言修正（246件解消・123ファイル）**: `(disemak:`→`(semak pada:`、`(gecontroleerd:`→`(gecontroleerd op:`（check-posts.js の期待パターンに合わせた）
3. **internal link baseurl 付与（356件解消・113ファイル）**: `](/uk/`等→`](/sns-affiliate-loop/uk/`等
4. **broken link 修正（29件解消）**: uk 14ファイルの permalink `12-09`→`12/09` 破損修正、存在しない記事へのリンク9本はプレーンテキスト化、141リンク日付 12/09→12/10 修正（5ファイル）
5. **iteration 再翻訳（~20件解消・8ファイル）**: uk 136-140、ms/nl/sv 128 は `[translation pending]`+mojibake スタブだったため ja ドラフトから全訳
6. **checklist 再翻訳（180ファイル）**: 2026-12-11-* の 30 slug × 6言語（cs/he/ms/nl/sv/uk）を全訳（mojibake+no-sources 解消）

### 発見された重要事項
- **checker を通過する文字化けが存在**: iteration-128-ms 等は checker の mojibake パターン（FFFD/PUA/半角カナ等）に引っかからない「繧ｪ繝ｳ繝ｩ繧､繝ｳ」型の文字化けだった。checker の検出パターン拡張を検討すること
- **uk ファイルの permalink 破損**: `/uk/2026/12-09/`（日付区切りがハイフン）が14ファイルにあり、これが broken link の原因だった
- 翻訳に使用した手順・チェックリスト詳細はセッション記録参照

## iteration-142 修正（2026-12-20 完了）

### 判明した実態
- iteration-142 は `2026-12-10-` プレフィックスで**全31言語すでに公開済み**だった（ドラフトの公開日は 2026-12-10）
- チェックポイントの「Articles 136-142 pending」は誤り。136-141 も 142 もすべて公開済み

### 修正した問題
1. **affiliate_link の URL 破損（cs, he, ms, nl, sv の5ファイル）**
   - 正: `https://www.amazon.co.jp/s?k=%E3%82%A2%E3%83%95%E3%82%A3%E3%83%AA%E3%82%A8%E3%82%A4%E3%83%88&tag=loopbg-22`
   - cs は `%E3%82%A3`→`%E3%83%A3`、he/ms/nl/sv は `%E3%82%A3`→`%E3%83%95` のタイポで ADS.md 未登録扱いになっていた
   - edit ツールで URL を正しい値に修正済み
2. **uk ファイル完全再翻訳**
   - `[translation pending: uk]` + mojibake + 参考資料セクション欠落だったため、公開済み ja 原文（2026-12-10 版・`## 1.`〜`## 4.` 見出し構成）からウクライナ語に全訳して書き直し
   - affiliate_link / affiliate_advertiser（Amazon）は ja 原文と同一を保持

### 削除した重複ファイル
- 2026-12-09-iteration-142-*（cs/he/ms/nl/sv/uk）6件：日付違いの重複のため削除

### バリデーション結果
- `node scripts/check-posts.js` で iteration-142 関エラー: **0件**

## 並行セッションの活動に注意（2026-12-20 17:36 時点）
- 別セッションが同リポジトリで作業中の形跡：`2026-12-12-*-zh-TW.md` 等が本日 10:42 に更新、`2026-12-18-ups-checklist*.md` が 02:31 に作成
- check-posts.js の全体エラー数が 1191 → 1528 に変動したのは、並行セッションによる新規ファイル追記が原因（iteration-142 修正の影響ではない）
- 同時編集の競合に注意すること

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

## 本セッション（2026-12-20）の重要事項

### 1. リポジトリ最新化＆コミット・push（完了）
- `git pull origin main` で並行セッションの変更（`d841d85f` batch 2・40本等）を取り込み済み
- 新規 ja 記事 **28本**＋ヒーローSVG **23件**をコミット（`0d423fcb`：feat: add 28 new ja articles (batch 3 toward 1800)）
- `push origin main` 完了 → `origin/main` とローカル `main` は同期済み
- 未コミットの他セッション作業ファイル（多言語翻訳md・feed.xml・ルート直下のスクリプト等）は触らず未追跡のまま維持

### 2. 検証結果（すべて PASS）
- `node scripts/check-posts.js`: 全 **5,410本** PASS
- `node scripts/check-duplicates.js`: 重複ペア 0（類似度0.85以上なし）
- `node scripts/check-translations.js`: 全 **1,711グループ** PASS

### 3. 優先度上位MDファイルの全文再読み込み（完了）
- STATE.md（438行）、HANDOFF.md（285行）、I18N.md（127行）、SNS_INFO.md、FA-STATUS.md、SEO_INDEX_CHECK.md、LANGUAGE-PLAN.md、README.md を読み込み
- docs/_posts は **13,686本** を把握（最新更新は zh-TW 記事群・12/20 10:42）

### 4. 次回セッションへの注意
- 現在ワークディレクトリに未コミット変更がある（他セッション作業中ファイル）。push 前に `git status --short` で確認し、他セッションファイルを巻き込まないこと（`git add -A` 禁止）
- Jekyll 3.10 では `where_exp` に括弧・or/and を書くとビルド死。push 前のローカルLiquid検証を継続

## SEO / GSC インデックス登録状況（2026-12-20 2回目）

- 2026-12-20にGSC URL検査からインデックス登録リクエストを11件実施（クオータ上限に到達）
- 言語別RSSフィード7件: /de/feed.xml, /it/feed.xml, /tr/feed.xml, /ko/feed.xml, /ur/feed.xml, /bn/feed.xml, /am/feed.xml
- 言語別カテゴリーページ4件（英語）: /en/categories/desk/, /en/categories/device/, /en/categories/network/, /en/categories/learn/
- 全11件「インデックス登録をリクエスト済み」を確認
- 残り対象: 言語別カテゴリーページ74件（英語残り5件 + 他言語69件）
- 次回リセット: 日本時間夕方17時頃（1日約11件）
- プロパティ: https://lnd991.github.io/sns-affiliate-loop/（メインサイト、分割不要）

## 【復元】2026-12-20 セッション追記（動画テスト制作・リポジトリ調査）

※翻訳セッション（17:36の上書きで一時消えたため、git HEAD `e79aec6a6` から復元。16:40 JST時点の記録）

- **本セッションの動画は研究・検証目的。アップロード（YouTube/TikTok/Instagram等への投稿）は一切行っていない。PRODUCTION_LOG.md等の台帳にも未反映**（ユーザー指示）。
- 実施内容:
  1. **GPT-6.3 Astra用リポジトリ情報を3ファイルに記録**（すべてCドライブ保存・他セッション参照可）:
     - `loop/GPT-6.3-Astra-repositories.md` — 25リポジトリ（Codex/Skills/Superpowers/Context7/Playwright MCP/Serena/Repomix/MarkItDown/Stickman Video Director 等）
     - `loop/GPT-6.3-Astra-open-source-repos.md` — 19リポジトリ（motion-design-skill/Motion/Remotion Skills/Blender/Three.js/GSAP/Manim/Lottie/librosa/WhisperX 等、anatomy-reveal のURL要確認）
     - `loop/GPT-6.3-Astra-video-repair-tools.md` — 11ツール（LosslessCut/Subtitle Edit/Audacity/Whisper/Video2X/PySceneDetect/HandBrake/Audio Studio MCP 等）
  2. **Stickman Video Director 調査**: `doorlessai/stickman-video-director`（12.6k★）を `loop/stickman-video-director\` にクローン済み。中身は AIエージェント向けスキル定義（SKILL.md）で単体実行不可。OpenCodeでの試作は中止（ユーザー指示）。ディレクトリは残置。
  3. **技術知見（他セッション参照）**:
     - PowerShellは `&&` 不可・cp932コンソール出力で日本語が文字化け（ファイル自体はUTF-8で正しく保存される）・長いコマンドは `cmd /c <batファイル>` 経由が確実。
     - **SESSION-SHARED.md は並行セッション同時編集で追記が上書きされることがある**（実際に1回消えた）→ 作業後に自セッションの追記が残っているか確認すること。
  5. **日本語記事 優先読み込みインデックス TOP1000 を作成**（ユーザー指示）:
     - `loop/md_top1000_index.md` / `.json` — docs/_posts の日本語記事から日付が新しい順に1000件（内訳: device 193 / ai 167 / desk 167 / learn 156 / business 135 / network 84 / market 58 / apps 40）。生成スクリプト `loop/reload_md_top1000.py` 同梱。
  6. **Rドライブ**: 本セッションの動画制作ではRドライブにファイルを一切作成しておらず、削除すべき不要ファイルなし。成果物はすべてCドライブ保管済み（AGENTS.mdのR:運用方針どおり）。

## 【復元】⚠️ 不整合・ズレの一覧（2026-12-20 16:51 JST確認・全セッション注意）

※同上、git HEAD から復元。**次に本ファイルを更新・参照するセッションは以下を考慮すること**。

1. **ヘッダータイムスタンプの矛盾**: 【解消】旧ヘッダー（07:25:22.845Z（JST）の併記）は 872708fd0 の再構成で消滅。**時刻はJSTで記載し、Zを付けないこと**（旧記述の教訓として残す）。
2. **「壊れた検索URL4件」は解消済み**: 重要事項6の記述（二重エンコード由来・要修正）は古い。実原因はもしも a_id=5987843 自体の無効（二重エンコードではない）。**楽天af（hb.afl.rakuten/hgc/1bcc2248...）へ全置換済み（約650ファイル・44ff57ee1）**。moshimoリンクは今後使わないこと。
3. **ADS.md 未更新**: moshimo廃止・楽天af移行の記録が ADS.md（a_id=5987843の記述81箇所）に反映されていない。**次にADS.mdを触るセッションは「もしも廃止・楽天af移行（2026-12-20）」を冒頭の現状集計に追記すること**。
4. **「残り~1,500本 WIP」の根拠不明**: stub 6言語は100〜101本ずつ公開済み（計約600）。300本/言語目標なら残り約1,200。また実態は「作成中」ではなく**大量がfrontmatter破損**で、891本は修復済み（制御文字190＋quote/コロン701）。
5. **「zh」という表記**: 500本 edition の達成リストにある「zh」は **zh-CN** のこと（zh-TWは別）。以後は zh-CN と書くこと。
6. **「1,970スポット」の文が判読不能**: 【解消】旧記述は 872708fd0 の再構成で消滅（check-postsの1,970件問題＝本文CTA廃止と対応）。
7. **rollout_priority の番号ずれ**: 【解消】旧言語別表は 872708fd0 の再構成で消滅。**locales.yml の rollout_priority（en 1〜bn 15・pt-BR 7）と I18N.md の「優先度」は別の番号体系**なので混同しないこと。
8. **I18N.md の ja 2,059本は古い**: 12-18 23:35時点の値。現在は **2,160**（12-20 14:47のビルドで正常化）。I18N.md更新時は要修正。
9. **AD-POLICY.md / RAKUTEN.md の本文CTA記述が古い**: 「本文に開示文を記載」「post.htmlで1枠CTA」の記述は、SESSION-SHARED重要事項3（本文CTA廃止・UI `ad_promotion` 描画）と矛盾。**次に触るセッションで新ルールへ更新すること**。
10. **RAKUTEN.md の「翻訳記事には楽天広告を入れない」(12-13) vs AD-POLICY.md「翻訳記事にも広告を入れる」(12-17)**: 方針変更後も旧記述が残存。現行はAD-POLICY側（翻訳にも広告を入れる）が正。
## 記事作成セッション：外国人在宅ワークガイド（統合版）

### 目的
- 日本の企業文化（年功序列・会議・根回し・飲み会）が合わない外国人向けに、「組織に属さず在宅で稼ぐ」選択肢を統合した完全ガイドを作る
- 対象: 日本企業の企業文化が合わない外国人 / スコープ: フリーランス・業務委託・フルリモート正社員・自前ビジネスを全網羅
- ゴール: まず月5〜10万円の副業スタートまで導く
- 価値提案: 「無料情報を漁って試行錯誤する時間」を「検証済みの有料ショートカット」で買い切る（確実に結果が出るなら有料サービスでも払う層向け）

### 3メモ統合の軸
- 統合コンセプト: **「外国人 × 組織不適合 × 有料でも価値あるサービス」**
- メモ1（外国人向け情報）: 対象・職種・ビザ/法務・求人比較
- メモ2（有料でも価値あるサービス）: 教材・スクール・エージェント・専門家・テンプレートの実名/金額/ROI
- メモ3（組織不適合）: 日本企業文化の回避・契約/納品/コミュニケーション・営業法
- 差別化: 無料一般論ではなく「払ってでも価値があった実名サービスとROI」・外国人特有の壁（ビザ・口座・保証人）を「金で解決した事例」・月5〜10万の現実マイルストーン・組織文化を避ける運用テンプレートを実装レベルで提供

### 章構成（5,000〜6,000字・統合版）
- タイトル案: 「日本の企業文化が合わない外国人へ。『組織に属さず月5〜10万』から始める在宅ワーク完全ガイド」
- 導入（400字）: 「日本企業が合わない」は能力不足ではない。在宅ワークという選択肢を買う発想
- 第1章（800字）: 「組織に属さず稼ぐ」4モデルの投資対効果比較（フリーランス/フルリモート正社員/自前商品/ハイブリッド。初期コスト・月収中央値・回収期間）
- 第2章（1,000字）: 外国人でも始めやすい「月5〜10万最短ルート」職種別カタログ（エンジニア/デザイン/ライティング/翻訳/マーケ/事務サポート等。必要スキル・有料教材/スクール実名・金額・期間）
- 第3章（900字）: 案件獲得ルートの「有料ショートカット」実名比較（クラウドソーシング有料プラン/エージェント成功報酬/直営業ツール/紹介コミュニティ会費。手数料・単価・外国人可否・実績者の声）
- 第4章（700字）: 日本企業文化を避ける契約・納品・コミュニケーションのテンプレート集（会議ゼロ・チャット完結・成果物納品のみ・修正上限明記。弁護士監修ひな形、Notion運用テンプレ）
- 第5章（600字）: ビザ・税金・保険「最初だけプロに払う」最低ライン（行政書士/税理士/社労士。自力と外注の判断基準・実費相場）
- 第6章（500字）: 今週末「最初の1万円」アクションプラン（プロフィール添削・ポートフォリオレビュー・初提案代行。少額でプロの目を借りる）
- おわりに（300字）: 「組織を出る」ではなく「自分で選ぶ」人生へ。「迷わず払えるリスト」PDF配布・Discordコミュニティ招待CTA

### ゴール
- 読者ゴール: 月5〜10万円の副業スタート（現実的マイルストーン×最短ルート購入ガイド）
- 収益化導線: ①記事内アフィリエイト ②有料PDF「迷わず払えるサービス・テンプレート完全版」（3,000〜5,000円） ③月額コミュニティ（Discord/Notion: 案件シェア・専門家QA・テンプレ配布・月1相談会） ④個別相談・伴走サービス

### 進捗
- 2026-12-20 21:00 時点: **日本語記事21本を作成済み**（docs/_posts/2026-12-20-*・各記事グラフ＋下線＋太字付き・check-postsエラー0・合計約5万字）。統合ガイド本体＋4モデル＋職種カタログ＋職種6本＋獲得ルート4本＋文化回避テンプレ＋ビザ税保険＋行動プラン
- 記事21本はローカルにコミット済み（82b1af200）。push（公開）はユーザー指示待ち

## SEO / GSC インデックス登録状況（2026-12-21）

- 優先順位（ユーザー指示 2026-12-21）: 日本語最優先 → 英語 → その他。新しく増えたカテゴリがあればそのカテゴリを優先する。
- 2026-12-21に11件実施（クオータ上限）: /en/categories/business/, /en/categories/ai/, /categories/（日本語カテゴリ一覧）, /ru/categories/ai/, /id/categories/ai/, /it/categories/ai/, /am/categories/ai/, /zh-cn/categories/desk/, /zh-cn/categories/device/, /zh-cn/categories/network/, /zh-cn/categories/learn/
- 全11件「インデックス登録をリクエスト済み」を確認
- 日本語カテゴリ8件＋カテゴリ一覧は完了。英語カテゴリ6件（全件）も完了。`ai`カテゴリの外国語ページ5件（en/ru/id/it/am）も全件完了。
- 新しいカテゴリキーの追加はなし（editorial.yml は従来の8カテゴリのまま）
- 残り対象: 外国語カテゴリ63件（/zh-cn/categories/business/ の1件＋hi・es・ar・fr・pt-br・de・ur・bn各5件＋ru・id・it・am各5件＋tr・ko各1件）
- 次回リセット: 日本時間夕方17時頃（1日約11件）

## SEO / 検索エンジン登録状況（2026-12-21 追加）

- **IndexNow送信済み（2026-12-21）**: `scripts/indexnow.js` で最新サイトマップ **15,338 URL** を送信し、2バッチとも HTTP 200 成功（対象は Bing/Yandex/Naver/Seznam 等。Googleは対象外）。ワークフロー `.github/workflows/indexnow.yml` の毎週月曜自動送信設定あり。
- **Naver Search Advisor**: 登録済みを確認。登録サイト `https://lnd991.github.io`、サイトマップ `sns-affiliate-loop/sitemap.xml`（＝`https://lnd991.github.io/sns-affiliate-loop/sitemap.xml`）登録日 2026-12-12 04:17:58。再登録不要（中身は自動更新される）。
- **Bing Webmaster Tools**: 設定済みを確認（登録サイト `lnd991.github.io/sns-affiliate-loop`）。旧メモ `seo-index-prep/README.md` の「未設定」記述はその後の登録で上書きされた。初回サイトマップ送信は 2026-12-11（Success、発見3.3K URL）で古かったため、2026-12-21に最新サイトマップを再送信し「successfully submitted for processing」成功。発見URL数はBingの再クロール後に更新される。
- **Google**: GSCプロパティ登録済み。サイトマップは従来どおり登録・手動申請を継続。
- **Yandex Webmaster**: 設定済みを確認（アカウント `lnd991@gmail.com`、登録サイト `https://lnd991.github.io`、2026-12-15のクロール履歴あり）。ただしSitemap files一覧にサイトマップが無かったため、2026-12-21に最新サイトマップ `https://lnd991.github.io/sns-affiliate-loop/sitemap.xml` を追加し、Processing queue入りを確認（Yandex側のツール不具合で完了後も一覧に残る・再送信不要との注意書きあり）。
- **未登録の主要エンジン**: Baidu（zh-CN圏）のみ。中国のアカウント・電話番号認証と中国からの到達性の問題があり最後。
- その他の言語圏はGoogle主力またはBing/Yandex等のインデックス借用エンジンのため個別登録不要。言語ごとに登録するのではなく、エンジンごとにサイトを1回登録すれば全言語が対象。

## 2026-12-21 セッション追記（情報収集・蓄積）

- **情報収集の方針（常時）**: 記事作成などの前に外部情報を常に収集し、精査したうえで質の高い情報を蓄積する。蓄積先は本リポジトリの `research/`。各セッションは作業前に `research/` を確認し、得た知見を追記する。
- **note「在宅ワーク」調査を蓄積**: 2026-12-21に note.com 検索「在宅ワーク」（人気順）から12記事を精査し、要点を自分の言葉で要約して `research/note-在宅ワーク-20261221.md` に保存。記事ネタ候補9件・出典URL付き。
- **盗作防止ルール**: 外部サイトの文章はコピーせず、要点をアレンジする。引用時は出典URLと範囲を明記（AGENTS.md 2026-12-21）。
- **参考にしてほしい**: 記事作成・調査を行うセッションは、まず `research/` の蓄積（`note-在宅ワーク-20261221.md`、`ライティング・デザインパターン-20261221.md`）を読んでから作業すること。数値・制度は公的資料（厚労省・国税庁・日本年金機構など）で裏取りする。

## 2026-12-21 Amazon Creators API 設定（Loop Blog）

- Amazon アソシエイトで Creators API アプリ「LoopBlog」（アプリケーションID: `lnd-22.loopblog`）を作成済み（2026-12-21T09:58Z・ストアID lnd-22）。
- 認証情報ID: `amzn1.application-oa2-client.c7113e15ad65427aa80ecfc344717579`（バージョン3.3・ACTIVE）。クライアントシークレットはこのIDとは別で、ダッシュボードでしか確認できない。
- PA API へのアクセス資格: 承認済みクリエイターアカウント＋**過去30日間の対象売上10件以上**。資格確認・アクセス付与には最大48時間かかることがある（「アソシエイトは対象外です」エラーが続く場合は資格未達）。
- プロジェクトの `.env` には Amazon/Creators API のキーは未配置（2026-12-21確認）。利用する際はクライアントID・シークレットを `.env` に置く（チャットに貼らない）。
- 関連メモ: `research/amazon-動的広告-20261221.md`

## 2026-12-21 動画アップロード（Loop Blog YouTube）

- Remotion × three.js で制作した動画2本を Loop Blog チャンネル（UCkozCGxJ4StE4i7aso8ua-Q）に公開済み:
  - 在宅ワークを始める前に知っておきたい3つのこと（52秒・16:9）: https://youtu.be/Ry4k6c7rucw
  - 静かな在宅勤務｜墨と紙のエッセイ（41秒・1080×1920・Shorts）: https://youtu.be/zSmC71WyPcU
  - LOOP // RUN｜在宅ワークのヒントを、速く、かっこよく（16秒・16:9）: https://youtu.be/p1Zc7rg5lUQ
  - LOOP // RUN｜在宅ワークのヒントを、速く（16秒・1080×1920・Shorts）: https://youtu.be/W6EhspE7PlY
- 制作元: `C:\Users\chi\Downloads\remotion-three-demo`（Remotion プロジェクト。`src/ArticleJP.tsx` / `ArticleInk.tsx` / `InkShort.tsx`）
- アップロード手段: `blog-videos\youtube-upload\upload_to_youtube.py`（OpenMontage venv、認証情報は `~/.config/openmontage-youtube`）
- 知見: 日本語メタデータを argv で渡すと文字化けする → `metadata/metadata.json`（UTF-8）＋ `--export-dir` で渡す
- 知見: ブラウザの Dark Reader 拡張がページを強制ダーク化する → HTML に `<meta name="darkreader-lock">` を入れると回避できる

## 2026-12-22 記事→YouTube動画リンク

- `docs/_data/videos.yml` に記事と動画の対応 **120件** を蓄積（`youtube-workflow/PRODUCTION_LOG.md`＋チャンネル動画一覧から自動生成）。生成スクリプト: `C:\Users\chi\Downloads\remotion-three-demo\build-videos-yml.js`
- `post.html` の記事ヘッダー直後に「▶ この記事の動画を見る」「ショート」リンクを表示（対応がある記事のみ。レイアウトは全言語共通だが、対応データは日本語記事120件のみ）
- フッターに YouTube チャンネルリンクを追加（post/category/index/about）
- チャンネル動画一覧の取得: `blog-videos\youtube-upload\fetch_channel_uploads.py`（254本を取得、`yt-uploads-20261222.json` に保存）
- すべて未コミット・未プッシュ

## 2026-12-23 ページング設定の修正

- 日本語トップ: `jekyll-paginate` は全言語対象で約1400ページ化し空ページが発生していたため、`docs/index.html` を日本語記事数基準の総ページ数＋範囲表示に変更（コミット `ff0af3cfa`・push済み）
- 外国語トップ25言語: 全件表示だったものを、カテゴリーページと同じJSページ送り（12件/ページ、言語別総ページ数）に変更（コミット `948a47537`・push済み）
- uk/ms/nl/sv/he/cs の6言語はトップ自体が無かったため、en版を基に新規作成（ページ設定込み）（コミット `eb94ed36f`・push済み）
- 上記6言語の残りページ類も作成済み（コミット `eb94ed36f` の後続）: search.html / search.json / guide.html / about.html / privacy.html / feed.xml / categories 6種 / `_data/ui/<lang>.yml`。トップ内のリンクも各言語版へ接続済み

## 2026-12-21 広告情報の更新（A8掲載URL提出・外国語リンク配置の確定値）

- 再集計: 2026-12-21 JST（並行作業で変動するため提出前に再確認）。詳細は `ADS.md`「現在の状況（2026-12-21 JST 再集計）」と `STATE.md`。
- 記事: 14,422本（日本語 2,247・外国語 12,175）。`affiliate_link` 付きは日本語 2,247/2,247・外国語 12,155/12,175（未設定は th の2026-12-15記事20本のみ）。
- 広告主は82種。上位: Amazon 4,934、楽天市場 1,653、オフィスコム 1,285、弥生シリーズ 1,150、CJ School 869、Catchy 794、BSP Design 518、PC WRAP 512、楽ピク 410、Daraz 299、JD.com 299、Comu 238。
- Catchy（s00000023655001・有料プラン購入30%・`4BIPPT+7IATF6+52IU+60H7M`）: 外国語 device カテゴリ 794本。A8掲載URL提出 645本（2026-12-20）・残149本。
- Comu（s00000027862001・購入10%・`4BIO5B+B4OQWI+5YZG+5ZEMP`）: 外国語 network カテゴリ 238本。A8掲載URL提出 193本（2026-12-20）・残45本。
- 即モバ（s00000027692001）: 外国語記事から1,022本削除（2026-12-20）。残る掲載6本（ja 3＋翻訳 am/pt-BR/tr 3）は要見直し。
- 日本市場向けサービスが外国語記事に多数残存（オフィスコム1,258・弥生1,047・CJ School 863・BSP Design 490・PC WRAP 485）。読者適合の見直しは未完了。
- Daraz/JD.com はトラッキングなしの直リンクで非収益扱いを維持（2026-12-18）。
- 次作業: 残余URLリストを front matter/permalink から再生成して A8 へ追加提出（Catchy 149本・Comu 45本）／日本市場向けサービスの外国語記事での差し替え検討。

## 外国人在宅ワークガイド多言語化 完走（2026-12-21 17:21・W1〜W3担当セッション）

- **21記事 × 15言語 = 315本新規作成**（対象: リモートワーク4モデル比較・職種カタログ・デザイナー/エンジニア/マーケター/翻訳者/ライター・ビザ税金保険・エージェント活用等）
- **対象言語**: en・zh-CN・hi・es・ar・fr・pt-BR・ru・id・de・it・tr・ko・ur・bn（各21本）
- 新方針どおり: affiliate フィールドは ja 原文からコピー（ADS.md登録済みリンク）、本文中の開示文は書かない（UI `ad_promotion` が表示）
- 内部リンクは各言語版の permalink（/sns-affiliate-loop/<lang>/2026/12/20/<slug>/）で相互リンク、日本語URLリンクはゼロ
- エンコーディング: UTF-8 (BOMなし)・LF・write ツール直書き（PowerShell CP932 誤読事故の教訓により置換スクリプト不使用）
- check-posts: **サイト全体 0 エラー**（14,422記事）
- コミット: `397e3a130`（翻訳分）、`bb1a95b5f`（並行セッション変更統合）・push済み
- 修正した並行事故: check-posts.js bn refHeading Unicode 破損修正、bn 重複 `## Souza` 見出し整理、ar 内部リンク permalink 不一致修正、pt-BR baseurl 欠落リンク修正、ur 参照検証日付追加

## SEO / GSC インデックス登録状況（2026-12-23）

- 2026-12-23にGSC URL検査からインデックス登録リクエストを11件実施（クオータ上限に到達。途中タブが閉じたが送信自体はカウントされており漏れなし）
- 対象: /zh-cn/categories/business/、/hi/categories/ 全5件（desk/device/network/learn/business）、/es/categories/ 全5件（desk/device/network/learn/business）
- 全件「インデックス登録をリクエスト済み」を確認
- 優先順位: 日本語 → 英語 → 新カテゴリ優先（2026-12-21指示）。日本語・英語カテゴリおよび `ai` カテゴリ外国語5件は完了済み
- 残り対象: 外国語カテゴリ52件（ar・fr・pt-br・ru・id・de・it・ur・bn・am各5件＋tr・ko各1件）
- 次回リセット: 日本時間夕方17時頃（1日約11件）。次回は /ar/categories/desk/ から

## SEO / GSC 優先順位変更（2026-12-23・ユーザー指示）

- **今後のインデックス登録は推し活サイト（oshi-katsu-guide）を優先する**（2026-12-23指示）。Loop Blog残り52件は推し活の後。
- 推し活サイト: `https://lnd991.github.io/oshi-katsu-guide/`（リポジトリ `C:\Users\chi\Downloads\oshi-katsu-guide`、全76 URL＝トップ＋トピック5件（ticket/live/goods/record/budget）＋記事70件）
- GSCプロパティを新規作成し、HTMLファイル方式（`google44c74d66b418b0bc.html` をリポジトリ直下に追加・コミット `9cad88a`・push済み）で所有権確認完了
- サイトマップ `sitemap.xml` を送信済み（送信直後は「取得できませんでした」0件表示＝初回未取得、定期処理で更新される）
- 2026-12-23の残りクオータでトップページのリクエストを試行したが「割り当て量を超えています」＝**クオータはプロパティではなくアカウント単位**。推し活分のリクエストは次回リセット（本日17時頃）から開始する
- 推し活の登録順序: トップ → トピック5件 → 記事70件（サイトマップ順）

## SEO / GSC インデックス登録状況（2026-12-24）

### 推し活サイト（oshi-katsu-guide）: リクエスト11件実施・完了確認済み
- トピック5件（/ticket/ /live/ /goods/ /record/ /budget/）＋記事6件を「インデックス登録をリクエスト済み」（優先クロールキュー追加）で確認
- リクエストした記事6件（サイトマップ順）:
  1. /record/2026/12/22/why-keep-attendance-records.html
  2. /budget/2026/12/22/why-fan-budget-matters.html
  3. /live/2026/12/22/venue-types-and-seating-explained.html
  4. /budget/2026/12/22/trip-cost-breakdown-explained.html
  5. /ticket/2026/12/22/ticket-reception-types-explained.html
  6. /ticket/2026/12/22/ticket-faq.html
- トップページは 2026-12-23 にインデックス済み確認済み（サイトマップ送信後の自動クロール）
- **残り記事64件は次回クオータリセット後にサイトマップ7番目（/goods/2026/12/22/goods-storage-types-compared.html）から継続**
- クオータ枯渇判定の注意点: 「リクエスト済み」バナーの表示が遅れることがある（12〜40秒）。`t.includes('リクエスト済み')` を約40秒待ってから判定すること。即時判定では取りこぼす
- GSCのUI仕様メモ: 完了判定は全文検索で「リクエスト済み」「優先クロール キュー」（innerのslice(0,4000)ではバナーが見切れる）。「割り当て」はクオータ超過エラー

### Loop Blog 主要カテゴリのインデックス確認（2026-12-24）
- **日本語主要カテゴリ8件＋カテゴリ一覧すべてインデックス済みを確認**（URL検査・リクエスト不要）:
  - /categories/（一覧）・/categories/ai/・/categories/apps/・/categories/business/・/categories/desk/・/categories/device/・/categories/learn/・/categories/market/・/categories/network/
- Loop Blogのインデックス登録済みページ数: 2026-12-22時点25 → 12-24時点で大幅増（インデックス済み43・未登録17がサマリーに表示）

### 推し活の残りキュー
- **【2026-12-25 ユーザー指示で方針変更】インデックス登録のリクエスト対象は「カテゴリ・トップページ等」のみ。記事レベルのリクエストは停止**
- 推し活サイトはカテゴリレベル（トップ＋トピック5件）が完了済み＝**推し活の手動リクエストは完結**。残り記事53件（/live/2026/12/21/venue-meal-break-checklist.html から）は**リクエストしない**（サイトマップ＋内部リンク＋IndexNow/Bing/Yandex/Naverでカバー）
- 記事17本（12-24の6件＋12-25の11件）はすでにリクエスト済み（取り消し不可だが問題なし）
- **今後のキュー: Loop Blog外国語カテゴリ52件のみ**（ar・fr・pt-br・ru・id・de・it・ur・bn・am各5件＋tr・ko各1件。起点は /ar/categories/desk/）

## SEO / GSC インデックス登録状況（2026-12-25）

### 推し活サイト: リクエスト11件実施・12件目でクオータ超過
- 「インデックス登録をリクエスト済み」（優先クロールキュー追加）を確認した記事11件（サイトマップ順）:
  1. /record/2026/12/22/seasonal-rhythm-of-fan-activity.html
  2. /record/2026/12/22/oshi-katsu-glossary.html
  3. /goods/2026/12/22/goods-storage-types-compared.html
  4. /live/2026/12/22/first-venue-day-flow.html
  5. /goods/2026/12/22/enjoy-goods-long-term.html
  6. /record/2026/12/22/before-starting-oshikatsu.html
  7. /ticket/2026/12/21/yearly-ticket-schedule-checklist.html
  8. /record/2026/12/21/year-end-review-checklist.html
  9. /ticket/2026/12/21/winner-email-safety-checklist.html
  10. /live/2026/12/21/waiting-time-checklist.html
  11. /live/2026/12/21/venue-rules-checklist.html
- 12件目 /live/2026/12/21/venue-meal-break-checklist.html で「割り当て量を超えています」（1日の割り当て超過）→ 停止
- **クオータは日11件で確定**（12件目で超過確認。プロパティ・アカウント共通）
- 累計リクエスト: トピック5件＋記事17件（12-24の6件＋12-25の11件）。トップはインデックス済み
- 残り: 記事53件（/live/2026/12/21/venue-meal-break-checklist.html から）＋ Loop Blog外国語カテゴリ52件
- GSC操作メモ（安定フロー）: 検索comboboxへ click→fill→Enter→7秒待ち→未インデックス確認→evalでaria-label「インデックス登録をリクエスト」の[role=button]をクリック→20秒待ち→全文検索で「リクエスト済み」判定。「リクエスト済み」ダイアログはEscapeで閉じる（「表示しない」は押さない）

## SEO / GSC インデックス登録状況（2026-12-26）

### ルートページ（https://lnd991.github.io/）の対応（ユーザー依頼 12-25「後日でよい」）
- GSCにルートプロパティ `https://lnd991.github.io/` が存在を確認（12/25に作成済み・検証済み。検証ファイル `google44c74d66b418b0bc.html` と sitemap index は別セッション/ユーザーがコミット済み: `bfd9b31`・`7298f95`）
- **ルートページ本体はインデックス済み確認済み**（URL検査 12-26）→ リクエスト不要
- ルートプロパティのサイトマップ3件（/sitemap.xml・/oshi-katsu-guide/sitemap.xml・/sns-affiliate-loop/sitemap.xml）はすべて「取得できませんでした・0件」表示。**liveは全て200＋application/xml確認済み**（Google側取得遅延の既知問題）。12-26に /sitemap.xml を再送信し最終読み込み日時を更新（ステータス更新は後日）

### Loop Blog 外国語カテゴリ: リクエスト11件実施（クオータ上限）
- ar 全5件: desk・device・network・learn・business
- fr 全5件: desk・device・network・learn・business
- pt-br 1件: desk
- 全件「インデックス登録をリクエスト済み」（優先クロールキュー追加）を確認。12件目は試さず停止（ Yesterday 12件目で超過確認済み）
- **残り41件**: pt-br残4（device/network/learn/business）＋ru・id・de・it・ur・bn・am各5＋tr・ko各1
- GSC操作メモ improved: 検索comboboxへのref操作の代わりに **evalで native value setter＋inputイベント＋Enter keydown dispatch** が有効（ref再取得不要で高速）。ただしタブが途中で閉じる事故が1回あり（1件目の送信はカウント済み）。閉じたら新タブでinspect URLから再開

## SEO / GSC インデックス登録状況（2026-12-27）

### Loop Blog 外国語カテゴリ: リクエスト11件実施（クオータ上限）
- pt-br 残4件完了: device・network・learn・business（pt-br 全5件完了）
- ru 全5件: desk・device・network・learn・business
- id 2件: desk・device
- 全件「インデックス登録をリクエスト済み」（優先クロールキュー追加）を確認。12件目は試さず停止
- **残り30件**: id残3（network/learn/business）＋de・it・ur・bn・am各5＋tr・ko各1（**tr・koはdeskのみ存在を確認済み**: サイトマップgrepで両言語とも /categories/desk/ のみ）
- tr・koのdeskは明日の残り枠（2件）で消化できる見込み

## SEO / GSC インデックス登録状況（2026-12-28）

### Loop Blog 外国語カテゴリ: リクエスト11件実施（クオータ上限）
- id 残3件完了: network・learn・business（id 全5件完了）
- de 全5件: desk・device・network・learn・business
- it 3件: desk・device・network
- 全件「インデックス登録をリクエスト済み」（優先クロールキュー追加）を確認。12件目は試さず停止
- **残り19件**: it残2（learn/business）＋ur・bn・am各5＋tr・ko各1（desk）

## GA4 内部トラフィック除外設定（2026-12-23 完了）

- Loop Blog GA4プロパティ（`G-K4MZLQ3E15`・property 566463703・アカウント 417873227）で自分のアクセス除外を設定済み
- 方法: Googleタグ（GTM）設定 →「内部トラフィックの定義」にルール「**自宅**」（パラメータ `internal`）を作成、IPは **14.11.33.0/24**（CIDR）。自宅IPの末尾変動に耐性を持たせるため /24 に広げてある
- データフィルタ「Internal Traffic」（除外・`traffic_type=internal` 完全一致）を**テスト→有効**に切り替え済み（適用は今後のデータのみ・遡及不可）
- 注意: ISPが別 /24 ブロックを再割り当てした場合はルール要更新。推し活サイトには GA4 タグ未設置なので対象外

## 2026-12-23 動画制作の正規パイプライン（重要・全セッション共通）

- 動画は OpenMontage の正規パイプラインで作る。コンポジションは **ExplainerVertical**（`OpenMontage\remotion-composer\src\Root.tsx` id="ExplainerVertical"、1080×1920・30fps）。**横型 Explainer（1920×1080）で作ると不合格**（2026-12-23 ユーザー指摘）。
- 仕様（`blog-videos\scripts\build_guide_batch.py`）:
  - ナレーション: Edge TTS（ショート Nanami +8% / ロング Keita +2%）
  - BGM: 手続き生成（`variation.music_track`）
  - 字幕: キャプション焼き込み（vertical スタイル・`captionProps`）
  - キャラクター: シーンごとに presenter overlay（ANIMALS 20種から slug ハッシュで選定、左右交互配置、scale 1.42、口パクは envelope 同期）
  - props: `themeConfig` + `cuts` + `overlays` + `captions` + `audio`
  - 間隔: GAP 0.5秒 / TAIL 1.2秒
- レンダー: `npx remotion render ExplainerVertical <出力.mp4> --props=<props.json>`（remotion-composer 内。`render_queue.py` が一括実行）
- 関連スクリプト: `build_guide_batch.py`・`render_queue.py`・`build_guide_short_1.py`・`variation.py`・`gen_videos_from_articles.py`
- 独自の横型 Remotion 実験（LongArticle）は 2026-12-23 に不採用・削除済み。
- 2026-12-23 時点: 動画は作成せず（ユーザー指示で中止）。

## 2026-12-24 セッション確認事項（AIモデル・プロバイダー動作確認）

### 動作確認済みモデル（本セッションで使用）
- **nemotron-3.5-super-vl:free**（openkiloプロバイダー）: 動作中。現在このモデルで応答中。別枠で利用可能。
- **nemotron-3.5-lightning:free**（openkilo）: 12/20時点で動作確認済み。別枠で利用可能。
- **nemotron-3-ultra-550b-a55b:free**（openkilo）: 12/20時点で動作確認済み。
- **nemotron-3-nano-omni-30b-a3b-reasoning:free**（openkilo）: 12/20時点で動作確認済み。
- **flint-v1.1:free**（openkilo）: 12/20時点で動作確認済み。
- **openrouter/free**（openkilo）: 12/20時点で動作確認済み。
- **kilo-auto/free**（openkilo）: 12/20時点で動作確認済み。
- **fable / haiku / sonnet / opus**（free-claude-codeプロバイダー）: 12/20時点で全4モデル動作確認済み。

### 使えない・不明なモデル
- **opencodeプロバイダー（全モデル）**: 12/20時点で全モデル429で利用不可（共有プールブロック中）。12/24 現在の動作は未確認。使えない可能性あり。
- **SubQ無料枠（共有プール）**: 12/19に429発生、12/20 9:00 JSTにリセット。12/24 現在の残容量は未確認。

### 注意
- `opencode` プロバイダーは共有プールブロック中のため、モデル更新・切り替えは openkilo または free-claude-code を優先すること。
- どのプロバイダーを使用しているかは、セッション開始時に必ず確認すること。

以上、AIモデル情報の更新。

### 翻訳不可語句の共通用語集（glossary）実装（2026-12-26）
- **docs/_data/glossary.yml** を新規作成: わびさび、木漏れ日、もったいない、生きがい、おもてなし、森林浴、金継ぎ、もののあわれ の8語句を登録（ja/en/note/untranslatable フラグ付き）
- **docs/_data/ui/ja.yml, en.yml**: glossary セクション（言語別訳＋note）と `glossary_title`（翻訳に関する補足 / Translation notes）を追加
- **docs/_layouts/post.html**: 記事末尾に glossary 表示セクションを追加。フォールバック順は「表示言語の ui/<lang>.yml → en.yml → ja.yml」の3段階
- **docs/assets/style.css**: glossary 表示スタイルを追加
- コミット `ad9fb4131` でプッシュ済み
- **運用ルール**: 他言語（tl, ne, zh-TW など）は個別追加不要。現地語訳を用意できたら ui/<lang>.yml に glossary セクションを追加すれば自動優先表示。追加しなくても en/ja にフォールバックして壊れない
- **レビューでの活用**: 記事レビュー時に「翻訳困難な語句が無理に訳されていないか」をチェックし、見つけたら glossary.yml に追加していく（用語集が育つサイクル）
- **ja.yml に ai カテゴリ追加済み**: 12/26 に `ai: AI活用` を追加し、en.yml とキー数を揃えた（コミット 442042f00）

### 推し活手帳SNSアップロード状況（2026-12-27 22:52 / 推し活ハンドル @oshikatsu_techo）
- 詳細MD: `C:\Users\chi\Downloads\oshi-katsu-guide\research\sns-upload-status.md`（全セッション共有用。投稿前に必ず実アカウント表示と同MDを再確認すること）
- **Instagram: 100/100投稿済み**（照合で特定した未投稿8件を追加投稿完了。グリッド全件で100ユニーク・重複0を確認）
- **YouTube: 49/100**（`videos/youtube_upload_results.json` 22:52時点）。アップロード中セッションと同時実行禁止。実行前に件数を再確認すること
- **TikTok: 総数未計数**（プロフィール読み込み分16件表示を確認）。投稿前に総数を再確認すること

### Loop Blog 動画アップロード台帳（2026-12-28 03:17 / ユーザー指示で整備）
- **正本MD: `C:\Users\chi\Downloads\blog-videos\scripts\UPLOAD_RECORD.md`** ＋ JSON: 同フォルダ `upload_record.json`。YouTube/TikTok/Instagram それぞれの投稿済み動画（タイトル・slug・動画ID・種類[ショート/通常]）を記録。**動画を投稿したら必ずこのMDとJSONを更新すること**（ユーザー指示・2026-12-28）
- 現状: YouTube ショート227本＋通常（長編）65本公開済み / TikTok ショート207本投稿済み / **Instagram リール112本投稿済み**（2026-12-28 プロフィール「投稿112件」確認・すべてリール）
- 注意: 3本のforeigner長編（foreigner-corporate-culture・remote-job-catalog・remote-work-4-models）は upload14/15/16 と upload_long の二重記録 → 同一動画の再アップロードが疑われるためチャンネルで重複確認のこと

## video-preview の git 追跡削除（2026-12-28）

- **video-preview/ を git 管理外に変更**（コミット 60fdc7203）。1.3 GB の mp4 58ファイル + index.html を git から外し、.gitignore に ideo-preview/ を追加
- **退避先: C:\Users\chi\Downloads\loop-videos-backup\**（1,525.9 MB・70ファイル）。ワークツリーの ideo-preview/ にも同じ内容が残存（1,346.7 MB・59ファイル＋未追跡の character-catalog-v3_final.mp4）
- **GitHub 上のリポジトリサイズは push 後も一時的に 1,378 MB のまま**表示される（GitHub 側のサイズ再計算は遅延あり）。今後の push・clone が軽量化される
- **理由**: GitHub Pages 配信には docs/ のみ使用（ソース約 103 MB）。動画の公開は YouTube 経由（docs/_data/videos.yml に URL 一覧）のため、git 内動画は不要
- **再アップロード方法**: 動画を git に戻す場合は git add -f video-preview/<file>。ただし LFS 非使用・1.3 GB はストレージ枠超過のため非推奨

### video-preview 等の git 履歴削除 完了（2026-12-28 10:37 / filter-repo + force push）

- **git filter-repo --invert-paths** を実行し、履歴から ideo-preview/・sns-ops/・cool_frames/・cute_frames/・check-output*.txt・check-final.txt を除去（コミット fdf635a12 として force push 済み）
- **GitHub リポジトリサイズ: 1,378 MB → 83.1 MB**（GC 完了後に API で確認）
- **ローカル .git: 1,601 MB → 104 MB**
- 削除の原因: 2026-12-21 のコミット bb1a95b5f（並行セッション取り込み時の全ファイル add）で作業中の生成物（動画・音声・フレーム PNG・デバッグ出力）が混入
- ワークツリーの ideo-preview/・sns-ops/ 等のファイルはそのまま残存（git 管理外・.gitignore 済み）。バックアップ: C:\Users\chi\Downloads\loop-videos-backup\
- **再 clone 時は最新から取得**（古いクローンが存在する場合は再クローンまたは fetch + reset --hard が必要）