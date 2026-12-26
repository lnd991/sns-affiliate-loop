---
layout: post
title: "找出AI翻译的错误 — 优先核对反转、遗漏、数字并与原文比对"
description: "把AI翻译的错误分为含义反转、遗漏、添加、术语错位、表记混乱，整理与原文对照发现的顺序以及发现之后的记录方法。"
category: ai
translation_key: ai-translation-find-errors
lang: zh-CN
permalink: /zh-cn/2026/12/15/ai-translation-find-errors/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52199.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=ai%20translation%20find%20errors&tag=loopbg-22"
affiliate_advertiser: "Amazon"

---

AI翻译常常返回语法上自然的日语。但是读起来自然，与正确传达原文的含义是两回事。错误会以含义反转、条件脱落、数字改变这样的形式悄悄混入。这里整理不是从到尾平均重读译文，而是从容易出错的地方按顺序发现并分类的步骤。

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="找出AI翻译的错误，按先读高危处、与原文并列、按类型分类、用别的译法核实的顺序进行">
<defs><marker id="arrfinderrors" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. 从高危处开始</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arrfinderrors)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. 与原文并列</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arrfinderrors)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. 按类型分类</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arrfinderrors)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. 用别的译法确认</text>
</svg>
<figcaption>不是平均用力地通读全部，而是从容易出错的地方开始按顺序对照原文确认。</figcaption>
</figure>

## 流畅不是正确的证据

AI翻译的输出会把前后词语连成最像样子的句子，因此即使加入了原文没有的补充，或相反丢掉条件从句，作为日语仍然完成得流畅。读者越觉得自然，越容易漏看错误。所以，不要反复只读译文，而要把与原文对照的作业分开进行。按用途由人确认到哪里，整理在《[AI翻译的分场景使用](/sns-affiliate-loop/zh-cn/2026/12/15/ai-translation-when-to-use/)》中。

## 先决定先看哪里

平均通读全文既花时间，又会漏掉重要的错误。给包含下列要素的句子做标记，从那里开始确认。

- 数字、金额、日期、时刻、单位、型号
- “不做～”“到～为止”“仅限～的情况下”等否定与条件
- 人名、公司名、产品名、法令和标准的名称
- 主语长的句子、被动语态、“这”“该公司”等指示词
- 条目的数量，以及表格的行、列的对应

Google翻译的帮助中，准备了提示与建议、以及关于可能引起误解的表达的项目。在把握基本注意点的基础上，决定自己的文档里哪里危险。

## 把错误按类型分开

MQM是评价翻译质量的框架，把错误分成7个大类。其中Accuracy（准确性）包含：添加原文没有内容的Addition（增译）、弄错含义的Mistranslation（误译）、丢失信息的Omission（漏译）。不要盲目修改，先标上类型再改，就能把同一原因的错误一起找出来。

| 类型 | 译文中常见的样子 | 发现方法 |
| --- | --- | --- |
| 含义反转 | “不做”变成“做”，“以上”变成“以下” | 把否定、比较、期限的句子与原文逐词核对 |
| 遗漏 | 但书、条件、条列的1项消失 | 数原文与译文的条目数、段落数 |
| 添加 | 原文没有的说明、数值、主语增多 | 给原文没有的名词和数字画线 |
| 术语错位 | 同一个词译语不同，产品名变成普通名词 | 决定首次出现的译语，全文检索是否一致 |
| 表记、格式 | 单位、货币、全角半角、表格位置错位 | 机械地核对数字前后的单位和符号 |

## 与原文并列确认

一句一句对应，把原文的要素誊到译文中。不是按段落而是按句子切分，给原文的名词、数字、否定做标记，确认译文中有没有对应的位置。从译文返回原文的方向也做同样的作业，就不容易被译文带跑。表格对齐行，看空栏与合计是否一致。发现的错误标上属于哪个分类再记下，改完后的复查会轻松。

## 用别的译法试探弱点

把同一个句子译回原语言的回译，是容易把含义偏差显性化的方法。不过回译也会犯同一种类型的错，不能成为正确的证明。终究只作为发现的辅助使用，最终判断在原文上进行。能固定术语的工具就设置术语表，让同一个词不摇摆。Azure Translator的文档中，介绍了保持版式的文档翻译，以及用翻译记忆构建自有翻译系统的Custom Translator。即使工具的功能增加，原文与译文的核对仍然保留。确认的详细步骤整理在[AI翻译文的确认步骤](/sns-affiliate-loop/zh-cn/2026/12/15/ai-translation-review-check/)中。

## 总结

- 译文自然不等于正确。通过与原文的对应来确认
- 数字、否定、条件、专有名词、指示词先看
- 错误按“反转、遗漏、添加、术语、格式”分类记录
- 回译只作为发现的辅助，最终判断在原文上进行

交付原文之前的准备请参阅《[使用AI翻译前的确认检查清单](/sns-affiliate-loop/zh-cn/2026/12/12/ai-translation-review-checklist/)》。

推荐阅读：《找出AI会议记录的错误 — 把决定、数字、姓名、否定与原文核对的步骤》。

## 参考资料

- MQM Council“The MQM Error Typology”: [页面](https://themqm.org/mqm-pillars/typology/) (确认日期: 2026-12-15)
- Google Translate帮助: [页面](https://support.google.com/translate/?hl=ja) (确认日期: 2026-12-15)
- Microsoft Learn“Azure Translator 文档”: [页面](https://learn.microsoft.com/ja-jp/azure/ai-services/translator/) (确认日期: 2026-12-15)
