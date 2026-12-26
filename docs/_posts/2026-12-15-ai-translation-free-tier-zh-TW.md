---
layout: post
title: "掌握 AI 翻譯的免費額度 — 以字數、功能、資料處理來比較"
description: "以 DeepL 免費版、Google Cloud Translation、Azure Translator 的官方資訊為基礎，整理免費額度的字數、可用功能、計數方式的差異、估算自己的用途是否足夠的方法，以及貼上前資料的確認。"
category: ai
translation_key: ai-translation-free-tier
lang: zh-TW
permalink: /zh-tw/2026/12/15/ai-translation-free-tier/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52194.svg
sponsor_unit: "bizair300affiliate: true"
affiliate_link: "https://www.amazon.co.jp/s?k=ai%20translation%20free%20tier&tag=loopbg-22"
affiliate_advertiser: "Amazon"

---

AI 翻譯「可以免費使用」這句話，內容因服務而完全不同。從畫面使用的翻譯工具以每月字數與功能為界，API 則以每月免費量或每小時上限為界。只比較數字，會漏掉功能與上限的差異。本文以各公司官方頁面可確認的範圍為基礎，整理免費額度的解讀方式與確認是否足夠的步驟。本繁體中文版不包含日文版的聯盟行銷連結。

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="免費額度依字數、可用功能、資料處理、按用途判斷是否足夠的順序確認">
<defs><marker id="arrow-ai-translation-free-tier" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. 字數</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arrow-ai-translation-free-tier)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. 可用功能</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arrow-ai-translation-free-tier)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="14">3. 資料處理</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arrow-ai-translation-free-tier)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="14">4. 按用途判斷</text>
</svg>
<figcaption>不要只以字數大小決定，依功能與資料處理的順序確認。</figcaption>
</figure>

## 免費額度由「字數、功能、資料處理」三項決定

免費額度分成字數、功能、資料處理三項來看。字數是按月還是按小時計，長時間使用時的行為就會不同。即使能做文字翻譯，檔案翻譯、詞彙表、版面保持常是另外的額度。免費版的輸入內容處理可能與付費版不同，因此資料的處理比字數更先確認。

## 工具型的免費額度：DeepL 免費版

DeepL 的費用頁面載明，免費版文字翻譯每月 5 萬字，檔案翻譯每月 1 次且每個檔案 5MB 以內，詞彙表 1 個（每個語言對 5 個項目），保存譯文 1 筆。在畫面上翻譯文章足夠，但不適合每天翻譯 PDF 或 Word 的用法。檔案翻譯的次數，是免費版夠不夠用的分界。

## API 型的免費額度：Google Cloud Translation 與 Azure Translator

API 也有免費量。Google Cloud Translation 的費用頁面載明，Basic 與 Advanced 都是每月最初 50 萬字免費，以每月 10 美元的額度形式適用。額度是 Basic 與 Advanced 合併計算，不遞延，也不適用於已排版文件的翻譯。Azure Translator 的費用頁面載明，免費的 F0 層每月 200 萬字以內（標準翻譯與自訂翻譯訓練的組合）免費。但 Microsoft Learn 的限制頁面記載，F0 為每小時 200 萬字，每個請求合計所有目標語言 5 萬字。API 超過免費額度就會計費，因此先確認信用卡的登錄狀態與支出上限的設定。

## 同一份文件的字數計算方式也不同

字數的計算方式也因服務而異。Google 以包含空白在內的每個字元（code point）計算，請求中包含的未翻譯字元也算在內。Azure 按目標語言計算，例如 3,000 字翻成 3 個語言，會當作 9,000 字。DeepL 以每月合計字數為界。即使是同一份資料，譯出的語言數與空白的有無都會改變消耗量，無法單純比較。

## 估算自己的用途夠不夠

先用文書處理軟體的字數顯示，數出常翻譯的資料字數，把每次的字數乘上每月的次數。1 萬字的資料每月 5 次就是合計 5 萬字，與 DeepL 免費版的月額度同規模。檔案翻譯除了字數，也消耗次數的額度。接近上限時，依「把委託切短、縮小翻譯的語言、併用其他服務」的順序處理。把什麼交給哪個工具整理在[AI 翻譯的使用區分](/sns-affiliate-loop/zh-tw/2026/12/15/ai-translation-when-to-use/)，與 AI 聊天端免費額度的差異整理在「[掌握 AI 聊天的免費額度](/sns-affiliate-loop/zh-tw/2026/12/15/ai-chat-free-tier/)」。

## 使用免費額度前確認的資料處理

輸入原文的處理，免費版與付費版不一定相同。DeepL 的比較表顯示，免費版沒有「不用於訓練」的項目，付費方案則有。客戶名稱、簽約前的資料、人事資訊等，貼上前確認公司內規則與隱私權政策，必要時置換專有名詞。譯文的確認步驟整理在[確認 AI 譯文的步驟](/sns-affiliate-loop/zh-tw/2026/12/15/ai-translation-review-check/)中。

## 總結

- 免費額度把字數、功能、資料處理當成一組來看
- DeepL 免費版每月 5 萬字、檔案每月 1 次；API 是 Google 每月 50 萬字、Azure 的 F0 每月 200 萬字
- 字數的計算方式因服務而異，譯出的語言數與空白會改變消耗量
- 從自己資料的字數與每月次數估算，接近上限就用拆分與併用處理
- 機密文件貼到免費版之前，確認訓練利用的設定與條款

## 參考資料

- DeepL「Pricing」: [頁面](https://www.deepl.com/en/pro) (確認日期: 2026-12-15)
- Google Cloud「Cloud Translation pricing」: [頁面](https://cloud.google.com/translate/pricing) (確認日期: 2026-12-15)
- Microsoft Learn「Service limits - Translator」: [頁面](https://learn.microsoft.com/en-us/azure/ai-services/translator/service-limits) (確認日期: 2026-12-15)
- Microsoft Azure「Azure Translator in Foundry Tools pricing」: [頁面](https://azure.microsoft.com/en-us/pricing/details/cognitive-services/translator/) (確認日期: 2026-12-15)
