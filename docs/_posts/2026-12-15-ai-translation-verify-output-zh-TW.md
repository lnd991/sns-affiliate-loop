---
layout: post
title: "驗證 AI 翻譯的輸出 — 從合格基準與錯誤分類開始的評估步驟"
description: "先決定 AI 翻譯的譯文能容忍到什麼程度，分類並計數錯誤，備齊樣本的選法與記錄方式，讓每次都能以相同條件比較的手續。"
category: ai
translation_key: ai-translation-verify-output
lang: zh-TW
permalink: /zh-tw/2026/12/15/ai-translation-verify-output/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52179.svg
sponsor_unit: "bizair300affiliate: true"
affiliate_link: "https://www.amazon.co.jp/s?k=ai%20translation%20verify%20output&tag=loopbg-22"
affiliate_advertiser: "Amazon"

---

AI 翻譯的譯文，即使看起來自然，也可能意義反轉或漏掉一個數字。反過來，即使措辭稍微口語，只要讀者能理解並正確行動就夠了。因此不要問「看起來好不好」，而是先決定每個用途的合格基準，分類並計數錯誤，做成每次都能以相同步驟比較的形式。本繁體中文版不包含日文版的聯盟行銷連結。

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="AI 翻譯的驗證，依決定基準、分類錯誤、確認樣本、記錄比較的順序進行">
<defs><marker id="arr-ai-translation-verify-output" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. 決定基準</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-ai-translation-verify-output)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. 分類錯誤</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-ai-translation-verify-output)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. 樣本確認</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-ai-translation-verify-output)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. 記錄比較</text>
</svg>
<figcaption>驗證從基準開始，記錄數出的錯誤與條件，下次用同一把尺比較。</figcaption>
</figure>

## 先決定「合格」的基準

先決定評估的基準。誰讀這份文件、弄錯會發生什麼、允許到什麼程度的錯誤，在看譯文之前先用文字寫下。契約、醫療、安全相關的文件，一個重大錯誤就不合格；說明郵件則輕微錯誤到幾件為止，像這樣畫出界線。基準之後才決定，界線就會跟著譯文的印象移動。原文的交付方式整理在「[使用 AI 翻譯前的確認檢查清單](/sns-affiliate-loop/zh-tw/2026/12/12/ai-translation-review-checklist/)」。

## 分類並計數錯誤

只記錄「有些地方怪怪的」，下次就無法比較。MQM 的錯誤類型，由術語、正確性、語言慣例（流暢度）、樣式、在地慣例、對讀者的適配、設計與標記 7 個大的維度構成。配合用途縮小項目，每次使用相同的項目。正確性寫成「缺漏、增添、誤譯」，術語寫成「與指定的譯法不同」這樣，附上簡短的症狀。同一處疊多個錯誤，件數會膨脹，取最重的一個。原文本身可疑時，與譯文的錯誤分開，放到另一欄。

| 維度 | 看的例子 | 容易漏看的點 |
| --- | --- | --- |
| 正確性 | 否定的反轉、條件的缺漏、主語弄錯 | 因為讀得流暢，意思的偏移不顯眼 |
| 術語 | 產品名、職稱、業務用語的譯法不一致 | 被換成近義詞，看起來像別的東西 |
| 在地慣例 | 日期、貨幣、地址、單位的格式 | 原樣留下原文的格式 |
| 設計與標記 | 標題、表格的行、連結、Markdown 符號 | 只貼譯文，結構壞掉 |

## 讀全文，還是抽樣本

MQM 的指導方針說明，全文評估最安全，但基於費用多採抽樣評估。抽法有隨機與分層。分層時，意識風險的偏移來選：標題或開頭、表格、圖說、腳注、機器翻譯原樣的區間等。記錄抽法與範圍，下次也用相同條件。每次讀不同的地方，就無法區分是改善了，還是本來就簡單。

## 數字、專有名詞、結構機械式核對

在人讀之前，先做完固定的核對。把原文與譯文的數字並列，看金額、日期、型號、比例是否一致。URL、程式碼、產品名是否在譯文中變化，也用搜尋確認。標題的數量、表格的行與欄、條列的項目數也數一數。表格數值的驗算，可直接使用「驗算 AI 製作表格數值的步驟」。這個階段的錯誤當作「機械檢查」，與人的評估分開記錄，就能分開檢視譯文的品質與作業的品質。

## 以能比較的形式記錄

一次評估中，留下模型名稱與版本、日期、提示詞、詞彙表與樣式指定、原文、譯文、判定者、各錯誤的分類與嚴重度、合格與否。修改詞彙表或樣式規則時，用同一個測試集重新翻譯，比較前後。DeepL 的 API 能用詞彙表固定譯法，用樣式規則指定日期、數字、標點的格式，用翻譯記憶重複利用已核可的譯文。改了設定後，變好的地方與變壞的地方都看，再決定是否採用。要重新翻譯還是手動修正，也按錯誤的種類區分。術語交給詞彙表，文體手動修正，意思崩壞的區間改變條件重新翻譯。

## 常見的陷阱

- 被流暢度帶著走，漏看意思的錯誤
- 讓 AI 替自己的譯文評分，把結果直接當合格
- 只以回譯後句子相似為依據
- 每次更換測試集，無法比較改善

最後像[確認 AI 譯文的步驟](/sns-affiliate-loop/zh-tw/2026/12/15/ai-translation-review-check/)一樣，把原文與譯文並列收尾。

## 總結

- 合格基準在看譯文之前決定
- 錯誤用相同的分類與嚴重度計數
- 樣本記錄抽法，每次相同條件
- 數字與結構機械式核對，與人的評估分開留存
- 改了設定就用同一個測試集比較前後

## 參考資料

- MQM Council「The MQM Error Typology」: [頁面](https://themqm.org/mqm-pillars/typology/) (確認日期: 2026-12-15)
- MQM Council「Sampling」: [頁面](https://themqm.org/guidance/sampling/) (確認日期: 2026-12-15)
- 日本翻譯聯盟「翻譯品質評估指導方針」: [頁面](https://www.jtf.jp/tips/translation_quality_guidelines) (確認日期: 2026-12-15)
- DeepL「Customize」: [頁面](https://developers.deepl.com/docs/customize/overview.md) (確認日期: 2026-12-15)
