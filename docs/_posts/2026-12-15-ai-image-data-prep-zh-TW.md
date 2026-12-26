---
layout: post
title: "整理餵給 AI 圖像生成的資料 — 依素材、形式、權利、記錄的順序備齊"
description: "在把參考圖像或素材交給 AI 圖像生成前，整理用途與輸出形式的決定、素材的角色分配、檔案格式與大小的統一、權利與個人資訊的確認、生成記錄的留下方式。"
category: ai
translation_key: ai-image-data-prep
lang: zh-TW
permalink: /zh-tw/2026/12/15/ai-image-data-prep/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52187.svg
sponsor_unit: "bizair300affiliate: true"
affiliate_link: "https://www.amazon.co.jp/s?k=ai%20image%20data%20prep&tag=loopbg-22"
affiliate_advertiser: "Amazon"

---

AI 圖像生成並不是只傳提示詞就結束。編輯既有照片、組合人物或商品的參考圖像等，把手邊素材當作輸入的場面正在增加。素材的名稱與形式凌亂時，會分不清哪張圖是什麼角色，重做的次數就會增加。以下整理在傳送前，把資料分成「用途與輸出、素材的角色、格式與大小、權利與記錄」四部分整理的步驟。本繁體中文版不包含日文版的聯盟行銷連結。

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="整理餵給圖像生成的資料，依用途與輸出、素材的角色、格式與大小、權利與記錄的順序進行">
<defs><marker id="arraidataprep" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. 用途與輸出</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arraidataprep)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. 素材的角色</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arraidataprep)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. 格式與大小</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arraidataprep)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. 權利與記錄</text>
</svg>
<figcaption>先決定用途再選素材，整理好格式後，把權利確認與記錄當作一組完成。</figcaption>
</figure>

## 先決定用途與輸出形式

首先決定圖像要用在哪裡。部落格封面圖、資料插圖、社群貼文、商品去背圖，所需的長寬比與解析度都不同。OpenAI 的圖像生成指南列出的輸出尺寸有 1024x1024（正方形）、1536x1024（橫向）、1024x1536（縱向）等，自訂尺寸的長寬都須為 16 的倍數，比例範圍為 1:3 到 3:1。Google Cloud 的 Imagen 指南也整理了 1:1、4:3、3:4、16:9、9:16 的比例。需要透明背景時選 PNG 或 WebP。該對什麼樣的圖像使用 AI 的判斷，整理在「[AI 圖像生成的使用區分](/sns-affiliate-loop/zh-tw/2026/12/15/ai-image-when-to-use/)」中。

## 把素材依角色分開

參考圖像不要一次全部傳送，逐一決定角色。OpenAI 的提示詞指南建議，以編號與目的（被攝物、風格、服裝、背景等）指定各輸入圖像，並說明如何組合、要把哪個元素移到哪裡。資料夾分成「被攝物」「風格」「背景」「文字」，檔案名稱也放入角色。為避免混入重複或舊版，每個角色只留下最新的 1〜2 張。

| 素材 | 角色範例 | 傳送前的確認 |
| --- | --- | --- |
| 人物照片 | 被攝物、服裝 | 本人同意、背景中入鏡的人 |
| 商品照片 | 形狀、質感 | 型號是否最新、背景 |
| 標誌與文字 | 氛圍、限制 | 使用權、生成後能否疊加 |
| 參考圖像 | 風格、配色 | 來源、可否商用 |

## 統一檔案的格式與大小

交給 AI 前確認格式、像素數、長寬比、檔案大小。OpenAI 的圖像生成指南說明，編輯的輸入為 PNG、JPEG、WebP 等點陣圖像，即使輸出 SVG，輸入也以點陣圖為前提。使用標記（用來指示圈選範圍的透明圖像）時，先製作與原圖同寬高的透明 PNG。原圖與註記圖像各以 16,777,216 像素為上限，註記檔案以 50MB 為上限。遮罩的格式與大小因模型或端點而異，請確認服務規格。需要透明背景時，準備去背後的 PNG，並在輸出後用眼睛確認是否變成不透明。檔案名稱採「日期_用途_角色_連號」，之後與記錄核對較容易。構圖的指定也可參考「[在 AI 圖像生成指定構圖的技巧](/sns-affiliate-loop/zh-tw/2026/12/15/iteration-180-ai-image-composition/)」。

## 確認權利與個人資訊

素材涉及入鏡者的同意與圖像的使用授權。入鏡人物的照片只使用取得本人同意的，原則上不使用從社群或搜尋結果撿來的圖像。客戶的照片、公司機密資料、他人的作品或標誌也一樣，請確認公司內部規則與服務條款。個人資訊的處理，可在日本個人資訊保護委員會的「個人資料保護法等」確認。照片會殘留拍攝地點或日期時間等附帶資訊，因此從要傳送的副本中移除不需要的資訊，原始檔案另外保管。使用雲端時，也確認是否為不用於訓練的設定以及保存期間。匿名化的步驟整理在「把資料交給 AI 前的匿名化檢查清單」中。

## 留下生成的記錄

要減少重做，就留下傳了什麼、產出了什麼。比較之前，先把代表性的提示詞、參考圖像、輸出保存為基準，之後就容易比較差異。比較時，統一提示詞、參考圖像、尺寸、品質、輸出形式，逐一改變條件。表格記錄日期、用途、模型名稱、提示詞、參考圖像的檔名與來源、長寬比、輸出檔名、採用理由。想重現相同輸出時，在官方文件確認 seed 等亂數設定能否使用（是否支援因服務而異）。

## 總結

- 先決定用途與輸出形式（比例、尺寸、透明）
- 參考圖像依角色分開，只留最新的 1〜2 張
- 確認格式、像素、大小的限制，保全原始檔案
- 人物、權利、個人資訊的確認與生成記錄一起留下

## 參考資料

- OpenAI「圖像提示」: [頁面](https://developers.openai.com/api/docs/guides/image-prompting) (確認日期: 2026-12-15)
- OpenAI「圖像生成」: [頁面](https://developers.openai.com/api/docs/guides/image-generation) (確認日期: 2026-12-15)
- Google Cloud「Imagen 提示指南」: [頁面](https://cloud.google.com/vertex-ai/generative-ai/docs/image/img-gen-prompt-guide) (確認日期: 2026-12-15)
- 日本個人資訊保護委員會「個人資料保護法等」: [頁面](https://www.ppc.go.jp/personalinfo/) (確認日期: 2026-12-15)
