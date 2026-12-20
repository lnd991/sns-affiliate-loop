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

## 2026-12-20 セッション追記（動画テスト制作・新パイプライン・リポジトリ調査）

- 更新時刻: 2026-12-20T16:40:00+09:00（上書きで消えたため再追記）
- **本セッションの動画は研究・検証目的。アップロード（YouTube/TikTok/Instagram等への投稿）は一切行っていない。PRODUCTION_LOG.md等の台帳にも未反映**（ユーザー指示）。
- 実施内容:
  1. **GPT-6.3 Astra用リポジトリ情報を3ファイルに記録**（すべてCドライブ保存・他セッション参照可）:
     - `loop/GPT-6.3-Astra-repositories.md` — 25リポジトリ（Codex/Skills/Superpowers/Context7/Playwright MCP/Serena/Repomix/MarkItDown/Stickman Video Director 等）
     - `loop/GPT-6.3-Astra-open-source-repos.md` — 19リポジトリ（motion-design-skill/Motion/Remotion Skills/Blender/Three.js/GSAP/Manim/Lottie/librosa/WhisperX 等、anatomy-reveal のURL要確認）
     - `loop/GPT-6.3-Astra-video-repair-tools.md` — 11ツール（LosslessCut/Subtitle Edit/Audacity/Whisper/Video2X/PySceneDetect/HandBrake/Audio Studio MCP 等）
  2. **Stickman Video Director 調査**: `doorlessai/stickman-video-director`（12.6k★）を `loop/stickman-video-director\` にクローン済み。中身は AIエージェント向けスキル定義（SKILL.md）で単体実行不可。OpenCodeでの試作は中止（ユーザー指示）。ディレクトリは残置。
  3. **まったく新しい動画パイプラインを構築・検証**（`blog-videos/scripts/make_1min_video_new.py`）:
     - Remotion/Node.js不要。**Python + Edge TTS + Pillow(PIL) + FFmpeg + librosa** で直接動画合成（1920×1080・30fps・48kHzステレオAAC）。
     - **OpenMontage venv に librosa を新規インストール済み**（BGMビート検出・音ハメ用）。
     - 新パイプラインで1分動画6本制作（awl / ballpoint-pen / binder の各checklist × cute/cool、いずれもテスト用・非公開）。出力先: `OpenMontage/projects/blog-videos/<slug>/<slug>_final.mp4`
  4. **技術知見（他セッション参照）**:
     - FFmpeg subtitlesフィルタは Windows ドライブレター（`C:`等）をプロトコル誤認して動かない → 字幕はPIL描画側で対応（SRTは生成済み、バーンインは未実装）。
     - PowerShellは `&&` 不可・cp932コンソール出力で日本語が文字化け（ファイル自体はUTF-8で正しく保存される）・長いコマンドは `cmd /c <batファイル>` 経由が確実。
     - **SESSION-SHARED.md は並行セッション同時編集で追記が上書きされることがある**（実際に1回消えた）→ 作業後に自セッションの追記が残っているか確認すること。
  5. **日本語記事 優先読み込みインデックス TOP1000 を作成**（ユーザー指示）:
     - `loop/md_top1000_index.md` / `.json` — docs/_posts の日本語記事から日付が新しい順に1000件（内訳: device 193 / ai 167 / desk 167 / learn 156 / business 135 / network 84 / market 58 / apps 40）。生成スクリプト `loop/reload_md_top1000.py` 同梱。
  6. **Rドライブ**: 本セッションの動画制作ではRドライブにファイルを一切作成しておらず、削除すべき不要ファイルなし。成果物はすべてCドライブ保管済み（AGENTS.mdのR:運用方針どおり）。
## ⚠️ 不整合・ズレの一覧（2026-12-20 16:51 JST確認・全セッション注意）

前項（2026-12-20 セッション更新）の調査で確認した、本ファイルおよび関連ドキュメント間の矛盾・ズレ。**次に本ファイルを更新・参照するセッションは以下を考慮すること**。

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