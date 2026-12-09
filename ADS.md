# A8広告素材の棚卸し (2026-12-09)

`docs/_includes/sponsor-unit.html` に設定されているA8広告素材（既存7種類＋追加4種類）を、配信クリエイティブと遷移先から確認した記録です。

- 確認方法: A8のバナー画像を取得して内容を確認し、`px.a8.net` のリダイレクト先を確認
- 確認できたこと: 広告主、商品・サービス、遷移先
- 承認状況: **2026-12-09 にサイト所有者が全素材の掲載許可済みと確認**（リポジトリ側の独立確認ではない）
- 確認できていないこと: 提携条件・成果条件の詳細、A8管理画面の表示内容
- 記事への割り当て: **あり（2026-12-09 のテーマ転換後、テーマに適合する記事のCTAのみ）**

## テーマ転換と記事CTA (2026-12-09)

サイトのテーマを「在宅ワーク・副業のデスク環境と学び」に転換した。これにより、既存のA8素材のうちPC・オフィス家具・回線・動画編集講座・HP制作がテーマに適合する。

- トップページ: `dx` → `fhv` → `fg2` → `el4` → `ex` の5件を `paginator.page % 5` でローテーション（記事一覧の外側、「広告」ラベル付き）
- 記事CTA: 下記4記事の末尾に `affiliate_link` を設定。レイアウトが「本記事はアフィリエイト広告(商品リンク)を含みます。」を表示し、本文末にも開示文を置く
- 記事CTAのリンク属性: レイアウト側で `rel="sponsored noopener"`、`data-affiliate="1"`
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

- トップページの広告枠は、テーマ転換後は在宅ワーク関連の5種類をローテーション表示している。
- テーマ転換前は、持ち歩きギア（バッグ・収納・雨対策・旅行）と直接用がある広告はなかった。転換後はPC・オフィス家具・回線・学習・HP制作が記事テーマに適合する。
- 広告主と商品は確認できた。掲載許可は2026-12-09にサイト所有者が確認済み。
- 「リンク先と記事内容の適合が確認できない商品は推奨しない」という運用方針に対し、e80（年賀状）とe6（カニ）は引き続き適合しない。許可と適合は別に扱う。

## 決定 (2026-12-09 停止 → 同日再開)

テーマ転換前、トップページのA8広告は提携承認とテーマ適合を確認できるまで**一旦停止**した。`docs/index.html` の `sponsored-card` ブロックを外し、`docs/_includes/sponsor-unit.html` は再開用に残した。その後、テーマ転換と掲載許可の確認を経て、在宅ワーク関連の5件で再開した（次節）。

再開条件:

1. A8管理画面で、対象プログラムの提携承認と成果条件を確認する
2. 広告主・商品が、現在の記事テーマ（在宅ワーク・副業）に適合することを確認する
3. 適合する広告だけを `sponsor-unit.html` に残し、`docs/index.html` の表示を再開する

※ 同日追記: 追加提供された300×250の3件に限り、記事一覧の外側・「広告」ラベル付きでトップページ掲載を再開した。その後、テーマ転換に合わせて在宅ワーク関連5件のローテーションへ変更した（次節）。
※ 承認確認 (2026-12-09): サイト所有者から「広告はすべて許可済み」と確認。承認は再開条件から外れ、残る判断はテーマ適合と掲載位置のみ。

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

### 掲載時の扱い

- 表示する場合は `sponsor-unit.html` に新しい variant を追加し、`rel="sponsored noopener nofollow"` と `data-affiliate="1"` を付ける。広告であることを「広告」ラベルで明示する。
- 記事本文・記事CTAへの割り当ては、テーマ適合を確認できた記事に限る（上記「テーマ転換と記事CTA」）。
- 現在のトップページ広告枠は、このうちBSP Design 300×250のみを使用している。468×60といつでも書店2件は未使用。
- 掲載を再開・変更する場合は、`docs/index.html` のローテーション、`ADS.md` の本節、`sponsor-unit.html` のvariantを同時に更新する。

## 決定 (2026-12-09 追記)

追加提供された素材のうち、BSP Design 300×250をトップページのローテーションに残した。468×60のBSP Designは、カード幅に合わないため未使用。

- 掲載場所: 記事一覧グリッドの**外側**、ページネーションの直前。`inline-sponsor` として「広告」ラベルを表示し、記事カードと視覚的に分離する
- ローテーション: `paginator.page % 5` で PC WRAP → オフィスコム → とくとくBB光 → 朱雀スタジオ → BSP Design の5件（2026-12-10に7件へ拡張。下記「掲載決定 (2026-12-10)」参照）
- リンク属性: `rel="sponsored noopener nofollow"`、`target="_blank"`、`data-affiliate="1"`、広告名付き
- 記事CTA: テーマ適合する4記事に `affiliate_link` を設定（前節）
- カテゴリ絞り込み中は広告を非表示にする

理由: 記事一覧と分離した「広告」表示であれば、読者が記事の推奨と誤認しにくい。記事内への埋め込みや商品推奨は行わない。

注意: 掲載許可は2026-12-09にサイト所有者が確認済み。提携条件・成果条件の詳細は未確認のため、A8管理画面で確認できた時点で本ファイルを更新する。

## 追加提供された広告素材 (2026-12-10)

ユーザー（サイト所有者）から追加で提供された8クリエイティブ。クリックURL・画像URL・計測ピクセルをそのまま記録する。`sponsor-unit.html` に variant を追加済みだが、**トップページのローテーションや記事CTAには未接続**（掲載位置は未決定）。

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

### 掲載時の扱い (2026-12-10)

- サイズのうちカード枠に収まるのは 300×250（bizair300, easyfactor300）。728×90・468×60・320×50は横幅が広く、現行の記事一覧カード幅には合わないため、掲載するなら別の位置（記事上部の全幅枠など）を検討する。
- テーマ適合の高い bizair300（ネットワーク）と flets468/flets728（回線）は、networkカテゴリの記事内スポンサー枠やトップページのローテーションに追加できる。
- easyfactor300 は business カテゴリ向け。金融サービスのため、記事本文で推奨する記述は追加しない。
- fpo728/fpo320 はテーマ適合が低いため、掲載しない方針を推奨する。
### 掲載決定 (2026-12-10)

サイト所有者から「掲載位置はお任せ」との指示を受け、以下のとおり配置した。

- **トップページのローテーション**: 5件 → 7件へ拡張（`paginator.page % 7`）。dx → fhv → fg2 → el4 → ex → bizair300 → easyfactor300。カード枠に収まる300×250のみ追加
- **記事内の文脈スポンサー枠**（記事CTAのない記事）:
  - desk → fhv（オフィスコム）
  - device → dx（PC WRAP）
  - network → flets728（フレッツ光 728×90。記事カラム780px幅に収まる）
  - learn → eqh（CJ School）
  - business → easyfactor300（EasyFactor 300×250）
- **未使用**: bizair728・flets468・easyfactor468（横長で、上記の枠では重複または不要）、fpo728・fpo320（テーマ適合が低い）
- fpo（投資情報）は掲載しない方針。金融・投資系の広告を記事内容と結びつける記述は行わない。
- 変更ファイル: `docs/index.html`（ローテーション）、`docs/_layouts/post.html`（カテゴリ別include）、`docs/_includes/sponsor-unit.html`（variant）
