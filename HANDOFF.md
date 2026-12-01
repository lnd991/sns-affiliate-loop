# HANDOFF — 次セッション引き継ぎ

- 作成日: 2026-12-01
- loop_id: sns-affiliate-content-engine
- 目的(レベル0): アフィリエイト経由の収益獲得
- 採用ルート: **SNS不使用 / Blog・SEO型(選択B)**

## 1. 実装済み(コードとして存在する)

| 領域 | 実体 | 状態 |
|---|---|---|
| ループ定義 | `LOOP.md` | 更新済み(Content API前提に修正) |
| 状態管理 | `STATE.md` | 更新済み(blockers追記) |
| ドラフト | `drafts/iteration-00{1,2,3}*.md` | #3が現行対象 |
| Publish | `scripts/publish.sh` | 実装済み。Mock既定ON / 実公開は `PUBLISH_MOCK=false` |
| ワークフロー | `.github/workflows/sns-affiliate-content-loop.yml` | 3ジョブ: `draft` / `human-gate-publish` / `auto-publish` |
| Runbook | `README.md` 実運用手順 | 修正済み(GitHub Pages 手順) |

### 2026-12-01 に修正したバグ(重要)

1. `auto-publish` の発火条件が `github.event.inputs.auto_publish == true`(boolean比較)で、**入力は文字列のため永久にfalse**。`== 'true'` に修正。
2. `allowlist` が空だと**チェックを素通りして任意ドラフトを自動公開**していた。空は即エラーに変更。
3. `auto-publish` が「最新ドラフト」を選び、allowlist指定ファイルと無関係に公開しうる問題。**allowlist内の実在ファイルを選択**するよう変更。
4. `human-gate-publish` が**任意のIssue Closeで発火**し、最新ドラフトを公開していた。タイトル `Human Gate: Publish Approval` 前方一致 + タイトルからドラフト名を解決するよう変更。
5. `publish.sh` が常に `"status": "draft"` を送信(実公開にならない)。既定 `publish`(=`PUBLISH_STATUS` で変更可)に修正。
6. `publish.sh` がHTTPエラーを無視していた。ステータスコード検証を追加。
7. `publish.sh` がプレースホルダー入りドラフトを実公開しうる状態だった。**`[..プレースホルダー..]` / TODO / TBD を検出したら既定で拒否**(`ALLOW_PLACEHOLDER=true` で上書き)。

## 2. ブロッカー(実運用を止めている実体)

1. **リポジトリが private**。GitHub Pages を無料で使うには **public 化** が必要。
2. **Pages 未設定**。Settings → Pages → Source: `main` / `/docs` の設定が必要。
3. **ドラフトが公開可能な状態ではない**。`drafts/iteration-003-phase2-concrete-draft.md` は
   - アフィリエイトリンク: `[アフィリエイトリンクプレースホルダー]`
   - ニッチ: 「グッズ系(ハードコア/日常)」で**未確定**
   - 本文は「SNSでアフィリエイト収益を上げるには…」というメタ的な文章で、商品記事ではない
   → このまま公開するとプレースホルダー記事が公開される。`publish.sh` は既定でこれを拒否する。
4. **Human Gate承認の記録が無い**。Issue Close による承認が存在しないため、L2の承認済み状態ではない。

## 3. 次セッションの開始手順(推奨順)

### Step 0 — 公開先(決定済み: GitHub Pages / 静的・無料)
- `docs/` を Jekyll サイトとして構成済み(`_config.yml` / `_layouts/post.html` / `index.html` / `_posts/`)。
- 公開スクリプトは `docs/_posts/YYYY-MM-DD-<slug>.md` を書き出し、commit & push する。
- 認証情報・外部API・サーバー費用は不要。

### Step 1 — リポジトリ化(完了)
- `lnd991/sns-affiliate-loop` に push 済み(`main`)。

### Step 2 — Pages 有効化
1. リポジトリを public 化(Settings → General → Danger Zone → Change visibility)
2. Settings → Pages → Source: **Deploy from a branch** → `main` / `/docs` → Save
3. `https://lnd991.github.io/sns-affiliate-loop/` を確認

### Step 3 — ドラフトを公開可能にする(人間 + 生成)
- `drafts/iteration-003-phase2-concrete-draft.md` の
  - ニッチ/商品を確定
  - 実アフィリエイトリンクを挿入
  - 本文を実際の商品記事に書き換え
- `## Review` の `判定: **PASS**` を再確認。

### Step 4 — dry-runで配線確認
- `PUBLISH_MOCK=true`(既定)で `publish.sh` を実行し、生成されるタイトル/本文/出力先を確認。
- または `workflow_dispatch(auto_publish=false)` で draft/review が通ることを確認。

### Step 5 — 実公開
- `workflow_dispatch`:
  - `auto_publish: true`
  - `allowlist: iteration-003-phase2-concrete-draft.md`
- 期待: gate PASS → `docs/_posts/` に記事生成 → commit & push → Pages が数分で反映
- または手元で: `PUBLISH_MOCK=false bash scripts/publish.sh --draft drafts/iteration-003-phase2-concrete-draft.md`

### Step 6 — Measure → Improve
- `prompts/04-measure.md` に従いKPI(CTR/クリック)を収集し `STATE.md` の `metrics` を更新。

## 4. 未解決の設計メモ

- `LOOP.md` の名称・目的文は「SNS」のままだが、実体はBlog/SEOルート。名称統一は未実施(意図的に据え置き)。
- ワークフローのcronは毎週月曜09:00 UTCのサンプルのまま(`TODO` コメントあり)。
- `draft` ジョブの `anthropics/claude-code-action@v1` は `ANTHROPIC_API_KEY` 等のSecret前提。未登録。
- `publish.sh` の本文抽出は `本文: ` 1行のみ。複数行記事には未対応(必要なら抽出ロジック拡張)。
- `publish.sh` は `grep -oP`(GNU grep)依存。ubuntuランナーでは可、macOSローカルでは不可。

## 5. 現在のPhase/Status

- Phase: 2 / L2(ドラフト) — Phase 3の自動公開機構は実装済みだが**未実行**
- Status: `draft_pending`(承認未了・ドラフト未完成)
- 結論: **「実運用トリガー待機」ではなく「前提3件の解消待ち」**。public化 → Pages設定 → ドラフト完成 が必要。
- 注: `ANTHROPIC_API_KEY` 未登録のため `draft` ジョブ(cron/dispatchでの自動生成)はまだ動かない。公開だけなら不要。
