---
layout: post
title: "交给AI图像生成的数据整理 — 按“素材、格式、权利、记录”的顺序备齐"
description: "在把参照图片或素材交给AI图像生成之前，整理用途与输出格式的决定、素材的角色划分、文件格式与尺寸的统一、权利与个人信息的确认、生成记录的保留方式。"
category: ai
translation_key: ai-image-data-prep
lang: zh-CN
permalink: /zh-cn/2026/12/15/ai-image-data-prep/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52187.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=ai%20image%20data%20prep&tag=loopbg-22"
affiliate_advertiser: "Amazon"

---

AI图像生成并不只是提交提示词。现有照片的编辑、人物或商品参照图片的组合等，把手头的素材作为输入的场景正在增多。如果素材的名称和格式各不相同，就分不清哪张图承担什么角色，重做的次数会增加。这里汇总在交付之前把数据按“用途与输出、素材的角色、格式与尺寸、权利与记录”四类整理的步骤。

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="交给图像生成的数据整理，按用途与输出、素材的角色、格式与尺寸、权利与记录的顺序推进">
<defs><marker id="arraidataprep" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. 用途与输出</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arraidataprep)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. 素材的角色</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arraidataprep)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. 格式与尺寸</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arraidataprep)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. 权利与记录</text>
</svg>
<figcaption>先决定用途再选择素材，整理好格式之后，把权利的确认和记录作为一组来完成。</figcaption>
</figure>

## 先决定用途与输出格式

首先决定图片用在什么地方。博客的题图、资料的插图、社交媒体帖子、商品的裁剪图，需要的长宽比和分辨率都不同。OpenAI的图像生成指南给出了1024x1024（正方形）、1536x1024（横长）、1024x1536（纵长）等输出尺寸，自定义尺寸的长宽都必须是16的倍数，比率在1:3到3:1之间。Google Cloud的Imagen指南也整理了1:1、4:3、3:4、16:9、9:16的比率。需要透明时选择PNG或WebP。该把什么样的图交给AI的判断整理在[AI图像生成的分场景使用](/sns-affiliate-loop/zh-cn/2026/12/15/ai-image-when-to-use/)中。

## 把素材按角色分开

参照图片不要一起交出去，而是一张一张决定角色。OpenAI的提示词指南建议，用编号和目的（被摄体、风格、服装、背景等）确定各输入图片，并说明如何组合、把哪个要素移到哪里。文件夹按“被摄体”“风格”“背景”“文字”分开，文件名里也加入角色。为了避免重复和旧版本混入，每个角色只保留最新的1〜2张。

| 素材 | 角色的示例 | 交付前的确认 |
| --- | --- | --- |
| 人物照片 | 被摄体、服装 | 本人的同意、背景中拍到的人 |
| 商品照片 | 形状、质感 | 型号是否最新、背景 |
| 标志与文字 | 氛围、约束 | 使用权、生成后能否叠加 |
| 参考图片 | 风格、配色 | 来源、能否商用 |

## 统一文件的格式与尺寸

交给AI之前，确认格式、像素数、长宽比、文件大小。OpenAI的图像生成指南说明，编辑的输入是PNG、JPEG、WebP等光栅图像，即使输出SVG，输入也以光栅为前提。使用标注层（用于圈选指示的透明图片）时，要制作与原图同宽高的透明PNG。原图和标注图片各自最多16,777,216像素，标注文件最大50MB。遮罩（mask）的格式和尺寸因模型和端点而异，请确认服务规格。需要透明时，准备抠掉背景的PNG，并在输出后用眼睛确认是否变成不透明。文件名用“日期_用途_角色_序号”，便于与记录对照。构图的指定也可参考《[在AI图像生成中指定构图的技巧](/sns-affiliate-loop/zh-cn/2026/12/15/iteration-180-ai-image-composition/)》。

## 确认权利与个人信息

素材牵涉到被拍摄者的同意和图片的使用许可。有人物的照片只用取得本人同意的，原则上不使用从社交媒体或搜索结果里捡来的图片。客户的照片、公司机密资料、他人的作品或标志也一样，要确认公司内部规则和服务条款。个人信息的处理可以在日本个人信息保护委员会的“个人信息保护相关法律等”中确认。照片会残留拍摄地点和日期等附带信息，因此从交付用的副本中去掉不需要的信息，原始文件另行保管。使用云服务时，也确认是否设置了不用于训练，或保存期间。匿名化的步骤汇总在《交给AI之前将数据匿名化的检查清单》中。

## 保留生成的记录

要减少重做，就要留下交出了什么、得到了什么。在比较之前，先把有代表性的提示词、参照图片、输出保存为基准，之后的差异就容易比较。比较时对齐提示词、参照图片、尺寸、质量、输出格式，每次只改一个条件。表格中记录日期、用途、模型名、提示词、参照图片的文件名和来源、长宽比、输出文件名、采用理由。想重现相同输出时，在官方文档确认能否使用seed等随机数设置（是否支持因服务而异）。

## 总结

- 先决定用途与输出格式（比率、尺寸、透明）
- 参照图片按角色分开，只保留最新的1〜2张
- 确认格式、像素、尺寸的限制，保全原始文件
- 人物、权利、个人信息的确认与生成记录成对保留

## 参考资料

- OpenAI“Image prompting”: [页面](https://developers.openai.com/api/docs/guides/image-prompting) (确认日期: 2026-12-15)
- OpenAI“Image generation”: [页面](https://developers.openai.com/api/docs/guides/image-generation) (确认日期: 2026-12-15)
- Google Cloud“Imagen prompt guide”: [页面](https://cloud.google.com/vertex-ai/generative-ai/docs/image/img-gen-prompt-guide) (确认日期: 2026-12-15)
- 日本个人信息保护委员会“个人信息保护相关法律等”: [页面](https://www.ppc.go.jp/personalinfo/) (确认日期: 2026-12-15)
