---
layout: post
title: "验证AI翻译的输出 — 从合格标准与错误分类开始的评价步骤"
description: "先决定AI翻译的译文可以容忍到什么程度，对错误分类并计数，统一样本的选择方法与记录方法，整理成能够在相同条件下比较的步骤。"
category: ai
translation_key: ai-translation-verify-output
lang: zh-CN
permalink: /zh-cn/2026/12/15/ai-translation-verify-output/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52179.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=ai%20translation%20verify%20output&tag=loopbg-22"
affiliate_advertiser: "Amazon"

---

AI翻译的译文即使看起来自然，也可能含义反转，或漏掉一个数字。反过来，即使措辞稍显随意，只要读者能理解并正确行动就足够了。因此不要问“看起来好不好”，而是先按用途决定合格标准，对错误分类并计数，做成每次能用相同步骤比较的形式。

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="AI翻译的验证按决定合格标准、错误分类、确认样本、记录并比较的顺序推进">
<defs><marker id="arr-ai-translation-verify-output" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. 决定标准</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-ai-translation-verify-output)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. 错误分类</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-ai-translation-verify-output)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. 样本确认</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-ai-translation-verify-output)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. 记录比较</text>
</svg>
<figcaption>验证从标准开始，记录数出的错误和条件，用与下次相同的尺度比较。</figcaption>
</figure>

## 先决定“合格”的标准

最先决定评价的标准。在查看译文之前，用语言写清楚：这是给谁读的文书、出了错会发生什么、可以容忍到什么程度的错误。涉及合同・医疗・安全的句子，出现1件重大错误即不合格；通知邮件则允许数件轻微错误，像这样划出界线。事后才定标准，界线会随译文的印象移动。原文的交付方式整理在《[AI翻译使用前的确认检查清单](/sns-affiliate-loop/zh-cn/2026/12/12/ai-translation-review-checklist/)》中。

## 对错误分类并计数

只记录“有些地方怪怪的”，就无法在下一次比较。MQM的错误类型由术语、准确性、语言惯例（流利度）、样式、区域惯例、面向读者的适切性、设计与标记这7个大维度构成。按用途收窄项目，每次使用相同的项目。准确性记为“遗漏、添加、误译”，术语记为“与指定的译语不同”，像这样简短附上症状。同一处叠加多个错误会使件数膨胀，所以只取最重的一个。原文本身可疑时，与译文的错误分开另立一栏。

| 维度 | 查看的示例 | 容易漏看的点 |
| --- | --- | --- |
| 准确性 | 否定的反转、条件的遗漏、主语的错位 | 因为读起来流畅，含义的偏差不显眼 |
| 术语 | 产品名、职务、业务用语的译语参差不齐 | 被换成近义词，看起来成了别的东西 |
| 区域惯例 | 日期、货币、地址、单位的形式 | 把原文的形式原样保留下来 |
| 设计与标记 | 标题、表格行、链接、Markdown符号 | 只粘贴译文，结构被破坏 |

## 通读全文，还是抽取样本

MQM的指南说明，全文评价最安全，但从费用上看多采用抽样评价。抽取方法有随机和分层两种。分层时，有意识地按照标题和开头、表格・图注・脚注、仍保持机器翻译的段落等风险的偏倚来选择。记录抽取方法和范围，下次也在相同条件下进行。每次读不同的位置，就无法区分是改善了，还是本来就容易。

## 数字・专有名词・结构用机械方式核对

在人工阅读之前，先完成固定的核对。把原文和译文的数字并排，查看金额、日期、型号、比例是否一致。URL、代码、产品名是否在译文中发生变化，也用搜索确认。标题的数量、表格的行列、项目符号的条数也要数。表格数值的验算可以直接使用《验算AI生成的表格数值的步骤》。这一阶段的错误作为“机械检查”与人工评价分开记录，就能把译文的质量和作业的质量分开看待。

## 以可比较的形式记录

一次评价要留下：模型名与版本、日期、提示词、术语表或样式指定、原文、译文、判定人、各错误的分类与严重度、合格与否。修改了术语表或样式规则时，用同一测试集重新翻译，比较前后。DeepL的API可以用术语表固定译语，用样式规则指定日期、数字、标点的形式，并可用翻译记忆库复用已批准的译文。更改设置后，同时查看变好的部分和变差的部分再决定采用。是否重新翻译或手工修改也按错误种类区分：术语交给术语表，文体手工修改，含义崩坏的段落改变条件重新翻译。

## 常见的陷阱

- 被流畅度牵引，漏看含义上的错误
- 让AI给自己的译文打分，并把该结果原样算作合格
- 只以回译后的句子相似为依据
- 每次更换测试集，导致无法比较改善

最后，像《[AI翻译文的确认步骤](/sns-affiliate-loop/zh-cn/2026/12/15/ai-translation-review-check/)》那样，把原文与译文并排收尾。

## 总结

- 合格标准在查看译文之前决定
- 错误用相同的分类与严重度计数
- 样本记录抽取方法，每次使用相同条件
- 数字与结构用机械方式核对，与人工评价分开留存
- 更改设置后用同一测试集比较前后

## 参考资料

- MQM Council“The MQM Error Typology”: [页面](https://themqm.org/mqm-pillars/typology/) (确认日期: 2026-12-15)
- MQM Council“Sampling”: [页面](https://themqm.org/guidance/sampling/) (确认日期: 2026-12-15)
- 日本翻译联盟“翻译质量评价指南”: [页面](https://www.jtf.jp/tips/translation_quality_guidelines) (确认日期: 2026-12-15)
- DeepL“Customize”: [页面](https://developers.deepl.com/docs/customize/overview.md) (确认日期: 2026-12-15)
