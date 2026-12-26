---
layout: post
title: "安全使用AI图像生成的确认 — 按“输入、指示、输出、来源”的顺序核对"
description: "围绕AI图像生成，按照居家工作和副业中使用的场景，整理输入素材前要看的要点、要避开的指示、输出的确认、来源与记录的保留方式。"
category: ai
translation_key: ai-image-safety-check
lang: zh-CN
permalink: /zh-cn/2026/12/15/ai-image-safety-check/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52172.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=ai%20image%20safety%20check&tag=loopbg-22"
affiliate_advertiser: "Amazon"

---

AI图像生成虽然简便，但输入的素材、指示、做好的图片、之后的处理，每个环节都有应确认之处。这里把居家工作和副业中制作图片时，生成前后该核对什么，分为“输入、指示、输出、来源”四项整理。

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="AI图像生成的安全确认按输入、指示、输出、来源的顺序进行">
<defs><marker id="arr-ai-image-safety-check" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. 输入</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-ai-image-safety-check)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. 指示</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-ai-image-safety-check)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. 输出</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-ai-image-safety-check)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. 来源</text>
</svg>
<figcaption>制作前确认输入与指示，制作后确认输出与来源。</figcaption>
</figure>

| 阶段 | 确认内容 | 容易遗漏之处 |
| --- | --- | --- |
| 输入 | 素材的权利、本人的同意、有无个人信息 | 人脸照片或员工证原样就发送 |
| 指示 | 避开实际存在的人物、品牌、欺骗性内容 | 本想营造氛围，却偏向特定人物 |
| 输出 | 文字、数字、手指、标志、描绘方式的偏差 | 乍看很漂亮就跳过确认 |
| 来源 | 元数据、生成记录、公开前的再次确认 | 投稿后元数据消失 |

## 输入之前，确认素材的出处与权利

参照图片、人脸照片、客户的资料、带标志的照片，在输入的那一刻就被发送到外部服务。先确认是否为自己制作的素材、是否有本人的同意、能否把业务数据发送到外部。人脸照片、有孩子的照片、拍到员工证的图片尤其要慎重处理。OpenAI的使用政策也禁止侵害他人隐私的用法，以及未经同意使用相似肖像。交付前的整理汇总在[交给AI图像生成的数据整理](/sns-affiliate-loop/zh-cn/2026/12/15/ai-image-data-prep/)中。

## 指示从“可以制作什么”开始决定

避开与实际存在的人物相似的图片、把未成年人作性描写的内容、用于欺骗的虚假证明图片、原样再现品牌标志的指示。OpenAI的使用政策禁止在未经本人同意的情况下，以让人误认真实性为目的使用相似肖像或声音。Google的生成式AI禁止用途政策也列举了以欺骗为目的的冒充，以及谎称仅由人类制作的来源误认。先写出想传达的内容，再考虑能否不依赖人物或品牌来表达。

## 被拦截时，不要绕过，而是更改指示

安全过滤器有时会中止生成。不要换一种说法寻找漏洞，而是回到目的重新组织指示。Google的政策也禁止规避安全过滤器或滥用防范措施的行为。如果是说明用的图，可以选择替代方案：把实际存在的人物换成抽象图形，不用照片而用表格或图来说明。教育、记录、科学、艺术上的考量也可能被允许例外，但不要自行判断，遵循服务所示的手续。

## 输出要同时确认事实与外观

生成的图片即使乍看漂亮，也可能手指或文字崩坏、数量对不上、与实际存在的标志或人物相似。用于资料或文章时，把拍到的人物、背景、文字、数字逐一确认。人物的描绘方式也要重新审视，角色、年龄、性别、国籍是否偏向特定形象。想要文字被精确读出的图、要素位置承载含义的图，有时并不适合。使用场景的判断可参考[AI图像生成的分场景使用](/sns-affiliate-loop/zh-cn/2026/12/15/ai-image-when-to-use/)。

## 保留来源与记录，公开之前重新审视

C2PA提供记录数字内容出处与编辑的技术标准“Content Credentials”。支持的服务会给生成物附上来源信息，但投稿到社交媒体等处时元数据有时会丢失。把服务名、模型、日期、提示词、参照素材、修改履历、确认人留成表格，保持图片能够替换或删除的状态。与著作权的关系，可参考日本文化厅的“关于AI与著作权的观点”及检查清单与指南。公开、交付前的权利确认按照《[用AI制作图片前的安全检查清单](/sns-affiliate-loop/zh-cn/2026/12/12/ai-image-generation-safety-checklist/)》进行。

## 总结

- 输入先确认素材的权利和有无个人信息
- 不指示与实际存在的人物、品牌、欺骗人的图片
- 被拦截时不绕过，回到目的更改指示
- 输出要看文字、数字、相似、偏差
- 保留来源与生成记录，公开前再次确认权利

推荐阅读：《[安全使用AI翻译的确认 — 把“放入的信息、产出的译文、保留的依据”分开来看](/sns-affiliate-loop/zh-cn/2026/12/15/ai-translation-safety-check/)》、《[安全使用AI会议记录的确认 — 交付前、生成后、共享前的查看要点](/sns-affiliate-loop/zh-cn/2026/12/15/ai-minutes-safety-check/)》。

## 参考资料

- OpenAI“Usage policies”: [页面](https://openai.com/policies/usage-policies/) (确认日期: 2026-12-15)
- Google“Generative AI Prohibited Use Policy”: [页面](https://policies.google.com/terms/generative-ai/use-policy) (确认日期: 2026-12-15)
- 日本文化厅“关于AI与著作权”: [页面](https://www.bunka.go.jp/seisaku/chosakuken/aiandcopyright.html) (确认日期: 2026-12-15)
- C2PA“Home”: [页面](https://c2pa.org/) (确认日期: 2026-12-15)
