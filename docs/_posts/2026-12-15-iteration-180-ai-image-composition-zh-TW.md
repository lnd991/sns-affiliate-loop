---
layout: post
title: "在 AI 圖像生成指定構圖的技巧 — 把主角・配置・比例化為文字"
description: "AI 圖像生成無法做出想要的構圖時，依主角的大小、配置、長寬比、視角、想保留的元素，依序指定的思考方式整理。"
category: ai
translation_key: iteration-180-ai-image-composition
lang: zh-TW
permalink: /zh-tw/2026/12/15/iteration-180-ai-image-composition/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-51036.svg
sponsor_unit: "bizair300affiliate: true"
affiliate_link: "https://www.amazon.co.jp/s?k=ai%20image%20composition&tag=loopbg-22"
affiliate_advertiser: "Amazon"

---

用 AI 圖像生成時覺得「主角不在想的位置」「被背景埋沒」，原因不一定是模型的極限。官方文件共同建議的，是把構圖不用氣氛的詞語、而是分成主角・配置・比例・視角等具體資訊來寫。這裡為工作上或製作資料會用到圖像的人，整理指定的順序。本繁體中文版不包含日文版的聯盟行銷連結。

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="構圖的指定依用途與比例、主角與配置、視角與光線、修正的順序進行">
<defs><marker id="arr180" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="150" height="60" rx="10" fill="#312e81"/>
<text x="85" y="82" text-anchor="middle" fill="#ffffff" font-size="15">1. 用途與比例</text>
<path d="M165 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr180)"/>
<rect x="215" y="45" width="150" height="60" rx="10" fill="#312e81"/>
<text x="290" y="82" text-anchor="middle" fill="#ffffff" font-size="15">2. 主角與配置</text>
<path d="M370 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr180)"/>
<rect x="420" y="45" width="150" height="60" rx="10" fill="#312e81"/>
<text x="495" y="82" text-anchor="middle" fill="#ffffff" font-size="15">3. 視角與光線</text>
<path d="M575 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr180)"/>
<rect x="625" y="45" width="150" height="60" rx="10" fill="#312e81"/>
<text x="700" y="82" text-anchor="middle" fill="#ffffff" font-size="15">4. 一次改一處</text>
</svg>
<figcaption>先決定比例再寫主角與配置，最後調整視角，一次只用一個變更來修正。</figcaption>
</figure>

## 構圖分成「主角・配置・比例」來寫

OpenAI 的圖像生成提示詞指南建議，先決定需要的圖像，再描述被攝體、構圖、風格、限制。複雜的要求加上「場面・被攝體・細節・限制」之類的標題，會更容易讀。

| 要素 | 具體要寫的內容 | 例子 |
| --- | --- | --- |
| 主角 | 什麼、在畫面中佔多大 | 桌子中央放筆記型電腦，約畫面的三分之一 |
| 配置 | 什麼放在哪裡 | 人物偏右，窗戶在左後方 |
| 比例 | 輸出的長寬比 | 橫長的 16:9 |
| 視角 | 高度・距離・鏡頭 | 視線高度、相當於 50mm 的近攝 |
| 限制 | 不想放入的東西 | 沒有多餘的文字或標誌 |

## 先決定長寬比

考慮構圖之前，先決定輸出的長寬比。在 Google Cloud 的 Imagen 指南中，說明了正方形（1:1，預設）、4:3、3:4、16:9、9:16 五種。Midjourney 用 `--ar`，OpenAI 的 API 用 `size`（1024x1024、1536x1024、1024x1536 等）指定。自訂尺寸長寬都是 16 的倍數，比例從 1:3 到 3:1。

比例一變，能容納的範圍也變。想做成縱長卻硬塞橫長的構圖，元素會在邊緣被切掉，或主角變小。指定的地方因工具而異，先確認。

## 相機的詞語當作「呈現方式」的線索使用

「俯瞰」「低角度」「微距鏡頭」這樣的詞語，有助於傳達構圖。在 Imagen 的指南中，把相機的遠近（近攝・拉遠）、位置（俯瞰・從下方）、鏡頭（35mm、50mm、魚眼、廣角、微距）、照明整理成項目。

不過，OpenAI 的指南把相機的規格當作「呈現方式的線索」處理，不保證正確的物理模擬。比起數值，意識是近攝還是拉遠、位置高還是低，比較容易運用。

## 指定到主角的朝向・視線・手腳

放置人物或物品時，不只位置，連大小的關係、視線、與物品的互動方式都寫出來。在 OpenAI 指南的例子中，像「放入全身，拍到腳」「俯視攤開的書」「自然地握著把手」一樣，把姿勢與動作具體化。

只寫「桌上放咖啡」，杯子的大小與朝向都無法決定。只補上「前方桌上的白色杯子，杯把在右，後方放著攤開的筆記本」，配置的曖昧就會減少。

## 修正時一次改一處，要保留的也寫出來

生成結果不要想一次定案，把前一張圖像當輸入反覆修正。OpenAI 的指南建議，一次只要求一個變更，每次都重寫想保留的細節。列舉人物的臉、配置、照明等要保留的元素，明確表示「只改 X」。

想避開的元素，訣竅不是用否定的指令，而是直接寫出不想看到的東西。在 Imagen 的指南中，建議像「牆壁、畫框」這樣直白的描述，避免「不要牆」「不要拍到牆」之類的命令語氣。

## 還是崩壞時的重新檢視

OpenAI 的指南作為模型的極限，舉出在對版面敏感的構圖中難以正確放置元素、提高文字的位置與可讀性還不擅長。依下列順序重新檢視，比較容易切分。

- 比例與構圖是否矛盾（是否把橫長的場面硬塞進縱長的比例）
- 是否太貪心放進太多元素（是否一次放入主角、配角、背景、文字）
- 位置的詞語是否曖昧（把「偏右」改成「畫面右側三分之一」）
- 文字或標誌能否用生成後的編輯疊上

日常提示詞的基本是「[寫給 AI 的提示詞前要確認的 6 件事](/sns-affiliate-loop/zh-tw/2026/12/12/ai-prompt-basics-checklist/)」。工作上圖像生成的確認項目是「工作上使用 AI 圖像生成的檢查清單」，權利與安全面也可參考「[安全使用 AI 圖像生成的確認](/sns-affiliate-loop/zh-tw/2026/12/12/ai-image-generation-safety-checklist/)」。

## 總結

- 構圖分成主角、配置、比例、視角、限制來寫
- 先決定長寬比，做成與容納範圍不矛盾的構圖
- 修正時一次只改一處，明示想保留的元素

## 參考資料

- OpenAI「Image prompting」: [頁面](https://developers.openai.com/api/docs/guides/image-prompting) (確認日期: 2026-12-15)
- Google Cloud「Imagen prompt guide」: [頁面](https://cloud.google.com/vertex-ai/generative-ai/docs/image/img-gen-prompt-guide) (確認日期: 2026-12-15)
- Midjourney「Parameter List」: [頁面](https://docs.midjourney.com/hc/en-us/articles/32859204029709-Parameters) (確認日期: 2026-12-15)
- OpenAI「Image generation」: [頁面](https://platform.openai.com/docs/guides/image-generation) (確認日期: 2026-12-15)
