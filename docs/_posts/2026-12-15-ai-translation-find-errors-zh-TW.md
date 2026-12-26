---
layout: post
title: "找出 AI 翻譯的錯誤 — 優先確認反轉、缺漏、數字並與原文核對"
description: "把 AI 翻譯的錯誤分成意義反轉、缺漏、增添、術語偏移、書寫混亂，整理與原文核對找出錯誤的順序，以及找到之後的記錄方式。"
category: ai
translation_key: ai-translation-find-errors
lang: zh-TW
permalink: /zh-tw/2026/12/15/ai-translation-find-errors/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52199.svg
sponsor_unit: "bizair300affiliate: true"
affiliate_link: "https://www.amazon.co.jp/s?k=ai%20translation%20find%20errors&tag=loopbg-22"
affiliate_advertiser: "Amazon"

---

AI 翻譯常回傳文法上自然的句子。但讀起來自然，與正確傳達原文的意思是兩回事。錯誤會以意義反轉、條件漏掉、數字改變等形式悄悄混進來。本文不把譯文從頭到尾平均重讀，而是從容易出錯的地方依序找出並分類。本繁體中文版不包含日文版的聯盟行銷連結。

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="AI 翻譯的錯誤，依先讀危險之處、與原文並列、按種類分類、用別的譯法確認的順序找出">
<defs><marker id="arrfinderrors" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. 從危險處開始</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arrfinderrors)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. 與原文並列</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arrfinderrors)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. 按種類分類</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arrfinderrors)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. 用別譯法確認</text>
</svg>
<figcaption>不要平均地讀全部，而是從容易出錯之處依序與原文對應確認。</figcaption>
</figure>

## 流暢不是正確的證據

AI 翻譯的輸出會把前後的詞接成最像樣的句子，因此即使補進原文沒有的內容，或漏掉條件子句，句子仍然通順自然。讀起來越自然，越容易漏看錯誤。所以不要反覆只讀譯文，把與原文對應的工作分開進行。按用途該由人確認到什麼程度，整理在[AI 翻譯的使用區分](/sns-affiliate-loop/zh-tw/2026/12/15/ai-translation-when-to-use/)中。

## 先決定先看的地方

平均讀全文耗時，還會漏掉重要的錯誤。包含下列元素的句子先做記號，從那裡確認。

- 數字、金額、日期、時間、單位、型號
- 「不做～」「到～為止」「僅限～的情況」等否定與條件
- 人名、公司名、產品名、法令或規格的名稱
- 主語長的句子、被動語態、「這個」「該公司」等指示詞
- 條列的項目數與表格行、欄的對應

Google 翻譯的說明中，備有提示與建議，以及關於可能引起誤解的表現的項目。在掌握基本注意事項之後，決定自己的文件哪裡危險。

## 按種類分類錯誤

MQM 是評估翻譯品質的框架，把錯誤分成 7 個大的分類。其中 Accuracy（正確性）包含：加上原文沒有內容的 Addition（增添）、弄錯意思的 Mistranslation（誤譯）、漏掉資訊的 Omission（缺漏）。不要盲目修改，先標上種類再改，就能一併找出同原因的錯誤。

| 種類 | 譯文中常見的形式 | 找法 |
| --- | --- | --- |
| 意義反轉 | 「不做」變成「做」、「以上」變成「以下」 | 否定、比較、期限的句子與原文逐詞核對 |
| 缺漏 | 但書、條件、條列的 1 個項目消失 | 數原文與譯文的項目數、段落數 |
| 增添 | 原文沒有的說明、數值、主語增加 | 在原文沒有的名詞與數字上畫線 |
| 術語偏移 | 同一個詞變成別的譯法、產品名變成一般名詞 | 決定首次出現的譯法，全文搜尋是否一致 |
| 書寫與體例 | 單位、貨幣、全形半形、表格位置跑掉 | 機械式核對數字前後的單位與符號 |

## 與原文並列確認

一句一句對應，把原文的元素抄進譯文確認。不是以段落而是以句子為單位分開，在原文的名詞、數字、否定上做記號，確認譯文有沒有對應的部分。從譯文回頭對到原文的方向也做同樣的事，就不容易被譯文牽著走。表格對齊行，看空白欄與合計是否一致。找到的錯誤標上分類記錄，之後的再確認會輕鬆。

## 用別的譯法找出弱點

把同一句譯回原語言的回譯，是容易讓意思的偏移浮上檯面的方法。但回譯也會犯同一種弄錯，不能證明正確。終究只當作發現的輔助，最終判斷以原文進行。能固定術語的工具就設定詞彙表，避免同一個詞搖擺。Azure Translator 的文件介紹了保留版面的文件翻譯，以及用翻譯記憶建立自有翻譯系統的 Custom Translator。工具的功能再增加，原文與譯文的核對仍然存在。確認的細部步驟整理在[確認 AI 譯文的步驟](/sns-affiliate-loop/zh-tw/2026/12/15/ai-translation-review-check/)中。

## 總結

- 譯文自然不表示正確。用與原文的對應確認
- 數字、否定、條件、專有名詞、指示詞先看
- 錯誤按「反轉、缺漏、增添、術語、體例」分類記錄
- 回譯只當發現的輔助，最終判斷以原文進行

傳送前的準備可參考「[使用 AI 翻譯前的確認檢查清單](/sns-affiliate-loop/zh-tw/2026/12/12/ai-translation-review-checklist/)」。

延伸閱讀：「找出 AI 會議記錄的錯誤 — 將決定、數字、姓名、否定與原文核對的步驟」

## 參考資料

- MQM Council「The MQM Error Typology」: [頁面](https://themqm.org/mqm-pillars/typology/) (確認日期: 2026-12-15)
- Google Translate 說明: [頁面](https://support.google.com/translate/?hl=ja) (確認日期: 2026-12-15)
- Microsoft Learn「Azure Translator 的文件」: [頁面](https://learn.microsoft.com/ja-jp/azure/ai-services/translator/) (確認日期: 2026-12-15)
