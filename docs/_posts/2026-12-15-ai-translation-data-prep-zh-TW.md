---
layout: post
title: "整理交給 AI 翻譯的資料 — 整齊原文、術語、符號的步驟"
description: "整理把原文交給 AI 翻譯前的手續：先決定目的、去除不必要的元素、把句子切短、守住詞彙表與插入符號。"
category: ai
translation_key: ai-translation-data-prep
lang: zh-TW
permalink: /zh-tw/2026/12/15/ai-translation-data-prep/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52189.svg
sponsor_unit: "bizair300affiliate: true"
affiliate_link: "https://www.amazon.co.jp/s?k=ai%20translation%20data%20prep&tag=loopbg-22"
affiliate_advertiser: "Amazon"

---

AI 翻譯的結果不自然時，原因往往不只在譯文，也在交出去的原文。只要把原文切短整理、決定術語、守住符號的位置，譯文的確認就會輕鬆許多。以下整理交給 AI 翻譯前的整理步驟。本繁體中文版不包含日文版的聯盟行銷連結。

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="交給 AI 翻譯的資料，依目的、原文、術語、符號的順序整理">
<defs><marker id="arrow-ai-translation-data-prep" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. 目的</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arrow-ai-translation-data-prep)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. 原文</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arrow-ai-translation-data-prep)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. 術語</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arrow-ai-translation-data-prep)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. 符號</text>
</svg>
<figcaption>不要把原文直接交出去，依目的、原文、術語、符號的順序整理。</figcaption>
</figure>

## 先決定目的與讀者

用一句話寫下「為了什麼而翻譯」。只是自己讀資料，大意就夠；要寄給客戶的郵件或公開的說明文，就需要能直接使用的正確性。公司內部與對客戶，補充說明的方式也不同。文體、日期與貨幣的寫法、要不要翻譯拿不準的商品名稱，在這個階段決定就能減少修改。按用途選擇工具的方式整理在[AI 翻譯的使用區分](/sns-affiliate-loop/zh-tw/2026/12/15/ai-translation-when-to-use/)中。

## 從原文去掉不必翻譯的東西

從 PDF 或網頁複製的原文，混雜頁碼、頁首、目錄、廣告、腳注殘留、OCR 誤判等不必翻譯的元素。放著不管，大量短片段會被翻譯，本文的連貫就變得難懂。只摘出本文，把段落中途的換行接起來，把擠在一行的多個段落分開。表格逐格確認，合併儲存格與空白欄做記號。圖的圖說與表的標題，與本文分開處理。

## 一句切短，一段一個主題

句子越長、主語越常省略、指示詞越多，AI 翻譯越容易誤讀。一句話有兩個以上的話題時，在意義的切分點分開。「不做～」的條件與「A 的情況是 B」的對應關係，分開後仍要能接起來。「這個」「那個」「該公司」換成具體的名稱。一個段落只放一個主題，步驟改成條列。標題不與本文混在一起，獨立成短句，譯文也能保住結構。

## 先建立詞彙表與書寫規則

專有名詞與業務用語在翻譯前決定。Cloud Translation 的詞彙表是讓領域特有用語一致翻譯的辭典，適合單詞或少於 5 個詞的短表現。檔案可用 TSV、CSV、TMX，TSV/CSV 不含標題列，語言在登錄時指定。預設區分大小寫。DeepL 的詞彙表也能登錄 TSV/CSV 的雙語對照，大小與單一項目的長度有上限。Azure Translator 的文件翻譯也支援 CSV、XLIFF、TSV 的詞彙表。放入商品名、公司名、職稱、不翻譯的縮寫，敬稱與日期格式、單位的寫法也彙整成另一張表。

## 不要弄壞插入符號與格式

格式與符號是譯文中容易消失或跑位的部分。HTML 的標籤、Markdown 的符號、插入變數（{name} 等）、URL、電子郵件地址、程式碼、檔案名稱不是翻譯對象。包含時，先置換成唯一的暫用代碼（token）再翻譯，譯完後還原最可靠。暫用代碼使用不會出現在本文中的字串，並留下對照表。表格對齊欄位順序，也確認換行符號與文字編碼（UTF-8）。

## 送出前的檢查清單

送出前，從上到下確認下列項目。

| 確認位置 | 常見的崩壞 | 送出前的處理 |
| --- | --- | --- |
| 姓名、聯絡方式、客戶名稱 | 個人資料或機密留在原文 | 置換、刪除，並確認服務端的處理 |
| 標題與換行 | 段落中途被切斷 | 回到段落單位，分開標題 |
| 術語 | 同一個詞出現不同的譯法 | 放進詞彙表，決定翻與不翻 |
| 符號與變數 | 標籤或 { } 消失 | 置換成唯一的暫用代碼，譯後還原 |
| 數字、日期、單位 | 位數分隔或格式改變 | 決定格式，譯後與原文核對 |

日本個人資料保護委員會也發布了關於使用生成式 AI 服務的提醒。包含姓名或聯絡方式的原文，送出前確認服務端的處理方式，必要時去除或置換。也請確認檔案名稱、建立者、修訂紀錄、隱藏的列與欄。

## 總結

- 決定目的與讀者，縮小翻譯的範圍
- 去掉不必翻譯的元素，一句切短，一段一個主題
- 先建立詞彙表與書寫規則，插入符號用暫用代碼保護
- 送出前確認個人資料，譯後與原文並列確認

交給 AI 前一般的資料整理可參考「整理交給 AI 聊天的資料」，譯文的確認可參考[確認 AI 譯文的步驟](/sns-affiliate-loop/zh-tw/2026/12/15/ai-translation-review-check/)。

## 參考資料

- 日本個人資料保護委員會「關於使用生成式 AI 服務的提醒等」: [頁面](https://www.ppc.go.jp/news/careful_information/230602_AI_utilize_alert) (確認日期: 2026-12-15)
- Google Cloud「Creating and using glossaries (Advanced)」: [頁面](https://cloud.google.com/translate/docs/advanced/glossary) (確認日期: 2026-12-15)
- Microsoft Learn「What is Azure Translator document translation?」: [頁面](https://learn.microsoft.com/en-us/azure/ai-services/translator/document-translation/overview) (確認日期: 2026-12-15)
- DeepL「Create a glossary」: [頁面](https://developers.deepl.com/docs/api-reference/glossaries) (確認日期: 2026-12-15)
