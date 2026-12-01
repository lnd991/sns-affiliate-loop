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
- 公開: 人間承認を経てコンテンツ公開API(Blog/SEO)で公開。(選択B: SNS不使用ルート)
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
- 条件を満たせば → 自動Publish(コンテンツ公開API経由, Blog/SEO) → Measure → Improve と完全自動で回る。
- 条件を満たさない場合(FAIL / 許可リスト外)は自動Publishせず、Human Gate(Issue Close)フローに戻る。

### 実運用手順(WordPress REST API)

前提: WordPressサイトで **アプリケーションパスワード** を発行済みであること(ユーザー → プロフィール → アプリケーションパスワード)。

1. GitHub Secretsに以下を登録する:
   - `PUBLISH_API_URL`: サイトURL(例 `https://example.com`)。`/wp-json/wp/v2/posts` まで含めても可。
   - `PUBLISH_API_USER`: WordPressのログインユーザー名。
   - `PUBLISH_API_TOKEN`: 発行したアプリケーションパスワード。
2. ワークフローは `PUBLISH_MOCK=false` で実公開する。既定の投稿ステータスは `publish`(`PUBLISH_STATUS=draft` で下書き止め)。
3. GitHub Actionsで `workflow_dispatch` を実行し、以下を指定する:
   - `auto_publish`: `true`
   - `allowlist`: `iteration-003-phase2-concrete-draft.md`
4. `auto-publish` ジョブがAI Review PASS + allowlistを通過 → Real Publish → Measure → Improve を実行する。
5. 失敗時(FAIL / 許可リスト外 / allowlist空)は自動公開せず、Human Gate(Issue Close)フローに戻る。

### Publishの安全装置(scripts/publish.sh)

- `PUBLISH_MOCK=true`(既定)では外部通信せず終了。
- ドラフトに `[..プレースホルダー..]` / `TODO` / `TBD` が残っている場合は**公開を拒否**(`ALLOW_PLACEHOLDER=true` で上書き)。
- HTTP 401/403/404 は明示的にエラー終了し、原因別メッセージを出す。
