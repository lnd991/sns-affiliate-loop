# Carousel Script: {{title}}

**Platform**: Instagram Carousel / LinkedIn Document / X Thread
**Slide Count**: {{slideCount}} 枚
**Article URL**: {{permalink}}?utm_source={{platform}}&utm_medium=social&utm_campaign={{slug}}&utm_content=feed_caption
**Category**: {{catLabel}} (色: {{catColor}})
**Cover Aspect**: 1:1 (1080x1080) / 4:5 (1080x1350) 対応

---

## Slide Structure
{{slides}}

---

## プラットフォーム別出力調整

| 項目 | Instagram Carousel | LinkedIn Document | X (Twitter) Thread |
|---|---|---|---|
| 枚数 | {{slideCount}} 枚 | {{slideCount+2}}-{{slideCount+5}} ページ (PDF) | {{slideCount}} ツイート |
| 文字量/枚 | 見出し 20 字＋本文 60 字以内 | 見出し 30 字＋本文 120 字 | 140 字以内/ツイート |
| ハッシュタグ | 10-15 個 (投稿文に) | 3-5 個 (投稿文に) | 2-3 個/ツイート |
| リンク | プロフィール誘導のみ | 投稿文に記事 URL 可 | 最初/最後のツイートに URL |
| 保存促進 | 「保存して後で見返す」必須 | 「保存」「シェア」促進 | 「ブックマーク」「リツイート」促進 |

---

## デザインテンプレート仕様（Canva / Figma 共通）

### カラーパレット
```css
/* {{catLabel}} */ --cat-color: {{catColor}}; --cat-bg: {{catColor}}20;
```

### タイポグラフィ
- **見出し**: Noto Sans JP Bold / 48-56pt / 文字色 #111827
- **本文**: Noto Sans JP Regular / 28-32pt / 文字色 #374151
- **チェック項目**: Noto Sans JP Medium / 26pt / 文字色 #374151 + ✅ アイコン
- **カテゴリバッジ**: Noto Sans JP Bold / 20pt / 白文字 / 背景色 = {{catColor}} / 角丸 9999px

### レイアウトグリッド
- **余白**: 上下 120px / 左右 100px (1080x1080 基準)
- **セーフゾーン**: 中央 880x880 以内に主要情報収める
- **ページ番号**: 右下「3/{{slideCount}}」等、小さく配置 (18pt / #9ca3af)

### 素材アセット
- **記事内 SVG**: `scripts/generate-post-svgs.js` で生成済みヒーロー画像・アイコンを流用
- **チェックリスト・表**: 記事本文から切り出し、テンプレートに流し込み
- **実写素材**: `scripts/generate-shotlist.js` で生成したショットリストに基づき撮影・選定

---

## 生成元記事
- **File**: {{file}}
- **Generated**: {{date}}