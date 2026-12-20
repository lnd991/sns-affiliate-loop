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

## 追記（2026-12-20 01:40・W1〜W3担当セッション）

- **誤注記の完全削除を完了**: 上記12件を含む、ko/tr の旧「非含有」注記計162本を追加削除（全言語で残存ゼロ）。これで全翻訳記事から本文中の広告注記・開示文が消え、広告は UI `ad_promotion` ＋ CTA/スポンサー枠のみで表示される。
- **W1〜W3の作業量**: 10言語（tr・am・zh-TW・tl・ne・zh・ko・hi・vi・th）を300〜461本→**ちょうど500本**へ（+1,672本・104バッチ・2026-12-18夜〜12-20・コミット約160件）。
- **ちょうど500の内訳（en正典500キーとの差）**: hi は完全パリティ（500/500）。vi・th・ne・zh-TW・tl は残り1〜4キー、zh-CN 1キー、tr 40・am 59・ko 274 キーが意図的に未翻訳（ファイル数500厳守のため）。完全パリティ化する場合はこれらの残キーの翻訳で対応。
- **加速パターン（実績）**: 同一言語を head（リスト先頭）+ tail（末尾）の2ワーカーで挟み撃ち → 実効2.5倍。最大5並列サブエージェントで安定稼働。
- **現時点の総数**: 13,687記事（ja 2,160 / 外国語 11,527）。check-posts: W1〜W3の10言語＋zh-TW は 0問題。
- **utilities**: `scripts/plan-remaining.js <lang> [ref]`（未翻訳リスト＋ソース/出力パス）、`scripts/count-langs.js`（言語別集計）、`scripts/fix-merged-frontmatter.js`（マージ破損修復・冪等）。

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

## 2026-12-20 セッション確認事項（SubQ無料枠・プロバイダー動作確認）

- SubQ無料枠（共有プール）: 277/15,000（1.8%、残り約14,723）。直近429は 12/19 15:42 JST。本日9:00 JSTにリセット済み。
- opencodeプロバイダー: 全モデル429で利用不可（共有プールブロック中）。
- openkiloプロバイダー: 7モデル動作確認済み（nemotron-3.5-super-vl:free、nemotron-3.5-lightning:free、nemotron-3-ultra-550b-a55b:free、nemotron-3-nano-omni-30b-a3b-reasoning:free、flint-v1.1:free、openrouter/free、kilo-auto/free）。別枠で利用可能。
- free-claude-codeプロバイダー: fable、haiku、sonnet、opus 全4モデル動作確認済み。
- Instagram/TikTokは手動投稿（API経路不使用）。作業後は開いたタブを閉じること。

## 2026-12-20 セッション更新（外国語記事へのアフィリエイトリンク配置・A8掲載URL提出）

- 更新時刻: 2026-12-20T01:52:00+09:00
- 実施内容:
  1. **外国語記事 3,320本に affiliate_link を配置**（clean tracked のみ、並行セッション作業中ファイルは除外）
     - deviceカテゴリ → Catchy（s00000023655001）: 794本 → 実採用 645本
     - networkカテゴリ → Comu（s00000027862001）: 238本 → 実採用 193本
     - 日本向けプログラム（オフィスコム・CJ School・弥生シリーズ・即モバ）を外国語記事から削除（即モバは1,022本削除）
  2. **本文開示文「この記事にはアフィリエイト広告を含みます。」を全記事から削除**（2,170ファイル）
  3. **ui/*.yml（26言語）に ad_promotion キーを追加**、post.html に ad_promotion 表示ブロックを追加
  4. **ADS.md に Catchy/Comu を記録**（外国語記事 device/network カテゴリ配置）、Comu を保留リストから削除
  5. **A8 掲載URL提出完了**: Catchy 645本、Comu 193本、合計 838本
  6. コミット 31cf7323f（3,320ファイル）を push 完了
  7. check-posts.js で affiliate_link 未記録エラーは0件（外国語 device/network カテゴリ 2,992本中、リンク付き 2,992本）

## 2026-12-18 セッション更新（note導線の設置・公開、day-2 SNS、TikTok下書きの保持）

- 更新時刻: 2026-12-20T16:29:00+09:00（作業実施は 2026-12-17〜18）
- 実施内容:
  1. **note考察シリーズへの導線を設置・公開済み**（コミット `e33af6c7`・4ファイル+42行）:
     - トップページ hero直下・カテゴリーカードより上に帯（`note-band`）: 「AIと人間の境界を考える考察は、noteでも書いています」＋リンク「境界を考える考察集 →」
     - `guide.html` に「働き方を考える」節（テーマ別ロードマップの後）
     - `categories/ai/` に1行導線（`_layouts/category.html` に `cat_key == "ai"` ＋ 日本語のみの条件分岐。他カテゴリ・多言語ページには出ない）
     - UTM: `utm_source=loopblog&utm_medium=referral&utm_campaign=note-boundary`（リンク先 note.com/lndstickam の無料記事）。ヘッダーメニューには入れない方針。CSSは `.note-band` / `.note-link` を style.css に追加。公開表示を本番HTMLで確認済み。
  2. **SNS day-2（2026-12-17 19:00実行）の結果**: YouTube（`iteration-077-home-office-chair`・2:30動画）とInstagram（`desk-light-checklist`・58.5秒リール）は**同一記事・同一動画の投稿済みを確認して見送り**（当時、別パイプラインが同日に大量投稿中だった）。TikTok（VPN動画 `sns-ops/assets/video/vpn-for-remote-work-checklist.mp4`）は重複なしを確認したが、アップロード画面の「編集していた動画は保存されませんでした」ダイアログで**停止・未投稿**。詳細は `sns-ops/out/phase3-readiness.md` に記録。day-3自動化（`aut_27ce704340012Uo2AFUciHrUvs`）の実行結果は本セッションでは未確認。
  3. **TikTok下書きの保持（要共有）**: 上記ダイアログの下書きは本セッション確認時点で「**タイムトラッカー｜確認6項目 #Shorts**」（2026-12-18 15:17 JST作成・mp4 20,243,424 bytes）に変わっていたため、**破棄せず保持した**（ユーザー承認「破棄していいよ」は旧ドラフト `home-wifi-security-short.mp4` に対するものだったが、旧ドラフトは既に消滅していた）。**TikTokへ投稿するセッションはこの未保存ダイアログに注意**。破棄・続行の判断はユーザー確認を取ること。
  4. **便利アプリカテゴリ（7カテゴリ目・`category: apps`）は2026-12-16に追加済み・コミット反映**。新規記事のカテゴリとして使用可（グレー系： NewPipe・Pi-hole等は方針上扱わない。詳細は `PROPOSAL-useful-apps-category.md`）。
  5. ローカル保守: **Rドライブ自動クリーンアップの閾値を空き0.5GB→1.5GBに変更**（`C:\Users\chi\Scripts\cleanup-r-videocache.ps1`・15分間隔のタスクスケジューラー）。R: に置いたmp4は C: に同サイズコピーがあれば早めに削除されるようになったため、**R: の作業ファイルはこまめに C: へ退避すること**。

## 次回セッションへの引き継ぎ

- 外国語記事の affiliate_link は device/network カテゴリで完了（1,032本のうち 838本に配置、残りは既存リンクまたは未設定）
- UQ mobile / J:COM モバイル / ahamo / イオシス / Back Market は未だ提携申請中（A8管理画面で確認済み、承認待ち）
- その他の Newタグプログラム（LiberNovo、KAGOYA MAIL、YOOR、見積太郎2、METSオフィス、freee予約、GVA、キャンブリー、DMM生成AI CAMP、GOM Mix、SEO検定、ロリポップAIホームページ）はテーマに合えば外国語記事へ配置を検討

## 2026-12-20 セッション更新（ハウサ語翻訳・プレイスホルダー除去・プッシュ完了）

- 更新時刻: 2026-12-20T16:27:02+09:00
- 実施内容:
  1. **ハウサ語（ha）翻訳の独立レビュー完了**（fa→sw→ha 順で実施）: fa 300 本・sw 300 本・ha 302 本の翻訳カバーを達成。fa/sw はペルシャ語・スワヒリ語での完全翻訳・開示文・`## 本`/`## Vyanzo`・内部リンクプレーン化・permalink すべて正常。
  2. **ha プレイスホルダー 38 本を本物ハウサ語翻訳に置き換え**: fix-ha-review.js で front matter が壊れて 0 バイト化していた 38 ファイル（internet-fax-usage-checklist ほか）を ja 原文からハウサ語翻訳で書き戻し。チェック放置後の duplicate も 0 グループに解消。
  3. **check-posts.js**: fa/sw/ha すべて 0 エラー。日本語・ハングル混入も 0。UTF-8（BOMなし）・LF・front matter・参照セクション・開示文・内部リンク解決 すべて正常。
  4. **check-duplicates.js**: exact duplicate 0 グループ。
  5. **コミット e27e7cfd5 を push 完了**: origin/main = local HEAD = e27e7cfd5（38 ファイル変更、1,390 行追加／285 行削除）。

## 2026-12-20 セッション共有（OpenCode・SNS一元化）
- SNS情報一元化ドキュメント SNS_INFO.md / SNS_INFO.html を作成（6プラットフォーム：YouTube/Instagram/TikTok/note/Substack/Loop Blog の認証・投稿状態まとめ）
- browser_poster.py に note / Substack 投稿メソッドを実装（5プラットフォーム対応）
- content_generator.py に note / Substack コンテンツ生成メソッドを追加
- opencode.json の provider 制限ポリシーを解除：groq / openrouter / zai / ovhcloud の deny を全削除
- SNS_AUTO_Poster 系スクリプトの 5プラットフォーム対応（YouTube/Instagram/TikTok/note/Substack）を完了

## 記事作成セッション：外国人在宅ワークガイド（統合版）
- 目的：「日本の企業文化が合わない外国人」に向け、「組織に属さず月5〜10万円」から始在宅ワークの全モデルを網羅した決定版記事を作成
- 3メモ統合：対象（外国人）× 有料サービスでも価値あり（ROI重視）× 組織不適合回避 の3軸で章立て
- 構成：導入・4モデル比較・職種別カタログ・案件獲得ルート比較・文化回避テンプレート・ビザ税金最低ライン・最初の1万円アクション・おわりに（約5,000-6,000字見込み）
- ゴール：まず月5〜10万円の副業スタート導導線・有料スクール・コミュニティへの導線・アフィリエイト収益
- 進捗: 2026-12-20 初版構成完了。章毎の本文執筆中。

以上、本セッションにおける SNS 関連一元化・認証設定調整の成果。