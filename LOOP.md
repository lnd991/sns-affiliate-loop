# Loop: SNSアフィリエイト収益エージェント

> **ループエンジニアリング**に基づく、SNSアフィリエイト向けコンテンツループ。
> 「AIに毎回プロンプトを打つ」運用から、「エージェントが自らループを回し続ける仕組み」へ移行する設計。

## 目的(レベル0)

SNS経由でアフィリエイトリンク経由の収益を得る。

- **ゴール(レベル0)**: 継続的なアフィリエイトCV(クリック→購入)が起きている状態。
- **達成条件**: 「投稿 → 計測 → 改善」のフィードバックループが回り続ける状態。

## Phase 1: L1 — 週次アフィリエイト下書きリサーチループ(2026-12 実施済み)

- **トリガー**: GitHub Actions cron(週次) / 手動実行
- **自律範囲**: Research → Brief → Draft → Review → 保存
- **公開**: **しない**(L1)
- **人間関与**: 生成ドラフトの確認 → 公開判断(L2への昇格はここから)

### 実施記録

- Iteration #1: 調査・ドラフト・PASS → `drafts/20261201-first-iteration.md`
- Iteration #2: 具体ドラフト → `drafts/iteration-002-concrete-draft.md`

## Phase 2(現在): L2 — 人間承認つき公開ループ

- **トリガー**: GitHub Actions cron(週次) / 手動実行 / Content API
- **自律範囲**: Research → Brief → Draft → Review → **Human Gate(公開承認)** → Publish → Measure → Improve
- **公開**: **人間承認を経て GitHub Pages(静的 Blog/SEO)へ公開**。(選択B: SNS不使用ルート・無料)
- **人間関与**: ドラフト確認・承認(ゲート)。承認後にPublishへ。

### 実装状況(2026-12 時点)

- Phase 2ワークフロー(`.github/workflows/sns-affiliate-content-loop.yml`)の draft/review ステージ実装済み。
- Publishステップは `scripts/publish.sh`(Content API / Blog・SEO型)として実装済み。`PUBLISH_MOCK` 既定 `true`、実公開は `PUBLISH_MOCK=false`。Human Gateを経て公開する構成。

## ループ構造

### 内側ループ(1コンテンツ/商品ライフサイクル) — フィードバックループ

1. **調査(Research)**: アフィリエイト商品・トレンド・ニッチの調査。成果は `Findings` に記録。
2. **企画(Brief)**: 調査結果からコンテンツの方向性とアフィリエイトリンク候補を決定。
3. **生成(Draft)**: SNS(post)ごとの投稿文ドラフトを作成。
4. **検証(Review)**: 品質ゲート(事実確認・規約遵守・リンク妥当性)。失敗なら生成し直し。
5. **公開(Publish)**: `docs/_posts/` に記事を書き出し commit & push(GitHub Pages がビルド)。**人間ゲート**(L3ではAI Review PASS + allowlistで自動)。
6. **計測(Measure)**: KPI収集(インプレッション / クリック / CV)。
7. **改善(Improve)**: 分析結果を次期コンテンツの企画へフィードバック。

### 外側メタループ(本ループの自動化)

- トリガー: スケジュール(GitHub Actions cron) / イベント / 手動実行
- 状態: `STATE.md`
- ループ終了時に「どこまでやったか」を `STATE.md` に書き残す(セッション忘却対策)。
- 次ループは `STATE.md` を読み、継続する。

## Lレベル(段階的自動化)

| L | 内容 | 現在 |
|---|---|---|
| L1 | 報告・下書きまで自律(公開なし) | Phase 1(完了) |
| L2 | 下書き生成〜検証まで自律。**公開は人間承認**。 | **◯ Phase 2(現在)** |
| L3 | 限定範囲を無人で回す(低リスク商品等) | Phase 3 |

## 状態管理

- `STATE.md`: 目的・Phase/Lレベル・状態・Findings・KPI・次アクション。

## 検証の二段構え

- 生成と検証を別エージェントに分離する(生成AIが自分の宿題を採点して甘くなる問題の対策)。

## 制約・予算

- トークン予算/ループ、1ループあたりの対象数。

## エスカレーション(人間ゲート)

- 公開可否・予算超過・暴走時は人間へ。

### Human Gate 承認フロー(実装済み)

- ドラフト生成ジョブ完了後、承認用GitHub Issueを自動作成(`Human Gate: Publish Approval — <draft>`)。
- 人間がIssueをClose(承認)すると、`human-gate-publish` ジョブが発火。
- 承認後: Publish → Measure → Improve へ。IssueのClose判定をもってHuman Gate通過とする。
