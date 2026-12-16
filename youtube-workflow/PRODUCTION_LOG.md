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

有料プロモーション申告: 申告対象の28本すべて実施済み（2026-12-15、LoopSiteブラウザ操作・リロード後維持を確認）。AIプロンプト基礎・AIチャット安全・AI事実確認の各ペア2本ずつはアフィリエイト・スポンサーなしのため申告なし（Studioで「はい」未選択=デフォルト「いいえ」を確認）。文章校正ペア2本も申告対象だったが、2026-12-16に実施済み（リロード後も「はい」選択の維持を確認）。ファイル共有ペア2本も2026-12-16に申告実施済み（リロード後も「はい」選択の維持を確認）。オーディオブックペア2本も2026-12-16に申告実施済み。デスクライトペア2本も2026-12-16に申告実施済み。キーボード・モニターライトバー各ペア2本も2026-12-16に申告実施済み。オンライン講座ペア2本も2026-12-16に申告実施済み。ワイヤレスキーボードペア2本も申告実施済み。デスクマットペア2本も2026-12-16に申告実施済み（Studioで「はい」・リロード維持を確認）。オンライン英会話ペア2本も2026-12-16に申告実施済み。椅子ペア2本も2026-12-16に申告実施済み。モニターアームペア2本も2026-12-16に申告実施済み。バックアップペア2本も2026-12-16に申告実施済み。ケーブル整理ペア2本も2026-12-16に申告実施済み。インボイスペア2本も2026-12-16に申告実施済み。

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
