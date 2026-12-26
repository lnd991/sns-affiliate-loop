---
layout: post
title: "交给AI会议记录的数据整理 — 备齐语音、资料、参会者信息的步骤"
description: "AI会议记录的精度由输入数据决定。汇总在交付之前整理会议目的、语音与转录、分发资料与参会者姓名、要隐藏的信息、按议题划分的步骤。"
category: ai
translation_key: ai-minutes-data-prep
lang: zh-CN
permalink: /zh-cn/2026/12/15/ai-minutes-data-prep/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52188.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=ai%20minutes%20data%20prep&tag=loopbg-22"
affiliate_advertiser: "Amazon"

---

把会议的语音和资料原样交给AI会议记录，要点会变得模糊，也可能补上没有说过的内容。AI会议记录的成色，比起摘要的指示，更大程度上由输入数据决定。这里整理会议前后应备齐的数据，以及交付之前重新审视的顺序。

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="交给AI会议记录的数据按目的与议题、语音与文稿、资料与参会者、需隐藏的信息与分段依次整理">
<defs><marker id="arr-ai-minutes-data-prep" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. 目的与议题</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-ai-minutes-data-prep)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. 语音与文稿</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-ai-minutes-data-prep)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. 资料与参会者</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-ai-minutes-data-prep)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. 隐藏与分段</text>
</svg>
<figcaption>从目的开始依次备齐数据，最后隐藏个人信息并按议题分段。</figcaption>
</figure>

## 先决定“要留下什么”

在交给AI之前，用一行决定会议的目的和想留下的东西。是决定事项、待办事项，还是讨论的经过、发言的原文，所需的数据会随之改变。如果有议题（议程），其标题就可以直接作为分段的单位。事先告诉参会者“这个会议会用AI记录”，也能减少事后的确认。每个会议的适合与否整理在[AI会议记录的分场景使用](/sns-affiliate-loop/zh-cn/2026/12/15/ai-minutes-when-to-use/)中。

## 备齐语音与转录

语音和文稿是AI会议记录的中心数据。Google Meet的帮助说明，转录只包含会议中说出的言语，聊天发言不包含在内。转录保存在主办者的Google Drive中，不能暂停，每次开始都会生成新的文件。也提示了会议越长处理时间越久。

录像有8小时的上限，也可以把字幕一起保存。因此，当会议中途断开、或被分成多个文件时，附上时刻和议题的备忘，补足前后关系。难听清的地方做好标记，必要时用分发资料确认内容。

## 先交付资料和参会者姓名

会议记录的错误，容易源于专有名词和缩略语的听错。把分发资料、议题、参会者的姓名和角色、只在公司内部通用的缩略语的含义，与语音一起交付，AI就不容易弄错上下文。表格和图表的形状可能崩坏，只把要点用文字摘出来会更好处理。文件名里也放入日期和会议名，便于事后追溯对应关系。

## 去除个人信息与机密信息

录音和转录需要确认同意和共享范围。姓名、联系方式、健康、评价等摘要不需要的信息，要隐藏或删除。对个人信息的处理不安时，确认日本个人信息保护委员会公开的指南（通则篇等）。

交给外部的AI服务时，也确认是否被用于训练、保存期间如何。OpenAI面向法人的说明称，默认不把客户数据用于模型训练，Enterprise等部分方案可以选择保存期间。不过面向个人与面向法人、不同方案的条件不同，请对照合同内容和本公司的规则。

## 长会议按议题分段

一次全部交出去，要点可能前后混在一起。按议题分割，在各段开头写上“日期时间、议题、参会者、资料名”。按段分别要求“只要决定事项”“只要待办事项”，整体摘要最后汇总，结果就容易确认。对AI要事先说明“不补充资料中没有的东西”“不明确的地方写明不明确”。

## 交付前的检查清单

| 项目 | 确认内容 |
| --- | --- |
| 目的 | 是要留下什么的会议，产出物是否已定 |
| 语音、文稿 | 缺失部分和多个文件、难听清处的标记 |
| 资料、姓名 | 分发资料、参会者姓名、缩略语的含义 |
| 机密 | 同意、要隐藏的信息、保存期间与共享范围 |
| 分段 | 按议题的分割与各段的开头 |
| 指示 | 数据与指示分开，指定输出的格式 |

交付之后，专有名词和数值也由人核对。修改文稿时的步骤整理在《校对AI转录文稿时的确认》中，会议记录整体的确认项目汇总在《工作中使用AI会议记录的检查清单》中。

## 总结

- 先决定目的与产出物，把议题作为标题的单位
- 转录可能分成多个文件，用时刻和议题补足前后
- 交付资料、参会者姓名、缩略语，减少专有名词的错误
- 隐藏个人信息，确认外部服务的训练利用和保存期间
- 长会议分段，指示不明确处写明不明确

推荐阅读：《[交给AI翻译的数据整理 — 整理原文、术语、符号的步骤](/sns-affiliate-loop/zh-cn/2026/12/15/ai-translation-data-prep/)》。

## 参考资料

- Google Meet 帮助“Use Transcripts with Google Meet”: [页面](https://support.google.com/meet/answer/12849897) (确认日期: 2026-12-15)
- Google Meet 帮助“Record a video meeting”: [页面](https://support.google.com/meet/answer/9308681) (确认日期: 2026-12-15)
- OpenAI“Enterprise privacy at OpenAI”: [页面](https://openai.com/enterprise-privacy/) (确认日期: 2026-12-15)
- 日本个人信息保护委员会“个人信息保护相关法律等”: [页面](https://www.ppc.go.jp/personalinfo/) (确认日期: 2026-12-15)
