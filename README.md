# SNS Affiliate Loop

SNSアフィリエイト経由で収益を得るためのループエンジニアリング実装。

## 設計の要点

- **目的(レベル0)**: SNS経由でアフィリエイトCV(クリック→購入)を継続的に発生させる。
- **内側ループ**: Research → Brief → Draft → Review → Publish → Measure → Improve
  - フィードバックループ。計測結果を次期コンテンツに反映する。
- **外側メタループ**: スケジュール実行 → `STATE.md` 読み取り → 実行 → 状態更新 → 次回。

## 現在のPhase / Lレベル

- **Phase 2(現行)**: L2 — 人間承認つき公開ループ。
  - 生成ドラフトの確認→承認→公開(SNS API)。
  - Phase 1(L1)は2026/12にIteration #1/#2を実施済み。
- **Phase 3(予定)**: L3 — 計測後に限定範囲で無人公開。

## セットアップ手順(今後のステップ)

1. SNSプラットフォーム(X / Instagram / 等)とアフィリエイトネットワーク・商品を確定する。
2. `.github/workflows/sns-affiliate-content-loop.yml` の cron 間隔を調整する。
3. Anthropic APIキーをGitHub Secretsに登録する(claude-code-action用)。
4. `STATE.md` にニッチ・KPI・目標を記載する。

## Phase 1(L1): 週次アフィリエイト下書きリサーチループ(2026/12 実施済み)

- トリガー: GitHub Actions cron(週次) / 手動実行
- 自律範囲: Research → Brief → Draft → Review → 保存
- 公開: しない
- 実施: Iteration #1 → `drafts/20261201-first-iteration.md` / Iteration #2 → `drafts/iteration-002-concrete-draft.md`

## Phase 2(L2): 人間承認つき公開ループ(現行)

- 自律範囲: Research → Brief → Draft → Review → **Human Gate(公開承認)** → Publish → Measure → Improve
- 公開: 人間承認を経て GitHub Pages(静的 Blog/SEO)で公開。(選択B: SNS不使用ルート・無料)
- 実装: GitHub Actionsでdraft/reviewまで実行。Publishは `scripts/publish.sh`(Content API経由)として実装済み。`PUBLISH_MOCK` 既定 `true`(dry-run)、実公開は `PUBLISH_MOCK=false`。
- **承認フロー(実装済み)**: ドラフト生成ジョブ完了後、承認用GitHub Issueを自動作成。Issue Close(タイトル `Human Gate: Publish Approval — <draft>`)で `human-gate-publish` ジョブが発火し、承認後にPublishへ。

## Phase 3(L3): 限定範囲で無人公開

- 計測後に限定範囲で無人公開する。

### AI完全自動モード(実装済み設計)

- `workflow_dispatch` 実行時に `auto_publish: true` を指定すると、`auto-publish` ジョブが発火する。
- 自動公開の条件:
  1. AI Reviewが **PASS** であること(ドラフトの「## Review」判定)。
  2. ドラフト名が `allowlist`(許可リスト)に含まれること。
- 許可リストの現行値(決定): `iteration-003-phase2-concrete-draft.md`(AI Review PASS)。
- 条件を満たせば → 自動Publish(GitHub Pages, Blog/SEO) → Measure → Improve と完全自動で回る。
- 条件を満たさない場合(FAIL / 許可リスト外)は自動Publishせず、Human Gate(Issue Close)フローに戻る。

### 公開方式: GitHub Pages(静的・無料)

外部API・認証情報・サーバー費用は不要。`scripts/publish.sh` がドラフトを Jekyll 記事として `docs/_posts/` に書き出し、commit & push する。GitHub Pages が `docs/` から自動ビルドする。

1. リポジトリを **public** にする(無料プランで Pages を使う条件)。
2. Settings → Pages → Source: **Deploy from a branch** → Branch: `main` / Folder: **`/docs`** → Save。
3. 数分後、`https://lnd991.github.io/sns-affiliate-loop/` で公開される。
4. 記事の追加は `workflow_dispatch`(`auto_publish: true`, `allowlist: <draft>`)またはローカルで `PUBLISH_MOCK=false bash scripts/publish.sh --draft <draft>`。

- 記事URL: `/YYYY/MM/DD/<slug>/`
- 出力先の変更は `PUBLISH_STATIC_DIR`(既定 `docs`)、日付は `PUBLISH_DATE` で上書き可。

### 収益導線とPR表記

- ドラフトに `アフィリエイトリンク: <url>` を書くと、`publish.sh` が
  - 記事末尾に CTA(`rel="sponsored"`, `data-affiliate="1"`)を出力
  - front matter に `affiliate: true` を付与 → 記事冒頭にPR表記を自動表示
- 提携前はリンク行を書かなければ、PR表記もCTAも出ない(プレースホルダー不要)。

### アクセス解析(Measure)

1. GA4 でプロパティを作成し、測定ID(`G-XXXXXXXXXX`)を取得する。
2. `docs/_config.yml` の `analytics.ga4_id` に設定して push する(空ならタグは出力されない)。
3. アフィリエイトリンクのクリックは `affiliate_click` イベントとして送信される。
4. 計測手順: GA4 → レポート → エンゲージメント → イベント で `affiliate_click` の件数と、ページ別の表示回数を確認し、`STATE.md` の `metrics` に記録する。
### Publishの安全装置(scripts/publish.sh)

- `PUBLISH_MOCK=true`(既定)では**書き込みもcommitもしない**(内容を表示するだけ)。
- ドラフトに `[..プレースホルダー..]` / `TODO` / `TBD` が残っている場合は**公開を拒否**(`ALLOW_PLACEHOLDER=true` で上書き)。
- 差分が無い場合はコミットせず正常終了(再実行しても安全)。
