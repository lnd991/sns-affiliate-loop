# ブログ記事 → YouTube動画 制作・公開RUNBOOK

最終更新: 2026-12-15
対象: Loop Blog（`C:\Users\chi\Downloads\loop`）の記事を題材に、OpenMontage（Remotion/Piper）で動画を作り、YouTube Data APIで公開する一連の手順。
費用: **完全無料**（ローカルTTS・Remotion・QR生成・YouTube API。課金APIキーは使わない）

---

## 1. 全体フロー

```
ブログ記事を選ぶ（docs/_posts の日本語記事）
  → 台本化（セグメント単位の日本語原稿）
  → Piper TTSでシーンごとに音声合成 → 尺を実測してカット割りを自動設計
  → Remotion props (JSON) + 生成背景画像 + プレゼンターキャラ(口パク擬似同期)
  → レンダリング (render_demo.py) → ffprobe/フレーム抽出で検証
  → PRエンドカード（開示 + 記事URL + QRコード）を末尾に追加
  → 概要欄文面を生成（広告適用ルール §7）
  → YouTube Data APIでアップロード（非公開→処理完了→公開）
  → YouTube Studioで「有料プロモーション」申告（LoopSiteブラウザ自動操作・API不可）
  → 固定コメントで記事URLをクリック可能にする
```

## 2. 保存場所のルール（重要）

| 場所 | 中身 | 寿命 |
|---|---|---|
| `C:\Users\chi\Downloads\blog-videos\` | 最終動画・制作スクリプト保全コピー・アップロード用スクリプト・このRUNBOOK | 永続 |
| `C:\Users\chi\Downloads\blog-videos\scripts\` | 制作スクリプトの保全コピー（§5参照） | 永続 |
| `C:\Users\chi\Downloads\blog-videos\youtube-upload\` | アップローダー、`build_description.py`、サムネイル、生成メタデータ | 永続 |
| `~/.config/openmontage-youtube\` | `client_secrets.json`（OAuth設定）、`token.json`（認証トークン） | 永続。**絶対にチャットやGitに載せない・共有しない** |
| `R:\Temp\opencode\OpenMontage\` | OpenMontageクローン、`.venv`、`node_modules`、作業プロジェクト | **シャットダウンで消える**。消えたら §4 から再構築 |

入り口の成果物（2026-12-15時点）:
- 公開済み: `https://youtu.be/nnu75w-oaqs`（外付けSSD 80秒・キャラ版）
  - ローカル原本: `blog-videos\external-ssd-checklist-character.mp4`（PRエンドカード・口パク同期・キャラ拡大版）
- 5分版（公開済み）: `external-ssd-longform`（約4分48秒・28シーン）https://youtu.be/1K9IRuJVTvw ／ ショート版（公開済み）: `external-ssd-short`（縦型・約61秒）https://youtu.be/m95QGMWRw_A

---

## 3. 前提ツール

- Python 3.12（uv管理。3.10以上。3.15等の最新でも可だが依存のwheel都合で3.12推奨）
- Node.js 22.23.4+ / 24.22.1+ / 26.12.1+ のいずれか（`.node-version` = 22.23.4、実際に使用したのは26.12.1）
- FFmpeg / ffprobe
- Googleアカウント（チャンネル「AIマネー史」`UCkozCGxJ4StE4i7aso8ua-Q` の所有者）

## 4. 初期セットアップ（OpenMontage側、Rドライブ消失後の再構築も兼用）

```powershell
git clone --depth 1 https://github.com/OpenMontageInc/OpenMontage.git R:\Temp\opencode\OpenMontage
cd R:\Temp\opencode\OpenMontage
uv venv --python 3.12 .venv
uv pip install --python .venv\Scripts\python.exe -r requirements.txt piper-tts "piper-tts[ja]" qrcode google-api-python-client google-auth-oauthlib google-auth-httplib2
```

- `piper-tts[ja]` が必須。無いと日本語ボイスで `ModuleNotFoundError: pyopenjtalk` になる（Sudachi辞書も入る）
- Remotion依存は初回レンダリング時に `render_demo.py` が自動で `npm install` する。Windowsで `npm install` が `ERR_INVALID_ARG_TYPE` になったら `npx --yes npm install` を試す
- 日本語ボイス取得（約77MB。配置先は `~/.piper/models`）:

```powershell
.\.venv\Scripts\python.exe -m piper.download_voices --download-dir "$HOME\.piper\models" ja_JP-hi_fi_captain-medium
```

  - 日本語ボイスはこの1種類のみ（Piper公式カタログで確認）。`ja_JP-lessac-medium` は存在せず404になる。ただしこのモデルには話者2種（0=female／1=male）が含まれ、`speaker_id` で切り替えられる
  - Edge TTS（無料・APIキー不要）もナレーターとして使用可能: `uv pip install --python .venv\Scripts\python.exe edge-tts`。日本語ボイスは `ja-JP-KeitaNeural`（男性）／`ja-JP-NanamiNeural`（女性）の2種。MP3で出力されるため ffmpeg で22050HzモノラルWAVへ変換する（`make_videos._synthesize_edge`）

検証コマンド: `.\.venv\Scripts\python.exe -c "from tools.tool_registry import registry; print(len(registry.discover()))"` → 166ツール登録されれば正常。

## 5. 動画制作手順

### 5.1 本体スクリプト（保全コピーは `blog-videos\scripts\`）

| スクリプト | 用途 |
|---|---|
| `make_videos.py` | 複数本の原稿→音声合成→タイミング算出→props生成 |
| `build_character_one.py` | キャラ＋口パク版＋背景生成（80秒版の実績あり） |
| `build_pr_one.py` | PRエンドカード（URL/QR/開示）追加 |
| `build_longform.py` | 5分版フル制作（28シーン） |
| `verify*.py` | フレーム抽出・口パク検証（音量大/小フレーム比較） |

### 5.2 台本の作り方

- 1セグメント＝1シーン。日本語は `length_scale=0.88` で **約5.5文字/秒**（間含む）
  - 目安: 60秒 ≈ 330字、5分 ≈ 1,650字
- 題材記事の本文・まとめ節を忠実に要約し、具体名詞・数値は記事のものを使う（捏造しない）
- 長尺版で深掘りする場合は一般知識の範囲で補足し、断定しすぎない表現にする
- **構成パターンは毎回変える**（直前ペアと同一パターンを続けない。2026-12-16 ユーザー指示で明文化）:
  - A 標準型: ヒーロー→比較フック→本文callout群→統計まとめ→関連記事→案内/PR
  - B 問題提起型: ヒーロー→症状・困りごとtext_card→原因callout群→対処比較→手順callout群→統計→案内/PR
  - C チェックリスト順行型: ヒーロー→番号付き確認calloutを順に→途中比較→統計→案内/PR
  - D Q&A型: ヒーロー→疑問形callout（なぜ？/どうする？）と回答calloutの往復→統計→案内/PR
  - E ビフォーアフター型: ヒーロー→ビフォーアフター比較→手順callout群→統計→案内/PR
  - 選択はslugの決定的ハッシュでもよいが、直前ペアと異なるパターンを選ぶこと。ショートは `variation.short_pattern` の3パターンを回転（hero-tips-stat／hook-compare-tips／tips-progress）
- デザイン・ナレーション・キャラクターも毎回変える（`variation.py`）: ナレーター8設定／BGM／背景順／アクセント色／字幕サイズ／キャラ順序（カテゴリ代表が開幕し、以降はslug依存のステップ・方向で回転）／ヒーロー背景トピック。ショートのサムネイルは専用生成（`make_short_thumbnails.py`、1080×1920・タイトルパネル＋バッジ＋カテゴリチップ＋ブランド帯で毎回差別化）を使い、動画フレーム流用にしない。**2026-12-17追加**: レイアウトが単調にならないよう make_market_thumbs_varied.py の4レイアウト（L1写真パネル／L2大数字グラデ／L3スプリット／L4写真＋大数字スクライム）を動画ごとにローテーションする。アクセントはカテゴリ色系（marketならローズ）で統一し、数字・写真・配色の組み合わせを変える

### 5.3 音声合成

- リポジトリの `tools/audio/piper_tts.py`（`PiperTTS`）をPythonから呼ぶ
- **ナレーターロスター（`variation.VOICE_VARIANTS`、2026-12-15追加）**: 無料日本語ボイス4種（Piper女性／Piper男性／Edge Keita男性／Edge Nanami女性）×速度違いの8設定から、slugで決定的に選ぶ（`variation.voice_for(slug)`）。ナレーターは記事ペア単位（通常＋ショート共通。ショートは通常版のセグメントWAVを再利用するため）で記録し、直前動画と声が被らないようにする。meta.jsonの `voice` フィールドに記録され、ビルダーはvoice不一致時は再合成する
  - Piper: `model="ja_JP-hi_fi_captain-medium"`, `speaker_id` 0/1, `length_scale` 0.84〜0.94
  - Edge: `edge_tts.Communicate(text, voice, rate="+10%"等)` → ffmpeg変換
  - 2026-12-15以前の公開動画は全てPiper女性・`length_scale=0.88`（voiceフィールドなし）。光回線ペアから新ロスター適用（Edge Keita）
- Windowsでは `piper` コマンドがPATHにある必要があるため、実行前に `.venv\Scripts` をPATH先頭へ
- 各セグメントのWAV尺を実測し、0.5秒の無音を挟んで連結。カットの開始/終了時刻はこの実測値から自動決定する（ズレ防止）

### 5.4 映像（Remotion）

- 方式: 同梱コンポジション `Explainer` に自作props JSONを流す（`render_demo.py <slug>` が `remotion-composer/public/demo-props/<slug>.json` をレンダリング）
- ショート版は縦型コンポジション `ExplainerVertical`（1080×1920）を `Root.tsx` に追加し、`npx remotion render` で直接レンダリングする。`PrEndCard` は幅1400px未満で縦積みレイアウトに切り替わる（QR 280px）。`render_demo.py` は横型 `Explainer` 固定なのでショートには使わない
  - **公開前の必須確認（2026-12-16追加）**: レンダリング後に `ffprobe` で 1080×1920 であることを確認し、アップロード後は `https://www.youtube.com/shorts/<動画ID>` が 200 のまま（`/watch?v=` へリダイレクトされない）であることを確認する。横型のままアップすると Shorts として認定されず通常動画扱いになる（市場ショート4本で発生）
- シーン種別: `hero_title` / `callout` / `comparison` / `stat_card` / `bar_chart` / `text_card` / `pr_endcard`
- 背景: PILでシーンごとに生成（斜めグラデーション＋円のぼかし＋波＋ドット柄）。`backgroundImage` + `backgroundOverlay: 0.32–0.4` で敷く。単色の使い回しをしない
- 日本語フォント: 同梱フォントはLatinのみだが、Chromeのフォールバックで日本語は正常描画される（フレーム抽出で毎回確認）

### 5.5 プレゼンターキャラ（口パク擬似同期・複数キャラ交代制）

- 実装: `remotion-composer/src/components/PresenterMascot.tsx`（SVG）。揺れ・瞬き・腕振り＋吹き出しラベル付き
- **キャラは全13種を用意しシーン毎に交代させる**（`variant`: `robot` / `cat` / `fox` / `penguin` / `dog` / `rabbit` / `bear` / `owl` / `human` / `ai` / `panda` / `turtle` / `pigeon`、overlayの `character` フィールドで指定）。配置（`position`: 左下/右下）も交互に変えて見飽きを防ぐ。キャラ毎のアクセント色も変える
- **カテゴリ担当キャラ**（ブログ6カテゴリ `docs/_data/editorial.yml`、§5.5c参照）: デスク環境=`bear`／PC・機器=`robot`／回線・通信=`owl`／学び・スキル=`human`／実務・事業=`fox`／AI活用=`ai`。担当キャラが動画の最初に登場し、以降は全ロースターを回転する
- 全キャラのプレビュー: `character-catalog-v2.mp4`（ビルドは `build_character_catalog.py`）
- 口の開き具合: **ナレーションWAVのフレーム毎RMS音量**（30fps、平滑化、正規化）を `envelope` としてpropsに渡し、無音区間では口が閉じる
  - 検証方法: 音量最大フレームと最小フレームを抽出して口の開きを目視比較（`verify_lipsync.py`）
- サイズ: `scale` 指定（ヒーロー・統計・テキストシーン1.38、それ以外1.18）
- 非表示シーン: `comparison` と `bar_chart` と `pr_endcard`（カード/QRを隠さないため）
- 音素単位のリップシンクではない（音量連動のみ）。その旨は視聴者に見える範囲では問題なし

### 5.5b 品質テンプレート（2026-12-15〜の標準、サンプル検証済み）

- **明るい背景**: 暗色グラデーションではなく、記事に関連した明るいイラスト背景をPILで生成（`make_light_backgrounds.py`: 空と山の景色／デスク＋ノートPC＋SSD／コネクタのフラットデザイン／棚と収納）。`backgroundOverlayColor: "255,255,255"` の白ウォッシュ＋濃色文字（`#1F2937`）＋白カード（`rgba(255,255,255,0.94)`）で可読性を確保。テーマは `themeConfig` で明色化（`backgroundColor: #F0F9FF` 等）
- **フォント（見やすく、少し可愛く）**: 見出しは Zen Maru Gothic（Bold/Black）、本文・字幕は M PLUS Rounded 1c（Regular/Bold）。いずれもSIL OFLの無料フォントで、`remotion-composer/src/fonts/` にTTFを同梱し `lib/localFonts.ts` の `loadJapaneseFonts()` で登録する（取得元: github.com/google/fonts の `ofl/mplusrounded1c` および `ofl/zenmarugothic`。TTF本体は各3〜4MBのためリポジトリには載せず再ダウンロードする）。コンポーネントのフォントスタックはJPフォントを先頭に置く（`apply_jp_fonts.py` で一括適用）。テーマの文字色は明色背景用の濃色（`#1F2937`）を基本とし、アクセントは `#0284C7` 系で統一する
- **句切り字幕（焼き込み）**: ナレーション文を「、」「。」で割った句ごとに1ページ表示（`WordCaption`、`pageBreakAfter: true` 全句、`wordSeparator: ""`）。タイミングはセグメント内を文字数比例で按分（Piperの単語時刻は無いため）。`captionStyle` は横型 `fontSize:44 / bottomOffset:72`、縦型ショートはプラットフォームUIを避けるため `bottomOffset: 620`。**PRエンドカードのセグメントには字幕を出さない**（開示文を隠さないため）
- **手続き的BGM（複数バリエーション・明るい系が標準）**: `generate_bgm.py` が著作権フリーの自作ループWAVを生成する。旧来のAm起点で暗い曲（`mellow`）は通常使わず、明るい系から動画毎に選ぶ（`variation.music_track()`）: `bright`（爽やかポップ C-G-Am-F）／`sunny`（陽気）／`playful`（弾む五音階メロディ）／`calm`（穏やかで明るい）／`news`（情報番組風）。propsの `audio.music` で `volume: 0.16〜0.20 / offsetSeconds: 0〜15 / fadeIn 1.5s / fadeOut 2s / loop: true`。ナレーション平均-16dBに対しBGMは無音区間で-27dB程度を確認。サンプルv4は `sunny` を使用
- **場面転換フェード**: `Explainer.tsx` の `SceneFade` ラッパーで各シーンを0.25秒フェードイン/アウト（最初はインのみ、最後はアウトのみ）。硬いカット切り替えを廃止
- サンプル: `external-ssd-quality-sample-v4.mp4`（冒頭4シーン・約48秒、PC・機器カテゴリ担当ロボット登場、背景4種、句字幕＋明るいBGM `sunny`＋フェード入り、GPU併用描画）。ビルドは `build_quality_sample.py`

### 5.5c バリエーション規則（見飽き防止・必須、2026-12-15 ルール化）

- **動画ごとにキャラと背景を変えること**。同じ顔・同じ背景のまま量産しない
- 決定方式: `projects/blog-videos/variation.py` が動画slugから決定的に決める（`presenter_for` / `background_for` / `video_variant`）。同じslugでは再現され、別slugでは通常別の組み合わせになる
  - キャラ: 記事カテゴリの担当キャラが冒頭に登場（`CATEGORY_CHARACTERS`: desk=bear / device=robot / network=owl / learn=human / business=fox / ai=ai）。カテゴリ未指定時はslug由来の開始キャラ。以降は13種ロースターを順に回転し、左右配置の開始側も動画毎に変える
  - BGM: トラック名（bright/sunny/playful/calm/news の重み付き選択）、開始オフセット（0/5/10/15秒）、音量（0.16〜0.20）
  - 背景: 明るい背景プール（空/デスク/コネクタ/棚）の順序を動画毎に回転。ヒーロー背景は記事トピック優先（`TOPIC_HERO`）＋回転で調整
- **動画内でも交代させる**: キャラは原則シーン毎に交代、配置も左右交互。背景は連続シーンで同一にしない（`background_for` が保証）
- **ショートも同様に差別化する**（2026-12-15 ユーザー指摘）: ショートは全て同じ骨格（hero→tips→stat→PR）にならないよう、`variation.short_pattern()` のパターン（`hero-tips-stat` / `hook-compare-tips` / `tips-progress`）を動画ごとに交代させ、尺（45〜90秒）・冒頭の見せ方・場面タイプの順序も変える。通常動画よりテンプレート感が出やすい形式なので、特に意識する
- **直前動画との照合**: 制作前に前回制作動画の `meta.json` の `variation` 記録と比較する。開始キャラと初背景の両方が前回と同一の場合は `VARIANT_SALT` を1ずつ増やして回避し、使用したsaltをmetaに記録する
- 記録: 各動画の `meta.json` に `variation`（seed、offset、BGM設定、キャラ順、背景順）を保存する。§10 の公開実績にも開始キャラ・ヒーロー背景を1行で残す
- 新しい記事トピックで背景が足りない場合は、`make_light_backgrounds.py` にテーマ背景を追加してプールに登録する（プール自体も増やすと変化がさらに大きくなる）

### 5.5d サムネイルとキャラクターの見た目改善（2026-12-17 ユーザー指摘）

- **サムネイルの画一化防止**: 全動画で同じレイアウト（タイトルパネル＋バッジ＋カテゴリチップ＋ブランド帯の固定配置）にならないよう、配置順・背景色・アクセント色を動画ごとに変える。`make_short_thumbnails.py` / `make_market_thumbs_varied.py` のレイアウトパターン（L1写真パネル／L2大数字グラデ／L3スプリット／L4写真＋大数字スクライム）をローテーションし、数字・写真・配色の組み合わせを毎回変える。カテゴリ色系で固定せず、動画毎にアクセント色を変える
- **キャラクターのサイズ拡大**: `scale` を現在の1.38（ヒーロー・統計・テキスト）/1.18（その他）から引き上げ、特にショート（縦型1080×1920）ではキャラクターを画面内でより大きく配置して視認性を確保する。口パクの視認性も考慮して、非表示シーン（comparison／bar_chart／pr_endcard）以外では原則表示し、左右配置も交互に変える
- **字幕とデザインの重なり・改行タイミング改善**: 字幕句の長さは16文字で分割し、デザイン要素（キャラ吹き出し・カード・QR・URL・BGMクレジットなど）と重ならない配置を確保する。改行は句読点（「、」「。」）や意味の切れ目で行い、途中で途切れる文章にならないようにする。レンダリング後のフレーム抽出で、字幕がデザインと被っていないか、改行が自然かを毎回目視確認する

### 5.6 PRエンドカード（広告＋URL導線）

- 実装: `remotion-composer/src/components/PrEndCard.tsx`（`pr_endcard` シーン）
- 内容: 「PR・広告」バッジ、タイトル、**記事URL（画面表示）**、**QRコード画像**、下部に開示文
- QR生成: Python `qrcode` ライブラリで記事URLからローカル生成し `remotion-composer/public/qr/` に配置
- 音声でも「広告のお知らせです」と読み上げるセグメントを末尾に置く
- 画面に焼いたURL/QRはクリックできない（QRはスマホ読み取り用）。クリック可能な導線は §9 の固定コメント＋概要欄

### 5.7 レンダリングと検証

```powershell
py -3.15 render_demo.py <slug>   # または .venv の python（標準ライブラリのみ使用）
```

#### GPU併用レンダリング（2026-12-15〜標準）

- 標準構成: `npx remotion render ... --codec h264 --gl=angle --hardware-acceleration=if-possible --concurrency=16`
  - `--concurrency=16`: このPCの論理コア数（上限値。Remotionはコア数超えをエラーにするため、これ以上は増やせない。既定値からの増速実測あり）
  - `--gl=angle`: ChromiumのラスタライズをANGLE（WindowsではD3D11経由の実GPU）で実行。CPUワーカーは従来どおりフレーム進行を駆動（CPU+GPUのバランス構成）
  - `--hardware-acceleration=if-possible`: 符号化をNVENC（system ffmpegに `h264_nvenc` がある場合）に自動選択。無ければlibx264へ自動フォールバック
  - `render_demo.py` には上記フラグを標準で付与済み。純CPUへ戻す場合は環境変数 `OPENMONTAGE_CPU_ONLY=1`
- 実測（同一props・600フレーム、2026-12-15）: CPU版 105.1秒 → GPU併用版（既定並行数）30.3秒 → GPU併用＋`--concurrency=16` 25.4秒。Vulkan描画も25.4秒で同等（採用は実績のあるANGLE）。全1437フレーム版も45〜50秒で完了
- GPU利用率をこれ以上上げる手段: 並行数の上限はコア数（16）で頭打ちで、スポット実測は約25〜34%。利用率100%に寄せる人工的な負荷（遅いNVENCプリセット等）は総時間を延ばすため採用しない。複数動画の並列実行で複合的に上げる場合は各 `--concurrency=8` に分割する（未検証）
- 品質検証: GPU版とCPU版の同フレーム平均画素差は各チャンネル1未満（0〜255尺度）で目視差なし。ファイルサイズもほぼ同一（CPU版 20,182,875B / NVENC版 20,179,317B）
- GPU使用実測: VRAM使用量が約0.9GB→2.3GBへ増加、利用率約33%・電力13〜15W（DOMラスタライズ中心のため3D負荷より軽い）
- 注意: 旧RemotionではANGLEにメモリリークの報告があった（v2.4時代）。長編（5分級）で初回使用する際はフレーム抽出で異常がないか必ず確認すること。異常時はCPU版へフォールバック

検証チェックリスト:
- バリエーション確認: `meta.json` の `variation` 記録があり、開始キャラ・ヒーロー背景が直前動画と異なること（§5.5c）
- `ffprobe` で映像/音声ストリーム・尺・サイズを確認
- 複数時刻でフレーム抽出し、文字化け・レイアウト崩れ・キャラ被りを確認
- `ffmpeg -af volumedetect` で音量（目安: 平均 -16dB前後、最大 -3dB程度で無音・クリッピングなし）

成果物は `projects/demos/renders/<slug>.mp4` に出るので、プロジェクト側 `renders/final.mp4` と永続側 `Downloads\blog-videos\` へコピーする。

---

## 6. YouTubeアップロード（Data API・コマンド1つ）

### 6.1 初回セットアップ（1回だけ・ユーザー作業）

1. Google Cloud Consoleでプロジェクト作成（例: `openmontage-youtube`）
2. **YouTube Data API v3** を有効化
3. OAuth同意画面を作成（External）。**公開ステータス「テスト中」の間はテストユーザーのみ許可される**ため、同意画面の「テストユーザー」に、許可時に使うGoogleアカウントを**明示的に追加**する（プロジェクト所有者でも自動では含まれない）
4. 認証情報 → OAuthクライアントID（デスクトップアプリ）を作成しJSONをダウンロード
5. 保存先: `~/.config/openmontage-youtube/client_secrets.json`
   - ダウンロード時のファイル名（`client_secret_....json`）のまま渡された場合は `client_secrets.json` にリネームする
   - **中身はチャットに貼らない・Gitに入れない**

### 6.2 アップローダー

`blog-videos\youtube-upload\upload_to_youtube.py`（本体はOpenMontage側 `scripts/upload_to_youtube.py`、保全コピーと同期させること）

- 方式: 公式サンプル（`google-api-python-client` + `google-auth-oauthlib`、レジューム＆リトライ）を土台に拡張
- 必須スコープ: `https://www.googleapis.com/auth/youtube`（管理用）
  - `youtube.upload` のみだと `channels.list` 等が403（insufficient scopes）になるため使用しない
- 認証: 初回はブラウザ同意 → `token.json` をクライアントシークレットと同じフォルダにキャッシュ。以後はアクセストークン（1時間）を自動リフレッシュし、画面は出ない
- スコープ互換チェック: `token.json` の `scopes`（リスト形式）を判定する（旧 `scope` 文字列形式との混同で毎回再認証になるバグを修正済み）
- テストモードの注意: リフレッシュトークンは7日で失効する。恒常運用では同意画面を「本番環境に公開」に切り替えると失効しなくなる（パスワード変更・取り消し・6か月未使用時は別途失効）
- 【2026-12-15 切替済み】公開ステータスは「本番環境」に切替完了。実施内容: データアクセスへ `auth/youtube`（機密スコープ）を登録、ブランディングへブログのホームページ／プライバシーページURLを設定し、承認済みドメイン `lnd991.github.io` を追加（既存のSearch Console確認済みプロパティで受理）、「アプリを公開」で公開。切替後に旧トークンを削除して本番発行トークンを取り直し済み（チャンネル照合成功）。機密スコープの未検証上限（100人）には該当するが所有者個人利用では問題なし。一般公開ユーザー向けの検証申請は別途必要（未実施）

### 6.3 実行例（PowerShell）

```powershell
$desc = Get-Content "C:\Users\chi\Downloads\blog-videos\youtube-upload\external-ssd-longform-description.txt" -Raw
.\.venv\Scripts\python.exe scripts\upload_to_youtube.py `
  --file "C:\Users\chi\Downloads\blog-videos\blog-videos\external-ssd-longform.mp4" `
  --title "外付けSSDの導入前確認を詳しく解説｜接続端子と保存範囲" `
  --description $desc `
  --keywords "外付けSSD,SSD,導入前確認,接続端子,容量,バックアップ,ガジェット" `
  --category 28 --privacy-status private --publish-after-upload `
  --channel-id UCkozCGxJ4StE4i7aso8ua-Q `
  --thumbnail "C:\Users\chi\Downloads\blog-videos\youtube-upload\ssd-thumbnail.jpg"
```

- `--dry-run` で認証なしにリクエスト内容だけ確認できる
- `--export-dir` を渡すと export_bundle の `metadata/metadata.json` + `video/output.mp4` を自動で読む
- `--publish-after-upload`: 非公開で上げて処理完了をポーリングし、完了後に公開へ切り替える（推奨フロー）
- `--channel-id`: 認証後に `channels.list(mine)` でチャンネルIDを照合し、別チャンネルならアップロード前に停止する
- クォータ（公式ドキュメント確認時点）: `videos.insert` は専用枠で1日100回（コスト1/回）。サムネイル設定は別枠10,000ユニット/日側でコスト50

### 6.3b アップロード制限（2026-12-15確認）

制限はAPI側とチャンネル側の2系統ある。数値は出典つきで記録する。

**APIクォータ（当プロジェクト `ferrous-cursor-279901` の実測、Cloud Console「割り当てとシステム上限」）**

| メトリクス | 割当 | 2026-12-15時点の使用量 |
|---|---|---|
| Video Uploads per day（`videos.insert` 専用枠） | **100回/日** | 5回 |
| Video Uploads per minute | 100回/分 | 0回 |
| Queries per day（通常API・サムネイル設定など） | 10,000ユニット/日 | 586（5.86%） |
| Queries per minute | 1,800,000 | 2 |
| Search Queries per day | 100回/日 | 0回（検索系APIは高コストのため通常運用では使わない） |

- アップロードは1本=1回消費（専用枠）。通常＋ショートのペアを毎日作っても上限（100回/日）には当たらない。律速になるのはAPI側ではなくチャンネル側の日次制限と制作時間
- クォータは太平洋時間で日次リセット。超過時は403 `quotaExceeded` になる

**チャンネル側の制限（YouTube公式ヘルプ確認）**

- **1日のアップロード本数に上限がある**（デスクトップ/モバイル/API共通）。数値は非公開で、機能アクセスの段階で変わる: 標準=「limited daily limit」、電話番号認証（中級）=「limited」、チャンネル履歴/本人確認（上級）=「higher daily limit」。自分の段階は Studio → 設定 → チャンネル → 機能の確認資格 で確認できる
- 当チャンネルはカスタムサムネイル設定が動作しているため電話番号認証（中級）済み。15分超の動画もアップロード可能（現行の通常動画は4〜5分で無関係）
- 失敗時は段階を上げる（本人確認=ID/動画）か、24時間待つ。コミュニティガイドライン違反（ストライク）があると制限が強まる

**形式・サイズ等の制限**

- Shorts: **3分以内**、最大1080p（縦1080×1920で運用中。現行ショートは約66秒）
- タイトル100文字まで／概要欄5,000文字まで
- Studioの一括アップロードは15ファイルまで（API経由の当フローには無関係）
- 対応フォーマットにMP4あり（現行のH.264 MP4で問題なし）

### 6.4b 他プラットフォームへの自動投稿（2026-12-15調査メモ）

YouTubeのData APIアップロードと同等の「コマンド1つ」で投稿できる公式APIは両方にある。ただし審査・監査が前提で、登録作業が先に必要（未実施）。

**Instagram（Meta Graph API / Instagram Platform・Content Publishing）**
- 前提: プロアカウント（クリエイター/ビジネス）＋（方式によりFacebookページ連携）。権限 `instagram_content_publish`（Instagramログイン方式では `instagram_business_content_publish`）
- 手順: メディアコンテナ作成（`media_type=REELS`）→（ローカルファイルは `rupload.facebook.com` へのレジューム可能アップロード、または公開URL方式）→ ステータス確認 → `media_publish` で公開。スクリプト化可能
- レート制限: 24時間あたりAPI公開100投稿まで（`GET /<IG_ID>/content_publishing_limit` で現在使用量を確認できる）
- 注意: 公開利用にはAdvanced Access（アプリ審査）が必要。自分のアカウントでのテストはアプリロール範囲で可能。広告開示は `is_paid_partnership` / `branded_content_sponsor_ids`（Facebookログイン方式のみ）

**TikTok（Content Posting API・Direct Post）**
- 前提: Developer Portalでアプリ登録＋Content Posting API（Direct Post有効化）＋ `video.publish` スコープでユーザーの認可（アクセストークン）
- 手順: Creator Info取得 → `post/publish/video/init`（`FILE_UPLOAD` でチャンクアップロード、または検証済みドメインからのURL取得）→ ファイル送信 → ステータス確認。スクリプト化可能
- **重要**: アプリが監査（audit）に合格するまで、直接投稿はすべて非公開（本人のみ表示）に制限される。公開投稿には監査合格が必要
- 投稿前にCreator Info取得と、ユーザーの同意（投稿内容・公開範囲の確認）がガイドライン上必要

**結論**: どちらも技術的にはコマンド一発化できる。着手前に必要なのは (1) InstagramはMetaアプリ作成＋プロアカウント連携、(2) TikTokは開発者アプリ登録＋監査対応。YouTubeと違い「登録すれば即公開」にはならない点が最大の差。

**アカウント確認結果（2026-12-15、LoopSiteブラウザ）**
- Instagram: `ai.money.history` にログイン済み。設定にプロフェッショナル用メニュー（インサイトとツール）がありプロアカウントの可能性が高い。Facebook側は未ログインでMeta Business Suiteに入れず、Facebookページ連携の有無は未確認
- TikTok: `@ai.money.history` にログイン済み（www.tiktok.com）。ただし開発者ポータルは専用の開発者アカウントログイン/登録が必要で未実施
- アップロードスクリプトは先行作成済み: `upload_to_instagram.py`（レジューム可能アップロード方式）／`upload_to_tiktok.py`（Direct Post、チャンクアップロード）。認証情報は `~/.config/social-upload/` に保存する設計。アプリ登録後に使用可能

### 6.4 公開後の必須手作業

- **有料プロモーション申告**: APIからは設定できない（YouTube Data API v3 の `videos` リソースに paid promotion 用フィールドは存在しない。`status.containsSyntheticMedia` のようなAI開示とは別項目）
  - **標準手順（2026-12-15〜）: LoopSiteブラウザでの自動操作**。動画編集画面 `studio.youtube.com/video/<id>/edit` を開き、「詳細設定を表示」でセクションを展開→「はい、この動画には有料プロモーションが含まれています」を選んで保存し、リロード後に選択が維持されるか検証する。注意: このラジオ（`tp-yt-paper-radio-button`）はスナップショットの通常クリックではチェックが入らないことがあるため、要素の `click()` を直接実行して `aria-checked=true` を確認すること（2026-12-15実測）。UI変更等で自動操作に失敗した場合は手動フォールバックとしてユーザーに知らせる
  - PRエンドカードやアフィリエイトを含む動画は申告対象。概要欄冒頭の【広告・PR】開示とセットで行う

---

## 7. 広告の適用ルール（ブログと同_logic）

ブログ側（`docs/_layouts/post.html`）と揃える:

1. 記事に固有 `affiliate_link` がある → 動画の概要欄にその直接リンクを掲載する（開示付き）
   - Amazonの場合は開示文「※Amazonアソシエイトとして、適格販売により収入を得ています。表示価格や在庫は変動する場合があります。」を併記
2. 無い場合 → カテゴリ別スポンサー（A8）を概要欄末尾に掲載する
   - desk=オフィスコム / device=PC WRAP / network=フレッツ光 / learn=CJ School / business=EasyFactor
3. 動画内のPRエンドカードは常に「記事URL＋QR＋開示文」（記事ページ自体がブログ側の広告表示として完結する形を維持）

実装:
- `blog-videos\youtube-upload\build_description.py` … 記事front matter＋（任意で）尺メタから概要欄文面（チャプター付き）を生成
- `blog-videos\youtube-upload\update_published_description.py` … 公開済み動画の概要欄へ後から直接リンクを追加（取得→挿入→更新→再取得で検証）

適用可否の線引き:
- ✅ 可: 概要欄・固定コメントへのアフィリエイト/スポンサーリンク（開示付き）、自作PRエンドカードでの紹介（バナー画像をカードの一部として静止表示する場合は案件条件を確認）
- ❌ 不可: 他社CM動画の焼き込み（プリロール等のブロードキャスト広告の埋め込みは規約違反）、AdSense/AdMax等の表示広告ユニットの転用（ウェブページ配信専用のため）
- ⚠️ 注意: A8案件ごとに動画・SNSプロモーション禁止の条件がある場合がある。直接リンクを入れる場合は案件条件を確認し、迷う場合は記事URL経由（QR/固定コメント）に留める

---

## 8. クリック可能な導線の現実解

- 動画に焼いたURL/QRはクリックできない（QRはスマホ読み取り用21）
- 外部URLへの情報カード（画面右上の i）は **YouTubeパートナープログラム参加者限定**（Studioでボタン無効＋理由ツールチップを確認済み）
  - 本格参加の条件: 登録者1,000人 ＋ 過去12か月4,000時間（または90日Shorts1,000万回）＋審査。500人枠は早期アクセス（限定機能先行）で、リンクカードや広告収益の対象ではない
- 現実解（実施済み）:
  1. 概要欄の冒頭に記事URLと直接アフィリエイトリンク
  2. **固定コメント**に記事URL（自動でクリック可能なリンクになる）
  3. 動画内QRコード（スマホ向け）

### 固定コメントの付け方（APIは権限不足で使えないためブラウザ操作）

- コメント投稿API（`commentThreads.insert`）は `youtube.force-ssl` スコープが必要で、管理スコープだけでは403になる
- 代替: LoopSiteブラウザ（実ブラウザ接続）で視聴ページを開き、コメント欄に投稿 → コメントの「その他の操作」→「固定」→ 確認ダイアログで固定
- 固定されると「@チャンネルさんによって固定されています」と表示されることをスクリーンショットで確認する

---

## 9. トラブルシューティング

| 症状 | 原因と対処 |
|---|---|
| OAuthで403 `access_denied` / 「テストユーザーとして承認されたユーザーのみ」 | 同意画面のテストユーザーに未登録。Cloud Console → OAuth同意画面 → テストユーザー追加に、許可に使うGoogleアカウントを登録する |
| APIで403 `insufficient authentication scopes` | スコープ不足。`youtube.upload` では `channels.list`/`videos.update` 等が使えないため管理スコープ `auth/youtube` を使う。旧トークンが残っている場合は `token.json` の `scopes` を確認し、必要なら削除して再同意 |
| 実行のたびに許可URLが出る | トークンのスコープ判定バグ（`scopes` リスト vs `scope` 文字列）を修正済み。直った版を使うこと。再同意が繰り返される場合はテストモードの7日失効を疑う |
| チャンネル照合で停止した | 認証したアカウント/チャンネルが想定と違う。`token.json` を削除し、正しいアカウントで許可し直す |
| Piperで日本語が `pyopenjtalk` エラー | `piper-tts[ja]` 未導入。追加する（§4） |
| `ja_JP-lessac-medium` が404 | その名前のボイスは存在しない。正しくは `ja_JP-hi_fi_captain-medium` |
| `npm install` が `ERR_INVALID_ARG_TYPE` | `npx --yes npm install` を試す（README記載） |
| レンダリングが重い/長い | 5分版は約8,600フレーム。バックグラウンド実行して完了通知を待つ（ポーリングしない） |
| Rドライブの環境が消えた | §4で再構築。成果物とスクリプト保全コピーは永続側にあるため、制作は継続可能 |

---

## 10. 公開実績と現在地（2026-12-15）

> 重複防止の台帳は `PRODUCTION_LOG.md`（リポジトリの `youtube-workflow/PRODUCTION_LOG.md` と同一内容）。記事を選ぶ前に必ず照合すること。

- 外付けSSD 5分版（通常動画）: https://youtu.be/1K9IRuJVTvw
  - `external-ssd-longform`、28シーン・約4分48秒。概要欄に記事URL＋Amazon直接リンク＋開示＋チャプター適用済み。サムネイル設定済み
  - 有料プロモーション申告: 実施済み（2026-12-15、ユーザー操作。今後はLoopSiteブラウザ自動操作が標準）
- 外付けSSD ショート版（縦型）: https://youtu.be/m95QGMWRw_A
  - `external-ssd-short`、1080×1920・約61秒（`ExplainerVertical` コンポジション使用）。タイトルに `#Shorts` を付与
  - 有料プロモーション申告: 実施済み（2026-12-15、ユーザー操作。今後はLoopSiteブラウザ自動操作が標準）
- 外付けSSD 80秒版（旧・横型キャラ版）: https://youtu.be/nnu75w-oaqs はユーザー判断により削除済み（APIで not found を確認）
- 自宅Wi-Fi 5分版（通常動画・品質テンプレート初適用）: https://youtu.be/OVyOwTDpqfE
  - `home-wifi-security-longform`、23シーン・約4分07秒。カテゴリ担当フクロウ登場、BGM=`bgm-bright`、丸みフォント（Zen Maru Gothic / M PLUS Rounded 1c）適用。概要欄に記事URL＋Amazon直接リンク＋開示＋チャプター適用済み
  - 有料プロモーション申告: 実施済み（2026-12-15、LoopSiteブラウザ自動操作。リロード後も「はい」選択が維持されることを確認）
- 自宅Wi-Fi ショート版（縦型・66秒）: https://youtu.be/KlS9jFQmHaA
  - `home-wifi-security-short`、1080×1920。字幕はプラットフォームUI回避のため `bottomOffset: 620`
- イヤホン通常動画（3分37秒）: https://youtu.be/leoQ8temvC8
  - `earphone-checklist-longform`、22シーン。カテゴリ担当ロボット登場、BGM=`bgm-playful`、ヒーロー背景はconnectorでWi-Fi版と差別化。概要欄に記事URL＋Amazon直接リンク＋開示＋チャプター適用済み
  - 有料プロモーション申告: 実施済み（2026-12-15、LoopSiteブラウザ自動操作。リロード後も「はい」選択が維持されることを確認）
- イヤホン ショート版（縦型・66秒）: https://youtu.be/ETzd00k9cok
  - `earphone-checklist-short`、1080×1920、BGM=`bgm-bright`
  - 有料プロモーション申告: 実施済み（2026-12-15、LoopSiteブラウザ自動操作。リロード後も「はい」選択が維持されることを確認）
- デスク環境チェックリスト通常動画（4分07秒）: https://youtu.be/eYgiSGJuvdM
  - `home-desk-checklist-longform`、22シーン。カテゴリ担当クマ登場、BGM=`bgm-calm`（salt=4）、ヒーロー背景はshelf。概要欄に記事URL＋A8リンク（オフィスコム）＋開示＋チャプター適用済み
  - 有料プロモーション申告: 実施済み（2026-12-15、LoopSiteブラウザ自動操作。リロード後も「はい」選択が維持されることを確認）
- デスク環境ショート版（縦型・66秒）: https://youtu.be/YQAXEkRm5RM
  - `home-desk-checklist-short`、1080×1920、hook-compare-tips構成、BGM=`bgm-calm`
  - 有料プロモーション申告: 実施済み（2026-12-15、LoopSiteブラウザ自動操作。リロード後も「はい」選択が維持されることを確認）
- 動画編集スクール通常動画（4分22秒）: https://youtu.be/RobG8KCZIJ8
  - `video-school-checklist-longform`、21シーン。カテゴリ担当人間登場、BGM=`bgm-playful`、ヒーロー背景はsky。概要欄に記事URL＋A8リンク（CJ School）＋開示＋チャプター適用済み
  - 有料プロモーション申告: 実施済み（2026-12-15、LoopSiteブラウザ自動操作。リロード後も「はい」選択が維持されることを確認）
- 動画編集スクール ショート版（縦型・75秒）: https://youtu.be/-OH8oQmU1jQ
  - `video-school-checklist-short`、1080×1920、hero-tips-stat構成、BGM=`bgm-sunny`
  - 有料プロモーション申告: 実施済み（2026-12-15、LoopSiteブラウザ自動操作。リロード後も「はい」選択が維持されることを確認）
- 経費通常動画（4分08秒）: https://youtu.be/d4igYLeRnTs
  - `home-office-expenses-longform`、20シーン。カテゴリ担当キツネ登場、BGM=`bgm-sunny`、ヒーロー背景はshelf。概要欄に記事URL＋A8リンク（弥生シリーズ）＋開示＋チャプター適用済み
  - 有料プロモーション申告: 実施済み（2026-12-15、LoopSiteブラウザ自動操作。リロード後も「はい」選択が維持されることを確認）
- 経費ショート版（縦型・84秒）: https://youtu.be/HuuHvpvBz24
  - `home-office-expenses-short`、1080×1920、tips-progress構成、BGM=`bgm-playful`。長い字幕句は16文字で分割してはみ出しを防止
  - 有料プロモーション申告: 実施済み（2026-12-15、LoopSiteブラウザ自動操作。リロード後も「はい」選択が維持されることを確認）
- 光回線通常動画（3分55秒）: https://youtu.be/8CLI0YlDZhU
  - `home-internet-line-longform`、21シーン。カテゴリ担当フクロウ登場、BGM=`bgm-calm`、ヒーロー背景はconnector。概要欄に記事URL＋A8リンク（とくとくBB光 mini）＋開示＋チャプター適用済み。ナレーターは新ロスター初の `edge-keita`（Edge KeitaNeural男性・rate+10%）
  - 有料プロモーション申告: 実施済み（2026-12-15、LoopSiteブラウザ自動操作。リロード後も「はい」選択が維持されることを確認）
- 光回線ショート版（縦型・94秒）: https://youtu.be/0VwL4GP0W6Y
  - `home-internet-line-short`、1080×1920、hero-tips-stat構成、BGM=`bgm-playful`、ナレーターは通常版と共通の `edge-keita`
  - 有料プロモーション申告: 実施済み（2026-12-15、LoopSiteブラウザ自動操作。リロード後も「はい」選択が維持されることを確認）
- 動画編集PC通常動画（3分35秒）: https://youtu.be/PkLNjVleLiw
  - `video-edit-pc-longform`、21シーン。カテゴリ担当ロボット登場、BGM=`bgm-bright`、ヒーロー背景はdesk。概要欄に記事URL＋A8リンク（PC WRAP）＋開示＋チャプター適用済み。ナレーターは `piper-male`（Piper男性・length_scale 0.88）
  - 有料プロモーション申告: 実施済み（2026-12-15、LoopSiteブラウザ自動操作。リロード後も「はい」選択が維持されることを確認）
- 動画編集PCショート版（縦型・74秒）: https://youtu.be/P-z0HOeo_9A
  - `video-edit-pc-short`、1080×1920、tips-progress構成、BGM=`bgm-calm`、ナレーターは通常版と共通の `piper-male`
  - 有料プロモーション申告: 実施済み（2026-12-15、LoopSiteブラウザ自動操作。リロード後も「はい」選択が維持されることを確認）
- 中古PC通常動画（3分57秒）: https://youtu.be/2dhzzBt7tds
  - `used-pc-windows11-longform`、22シーン。カテゴリ担当ロボット登場、BGM=`bgm-playful`、ヒーロー背景はsky（本棚背景ではサブタイトルが埋没したため変更）。概要欄に記事URL＋A8リンク（PC WRAP）＋開示＋チャプター適用済み。ナレーターは `edge-keita-brisk`（Edge Keita男性・rate+20%）。統計シーンの背景を空に固定するテンプレ修正（`build_quality_longform/short`）を含む
  - 有料プロモーション申告: 実施済み（2026-12-15、LoopSiteブラウザ自動操作。リロード後も「はい」選択が維持されることを確認）
- 中古PCショート版（縦型・71秒）: https://youtu.be/13GCC5QV8zY
  - `used-pc-windows11-short`、1080×1920、hero-tips-stat構成、BGM=`bgm-bright`、ナレーターは通常版と共通の `edge-keita-brisk`
  - 有料プロモーション申告: 実施済み（2026-12-15、LoopSiteブラウザ自動操作。リロード後も「はい」選択が維持されることを確認）
- テレワーク労働時間通常動画（4分37秒）: https://youtu.be/k7nYfrrh-o4
  - `telework-work-hours-longform`、21シーン。カテゴリ担当キツネ登場、BGM=`bgm-sunny`、ヒーロー背景はdesk。概要欄に記事URL＋楽天市場アフィリエイトリンク＋開示＋チャプター適用済み。ナレーターは `edge-nanami-calm`（Edge Nanami女性・rate+0%）
  - 有料プロモーション申告: 実施済み（2026-12-15、LoopSiteブラウザ自動操作。リロード後も「はい」選択が維持されることを確認）
- テレワーク労働時間ショート版（縦型・71秒）: https://youtu.be/2a09dvSAN6g
  - `telework-work-hours-short`、1080×1920、hook-compare-tips構成、BGM=`bgm-bright`、ナレーターは通常版と共通の `edge-nanami-calm`
  - 有料プロモーション申告: 実施済み（2026-12-15、LoopSiteブラウザ自動操作。リロード後も「はい」選択が維持されることを確認）
- AIプロンプト基礎通常動画（4分00秒）: https://youtu.be/8XKvt3cuTJo
  - `ai-prompt-basics-longform`、21シーン。カテゴリ担当AIオーブ登場、BGM=`bgm-news`、ヒーロー背景はconnector。概要欄に記事URL＋チャプター適用済み（広告開示なし）。ナレーターは `piper-female-brisk`（Piper女性・length_scale 0.84）。**アフィリエイト・カテゴリスポンサーなし**（aiカテゴリはブログ側にもスポンサー枠なし）のため、PRエンドカードではなく記事案内カードで終了し、有料プロモーション申告なし（Studioで「はい」未選択を確認）。`build_description.py` はアフィリエイト有無で開示文を条件分岐するよう修正済み
  - 有料プロモーション申告: なし（対象外。2026-12-15確認）
- AIプロンプト基礎ショート版（縦型・69秒）: https://youtu.be/jKeH_AuHJ5c
  - `ai-prompt-basics-short`、1080×1920、hero-tips-stat構成、BGM=`bgm-bright`、ナレーターは通常版と共通の `piper-female-brisk`
  - 有料プロモーション申告: なし（対象外。2026-12-15確認）
- AIチャット安全通常動画（3分51秒）: https://youtu.be/sn8AJMP5618
  - `ai-chat-safety-longform`、22シーン。カテゴリ担当AIオーブ登場、BGM=`bgm-bright`、ヒーロー背景はsky。概要欄に記事URL＋チャプター適用済み（広告開示なし）。ナレーターは `edge-keita-brisk`（Edge Keita男性・rate+20%）。キャラ順序は新ローテーション（逆方向・2つ飛ばし）で前作と差別化。アフィリエイトなしのため記事案内カードで終了
  - 有料プロモーション申告: なし（対象外。2026-12-15確認）
- AIチャット安全ショート版（縦型・55秒）: https://youtu.be/vzNYcfOlr34
  - `ai-chat-safety-short`、1080×1920、hook-compare-tips構成、BGM=`bgm-news`、ナレーターは通常版と共通の `edge-keita-brisk`
  - 有料プロモーション申告: なし（対象外。2026-12-15確認）
- AI事実確認通常動画（4分17秒）: https://youtu.be/QNUtm2Muwnc
  - `ai-fact-checking-longform`、22シーン。カテゴリ担当AIオーブ登場、BGM=`bgm-playful`、ヒーロー背景はdesk。概要欄に記事URL＋チャプター適用済み（広告開示なし）。ナレーターは `piper-female`（Piper女性・length_scale 0.88、salt=3）。アフィリエイトなしのため記事案内カードで終了
  - 有料プロモーション申告: なし（対象外。Studioで「はい」未選択を確認）
- AI事実確認ショート版（縦型・71秒）: https://youtu.be/QDrifv-i5bM
  - `ai-fact-checking-short`、1080×1920、hero-tips-stat構成、BGM=`bgm-bright`、ナレーターは通常版と共通の `piper-female`
  - 有料プロモーション申告: なし（対象外。Studioで「はい」未選択を確認）
- AIプロンプト管理通常動画（3分59秒）: https://youtu.be/BGE5WOkwhyo
  - `ai-prompt-library-longform`、21シーン。カテゴリ担当AIオーブ登場、BGM=`bgm-news`、ヒーロー背景はconnector。概要欄に記事URL＋楽天市場アフィリエイトリンク＋開示＋チャプター適用済み。ナレーターは `edge-nanami`（Edge Nanami女性・rate+10%、salt=1）
  - 有料プロモーション申告: 実施済み（2026-12-16、LoopSiteブラウザ自動操作。リロード後も「はい」選択が維持されることを確認）
- AIプロンプト管理ショート版（縦型・74秒）: https://youtu.be/A85cp8ugMXQ
  - `ai-prompt-library-short`、1080×1920、tips-progress構成、BGM=`bgm-playful`、ナレーターは通常版と共通の `edge-nanami`
  - 有料プロモーション申告: 実施済み（2026-12-16、LoopSiteブラウザ自動操作。リロード後も「はい」選択が維持されることを確認）
- Wi-Fi速度通常動画（4分06秒）: https://youtu.be/VzN0wi9lLzE
  - `wifi-slow-speed-longform`、22シーン。カテゴリ担当フクロウ登場、BGM=`bgm-bright`、ヒーロー背景はsky。概要欄に記事URL＋カテゴリスポンサー（フレッツ光）フォールバック＋開示＋チャプター適用済み。ナレーターは `piper-female-brisk`（Piper女性・length_scale 0.84）
  - 有料プロモーション申告: 実施済み（2026-12-16、LoopSiteブラウザ自動操作。リロード後も「はい」選択が維持されることを確認）
- Wi-Fi速度ショート版（縦型・53秒）: https://youtu.be/4TIwvMqwPCw
  - `wifi-slow-speed-short`、1080×1920、hook-compare-tips構成、BGM=`bgm-news`、ナレーターは通常版と共通の `piper-female-brisk`
  - 有料プロモーション申告: 実施済み（2026-12-16、LoopSiteブラウザ自動操作。リロード後も「はい」選択が維持されることを確認）
- Wi-Fi夜通常動画（4分01秒）: https://youtu.be/m5RGEC5h2Ig
  - `wifi-slow-at-night-longform`、20シーン。問題提起型の構成（症状提示→原因→有線比較→症状別切り分け）。カテゴリ担当フクロウ登場、BGM=`bgm-bright`、ヒーロー背景はconnector。概要欄に記事URL＋カテゴリスポンサー（フレッツ光）フォールバック＋開示＋チャプター適用済み。ナレーターは `edge-keita`（Edge Keita男性・rate+10%、salt=3）
  - 有料プロモーション申告: 実施済み（2026-12-16、LoopSiteブラウザ自動操作。リロード後も「はい」選択が維持されることを確認）
- Wi-Fi夜ショート版（縦型・74秒）: https://youtu.be/pt92KCdM4PA
  - `wifi-slow-at-night-short`、1080×1920、hook-compare-tips構成、BGM=`bgm-playful`、ナレーターは通常版と共通の `edge-keita`。専用サムネイル（`make_short_thumbnails.py` 生成）をAPIで設定
  - 有料プロモーション申告: 実施済み（2026-12-16、LoopSiteブラウザ自動操作。リロード後も「はい」選択が維持されることを確認）
- AI記事ライティング通常動画（3分05秒）: https://youtu.be/hT0v-R3QYTE
  - `ai-article-writing-longform`、18シーン。構成C（チェックリスト順行型）。カテゴリ担当キツネ登場、BGM=`bgm-calm`、ヒーロー背景はdesk。概要欄に記事URL＋A8リンク（Value AI Writer）＋開示＋チャプター適用済み。ナレーターは `piper-male`（Piper男性・length_scale 0.88、salt=1）
  - 有料プロモーション申告: 実施済み（2026-12-16、LoopSiteブラウザ自動操作。リロード後も「はい」選択が維持されることを確認）
- AI記事ライティングショート版（縦型・72秒）: https://youtu.be/MVM9yYIGTXw
  - `ai-article-writing-short`、1080×1920、hero-tips-stat構成、BGM=`bgm-sunny`、ナレーターは通常版と共通の `piper-male`。専用サムネイル（`make_short_thumbnails.py` 生成）を設定済み
  - 有料プロモーション申告: 実施済み（2026-12-16、LoopSiteブラウザ自動操作。リロード後も「はい」選択が維持されることを確認）
- AI文章推敲通常動画（3分14秒）: https://youtu.be/aIpaIFe41T0
  - `ai-writing-revision-longform`、18シーン。構成E（ビフォーアフター型: 全部書き換えると自分の文章が消える→提案を一つずつ選ぶ）。カテゴリ担当AIオーブ登場、BGM=`bgm-bright`、ヒーロー背景はconnector。概要欄に記事URL＋チャプター適用済み（広告開示なし）。ナレーターは `piper-female-brisk`（Piper女性・length_scale 0.84）
  - 有料プロモーション申告: なし（対象外。Studioで「はい」未選択を確認）
- AI文章推敲ショート版（縦型・58秒）: https://youtu.be/poPlEd5nlWM
  - `ai-writing-revision-short`、1080×1920、tips-progress構成、BGM=`bgm-playful`、ナレーターは通常版と共通の `piper-female-brisk`。専用サムネイル（`make_short_thumbnails.py` 生成）を設定済み
  - 有料プロモーション申告: なし（対象外。Studioで「はい」未選択を確認）
- 文章校正通常動画（3分07秒）: https://youtu.be/o-_OMtn0V7c
  - `proofreading-writing-longform`、17シーン。構成D（Q&A型）。カテゴリ担当キツネ登場、BGM=`bgm-sunny`、ヒーロー背景はdesk。概要欄に記事URL＋A8リンク（文賢）＋開示＋チャプター適用済み。ナレーターは `piper-male`（Piper男性・length_scale 0.88、salt=3）
  - 有料プロモーション申告: 実施済み（2026-12-16、LoopSiteブラウザ自動操作。リロード後も「はい」選択が維持されることを確認）
- 文章校正ショート版（縦型・61秒）: https://youtu.be/l3f0saND2ds
  - `proofreading-writing-short`、1080×1920、hook-compare-tips構成、BGM=`bgm-calm`、ナレーターは通常版と共通の `piper-male`。専用サムネイル（`make_short_thumbnails.py` 生成）を設定済み
  - 有料プロモーション申告: 実施済み（2026-12-16、LoopSiteブラウザ自動操作。リロード後も「はい」選択が維持されることを確認）
- ファイル共有通常動画（2分50秒）: https://youtu.be/2XrxFY2znrw
  - `cloud-storage-sharing-longform`、15シーン。構成A（標準型）。カテゴリ担当ロボット登場、BGM=`bgm-bright`、ヒーロー背景はdesk。概要欄に記事URL＋A8リンク（XServerドライブ）＋開示＋チャプター適用済み。ナレーターは `edge-keita`（Edge Keita、salt=2）。音量は平均-17.8dBに整音済み
  - 有料プロモーション申告: 実施済み（2026-12-16、LoopSiteブラウザ自動操作。リロード後も「はい」選択が維持されることを確認）
- ファイル共有ショート版（縦型・71秒）: https://youtu.be/yeSDXLZ_O90
  - `cloud-storage-sharing-short`、1080×1920、hero-tips-stat構成、BGM=`bgm-playful`、ナレーターは通常版と共通の `edge-keita`。専用サムネイル（`make_short_thumbnails.py` 生成）を設定済み
  - 有料プロモーション申告: 実施済み（2026-12-16、LoopSiteブラウザ自動操作。リロード後も「はい」選択が維持されることを確認）
- オーディオブック通常動画（2分39秒）: https://youtu.be/SXMLb-Crjhk
  - `audiobook-learning-longform`、14シーン。構成B（問題提起型: 聴くだけで終わる→決めて聴く）。カテゴリ担当人間登場、BGM=`bgm-sunny`、ヒーロー背景はdesk。概要欄に記事URL＋A8リンク（Audible）＋開示＋チャプター適用済み。ナレーターは `edge-nanami`（Edge Nanami、salt=3）。音量は平均-17.2dBに整音済み
  - 有料プロモーション申告: 実施済み（2026-12-16、LoopSiteブラウザ自動操作。リロード後も「はい」選択が維持されることを確認）
- オーディオブックショート版（縦型・59秒）: https://youtu.be/aOmjLUWta1I
  - `audiobook-learning-short`、1080×1920、hook-compare-tips構成、BGM=`bgm-calm`、ナレーターは通常版と共通の `edge-nanami`。専用サムネイル（`make_short_thumbnails.py` 生成）を設定済み
  - 有料プロモーション申告: 実施済み（2026-12-16、LoopSiteブラウザ自動操作。リロード後も「はい」選択が維持されることを確認）
- メッシュWi-Fi通常動画（2分13秒）: https://youtu.be/4kCKpBL9DZ8
  - `mesh-wifi-longform`、14シーン。構成C（チェックリスト順行型）。カテゴリ担当フクロウ登場、BGM=`bgm-playful`、ヒーロー背景はconnector。概要欄に記事URL＋Amazonリンク＋開示＋チャプター適用済み。ナレーターは `piper-male`（Piper男性・length_scale 0.88）
  - 有料プロモーション申告: 実施済み（2026-12-16、LoopSiteブラウザ自動操作。リロード後も「はい」選択が維持されることを確認）
- メッシュWi-Fiショート版（縦型・52秒）: https://youtu.be/jV1ydgxgGcE
  - `mesh-wifi-short`、1080×1920、tips-progress構成、BGM=`bgm-calm`、ナレーターは通常版と共通の `piper-male`。専用サムネイル（`make_short_thumbnails.py` 生成）を設定済み
  - 有料プロモーション申告: 実施済み（2026-12-16、LoopSiteブラウザ自動操作。リロード後も「はい」選択が維持されることを確認）
- デスクライト通常動画（2分29秒）: https://youtu.be/h_fSK5AlgHU
  - `desk-light-longform`、15シーン。構成D（Q&A型）。カテゴリ担当クマ登場、BGM=`bgm-news`、ヒーロー背景はdesk。概要欄に記事URL＋Amazonリンク＋開示＋チャプター適用済み。ナレーターは `edge-keita-brisk`（Edge Keita brisk、salt=3）。音量は平均-18.2dBに整音済み
  - 有料プロモーション申告: 実施済み（2026-12-16、LoopSiteブラウザ自動操作。リロード後も「はい」選択が維持されることを確認）
- デスクライトショート版（縦型・58秒）: https://youtu.be/IUETzs8UtoA
  - `desk-light-short`、1080×1920、hero-tips-stat構成、BGM=`bgm-news`、ナレーターは通常版と共通の `edge-keita-brisk`。専用サムネイル（`make_short_thumbnails.py` 生成）を設定済み。音量は平均-18.1dBに整音済み
  - 有料プロモーション申告: 実施済み（2026-12-16、LoopSiteブラウザ自動操作。リロード後も「はい」選択が維持されることを確認）
- キーボード通常動画（2分19秒）: https://youtu.be/hf4kckO6ckA
  - `keyboard-checklist-longform`、15シーン。構成E（ビフォーアフター型: なんとなく選ぶ→先に決めて選ぶ）。カテゴリ担当ロボット登場、BGM=`bgm-pop2`（Local Forecast / Kevin MacLeod, CC BY、概要欄にクレジット記載）、ヒーロー背景はdesk。概要欄に記事URL＋Amazonリンク＋開示＋チャプター適用済み。ナレーターは `piper-female-brisk`（Piper女性・0.84、salt=1）。音量は平均-17.3dBに整音済み
  - 有料プロモーション申告: 実施済み（2026-12-16、LoopSiteブラウザ自動操作。リロード後も「はい」選択が維持されることを確認）
- キーボードショート版（縦型・52秒）: https://youtu.be/huHvAT6zBwE
  - `keyboard-checklist-short`、1080×1920、hook-compare-tips構成、BGM=`bgm-playful`、ナレーターは通常版と共通の `piper-female-brisk`。専用サムネイル（`make_short_thumbnails.py` 生成）を設定済み。音量は平均-17.6dBに整音済み
  - 有料プロモーション申告: 実施済み（2026-12-16、LoopSiteブラウザ自動操作。リロード後も「はい」選択が維持されることを確認）
- モニターライトバー通常動画（2分18秒）: https://youtu.be/ld5exc9AprU
  - `monitor-light-bar-longform`、14シーン。構成A（標準型）。カテゴリ担当クマ登場、BGM=`bgm-pop1`（Carefree / Kevin MacLeod, CC BY、概要欄にクレジット記載）、ヒーロー背景はdesk。概要欄に記事URL＋Amazonリンク＋開示＋チャプター適用済み。ナレーターは `piper-female`（Piper女性・0.88、salt=2）。音量は平均-17.4dBに整音済み
  - 有料プロモーション申告: 実施済み（2026-12-16、LoopSiteブラウザ自動操作。リロード後も「はい」選択が維持されることを確認）
- モニターライトバーショート版（縦型・55秒）: https://youtu.be/jYaa623RB9Y
  - `monitor-light-bar-short`、1080×1920、tips-progress構成、BGM=`bgm-bright`、ナレーターは通常版と共通の `piper-female`。専用サムネイル（`make_short_thumbnails.py` 生成）を設定済み。音量は平均-17.5dBに整音済み
  - 有料プロモーション申告: 実施済み（2026-12-16、LoopSiteブラウザ自動操作。リロード後も「はい」選択が維持されることを確認）
- オンライン講座通常動画（3分15秒）: https://youtu.be/krH9jx-6eEQ
  - `online-course-keep-going-longform`、13シーン。構成B（問題提起型: 開かなくなりがち→仕組みを決める）。カテゴリ担当人間登場、BGM=`bgm-pop1`（Carefree / Kevin MacLeod, CC BY、概要欄にクレジット記載）、ヒーロー背景はdesk。概要欄に記事URL＋カテゴリスポンサー（CJ School、TinyURL短縮）＋開示＋チャプター適用済み。ナレーターは `edge-nanami`（Edge Nanami、salt=2）。音量は平均-17.3dBに整音済み
  - 有料プロモーション申告: 実施済み（2026-12-16、LoopSiteブラウザ自動操作。リロード後も「はい」選択が維持されることを確認）
- オンライン講座ショート版（縦型・74秒）: https://youtu.be/-ITmPUPNOhk
  - `online-course-keep-going-short`、1080×1920、hook-compare-tips構成、BGM=`bgm-playful`、ナレーターは通常版と共通の `edge-nanami`。専用サムネイル（`make_short_thumbnails.py` 生成）を設定済み。音量は平均-17.1dBに整音済み
  - 有料プロモーション申告: 実施済み（2026-12-16、LoopSiteブラウザ自動操作。リロード後も「はい」選択が維持されることを確認）
- ワイヤレスキーボード通常動画（2分09秒）: https://youtu.be/NVHY1pBQ0Hw
  - `wireless-keyboard-longform`、14シーン。構成C（チェックリスト順行型）。カテゴリ担当ロボット登場、BGM=`bgm-pop2`（Local Forecast / Kevin MacLeod, CC BY、概要欄にクレジット記載）、ヒーロー背景はdesk。概要欄に記事URL＋Amazonリンク＋開示＋チャプター適用済み。ナレーターは `piper-male`（Piper男性・0.88、salt=0）
  - 有料プロモーション申告: 実施済み（2026-12-16、LoopSiteブラウザ自動操作。リロード後も「はい」選択が維持されることを確認）
- ワイヤレスキーボードショート版（縦型・66秒）: https://youtu.be/PXPrgOFZIUI
  - `wireless-keyboard-short`、1080×1920、hero-tips-stat構成、BGM=`bgm-bright`、ナレーターは通常版と共通の `piper-male`。専用サムネイル（`make_short_thumbnails.py` 生成）を設定済み
  - 有料プロモーション申告: 実施済み（2026-12-16、LoopSiteブラウザ自動操作。リロード後も「はい」選択が維持されることを確認）
- デスクマット通常動画（2分37秒）: https://youtu.be/TS8NYpr-3dk
  - `desk-mat-longform`、15シーン。構成D（Q&A型）。カテゴリ担当クマ登場、BGM=`bgm-pop1`（Carefree / Kevin MacLeod, CC BY、概要欄にクレジット記載）、ヒーロー背景はdesk。概要欄に記事URL＋Amazonリンク＋開示＋チャプター適用済み。ナレーターは `edge-nanami`（Edge Nanami、salt=0）。音量は平均-17.4dBに整音済み
  - 有料プロモーション申告: 未実施（対象。ブラウザ再接続後に実施予定）
- デスクマットショート版（縦型・55秒）: https://youtu.be/vGDfsfd6hvE
  - `desk-mat-short`、1080×1920、hook-compare-tips構成、BGM=`bgm-playful`、ナレーターは通常版と共通の `edge-nanami`。専用サムネイル（`make_short_thumbnails.py` 生成）を設定済み。音量は平均-17.0dBに整音済み
  - 有料プロモーション申告: 未実施（対象。ブラウザ再接続後に実施予定）

### チャンネルブランディング（2026-12-15変更）

- YouTube: 表示名「AIマネー史」→「Loop Blog 在宅ワーク」、ハンドル `@AI_Money_History` → `@loopblog.telework` に変更済み（2026-12-16、チャンネルIDは変更なし）。説明文もLoop Blog（在宅ワーク）向けに更新（Data API `brandingSettings` で設定）。バナー画像（2560×1440・`channel-banner.png`）とアバター画像（800×800・`channel-avatar.png`）をStudioから設定し、公開ページで反映確認済み
  - 注意: チャンネル名に全角パイプ「｜」を含むとStudio公開が保存されなかったため、空白区切りの「Loop Blog 在宅ワーク」を採用。名前・ハンドルの変更は14日間で2回まで
- Instagram（`loopblog.telework`）: ユーザー名を `ai.money.history` → `loopblog.telework` に変更済み（2026-12-16、アカウントセンターのプロフィール編集から）。表示名も「Loop Blog 在宅ワーク」に変更済み、アバター画像（800×800）も変更済み。紹介文はLoop Blog向けに更新済み（ブログURLを記載。ウェブサイト欄自体はモバイル専用）。リールはMeta Business Suiteの作成画面から手動アップロードする経路で公開実績あり（AI事実確認・AIチャット安全・AIプロンプト基礎・テレワーク労働時間、2026-12-16確認）。API経路（レジューム可能アップロード）はトークン再発行と送信エラー再検証が残作業
- TikTok（`@loopblog.telework`）: ユーザー名を `ai.money.history` → `loopblog.telework` に変更済み（2026-12-16、30日に1回のみ変更可能）。紹介文もLoop Blog向けに更新済み。表示名（ニックネーム）は「AIマネー史」のまま（7日に1回のみ変更可能で、ウェブからの確認ダイアログが完了しなかった。次回変更可能時期に再試行）
  - 有料プロモーション申告: 実施済み（2026-12-15、LoopSiteブラウザ自動操作。リロード後も「はい」選択が維持されることを確認）
- 制作ペース方針（2026-12-15合意）: 制作はまとめて行い、公開は通常1日1本＋ショート2〜3本に間引く。機械的上限は通常6〜8本＋ショート10本/日（8時間フル稼働換算）だが、公開ペースは抑える
- 次の展開案: 柱記事の5分版を数本 → 同じ台本の縦型ショート版（60秒前後）で集客、という二段構成

---

## 11. セキュリティ注意

- `client_secrets.json` / `token.json` は認証情報。チャット・Git・共有フォルダに載せない
- 動画・概要欄・サムネイルに認証情報を出さない
- アップロード前に対象チャンネルIDを必ず照合する（誤チャンネル投稿防止）
- 公開前に必ず非公開（private）で上げ、処理完了とメタデータを確認してから公開する
