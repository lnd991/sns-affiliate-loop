# SNS 長尺動画（YouTube）台本生成プロンプト

## 用途
公開済みブログ記事から、**YouTube 長尺動画（5〜15 分）** 用のチャプター構成台本を生成する。

---

## 入力
- 記事ファイルパス（`docs/_posts/YYYY-MM-DD-slug.md`）
- 記事の front matter：`title`, `description`, `category`, `tags`, `affiliate_link`, `affiliate_advertiser`, `image`
- 記事本文：全見出し、手順、判断軸、チェックリスト、比較表、参考資料

---

## 出力フォーマット（Markdown）

```markdown
# Long Script: {{title}}

**Platform**: YouTube
**Target Length**: {{target_minutes}} minutes (目安: 文字数 ÷ 300 ≒ 分)
**Article URL**: {{permalink}}?utm_source=youtube&utm_medium=social&utm_campaign={{slug}}&utm_content=description
**Category**: {{category}} (色: {{category_color}})
**Thumbnail Idea**: {{thumbnail_concept}}

---

## Video Structure

### 0:00-0:45 イントロ・フック
> **台詞**: {{intro_text}}
> **画面**: {{intro_visual}}
> **字幕/テロップ**: {{intro_caption}}
> **チャプター**: 0:00 イントロ

### 0:45-1:30 この動画でわかること・対象読者
> **台詞**: {{overview_text}}
> **画面**: 箇条書きスライド（3-5項目）
> **チャプター**: 0:45 この動画でわかること

---

## Main Content (チャプターごとに記事の主要見出しをマッピング)

### {{chapter1_title}} ({{chapter1_start}}-{{chapter1_end}})
> **台詞**: {{chapter1_text}}
> **画面**: {{chapter1_visual}}
> **Bロール/素材**: {{chapter1_broll}}
> **字幕/テロップ**: {{chapter1_caption}}
> **チャプター**: {{chapter1_start}} {{chapter1_title}}

### {{chapter2_title}} ({{chapter2_start}}-{{chapter2_end}})
> **台詞**: {{chapter2_text}}
> **画面**: {{chapter2_visual}}
> **Bロール/素材**: {{chapter2_broll}}
> **字幕/テロップ**: {{chapter2_caption}}
> **チャプター**: {{chapter2_start}} {{chapter2_title}}

### {{chapter3_title}} ({{chapter3_start}}-{{chapter3_end}})
> **台詞**: {{chapter3_text}}
> **画面**: {{chapter3_visual}}
> **Bロール/素材**: {{chapter3_broll}}
> **字幕/テロップ**: {{chapter3_caption}}
> **チャプター**: {{chapter3_start}} {{chapter3_title}}

### {{chapter4_title}} ({{chapter4_start}}-{{chapter4_end}})
> **台詞**: {{chapter4_text}}
> **画面**: {{chapter4_visual}}
> **Bロール/素材**: {{chapter4_broll}}
> **字幕/テロップ**: {{chapter4_caption}}
> **チャプター**: {{chapter4_start}} {{chapter4_title}}

### {{chapter5_title}} ({{chapter5_start}}-{{chapter5_end}})
> **台詞**: {{chapter5_text}}
> **画面**: {{chapter5_visual}}
> **Bロール/素材**: {{chapter5_broll}}
> **字幕/テロップ**: {{chapter5_caption}}
> **チャプター**: {{chapter5_start}} {{chapter5_title}}

---

## まとめ・アクションプラン (最終 1-2 分)
> **台詞**: 「今回のポイントを 3 行でまとめると… / 今日からできる最初の 1 アクションは…」
> **画面**: 3 ポイントスライド＋アクション提示
> **チャプター**: {{summary_start}} まとめ・次のアクション

---

## CTA・エンドスクリーン (最後 30 秒)
> **台詞**: 「詳細なチェックリスト・判断軸・参考資料は概要欄のブログ記事で全部公開しています。チャンネル登録・高評価・コメントで『次のテーマのリクエスト』もお待ちしています」
> **画面**: エンドスクリーン（関連動画 2 本＋登録ボタン＋ブログ記事リンクカード）
> **概要欄テンプレート**: （後述）

---

## 概要欄テンプレート（コピペ用）

{{title}}
{{description}}

🔗 **ブログ記事（全手順・チェックリスト・参考資料）**
{{permalink}}?utm_source=youtube&utm_medium=social&utm_campaign={{slug}}&utm_content=description

📋 **タイムスタンプ**
0:00 イントロ
0:45 この動画でわかること
{{chapter1_start}} {{chapter1_title}}
{{chapter2_start}} {{chapter2_title}}
{{chapter3_start}} {{chapter3_title}}
{{chapter4_start}} {{chapter4_title}}
{{chapter5_start}} {{chapter5_title}}
{{summary_start}} まとめ・次のアクション

🎨 **カテゴリ**: {{category_label}}
🏷️ **タグ**: {{tags}}

📺 **関連動画**
- {{related_video_1}}
- {{related_video_2}}

📱 **SNS・リンク集**
https://lnd991.github.io/sns-affiliate-loop/links/?utm_source=youtube&utm_medium=social&utm_campaign={{slug}}&utm_content=profile

---

# 在宅ワーク #副業 #デスク環境 #PC選び #ライフハック

---

## 制作メモ

### 撮影計画
| シーン | 撮影タイプ | 優先度 | 備考 |
|---|---|---|---|
| デスク全景・環境見せ | 実写（固定カメラ＋スライダー） | 高 | 記事のヒーロー画像 SVG と色合わせ |
| 手元作業・ギア操作 | 実写（トップダウン／手元カメラ） | 高 | チェックリスト実演用 |
| 画面操作・設定画面 | 画面収録（OBS／QuickTime） | 中 | macOS/Windows 両対応なら両方 |
| 比較表・チェックリスト | スライド（Canva/Keynote）→ 画面収録 | 高 | カテゴリカラー適用 |
| Bロール（タイピング・思考・コーヒー） | 実写ストック | 低 | 汎用ストックで補完可 |

### 編集ガイドライン
- **カット割り**: 台詞 1 呼吸ごとにカット、無音区間 0.5 秒以上は詰める
- **テロップ**: 重要キーワード・数値・手順番号は太ゴシックで画面追従
- **チャプター**: 正確なタイムスタンプを概要欄・動画チャプター両方に
- **BGM**: イントロ・アウトロのみ、本編は環境音＋声優先（必要なら極小音量 Lo-fi）
- **カラーグレード**: カテゴリカラーをアクセントに、全体は清潔感のあるナチュラル
- **サムネイル**: 表情＋デスク＋「3つの確認ポイント」等の大きな文字、CTR 意識

### アフィリエイト扱い
- 動画内で特定商品名・価格・URL を**言わない・出さない**
- 「詳細はブログ記事で」「概要欄のリンクから」に集約
- 概要欄のブログ記事 URL に UTM 付与済み
- 記事側で PR 表記・`affiliate_link` 管理済み

---

## 生成ルール（自動化時のガード）

1. **記事の見出し（h2）をチャプターにマッピング**、見出し数が多い場合はグルーピング（5-7 チャプター目安）
2. **チェックリスト・比較表・手順ステップ** を「画面スライド＋実演」構成に変換
3. **目安文字数**: 台詞 1 分 ≒ 300 文字（ゆっくり目）／記事本文文字数 ÷ 300 ≒ 目標分数
4. **台本は `drafts/sns/long-{{slug}}.md` として保存**、Human Gate 通過後制作着手
5. **関連動画提案**: 同カテゴリ・同タグ・直近公開の動画台本から自動ピックアップ
6. **サムネイルコンセプト**: 「表情＋環境＋数字・ベネフィット」の 3 要素で 3 案生成、A/B テスト用