# Loop Blog 運用ガイド

現在設定されている目的・テーマに沿って、調査に基づく記事を作成するブログ運用リポジトリです。テーマは [docs/_data/editorial.yml](docs/_data/editorial.yml) を編集して切り替えます。SNS投稿ではなく、Blog / SEOを主な公開チャネルとします。

## 現在の運用状態

- 公開サイト: [Loop Blog](https://lnd991.github.io/sns-affiliate-loop/)
- 公開サイトの記事: 最新の記事数は `STATE.md` を参照。（2026-12-04 時点では62本公開済み。トップページは12件ずつページ分割。）
- ローカルの `docs/_posts/`: 62本。全記事が出典確認・独立レビューPASS済みで、公開サイトに反映済みです。
- 公開方式: GitHub Pages / Jekyll。ホスティング設定は今回の運用改善対象に含めていません。
- 自動化: ワークフローに記事生成・独立レビュー・Human Gate・allowlist付き公開を実装。定期生成には `ANTHROPIC_API_KEY` が必要で、未登録のため現在は停止中。
- 計測: GA4でページ閲覧・広告クリック・検索・スクロールを計測。購入や申込みの成果はネットワーク側レポートで別に確認します。

## 編集方針

- 現在の目的・テーマ・読者・対象範囲・除外事項・カテゴリは [docs/_data/editorial.yml](docs/_data/editorial.yml) を唯一の設定元とします。変更後のドラフト生成から新しい設定を使います。
- テーマを切り替えるときは同ファイルの `purpose`、`theme`、`audience`、`scope`、`exclusions`、`description`、`eyebrow`、`categories` をまとめて更新します。記事生成プロンプトをテーマごとに書き換える必要はありません。
- 既存記事の `category` キーは自動変換されません。カテゴリキーを変更する場合は、既存記事の分類を移行するか、旧キーも `categories` に残してから公開します。
- 商品リンクや広告素材は、新しいテーマとの関連性と承認状態を改めて確認します。過去テーマ向けのリンクを自動的に流用しません。
- 商品を使ったように装ったり、出典のない仕様・価格・レビューを掲載したりしない。
- 「実用的な確認手順」「用途別の判断軸」「失敗を避けるチェックリスト」を記事の中心に置く。
- 調査出典を記事に残し、リンク先との関連が確認できない場合は商品リンクを付けない。
- 公開済み62記事は一次資料URLと確認日を記載済みです。出典の追加・変更時は、本文の主張との対応を確認し、記事単位で更新してください。

## 多言語対応

- 日本語が既定言語（サイトルート）。英語版は `/en/` で公開し、以降は中国語(簡体字)・ヒンディー語・スペイン語…の順に、主要G20言語を話者母数の大きい順へ追加します。順序と実装ルールは `I18N.md` と `docs/_data/locales.yml` が正本です。
- 言語レジストリで `published: true` の言語だけが切替ボタンと、訪問者言語の予測バナー（`docs/assets/js/language.js`、自動リダイレクトなし）に現れます。
- 翻訳記事には `lang` / `translation_key` / 言語別 `permalink` を付けます。参考資料見出し・確認日表記・広告開示は言語別で、`scripts/check-posts.js` が検証します。日本語向け広告は他言語記事へ引き継ぎません。
- 英語版は `docs/en/` にあり、翻訳記事は `docs/_posts/` に `lang: en` で置きます。

## 広告・リンクの管理

- A8広告素材の広告主・商品・遷移先は `ADS.md` に記録しています。掲載許可は2026-12-09にサイト所有者が確認済みです。提携条件・成果条件の詳細はA8管理画面で別途確認します。
- 追加提供された4素材（BSP Design 300×250/468×60、いつでも書店 300×250×2）も `ADS.md` にURL付きで記録しています。
- トップページは、記事一覧の外側に「広告」ラベル付きで在宅ワーク関連の300×250を5件ローテーション表示しています。記事CTAは、テーマに適合する記事だけに `affiliate_link` を設定し、レイアウトと本文の両方でPR表示します。詳細と停止条件は `ADS.md` を参照してください。
- 汎用リンクを使う場合は、遷移先を誤認させない一般的なCTAを使います。
- DMM証券広告は現在のテーマとの関連が薄いため、サイト上の掲載を停止しました。テーマ変更時も、広告素材の関連性と承認状態を個別に再確認します。
- 広告掲載記事にはPR表記を行います。広告ブロック回避や広告を偽装する実装は行いません。

## 記事の作成・公開

1. `prompts/01-research.md` と `prompts/02-draft.md` に沿って、根拠付きの新しいMarkdown記事を `drafts/` に作成します。
2. ワークフロー内の別のClaude Actionが `prompts/03-review.md` に従って独立レビューします。PASS以外は保存・公開できません。
3. PASS記事はHuman Gate用Issueを作成します。リポジトリ所有者が自動作成されたIssueをCloseすると公開処理へ進みます。
4. allowlist付き自動公開は `workflow_dispatch` で明示的に指定した既存のPASS記事だけが対象です。生成したばかりの記事を自動で公開することはありません。
5. 公開は `docs/_posts/` への書き出しとGit pushで行われ、GitHub Pagesがサイトを更新します。

定期実行・通常のドラフト生成にはGitHub Secretsの `ANTHROPIC_API_KEY` が必要です。秘密情報をソースへ記載しないでください。

## 公開スクリプト

初期状態はdry-runです。PASS済みの構造化Markdownを使って内容を確認します。カテゴリは `docs/_data/editorial.yml` に登録されたものだけを指定できます。

```bash
PUBLISH_MOCK=true bash scripts/publish.sh --draft drafts/example.md --mode human
```

実公開は `PUBLISH_MOCK=false` を明示した場合のみ行われ、記事を生成した後にcommit・pushします。対象ドラフトは `## Article`、正しいカテゴリ、正確なPASS行を含み、プレースホルダーを残してはいけません。

ドラフトに `- アフィリエイトリンク:` がある場合、広告主・対象商品・提携承認の確認が済むまで公開は拒否されます。確認後に `ADS.md` へURLを記録し、`--affiliate-approved`（または `ALLOW_AFFILIATE_LINK=true`）を付けて実行してください。`check-posts.js` も、`ADS.md` に記録のないリンクや本文のPR表記がない記事を拒否します。

## コンテンツ検証

```bash
node scripts/check-posts.js      # front matter、カテゴリ、画像、参考資料リンク、広告項目
bash tests/publish_test.sh       # 公開スクリプトのPASS/カテゴリ/プレースホルダー/広告承認ガード
```

`check-posts.js` は、公開記事の参考資料URLがMarkdownリンクになっていること、確認日が入っていること、広告リンクが `ADS.md` に記録され本文にPR表記があることを確認します。`.github/workflows/verify.yml` が push と pull request で同じ検査を実行します。

## 計測

- `affiliate_click`: サイト上の広告リンクのクリック。購入・成果ではありません。
- `scroll_depth`, `site_search`: 読了到達とサイト内検索のイベント。
- 購入・申込みはA8などの管理画面で別途確認し、数値を推測で補完しません。
- 確認した期間・件数・出典・次の改善仮説を `STATE.md` に記録します。手順は `prompts/04-measure.md` を参照してください。

## 運用ファイル

- `LOOP.md`: 自動化レベルとループ設計
- `STATE.md`: 現状、決定、ブロッカー、計測、次の作業
- `HANDOFF.md`: 次回作業向けの短い引き継ぎ
- `prompts/`: 調査・記事生成・独立レビュー・計測
- `.github/workflows/sns-affiliate-content-loop.yml`: 生成、レビュー、Human Gate、限定公開
- `.github/workflows/verify.yml`: 公開記事と公開スクリプトの静的検査
- `scripts/check-posts.js`: 公開記事のfront matter・参考資料・広告項目チェック
- `ADS.md`: A8広告素材の棚卸しと再開条件
- `I18N.md`: 多言語対応の順序・予測と切替の仕組み・翻訳ルール
- `reviews/`: 独立レビューの記録
