# 動画制作台帳（重複防止）

ブログ記事ごとに「どの動画を作ったか」を記録する台帳。
**新しい記事を選ぶ前に必ずこの台帳と照合すること**。同じ記事の動画を再制作する場合は、
既存の公開動画を差し替えるのか、旧テンプレート版を品質テンプレートで作り直すのかを明記する。

ステータス定義:
- 公開済み: YouTubeに公開され、チャンネル一覧で確認済み
- 制作済み・未公開: ローカルにMP4があるがYouTube未公開
- 削除済み: 公開後に削除され、APIで not found を確認
- 未制作: 候補リスト（§3）

## 1. ブログ記事ベースの制作実績

| # | 記事 | カテゴリ | 通常動画 | ショート動画 | 備考 |
|---|---|---|---|---|---|
| 1 | 外付けSSD導入前確認 `2026-12-11-external-ssd-checklist.md` | device | 公開済み https://youtu.be/1K9IRuJVTvw （28シーン・4分48秒、2026-12-15） | 公開済み https://youtu.be/m95QGMWRw_A （縦型61秒、2026-12-15） | 旧80秒横型版 `nnu75w-oaqs` は削除済み。旧テンプレート版（キャラなし1分版・キャラ版80秒）のローカルMP4あり |
| 2 | 自宅Wi-Fiのセキュリティを設定する `2026-12-09-iteration-073-home-wifi-security.md` | network | 公開済み https://youtu.be/OVyOwTDpqfE （23シーン・4分07秒、2026-12-15） | 公開済み https://youtu.be/KlS9jFQmHaA （縦型66秒、2026-12-15） | 品質テンプレート初適用。担当キャラ: フクロウ（network）。BGM: 両方とも `bgm-bright`。旧1分版（`home-wifi-security/final.mp4`）は未公開のまま。品質テンプレート版で置き換え済みのため再制作不要 |
| 3 | イヤホンの導入前確認 `2026-12-11-earphone-checklist.md` | device | 公開済み https://youtu.be/leoQ8temvC8 （22シーン・3分37秒、2026-12-15） | 公開済み https://youtu.be/ETzd00k9cok （縦型66秒、2026-12-15） | 品質テンプレートで新規制作（旧1分版 `earphone-checklist/final.mp4` は未公開のまま。担当キャラ: robot（device）。BGM: 通常 `bgm-playful`／ショート `bgm-bright`。ヒーロー背景は connector でWi-Fi版と差別化） |
| 4 | 在宅ワークのデスク環境を整えるチェックリスト `2026-12-09-iteration-067-home-desk-checklist.md` | desk | 公開済み https://youtu.be/eYgiSGJuvdM （22シーン・4分07秒、2026-12-15） | 公開済み https://youtu.be/YQAXEkRm5RM （縦型66秒・hook-compare-tips構成、2026-12-15） | 担当キャラ: bear（desk）。BGM: 両方とも `bgm-calm`（salt=4で前回と重複回避）。ヒーロー背景は shelf。アフィリエイトはA8（オフィスコム） |
| 5 | 動画編集スクールを申し込む前に確認する5項目 `2026-12-09-iteration-069-video-school-checklist.md` | learn | 公開済み https://youtu.be/RobG8KCZIJ8 （21シーン・4分22秒、2026-12-15） | 公開済み https://youtu.be/-OH8oQmU1jQ （縦型75秒・hero-tips-stat構成、2026-12-15） | 担当キャラ: human（learn）。BGM: 通常 `bgm-playful`／ショート `bgm-sunny`。ヒーロー背景は sky。アフィリエイトはA8（CJ School） |
| 6 | 在宅ワークの経費 `2026-12-09-iteration-070-home-office-expenses.md` | business | 公開済み https://youtu.be/d4igYLeRnTs （20シーン・4分08秒、2026-12-15） | 公開済み https://youtu.be/HuuHvpvBz24 （縦型84秒・tips-progress構成、2026-12-15） | 担当キャラ: fox（business）。BGM: 通常 `bgm-sunny`／ショート `bgm-playful`。ヒーロー背景は shelf。アフィリエイトはA8（弥生シリーズ） |
| 7 | 自宅の光回線を申し込む前に確認する4点 `2026-12-09-iteration-068-home-internet-line.md` | network | 公開済み https://youtu.be/8CLI0YlDZhU （21シーン・3分55秒、2026-12-15） | 公開済み https://youtu.be/0VwL4GP0W6Y （縦型94秒・hero-tips-stat構成、2026-12-15） | 担当キャラ: owl（network）。BGM: 通常 `bgm-calm`／ショート `bgm-playful`。ヒーロー背景は connector。ナレーターは新ロスター `edge-keita`（Edge男性）。アフィリエイトはA8（とくとくBB光 mini） |
| 8 | 動画編集に使うPCの要件確認 `2026-12-09-iteration-074-video-edit-pc.md` | device | 公開済み https://youtu.be/PkLNjVleLiw （21シーン・3分35秒、2026-12-15） | 公開済み https://youtu.be/P-z0HOeo_9A （縦型74秒・tips-progress構成、2026-12-15） | 担当キャラ: robot（device）。BGM: 通常 `bgm-bright`／ショート `bgm-calm`。ヒーロー背景は desk。ナレーターは `piper-male`（Piper男性・0.88）。アフィリエイトはA8（PC WRAP） |
| 9 | 中古PCを業務に使う前に `2026-12-09-iteration-066-used-pc-windows11.md` | device | 公開済み https://youtu.be/2dhzzBt7tds （22シーン・3分57秒、2026-12-15） | 公開済み https://youtu.be/13GCC5QV8zY （縦型71秒・hero-tips-stat構成、2026-12-15） | 担当キャラ: robot（device）。BGM: 通常 `bgm-playful`／ショート `bgm-bright`。ヒーロー背景は sky（本棚背景でサブタイトルが埋没したため変更）。ナレーターは `edge-keita-brisk`（Edge男性・+20%）。統計シーン背景は空に固定するテンプレ修正込み。アフィリエイトはA8（PC WRAP） |
| 10 | テレワークの労働時間管理と長時間労働の防止 `2026-12-09-iteration-072-telework-work-hours.md` | business | 公開済み https://youtu.be/k7nYfrrh-o4 （21シーン・4分37秒、2026-12-15） | 公開済み https://youtu.be/2a09dvSAN6g （縦型71秒・hook-compare-tips構成、2026-12-15） | 担当キャラ: fox（business）。BGM: 通常 `bgm-sunny`／ショート `bgm-bright`。ヒーロー背景は desk。ナレーターは `edge-nanami-calm`（Edge女性・+0%）。アフィリエイトは楽天市場（タイムカード検索） |
| 11 | AIへのプロンプトを書く前に確認する6つのこと `2026-12-12-ai-prompt-basics-checklist.md` | ai | 公開済み https://youtu.be/8XKvt3cuTJo （21シーン・4分00秒、2026-12-15） | 公開済み https://youtu.be/jKeH_AuHJ5c （縦型69秒・hero-tips-stat構成、2026-12-15） | 担当キャラ: ai（AIオーブ）。BGM: 通常 `bgm-news`／ショート `bgm-bright`。ヒーロー背景は connector。ナレーターは `piper-female-brisk`（Piper女性・0.84）。**アフィリエイト・カテゴリスポンサーなし**のためPRエンドカードではなく記事案内カードを使用し、有料プロモーション申告なし（概要欄の広告開示も省略） |
| 12 | AIチャットを安全に使う確認 `2026-12-15-ai-chat-safety-check.md` | ai | 公開済み https://youtu.be/sn8AJMP5618 （22シーン・3分51秒、2026-12-15） | 公開済み https://youtu.be/vzNYcfOlr34 （縦型55秒・hook-compare-tips構成、2026-12-15） | 担当キャラ: ai（AIオーブ）。BGM: 通常 `bgm-bright`／ショート `bgm-news`。ヒーロー背景は sky。ナレーターは `edge-keita-brisk`（Edge男性・+20%）。キャラ順序は新ローテーション（逆方向2つ飛ばし）。アフィリエイトなしのため記事案内カードで終了・申告なし |
| 13 | AIの出力を事実確認するチェックリスト `2026-12-13-ai-fact-checking-checklist.md` | ai | 公開済み https://youtu.be/QNUtm2Muwnc （22シーン・4分17秒、2026-12-16） | 公開済み https://youtu.be/QDrifv-i5bM （縦型71秒・hero-tips-stat構成、2026-12-16） | 担当キャラ: ai（AIオーブ）。BGM: 通常 `bgm-playful`／ショート `bgm-bright`。ヒーロー背景は desk。ナレーターは `piper-female`（Piper女性・0.88、salt=3）。アフィリエイトなしのため記事案内カードで終了・申告なし |
| 14 | AIでプロンプトを管理・再利用するチェックリスト `2026-12-13-ai-prompt-library-checklist.md` | ai | 公開済み https://youtu.be/BGE5WOkwhyo （21シーン・3分59秒、2026-12-16） | 公開済み https://youtu.be/A85cp8ugMXQ （縦型74秒・tips-progress構成、2026-12-16） | 担当キャラ: ai（AIオーブ）。BGM: 通常 `bgm-news`／ショート `bgm-playful`。ヒーロー背景は connector。ナレーターは `edge-nanami`（Edge女性・+10%、salt=1）。アフィリエイトは楽天市場（メモ帳検索）・申告実施済み |
| 15 | Wi-Fiの速度が出ないときに確認すること `2026-12-15-wifi-slow-speed.md` | network | 公開済み https://youtu.be/VzN0wi9lLzE （22シーン・4分06秒、2026-12-16） | 公開済み https://youtu.be/4TIwvMqwPCw （縦型53秒・hook-compare-tips構成、2026-12-16） | 担当キャラ: owl（network）。BGM: 通常 `bgm-bright`／ショート `bgm-news`。ヒーロー背景は sky。ナレーターは `piper-female-brisk`（Piper女性・0.84）。カテゴリスポンサー（フレッツ光）フォールバックでPRエンドカード使用・申告実施済み |
| 16 | 夜だけWi-Fiが遅く感じるとき `2026-12-15-wifi-slow-at-night.md` | network | 公開済み https://youtu.be/m5RGEC5h2Ig （20シーン・4分01秒、2026-12-16） | 公開済み https://youtu.be/pt92KCdM4PA （縦型74秒・hook-compare-tips構成、2026-12-16） | 担当キャラ: owl（network）。BGM: 通常 `bgm-bright`／ショート `bgm-playful`。ヒーロー背景は connector。ナレーターは `edge-keita`（Edge男性・+10%、salt=3）。構成は問題提起型（症状text_card→原因→比較→手順）。カテゴリスポンサー（フレッツ光）フォールバックでPRエンドカード使用・申告実施済み |
| 17 | AI記事作成ツールの確認手順 `2026-12-11-ai-article-writing-checklist.md` | business | 公開済み https://youtu.be/hT0v-R3QYTE （18シーン・3分05秒、2026-12-16） | 公開済み https://youtu.be/MVM9yYIGTXw （縦型72秒・hero-tips-stat構成、2026-12-16） | 担当キャラ: fox（business）。BGM: 通常 `bgm-calm`／ショート `bgm-sunny`。ヒーロー背景は desk。ナレーターは `piper-male`（Piper男性・0.88、salt=1）。構成C（チェックリスト順行型）。アフィリエイトはA8（Value AI Writer）・申告実施済み |
| 18 | AIで自分の文章を推敲するチェックリスト `2026-12-13-ai-writing-revision-checklist.md` | ai | 公開済み https://youtu.be/aIpaIFe41T0 （18シーン・3分14秒、2026-12-16） | 公開済み https://youtu.be/poPlEd5nlWM （縦型58秒・tips-progress構成、2026-12-16） | 担当キャラ: ai（AIオーブ）。BGM: 通常 `bgm-bright`／ショート `bgm-playful`。ヒーロー背景は connector。ナレーターは `piper-female-brisk`（Piper女性・0.84）。構成E（ビフォーアフター型）。アフィリエイトなしのため記事案内カードで終了・申告なし |
| 19 | 文章の推敲と校正の手順 `2026-12-11-proofreading-writing-checklist.md` | business | 公開済み https://youtu.be/o-_OMtn0V7c （17シーン・3分07秒、2026-12-16） | 公開済み https://youtu.be/l3f0saND2ds （縦型61秒・hook-compare-tips構成、2026-12-16） | 担当キャラ: fox（business）。BGM: 通常 `bgm-sunny`／ショート `bgm-calm`。ヒーロー背景は desk。ナレーターは `piper-male`（Piper男性・0.88、salt=3）。構成D（Q&A型）。アフィリエイトはA8（文賢）・申告実施済み |
| 20 | 在宅ワークのファイル共有 `2026-12-11-cloud-storage-sharing-checklist.md` | device | 公開済み https://youtu.be/2XrxFY2znrw （15シーン・2分50秒、2026-12-16） | 公開済み https://youtu.be/yeSDXLZ_O90 （縦型71秒・hero-tips-stat構成、2026-12-16） | 担当キャラ: robot（device）。BGM: 通常 `bgm-bright`／ショート `bgm-playful`。ヒーロー背景は desk。ナレーターは `edge-keita`（Edge Keita、salt=2）。構成A（標準型）。アフィリエイトはA8（XServerドライブ）・申告実施済み |
| 21 | オーディオブックで学ぶ工夫 `2026-12-11-audiobook-learning-habit.md` | learn | 公開済み https://youtu.be/SXMLb-Crjhk （14シーン・2分39秒、2026-12-16） | 公開済み https://youtu.be/aOmjLUWta1I （縦型59秒・hook-compare-tips構成、2026-12-16） | 担当キャラ: human（learn）。BGM: 通常 `bgm-sunny`／ショート `bgm-calm`。ヒーロー背景は desk。ナレーターは `edge-nanami`（Edge Nanami、salt=3）。構成B（問題提起型）。アフィリエイトはA8（Audible）・申告実施済み |
| 22 | メッシュWi-Fiの導入前確認 `2026-12-11-mesh-wifi-checklist.md` | network | 公開済み https://youtu.be/4kCKpBL9DZ8 （14シーン・2分13秒、2026-12-16） | 公開済み https://youtu.be/jV1ydgxgGcE （縦型52秒・tips-progress構成、2026-12-16） | 担当キャラ: owl（network）。BGM: 通常 `bgm-playful`／ショート `bgm-calm`。ヒーロー背景は connector。ナレーターは `piper-male`（Piper男性・0.88）。構成C（チェックリスト順行型）。アフィリエイトはAmazon・申告実施済み |
| 23 | デスクライトの導入前確認 `2026-12-11-desk-light-checklist.md` | desk | 公開済み https://youtu.be/h_fSK5AlgHU （15シーン・2分29秒、2026-12-16） | 公開済み https://youtu.be/IUETzs8UtoA （縦型58秒・hero-tips-stat構成、2026-12-16） | 担当キャラ: bear（desk）。BGM: 通常/ショートとも `bgm-news`。ヒーロー背景は desk。ナレーターは `edge-keita-brisk`（Edge Keita brisk、salt=3）。構成D（Q&A型）。アフィリエイトはAmazon・申告実施済み。音量は平均-18.2dB/-18.1dBに整音済み |
| 24 | キーボードの導入前確認 `2026-12-11-keyboard-checklist.md` | device | 公開済み https://youtu.be/hf4kckO6ckA （15シーン・2分19秒、2026-12-16） | 公開済み https://youtu.be/huHvAT6zBwE （縦型52秒・hook-compare-tips構成、2026-12-16） | 担当キャラ: robot（device）。BGM: 通常 `bgm-pop2`（Local Forecast / Kevin MacLeod, CC BY）／ショート `bgm-playful`。ヒーロー背景は desk。ナレーターは `piper-female-brisk`（Piper女性・0.84、salt=1）。構成E（ビフォーアフター型）。アフィリエイトはAmazon・申告実施済み。音量は平均-17.3dB/-17.6dBに整音済み |
| 25 | モニターライトバーの導入前確認 `2026-12-11-monitor-light-bar-checklist.md` | desk | 公開済み https://youtu.be/ld5exc9AprU （14シーン・2分18秒、2026-12-16） | 公開済み https://youtu.be/jYaa623RB9Y （縦型55秒・tips-progress構成、2026-12-16） | 担当キャラ: bear（desk）。BGM: 通常 `bgm-pop1`（Carefree / Kevin MacLeod, CC BY）／ショート `bgm-bright`。ヒーロー背景は desk。ナレーターは `piper-female`（Piper女性・0.88、salt=2）。構成A（標準型）。アフィリエイトはAmazon・申告実施済み。音量は平均-17.4dB/-17.5dBに整音済み |
| 26 | オンライン講座を続けるコツ `2026-12-15-online-course-keep-going.md` | learn | 公開済み https://youtu.be/krH9jx-6eEQ （13シーン・3分15秒、2026-12-16） | 公開済み https://youtu.be/-ITmPUPNOhk （縦型74秒・hook-compare-tips構成、2026-12-16） | 担当キャラ: human（learn）。BGM: 通常 `bgm-pop1`（Carefree / Kevin MacLeod, CC BY）／ショート `bgm-playful`。ヒーロー背景は desk。ナレーターは `edge-nanami`（Edge Nanami、salt=2）。構成B（問題提起型）。広告はカテゴリスポンサー（CJ School、概要欄はTinyURL短縮）・申告実施済み。音量は平均-17.3dB/-17.1dBに整音済み |
| 27 | ワイヤレスキーボードの導入前確認 `2026-12-11-wireless-keyboard-checklist.md` | device | 公開済み https://youtu.be/NVHY1pBQ0Hw （14シーン・2分09秒、2026-12-16） | 公開済み https://youtu.be/PXPrgOFZIUI （縦型66秒・hero-tips-stat構成、2026-12-16） | 担当キャラ: robot（device）。BGM: 通常 `bgm-pop2`（Local Forecast / Kevin MacLeod, CC BY）／ショート `bgm-bright`。ヒーロー背景は desk。ナレーターは `piper-male`（Piper男性・0.88、salt=0）。構成C（チェックリスト順行型）。アフィリエイトはAmazon・申告実施済み |
| 28 | デスクマットの導入前確認 `2026-12-11-desk-mat-checklist.md` | desk | 公開済み https://youtu.be/TS8NYpr-3dk （15シーン・2分37秒、2026-12-16） | 公開済み https://youtu.be/vGDfsfd6hvE （縦型55秒・hook-compare-tips構成、2026-12-16） | 担当キャラ: bear（desk）。BGM: 通常 `bgm-pop1`（Carefree / Kevin MacLeod, CC BY）／ショート `bgm-playful`。ヒーロー背景は desk。ナレーターは `edge-nanami`（Edge Nanami、salt=0）。構成D（Q&A型）。アフィリエイトはAmazon・申告実施済み（2026-12-16、Studioで「はい」・リロード維持を確認）。Instagram・TikTok（自分のみ）も投入済み（TikTokはキャプションのハッシュタグ「#テレワーク」の「レ」が欠落した表示。非公開のため公開化時に要修正）。音量は平均-17.4dB/-17.0dBに整音済み |
| 29 | オンライン英会話を続けるコツ `2026-12-15-online-english-keep-going.md` | learn | 公開済み https://youtu.be/hp9o4YfcnvU （11シーン・2分46秒、2026-12-16） | 公開済み https://youtu.be/YA4pudriZbM （縦型81秒・tips-progress構成、2026-12-16） | 担当キャラ: human（learn）。BGM: 通常 `bgm-bright`／ショート `bgm-playful`。ナレーターは `piper-male-calm`（Piper男性・0.94、salt=0）。構成E（ビフォーアフター型）。カテゴリスポンサー（CJ School系learn枠）フォールバックでPRエンドカード使用・申告実施済み（2026-12-16）。Instagram・TikTok（自分のみ）投入済み（TikTokキャプションは入力順が乱れた表示。審査中ロックで編集不可のため公開化時に要修正）。音量は平均-18.1dB/-18.2dB |
| 30 | 在宅ワークの椅子の安全策 `2026-12-09-iteration-077-home-office-chair.md` | desk | 公開済み https://youtu.be/XEI9kSuraB8 （12シーン・2分30秒、2026-12-16） | 公開済み https://youtu.be/WxsxWfBYA9Q （縦型77秒・hero-tips-stat構成、2026-12-16） | 担当キャラ: bear（desk）。BGM: 通常 `bgm-playful`／ショート `bgm-bright`。ナレーターは `piper-male`（Piper男性・0.88、salt=0）。構成A（標準型）。アフィリエイトはA8（オフィスコム）・申告実施済み（2026-12-16、リロード維持確認）。Instagram・TikTok（自分のみ）投入済み（TikTokキャプションは入力順が乱れた表示、公開化時に要修正）。音量は平均-18.5dB/-18.4dB |
| 31 | 在宅ワークのモニターアームとエルゴノミクス `2026-12-09-iteration-086-home-office-monitor-arm.md` | device | 公開済み https://youtu.be/ROizKCm60SI （13シーン・2分33秒、2026-12-16） | 公開済み https://youtu.be/osxVgiUCVVc （縦型76秒・tips-progress構成、2026-12-16） | 担当キャラ: robot（device）。BGM: 通常 `bgm-playful`／ショート `bgm-sunny`。ナレーターは `edge-keita-brisk`（Edge Keita +20%、salt=0）。構成B（問題提起型）。アフィリエイトはA8（PC WRAP）・申告実施済み（2026-12-16、リロード維持確認）。Instagram・TikTok（自分のみ）投入済み（TikTokはfill方式でキャプション正常）。音量は元平均-22.7dB/-22.4dBと低めだったため+4.5dB整音し平均-17.2dB/-16.9dBで公開 |
| 32 | 在宅ワークのPCバックアップと復旧 `2026-12-09-iteration-081-home-office-backup.md` | device | 公開済み https://youtu.be/MYP_Riico1M （13シーン・2分55秒、2026-12-16） | 公開済み https://youtu.be/XtRtuuKBB2c （縦型80秒・hook-compare-tips構成、2026-12-16） | 担当キャラ: robot（device）。BGM: 通常 `bgm-sunny`／ショート `bgm-pop2`（Local Forecast / Kevin MacLeod, CC BY）。ナレーターは `piper-male`（Piper男性・0.88、salt=0）。構成C（チェックリスト順行型）。アフィリエイトはA8（PC WRAP）・申告実施済み（2026-12-16、リロード維持確認）。Instagram・TikTok（自分のみ）投入済み。音量は平均-18.2dB/-17.6dB |
| 33 | 在宅ワークのケーブル整理 `2026-12-09-iteration-085-home-office-cable-management.md` | network | 公開済み https://youtu.be/JatTCFIKoSo （12シーン・2分46秒、2026-12-16） | 公開済み https://youtu.be/QUPwdkpygcc （縦型94秒・hero-tips-stat構成、2026-12-16） | 担当キャラ: owl（network）。BGM: 通常 `bgm-bright`／ショート `bgm-playful`。ナレーターは `piper-male-calm`（Piper男性・0.94、salt=0）。構成D（Q&A型）。アフィリエイトはA8（BSP Design）・申告実施済み（2026-12-16、リロード維持確認）。Instagram・TikTok（自分のみ）投入済み。音量は元平均-22.1dB/-22.2dBを+4dB整音し平均-17.1dB/-17.2dBで公開 |
| 34 | 請求書とインボイス制度 `2026-12-09-iteration-071-invoice-practice.md` | business | 公開済み https://youtu.be/ySqTi-28jaI （12シーン・2分37秒、2026-12-16） | 公開済み https://youtu.be/MMokDGLLsP0 （縦型80秒・tips-progress構成、2026-12-16） | 担当キャラ: fox（business）。BGM: 通常 `bgm-playful`／ショート `bgm-bright`。ナレーターは `edge-keita-brisk`（Edge Keita +20%、salt=0）。構成E（ビフォーアフター型）。アフィリエイトはA8（弥生シリーズ）・申告実施済み（2026-12-16、リロード維持確認）。Instagram・TikTok（自分のみ）投入済み。音量は元平均-22.2dBを+4dB整音し平均-17.2dBで公開 |
| 35 | 副業でHPを開設する前に確認すること `2026-12-09-iteration-080-home-office-website-checklist.md` | business | 公開済み https://youtu.be/auFW9chBnzI （12シーン・3分05秒） | 公開済み https://youtu.be/6uE8RB_UIHg （縦型1分38秒・tips-progress構成、2026-12-16手動投入） | 担当キャラ: fox（business）。BGM: 通常 `bgm-playful`／ショート `bgm-sunny`。ナレーターは `piper-male`。アフィリエイトはA8（BSP Design まるなげHP）・申告実施済み。通常版は公開済みだった分、ショートは2026-12-16にStudio手動投入し申告「はい」を設定。重複していた非公開HPショート2本は削除済み |
| 36 | 在宅ワークの電源とコンセント `2026-12-09-iteration-083-home-office-power.md` | network | 公開済み https://youtu.be/x5oYhD6WGYI （12シーン・3分13秒、2026-12-16手動投入） | 公開済み https://youtu.be/W5PEmVcx0aE （縦型1分32秒・hook-compare-tips構成、2026-12-16手動投入） | 担当キャラ: owl（network）。BGM: 通常 `bgm-playful`／ショート `bgm-bright`。ナレーターは `piper-male`。アフィリエイトは記事リンク（BSP Design系）・申告実施済み（2026-12-16） |
| 37 | 光回線乗り換えと事務手続き `2026-12-09-iteration-082-home-office-line-switch.md` | network | 公開済み https://youtu.be/ld7ONoxow90 （12シーン・3分37秒、2026-12-16手動投入） | 公開済み https://youtu.be/klMkkVRiufU （縦型1分57秒・tips-progress構成、2026-12-16手動投入） | 担当キャラ: owl（network）。BGM: 通常 `bgm-pop2`（Local Forecast / Kevin MacLeod, CC BY）／ショート `bgm-pop1`（Carefree / Kevin MacLeod, CC BY）。ナレーターは `edge-nanami`。アフィリエイトはA8（とくとくBB光 mini）・申告実施済み（2026-12-16） |
| 38 | ノートPCかデスクトップPCか `2026-12-09-iteration-078-home-office-pc-choice.md` | device | 公開済み https://youtu.be/TNsiWVdW_fY （12シーン・2分57秒、2026-12-16手動投入） | 公開済み https://youtu.be/6O-U8ZqyGDY （縦型1分39秒・hero-tips-stat構成、2026-12-16手動投入） | 担当キャラ: robot（device）。BGM: 通常 `bgm-pop1`（Carefree / Kevin MacLeod, CC BY）／ショート `bgm-playful`。ナレーターは `piper-female`。アフィリエイトはA8（PC WRAP）・申告実施済み（2026-12-16） |
| 39 | 在宅ワークの情報セキュリティ対策 `2026-12-09-iteration-075-home-office-security.md` | network | 公開済み https://youtu.be/Om60ChxWSIU （12シーン・3分06秒、2026-12-16手動投入） | 公開済み https://youtu.be/X74xXb_Yz5A （縦型1分36秒・tips-progress構成、2026-12-16手動投入） | 担当キャラ: owl（network）。BGM: 通常・ショートとも `bgm-pop1`（Carefree / Kevin MacLeod, CC BY）。ナレーターは `piper-male-calm`。広告はカテゴリスポンサー（network枠）フォールバックでPRエンドカード使用・申告実施済み（2026-12-16） |
| 40 | 在宅ワークのフィッシング対策 `2026-12-09-iteration-076-home-office-fraud.md` | network | 公開済み https://youtu.be/-_aKIRflDg （12シーン・3分19秒、2026-12-16手動投入） | 公開済み https://youtu.be/9618g8BgRFY （縦型1分33秒・hook-compare-tips構成、2026-12-16手動投入） | 担当キャラ: owl（network）。BGM: 通常 `bgm-pop2`（Local Forecast / Kevin MacLeod, CC BY）／ショート `bgm-playful`。ナレーターは `piper-female`。アフィリエイトは楽天市場・申告実施済み（2026-12-16） |
| 41 | PCのアセットと保守 `2026-12-09-iteration-079-home-office-pc-maintenance.md` | device | 公開済み https://youtu.be/0jLNj-6kR8M （12シーン・3分26秒、2026-12-16手動投入） | 公開済み https://youtu.be/x-BQVz1IdJ0 （縦型1分45秒・hero-tips-stat構成、2026-12-16手動投入） | 担当キャラ: robot（device）。BGM: 通常 `bgm-pop1`（Carefree / Kevin MacLeod, CC BY）／ショート `bgm-playful`。ナレーターは `edge-nanami`。アフィリエイトはA8（PC WRAP）・申告実施済み（2026-12-16） |
| 42 | デスクに観葉植物を置く `2026-12-09-iteration-101-home-office-plants.md` | desk | 公開済み https://youtu.be/UQg3Pomrn-o （12シーン・2分38秒、2026-12-16手動投入） | 公開済み https://youtu.be/uuLwMesZGss （縦型1分34秒・tips-progress構成、2026-12-16手動投入） | 担当キャラ: bear（desk）。BGM: 通常 `bgm-sunny`／ショート `bgm-playful`。ナレーターは `edge-keita-brisk`。アフィリエイトは記事リンク（BSP Design系）・申告実施済み（2026-12-16） |
| 43 | デスクの引き出し整理 `2026-12-09-iteration-103-home-office-drawer-organization.md` | device | 公開済み https://youtu.be/BP_b5cV0p9w （12シーン・2分51秒、2026-12-16手動投入） | 公開済み https://youtu.be/Mx5i2JxAYGM （縦型1分10秒・hook-compare-tips構成、2026-12-16手動投入） | 担当キャラ: robot（device）。BGM: 通常 `bgm-pop1`（Carefree / Kevin MacLeod, CC BY）／ショート `bgm-bright`。ナレーターは `piper-male`。アフィリエイトはA8（PC WRAP）・申告実施済み（2026-12-16） |
| 44 | デスク作業の合間のストレッチ `2026-12-09-iteration-102-home-office-stretch.md` | device | 公開済み https://youtu.be/TQl0pFsSpa4 （12シーン・2分57秒、2026-12-16手動投入） | 公開済み https://youtu.be/1y3ATPYJGXw （縦型1分46秒・tips-progress構成、2026-12-16手動投入） | 担当キャラ: robot（device）。BGM: 通常・ショートとも `bgm-playful`。ナレーターは `edge-keita`。アフィリエイトはA8（PC WRAP）・申告実施済み（2026-12-16） |
| 45 | 在宅ワークのデスク整理 `2026-12-09-iteration-087-home-office-desk-organization.md` | device | 公開済み https://youtu.be/PykcC4bU0Wo （12シーン・3分22秒、2026-12-16手動投入） | 公開済み https://youtu.be/ewo0SoihOLM （縦型2分02秒・hero-tips-stat構成、2026-12-16手動投入） | 担当キャラ: robot（device）。BGM: 通常 `bgm-playful`／ショート `bgm-sunny`。ナレーターは `piper-male`。アフィリエイトはA8（PC WRAP）・申告実施済み（2026-12-16） |
| 46 | 在宅ワークのマウスとキーボード `2026-12-09-iteration-088-home-office-input-devices.md` | device | 公開済み https://youtu.be/YW0Cd0xfPZo （12シーン・3分09秒、2026-12-16手動投入） | 公開済み https://youtu.be/gsjh1Ac81RQ （縦型1分30秒・hook-compare-tips構成、2026-12-16手動投入） | 担当キャラ: robot（device）。BGM: 通常 `bgm-pop1`（Carefree / Kevin MacLeod, CC BY）／ショート `bgm-bright`。ナレーターは `edge-keita-brisk`。アフィリエイトはA8（PC WRAP）・申告実施済み（2026-12-16） |
| 47 | 在宅ワークのデスク照明 `2026-12-09-iteration-089-home-office-lighting.md` | device | 公開済み https://youtu.be/4jvcyh6f6OM （12シーン・3分30秒、2026-12-16手動投入） | 公開済み https://youtu.be/GGYXmqR2rlE （縦型2分21秒・tips-progress構成、2026-12-16手動投入） | 担当キャラ: robot（device）。BGM: 通常 `bgm-playful`／ショート `bgm-pop1`（Carefree / Kevin MacLeod, CC BY）。ナレーターは `piper-female-brisk`。アフィリエイトはA8（PC WRAP）・申告実施済み（2026-12-16） |
| 48 | スタンディングデスクコンバーターの選び方 `2026-12-09-iteration-090-standing-desk-converter.md` | device | 公開済み https://youtu.be/eJ-7OV0A15I （12シーン・3分43秒、2026-12-16手動投入） | 公開済み https://youtu.be/ZXM2RaqkZPk （縦型1分52秒・hook-compare-tips構成、2026-12-17にAPI投入で公開）。2026-12-16のStudio手動投入は1日アップロード上限到達で不成立、2026-12-17に上限リセットを確認してAPIで再投入 | 担当キャラ: robot（device）。BGM: 通常 `bgm-bright`／ショート `bgm-pop2`（Local Forecast / Kevin MacLeod, CC BY）。ナレーターは `edge-nanami`。アフィリエイトはA8（PC WRAP）・通常版は申告実施済み（2026-12-16）。ショートも2026-12-17にStudio編集画面で申告「はい」・保存確認済み |
| 49 | AIの回答の出典確認を習慣にする方法 `2026-12-15-ai-source-verification-habit.md` | ai | 公開済み https://youtu.be/QO5KxPlN-NA （21シーン・4分12秒） | 公開済み https://youtu.be/yBENW61pAZU （縦型1分00秒・tips-progress構成） | 担当キャラ: ai（AIオーブ）。BGM: 通常 `bgm-playful`／ショート `bgm-bright`。ナレーターは `edge-nanami`。アフィリエイト・カテゴリスポンサーなしのため記事案内カードで終了・申告なし。2026-12-16にアップロード一覧とAPIで公開済みを確認（以前「未公開」と誤記していた分を訂正） |
| 50 | 在宅ワークのデスクチェアとエルゴノミクス `2026-12-09-iteration-091-home-office-chair.md` | device | 公開済み https://youtu.be/Y5Hk5JX2az8 （12シーン・3分29秒、2026-12-17にAPI投入・サムネイル設定・申告「はい」リロード確認済み） | 公開済み https://youtu.be/KsvCtAWgJdU （縦型2分12秒・tips-progress構成、2026-12-17にStudio手動投入・申告「はい」実施済み） | 担当キャラ: robot（device）。BGM: 通常 `bgm-sunny`／ショート `bgm-pop1`（Carefree / Kevin MacLeod, CC BY）。ナレーターは `piper-female`（meta実測）。アフィリエイトはA8（PC WRAP）。通常版・ショートとも申告済み。検証・整音・C保存済み |
| 51 | 在宅ワークのウェブカメラとビデオ通話環境 `2026-12-09-iteration-092-home-office-webcam.md` | device | 制作済み・未公開（12シーン・3分40秒） | 制作済み・未公開（縦型2分30秒・hero-tips-stat構成） | 担当キャラ: robot（device）。BGM: 通常 `bgm-pop1`（Carefree / Kevin MacLeod, CC BY）／ショート `bgm-bright`。ナレーターは `piper-male`（meta実測）。アフィリエイトは記事リンク（BSP Design系）。公開後にStudioで申告「はい」が必要。検証・整音・C保存済み |
| 52 | 在宅ワークのリストレストとデスクマット `2026-12-09-iteration-093-home-office-wrist-rest.md` | device | 制作済み・未公開（12シーン・3分16秒） | 制作済み・未公開（縦型2分01秒・tips-progress構成） | 担当キャラ: robot（device）。BGM: 通常 `bgm-pop1`（Carefree / Kevin MacLeod, CC BY）／ショート `bgm-playful`。ナレーターは `edge-keita-brisk`（meta実測）。検証・整音（平均-17.7dB/-17.2dB）・C保存済み。Rドライブ満杯で初回レンダリング失敗後、再レンダリング成功。公開後にStudioで申告「はい」が必要 |
| 53 | モニタプライバシーフィルターの選び方 `2026-12-09-iteration-097-home-office-privacy-filter.md` | device | 制作済み・未公開（12シーン・4分23秒） | 制作済み・未公開（縦型2分15秒・hook-compare-tips構成） | 担当キャラ: robot（device）。BGM: 通常・ショートとも `bgm-sunny`。ナレーターは `edge-nanami-calm`（構成C・salt=1）。アフィリエイトはA8（PC WRAP）。検証・整音（平均-16.7dB/-16.5dB）・C保存済み。公開後にStudioで申告「はい」が必要 |
| 54 | 在宅ワークのヘッドセット選び `2026-12-09-iteration-098-home-office-headset.md` | device | 制作済み・未公開（12シーン・3分22秒） | 制作済み・未公開（縦型1分57秒・hero-tips-stat構成） | 担当キャラ: robot（device）。BGM: 通常 `bgm-playful`／ショート `bgm-pop1`（Carefree / Kevin MacLeod, CC BY）。ナレーターは `edge-keita`（構成A・salt=0、meta実測）。アフィリエイトはA8（e☆イヤホン）。検証・整音（平均-17.1dB/-17.3dB）・C保存済み。公開後にStudioで申告「はい」が必要 |
| 55 | 在宅ワークの眼の疲れとブルーライトカット `2026-12-09-iteration-099-home-office-blue-light.md` | device | 制作済み・未公開（12シーン・3分51秒） | 制作済み・未公開（縦型2分23秒・hero-tips-stat構成） | 担当キャラ: robot（device）。BGM: 通常 `bgm-pop1`（Carefree / Kevin MacLeod, CC BY）／ショート `bgm-playful`。ナレーターは `piper-male-calm`（構成B・salt=2、meta実測）。アフィリエイトはA8（PC WRAP）。検証・整音（平均-16.8dB/-16.3dB）・C保存済み。公開後にStudioで申告「はい」が必要 |
| 56 | 在宅ワークの作業習慣とルーティン `2026-12-09-iteration-104-home-office-productivity.md` | device | 制作済み・未公開（12シーン・3分40秒） | 制作済み・未公開（縦型1分45秒・hook-compare-tips構成） | 担当キャラ: robot（device）。BGM: 通常 `bgm-bright`／ショート `bgm-pop2`（Local Forecast / Kevin MacLeod, CC BY）。ナレーターは `piper-male`（構成D・salt=3、meta実測）。アフィリエイトはA8（PC WRAP）。検証済み（平均-18.2dB/-17.7dBのため整音不要）・C保存済み。公開後にStudioで申告「はい」が必要 |
| 57 | 周辺機器の整理とUSBハブの選び方 `2026-12-09-iteration-105-home-office-peripherals.md` | device | 制作済み・未公開（12シーン・4分25秒） | 制作済み・未公開（縦型2分36秒・hero-tips-stat構成） | 担当キャラ: robot（device）。BGM: 通常・ショートとも `bgm-sunny`。ナレーターは `edge-nanami-calm`（構成E・salt=5、meta実測）。アフィリエイトはA8（PC WRAP）。検証・整音（平均-16.6dB/-16.7dB）・C保存済み。公開後にStudioで申告「はい」が必要 |
| 58 | デスクの高さと座る姿勢 `2026-12-09-iteration-106-home-office-posture.md` | device | 制作済み・未公開（12シーン・3分47秒） | 制作済み・未公開（縦型1分39秒・hook-compare-tips構成） | 担当キャラ: robot（device）。BGM: 通常 `bgm-playful`／ショート `bgm-pop1`（Carefree / Kevin MacLeod, CC BY）。ナレーターは `edge-nanami`（構成A・salt=2、meta実測）。アフィリエイトはA8（PC WRAP）。検証・整音（平均-17.1dB/-17.4dB）・C保存済み。公開後にStudioで申告「はい」が必要 |
| 59 | オンラインミーティングの進め方 `2026-12-09-iteration-107-home-office-communication.md` | desk | 制作済み・未公開（12シーン・3分29秒） | 制作済み・未公開（縦型2分04秒・tips-progress構成） | 担当キャラ: bear（desk）。BGM: 通常 `bgm-pop2`（Local Forecast / Kevin MacLeod, CC BY）／ショート `bgm-playful`。ナレーターは `piper-male`（構成B・salt=4、meta実測）。アフィリエイトはA8（BSP Design まるなげHP）。検証済み（平均-17.4dB/-17.8dBのため整音不要）・C保存済み。公開後にStudioで申告「はい」が必要 |
| 60 | 在宅ワークの時間管理 `2026-12-09-iteration-108-home-office-scheduling.md` | device | 制作済み・未公開（12シーン・3分37秒） | 制作済み・未公開（縦型1分56秒・hero-tips-stat構成） | 担当キャラ: robot（device）。BGM: 通常 `bgm-playful`／ショート `bgm-sunny`。ナレーターは `edge-keita`（構成C・salt=3、meta実測）。アフィリエイトはA8（PC WRAP）。検証・整音（平均-16.9dB/-16.8dB）・C保存済み。公開後にStudioで申告「はい」が必要 |
| 61 | 在宅ワークのコミュニケーションツール `2026-12-09-iteration-109-home-office-communication-tools.md` | desk | 制作済み・未公開（12シーン・3分50秒） | 制作済み・未公開（縦型2分21秒・hero-tips-stat構成） | 担当キャラ: bear（desk）。BGM: 通常 `bgm-bright`／ショート `bgm-pop2`（Local Forecast / Kevin MacLeod, CC BY）。ナレーターは `piper-female-brisk`（構成D・salt=1、meta実測）。アフィリエイトはA8（BSP Design まるなげHP）。検証・整音（平均-17.0dB/-16.6dB）・C保存済み。公開後にStudioで申告「はい」が必要 |
| 62 | ワークステーションの見直し `2026-12-09-iteration-110-home-office-workstation-assessment.md` | device | 制作済み・未公開（12シーン・3分31秒） | 制作済み・未公開（縦型1分35秒・hook-compare-tips構成） | 担当キャラ: robot（device）。BGM: 通常・ショートとも `bgm-pop1`（Carefree / Kevin MacLeod, CC BY）。ナレーターは `piper-female`（構成E・salt=5、meta実測）。アフィリエイトはA8（PC WRAP）。検証・整音（平均-16.7dB/-16.8dB）・C保存済み。公開後にStudioで申告「はい」が必要 |
| 63 | エルゴノミクスアクセサリー `2026-12-09-iteration-112-home-office-ergonomics-accessories.md` | device | 制作済み・未公開（12シーン・4分11秒） | 制作済み・未公開（縦型2分30秒・tips-progress構成） | 担当キャラ: robot（device）。BGM: 通常・ショートとも `bgm-pop2`（Local Forecast / Kevin MacLeod, CC BY）。ナレーターは `edge-nanami`（構成A・salt=5、meta実測）。アフィリエイトはA8（PC WRAP）。検証・整音（平均-16.4dB/-16.6dB）・C保存済み。公開後にStudioで申告「はい」が必要。2026-12-16に区切りとして制作を一時停止（次作は未着手） |
| 64 | 在宅ワーク市場レポート 6-12-16-wfh-market-report-2026.md | market | 公開済み https://youtu.be/0BTFGa03l0c （16シーン・4分12秒、2026-12-16） | 公開済み https://youtu.be/E6T3Mll_8ss （縦型1080×1920・82秒、2026-12-16再レンダリング／再アップ。旧横型 Hm8SCF2CaOE は同日削除済み） | 担当キャラ: pigeon（market新規登録）。BGM: ロング gm-pop2／ショート gm-pop1。ヒーロー背景: desk。アフィリエイトなし（記事誘導のみ・申告不要）。R: 揮発で light 背景・BGM が消失していたため make_light_backgrounds.py 再生成＋bgm を blog-videos\\bgm から復元してからレンダリング |
| 64b | 同上（ショート追加3本・同一ロング音声の再利用） | market | — | 公開済み（縦型1080×1920で再レンダリング／再アップ、2026-12-16）: short2 雇用編（70秒）https://youtu.be/zYE2MNFLsRE ／ short3 賃金編（81秒）https://youtu.be/neMoBjPMQvI ／ short4 準備編（62秒）https://youtu.be/fJzJfypuvYA（旧横型 -iQFmu50Zqg / Z2HhMDmWl-U / MsxE4k40Opk は同日削除済み） | salt 2/3/4 でパターン・BGM・キャラを分離（short2: bright+cat、short3: pop1+turtle、short4: pop1+pigeon）。R: 揮発で bgm-bright 等が消えていたため generate_bgm.py で全7トラック再生成し blog-videos\\bgm へ永続バックアップ |
| 65 | テレワーク実施率 `2026-12-17-telework-population-rate-2026.md` | market | 公開済み https://youtu.be/LWQbL1ynvzA （13シーン・3分27秒・1920×1080、2026-12-18） | 公開済み https://youtu.be/W6x-LbriMao （縦型1080×1920・1分55秒、2026-12-18） | 担当キャラ: cat/fox/penguin ほかローテ。BGM: ロング `bgm-pop2`／ショート `bgm-pop1`。ナレーター: `edge-nanami-calm`（salt=2、piper環境がpyopenjtalkでビルド不可のためedgeに切替）。データ: 雇用型25.2%（+0.6pt）／実施率16.8%（+1.2pt）／自営型30.7%。公開済み（2026-12-18） |
| 65b | 同上（ショート・同一ロング音声の再利用） | market | — | 制作済み・未公開（縦型1080×1920・1分55秒・7シーン） | salt=1。サムネ: `thumbs\telework-population-rate-short.png`。QR: `qr\telework-rate.png` |
| 66 | 年齢別賃金カーブ `2026-12-17-age-wage-curve-data.md` | market | 公開済み https://youtu.be/rnwwaZRcsSk （13シーン・3分48秒・1920×1080・bar_chart使用、2026-12-18） | 公開済み https://youtu.be/UzWZDXvuwSc （縦型1080×1920・2分05秒、2026-12-18） | 担当キャラ: cat/fox/dog ほか。BGM: ロング `bgm-playful`／ショート `bgm-bright`。ナレーター: `edge-nanami-calm`（salt=1）。データ: 賃金340.6千円（+3.1%）／男ピーク55-59歳445.6千円／格差76.6／規模差約8万円。※記事のピーク年齢を45-49から55-59に修正済み（コミット `a751049f`）。公開済み（2026-12-18・API一括20本のうち） |
| 66b | 同上（ショート・同一ロング音声の再利用） | market | — | 制作済み・未公開（縦型1080×1920・2分05秒・7シーン） | salt=2。サムネ: `thumbs\age-wage-curve-short.png`。QR: `qr\age-wage.png` |
| 67 | 労働移動（入職・離職） `2026-12-17-job-entry-exit-rate-data.md` | market | 公開済み https://youtu.be/S8joShLD0e8 （13シーン・2分38秒・1920×1080・bar_chart使用、2026-12-18） | 公開済み https://youtu.be/rEwMcy_xfwg （縦型1080×1920・1分33秒、2026-12-18） | 担当キャラ: rabbit/owl/human ほか。BGM: ロング `bgm-playful`／ショート `bgm-sunny`。ナレーター: `edge-keita-brisk`（salt=2）。データ: 入職率14.7%／離職率13.7%／超過+1.0pt／転職賃金増加40.8%対減少31.0%。公開済み（2026-12-18・API一括20本のうち） |
| 67b | 同上（ショート・同一ロング音声の再利用） | market | — | 制作済み・未公開（縦型1080×1920・1分33秒・7シーン） | salt=3。サムネ: `thumbs\job-entry-exit-rate-short.png`。QR: `qr\job-mobility.png`。6本のMP4・サムネ・メタデータ・export束は blog-videos へ保存済み。環境メモ: piperのpyopenjtalkがWindowsでビルド不可のため、日本語ナレーションはedge-tts運用に切替（rosterのedge音声を使用） |
| 68 | 育児休業・管理職 `2026-12-17-childcare-leave-ratio-data.md` | market | 公開済み https://youtu.be/FUl5M05amso （12シーン・2分28秒・1920×1080・bar_chart使用、2026-12-18） | 公開済み https://youtu.be/F1q_VB_k-Yo （縦型1080×1920・1分20秒・statファースト構成、2026-12-18） | ナレーター: `edge-keita-brisk`（salt=0）。BGM: ロング `bgm-playful`／ショート `bgm-pop2`。データ: 男性育休50.9%（初の5割超）／女性88.3%／管理職課長13.2%。ショートはタイトルカードなしの数字フック開始。サムネはL2大数字レイアウト（新ジェネレータ `make_market_thumbs_varied.py`）。公開済み（2026-12-18・API一括20本のうち） |
| 68b | 同上（ショート・同一ロング音声の再利用） | market | — | 制作済み・未公開（縦型1080×1920・1分20秒・6シーン） | salt=3。サムネ: L2大数字型 `thumbs\childcare-leave-short.png`。QR: `qr\childcare-leave.png` |
| 69 | 確定申告・e-Tax `2026-12-17-etax-home-filing-data.md` | market | 公開済み https://youtu.be/U_-CCycq9D8 （14シーン・3分47秒・1920×1080・BGM news手動上書き、2026-12-18） | 公開済み https://youtu.be/-6fK1tAqhyE （縦型1080×1920・1分58秒・BGM bright手動上書き、2026-12-18） | ナレーター: `edge-nanami`（salt=0）。データ: e-Tax 77.1%／自宅申告40.3%／スマホ665万人／令和8年分から閉庁日対応終了。サムネはL4写真＋大数字レイアウト。公開済み（2026-12-18・API一括20本のうち） |
| 69b | 同上（ショート・同一ロング音声の再利用） | market | — | 制作済み・未公開（縦型1080×1920・1分58秒・7シーン） | salt=3。サムネ: L4 `thumbs\etax-filing-short.png`。QR: `qr\etax-filing.png` |
| 70 | 有給休暇 `2026-12-17-paid-leave-usage-data.md` | market | 公開済み https://youtu.be/QgvQkMOlrig （11シーン・2分59秒・1920×1080・bar_chart使用、2026-12-18） | 公開済み https://youtu.be/jh-kFcl4b58 （縦型1080×1920・1分49秒・BGM calm手動上書き、2026-12-18） | ナレーター: `edge-nanami-calm`（salt=5）。BGM: ロング `bgm-playful`／ショート `bgm-calm`（休暇テーマに合わせ低め）。データ: 取得率66.9%（過去最高）／12.1日・付与18.1日／年間休日112.4日。サムネはL3スプリットレイアウト。公開済み（2026-12-18・API一括20本のうち） |
| 70b | 同上（ショート・同一ロング音声の再利用） | market | — | 制作済み・未公開（縦型1080×1920・1分49秒・7シーン） | salt=1。サムネ: L3 `thumbs\paid-leave-short.png`。QR: `qr\paid-leave.png`。**サムネ差別化方針（2026-12-17ユーザー指示）**: 4レイアウト（L1写真パネル／L2大数字／L3スプリット／L4写真＋大数字）を動画ごとにローテーションし、グリッドが単調にならないようにする。アクセントはmarketローズ系で統一 |
| 71 | 自営業主の構造 `2026-12-17-self-employment-structure-labor-data.md` | market | 公開済み https://youtu.be/fCzEEGgn5Mw （12シーン・2分46秒・1920×1080・BGM mellow手動上書き、2026-12-18） | 公開済み https://youtu.be/3QVhyNEsXuA （縦型1080×1920・1分37秒、2026-12-18） | ナレーター: `edge-keita-brisk`（salt=0）。BGM: ロング `bgm-mellow`（未使用トラック投入）／ショート `bgm-pop1`。データ: 自営605万人▲19万人／雇用6,269万人+55万人／10年で雇用+600万・自営▲44万。サムネはL1写真パネル型。公開済み（2026-12-18・API一括20本のうち） |
| 71b | 同上（ショート・同一ロング音声の再利用） | market | — | 制作済み・未公開（縦型1080×1920・1分37秒・7シーン・comparisonフック開始） | salt=2。サムネ: L1 `thumbs\self-employment-short.png`。QR: `qr\self-employment.png` |
| 72 | 家計の資産・負債 `2026-12-17-household-assets-income-survey.md` | market | 公開済み https://youtu.be/kBhUfSGERwo （13シーン・2分46秒・1920×1080・bar_chart使用、2026-12-18） | 公開済み https://youtu.be/UZTDdSp6CV0 （縦型1080×1920・1分24秒、2026-12-18） | ナレーター: `edge-keita`（salt=5）。BGM: ロング `bgm-sunny`／ショート `bgm-playful`。データ: 勤労世帯収入671.9万円／金融資産1,527.2万円+19.3%／純資産+27.8%／五分位差5.1倍。サムネはL4写真＋大数字型。公開済み（2026-12-18・API一括20本のうち） |
| 72b | 同上（ショート・同一ロング音声の再利用） | market | — | 制作済み・未公開（縦型1080×1920・1分24秒・7シーン） | salt=1。サムネ: L4 `thumbs\household-assets-short.png`。QR: `qr\financial-assets.png` |
| 73 | 新卒3年以内離職 `2026-12-17-new-graduate-turnover-data.md` | market | 公開済み https://youtu.be/4J0VcauVTh0 （11シーン・3分07秒・1920×1080・bar_chart使用、2026-12-18） | 公開済み https://youtu.be/nmZo7YQABVU （縦型1080×1920・2分03秒・BGM bright、2026-12-18） | ナレーター: `edge-nanami-calm`（salt=0）。BGM: ロング `bgm-pop1`／ショート `bgm-bright`。データ: 大卒31.2%▲2.6pt／高卒36.9%／規模差58.2%対24.2%。サムネはL2大数字型。公開済み（2026-12-18・API一括20本のうち） |
| 73b | 同上（ショート・同一ロング音声の再利用） | market | — | 制作済み・未公開（縦型1080×1920・2分03秒・7シーン） | salt=4。サムネ: L2 `thumbs\grad-turnover-short.png`。QR: `qr\grad-turnover.png`。生成スクリプトはジェネレータ（`gen_builders3.py` 相当）で一括生成→ITEMS修正（fix_short_items.py）。バッチ3で累計12記事ペア完成、残り動画未作成10本 |
| 74 | 非正規雇用の需要 `2026-12-16-nonregular-employment-wfh-data.md` | market | 公開済み https://youtu.be/ONUeBGjB4wk （12シーン・2分56秒・1920×1080・bar_chart使用、2026-12-18） | 公開済み https://youtu.be/bCaS_kZjvoA （縦型1080×1920・1分48秒、2026-12-18） | ナレーター: `edge-nanami`（salt=2）。BGM: ロング `bgm-pop2`／ショート `bgm-playful`。データ: 非正規+26万人／理由首位「都合のよい時間」女554万人／両立231万人／LU4 5.8%。サムネはL3スプリット型。公開済み（2026-12-18・API一括20本のうち） |
| 74b | 同上（ショート・同一ロング音声の再利用） | market | — | 制作済み・未公開（縦型1080×1920・1分48秒・7シーン） | salt=1。サムネ: L3 `thumbs\nonregular-employment-short.png`。QR: `qr\nonregular-employment.png` |
| 75 | 平均給与487万円 `2026-12-17-average-salary-data-minkan-survey.md` | market | 公開済み https://youtu.be/B0-JHDS4ZWc （12シーン・2分36秒・1920×1080・bar_chart使用、2026-12-19） | 公開済み https://youtu.be/fYHnmJerqSE （縦型1080×1920・1分35秒・BGM bright、2026-12-19） | ナレーター: `edge-keita-brisk`（salt=3）。BGM: ロング `bgm-sunny`／ショート `bgm-bright`。データ: 平均給与487万円+1.9%／正社員539万対以外210万／規模差約150万円。サムネはL2大数字型。公開済み（2026-12-19・API一括20本のうち） |
| 75b | 同上（ショート・同一ロング音声の再利用） | market | — | 制作済み・未公開（縦型1080×1920・1分35秒・7シーン） | salt=2。サムネ: L2 `thumbs\average-salary-short.png`。QR: `qr\average-salary.png` |
| 76 | 介護と仕事 `2026-12-17-nursing-care-work-balance-data.md` | market | 公開済み https://youtu.be/n6PkjFfIEe4 （12シーン・3分08秒・1920×1080・bar_chart使用・BGM calm、2026-12-19） | 公開済み https://youtu.be/Eae581EkeGU （縦型1080×1920・1分54秒、2026-12-19） | ナレーター: `edge-nanami-calm`（salt=0）。BGM: ロング `bgm-calm`／ショート `bgm-sunny`。データ: 介護者の66.9%が女性／配偶者22.5%・子18.2%／原因は認知症23.6%・骨折転倒14.8%。サムネはL1写真パネル型。**教訓**: R: の空きが約450MBまで減りレンダリング途中で書込失敗→未コピーMP4を削除済み。以後はレンダリング直後にC:へコピーする運用に変更（本バッチで3本再レンダリング）。公開済み（2026-12-19・API一括20本のうち） |
| 76b | 同上（ショート・同一ロング音声の再利用） | market | — | 制作済み・未公開（縦型1080×1920・1分54秒・7シーン） | salt=0。サムネ: L1 `thumbs\nursing-care-short.png`。QR: `qr\nursing-care.png`。バッチ4で累計15記事ペア完成、残り動画未作成7本 |
| 77 | 食料の物価 `2026-12-17-food-price-cpi-breakdown.md` | market | 公開済み https://youtu.be/wrznOk_NzOU （11シーン・2分53秒・1920×1080、2026-12-19） | 公開済み https://youtu.be/_g5-8DtNXis （縦型1080×1920・1分53秒・BGM pop2、2026-12-19） | ナレーター: `edge-nanami-calm`（salt=1）。BGM: ロング `bgm-bright`／ショート `bgm-pop2`。データ: 総合+2.3%／生鮮・エネ除く+2.2%／調理食品+4.2%・外食+2.4%。サムネはL4写真＋大数字型。公開済み（2026-12-19・API一括20本のうち） |
| 77b | 同上（ショート・同一ロング音声の再利用） | market | — | 制作済み・未公開（縦型1080×1920・1分53秒・7シーン） | salt=1。サムネ: L4 `thumbs\food-price-short.png`。QR: `qr\food-price.png` |
| 78 | 転職・副業タイミング `2026-12-16-job-market-timing-side-business.md` | market | 公開済み https://youtu.be/RGsFKVqMUIA （11シーン・2分19秒・1920×1080、2026-12-20） | 公開済み https://youtu.be/tTDEC9w9K2c （縦型1080×1920・1分28秒、2026-12-20） | ナレーター: `edge-keita-brisk`（salt=0）。BGM: ロング `bgm-playful`／ショート `bgm-sunny`。データ: 有効求人倍率1.19倍／実質GDP -0.0%・名目+0.4%／雇用者報酬+1.1%／CI 119.5。サムネはL2大数字型。公開済み（2026-12-20・API一括20本のうち） |
| 78b | 同上（ショート・同一ロング音声の再利用） | market | — | 公開済み https://youtu.be/tTDEC9w9K2c （縦型1080×1920・1分28秒・7シーン、2026-12-20） | salt=0。サムネ: L2 `thumbs\job-timing-short.png`。QR: `qr\job-timing.png` |
| 79 | 世帯所得の平均と中央値 `2026-12-17-household-income-survey-2026.md` | market | 公開済み https://youtu.be/6zubW4AgnmQ （11シーン・2分30秒・1920×1080・bar_chart使用、2026-12-19） | 公開済み https://youtu.be/wO9akrtKVzQ （縦型1080×1920・1分38秒・BGM mellow、2026-12-19） | ナレーター: `edge-keita`（salt=5）。BGM: ロング `bgm-pop1`／ショート `bgm-mellow`。データ: 平均575.2万円+7.3%／中央値451万円・平均以下61.5%／40-49歳814.6万円がピーク。サムネはL1写真パネル型。公開済み（2026-12-19・API一括20本のうち） |
| 79b | 同上（ショート・同一ロング音声の再利用） | market | — | 制作済み・未公開（縦型1080×1920・1分38秒・7シーン） | salt=1。サムネ: L1 `thumbs\household-income-short.png`。QR: `qr\household-income.png`。バッチ5で累計18記事ペア完成、残り動画未作成4本（賃金物価／家計消費／通信利用／開業廃業） |
| 80 | 賃金と物価 `2026-12-16-wage-price-environment-investment-timing.md` | market | 公開済み https://youtu.be/ykeCDlWqS0U （11シーン・2分08秒・1920×1080、2026-12-19） | 公開済み https://youtu.be/Ge8XO98d3BU （縦型1080×1920・1分13秒・6シーン、2026-12-19） | ナレーター: `edge-keita-brisk`（salt=0）。BGM: ロング `bgm-bright`／ショート `bgm-pop2`。データ: 現金給与+4.4%／CPI+2.3%／実質+2.0%／賞与44.9万円+5.3%／労働時間-1.4%。サムネはL2大数字型。公開済み（2026-12-19・API一括20本のうち） |
| 80b | 同上（ショート・同一ロング音声の再利用） | market | — | 制作済み・未公開（縦型1080×1920・1分13秒・6シーン） | salt=0。サムネ: L2 `thumbs\wage-price-short.png`。QR: `qr\wage-price.png` |
| 81 | 家計の消費支出 `2026-12-16-household-budget-environment-investment.md` | market | 公開済み https://youtu.be/mwPLwvkadxM （9シーン・2分14秒・1920×1080、2026-12-19） | 公開済み https://youtu.be/8St7aFOy8fk （縦型1080×1920・1分31秒・BGM calm、2026-12-19） | ナレーター: `edge-nanami`（salt=1）。BGM: ロング `bgm-sunny`／ショート `bgm-calm`。データ: 消費支出-10.0%（単月）／実収入+0.9%／非消費支出+2.0%。サムネはL4写真＋大数字型。公開済み（2026-12-19・API一括20本のうち） |
| 81b | 同上（ショート・同一ロング音声の再利用） | market | — | 制作済み・未公開（縦型1080×1920・1分31秒・6シーン） | salt=2。サムネ: L4 `thumbs\budget-short.png`。QR: `qr\household-budget.png` |
| 82 | 通信利用の土台 `2026-12-16-internet-usage-telework-foundation.md` | market | 公開済み https://youtu.be/juIouIC4h4w （10シーン・2分17秒・1920×1080・bar_chart使用、2026-12-19） | 公開済み https://youtu.be/dMER3KkE_ow （縦型1080×1920・1分33秒・BGM mellow、2026-12-19） | ナレーター: `edge-nanami`（salt=0）。BGM: ロング `bgm-pop1`／ショート `bgm-mellow`。データ: 世帯90.8%／個人85.7%／企業100%／利用場所 外出先52.5%対職場45.5%。サムネはL3スプリット型。公開済み（2026-12-19・API一括20本のうち） |
| 82b | 同上（ショート・同一ロング音声の再利用） | market | — | 制作済み・未公開（縦型1080×1920・1分33秒・7シーン） | salt=2。サムネ: L3 `thumbs\internet-foundation-short.png`。QR: `qr\internet-foundation.png` |
| 83 | 開業と廃業 `2026-12-17-startup-closure-rate-data.md` | market | 公開済み https://youtu.be/UafJixHGndY （11シーン・2分22秒・1920×1080、2026-12-19） | 公開済み https://youtu.be/_jhUWX7UQYo （縦型1080×1920・1分28秒・BGM sunny、2026-12-19） | ナレーター: `edge-keita`（salt=3）。BGM: ロング `bgm-playful`／ショート `bgm-sunny`。データ: 開業率3.8%／廃業率3.7%／倒産10,300件／休廃業7,949件。サムネはL1写真パネル型。**バッチ6で市場記事20本すべての動画化が完了**（ロング20本＋ショート24本、計44本・すべて未公開） |
| 83b | 同上（ショート・同一ロング音声の再利用） | market | — | 制作済み・未公開（縦型1080×1920・1分28秒・7シーン） | salt=2。サムネ: L1 `thumbs\startup-closure-short.png`。QR: `qr\startup-closure.png`。市場カテゴリの動画未作成は0本 |

ローカル原本の場所（永続側）:
- 外付けSSD通常: `C:\Users\chi\Downloads\blog-videos\external-ssd-longform.mp4`
- 外付けSSDショート: `C:\Users\chi\Downloads\blog-videos\external-ssd-short.mp4`
- 自宅Wi-Fi通常: `C:\Users\chi\Downloads\blog-videos\home-wifi-security-longform.mp4`
- 自宅Wi-Fiショート: `C:\Users\chi\Downloads\blog-videos\home-wifi-security-short.mp4`
- イヤホン通常: `C:\Users\chi\Downloads\blog-videos\earphone-checklist-longform.mp4`
- イヤホンショート: `C:\Users\chi\Downloads\blog-videos\earphone-checklist-short.mp4`
- デスク環境通常: `C:\Users\chi\Downloads\blog-videos\home-desk-checklist-longform.mp4`
- デスク環境ショート: `C:\Users\chi\Downloads\blog-videos\home-desk-checklist-short.mp4`
- 動画編集スクール通常: `C:\Users\chi\Downloads\blog-videos\video-school-checklist-longform.mp4`
- 動画編集スクールショート: `C:\Users\chi\Downloads\blog-videos\video-school-checklist-short.mp4`
- 経費通常: `C:\Users\chi\Downloads\blog-videos\home-office-expenses-longform.mp4`
- 経費ショート: `C:\Users\chi\Downloads\blog-videos\home-office-expenses-short.mp4`
- 光回線通常: `C:\Users\chi\Downloads\blog-videos\home-internet-line-longform.mp4`
- 光回線ショート: `C:\Users\chi\Downloads\blog-videos\home-internet-line-short.mp4`
- 動画編集PC通常: `C:\Users\chi\Downloads\blog-videos\video-edit-pc-longform.mp4`
- 動画編集PCショート: `C:\Users\chi\Downloads\blog-videos\video-edit-pc-short.mp4`
- 中古PC通常: `C:\Users\chi\Downloads\blog-videos\used-pc-windows11-longform.mp4`
- 中古PCショート: `C:\Users\chi\Downloads\blog-videos\used-pc-windows11-short.mp4`
- テレワーク労働時間通常: `C:\Users\chi\Downloads\blog-videos\telework-work-hours-longform.mp4`
- テレワーク労働時間ショート: `C:\Users\chi\Downloads\blog-videos\telework-work-hours-short.mp4`
- AIプロンプト基礎通常: `C:\Users\chi\Downloads\blog-videos\ai-prompt-basics-longform.mp4`
- AIプロンプト基礎ショート: `C:\Users\chi\Downloads\blog-videos\ai-prompt-basics-short.mp4`
- AIチャット安全通常: `C:\Users\chi\Downloads\blog-videos\ai-chat-safety-longform.mp4`
- AIチャット安全ショート: `C:\Users\chi\Downloads\blog-videos\ai-chat-safety-short.mp4`
- AI事実確認通常: `C:\Users\chi\Downloads\blog-videos\ai-fact-checking-longform.mp4`
- AI事実確認ショート: `C:\Users\chi\Downloads\blog-videos\ai-fact-checking-short.mp4`
- AIプロンプト管理通常: `C:\Users\chi\Downloads\blog-videos\ai-prompt-library-longform.mp4`
- AIプロンプト管理ショート: `C:\Users\chi\Downloads\blog-videos\ai-prompt-library-short.mp4`
- Wi-Fi速度通常: `C:\Users\chi\Downloads\blog-videos\wifi-slow-speed-longform.mp4`
- Wi-Fi速度ショート: `C:\Users\chi\Downloads\blog-videos\wifi-slow-speed-short.mp4`
- Wi-Fi夜通常: `C:\Users\chi\Downloads\blog-videos\wifi-slow-at-night-longform.mp4`
- Wi-Fi夜ショート: `C:\Users\chi\Downloads\blog-videos\wifi-slow-at-night-short.mp4`
- AI記事ライティング通常: `C:\Users\chi\Downloads\blog-videos\ai-article-writing-longform.mp4`
- AI記事ライティングショート: `C:\Users\chi\Downloadslog-videosi-article-writing-short.mp4`
- AI文章推敲通常: `C:\Users\chi\Downloads\blog-videos\ai-writing-revision-longform.mp4`
- AI文章推敲ショート: `C:\Users\chi\Downloads\blog-videos\ai-writing-revision-short.mp4`
- 文章校正通常: `C:\Users\chi\Downloads\blog-videos\proofreading-writing-longform.mp4`
- 文章校正ショート: `C:\Users\chi\Downloads\blog-videos\proofreading-writing-short.mp4`
- ファイル共有通常: `C:\Users\chi\Downloads\blog-videos\cloud-storage-sharing-longform.mp4`
- ファイル共有ショート: `C:\Users\chi\Downloads\blog-videos\cloud-storage-sharing-short.mp4`
- オーディオブック通常: `C:\Users\chi\Downloads\blog-videos\audiobook-learning-longform.mp4`
- オーディオブックショート: `C:\Users\chi\Downloads\blog-videos\audiobook-learning-short.mp4`
- メッシュWi-Fi通常: `C:\Users\chi\Downloads\blog-videos\mesh-wifi-longform.mp4`
- メッシュWi-Fiショート: `C:\Users\chi\Downloads\blog-videos\mesh-wifi-short.mp4`
- デスクライト通常: `C:\Users\chi\Downloads\blog-videos\desk-light-longform.mp4`
- デスクライトショート: `C:\Users\chi\Downloads\blog-videos\desk-light-short.mp4`
- キーボード通常: `C:\Users\chi\Downloads\blog-videos\keyboard-checklist-longform.mp4`
- キーボードショート: `C:\Users\chi\Downloads\blog-videos\keyboard-checklist-short.mp4`
- モニターライトバー通常: `C:\Users\chi\Downloads\blog-videos\monitor-light-bar-longform.mp4`
- モニターライトバーショート: `C:\Users\chi\Downloads\blog-videos\monitor-light-bar-short.mp4`
- オンライン講座通常: `C:\Users\chi\Downloads\blog-videos\online-course-keep-going-longform.mp4`
- オンライン講座ショート: `C:\Users\chi\Downloads\blog-videos\online-course-keep-going-short.mp4`
- ワイヤレスキーボード通常: `C:\Users\chi\Downloads\blog-videos\wireless-keyboard-longform.mp4`
- ワイヤレスキーボードショート: `C:\Users\chi\Downloads\blog-videos\wireless-keyboard-short.mp4`
- デスクマット通常: `C:\Users\chi\Downloads\blog-videos\desk-mat-longform.mp4`
- デスクマットショート: `C:\Users\chi\Downloads\blog-videos\desk-mat-short.mp4`
- オンライン英会話通常: `C:\Users\chi\Downloads\blog-videos\online-english-keep-going-longform.mp4`
- オンライン英会話ショート: `C:\Users\chi\Downloads\blog-videos\online-english-keep-going-short.mp4`
- 椅子通常: `C:\Users\chi\Downloads\blog-videos\home-office-chair-longform.mp4`
- 椅子ショート: `C:\Users\chi\Downloads\blog-videos\home-office-chair-short.mp4`
- モニターアーム通常: `C:\Users\chi\Downloads\blog-videos\home-office-monitor-arm-longform.mp4`
- モニターアームショート: `C:\Users\chi\Downloads\blog-videos\home-office-monitor-arm-short.mp4`
- バックアップ通常: `C:\Users\chi\Downloads\blog-videos\home-office-backup-longform.mp4`
- バックアップショート: `C:\Users\chi\Downloads\blog-videos\home-office-backup-short.mp4`
- ケーブル整理通常: `C:\Users\chi\Downloads\blog-videos\home-office-cable-longform.mp4`
- ケーブル整理ショート: `C:\Users\chi\Downloads\blog-videos\home-office-cable-short.mp4`
- インボイス通常: `C:\Users\chi\Downloads\blog-videos\invoice-practice-longform.mp4`
- インボイスショート: `C:\Users\chi\Downloads\blog-videos\invoice-practice-short.mp4`

- HP開設前確認通常: `C:\Users\chi\Downloads\blog-videos\home-office-website-longform.mp4`
- HP開設前確認ショート: `C:\Users\chi\Downloads\blog-videos\home-office-website-short.mp4`
- 電源通常: `C:\Users\chi\Downloads\blog-videos\home-office-power-longform.mp4`
- 電源ショート: `C:\Users\chi\Downloads\blog-videos\home-office-power-short.mp4`
- 光回線乗り換え通常: `C:\Users\chi\Downloads\blog-videos\home-office-line-switch-longform.mp4`
- 光回線乗り換えショート: `C:\Users\chi\Downloads\blog-videos\home-office-line-switch-short.mp4`
- PC選び通常: `C:\Users\chi\Downloads\blog-videos\home-office-pc-choice-longform.mp4`
- PC選びショート: `C:\Users\chi\Downloads\blog-videos\home-office-pc-choice-short.mp4`
- 情報セキュリティ通常: `C:\Users\chi\Downloads\blog-videos\home-office-security-longform.mp4`
- 情報セキュリティショート: `C:\Users\chi\Downloads\blog-videos\home-office-security-short.mp4`
- フィッシング対策通常: `C:\Users\chi\Downloads\blog-videos\home-office-fraud-longform.mp4`
- フィッシング対策ショート: `C:\Users\chi\Downloads\blog-videos\home-office-fraud-short.mp4`
- PC保守通常: `C:\Users\chi\Downloads\blog-videos\home-office-pc-maintenance-longform.mp4`
- PC保守ショート: `C:\Users\chi\Downloads\blog-videos\home-office-pc-maintenance-short.mp4`
- 観葉植物通常: `C:\Users\chi\Downloads\blog-videos\home-office-plants-longform.mp4`
- 観葉植物ショート: `C:\Users\chi\Downloads\blog-videos\home-office-plants-short.mp4`
- 引き出し整理通常: `C:\Users\chi\Downloads\blog-videos\home-office-drawer-longform.mp4`
- 引き出し整理ショート: `C:\Users\chi\Downloads\blog-videos\home-office-drawer-short.mp4`
- ストレッチ通常: `C:\Users\chi\Downloads\blog-videos\home-office-stretch-longform.mp4`
- ストレッチショート: `C:\Users\chi\Downloads\blog-videos\home-office-stretch-short.mp4`
- デスク整理通常: `C:\Users\chi\Downloads\blog-videos\home-office-desk-organization-longform.mp4`
- デスク整理ショート: `C:\Users\chi\Downloads\blog-videos\home-office-desk-organization-short.mp4`
- マウスとキーボード通常: `C:\Users\chi\Downloads\blog-videos\home-office-input-devices-longform.mp4`
- マウスとキーボードショート: `C:\Users\chi\Downloads\blog-videos\home-office-input-devices-short.mp4`
- デスク照明通常: `C:\Users\chi\Downloads\blog-videos\home-office-lighting-longform.mp4`
- デスク照明ショート: `C:\Users\chi\Downloads\blog-videos\home-office-lighting-short.mp4`
- コンバーター通常: `C:\Users\chi\Downloads\blog-videos\standing-desk-converter-longform.mp4`
- コンバーターショート: `C:\Users\chi\Downloads\blog-videos\standing-desk-converter-short.mp4`
- AI出典確認通常: `C:\Users\chi\Downloads\blog-videos\ai-source-verification-longform.mp4`
- AI出典確認ショート: `C:\Users\chi\Downloads\blog-videos\ai-source-verification-short.mp4`
- デスクチェア（エルゴノミクス）通常: `C:\Users\chi\Downloads\blog-videos\home-office-chair-ergonomics-longform.mp4`
- デスクチェア（エルゴノミクス）ショート: `C:\Users\chi\Downloads\blog-videos\home-office-chair-ergonomics-short.mp4`
- ウェブカメラ通常: `C:\Users\chi\Downloads\blog-videos\home-office-webcam-longform.mp4`
- ウェブカメラショート: `C:\Users\chi\Downloads\blog-videos\home-office-webcam-short.mp4`
- リストレスト通常: `C:\Users\chi\Downloads\blog-videos\home-office-wrist-rest-longform.mp4`
- リストレストショート: `C:\Users\chi\Downloads\blog-videos\home-office-wrist-rest-short.mp4`
- プライバシーフィルター通常: `C:\Users\chi\Downloads\blog-videos\home-office-privacy-filter-longform.mp4`
- プライバシーフィルターショート: `C:\Users\chi\Downloads\blog-videos\home-office-privacy-filter-short.mp4`

- ヘッドセット通常: `C:\Users\chi\Downloads\blog-videos\home-office-headset-longform.mp4`
- ヘッドセットショート: `C:\Users\chi\Downloads\blog-videos\home-office-headset-short.mp4`
- ブルーライトカット通常: `C:\Users\chi\Downloads\blog-videos\home-office-blue-light-longform.mp4`
- ブルーライトカットショート: `C:\Users\chi\Downloads\blog-videos\home-office-blue-light-short.mp4`
- 作業習慣通常: `C:\Users\chi\Downloads\blog-videos\home-office-productivity-longform.mp4`
- 作業習慣ショート: `C:\Users\chi\Downloads\blog-videos\home-office-productivity-short.mp4`

- 周辺機器整理通常: `C:\Users\chi\Downloads\blog-videos\home-office-peripherals-longform.mp4`
- 周辺機器整理ショート: `C:\Users\chi\Downloads\blog-videos\home-office-peripherals-short.mp4`
- 姿勢調整通常: `C:\Users\chi\Downloads\blog-videos\home-office-posture-longform.mp4`
- 姿勢調整ショート: `C:\Users\chi\Downloads\blog-videos\home-office-posture-short.mp4`
- 会議の進め方通常: `C:\Users\chi\Downloads\blog-videos\home-office-communication-longform.mp4`
- 会議の進め方ショート: `C:\Users\chi\Downloads\blog-videos\home-office-communication-short.mp4`

- 時間管理通常: `C:\Users\chi\Downloads\blog-videos\home-office-scheduling-longform.mp4`
- 時間管理ショート: `C:\Users\chi\Downloads\blog-videos\home-office-scheduling-short.mp4`
- コミュニケーションツール通常: `C:\Users\chi\Downloads\blog-videos\home-office-communication-tools-longform.mp4`
- コミュニケーションツールショート: `C:\Users\chi\Downloads\blog-videos\home-office-communication-tools-short.mp4`

- ワークステーション見直し通常: `C:\Users\chi\Downloads\blog-videos\home-office-workstation-assessment-longform.mp4`
- ワークステーション見直しショート: `C:\Users\chi\Downloads\blog-videos\home-office-workstation-assessment-short.mp4`
- エルゴノミクスアクセサリー通常: `C:\Users\chi\Downloads\blog-videos\home-office-ergonomics-accessories-longform.mp4`
- エルゴノミクスアクセサリーショート: `C:\Users\chi\Downloads\blog-videos\home-office-ergonomics-accessories-short.mp4`

有料プロモーション申告: 申告対象の28本すべて実施済み（2026-12-15、LoopSiteブラウザ操作・リロード後維持を確認）。AIプロンプト基礎・AIチャット安全・AI事実確認の各ペア2本ずつはアフィリエイト・スポンサーなしのため申告なし（Studioで「はい」未選択=デフォルト「いいえ」を確認）。文章校正ペア2本も申告対象だったが、2026-12-16に実施済み（リロード後も「はい」選択の維持を確認）。ファイル共有ペア2本も2026-12-16に申告実施済み（リロード後も「はい」選択の維持を確認）。オーディオブックペア2本も2026-12-16に申告実施済み。デスクライトペア2本も2026-12-16に申告実施済み。キーボード・モニターライトバー各ペア2本も2026-12-16に申告実施済み。オンライン講座ペア2本も2026-12-16に申告実施済み。ワイヤレスキーボードペア2本も申告実施済み。デスクマットペア2本も2026-12-16に申告実施済み（Studioで「はい」・リロード維持を確認）。オンライン英会話ペア2本も2026-12-16に申告実施済み。椅子ペア2本も2026-12-16に申告実施済み。モニターアームペア2本も2026-12-16に申告実施済み。バックアップペア2本も2026-12-16に申告実施済み。ケーブル整理ペア2本も2026-12-16に申告実施済み。インボイスペア2本も2026-12-16に申告実施済み。2026-12-16のStudio手動投入26本（行35ショート〜行48通常版）もすべて有料プロモーション申告「はい」を実施済み（リロード維持確認済み）。行49（AI出典確認ペア）はアフィリエイト・スポンサーなしのため申告なし。行48ショートは2026-12-17に公開・申告実施済み（Studio編集画面で「はい」・保存確認）。行50ショートも2026-12-17にStudio手動投入時に申告「はい」実施済み。行50通常版も2026-12-17にAPI投入・サムネイル設定後にStudioで申告「はい」・リロード確認済み。行51〜63（通常版・ショート）は未公開のため、公開時に申告「はい」が必要。

アップロード経路の確認（2026-12-17 05:43）: 1日アップロード数上限はリセット済み。API（#48コンバーターショートを公開・`ZXM2RaqkZPk`）とStudio手動（#50デスクチェアショートを公開・`KsvCtAWgJdU`、申告込み）の両経路が成功することを確認。APIは17:00 JSTのクォータ窓とは別に、上限リセット後であれば朝でも投入可能。

## 2. ブログ記事以外でチャンネルに公開されている動画（台帳対象外）

2026-12-15時点でチャンネル「AIマネー史」に公開されている非記事ベース動画（重複チェック対象外）:

- 【AIマネー史 Vol.1】人類最初の通貨、貝殻から金貨へ `ZTmihOZKucA`
- 【AIマネー史 Vol.2】紙が金を超えた日〜紙幣の誕生と金本位制の崩壊〜 `Hz4whKnA5A0`
- 【AIマネー史 Vol.3】信用が通貨を生む日〜銀行と部分準備制度〜 `I52t7akDjrg`
- 【AIマネー史 Vol.4】数字が通貨を飲み込む日〜デジタル決済と暗号通貨〜 `xsNC4zSojYg`
- 【AIマネー史 Vol.5】AIが通貨を再発明する日〜アルゴリズム取引・AI金融・通貨の未来〜 `-WYQGci9X14`
- オリジナル曲『雨のあと、咲く花』 `zQuyYTmTPao`

## 3. 次回制作の候補（すべて未制作）

カテゴリ担当キャラの割り当て（WORKFLOW §5.5c）とあわせて選ぶこと。

| 記事 | カテゴリ | 担当キャラ |
|---|---|---|
| （次作候補は未使用記事から選定中。オンライン英会話は制作済み） | — | — |

公開ペース（2026-12-15合意）: 制作はまとめて行い、公開は通常1日1本＋ショート2〜3本に間引く。

## 4. 制作開始時のチェック手順

1. この台帳の §1 に対象記事がないか確認する（公開済み・制作済みなら原則として選ばない）
2. チャンネルのアップロード一覧（API）にも同名タイトルの動画がないか確認する
3. 制作したら §1 に1行追加し、ローカル原本を永続側にコピーしてパスを記録する
4. 公開したら動画ID/URLと有料プロモーション申告の状態を記録する
5. 台帳更新のたびに `youtube-workflow/PRODUCTION_LOG.md` へ反映してリポジトリにプッシュする

| 84 | 貯蓄と借入 `2026-12-17-savings-debt-household-data.md` | market | 公開済み https://youtu.be/UN-o4_oePRg （11シーン・2分39秒・1920×1080、2026-12-19） | 公開済み https://youtu.be/heZa_xkapyQ （縦型1080×1920・1分23秒、2026-12-19） | ナレーター: `edge-nanami`（salt=2）。BGM: ロング `bgm-pop2`／ショート `bgm-pop2`。データ: 貯蓄あり82.1%・平均1,414.8万円／借入あり23.5%・平均362.5万円／子どもいる世帯借入54.3%。サムネはL2大数字型。公開済み（2026-12-19・API一括20本のうち） |
| 84b | 同上（ショート・同一ロング音声の再利用） | market | — | 制作済み・未公開（縦型1080×1920・1分23秒・6シーン） | salt=0。サムネ: L2 `thumbs\savings-debt-short.png`。QR: `qr\savings-debt.png` |
| 85 | 有効求人倍率の地域差 `2026-12-17-job-vacancy-region-data.md` | market | 公開済み https://youtu.be/gGBZh6HNfj8 （11シーン・1分59秒・1920×1080、2026-12-19） | 公開済み https://youtu.be/AN5cWGpTHeM （縦型1080×1920・1分02秒、2026-12-19） | ナレーター: `edge-keita-brisk`（salt=1）。BGM: ロング `bgm-bright`／ショート `bgm-sunny`。データ: 全国1.19倍・正社員1.01倍・新規2.09倍／山梨1.76倍・大阪0.96倍／東京1.71倍・神奈川0.84倍。サムネはL3スプリット型。公開済み（2026-12-19・API一括20本のうち） |
| 85b | 同上（ショート・同一ロング音声の再利用） | market | — | 制作済み・未公開（縦型1080×1920・1分02秒・6シーン） | salt=0。サムネ: L3 `thumbs\job-vacancy-region-short.png`。QR: `qr\job-vacancy-region.png` |
| 86 | 産業別の新規求人 `2026-12-17-industry-vacancy-data.md` | market | 公開済み https://youtu.be/tlajcCickM4 （11シーン・2分36秒・1920×1080、2026-12-20） | 公開済み https://youtu.be/sHuxkc3ULqg （縦型1080×1920・1分20秒、2026-12-20） | ナレーター: `edge-nanami-calm`（salt=0）。BGM: ロング `bgm-pop1`／ショート `bgm-playful`。データ: 情報通信+5.5%突出／製造+0.7%・サービス+0.8%／生活関連・教育は減少。サムネはL4写真＋大数字型。公開済み（2026-12-20・API一括20本のうち） |
| 86b | 同上（ショート・同一ロング音声の再利用） | market | — | 公開済み https://youtu.be/sHuxkc3ULqg （縦型1080×1920・1分20秒・6シーン、2026-12-20） | salt=1。サムネ: L4 `thumbs\industry-vacancy-short.png`。QR: `qr\industry-vacancy.png` |
| 87 | デジタルコストの物価 `2026-12-17-cpi-digital-cost-data.md` | market | 公開済み https://youtu.be/drsrQgHxJFc （11シーン・2分19秒・1920×1080、2026-12-20） | 公開済み https://youtu.be/n8_iRySWWcY （縦型1080×1920・1分11秒・BGM mellow、2026-12-20） | ナレーター: `edge-nanami`（salt=0）。BGM: ロング `bgm-pop2`／ショート `bgm-mellow`（上書き）。データ: 総合+2.3%／通信+3.2%／携帯電話機+17.2%／宿泊料+6.7%／授業料-5.4%。サムネはL1写真パネル型。公開済み（2026-12-20・API一括20本のうち） |
| 87b | 同上（ショート・同一ロング音声の再利用） | market | — | 公開済み https://youtu.be/n8_iRySWWcY （縦型1080×1920・1分11秒・6シーン、2026-12-20） | salt=3。サムネ: L1 `thumbs\cpi-digital-short.png`。QR: `qr\cpi-digital.png` |
| 88 | 企業規模別賃金 `2026-12-17-firm-size-wage-data.md` | market | 公開済み https://youtu.be/hKPTso86NfI （11シーン・2分21秒・1920×1080・bar_chart使用、2026-12-20） | 公開済み https://youtu.be/mCftZ_Axk30 （縦型1080×1920・1分12秒、2026-12-20） | ナレーター: `edge-keita`（salt=5）。BGM: ロング `bgm-pop2`／ショート `bgm-sunny`。データ: 大企業385.1千円・中326.2・小305.6／規模間格差79.4%／勤続14.1年vs11.5年／55-59歳は大465.9・小335.1。サムネはL2大数字型。公開済み（2026-12-20・API一括20本のうち） |
| 88b | 同上（ショート・同一ロング音声の再利用） | market | — | 公開済み https://youtu.be/mCftZ_Axk30 （縦型1080×1920・1分12秒・6シーン、2026-12-20） | salt=0。サムネ: L2 `thumbs\firm-size-wage-short.png`。QR: `qr\firm-size-wage.png` |
| 89 | 相対的貧困率 `2026-12-17-poverty-rate-data.md` | market | 公開済み https://youtu.be/_4jM7IhOQ7o （11シーン・2分02秒・1920×1080、2026-12-20） | 公開済み https://youtu.be/auaMaHAy6J8 （縦型1080×1920・1分05秒・BGM mellow、2026-12-20） | ナレーター: `edge-keita-brisk`（salt=0）。BGM: ロング `bgm-playful`／ショート `bgm-mellow`（上書き）。データ: 貧困率15.0%（前回15.4%）／貧困線138万円／子ども11.0%／ひとり親44.7% vs 二人以上6.7%。サムネはL3スプリット型。公開済み（2026-12-20・API一括20本のうち） |
| 89b | 同上（ショート・同一ロング音声の再利用） | market | — | 公開済み https://youtu.be/auaMaHAy6J8 （縦型1080×1920・1分05秒・6シーン、2026-12-20） | salt=2。サムネ: L3 `thumbs\poverty-rate-short.png`。QR: `qr\poverty-rate.png` |
| 90 | 完全失業率の10年 `2026-12-17-unemployment-long-term-data.md` | market | 公開済み https://youtu.be/UqCDx3aMvr4 （11シーン・2分05秒・1920×1080・bar_chart使用、2026-12-20） | 公開済み https://youtu.be/cVE2nn26iEY （縦型1080×1920・1分08秒、2026-12-20） | ナレーター: `edge-keita-brisk`（salt=5）。BGM: ロング `bgm-playful`／ショート `bgm-pop1`。データ: 2015=3.7%→2025=2.7%／2020=2.9%一時上昇／2026年月次2.5-2.8%。サムネはL4写真＋大数字型。公開済み（2026-12-20・API一括20本のうち） |
| 90b | 同上（ショート・同一ロング音声の再利用） | market | — | 公開済み https://youtu.be/cVE2nn26iEY （縦型1080×1920・1分08秒・6シーン、2026-12-20） | salt=0。サムネ: L4 `thumbs\unemployment-long-term-short.png`。QR: `qr\unemployment-long-term.png` |
| 91 | 年間休日 `2026-12-17-annual-holidays-data.md` | market | 公開済み https://youtu.be/KmkICYdLVLI （11シーン・2分36秒・1920×1080、2026-12-20） | 公開済み https://youtu.be/UPiQDt1u89k （縦型1080×1920・1分21秒・BGM calm、2026-12-20） | ナレーター: `edge-nanami-calm`（salt=3）。BGM: ロング `bgm-pop1`／ショート `bgm-calm`（上書き）。データ: 企業平均112.4日・労働者1人116.6日（ともに過去最多）／週2.2日相当／有給取得率66.9%。サムネはL1写真パネル型。公開済み（2026-12-20・API一括20本のうち） |
| 91b | 同上（ショート・同一ロング音声の再利用） | market | — | 公開済み https://youtu.be/UPiQDt1u89k （縦型1080×1920・1分21秒・6シーン、2026-12-20） | salt=0。サムネ: L1 `thumbs\annual-holidays-short.png`。QR: `qr\annual-holidays.png` |
| 92 | 男女間賃金格差 `2026-12-17-gender-wage-gap-data.md` | market | 公開済み https://youtu.be/xOlw30DdtzY （11シーン・2分16秒・1920×1080・bar_chart使用、2026-12-20） | 公開済み https://youtu.be/NkgKIosFYZk （縦型1080×1920・1分08秒、2026-12-20） | ナレーター: `edge-keita`（salt=4）。BGM: ロング `bgm-bright`／ショート `bgm-bright`。データ: 男女計340.6千円／男373.4・女285.9／格差76.6（過去最大）／女性+3.9%＞男性+2.8%。サムネはL2大数字型。公開済み（2026-12-20・API一括20本のうち） |
| 92b | 同上（ショート・同一ロング音声の再利用） | market | — | 公開済み https://youtu.be/NkgKIosFYZk （縦型1080×1920・1分08秒・6シーン、2026-12-20） | salt=2。サムネ: L2 `thumbs\gender-wage-gap-short.png`。QR: `qr\gender-wage-gap.png` |
| 93 | 高齢者世帯 `2026-12-17-elderly-household-data.md` | market | 公開済み https://youtu.be/YvrVNaCRTpw （11シーン・2分53秒・1920×1080・bar_chart使用、2026-12-20） | 公開済み https://youtu.be/hdkoX86V8Z0 （縦型1080×1920・1分37秒・BGM calm、2026-12-20） | ナレーター: `edge-nanami-calm`（salt=2）。BGM: ロング `bgm-playful`／ショート `bgm-calm`（上書き）。データ: 高齢者世帯1,754.6万・31.9%／単独53.2%・女62.4%／所得336.1万 vs 700.7万／年金61.3%。サムネはL3スプリット型。公開済み（2026-12-20・API一括20本のうち） |
| 93b | 同上（ショート・同一ロング音声の再利用） | market | — | 公開済み https://youtu.be/hdkoX86V8Z0 （縦型1080×1920・1分37秒・6シーン、2026-12-20） | salt=5。サムネ: L3 `thumbs\elderly-household-short.png`。QR: `qr\elderly-household.png` |
| 94 | 健康の実態 `2026-12-17-health-awareness-data.md` | market | 公開済み https://youtu.be/fVrqX-FXWUQ （11シーン・2分09秒・1920×1080、2026-12-20） | 公開済み https://youtu.be/J4HsiGQmxd0 （縦型1080×1920・1分08秒、2026-12-20） | ナレーター: `edge-keita`（salt=0）。BGM: ロング `bgm-pop2`／ショート `bgm-pop1`。データ: 有訴者率255.7（前回276.5から減）／腰痛男111.9・女100.8が首位／K6の15点以上2.9%・30代6.0%。サムネはL4写真＋大数字型。バッチ7でmarket未動画ペアは0本に（market 31記事中31記事が動画対応、ロング31本＋ショート34本）。公開済み（2026-12-20・API一括20本のうち） |
| 94b | 同上（ショート・同一ロング音声の再利用） | market | — | 公開済み https://youtu.be/J4HsiGQmxd0 （縦型1080×1920・1分08秒・6シーン、2026-12-20） | salt=1。サムネ: L4 `thumbs\health-awareness-short.png`。QR: `qr\health-awareness.png`。**バッチ7で市場カテゴリ31記事すべての動画ペアが完成**（ロング31本＋ショート34本、計65本） |

| 95 | 集中アプリ `2026-12-16-focus-apps-checklist.md` | apps | 公開済み https://youtu.be/MItaAx0uFBU （11シーン・2分22秒・1920×1080） | 公開済み https://youtu.be/e0gb0cRkQDU （縦型1080×1920・1分18秒） | ナレーター: `edge-nanami-calm`（salt=2）。BGM: ロング `bgm-pop1`／ショート `bgm-playful`（上書き）。**案A・確認事項型**（あるある→確認5項目→記事誘導。サービスの紹介はしない）。サムネはL2大数字型（アンバー）。2026-12-18にAPI投入で公開（ショートはTikTok・Instagramにも投稿済み）。有料プロモーション申告不要（アフィリエイトなし） |
| 95b | 同上（ショート・同一ロング音声の再利用） | apps | — | 公開済み https://youtu.be/e0gb0cRkQDU （縦型1080×1920・1分18秒・6シーン） | salt=2。サムネ: L2 `thumbs\focus-apps-short.png`。QR: `qr\focus-apps.png` |
| 96 | 無料クラウドストレージ `2026-12-16-free-cloud-storage-checklist.md` | apps | 公開済み https://youtu.be/Krq6SouwFk4 （11シーン・2分25秒・1920×1080） | 公開済み https://youtu.be/-TI7qjhGLeM （縦型1080×1920・1分17秒） | ナレーター: `edge-nanami-calm`（salt=1）。BGM: ロング `bgm-sunny`／ショート `bgm-bright`。確認5項目（容量・共有範囲・プライバシー・二重化・移行）。サムネはL3スプリット型。2026-12-18にAPI投入で公開（ショートはTikTok・Instagramにも投稿済み）。有料プロモーション申告不要（アフィリエイトなし） |
| 96b | 同上（ショート・同一ロング音声の再利用） | apps | — | 公開済み https://youtu.be/-TI7qjhGLeM （縦型1080×1920・1分17秒・6シーン） | salt=0。サムネ: L3 `thumbs\free-cloud-storage-short.png`。QR: `qr\free-cloud-storage.png` |
| 97 | 自宅サーバーとJellyfin `2026-12-16-jellyfin-home-server-checklist.md` | apps | 公開済み https://youtu.be/HZ3jEf-uL9k （11シーン・2分02秒・1920×1080） | 公開済み https://youtu.be/CLQLenid1F0 （縦型1080×1920・1分05秒） | ナレーター: `edge-keita`（salt=2）。BGM: ロング `bgm-bright`／ショート `bgm-pop2`（上書き）。確認6項目（容量・バックアップ・公開範囲・デバイス・電気・更新）。サムネはL4写真＋大数字型。2026-12-18にAPI投入で公開（ショートはTikTok・Instagramにも投稿済み）。有料プロモーション申告不要（アフィリエイトなし） |
| 97b | 同上（ショート・同一ロング音声の再利用） | apps | — | 公開済み https://youtu.be/CLQLenid1F0 （縦型1080×1920・1分05秒・6シーン） | salt=2。サムネ: L4 `thumbs\jellyfin-home-server-short.png`。QR: `qr\jellyfin-home-server.png` |
| 98 | 会議の文字起こし `2026-12-16-meeting-transcription-apps-checklist.md` | apps | 公開済み https://youtu.be/T_hlHziN-xk （11シーン・2分21秒・1920×1080） | 公開済み https://youtu.be/84WdDbvi4v4 （縦型1080×1920・1分20秒） | ナレーター: `edge-nanami-calm`（salt=1）。BGM: ロング `bgm-pop1`／ショート `bgm-sunny`。確認6項目（方法・精度・要約・共有範囲・保存期間・料金）。ボット参加は事前同意を明記。サムネはL1写真パネル型。2026-12-18にAPI投入で公開（ショートはTikTok・Instagramにも投稿済み）。有料プロモーション申告不要（アフィリエイトなし） |
| 98b | 同上（ショート・同一ロング音声の再利用） | apps | — | 公開済み https://youtu.be/84WdDbvi4v4 （縦型1080×1920・1分20秒・6シーン） | salt=0。サムネ: L1 `thumbs\meeting-transcription-short.png`。QR: `qr\meeting-transcription.png` |
| 99 | 画面録画 `2026-12-16-screen-recording-free-tools-checklist.md` | apps | 公開済み https://youtu.be/DrK_VkWK86g （11シーン・2分21秒・1920×1080） | 公開済み https://youtu.be/aLfZ4npS_to （縦型1080×1920・1分16秒） | ナレーター: `edge-nanami-calm`（salt=0）。BGM: ロング `bgm-pop2`／ショート `bgm-pop1`。確認5項目（範囲・音声・画質形式・保存先・編集の要否）。OS標準機能から始める提案を追加。サムネはL2大数字型。2026-12-18にAPI投入で公開（ショートはTikTok・Instagramにも投稿済み）。有料プロモーション申告不要（アフィリエイトなし） |
| 99b | 同上（ショート・同一ロング音声の再利用） | apps | — | 公開済み https://youtu.be/aLfZ4npS_to （縦型1080×1920・1分16秒・6シーン） | salt=1。サムネ: L2 `thumbs\screen-recording-short.png`。QR: `qr\screen-recording.png` |
| 100 | タスク管理 `2026-12-16-task-management-app-checklist.md` | apps | 公開済み https://youtu.be/RjactMhStY8 （11シーン・2分12秒・1920×1080） | 公開済み https://youtu.be/W7U_27DyPMc （縦型1080×1920・1分08秒・BGM calm） | ナレーター: `edge-nanami`（salt=0）。BGM: ロング `bgm-pop1`／ショート `bgm-calm`（上書き）。確認6項目（入力・通知繰り返し・同期・持ち出し・料金連携・仕様）。サムネはL3スプリット型。2026-12-18にAPI投入で公開（ショートはTikTok・Instagramにも投稿済み）。有料プロモーション申告不要（アフィリエイトなし） |
| 100b | 同上（ショート・同一ロング音声の再利用） | apps | — | 公開済み https://youtu.be/W7U_27DyPMc （縦型1080×1920・1分08秒・6シーン） | salt=2。サムネ: L3 `thumbs\task-management-short.png`。QR: `qr\task-management.png` |
| 101 | 動画デザイン `2026-12-16-video-design-free-apps-checklist.md` | apps | 公開済み https://youtu.be/QAGxPJvrz8I （11シーン・2分24秒・1920×1080） | 公開済み https://youtu.be/LyWnLgPRmOE （縦型1080×1920・1分16秒） | ナレーター: `edge-nanami-calm`（salt=0）。BGM: ロング `bgm-sunny`／ショート `bgm-playful`。確認6項目（作り方・字幕・書き出し・素材規約・保存学習・仕様）。商用利用の確認を明記。サムネはL4写真＋大数字型。2026-12-18にAPI投入で公開（ショートはTikTok・Instagramにも投稿済み）。有料プロモーション申告不要（アフィリエイトなし） |
| 101b | 同上（ショート・同一ロング音声の再利用） | apps | — | 公開済み https://youtu.be/LyWnLgPRmOE （縦型1080×1920・1分16秒・6シーン） | salt=2。サムネ: L4 `thumbs\video-design-short.png`。QR: `qr\video-design.png` |
| 102 | パスワード管理 `2026-12-17-password-manager-free-checklist.md` | apps | 公開済み https://youtu.be/6RcH6LyC0IM （11シーン・2分10秒・1920×1080） | 公開済み https://youtu.be/4SqSQl7ZG5k （縦型1080×1920・1分10秒） | ナレーター: `edge-nanami`（salt=2）。BGM: ロング `bgm-pop1`／ショート `bgm-playful`。確認6項目（端末数・復旧手段・2段階認証・移行・同期方式・仕様）。あるある「使い回し」で開始。サムネはL1写真パネル型。2026-12-18にAPI投入で公開（ショートはTikTok・Instagramにも投稿済み）。有料プロモーション申告不要（アフィリエイトなし） |
| 102b | 同上（ショート・同一ロング音声の再利用） | apps | — | 公開済み https://youtu.be/4SqSQl7ZG5k （縦型1080×1920・1分10秒・6シーン） | salt=0。サムネ: L1 `thumbs\password-manager-short.png`。QR: `qr\password-manager.png` |
| 103 | 経費・家計の記録 `2026-12-17-expense-record-app-checklist.md` | apps | 公開済み https://youtu.be/SPo4ARvBRk0 （11シーン・2分01秒・1920×1080） | 公開済み https://youtu.be/S2k8Cf-lfH4 （縦型1080×1920・1分05秒） | ナレーター: `edge-keita`（salt=0）。BGM: ロング `bgm-pop1`／ショート `bgm-bright`。確認6項目（読み取り・分離・CSV・連携・上限・仕様）。あるある「レシートがたまる」で開始。サムネはL2大数字型。2026-12-18にAPI投入で公開（ショートはTikTok・Instagramにも投稿済み）。有料プロモーション申告不要（アフィリエイトなし） |
| 103b | 同上（ショート・同一ロング音声の再利用） | apps | — | 公開済み https://youtu.be/S2k8Cf-lfH4 （縦型1080×1920・1分05秒・6シーン） | salt=0。サムネ: L2 `thumbs\expense-record-short.png`。QR: `qr\expense-record.png` |
| 104 | タイムトラッカー `2026-12-17-time-tracker-app-checklist.md` | apps | 公開済み https://youtu.be/exB_QC6L0ro （11シーン・2分15秒・1920×1080） | 公開済み https://youtu.be/rTcvr7fhoIw （縦型1080×1920・1分13秒） | ナレーター: `edge-nanami`（salt=1）。BGM: ロング `bgm-pop2`／ショート `bgm-sunny`。確認6項目（開始方法・粒度・保持期間・同期・振り返り・仕様）。あるある「見積もりが外れる」で開始。サムネはL3スプリット型。2026-12-18にAPI投入で公開（ショートはTikTok・Instagramにも投稿済み）。有料プロモーション申告不要（アフィリエイトなし） |
| 104b | 同上（ショート・同一ロング音声の再利用） | apps | — | 公開済み https://youtu.be/rTcvr7fhoIw （縦型1080×1920・1分13秒・6シーン） | salt=3。サムネ: L3 `thumbs\time-tracker-short.png`。QR: `qr\time-tracker.png` |
| 105 | OCR・文書スキャン `2026-12-17-ocr-scan-app-checklist.md` | apps | 公開済み https://youtu.be/XWLQRWayhpA （11シーン・2分13秒・1920×1080） | 公開済み https://youtu.be/kxJflxlRbw8 （縦型1080×1920・1分10秒・BGM bright） | ナレーター: `edge-nanami`（salt=0）。BGM: ロング `bgm-pop1`／ショート `bgm-bright`（上書き）。確認6項目（精度・束ね方・形式・連携・無料の制限・仕様）。あるある「紙が机に積み上がる」で開始。サムネはL4写真＋大数字型。2026-12-18にAPI投入で公開（ショートはTikTok・Instagramにも投稿済み）。有料プロモーション申告不要（アフィリエイトなし） |
| 105b | 同上（ショート・同一ロング音声の再利用） | apps | — | 公開済み https://youtu.be/kxJflxlRbw8 （縦型1080×1920・1分10秒・6シーン） | salt=2。サムネ: L4 `thumbs\ocr-scan-short.png`。QR: `qr\ocr-scan.png` |
| 106 | 大容量ファイル送信 `2026-12-17-large-file-transfer-checklist.md` | apps | 公開済み https://youtu.be/7RgCLlvPtuA （11シーン・1分50秒・1920×1080） | 公開済み https://youtu.be/pAxXSurH6fg （縦型1080×1920・1分00秒） | ナレーター: `edge-keita-brisk`（salt=2）。BGM: ロング `bgm-pop1`／ショート `bgm-pop1`。確認6項目（容量・期限・暗号化・受け取り手間・分離・仕様）。パスワードはURLと別経路を明記。サムネはL1写真パネル型。2026-12-18にAPI投入で公開（ショートはTikTok・Instagramにも投稿済み）。有料プロモーション申告不要（アフィリエイトなし） |
| 106b | 同上（ショート・同一ロング音声の再利用） | apps | — | 公開済み https://youtu.be/pAxXSurH6fg （縦型1080×1920・1分00秒・6シーン） | salt=0。サムネ: L1 `thumbs\large-file-transfer-short.png`。QR: `qr\large-file-transfer.png` |
| 107 | 定型作業の自動化 `2026-12-17-work-automation-tools-checklist.md` | apps | 公開済み https://youtu.be/Xakt_oJoBVg （11シーン・2分08秒・1920×1080） | 公開済み https://youtu.be/oCwWyOSqdfE （縦型1080×1920・1分06秒・BGM mellow） | ナレーター: `edge-nanami`（salt=2）。BGM: ロング `bgm-pop1`／ショート `bgm-mellow`（上書き）。確認6項目（実行回数・連携・遅延・エラー通知・編集・仕様）。エラー通知は最初に入れるを明記。サムネはL2大数字型。2026-12-18にAPI投入で公開（ショートはTikTok・Instagramにも投稿済み）。有料プロモーション申告不要（アフィリエイトなし） |
| 107b | 同上（ショート・同一ロング音声の再利用） | apps | — | 公開済み https://youtu.be/oCwWyOSqdfE （縦型1080×1920・1分06秒・6シーン） | salt=0。サムネ: L2 `thumbs\work-automation-short.png`。QR: `qr\work-automation.png` |
| 108 | 日程調整・予約 `2026-12-17-calendar-booking-app-checklist.md` | apps | 公開済み https://youtu.be/LchL72j1CsY （11シーン・2分00秒・1920×1080） | 公開済み https://youtu.be/uT3QBKJepBc （縦型1080×1920・1分04秒・BGM mellow） | ナレーター: `edge-keita`（salt=1）。BGM: ロング `bgm-pop1`／ショート `bgm-mellow`（上書き）。確認6項目（連携・公開設定・枠の種類・変更の扱い・ゲストの手間・仕様）。あるある「調整の往復」で開始。**バッチ8でapps 14記事すべての動画ペアが完成**（ロング14本＋ショート14本）。2026-12-18にAPI投入で公開（ショートはTikTok・Instagramにも投稿済み）。有料プロモーション申告不要（アフィリエイトなし） |
| 108b | 同上（ショート・同一ロング音声の再利用） | apps | — | 公開済み https://youtu.be/uT3QBKJepBc （縦型1080×1920・1分04秒・6シーン） | salt=2。サムネ: L3 `thumbs\calendar-booking-short.png`。QR: `qr\calendar-booking.png`。appsカテゴリの動画未作成は0本 |
| 109 | スマホで始められる副業の種類と選び方 `2026-12-17-smartphone-side-job-types-checklist.md` | business | なし（ショートのみ・ユーザー指示） | 公開済み https://youtu.be/pvrFvhze1lE （縦型1080×1920・1分21秒・7シーン、2026-12-17） | salt=1。BGM playful。あるある「登録だけですすめる」→1か月ごとに時給換算。4方向（音声・文字・評価入力・制作発信）の現実。サムネ: L1 `thumbs\smartphone-side-jobs-short.png`。QR: `qr\smartphone-side-job-types.png` |
| 110 | 在宅音声オペレーターの始め方 `2026-12-17-voice-operator-work-checklist.md` | business | なし（ショートのみ・ユーザー指示） | 公開済み https://youtu.be/o3R_r5hq_HY （縦型1080×1920・1分06秒・7シーン、2026-12-17） | salt=0。BGM pop2。あるある「環境基準を確認しない」。確認3項目（勤務形態・環境・シフト）→2週間で実働と負荷を確認。サムネ: L2 `thumbs\voice-operator-short.png`。QR: `qr\voice-operator-work.png` |
| 111 | クラウドソーシングの初めの一歩 `2026-12-17-crowdsourcing-first-step-checklist.md` | business | なし（ショートのみ・ユーザー指示） | 公開済み https://youtu.be/iEZwjUBdZSA （縦型1080×1920・1分23秒・7シーン、2026-12-17） | salt=0。BGM bright。あるある「いきなり高単価に応募」。最初は小さくて早い案件→応募前確認→次の段階へ。サムネ: L3 `thumbs\crowdsourcing-short.png`。QR: `qr\crowdsourcing-first-step.png` |
| 112 | アンケート・モニター系アプリの実態 `2026-12-17-survey-monitoring-app-checklist.md` | business | なし（ショートのみ・ユーザー指示） | 公開済み https://youtu.be/Sj8HgXYqPW4 （縦型1080×1920・1分16秒・7シーン、2026-12-17） | salt=0。BGM pop1。あるある「稼げるの誤期待」。現実の水準（1件数円〜数十円・月数百円〜数千円）・換金の距離・位置づけはお小遣い。サムネ: L4 `thumbs\survey-monitoring-short.png`。QR: `qr\survey-monitoring-app.png` |
| 113 | スマホで作るポートフォリオ `2026-12-17-smartphone-portfolio-checklist.md` | business | なし（ショートのみ・ユーザー指示） | 公開済み https://youtu.be/drLdX-0GoWs （縦型1080×1920・1分15秒・7シーン、2026-12-17） | salt=2。BGM mellow（上書き）。あるある「毎回やり取りで説明」。見せ方3形態（SNS・簡易ページ・スクショ集）→公開できない実績は条件提示で代用→3か月ごとに入れ替え。サムネ: L1 `thumbs\smartphone-portfolio-short.png`。QR: `qr\smartphone-portfolio.png` |
| 114 | スマホ副業の税務入門 `2026-12-17-smartphone-side-job-tax-checklist.md` | business | なし（ショートのみ・ユーザー指示） | 公開済み https://youtu.be/t-GB3tkGRpY （縦型1080×1920・1分17秒・7シーン、2026-12-17） | salt=0。BGM calm（上書き）。あるある「記録しない」。20万円ルール→住民税は必要な場合あり→月単位の記録とe-Tax（スマホ対応）。サムネ: L2 `thumbs\smartphone-tax-short.png`。QR: `qr\smartphone-side-job-tax.png` |
| 115 | スマホ中心のインターネット利用データ `2026-12-17-smartphone-internet-usage-data.md` | market | なし（ショートのみ・ユーザー指示） | 公開済み https://youtu.be/lZ2Ct3mJgNs （縦型1080×1920・1分11秒・7シーン、2026-12-17） | salt=0。BGM sunny。総務省通信利用動向調査: 個人85.7%・世帯90.8%・企業100%、外出先52.5%＞職場45.5%。個人の通信で仕事が完結する前提が統計で確立。サムネ: L3 `thumbs\smartphone-internet-short.png`。QR: `qr\smartphone-internet-usage.png` |
| 116 | 単独世帯は総世帯の35.4%のデータ `2026-12-17-single-household-data.md` | market | なし（ショートのみ・ユーザー指示） | 公開済み https://youtu.be/k9rCFoZS__g （縦型1080×1920・1分19秒・7シーン、2026-12-17） | salt=2。BGM bright。国民生活基礎調査: 単独1,947.7万世帯35.4%で最多・40年で約2.9倍・高齢単独933.5万（53.2%）。一人の収入ほど収入源の複数化と固定費設計が効く。サムネ: L4 `thumbs\single-household-short.png`。QR: `qr\single-household.png` |
| 117 | スマホで学び直しの設計 `2026-12-17-smartphone-learning-checklist.md` | learn | なし（ショートのみ・ユーザー指示） | 公開済み https://youtu.be/Ti7NDJymOS0 （縦型1080×1920・1分02秒・7シーン、2026-12-17） | salt=1。BGM playful（上書き）。あるある「アプリで終わる」。3形態（動画・音声・カード）を時間の種類で使い分け→目標は1つ→週記録・3か月で振り返り。サムネ: L1 `thumbs\smartphone-learning-short.png`。QR: `qr\smartphone-learning.png` |
| 118 | スマホで仕事を回すアプリの組み合わせ `2026-12-17-smartphone-work-setup-apps-checklist.md` | apps | なし（ショートのみ・ユーザー指示） | 公開済み https://youtu.be/Zc-_AUR5_zw （縦型1080×1920・1分06秒・7シーン、2026-12-17） | salt=1。BGM pop1。あるある「アプリが増えすぎる」。最小構成は4役1アプリ（タスク・メモ・ファイル・通信）→PCへの出口→通知はタスクだけ。サムネ: L2 `thumbs\smartphone-work-setup-short.png`。QR: `qr\smartphone-work-setup-apps.png` |
| 119 | スマホ＋外付けキーボードの作業環境 `2026-12-17-smartphone-keyboard-accessory-checklist.md` | device | なし（ショートのみ・ユーザー指示） | 公開済み https://youtu.be/Lyk9wTTTLZU （縦型1080×1920・1分00秒・7シーン、2026-12-17） | salt=3。BGM sunny（上書き）。あるある「サイズで後悔」。固定はUSB・持ち運びはBluetooth→配列・動作確認済み機種・充電を確認→1週間の記録で定番化。サムネ: L3 `thumbs\smartphone-keyboard-short.png`。QR: `qr\smartphone-keyboard-accessory.png` |
| 120 | スマホで仕事の連絡を守る設計 `2026-12-17-smartphone-work-communication-checklist.md` | network | なし（ショートのみ・ユーザー指示） | 公開済み https://youtu.be/tkOcxy9nrok （縦型1080×1920・1分17秒・7シーン、2026-12-17） | salt=0。BGM mellow（上書き）。あるある「通知で集中が切れる」。連絡設計は4層（アカウント分離・通知優先度・返信ルール・記録）→分離はアプリ自体を分ける→返信ルールを先に共有。サムネ: L4 `thumbs\smartphone-communication-short.png`。QR: `qr\smartphone-work-communication.png`。**バッチ9でスマホ12本のショートのみ完成（ロングなし・ユーザー指示）**。サムネはカテゴリ別アクセント（business=赤・market=ローズ・learn=緑・apps=アンバー・device=紫・network=橙）でL1〜L4ローテ。12本とも1080×1920・7シーン・フレーム統計OK（BLANK-ISH 0）。**12本とも公開済み**（2026-12-17・Data API upload→処理完了後に公開。サムネ設定12/12・Shorts認定 `https://www.youtube.com/shorts/<ID>` 200×12 確認済み）。アップロードランナー upload9.py は子プロセス出力の print が cp932 でクラッシュするバグがあり結果JSONは失敗扱いになったが、実態は12本とも成功（yt_recent9.py で channels.list→uploads 一覧からID特定）。修正版は `sys.stdout.reconfigure(utf-8)` と子プロセス PYTHONIOENCODING=utf-8 を追加済み。 |
