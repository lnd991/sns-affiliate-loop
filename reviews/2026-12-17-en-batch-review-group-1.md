# Group 1 英語版 独立レビュー（2026-12-17）

- 対象: `R:\Temp\opencode\en_group_1.md` に列挙された15本（`docs/_posts/2026-12-15-<slug>.md` と `-en.md`）
- 判定方法:
  - front matter は原文と機械照合（category / translation_key / date / image の一致、lang: en、permalink、affiliate 系・utm_campaign・sns_links の不在）。
  - 本文・表・リスト・まとめ・図（インラインSVG）・参考資料は原文と1本ずつ読み比べ。
  - 内部リンクはパケットの KEEP / DROP 指定と英語版を照合。
  - 日本語残存は CJK 文字の有無で機械確認。
- 全体所見:
  - 15本すべてで front matter・permalink・参考資料（`## References`、URL完全一致、`(checked: YYYY-MM-DD)`）・SVG のマークアップ/id/座標・日本語残存なし、は問題なし。
  - 80〜90%の英語版に共通する冒頭の一文「This English edition does not carry the Japanese edition's affiliate link.」は原文にない追加だが、リポジトリ全体で通例化している定型（500本中149本に存在）であり、アフィリエイト非掲載の説明として妥当なため減点対象にしない。
  - 主要な不備は内部リンク漏れ。KEEP 指定のリンクがプレーンテキストになっている記事が多い。

## 判定一覧

| # | 記事 | 判定 |
| --- | --- | --- |
| 1 | ai-chat-free-tier | **PASS** |
| 2 | ai-chat-when-to-use | **PASS** |
| 3 | ai-image-data-prep | **FAIL** |
| 4 | ai-image-find-errors | **PASS** |
| 5 | ai-image-free-tier | **FAIL** |
| 6 | ai-image-safety-check | **FAIL** |
| 7 | ai-image-verify-output | **FAIL** |
| 8 | ai-image-when-to-use | **FAIL** |
| 9 | ai-minutes-data-prep | **FAIL** |
| 10 | ai-minutes-free-tier | **FAIL** |
| 11 | ai-minutes-safety-check | **FAIL** |
| 12 | ai-minutes-when-to-use | **FAIL** |
| 13 | ai-translation-data-prep | **FAIL** |
| 14 | ai-translation-find-errors | **FAIL** |
| 15 | ai-translation-free-tier | **FAIL** |

合計: **3本 PASS / 12本 FAIL**

## 記事ごとの確認内容

1. **ai-chat-free-tier: PASS**
   - front matter 全項目一致、lang: en、permalink `/en/2026/12/15/ai-chat-free-tier/`、affiliate 系なし。
   - 本文の節・表・まとめ・参考資料3件すべて一致。SVG の aria-label・<text>・figcaption は英訳され、id `arrfree52191` と座標は保持。
   - 内部リンク: KEEP 3件（ai-chat-when-to-use / ai-image-free-tier / ai-minutes-free-tier）すべて指定URLどおり。DROP 3件はプレーンテキスト。
   - 日本語残存なし。

2. **ai-chat-when-to-use: PASS**
   - front matter 一致、permalink 正しい、affiliate 系なし。節・まとめ・参考資料4件一致。
   - SVG 英訳・構造保持。
   - 内部リンク: KEEP 2件（ai-image-when-to-use / ai-minutes-when-to-use）あり。DROP 4件はプレーンテキスト。
   - 日本語残存なし。

3. **ai-image-data-prep: FAIL（内部リンク）**
   - front matter・本文・表・SVG・参考資料4件は問題なし。日本語残存なし。
   - 問題: KEEP 指定の内部リンクが2件ともプレーンテキストになっている（英語版本文に `/sns-affiliate-loop/` リンクが0件）。
     - `/sns-affiliate-loop/en/2026/12/15/ai-image-when-to-use/`（「Using AI image generation for the right jobs」）
     - `/sns-affiliate-loop/en/2026/12/15/iteration-180-ai-image-composition/`（「tips on directing composition in AI image generation」）
   - DROP 1件（ai-data-anonymization-checklist）はプレーンテキストで正しい。
   - 再レビュー（2026-12-17）: **PASS**（KEEP 2件が指定URLどおり。余計なリンクなし。DROP はプレーンテキストのまま）

4. **ai-image-find-errors: PASS**
   - front matter 一致、permalink 正しい、affiliate 系なし。節・表・まとめ・参考資料3件一致。
   - SVG 英訳・構造保持。
   - 内部リンク: KEEP 4件（ai-image-when-to-use / iteration-180-ai-image-composition / ai-image-verify-output / ai-translation-find-errors）すべて指定URLどおり。DROP 2件はプレーンテキスト。
   - 日本語残存なし。

5. **ai-image-free-tier: FAIL（内部リンク）**
   - front matter・本文・表・SVG・参考資料3件は問題なし。日本語残存なし。
   - 問題: KEEP 2件がプレーンテキスト。
     - `/sns-affiliate-loop/en/2026/12/15/ai-chat-free-tier/`（「Understanding AI chat free tiers」）
     - `/sns-affiliate-loop/en/2026/12/15/ai-image-when-to-use/`（「Using AI image generation for the right jobs」）
   - KEEP の ai-translation-free-tier はリンク済み。DROP 2件はプレーンテキストで正しい。
   - 再レビュー（2026-12-17）: **PASS**（KEEP 3件が指定URLどおり。余計なリンクなし。DROP はプレーンテキストのまま）

6. **ai-image-safety-check: FAIL（内部リンク）**
   - front matter・表・SVG・まとめ・参考資料4件は問題なし。日本語残存なし。
   - 問題: KEEP 2件がプレーンテキスト。
     - `/sns-affiliate-loop/en/2026/12/15/ai-image-data-prep/`（「Organizing data before AI image generation」）
     - `/sns-affiliate-loop/en/2026/12/15/ai-image-when-to-use/`（「Using AI image generation for the right jobs」）
   - KEEP の ai-translation-safety-check / ai-minutes-safety-check はリンク済み。DROP 1件はプレーンテキストで正しい。
   - 再レビュー（2026-12-17）: **PASS**（KEEP 4件が指定URLどおり。余計なリンクなし。DROP はプレーンテキストのまま）

7. **ai-image-verify-output: FAIL（内部リンク）**
   - front matter・本文・表・SVG・まとめ・参考資料4件は問題なし。日本語残存なし。
   - 問題: KEEP 3件がプレーンテキスト。
     - `/sns-affiliate-loop/en/2026/12/15/ai-image-when-to-use/`
     - `/sns-affiliate-loop/en/2026/12/15/ai-image-safety-check/`
     - `/sns-affiliate-loop/en/2026/12/15/iteration-180-ai-image-composition/`
   - KEEP の ai-image-find-errors / ai-translation-verify-output はリンク済み。DROP 1件はプレーンテキストで正しい。
   - 再レビュー（2026-12-17）: **PASS**（KEEP 5件が指定URLどおり。余計なリンクなし。DROP はプレーンテキストのまま）

8. **ai-image-when-to-use: FAIL（内部リンク）**
   - front matter・本文・表・SVG・まとめ・参考資料4件は問題なし。日本語残存なし。
   - 問題: KEEP 1件がプレーンテキスト。
     - `/sns-affiliate-loop/en/2026/12/15/iteration-180-ai-image-composition/`（「Tips for directing composition in AI image generation」）
   - DROP 4件はプレーンテキストで正しい。
   - 再レビュー（2026-12-17）: **PASS**（KEEP 1件が指定URLどおり。余計なリンクなし。DROP はプレーンテキストのまま）

9. **ai-minutes-data-prep: FAIL（内部リンク）**
   - front matter・本文・表・SVG・まとめ・参考資料4件は問題なし。日本語残存なし。
   - 問題: KEEP 1件がプレーンテキスト。
     - `/sns-affiliate-loop/en/2026/12/15/ai-minutes-when-to-use/`（「Using AI minutes for the right meetings」）
   - KEEP の ai-translation-data-prep はリンク済み。DROP 2件はプレーンテキストで正しい。
   - 再レビュー（2026-12-17）: **PASS**（KEEP 2件が指定URLどおり。余計なリンクなし。DROP はプレーンテキストのまま）

10. **ai-minutes-free-tier: FAIL（内部リンク）**
    - front matter・本文・表・SVG・まとめ・参考資料4件は問題なし。日本語残存なし。
    - 問題: KEEP 3件がすべてプレーンテキスト（英語版本文に内部リンク0件）。
      - `/sns-affiliate-loop/en/2026/12/15/ai-chat-free-tier/`
      - `/sns-affiliate-loop/en/2026/12/15/ai-minutes-data-prep/`
      - `/sns-affiliate-loop/en/2026/12/15/ai-minutes-when-to-use/`
    - 再レビュー（2026-12-17）: **PASS**（KEEP 3件が指定URLどおり。余計なリンクなし）

11. **ai-minutes-safety-check: FAIL（内部リンク）**
    - front matter・本文・表・SVG・まとめ・参考資料4件は問題なし。日本語残存なし。
    - 問題: KEEP 2件がプレーンテキスト。
      - `/sns-affiliate-loop/en/2026/12/15/ai-minutes-when-to-use/`
      - `/sns-affiliate-loop/en/2026/12/15/ai-minutes-data-prep/`
    - DROP 2件はプレーンテキストで正しい。
    - 再レビュー（2026-12-17）: **PASS**（KEEP 2件が指定URLどおり。余計なリンクなし。DROP はプレーンテキストのまま）

12. **ai-minutes-when-to-use: FAIL（内部リンク）**
    - front matter・本文・表・SVG・まとめ・参考資料4件は問題なし。日本語残存なし。
    - 問題: KEEP 1件がプレーンテキスト。
      - `/sns-affiliate-loop/en/2026/12/11/minutes-checklist/`（「Checking minutes before introducing them」）
    - KEEP の ai-translation-when-to-use はリンク済み。DROP 2件はプレーンテキストで正しい。
    - 再レビュー（2026-12-17）: **PASS**（KEEP 2件が指定URLどおり。余計なリンクなし。DROP はプレーンテキストのまま）

13. **ai-translation-data-prep: FAIL（内部リンク）**
    - front matter・本文・表・SVG・まとめ・参考資料4件は問題なし。日本語残存なし。
    - 問題: KEEP 2件がプレーンテキスト。
      - `/sns-affiliate-loop/en/2026/12/15/ai-translation-when-to-use/`
      - `/sns-affiliate-loop/en/2026/12/15/ai-translation-review-check/`
    - DROP 1件はプレーンテキストで正しい。
    - 再レビュー（2026-12-17）: **PASS**（KEEP 2件が指定URLどおり。余計なリンクなし。DROP はプレーンテキストのまま）

14. **ai-translation-find-errors: FAIL（内部リンク）**
    - front matter・本文・表・SVG・まとめ・参考資料3件は問題なし。日本語残存なし。
    - 問題: KEEP 3件がすべてプレーンテキスト（英語版本文に内部リンク0件）。
      - `/sns-affiliate-loop/en/2026/12/15/ai-translation-when-to-use/`
      - `/sns-affiliate-loop/en/2026/12/15/ai-translation-review-check/`
      - `/sns-affiliate-loop/en/2026/12/12/ai-translation-review-checklist/`
    - DROP 1件はプレーンテキストで正しい。
    - 再レビュー（2026-12-17）: **PASS**（KEEP 3件が指定URLどおり。余計なリンクなし。DROP はプレーンテキストのまま）

15. **ai-translation-free-tier: FAIL（内部リンク）**
    - front matter・本文・SVG・まとめ・参考資料4件は問題なし。日本語残存なし。
    - 問題: KEEP 3件がすべてプレーンテキスト（英語版本文に内部リンク0件）。
      - `/sns-affiliate-loop/en/2026/12/15/ai-translation-when-to-use/`
      - `/sns-affiliate-loop/en/2026/12/15/ai-chat-free-tier/`
      - `/sns-affiliate-loop/en/2026/12/15/ai-translation-review-check/`
    - 再レビュー（2026-12-17）: **PASS**（KEEP 3件が指定URLどおり。余計なリンクなし）
