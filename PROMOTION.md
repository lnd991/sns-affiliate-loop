# Loop Blog Promotion Plan

クローラー／スクレイピング系ツールを使った拡散支援の運用計画。
方針の正本は `README.md`（編集方針）と `docs/_data/editorial.yml`。
これらのツールは「拡散そのもの」ではなく、調査・点検・再利用の材料集めに使う。

## 大原則（やらないこと）

- コメント欄やSNSへの自動投稿・アカウント自動運用・自動ログイン操作
- 指紋偽装／プロキシローテーションによる規約回避での大量収集
- 競合レビュー文の言い換え転用、出典のない仕様・価格・ランキングの掲載
- 他人の記事本文の転載（要約＋出典リンク＋正本への導線のみ）
- `robots.txt` と対象サイトの利用規約を守り、礼儀正しい頻度でアクセスする

## Phase 1 — 棚卸しと企画改善（実施済みスクリプト）

ローカルコピー（`docs/_posts`）に対する自己サイト監査。

```bash
node scripts/audit-site.js            # outputs/crawl-audit-<date>.md / .json
node scripts/propose-internal-links.js # 孤立記事への内部リンク提案 outputs/link-proposals-<date>.md（記事は編集しない）
node scripts/apply-internal-links.js --offset=0 --max-sources=10 --per-source=3          # 適用計画（dry-run）
node scripts/apply-internal-links.js --offset=0 --max-sources=10 --per-source=3 --apply  # 上位ハブから少量適用（「まとめ」の前に挿入）
# 適用後は必ず node scripts/check-posts.js と node scripts/audit-site.js で検証する。続きは --offset をずらして実施する
node scripts/check-posts.js           # 既存検証（広告・出典・確認日）
node scripts/check-translations.js    # 翻訳グループ整合
```

見る項目: 孤立ページ（被リンク0）、壊れた内部リンク、翻訳グループの欠落言語、日本語カテゴリ分布。
GA4の `affiliate_click` / `scroll_depth` / `site_search` と突き合わせ、伸びた記事群の派生企画を作ること。

## Phase 2 — 再利用による露出拡大

既存記事の要点だけを抜いた短編下書きを生成し、Zenn / note 等へ人間が投稿する。
全文転載はしない。アフィリエイトリンクはコピーせず、正本へのリンクを置く。

```bash
node scripts/make-reuse-drafts.js --per-category=1   # outputs/reuse/<slug>.md
```

- 下書きは `status: draft-needs-human-review`。自分の言葉へのリライト、PR表記要否の確認、出典リンクの確認をしてから手動投稿する
- SNS（X / Bluesky 等）向けスレッドも同じ下書きから人間が作成・投稿する
- フィードは `jekyll-feed` の `feed.xml`、検索エンジンへの通知は既存の `scripts/indexnow.js`（`--dry-run` で確認可）を使う

## Phase 3 — 継続モニタリング

記事が引用している外部URL（公式仕様・価格ページ等）を週次で巡回し、変更を検知して記事更新キューにする。アフィリエイトURLと自サイトURLは対象外。

```bash
node scripts/monitor-sources.js                  # 全件（千単位になり得るため通常は分割実行）
node scripts/monitor-sources.js --limit=50       # 例: 先頭50件で試運転
```

- 順番に1件ずつ、識別可能なUser-Agent（`LoopBlogSourceMonitor/1.0`）と既定800ms間隔で取得する
- ハッシュは生HTMLではなく表示テキストの正規化結果から取る（方式v2。タグ・script/style/svg除去、実体参照デコード、日付と長トークンの除去、空白圧縮）。旧方式（v1）の状態ファイルは `outputs/source-monitor-state-v1.json` に退避済みで、v1記録は自動的に新規として扱われベースラインが取り直される
- 状態は `outputs/source-monitor-state.json`、差分レポートは `outputs/source-monitor-<date>.md`
- 「Changed」が出たら、該当記事の主張と出典・確認日を見直す（自動で記事は書き換えない）

## ツール選定の理由（2026-12-14 時点の精査に基づく）

| ツール | 判定 | 理由 |
|---|---|---|
| Crawl4AI | 参考（外部調査用） | Markdown変換が便利だが、自己監査は上記Nodeスクリプトで依存なしに可能 |
| Scrapy / Crawlee | 保留 | 大規模クロールが必要になったら検討。現規模では `audit-site.js` + `monitor-sources.js` で足りる |
| Firecrawl（セルフホスト） | 調査専用のみ可 | AGPL-3.0 のため商用サービスへの組込みは避ける |
| markitdown | 参考 | 既存記事はMarkdown正本のため変換不要。再利用下書きは `make-reuse-drafts.js` で生成 |
| browser-use | 監視付きのみ | JSページの数値抽出に使う場合も人間監視下で |
| Scrapling / autoscraper | 使わない | 改版耐性は魅力だが現用途では過剰／壊れやすい |
| curl-impersonate | 使わない | 2024-07 以降更新が止まり陳腐化 |
| scrcpy | 使わない | Android遠隔操作でありWeb拡散とは無関係 |

## 記事見出しのガイドライン（AI・検索の引用対策）

新規記事では、AIの回答や検索スニペットに引用されやすくするため次を推奨する（既存記事の一括見直しは行わない）。

- h2見出しは読者の疑問文、または結論を含む形にする（例: 「請求書には何を記載すればよいですか？」）
- 各見出しの直下に、要点を1〜2文で先に書き、手順の詳細はその後に続ける
- 事実・数値は一次出典へのリンクと確認日を付け、根拠のない断定をしない（既存の編集方針を優先）
- Q&A節を実際に設けた記事に限り、表示内容と一致するFAQ構造化データを付ける（表示にない質問の追加はしない）

## 計測（KPIとガードレール）

- KPI: Search Console の表示回数・CTR、GA4 の `scroll_depth`、サイト内検索、戻り率（`prompts/04-measure.md` 参照）
- 急激なトラフィックの水増しは買わない・自動化で作らない
- 結果は `STATE.md` の findings に期間・出典・仮説つきで記録する
