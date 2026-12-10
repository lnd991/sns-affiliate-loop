# A8広告素材の棚卸し

## 現在の状況（2026-12-10・最終整理）

**記事の追加は一旦停止。現在の公開記事は134本。この状況は `iteration-142` 追加後の確定値。** 本節が現在の正確な状態。以下の日付付き各節は追加・変更時点の履歴であり、旧節内の「現在」「未決定」「未接続」「件数」は当時の記録として読む。

### 実測した掲載状況

- `docs/_posts`: **134本**。カテゴリ9種、現在の主カテゴリは desk / device / network / learn / business。legacy カテゴリの旧記事も保持。
- `affiliate_link` 付き記事: **65本**。すべて `affiliate: true`, `affiliate_advertiser`, in-article `アフィリエイト広告` 開示あり。`affiliate_link` 未付与・`affiliate` 不整合・広告主未記録なし。`affiliate_link` がない記事には、条件付きのスポンサー枠を1枠表示。
- 広告主別の `affiliate_link` 記事数（`affiliate_advertiser` 実測）:
  - BSP Design まるなげHP: **27**
  - PC WRAP: **25**
  - CJ School: **6**
  - とくとくBB光 mini: **5**
  - オフィスコム: **2**
- **1記事1広告枠**。`affiliate_link` 記事は記事CTAのみ、それ以外は `inline-sponsor` + `sponsor-card` のみ。
- 本文で特定商品・サービスを推奨する記述は追加しない。商品・広告は記事の判断と分けて表示する。特定商品・広告主・ASPを追加する場合は、広告主、商品・サービス、個別プログラム、掲載許可、テーマ適合、必要表示、禁止表現、リンク・画像条件、rendered disclosure を先に確認する。

### トップページ

- `docs/index.html`: `paginator.page | modulo: 7`。
- 順序: **dx → fhv → fg2 → el4 → ex → bizair300 → easyfactor300**。
- リンク属性: `rel="sponsored noopener nofollow"`, `target="_blank"`, `data-affiliate="1"`, `(PR)`, `広告` ラベル。カテゴリーはトップから検索ページへ遷移して絞り込む（旧来のページ内フィルタは廃止）。

### 記事内スポンサー（`affiliate_link` がない記事）

| カテゴリ | variant | 広告主 |
| --- | --- | --- |
| desk | fhv | オフィスコム |
| device | dx | PC WRAP |
| network | flets728 | フレッツ光 |
| learn | eqh | CJ School |
| business | easyfactor300 | EasyFactor |
| legacy / その他 | ex | BSP Design まるなげHP |

### `sponsor-unit.html` の利用状況

- 現在配置: **dx, fhv, fg2, el4, ex, bizair300, easyfactor300, flets728, eqh**。記事CTAでも `dx`, `fhv`, `fg2`, `eqh`, `ex`, `el4` など既存A8リンクを利用。記事CTAは `rel="sponsored nofollow noopener"`, `data-affiliate="1"`, `(PR)`, `広告主`, `アフィリエイト広告`, in-article disclosure を確認。
- 未使用 variant: **e80, e6, zitto1, zitto2, bizair728, easyfactor468, flets468, fpo728, fpo320**。未使用は `広告はすべて許可済み` と `テーマ適合 + rendered + 掲載位置 + 条件確認` を分ける。
- `fpo728`, `fpo320`, `e80`, `e6`, `zitto1`, `zitto2` はテーマ適合が低いため非掲載。金融・投資情報は記事内容と結びつける記述を追加しない。
- `bizair728`, `easyfactor468`, `flets468`, `bizair300`, `flets728`, `easyfactor300` のサイズ・掲載可否は、別枠を設ける場合に個別確認。現行の横長バナーは現在の未使用状況を維持。

### 承認・条件チェックの正確な状態

| 確認層 | 完了 | 残件 |
| --- | --- | --- |
| 掲載許可 | **サイト所有者が「広告はすべて許可済み」「全素材の掲載許可済み」を確認**（2026-12-09、追加素材は2026-12-10に提供） | 新しい広告主・商品・プログラムは追加しない |
| 広告主・商品・サービス | `ADS.md` に現在の素材、遷移先、広告主、商品、クリック/画像/計測URL、既存リンク、rendered placement を記録。**2026-12-11にA8管理画面で現在の表示・提携状況・終了日（全て未定）を確認**（下記「A8管理画面での確認結果」参照） | A8側の表示変更は継続監視 |
| 個別プログラム | repo側の `affiliate_link` は `ADS.md` 登録済み。ユーザーの許可記録あり。**2026-12-11にログインして確認: 現在配置中の9プログラムは全て「提携中」。提携条件・成果条件・報酬・必要表示・否認条件・再訪問期間・成果確定目安は下表のとおり確認済み。広告掲載URLは2026-12-11に146件を提出完了** | キャンペーン報酬（PC WRAP 10%は2026-12-31まで、オフィスコム5%は2027-01-31まで）の終了後の再確認 |
| 記事適合・開示 | 現在の広告は category mapping / CTA assignment / `広告`, `(PR)`, `アフィリエイト広告`, `rel`, `data-affiliate`, `target`, rendered checks を確認。新規 `iteration-142` は独立レビューPASS + rendered `EasyFactor (PR)` + hero + source/disclosure確認。各プログラム詳細の「広告とわかる表示をファーストビュー等、一般消費者が閲覧できる位置にわかりやすく表示」との要件に対し、記事はレイアウト側の開示文を冒頭 meta 直後・本文末尾の両方に表示し、カード類は `広告` / `(PR)` ラベルを表示 | A8側の個別プログラム追加条件が判明した場合の再確認 |
| 成果・収益 | `affiliate_click` はクリック。GA4 `affiliate_click` と購入・申込みCV、A8/ネットワーク確定成果、確定収益、報酬・支払い、期間・タイムゾーンを分離。**2026-12-11確認時点: A8の確定レポートに表示データなし（確定成果0件）、振込レポートは「来月振込予定なし」「繰越金額合計0円」。12月の発生レポートは imp 139 / click 22 / 発生件数0 / 発生金額0（確認時刻が日次集計 0:00〜3:30 の時間帯のため、確定値ではない）** | GA4実績との突合、期間が確定した時点での再確認 |

### A8管理画面での確認結果（2026-12-11・ログインして確認）

- 参加中プログラムは18件。現在配置中の9件（dx/fhv/fg2/el4/ex/bizair300/easyfactor300/flets728/eqh）は**全て「提携中」**で、終了日は全て「未定」。未使用variantのプログラム（e80 Rakpo、e6 かにまみれ、zitto1/zitto2 いつでも書店、fpo728/fpo320 旬の厳選10銘柄）も提携中だが、掲載はしない。サイトに配置していない提携として楽天アフィリエイト、DMM FX、お名前.com、A8セルフバック用2件がある。
- 申込中プログラムは5件（SNS大学校、ショート動画屋さんFC、Amazon.co.jp成果反映用、スタアカ by GROVE、しんぷる保育）で、いずれもサイトに掲載していない。終了プログラム0件、解除プログラム0件。
- 共通条件: 再訪問期間は全プログラム90日（BSP Designといつでも書店は「90日[初回のみ]」）。成果確定目安は約30日（フレッツ光のプログラムのみ約90日）。各社名・商標はリスティングNGワードに指定されているが、当サイトではリスティング広告を実施していない。広告表示については各詳細に「広告とわかる表示をファーストビュー等、一般消費者が閲覧できる位置にわかりやすく表示してください」とあり、掲載URLの提出が求められている。

| variant | プログラム（広告主） | 提携日 | 成果報酬 | 主な成果条件 | 主な否認条件 |
| --- | --- | --- | --- | --- | --- |
| dx | PC WRAP（エスエヌシー） | 2026-12-01 | 購入(税抜)10% ※キャンペーン 7%→10%（2026-07-25〜12-31） | WEB注文後30日以内の入金確認 | 未入金・返品・リスティング違反、買取サービス等経由の申込 |
| fhv | オフィスコム | 2026-12-01 | 新規・リピート購入(税抜)5% ※キャンペーン 3%→5%（2026-10-28〜2027-01-31） | WEB注文後30日以内の入金確認 | 虚偽・返品・キャンセル等、LINE経由の購入 |
| fg2 | GMOとくとくBB光アクセス（GMOインターネット） | 2026-12-01 | とくとくBB光 / mini とも転用・事業者変更・新規開通 各6,000円 | 広告主新規、WEB申込後90日以内の開通工事完了等と入会 | 既存利用者、1世帯2回以上の申込、景品表示法のステマ規制への未対応の場合 |
| el4 | 動画教材エディター養成コース（和文化推進協会） | 2026-12-01 | 新規講座受講開始 50,000円 | 広告主新規、申込後30日以内の受講開始の確認 | 重複申込、Zoom面談予約経由、30%以上の割引契約 |
| ex | 丸投げホームページ（サピクト / BSP Design） | 2026-12-02 | 新規契約 15,000円 | 広告主新規、申込後30日以内の契約完了（制作費の入金完了） | キャンセル・不正・申込不備、運営会社のお問い合わせフォームからの申込、LINE経由 |
| bizair300 | BizAir（Linklet） | 2026-12-10 | 新規契約 15,000円 | 広告主新規、30日以内の端末受取、対象エリア内 | 個人からの申込、1企業2回以上の申込、解約後の再開通 |
| easyfactor300 | Easy factor（No.1） | 2026-12-10 | 新規見積もり申込 20,000円 | 広告主新規、40日以内の本人確認、法人のみ・買取可能な売掛金を保有 | 売掛先が個人の場合、売掛債権がない場合、同企業からの2回目以降 |
| flets728 | ひかり回線窓口（ビジョン） | 2026-12-10 | 新規開通 20,000円 | WEB申込後90日以内の開通＋工事完了、個人・法人とも対象 | 転用での申込、同一住所・同一人物での過去の申込 |
| eqh | クリエイターズジャパン（ハズム / CJ School） | 2026-12-01 | 新規受講申込 23,000円 | 広告主新規、申込後30日以内の入金確認 | 不正・いたずら・返品・未入金・重複申込 |

- 支払条件（アカウント共通、振込レポートの記載）: 成果報酬の振込は月末締め翌々月15日（金融機関の休日の場合は翌営業日）。2026-12-11時点の振込予定はなし、繰越金額合計0円、振込履歴なし。
- 広告掲載URLの提出: 2026-12-11にCSV一括提出で146件を提出し、「提出が完了しました」を確認した。内訳は BSP Design 91、PC WRAP 27、GMOとくとくBB 7、CJ School 6、EasyFactor 5、オフィスコム 4、フレッツ光 3、朱雀スタジオ 2、BizAir 1（記事134件＋トップページ12ページ分）。未使用プログラムの提出数は0のまま。
- 12月の発生レポート（2026-12-11確認時点。日次集計 0:00〜3:30 の時間帯のため確定値ではない）: 合計 imp 139 / click 22 / 発生件数0 / 発生金額0。サイトに掲載していない楽天アフィリエイト（click 5）、DMM FX（click 2）、Rakpo（imp 18 / click 1。e80は未掲載）の数値も含まれており、原因は特定しない（当サイトの掲載外の操作の可能性を排除しない）。GA4の `affiliate_click` とは別データであり、突合はしていない。

### 停止・再開条件

- A8側で未承認・掲載不可、提携終了、必要表示不備、禁止表現、対象者/地域不一致、リンク・画像条件違反、成果条件不一致、リンク先・提供条件変更、事実不一致、テーマ適合喪失、遷移先不備が分かった場合は、該当 `affiliate_link`, `inline-sponsor`, `affiliate_link` front matter, `sponsor-unit` variant, 本文の該当表現を外し、`ADS.md` を更新。
- A8側の確認は2026-12-11にログインして完了（上記「A8管理画面での確認結果」）。残る外部確認はGA4実績との突合のみで、GA4 `affiliate_click` と購入・申込みCV、確定成果、確定収益は引き続き分けて記録する。
- 記事追加は停止中。既存の未追跡ドラフト、レビュー済み `drafts/iteration-142-*` は公開済み `docs/_posts` + SVG + commit `9d45a0b` と区別。既存の未追跡ドラフトには変更しない。

## テーマ転換と記事CTA (2026-12-09・履歴)

サイトのテーマを「在宅ワーク・副業のデスク環境と学び」に転換した。これにより、既存のA8素材のうちPC・オフィス家具・回線・動画編集講座・HP制作がテーマに適合する。

- 2026-12-09時点のトップページ: `dx` → `fhv` → `fg2` → `el4` → `ex` の5件。2026-12-10に7件へ拡張。
- 2026-12-09時点の記事CTA: テーマ適合する4記事の末尾に `affiliate_link`。現在の総数・広告主別件数は本ファイル冒頭の2026-12-10実測。レイアウト + in-article `アフィリエイト広告` 開示を確認。
- 記事CTAのリンク属性: レイアウト側で `rel="sponsored nofollow noopener"`、`data-affiliate="1"`
- 掲載許可: 2026-12-09 にサイト所有者が確認済み

### 記事内スポンサー枠 (2026-12-09 追加)

記事CTAを持たない記��ページには、「広告」ラベル付きの `inline-sponsor` を1枠表示する（レイアウト `post.html`）。カテゴリに応じて文脈の合う広告を出し分ける:

| カテゴリ | variant | 広告主 |
| --- | --- | --- |
| desk | fhv | オフィスコム |
| device | dx | PC WRAP |
| network | fg2 | とくとくBB光 mini |
| learn | eqh | CJ School |
| business | ex | BSP Design まるなげHP |

- 1記事につき広告は1枠（記事CTAがある記事はCTAのみ、ない記事はスポンサー枠のみ）とし、計測ピクセルの重複を避ける
- リンク属性は `rel="sponsored noopener nofollow"`、`target="_blank"`、`data-affiliate="1"`、「広告」ラベル付き
- 記事CTAの広告主名は front matter `affiliate_advertiser` に記録し、CTAカードに表示する

| variant | 広告主 | 割当記事 | クリックURL |
| --- | --- | --- | --- |
| dx | PC WRAP | 中古PCを業務に使う前に | `https://px.a8.net/svt/ejp?a8mat=4BIGBC+DXB04Y+4U56+5ZMCH` |
| fhv | オフィスコム | 在宅ワークのデスク環境チェックリスト | `https://px.a8.net/svt/ejp?a8mat=4BIGBC+FHV6LU+53JI+BXQOH` |
| fg2 | とくとくBB光 mini | 自宅の光回線を申し込む前に確認する4点 | `https://px.a8.net/svt/ejp?a8mat=4BIGBC+FG2VSI+50+6MC8W1` |
| eqh | CJ School | 動画編集スクールを申し込む前に確認する5項目 | `https://px.a8.net/svt/ejp?a8mat=4BIGBC+EQH8S2+4LJQ+5ZMCH` |

2026-12-09 追加割り当て: 動画編集に使うPCの要件確認（新規記事074）もPC WRAP（dx）に割り当てた。中古PCと動画編集PCの購入前確認という主題で適合する。

2026-12-09 追加割り当て: 副業でHPを開設する前に確認すること（新規記事080）にBSP Design「まるなげHP」（ex）を割り当てた。ホームページ制作・運用を検討する記事として適合する。

停止条件: A8側で未承認・掲載不可と判明した場合、または遷移先が記事内容と合わなくなった場合は、該当する `affiliate_link` と `ADS.md` の行を削除する。記事の主張と広告を混同させないため、本文で商品を推奨する記述は追加しない。

## 一覧

| # | variant | 広告主 | 商品・サービス | 遷移先 | テーマとの関係 | 記事割当 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | dx | PC WRAP | 中古PC・ノートPC・デスクトップPC | pcwrap.com | 高（中古PC。device記事に適合） | あり（記事CTA） |
| 2 | e80 | Rakpo | 年賀状印刷 | rakpo.com | なし | なし |
| 3 | e6 | かにまみれ | カニ・お取り寄せ | kanimamire.com | なし | なし |
| 4 | eqh | CJ School | 動画編集スクール | cj-school.com | 高（動画編集の学習） | あり（記事CTA） |
| 5 | el4 | 朱雀スタジオ | 動画教材エディター養成 | school.suzaku.or.jp | 高（動画教材の学習） | トップページのみ |
| 6 | fhv | オフィスコム | オフィス家具 | office-com.jp | 高（デスク環境） | あり（記事CTA） |
| 7 | fg2 | とくとくBB光 mini | 光回線 | gmobb.jp | 高（自宅回線） | あり（記事CTA：068,082） |

## 現状と課題

- トップページの広告枠は、テーマ転換後の在宅ワーク関連 **7種類** をローテーション表示。rendered page と `docs/index.html` の現在配置を確認。
- テーマ転換前は、持ち歩きギア（バッグ・収納・雨対策・旅行）と直接用がある広告はなかった。転換後はPC・オフィス家具・回線・学習・HP制作・ネットワーク・実務等が記事テーマに適合する。
- repo側の広告主・商品・遷移先・URL・creative は確認済み。掲載許可は2026-12-09にサイト所有者が確認済み。A8管理画面の個別提携・成果条件は未確認。
- 「リンク先と記事内容の適合が確認できない商品は推奨しない」という運用方針に対し、e80（年賀状）とe6（カニ）は引き続き適合しない。許可と適合は別に扱う。商品・広告主・ASP・プログラムの追加は停止。

## 決定 (2026-12-09 停止 → 同日再開)

テーマ転換前、トップページのA8広告は提携承認とテーマ適合を確認できるまで**一旦停止**した。`docs/index.html` の `sponsored-card` ブロックを外し、`docs/_includes/sponsor-unit.html` は再開用に残した。その後、テーマ転換と掲載許可の確認を経て、在宅ワーク関連5件で再開した。2026-12-10に7件へ拡張。現在はファイル冒頭。

再開条件:

1. A8管理画面で、対象プログラムの提携承認と成果条件を確認する
2. 広告主・商品が、現在の記事テーマ（在宅ワーク・副業）に適合することを確認する
3. 適合する広告だけを `sponsor-unit.html` に残し、`docs/index.html` の表示を再開する

※ 同日追記の履歴: 追加提供された300×250の3件に限り再開し、その後5件へ変更した。2026-12-10現在は7件。
※ 承認確認 (2026-12-09): サイト所有者から「広告はすべて許可済み」と確認。**これは repo 内の掲載許可記録。A8管理画面の個別提携承認・成果条件・報酬条件は未確認。** 残る判断はテーマ適合・掲載位置に加え、外部条件確認。

記事への広告リンクは、テーマ適合と掲載許可を確認できた記事だけ、本文の広告表記とセットで追加する。

## 追加提供された広告素材 (2026-12-09)

ユーザーから追加で提供された4クリエイティブ。クリックURL・画像URL・計測ピクセルをそのまま記録する。**BSP Design 300×250はトップページに掲載中**、いつでも書店2件と468×60は未使用。記事CTAは別途、テーマ適合する記事に追加した（前節）。

確認方法: `px.a8.net` のリダイレクトを追跡し、遷移先LPのHTTP 200とタイトルを確認。広告主・サービスを特定。掲載許可は2026-12-09にサイト所有者が確認済み。

### 8. BSP Design「まるなげHP」300×250

- クリックURL: `https://px.a8.net/svt/ejp?a8mat=4BIGBC+EX10FM+5YWE+5ZEMP`
- 画像URL: `https://www28.a8.net/svt/bgt?aid=261201432902&wid=001&eno=01&mid=s00000027851001005000&mc=1`
- 計測ピクセル: `https://www19.a8.net/0.gif?a8mat=4BIGBC+EX10FM+5YWE+5ZEMP`
- 遷移先: `https://bsp-design.jp/service/marunage-hp`
- 遷移先タイトル: ぜんぶ丸投げホームページが月額7,980円から！ | 低コストで丸投げHP制作・運用 | BSP Design
- 内容: 個人事業主・小さなお店向けのホームページ制作・運用代行。月額7,980円〜、制作費29,800円〜
- テーマ適合: あり（個人事業主の開業・集客に接続）
- 掲載: トップページのローテーション（5ページごと）

### 9. BSP Design「まるなげHP」468×60

- クリックURL: `https://px.a8.net/svt/ejp?a8mat=4BIGBC+EX10FM+5YWE+5ZU29`
- 画像URL: `https://www29.a8.net/svt/bgt?aid=261201432902&wid=001&eno=01&mid=s00000027851001007000&mc=1`
- 計測ピクセル: `https://www19.a8.net/0.gif?a8mat=4BIGBC+EX10FM+5YWE+5ZU29`
- 遷移先: `https://bsp-design.jp/service/marunage-hp`
- 内容: 上記と同じ。横長バナー
- テーマ適合: あり（HP制作）
- 掲載: 未使用（横幅が記事一覧のカード幅に合わない）

### 10. いつでも書店 (ZITTO) 300×250（2ヶ月継続で1ヶ月無料）

- クリックURL: `https://px.a8.net/svt/ejp?a8mat=4BIGBD+2BCPGY+5ZNW+BXB8X`
- 画像URL: `https://www24.a8.net/svt/bgt?aid=261201433140&wid=001&eno=01&mid=s00000027950002003000&mc=1`
- 計測ピクセル: `https://www19.a8.net/0.gif?a8mat=4BIGBD+2BCPGY+5ZNW+BXB8X`
- 遷移先: `https://www.zitto.jp/LP/content/lp2/itsudemo_f_b/1k/`（`tr.bizmotion.jp` 経由）
- 遷移先タイトル: いつでも書店｜ZITTO
- 内容: 電子書店・コミック読み放題。2ヶ月継続利用で1ヶ月無料、1,100円プラン
- テーマ適合: 低（電子書店。学習・調査には使えるが主題ではない）
- 掲載: 未使用（テーマ転換でトップページのローテーションから外した）

### 11. いつでも書店 (ZITTO) 300×250（ポイント付与150%）

- クリックURL: `https://px.a8.net/svt/ejp?a8mat=4BIGBD+2BCPGY+5ZNW+BXYE9`
- 画像URL: `https://www25.a8.net/svt/bgt?aid=261201433140&wid=001&eno=01&mid=s00000027950002006000&mc=1`
- 計測ピクセル: `https://www17.a8.net/0.gif?a8mat=4BIGBD+2BCPGY+5ZNW+BXYE9`
- 遷移先: `https://www.zitto.jp/LP/content/lp2/itsudemo_f_b/1k/`（`tr.bizmotion.jp` 経由）
- 内容: 上記と同じ。人気コミックが読める、ポイント付与150%
- テーマ適合: 低
- 掲載: 未使用（テーマ転換でトップページのローテーションから外した）

### 掲載時の扱い（現在はファイル冒頭を参照）

- 表示する場合は `sponsor-unit.html` に新しい variant を追加し、`rel="sponsored noopener nofollow"` と `data-affiliate="1"` を付ける。広告であることを「広告」ラベルで明示する。
- 記事本文・記事CTAへの割り当ては、テーマ適合を確認できた記事に限る。
- 現在のトップページ広告枠: `dx`, `fhv`, `fg2`, `el4`, `ex`, `bizair300`, `easyfactor300` の7件。未使用の `468×60` / `728×90` / `320×50`, `fpo`, `zitto`, `e80`, `e6`, `bizair728`, `easyfactor468`, `flets468` 等はファイル冒頭の実測を参照。
- 掲載を再開・変更する場合は、`docs/index.html` のローテーション、`ADS.md` の現在状況、`sponsor-unit.html` のvariantを同時に更新する。

## 決定 (2026-12-09 追記・日付付き履歴)

2026-12-09時点でBSP Design 300×250をトップページのローテーションに残した。2026-12-10の現在状況はファイル冒頭。468×60のBSP Designは、カード幅に合わないため未使用。

- 掲載場所: 記事一覧グリッドの**外側**、ページネーションの直前。`inline-sponsor` として「広告」ラベルを表示し、記事カードと視覚的に分離する
- 2026-12-09時点のローテーション5件。2026-12-10に7件へ拡張。現在は `paginator.page | modulo: 7`。
- リンク属性: `rel="sponsored noopener nofollow"`、`target="_blank"`、`data-affiliate="1"`、広告名付き
- 2026-12-09時点の記事CTA4本。現在の総数は `affiliate_link` 65記事。
- カテゴリ絞り込み中は広告を非表示にする

理由: 記事一覧と分離した「広告」表示であれば、読者が記事の推奨と誤認しにくい。記事内への埋め込みや商品推奨は行わない。

注意: 掲載許可は2026-12-09にサイト所有者が確認済み。提携条件・成果条件の詳細は未確認のため、A8管理画面で確認できた時点で本ファイルを更新する。

## 追加提供された広告素材 (2026-12-10)

ユーザー（サイト所有者）から追加で提供された8クリエイティブ。クリックURL・画像URL・計測ピクセルをそのまま記録する。`sponsor-unit.html` に variant を追加済み。掲載位置は下記「掲載決定 (2026-12-10)」およびファイル冒頭の現在状況。トップページには `bizair300`, `easyfactor300` を接続、network 記事には `flets728` を接続。その他 `bizair728`, `easyfactor468`, `flets468`, `fpo728`, `fpo320` は未使用。

確認方法: `px.a8.net` のリダイレクトを追跡し、遷移先LPのURLとタイトルを確認。掲載許可は素材の提供元であるサイト所有者の指示による。

### 12. BizAir+5G 300×250

- 広告主・商品: BizAir+5G（法人向け5G対応店舗Wi-Fi） / 株式会社ビズプラス（bizplus.jp）
- クリックURL: `https://px.a8.net/svt/ejp?a8mat=4BIND2+8KZZQQ+2BZM+355N8H`
- 画像URL: `https://www21.a8.net/svt/bgt?aid=261210566519&wid=001&eno=01&mid=s00000010885019006000&mc=1`
- 計測ピクセル: `https://www13.a8.net/0.gif?a8mat=4BIND2+8KZZQQ+2BZM+355N8H`
- 遷移先: `https://mobile.bizplus.jp/bizair-wo/`
- 遷移先タイトル: 法人向け5G対応店舗Wi-FiならBizAir+5G
- テーマ適合: 高（自宅・店舗のネットワーク環境）
- variant: `bizair300`

### 13. BizAir+5G 728×90

- クリックURL: `https://px.a8.net/svt/ejp?a8mat=4BIND2+8KZZQQ+2BZM+356XJ5`
- 画像URL: `https://www27.a8.net/svt/bgt?aid=261210566519&wid=001&eno=01&mid=s00000010885019012000&mc=1`
- 計測ピクセル: `https://www14.a8.net/0.gif?a8mat=4BIND2+8KZZQQ+2BZM+356XJ5`
- 遷移先・タイトル・テーマ適合: 上記と同じ
- variant: `bizair728`

### 14. EasyFactor 300×250

- 広告主・商品: EasyFactor（イージーファクター）クラウドを使ったオンラインファクタリング
- クリックURL: `https://px.a8.net/svt/ejp?a8mat=4BIND2+AAX2NM+4EKW+HXKQP`
- 画像URL: `https://www26.a8.net/svt/bgt?aid=261210566623&wid=001&eno=01&mid=s00000020552003012000&mc=1`
- 計測ピクセル: `https://www19.a8.net/0.gif?a8mat=4BIND2+AAX2NM+4EKW+HXKQP`
- 遷移先: `https://media.easyfactor.jp/`
- 遷移先タイトル: EasyFactor（イージーファクター）|クラウドを用いたオンラインファクタリング
- テーマ適合: 中（フリーランス・副業の資金調達。ただし金融サービスなので記事本文での推奨は慎重に）
- variant: `easyfactor300`

### 15. EasyFactor 468×60

- クリックURL: `https://px.a8.net/svt/ejp?a8mat=4BIND2+AAX2NM+4EKW+HWI5T`
- 画像URL: `https://www25.a8.net/svt/bgt?aid=261210566623&wid=001&eno=01&mid=s00000020552003007000&mc=1`
- 計測ピクセル: `https://www19.a8.net/0.gif?a8mat=4BIND2+AAX2NM+4EKW+HWI5T`
- 遷移先・タイトル・テーマ適合: 上記と同じ
- variant: `easyfactor468`

### 16. フレッツ光 468×60

- 広告主・商品: フレッツ光（ヒカリ電話ドットコム）
- クリックURL: `https://px.a8.net/svt/ejp?a8mat=4BIND2+8V4D0Y+1MWA+1TOYW1`
- 画像URL: `https://www25.a8.net/svt/bgt?aid=261210566536&wid=001&eno=01&mid=s00000007633011034000&mc=1`
- 計測ピクセル: `https://www12.a8.net/0.gif?a8mat=4BIND2+8V4D0Y+1MWA+1TOYW1`
- 遷移先: `https://denwa-hikari.com/flets`
- 遷移先タイトル: 高速インターネット回線はフレッツ光｜ヒカリ電話ドットコム
- テーマ適合: 高（自宅回線）
- variant: `flets468`

### 17. フレッツ光 728×90

- クリックURL: `https://px.a8.net/svt/ejp?a8mat=4BIND2+8V4D0Y+1MWA+1TP6LT`
- 画像URL: `https://www28.a8.net/svt/bgt?aid=261210566536&wid=001&eno=01&mid=s00000007633011035000&mc=1`
- 計測ピクセル: `https://www14.a8.net/0.gif?a8mat=4BIND2+8V4D0Y+1MWA+1TP6LT`
- 遷移先・タイトル・テーマ適合: 上記と同じ
- variant: `flets728`

### 18. 藤ノ井俊樹の旬の厳選10銘柄 728×90

- 広告主・商品: 藤ノ井俊樹の旬の厳選10銘柄（投資情報・株式レポート / fpo.jp）
- クリックURL: `https://px.a8.net/svt/ejp?a8mat=4BIND2+8BH22A+ONS+TVBF5`
- 画像URL: `https://www25.a8.net/svt/bgt?aid=261210566503&wid=001&eno=01&mid=s00000003196005017000&mc=1`
- 計測ピクセル: `https://www11.a8.net/0.gif?a8mat=4BIND2+8BH22A+ONS+TVBF5`
- 遷移先: `https://www.fpo.jp/the10/new-year/2026/a8.html`（`https://www.fpo.jp/the10/` からリダイレクト）
- 遷移先タイトル: 藤ノ井俊樹の旬の厳選10銘柄［2025年新春号］（A8.net）
- テーマ適合: 低（株式投資。副業・資産形成に触れるが、当サイトの主題ではない。金融商品なので本文での推奨は行わない）
- variant: `fpo728`

### 19. 藤ノ井俊樹の旬の厳選10銘柄 320×50

- クリックURL: `https://px.a8.net/svt/ejp?a8mat=4BIND2+8BH22A+ONS+TT69D`
- 画像URL: `https://www26.a8.net/svt/bgt?aid=261210566503&wid=001&eno=01&mid=s00000003196005007000&mc=1`
- 計測ピクセル: `https://www11.a8.net/0.gif?a8mat=4BIND2+8BH22A+ONS+TT69D`
- 遷移先・タイトル・テーマ適合: 上記と同じ
- variant: `fpo320`

### 掲載時の扱い (2026-12-10・履歴; 現在はファイル冒頭)

- 現在配置と未使用はファイル冒頭を参照。以下「掲載決定」と現在状況を照合。
- easyfactor300 は business カテゴリ向け。金融サービスのため、記事本文で推奨する記述は追加しない。
- fpo728/fpo320 はテーマ適合が低いため、掲載しない方針。

### 掲載決定 (2026-12-10)

サイト所有者から「掲載位置はお任せ」との指示を受け、以下のとおり配置した。

- **トップページのローテーション**: 5件 → 7件へ拡張（`paginator.page | modulo: 7`）。dx → fhv → fg2 → el4 → ex → bizair300 → easyfactor300。カード枠に収まる300×250のみ追加
- **記事内の文脈スポンサー枠**（記事CTAのない記事）:
  - desk → fhv（オフィスコム）
  - device → dx（PC WRAP）
  - network → flets728（フレッツ光 728×90。記事カラム780px幅に収まる）
  - learn → eqh（CJ School）
  - business → easyfactor300（EasyFactor 300×250）
- **未使用**: bizair728・flets468・easyfactor468（横長で、上記の枠では重複または不要）、fpo728・fpo320（テーマ適合が低い）
- fpo（投資情報）は掲載しない方針。金融・投資系の広告を記事内容と結びつける記述は行わない。
- 変更ファイル: `docs/index.html`（ローテーション）、`docs/_layouts/post.html`（カテゴリ別include）、`docs/_includes/sponsor-unit.html`（variant）
