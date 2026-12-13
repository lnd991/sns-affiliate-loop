# SNS カルーセル・静止画投稿台本生成プロンプト

## 用途
公開済みブログ記事から、**Instagram フィード投稿（カルーセル 5-10 枚） / LinkedIn ドキュメント投稿 / X (Twitter) スレッド** 用のスライド構成を生成する。

---

## 入力
- 記事ファイルパス（`docs/_posts/YYYY-MM-DD-slug.md`）
- 記事の front matter：`title`, `description`, `category`, `tags`, `image`
- 記事本文：見出し、チェックリスト、比較表、判断軸、手順ステップ

---

## 出力フォーマット（Markdown）

```markdown
# Carousel Script: {{title}}

**Platform**: Instagram Carousel / LinkedIn Document / X Thread
**Slide Count**: {{slide_count}} 枚 (5-10 推奨)
**Article URL**: {{permalink}}?utm_source={{platform}}&utm_medium=social&utm_campaign={{slug}}&utm_content=feed_caption
**Category**: {{category}} (色: {{category_color}})
**Cover Aspect**: 1:1 (1080x1080) / 4:5 (1080x1350) 対応

---

## Slide Structure

### Slide 1: Cover (カバー・サムネイル)
> **見出し**: {{cover_headline}}
> **サブテキスト**: {{cover_subtext}}
> **ビジュアル指定**: {{cover_visual}}
> **カテゴリバッジ**: {{category_label}} ({{category_color}})
> **CTA**: 「保存して後で見返す 👉」 / 「右へスワイプで全手順」

### Slide 2: Problem / Hook (共感・課題提示)
> **見出し**: {{slide2_headline}}
> **本文**: {{slide2_body}}
> **ビジュアル**: {{slide2_visual}}
> **データ/根拠**: {{slide2_evidence}} (あれば)

### Slide 3: Solution Overview (全体像・3-5 ステップ)
> **見出し**: 「{{solution_title}}」
> **ステップ一覧**:
> 1. {{step1}}
> 2. {{step2}}
> 3. {{step3}}
> 4. {{step4}} (optional)
> 5. {{step5}} (optional)
> **ビジュアル**: フローチャート / アイコン並べ / 番号付きボックス

### Slide 4-n: Detail Slides (各ステップ深掘り・判断軸・チェックリスト)
> **Slide {{n}}: {{detail_title}}**
> **見出し**: {{detail_headline}}
> **本文**: {{detail_body}} (箇条書き 3-5 項目、文字は最小限)
> **判断軸/チェック項目**:
> - ✅ {{check1}}
> - ✅ {{check2}}
> - ✅ {{check3}}
> **ビジュアル**: {{detail_visual}} (図解・表・実写・SVG切り出し)
> **カテゴリ色アクセント**: 上部 4px ライン or 左バー

### Last Slide: CTA + Profile Link
> **見出し**: 「全チェックリスト・判断軸・参考資料はブログで」
> **本文**: 「プロフィールのリンク 👉 @loop_blog / リンクインバイオから詳細へ」
> **ビジュアル**: 記事サムネイル画像 or /links/ ページスクショ
> **ハンドル表示**: @loop_blog / #在宅ワーク #副業 #デスク環境
> **CTAボタン風**: 「ブログで読む →」

---

## プラットフォーム別出力調整

| 項目 | Instagram Carousel | LinkedIn Document | X (Twitter) Thread |
|---|---|---|---|
| 枚数 | 5-10 枚 | 8-15 ページ (PDF) | 5-12 ツイート |
| 文字量/枚 | 見出し 20 字＋本文 60 字以内 | 見出し 30 字＋本文 120 字 | 140 字以内/ツイート |
| ハッシュタグ | 10-15 個 (投稿文に) | 3-5 個 (投稿文に) | 2-3 個/ツイート |
| リンク | プロフィール誘導のみ | 投稿文に記事 URL 可 | 最初/最後のツイートに URL |
| 保存促進 | 「保存して後で見返す」必須 | 「保存」「シェア」促進 | 「ブックマーク」「リツイート」促進 |

---

## デザインテンプレート仕様（Canva / Figma 共通）

### カラーパレット（カテゴリ別）
```css
/* desk: デスク環境 */ --cat-color: #3b82f6; --cat-bg: #eff6ff;
/* device: PC・機器 */ --cat-color: #a855f7; --cat-bg: #faf5ff;
/* network: 回線・通信 */ --cat-color: #f97316; --cat-bg: #fff7ed;
/* learn: 学び・スキル */ --cat-color: #22c55e; --cat-bg: #f0fdf4;
/* business: 実務・事業 */ --cat-color: #ef4444; --cat-bg: #fef2f2;
/* ai: AI活用 */ --cat-color: #06b6d4; --cat-bg: #ecfeff;
```

### タイポグラフィ
- **見出し**: Noto Sans JP Bold / 48-56pt / 文字色 #111827
- **本文**: Noto Sans JP Regular / 28-32pt / 文字色 #374151
- **チェック項目**: Noto Sans JP Medium / 26pt / 文字色 #374151 + ✅ アイコン
- **カテゴリバッジ**: Noto Sans JP Bold / 20pt / 白文字 / 背景色 = カテゴリ色 / 角丸 9999px

### レイアウトグリッド
- **余白**: 上下 120px / 左右 100px (1080x1080 基準)
- **セーフゾーン**: 中央 880x880 以内に主要情報収める (プロフィールアイコン・キャプション被り回避)
- **ページ番号**: 右下「3/7」等、小さく配置 (18pt / #9ca3af)

### 素材アセット
- **記事内 SVG**: `scripts/generate-post-svgs.js` で生成済みヒーロー画像・アイコンを流用
- **チェックリスト・表**: 記事本文から切り出し、テンプレートに流し込み
- **実写素材**: `scripts/generate-shotlist.js` で生成したショットリストに基づき撮影・選定

---

## 生成ルール（自動化時のガード）

1. **記事の `category` → カラーパレット自動適用**
2. **チェックリスト・比較表・判断軸** を優先的にスライド化（文字情報を「確認アクション」に変換）
3. **スライド枚数**: 見出し数 + 2 (カバー＋CTA) = 7-10 枚目安、最大 12 枚
4. **文字詰め込み禁止**: 1 スライド 1 メッセージ、視認性最優先
5. **台本は `drafts/sns/carousel-{{slug}}.md` として保存**
6. **同一記事から複数バリエーション可**: 「初心者向け簡易版」「上級者向け深掘り版」「失敗回避特化版」