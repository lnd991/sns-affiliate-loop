---
layout: post
title: "交给AI翻译的数据整理 — 整理原文、术语、符号的步骤"
description: "在把原文交给AI翻译之前，汇总先决定目的、去除不需要的要素、把句子切短、遵守术语表和占位符的整理步骤。"
category: ai
translation_key: ai-translation-data-prep
lang: zh-CN
permalink: /zh-cn/2026/12/15/ai-translation-data-prep/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52189.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=ai%20translation%20data%20prep&tag=loopbg-22"
affiliate_advertiser: "Amazon"

---

AI翻译的结果不自然时，原因往往不只在译文，也常常在交出去的原文。只要把原文整理得短一些、定好术语、守住符号的位置，译文的确认就会轻松。这里汇总交给AI翻译之前的整理步骤。

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="交给AI翻译的数据按目的、原文、术语、符号的顺序整理">
<defs><marker id="arrow-ai-translation-data-prep" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. 目的</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arrow-ai-translation-data-prep)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. 原文</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arrow-ai-translation-data-prep)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. 术语</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arrow-ai-translation-data-prep)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. 符号</text>
</svg>
<figcaption>不要把原文原样交出去，而要按目的、原文、术语、符号的顺序整理。</figcaption>
</figure>

## 先决定目的与读者

用一句话写下“为了什么而翻译”。只是读资料的话，大意就够；要发给客户的邮件或公开的说明文，就需要能直接使用的精确度。面向内部和面向客户，说明的补充方式不同。文体、日期和货币的写法、要不要翻译拿不准的商品名，也在这一个阶段决定，可以减少修改。按用途选择工具的方法整理在《[AI翻译的分场景使用](/sns-affiliate-loop/zh-cn/2026/12/15/ai-translation-when-to-use/)》中。

## 从原文中去掉不必翻译的东西

从PDF或网页复制的原文中，混着页码、页眉、目录、广告、脚注的残片、OCR的误识别等不需要翻译的要素。留着这些，大量短片段会被翻译，本文的连贯会变得难懂。只抽出本文，把段落中途的换行接起来，把挤在一行里的多个段落分开。表格逐个单元格确认，合并单元格和空栏做好标记。图的说明文字和表的标题与本文分开处理。

## 一句切短，一段一个主题

AI翻译中，句子越长、主语省略越多、指示词越多，越容易读错。一句话里含两个以上话题的话，就在意思的断点处分开。“不做～”这样的条件和“A的情况下是B”的对应关系，分开之后也要保持连贯。把“这”“那”“该公司”替换成具体的名称。一段只放一个主题，步骤写成条列。标题不与本文混排，写成独立的短句，译文中的结构也能保留。

## 先做术语表和表记规则

专有名词和业务用语在翻译之前决定。Cloud Translation的术语表是把领域特有的用语统一翻译的词典，适合1个词或不足5个词的短表达。文件可用TSV、CSV、TMX，TSV/CSV没有表头行，语言在注册时指定。默认区分大小写。DeepL的术语表也能登记TSV/CSV的对译，大小和单个条目的长度有上限。Azure Translator的文档翻译也支持CSV、XLIFF、TSV的术语表。放入商品名、公司名、职务、不翻译的缩略语，敬称和日期的形式、单位的表记也汇总成另一张表。

## 不要破坏占位符与格式

格式和符号是译文中容易消失或移动的部分。HTML的标签、Markdown的符号、占位变量（{name} 等）、URL、邮箱地址、代码、文件名不是翻译的对象。包含时，替换成一意的临时标记（token）再翻译，译后还原回原样最可靠。临时标记要用本文中不会出现的字符串，并保留对照表。表格对齐列的顺序，也确认换行码和字符编码（UTF-8）。

## 发送前的检查清单

发送前，从上到下确认以下项目。

| 确认位置 | 常见的走样 | 交付前的处理 |
| --- | --- | --- |
| 姓名、联系方式、客户名 | 个人信息或机密残留在原文中 | 替换、删除，并确认服务侧的处理 |
| 标题、换行 | 段落中途被切断 | 还原为段落单位，分开标题 |
| 术语 | 同一个词译成不同说法 | 放入术语表，决定译与不译 |
| 符号、变量 | 标签和 { } 消失 | 替换为一意的临时标记，译后还原 |
| 数字、日期、单位 | 千分位或格式改变 | 决定格式，译后与原文核对 |

日本个人信息保护委员会发布了关于生成式AI服务使用的提醒。包含姓名和联系方式等的原文，在发送之前确认服务侧的处理，必要时去除或替换。也请确认文件名、作者、修改履历、隐藏的行和列。

## 总结

- 决定目的与读者，缩小翻译的范围
- 去掉不必翻译的要素，一句切短，一段一个主题
- 先做术语表和表记规则，占位符用临时标记保护
- 发送前确认个人信息，译后与原文并列确认

交给AI之前的通用数据整理请参阅《交给AI聊天的数据整理》，译文的确认请参阅[AI翻译文的确认步骤](/sns-affiliate-loop/zh-cn/2026/12/15/ai-translation-review-check/)。

## 参考资料

- 日本个人信息保护委员会“关于生成式AI服务使用的提醒等”: [页面](https://www.ppc.go.jp/news/careful_information/230602_AI_utilize_alert) (确认日期: 2026-12-15)
- Google Cloud“Creating and using glossaries (Advanced)”: [页面](https://cloud.google.com/translate/docs/advanced/glossary) (确认日期: 2026-12-15)
- Microsoft Learn“What is Azure Translator document translation?”: [页面](https://learn.microsoft.com/en-us/azure/ai-services/translator/document-translation/overview) (确认日期: 2026-12-15)
- DeepL“Create a glossary”: [页面](https://developers.deepl.com/docs/api-reference/glossaries) (确认日期: 2026-12-15)
