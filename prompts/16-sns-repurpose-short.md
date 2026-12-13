# SNS 短尺動画・リール台本生成プロンプト

## 用途
公開済みブログ記事（`docs/_posts/` の Markdown）から、**TikTok / Instagram Reels / YouTube Shorts** 用の 15〜60 秒ショート動画台本を生成する。

---

## 入力
- 記事ファイルパス（`docs/_posts/YYYY-MM-DD-slug.md`）
- 記事の front matter：`title`, `description`, `category`, `tags`, `affiliate_link`, `affiliate_advertiser`
- 記事本文：見出し構造、チェックリスト、参考資料

---

## 出力フォーマット（Markdown）

```markdown
# Short Script: {{title}}

**Platform**: TikTok / Reels / Shorts (共通台本、プラットフォーム別微調整あり)
**Target Length**: 30-45 seconds (約 120-180 文字/秒 → 60-90 文字 × 3-5 カット)
**Article URL**: {{permalink}}?utm_source={{platform}}&utm_medium=social&utm_campaign={{slug}}&utm_content={{placement}}
**Category**: {{category}} (色: {{category_color}})
**Tags**: {{tags}}

---

## Hook (0-3秒) — 必ず冒頭で「得られるベネフィット」を宣言
> **台詞/テキスト**: {{hook_text}}
> **画面**: {{hook_visual}}
> **字幕**: {{hook_caption}}

## Body (3-30秒) — 3〜5 カットで「判断軸・手順・失敗回避」を提示
### Cut 1
> **台詞/テキスト**: {{cut1_text}}
> **画面**: {{cut1_visual}}
> **字幕**: {{cut1_caption}}
> **Bロール/素材**: {{cut1_broll}}

### Cut 2
> **台詞/テキスト**: {{cut2_text}}
> **画面**: {{cut2_visual}}
> **字幕**: {{cut2_caption}}
> **Bロール/素材**: {{cut2_broll}}

### Cut 3
> **台詞/テキスト**: {{cut3_text}}
> **画面**: {{cut3_visual}}
> **字幕**: {{cut3_caption}}
> **Bロール/素材**: {{cut3_broll}}

### Cut 4 (optional)
> **台詞/テキスト**: {{cut4_text}}
> **画面**: {{cut4_visual}}
> **字幕**: {{cut4_caption}}
> **Bロール/素材**: {{cut4_broll}}

### Cut 5 (optional)
> **台詞/テキスト**: {{cut5_text}}
> **画面**: {{cut5_visual}}
> **字幕**: {{cut5_caption}}
> **Bロール/素材**: {{cut5_broll}}

## CTA (最後 3-5秒) — プロフィールリンク誘導固定
> **台詞/テキスト**: 「詳細はプロフィールのリンクから／ブログで全手順公開中」
> **画面**: 記事サムネイル or /links/ ページ画面録画
> **字幕**: 「プロフィールリンク 👉 詳細チェック」
> **固定コメント用**: 「全手順・判断軸・チェックリストはブログで👇 #在宅ワーク #副業 #デスク環境」

---

## 制作メモ
- **撮影優先度**: 実写（手元・デスク全景）> 記事内 SVG/画像 > ストック映像
- **文字起こし・字幕**: 全台詞に字幕必須（音声オフ視聴対応）
- **アスペクト比**: 9:16 (1080x1920)
- **フォント**: Noto Sans JP / 太ゴシック、白文字＋黒縁取り
- **カテゴリカラー帯**: 上部または下部に 4px ライン（desk青/device紫/network橙/learn緑/business赤/ai水色）
- **BGM**: 著作権フリー・低音控えめ・声優先
- **アフィリエイト言及**: 動画内で特定商品名は出さない（「詳細はブログで」に集約）

---

## プラットフォーム別微調整

| 項目 | TikTok | Instagram Reels | YouTube Shorts |
|---|---|---|---|
| ハッシュタグ | #在宅ワーク #副業 #デスク環境 #ライフハック #おすすめ | #在宅ワーク #副業 #デスク環境 #ガジェット #暮らし | #在宅ワーク #副業 #デスク環境 #PC #HowTo |
| キャプション長 | 150 字以内（最初 2 行でフック） | 200 字以内＋ハッシュタグ 10-15 個 | 100 字以内＋関連動画誘導 |
| 固定コメント | 必須（記事 URL 短縮不可・UTM 付きフル） | 不要（プロフィールリンク誘導） | 不要（概要欄・ピン留めコメントで対応） |
| 投稿時間帯 | 19-22時 / 12-13時 | 19-21時 / 7-9時 | 18-21時 / 12-13時 |

---

## 生成ルール（自動化時のガード）

1. **記事の `category` に応じた色・アイコン・キーワードを自動適用**
2. **チェックリスト・手順・比較表がある記事を優先**（「3つの確認ポイント」「失敗しない選び方」等）
3. **`affiliate_link` あり記事は CTA で「ブログで詳細」に誘導**、動画内で商品名・価格・リンクを出さない
4. **参考資料 URL・確認日は台本に含めない**（ブログ記事で完結）
5. **台本は `drafts/sns/short-{{slug}}.md` として保存**、Human Gate 通過後制作着手
6. **同一記事から複数台本生成可**（「導入編」「応用編」「失敗談編」等）、`drafts/sns/short-{{slug}}-v2.md` 等で管理