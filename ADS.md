# A8広告素材の棚卸し (2026-12-09)

`docs/_includes/sponsor-unit.html` に設定されている7種類のA8広告を、配信クリエイティブと遷移先から確認した記録です。

- 確認方法: A8のバナー画像を取得して内容を確認し、`px.a8.net` のリダイレクト先を確認
- 確認できたこと: 広告主、商品・サービス、遷移先
- 確認できていないこと: A8管理画面での個別プログラム承認状態、提携条件、成果条件
- 記事への割り当て: **なし**（記事本文・記事CTAに広告リンクはない）

## 一覧

| # | variant | 広告主 | 商品・サービス | 遷移先 | テーマとの関係 | 記事割当 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | dx | PC WRAP | 中古PC・ノートPC・デスクトップPC | pcwrap.com | 低（PC本体。バッグではない） | なし |
| 2 | e80 | Rakpo | 年賀状印刷 | rakpo.com | なし | なし |
| 3 | e6 | かにまみれ | カニ・お取り寄せ | kanimamire.com | なし | なし |
| 4 | eqh | CJ School | 動画編集スクール | cj-school.com | なし | なし |
| 5 | el4 | 朱雀スタジオ | 動画教材エディター養成 | school.suzaku.or.jp | なし | なし |
| 6 | fhv | オフィスコム | オフィス家具 | office-com.jp | 低（デスク周辺。持ち歩きではない） | なし |
| 7 | fg2 | とくとくBB光 mini | 光回線 | gmobb.jp | なし | なし |

## 現状と課題

- トップページの `sponsored-card` が、ページ番号に応じて7種類をローテーション表示している。
- 7種類のうち、持ち歩きギア（バッグ・収納・雨対策・旅行）と直接用がある広告はない。
- 広告主と商品は確認できたが、A8管理画面での個別承認状態はリポジトリから確認できない。
- 「リンク先と記事内容の適合が確認できない商品は推奨しない」という運用方針に対し、現状のトップページ広告は適合が弱い。

## 決定 (2026-12-09)

トップページのA8広告は、提携承認とテーマ適合を確認できるまで**一旦停止**した。`docs/index.html` の `sponsored-card` ブロックを外し、`docs/_includes/sponsor-unit.html` は再開用に残している。

再開条件:

1. A8管理画面で、対象プログラムの提携承認と成果条件を確認する
2. 広告主・商品が、バッグ・収納・雨対策・旅行など現在の記事テーマに適合することを確認する
3. 適合する広告だけを `sponsor-unit.html` に残し、`docs/index.html` の表示を再開する

記事への広告リンク追加は、どの選択でも行わない。個別の商品・提携承認が確認できた記事だけ、本文の広告表記とセットで追加する。

## 追加提供された広告素材 (2026-12-09)

ユーザーから追加で提供された4クリエイティブ。クリックURL・画像URL・計測ピクセルをそのまま記録する。**いずれも未掲載**で、記事本文・記事CTAには追加していない。

確認方法: `px.a8.net` のリダイレクトを追跡し、遷移先LPのHTTP 200とタイトルを確認。広告主・サービスは特定できたが、A8管理画面での個別プログラム承認状態は未確認。

### 8. BSP Design「まるなげHP」300×250

- クリックURL: `https://px.a8.net/svt/ejp?a8mat=4BIGBC+EX10FM+5YWE+5ZEMP`
- 画像URL: `https://www28.a8.net/svt/bgt?aid=261201432902&wid=001&eno=01&mid=s00000027851001005000&mc=1`
- 計測ピクセル: `https://www19.a8.net/0.gif?a8mat=4BIGBC+EX10FM+5YWE+5ZEMP`
- 遷移先: `https://bsp-design.jp/service/marunage-hp`
- 遷移先タイトル: ぜんぶ丸投げホームページが月額7,980円から！ | 低コストで丸投げHP制作・運用 | BSP Design
- 内容: 個人事業主・小さなお店向けのホームページ制作・運用代行。月額7,980円〜、制作費29,800円〜
- テーマ適合: なし（持ち歩きギアと無関係）
- 掲載: 未掲載

### 9. BSP Design「まるなげHP」468×60

- クリックURL: `https://px.a8.net/svt/ejp?a8mat=4BIGBC+EX10FM+5YWE+5ZU29`
- 画像URL: `https://www29.a8.net/svt/bgt?aid=261201432902&wid=001&eno=01&mid=s00000027851001007000&mc=1`
- 計測ピクセル: `https://www19.a8.net/0.gif?a8mat=4BIGBC+EX10FM+5YWE+5ZU29`
- 遷移先: `https://bsp-design.jp/service/marunage-hp`
- 内容: 上記と同じ。横長バナー
- テーマ適合: なし
- 掲載: 未掲載

### 10. いつでも書店 (ZITTO) 300×250（2ヶ月継続で1ヶ月無料）

- クリックURL: `https://px.a8.net/svt/ejp?a8mat=4BIGBD+2BCPGY+5ZNW+BXB8X`
- 画像URL: `https://www24.a8.net/svt/bgt?aid=261201433140&wid=001&eno=01&mid=s00000027950002003000&mc=1`
- 計測ピクセル: `https://www19.a8.net/0.gif?a8mat=4BIGBD+2BCPGY+5ZNW+BXB8X`
- 遷移先: `https://www.zitto.jp/LP/content/lp2/itsudemo_f_b/1k/`（`tr.bizmotion.jp` 経由）
- 遷移先タイトル: いつでも書店｜ZITTO
- 内容: 電子書店・コミック読み放題。2ヶ月継続利用で1ヶ月無料、1,100円プラン
- テーマ適合: なし
- 掲載: 未掲載

### 11. いつでも書店 (ZITTO) 300×250（ポイント付与150%）

- クリックURL: `https://px.a8.net/svt/ejp?a8mat=4BIGBD+2BCPGY+5ZNW+BXYE9`
- 画像URL: `https://www25.a8.net/svt/bgt?aid=261201433140&wid=001&eno=01&mid=s00000027950002006000&mc=1`
- 計測ピクセル: `https://www17.a8.net/0.gif?a8mat=4BIGBD+2BCPGY+5ZNW+BXYE9`
- 遷移先: `https://www.zitto.jp/LP/content/lp2/itsudemo_f_b/1k/`（`tr.bizmotion.jp` 経由）
- 内容: 上記と同じ。人気コミックが読める、ポイント付与150%
- テーマ適合: なし
- 掲載: 未掲載

### 掲載時の扱い

- 表示する場合は `sponsor-unit.html` に新しい variant を追加し、`rel="sponsored noopener nofollow"` と `data-affiliate="1"` を付ける。広告であることを「広告」ラベルで明示する。
- 記事本文・記事CTAへの割り当ては行わない（テーマ適合なし）。
- 掲載可否は `## 決定 (2026-12-09)` の再開条件に従う。トップページの広告枠を再開する場合は、この4件のうちどれを出すかを決めてから反映する。
