---
layout: "post"
title: "AI 이미지 생성을 안전하게 쓰는 확인 — 입력·지시·출력·출처의 순서로 확인하기"
description: "AI 이미지 생성에서 소재를 입력하기 전에 볼 점, 피할 지시, 출력의 확인, 출처와 기록을 남기는 방법을 재택근무나 부업에서 쓰는 장면에 맞춰 정리합니다."
category: ai
translation_key: ai-image-safety-check
lang: ko
permalink: /ko/2026/12/15/ai-image-safety-check/
date: "2026-12-15 00:00:00 +0900"
image: "/assets/img/post-52172.svg"
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=ai%20image%20safety%20check&tag=loopbg-22"
affiliate_advertiser: "Amazon"

---

AI 이미지 생성은 간편한 한편, 입력하는 소재, 지시, 완성된 이미지, 그다음의 다룸 어디에나 확인할 점이 있습니다. 재택근무나 부업에서 이미지를 만들 때, 생성의 전후로 무엇을 확인할지를 '입력·지시·출력·출처'의 넷으로 나눠 정리합니다.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="AI 이미지 생성의 안전 확인은 입력, 지시, 출력, 출처의 순으로 한다">
<defs><marker id="arr-ai-image-safety-check" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. 입력</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-ai-image-safety-check)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. 지시</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-ai-image-safety-check)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. 출력</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-ai-image-safety-check)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. 출처</text>
</svg>
<figcaption>만들기 전에 입력과 지시를, 만든 후에 출력과 출처를 확인합니다.</figcaption>
</figure>

| 단계 | 확인할 것 | 놓치기 쉬운 점 |
| --- | --- | --- |
| 입력 | 소재의 권리, 본인의 동의, 개인정보의 유무 | 얼굴 사진이나 사원증이 찍힌 채로 보낸다 |
| 지시 | 실재하는 인물·브랜드·기만적인 내용을 피한다 | 분위기의 뜻이 특정 인물로 기운다 |
| 출력 | 문자·숫자·손가락·로고·그려진 방식의 치우침 | 언뜻 깨끗해서 확인을 건너뛴다 |
| 출처 | 메타데이터, 생성 기록, 공개 전의 재확인 | 게시 후에 메타데이터가 사라진다 |

## 입력하기 전에, 소재의 출처와 권리를 확인한다

참조 이미지, 얼굴 사진, 고객의 자료, 로고가 들어간 사진은 입력한 시점에 외부 서비스로 보내집니다. 내가 만든 소재인지, 본인의 동의가 있는지, 업무 데이터를 외부로 보내도 되는지를 먼저 확인합니다. 얼굴 사진이나 어린이가 찍힌 사진, 사원증이 찍힌 이미지는 특히 신중하게 다룹니다. OpenAI의 이용 정책도 타인의 프라이버시를 침해하는 쓰임이나, 동의 없는 닮은 모습의 이용을 금지하고 있습니다. 넘기기 전의 정리는 [AI 이미지 생성에 넘기는 데이터 정리](/sns-affiliate-loop/ko/2026/12/15/ai-image-data-prep/)에 정리되어 있습니다.

## 지시는 '만들어도 되는 것'부터 정한다

실재하는 인물을 닮게 만든 이미지, 미성년자를 성적으로 그리는 내용, 사람을 속이는 가짜 증명 이미지, 브랜드의 로고를 그대로 재현하는 지시는 피합니다. OpenAI의 이용 정책은 본인의 동의 없이, 진정성을 오인하게 하는 형태로 닮은 모습이나 목소리를 쓰는 것을 금지하고 있습니다. Google의 생성 AI 금지 용도 정책도 속이는 목적의 사칭이나, 사람만이 만들었다고 거짓하는 출처의 오인을 들고 있습니다. 전하고 싶은 내용을 먼저 적어 내고, 인물이나 브랜드에 기대지 않고 표현할 수 없는지 생각합니다.

## 차단되면 회피하지 말고, 지시를 바꾼다

안전 필터로 생성이 멈추는 일이 있습니다. 말을 다르게 바꿔 빠져나갈 길을 찾지 말고, 목적으로 돌아가 지시를 다시 세웁니다. Google의 정책도 안전 필터나 부정 이용 대책을 회피하는 행위를 금지하고 있습니다. 설명용 도해라면 실재하는 인물을 추상적인 도형으로 바꾸거나, 사진 대신 표나 그림으로 설명하는 같은 대안을 고릅니다. 교육·기록·과학·예술상의 배려에서 예외가 인정되는 경우도 있지만, 스스로 판단하지 말고 서비스가 제시하는 절차를 따릅니다.

## 출력은, 사실과 겉모습을 모두 확인한다

생성된 이미지는 언뜻 깨끗해도, 손가락이나 문자가 무너져 있거나, 수량이 맞지 않거나, 실재하는 로고나 인물과 닮은 경우가 있습니다. 자료나 기사에 쓴다면 찍힌 인물, 배경, 문자, 숫자를 하나씩 확인합니다. 인물의 그려진 방식도, 역할이나 연령, 성별, 국적이 특정한 이미지로 치우치지 않았는지 다시 봅니다. 문자를 정확하게 읽히고 싶은 도해나, 요소의 위치가 의미를 갖는 도해에는 어울리지 않는 경우도 있습니다. 쓸 곳의 판단은 [AI 이미지 생성의 용도 구분](/sns-affiliate-loop/ko/2026/12/15/ai-image-when-to-use/)이 참고가 됩니다.

## 이력과 기록을 남기고, 공개 전에 다시 본다

C2PA는 디지털 콘텐츠의 출처와 편집을 기록하기 위한 기술 표준 'Content Credentials'를 제공합니다. 대응 서비스에서는 생성물에 출처 정보가 붙지만, SNS 등에 게시하면 메타데이터가 사라지는 일도 있습니다. 서비스명, 모델, 날짜, 프롬프트, 참조 소재, 수정 이력, 확인자를 표로 남겨, 이미지를 바꿔 끼우거나 삭제할 수 있는 상태로 둡니다. 저작권과의 관계는 일본 문화청의 'AI와 저작권에 관한 생각'과 체크리스트 & 가이던스도 참고가 됩니다. 공개·납품 전의 권리 확인은 [AI로 이미지를 만들기 전의 안전 체크리스트](/sns-affiliate-loop/ko/2026/12/12/ai-image-generation-safety-checklist/) 글을 따라 합니다.

## 정리

- 입력은 소재의 권리와 개인정보의 유무를 먼저 확인한다
- 실재하는 인물·브랜드·사람을 속이는 이미지를 지시하지 않는다
- 차단되면 회피하지 않고, 목적으로 돌아가 지시를 바꾼다
- 출력은 문자·숫자·유사·치우침을 본다
- 출처와 생성 기록을 남기고, 공개 전에 권리를 다시 확인한다

함께 읽을 거리: [AI 번역을 안전하게 쓰는 확인 — 넣는 정보·나오는 번역문·남기는 근거를 나눠 보기](/sns-affiliate-loop/ko/2026/12/15/ai-translation-safety-check/), [AI 회의록을 안전하게 쓰는 확인 — 넘기기 전·나온 뒤·공유하기 전에 볼 포인트](/sns-affiliate-loop/ko/2026/12/15/ai-minutes-safety-check/)

## 출처

- OpenAI "Usage policies": [페이지](https://openai.com/policies/usage-policies/) (확인일: 2026-12-15)
- Google "Generative AI Prohibited Use Policy": [페이지](https://policies.google.com/terms/generative-ai/use-policy) (확인일: 2026-12-15)
- 일본 문화청 "AI와 저작권": [페이지](https://www.bunka.go.jp/seisaku/chosakuken/aiandcopyright.html) (확인일: 2026-12-15)
- C2PA "Home": [페이지](https://c2pa.org/) (확인일: 2026-12-15)
