---
layout: post
title: "验证AI图像生成的输出 — 按“用途、文字、形状、指示、来源”的顺序核对"
description: "整理按用途的基准、文字与数字、数量与形状的合理性、与指示的对照、边缘的细部、来源记录的顺序验证AI图像生成输出的步骤。"
category: ai
translation_key: ai-image-verify-output
lang: zh-CN
permalink: /zh-cn/2026/12/15/ai-image-verify-output/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52177.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=ai%20image%20verify%20output&tag=loopbg-22"
affiliate_advertiser: "Amazon"

---

用AI图像生成做出的图片，即使乍看整齐，也可能文字崩坏，或手指和物体的数量对不上。要用于资料或博客，就必须以“是否正确映出想传达的东西”来判断，而不是“漂不漂亮”。这里整理在居家工作和副业中制作的图片在公开、交付之前，自上而下逐步核对的步骤。

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="AI图像的验证按用途与基准、文字与数字、形状与物理、与指示对照、来源与记录的顺序进行">
<defs><marker id="arr-ai-image-verify-output" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="80" y="82" text-anchor="middle" fill="#ffffff" font-size="15">1. 用途与基准</text>
<path d="M152 75H163" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-ai-image-verify-output)"/>
<rect x="165" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="235" y="82" text-anchor="middle" fill="#ffffff" font-size="15">2. 文字与数字</text>
<path d="M307 75H318" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-ai-image-verify-output)"/>
<rect x="320" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="390" y="82" text-anchor="middle" fill="#ffffff" font-size="15">3. 形状与物理</text>
<path d="M462 75H473" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-ai-image-verify-output)"/>
<rect x="475" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="545" y="82" text-anchor="middle" fill="#ffffff" font-size="15">4. 与指示对照</text>
<path d="M617 75H628" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-ai-image-verify-output)"/>
<rect x="630" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="700" y="82" text-anchor="middle" fill="#ffffff" font-size="15">5. 来源与记录</text>
</svg>
<figcaption>如果在上一阶段发现问题，就不进入下一阶段，而是重做或修正。</figcaption>
</figure>

## 先决定要传达什么

验证的基准在看到图片之前制定。如果是“可爱的插图”，印象一致就足够；如果是“展示3个步骤的图”，就要看到要素的数量、顺序、标签是否正确。把用途和合格条件写成一行，之后的确认就不会犹豫。该把什么样的图交给AI的判断整理在[AI图像生成的分场景使用](/sns-affiliate-loop/zh-cn/2026/12/15/ai-image-when-to-use/)中。

## 文字与数字逐个读

图片中的文字是AI最容易出错的部分之一。Google Cloud的Imagen提示词指南说明，图中文字以25个字符以内为最佳，即使指定摆放也会出现偏差。标题、单位、日期、人名、型号，要放大图片逐字读，与原稿对照。只要稍有可疑，就不要试图在图片侧修改，把文字放到图片外部叠加更可靠。

## 确认数量、形状、物理的合理性

接着确认数得清的东西，以及物理上是否成立。手指的根数、椅子的腿、窗户的个数、相同花纹的重复、阴影的方向、杯子里映出的光、放在桌上的物体的接地面等。即使乍看自然，仔细看会发现腿只有3条、阴影与光源相反。数数时，边遮住图片的一部分边用手指逐个追踪，可减少遗漏。

## 与指示对照

把原始提示词和做好的图片并排，核对指定的要素是否保留。OpenAI的图像生成指南也说明，改变复杂度设置，文字和布局的成色会变，但意外的变化也会增多，并建议按用途比较结果。从上到下确认下表。

| 确认项目 | 查看要点 | 常见的走样 |
| --- | --- | --- |
| 主角 | 什么居中，大小是否合适 | 被背景淹没、别的东西成了主角 |
| 摆放 | 是否为指定的位置关系 | 左右互换、重叠不自然 |
| 比率 | 长宽比是否符合用途 | 输出尺寸不对、构图被裁切 |
| 文字 | 拼写、数字、单位 | 错字、缺位、读不出的符号 |
| 约束 | 是否没有不该放入的物体 | 多余的标志、水印、人物 |

## 放大看边缘与细部

即使图片整体没有问题，边缘和背景也可能残留不自然。放大四角和边缘，寻找线条的中断、融化般的边界、无意义的图案、重复的破绽。不要只凭缩小显示判断，请以实际使用的尺寸确认观感。缩略图上不显眼的伤，放大使用时也会显眼。

## 保留来源与记录

最后，留下这张图是怎么做出来的记录。C2PA的Content Credentials是标示内容来源与编辑履历的标准，在支持的工具中信息会嵌入图片。Google的SynthID在生成时嵌入看不见的水印，据说明被设计为能经受裁剪和压缩等改动。不过，也有图片没有附带信息，或信息在中途丢失。找不到水印并不构成“不是AI生成”的证据，所以要自己记下提示词、模型名、日期和所做的修改。公开前的确认可参考[安全使用AI图像生成的确认](/sns-affiliate-loop/zh-cn/2026/12/15/ai-image-safety-check/)，构图的指定可参考《[在AI图像生成中指定构图的技巧](/sns-affiliate-loop/zh-cn/2026/12/15/iteration-180-ai-image-composition/)》。

## 总结

- 合格条件在看到图片之前从用途决定
- 文字、数字、数得清的形状要放大逐个核对
- 与指示的一致、边缘的不自然、来源的记录作为一组完成

推荐阅读：《[找出AI图像生成的错误 — 按“数量、文字、光线、含义”的顺序确认](/sns-affiliate-loop/zh-cn/2026/12/15/ai-image-find-errors/)》、《验证AI编程的输出 — 把“能动、正确、安全”分开核实的步骤》、《[验证AI翻译的输出 — 从合格基准与错误分类开始的评价步骤](/sns-affiliate-loop/zh-cn/2026/12/15/ai-translation-verify-output/)》。

## 参考资料

- OpenAI“Image generation”: [页面](https://platform.openai.com/docs/guides/image-generation) (确认日期: 2026-12-15)
- Google Cloud“Imagen on Vertex AI 的提示词指南”: [页面](https://cloud.google.com/vertex-ai/generative-ai/docs/image/img-gen-prompt-guide) (确认日期: 2026-12-15)
- C2PA“Coalition for Content Provenance and Authenticity”: [页面](https://c2pa.org/) (确认日期: 2026-12-15)
- Google DeepMind“SynthID”: [页面](https://deepmind.google/technologies/synthid/) (确认日期: 2026-12-15)
