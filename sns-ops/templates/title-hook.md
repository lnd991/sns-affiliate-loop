# タイトル/冒頭テンプレート（3パターン）

SNS投稿のタイトルは、次の3パターンを**同じプラットフォームで連続させない**ように使います。1日1本ずつ、3日で一巡します。

| `titlePattern` | 表示名 | 生成されるタイトル | 必須の裏付け |
|---|---|---|---|
| `failure-avoidance` | 失敗回避型 | `{{problem}}。{{failure}}を避けるには` | `problem` と `failure` |
| `specific` | 数字/具体型 | `{{problem}}｜{{specifics.join('・')}}など{{specifics.length}}点を確認` | 記事に書かれている `specifics` が2件以上。件数はリストの長さだけを使う |
| `question-conclusion` | 質問/結論型 | `{{problem}}？｜{{conclusion}}` | `problem` と `conclusion`、疑問符 |

どの型も、**短い状況描写（`problem`）から始める**。数字は実際に扱う項目数と一致する場合だけ使う。

## hook（冒頭）のルール

- **2秒で読める短い一文**にする。目安は40文字以内。
- 短い状況描写から入る。例:「配線をまとめたのに、まだ邪魔。見直す場所はここ」「デスクライト、明るさだけで選ぶと困ること」。
- 文末の句読点は1つまで。`。！？` を2つ以上使わない。
- 詳細（失敗の内容・確認手順・結論）は `detail` として後半に回す。
- 数字や断定は、記事本文で裏付けられる場合だけ使う。

## 入力フィールド

```json
{
  "titlePattern": "failure-avoidance",
  "problem": "読者が今困っていること",
  "failure": "確認を怠ると起きがちな失敗",
  "conclusion": "先に何をすればよいか",
  "specifics": ["記事に書かれている具体項目1", "具体項目2"],
  "hook": "2秒で読める短い一文。",
  "selection_reason": "この記事・プラットフォームを選んだ理由",
  "intent": "高"
}
```

- `specifics` は `specific` パターンのときだけ必須（2件以上）。
- `intent` は `高` / `中` / `低`。
- `selection_reason` は空にしない。
- Xは今回の対象外。既存の `@LndStickam` アカウントは使わない。
