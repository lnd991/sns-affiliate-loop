---
layout: post
title: "了解AI翻译的免费额度 — 用字符数、功能、数据处理来比较"
description: "以DeepL免费版、Google Cloud Translation、Azure Translator的官方信息为基础，整理免费额度的字符数、可用功能、计数方式的区别、按自己用途估算是否够用的方法、粘贴之前的数据确认。"
category: ai
translation_key: ai-translation-free-tier
lang: zh-CN
permalink: /zh-cn/2026/12/15/ai-translation-free-tier/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52194.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=ai%20translation%20free%20tier&tag=loopbg-22"
affiliate_advertiser: "Amazon"

---

AI翻译的“可以免费使用”，因服务而内容完全不同。从画面使用的翻译工具按每月字符数和功能划分，API按每月免费份或每小时的上限划分。只比数字，会看漏功能和上限的区别。这里从各公司官方页面可以确认的范围出发，整理免费额度的读法和确认是否够用的步骤。

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="免费额度按字符数、可用功能、数据处理、按用途是否够用的顺序确认">
<defs><marker id="arrow-ai-translation-free-tier" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. 字符数</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arrow-ai-translation-free-tier)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. 可用的功能</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arrow-ai-translation-free-tier)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="14">3. 数据的处理</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arrow-ai-translation-free-tier)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="14">4. 按用途判断</text>
</svg>
<figcaption>不要只凭字符数大小决定，要按顺序确认到功能和数据处理。</figcaption>
</figure>

## 免费额度由“字符数、功能、数据处理”三者决定

免费额度分成字符数、功能、数据处理三部分来看。字符数是按月还是按小时，长时间使用时的表现会不同。即使能做文本翻译，文件翻译、术语表、版式保持也可能是另外的额度。免费版中输入内容的处理可能与付费版不同，所以数据处理比字符数先确认。

## 工具型的免费额度：DeepL免费版

DeepL的价格页面标明，免费版文本翻译每月5万字符，文件翻译每月1次、单文件5MB以内，术语表1个（每个语言对5条），保存的翻译1条。在画面上翻译文章足够用，但不适合每天翻译PDF和Word的用法。文件翻译的次数，是免费版够不够用的分界线。

## API型的免费额度：Google Cloud Translation与Azure Translator

API也有免费份。Google Cloud Translation的价格页面标明，Basic和Advanced都是每月最初50万字符免费，以每月10美元的额度适用。额度是Basic与Advanced的合计，不结转，不适用于已排版文档的翻译。Azure Translator的价格页面标明，免费的F0层每月最多200万字符（标准翻译与自定义翻译训练的合计）免费。不过Microsoft Learn的限制页面记载，F0为每小时200万字符、每个请求所有目标语言合计5万字符。API超过免费额度就会计费，所以先确认卡的登记状况和支出上限的设置。

## 同样的文档，字符数的计数方式也不同

字符数的计数方式也因服务而异。Google按1个字符（码点）计算，包含空白，请求中包含的未翻译字符也在对象内。Azure按目标语言分别计算，例如把3,000字符译成3种语言，就按9,000字符处理。DeepL按每月合计字符数划分。同一份资料，译出的语言数量和有无空白不同，消耗就不同，无法简单比较。

## 用自己的用途估算够不够

先用文字处理软件的字符统计数出常翻资料的字符数，把单次字符数乘以每月次数。1万字的资料每月5次，合计5万字符，与DeepL免费版的月额度同规模。文件翻译在字符数之外还消耗次数的额度。接近上限时，按把请求切短、精简翻译的语言、并用别的服务的顺序应对。把什么交给哪个工具整理在《[AI翻译的分场景使用](/sns-affiliate-loop/zh-cn/2026/12/15/ai-translation-when-to-use/)》中，与AI聊天侧免费额度的区别整理在[了解AI聊天的免费额度](/sns-affiliate-loop/zh-cn/2026/12/15/ai-chat-free-tier/)中。

## 使用免费额度之前确认的数据处理

输入原文的处理，免费版与付费版未必相同。DeepL的对比表中，免费版没有“不用于学习”一项，付费版有。客户名、签约前的资料、人事信息等，粘贴之前确认公司内部规则和隐私政策，必要时替换专有名词。译文的确认步骤整理在[AI翻译文的确认步骤](/sns-affiliate-loop/zh-cn/2026/12/15/ai-translation-review-check/)中。

## 总结

- 免费额度把字符数、功能、数据处理作为一组来看
- DeepL免费版为每月5万字符、文件每月1次，API是Google每月50万字符、Azure的F0每月200万字符
- 字符数的计数方式因服务而异，语言数量和空白会改变消耗
- 从自己资料的字符数和每月次数估算，接近上限就用分割、并用应对
- 机密文档粘贴到免费版之前，确认训练利用的设置和条款

## 参考资料

- DeepL“Pricing”: [页面](https://www.deepl.com/en/pro) (确认日期: 2026-12-15)
- Google Cloud“Cloud Translation pricing”: [页面](https://cloud.google.com/translate/pricing) (确认日期: 2026-12-15)
- Microsoft Learn“Service limits - Translator”: [页面](https://learn.microsoft.com/en-us/azure/ai-services/translator/service-limits) (确认日期: 2026-12-15)
- Microsoft Azure“Azure Translator in Foundry Tools pricing”: [页面](https://azure.microsoft.com/en-us/pricing/details/cognitive-services/translator/) (确认日期: 2026-12-15)
