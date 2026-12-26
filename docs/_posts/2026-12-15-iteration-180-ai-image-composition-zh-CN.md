---
layout: post
title: "AI图像生成中指定构图的技巧 — 把主角・配置・比例化为语言"
description: "当AI图像生成得不到想要的构图时，整理按顺序指定主角的大小、配置、宽高比、视角、想保留的要素的思考方法。"
category: ai
translation_key: iteration-180-ai-image-composition
lang: zh-CN
permalink: /zh-cn/2026/12/15/iteration-180-ai-image-composition/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-51036.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=ai%20image%20composition&tag=loopbg-22"
affiliate_advertiser: "Amazon"

---

在AI图像生成中感觉"主角不在想的位置""被背景淹没"时，原因不一定只是模型的极限。官方文档共同推荐的是，不要用氛围的语言写构图，而是分成主角・配置・比例・视角这样的具体信息来写。面向在工作和资料制作中使用图像的人，这里整理指定的顺序。

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="构图的指定按用途与比例、主角与配置、视角与光、修正的顺序进行">
<defs><marker id="arr180" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="150" height="60" rx="10" fill="#312e81"/>
<text x="85" y="82" text-anchor="middle" fill="#ffffff" font-size="15">1. 用途与比例</text>
<path d="M165 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr180)"/>
<rect x="215" y="45" width="150" height="60" rx="10" fill="#312e81"/>
<text x="290" y="82" text-anchor="middle" fill="#ffffff" font-size="15">2. 主角与配置</text>
<path d="M370 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr180)"/>
<rect x="420" y="45" width="150" height="60" rx="10" fill="#312e81"/>
<text x="495" y="82" text-anchor="middle" fill="#ffffff" font-size="15">3. 视角与光</text>
<path d="M575 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr180)"/>
<rect x="625" y="45" width="150" height="60" rx="10" fill="#312e81"/>
<text x="700" y="82" text-anchor="middle" fill="#ffffff" font-size="15">4. 逐个修正</text>
</svg>
<figcaption>先决定比例再写主角与配置，最后调整视角，一次用一个变更来修改。</figcaption>
</figure>

## 构图分成"主角・配置・比例"来写

OpenAI的图像生成提示词指南建议，先决定需要的图像，再描述被摄体、构图、风格、约束。复杂的请求像"场面・被摄体・细节・约束"那样加上标题会更易读。

| 要素 | 具体写什么 | 例子 |
| --- | --- | --- |
| 主角 | 什么东西，在画面中占多大的大小 | 桌子中央放笔记本电脑，约占画面的三分之一 |
| 配置 | 把什么放在哪里 | 人物偏右，窗户在左后方 |
| 比例 | 输出的宽高比 | 横长的16:9 |
| 视角 | 高度・距离・镜头 | 视线的高度，50mm等效的近摄 |
| 约束 | 不想放入的东西 | 没有多余的文字或标志 |

## 先决定宽高比

在考虑构图之前，先决定输出的宽高比。Google Cloud的Imagen指南中说明了正方形（1:1、默认）、4:3、3:4、16:9、9:16共5种。Midjourney用 `--ar`，OpenAI的API用 `size`（1024x1024、1536x1024、1024x1536等）指定。自定义尺寸纵横都要是16的倍数，比例从1:3到3:1。

比例变了，能容纳的范围也变。想要竖长却硬塞进横长的构图，要素会在边缘被切断，主角也会变小。指定的位置因工具而异，所以先确认。

## 相机的语言作为"呈现方式"的线索使用

"俯瞰""低角度""微距镜头"这样的语言，有助于传达构图。Imagen的指南中，相机的远近（近摄・拉远）、位置（俯瞰・从下方）、镜头（35mm、50mm、鱼眼、广角、微距）、照明被整理为项目。

不过，OpenAI的指南把相机的规格当作"呈现方式的线索"来对待，不保证精确的物理模拟。比起数值，意识到是近摄还是拉远、是高的位置还是低的位置，会更容易使用。

## 指定主角的朝向・视线・手脚

放置人物或物品时，不仅写位置，还要写到大小关系、视线、与物品的互动方式。OpenAI指南的例子中，像"包含全身，拍到脚为止""低头看着打开的书""自然地握着方向盘"这样，把姿势与动作具体化。

只写"桌子上有咖啡"，杯子的大小和朝向都决定不了。只要加上"近处的桌子上放白色杯子，把手朝右，里面放着打开的笔记本"，配置的模糊性就会减少。

## 修改时一次一个，也要写保留的东西

生成结果不要想一次定稿，而是把前一张图像作为输入反复修正。OpenAI的指南建议，一次只请求一个变更，每次重新写想保留的细节。列举人物的脸、配置、照明等要保留的要素，明确"只改变X"。

想避免的要素，技巧不是用否定的命令，而是把不想看到的东西直接写出来。Imagen的指南推荐"墙壁、画框"这样的直白描述，并说明要避免"没有墙壁""不要拍到墙壁"这样的命令语气。

## 即便如此还是崩坏时的重新检查

OpenAI的指南作为模型的极限，举出了对布局敏感的构图难以准确放置要素、提高文字的位置与可读性还不擅长这两点。按下面的顺序重新检查就容易切分原因。

- 比例与构图是否矛盾（是否把横长的场面硬塞进竖长的比例）
- 是否贪多（是否一次放入主角、配角、背景、文字）
- 位置的语言是否模糊（把"偏右"改成"画面右侧三分之一"）
- 文字或标志，能否在生成后的编辑中叠加

日常提示词的基础是[写AI提示词前要确认的6件事](/sns-affiliate-loop/zh-cn/2026/12/12/ai-prompt-basics-checklist/)。工作中图像生成的确认项目请参考AI图像生成工作使用检查清单，权利与安全方面也请参考[用AI制作图像前的安全检查清单](/sns-affiliate-loop/zh-cn/2026/12/12/ai-image-generation-safety-checklist/)。

## 总结

- 构图分成主角、配置、比例、视角、约束来写
- 先决定宽高比，使构图与容纳范围不矛盾
- 修改时一次只做一个变更，明示想保留的要素

## 参考资料

- OpenAI"Image prompting": [页面](https://developers.openai.com/api/docs/guides/image-prompting) (确认日期: 2026-12-15)
- Google Cloud"Imagen prompt guide": [页面](https://cloud.google.com/vertex-ai/generative-ai/docs/image/img-gen-prompt-guide) (确认日期: 2026-12-15)
- Midjourney"Parameter List": [页面](https://docs.midjourney.com/hc/en-us/articles/32859204029709-Parameters) (确认日期: 2026-12-15)
- OpenAI"Image generation": [页面](https://platform.openai.com/docs/guides/image-generation) (确认日期: 2026-12-15)
