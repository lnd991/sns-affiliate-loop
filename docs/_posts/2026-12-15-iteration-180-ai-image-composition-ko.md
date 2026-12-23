---
layout: post
title: "AI 이미지 생성에서 구도를 지정하는 요령 — 주인공·배치·비율을 말로 옮긴다"
description: "AI 이미지 생성에서 생각대로의 구도가 되지 않을 때, 주인공의 크기, 배치, 화면비, 시점, 남기고 싶은 요소를 순서대로 지정하는 생각 방식을 정리합니다."
category: ai
translation_key: iteration-180-ai-image-composition
lang: ko
permalink: /ko/2026/12/15/iteration-180-ai-image-composition/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-51036.svg
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=ai%20image%20composition&tag=loopbg-22"
affiliate_advertiser: "Amazon"

---

AI 이미지 생성에서 「생각한 장소에 주인공이 없다」, 「배경에 묻힌다」고 느꼈을 때, 원인은 모델의 한계만이라고 할 수 없습니다. 공식 문서가 공통으로 권하는 것은, 구도를 분위기의 말이 아니라, 주인공·배치·비율·시점 같은 구체적인 정보로 나누어 적는 것입니다. 일이나 자료 만들기에서 이미지를 쓰는 사람을 향해, 지정하는 순서를 정리합니다.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="구도의 지정은 용도와 비율, 주인공과 배치, 시점과 빛, 수정의 순서로 진행한다">
<defs><marker id="arr180" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="150" height="60" rx="10" fill="#312e81"/>
<text x="85" y="82" text-anchor="middle" fill="#ffffff" font-size="15">1. 용도와 비율</text>
<path d="M165 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr180)"/>
<rect x="215" y="45" width="150" height="60" rx="10" fill="#312e81"/>
<text x="290" y="82" text-anchor="middle" fill="#ffffff" font-size="15">2. 주인공과 배치</text>
<path d="M370 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr180)"/>
<rect x="420" y="45" width="150" height="60" rx="10" fill="#312e81"/>
<text x="495" y="82" text-anchor="middle" fill="#ffffff" font-size="15">3. 시점과 빛</text>
<path d="M575 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr180)"/>
<rect x="625" y="45" width="150" height="60" rx="10" fill="#312e81"/>
<text x="700" y="82" text-anchor="middle" fill="#ffffff" font-size="15">4. 하나씩 수정</text>
</svg>
<figcaption>비율을 정한 다음에 주인공과 배치를 적고, 마지막에 시점을 가다듬어, 한 번에 하나의 변경으로 바로잡습니다.</figcaption>
</figure>

## 구도는 「주인공·배치·비율」로 나누어 적는다

OpenAI의 이미지 생성 프롬프트 가이드는, 먼저 필요한 이미지를 정하고, 피사체, 구도, 스타일, 제약을 기술하도록 권하고 있습니다. 복잡한 의뢰는 「장면·피사체·상세·제약」처럼 소제목을 붙이면 읽기 쉬워집니다.

| 요소 | 구체적으로 적을 것 | 예 |
| --- | --- | --- |
| 주인공 | 무엇을, 화면의 어느 정도의 크기로 | 책상 중앙에 노트북 PC, 화면의 3분의 1 정도 |
| 배치 | 무엇을 어디에 둘지 | 인물은 오른쪽, 창은 왼쪽 안쪽 |
| 비율 | 출력의 화면비 | 가로로 긴 16:9 |
| 시점 | 높이·거리·렌즈 | 눈높이, 50mm 상당의 접사 |
| 제약 | 넣고 싶지 않은 것 | 쓸데없는 글자나 로고 없이 |

## 화면비를 먼저 정한다

구도를 생각하기 전에, 출력의 화면비를 정합니다. Google Cloud의 Imagen의 가이드에서는, 정사각형(1:1, 기본), 4:3, 3:4, 16:9, 9:16의 5종류가 설명되어 있습니다. Midjourney는 `--ar`, OpenAI의 API는 `size`(1024x1024, 1536x1024, 1024x1536 등)로 지정합니다. 커스텀 크기는 세로·가로 모두 16의 배수이고, 비율은 1:3부터 3:1까지입니다.

비율이 바뀌면 들어가는 범위도 바뀝니다. 세로로 길게 하고 싶은데 가로로 긴 구도를 억지로 넣으면, 요소가 끝에서 잘리거나, 주인공이 작아지거나 합니다. 지정 장소는 도구마다 다르므로, 먼저 확인합니다.

## 카메라의 말은 「보이는 방식」의 단서로 쓴다

「부감」, 「로우 앵글」, 「매크로 렌즈」 같은 말은, 구도를 전하는 데 도움이 됩니다. Imagen의 가이드에서는, 카메라의 가까움(접사·와이드), 위치(부감·밑에서), 렌즈(35mm, 50mm, 어안, 광각, 매크로), 조명이 항목으로 정리되어 있습니다.

다만, OpenAI의 가이드는 카메라의 사양을 「보이는 방식의 단서」로 다루고, 정확한 물리 시뮬레이션은 보증하지 않는 것으로 하고 있습니다. 수치보다, 접사인지 와이드인지, 높은 위치인지 낮은 위치인지를 의식하면 다루기 쉬워집니다.

## 주인공의 방향·시선·손발까지 지정한다

인물이나 물건을 둘 때는, 위치뿐 아니라 크기의 관계, 시선, 물건과의 맞닿아 있는 방식까지 적습니다. OpenAI의 가이드의 예에서는 「전신을 넣고, 발까지 찍는다」, 「펼친 책을 내려다보고 있다」, 「핸들을 자연스럽게 잡고 있다」처럼, 포즈와 동작을 구체적으로 합니다.

「테이블 위의 커피」만으로는, 컵의 크기도 방향도 정해지지 않습니다. 「앞쪽의 테이블에 흰 컵, 손잡이는 오른쪽, 안쪽에 펼쳐진 노트」라고 보태는 것만으로, 배치의 애매함이 줄어듭니다.

## 바로잡을 때는 한 번에 하나, 남길 것도 적는다

생성 결과를 한 방에 정하려 하지 말고, 앞의 이미지를 입력으로 하여 수정을 거듭합니다. OpenAI의 가이드는, 한 번에 하나의 변경만을 부탁하고, 지키고 싶은 상세를 매번 다시 적을 것을 권하고 있습니다. 인물의 얼굴, 배치, 조명 등 남기는 요소를 열거하고, 「바꾸는 것은 X만」이라고 명확히 합니다.

피하고 싶은 요소는, 부정의 명령이 아니라, 보이고 싶지 않은 것을 그대로 적는 것이 요령입니다. Imagen의 가이드에서는 「벽, 액자」 같은 솔직한 기술을 권하고, 「벽 없이」, 「벽을 찍지 마라」 같은 명령조는 피하라고 설명하고 있습니다.

## 그래도 무너질 때의 재검토

OpenAI의 가이드는, 모델의 한계로서, 레이아웃에 민감한 구도에서는 요소를 정확히 놓기 어려운 것, 글자의 위치와 읽기 쉬움을 높이는 것은 아직 서툰 것을 들고 있습니다. 다음 순서로 다시 보면 가리기 쉬워집니다.

- 비율과 구도가 모순되지 않는지(세로로 긴 비율에 가로로 긴 장면을 억지로 넣지 않았는지)
- 요소를 탐하지 않았는지(주인공, 조연, 배경, 글자를 한 번에 넣지 않았는지)
- 위치의 말이 애매하지 않은지(「오른쪽」을 「화면의 오른쪽 3분의 1」로 한다)
- 글자나 로고는, 생성 후의 편집으로 겹칠 수 없는지

일상의 프롬프트의 기본은 [AI에의 프롬프트를 쓰기 전에 확인하는 6가지](/sns-affiliate-loop/ko/2026/12/12/ai-prompt-basics-checklist/) 글. 일에서의 이미지 생성의 확인 항목은 [AI 이미지 생성을 일에서 쓰는 체크리스트](/sns-affiliate-loop/2026/12/13/ai-image-generation-work-checklist/) 글, 권리나 안전 면은 [AI로 이미지를 만들기 전의 안전 체크리스트](/sns-affiliate-loop/ko/2026/12/12/ai-image-generation-safety-checklist/) 글도 참고하세요.

## 정리

- 구도는 주인공, 배치, 비율, 시점, 제약으로 나누어 적는다
- 화면비를 먼저 정하고, 들어가는 범위와 모순되지 않는 구도로 한다
- 바로잡을 때는 한 번에 하나의 변경으로 하고, 남기고 싶은 요소를 명시한다

## 출처

- OpenAI 「Image prompting」: [페이지](https://developers.openai.com/api/docs/guides/image-prompting) (확인일: 2026-12-15)
- Google Cloud 「Imagen prompt guide」: [페이지](https://cloud.google.com/vertex-ai/generative-ai/docs/image/img-gen-prompt-guide) (확인일: 2026-12-15)
- Midjourney 「Parameter List」: [페이지](https://docs.midjourney.com/hc/en-us/articles/32859204029709-Parameters) (확인일: 2026-12-15)
- OpenAI 「Image generation」: [페이지](https://platform.openai.com/docs/guides/image-generation) (확인일: 2026-12-15)
