---
layout: "post"
title: "AI 번역문의 확인 절차 — 용어·숫자·어미를 원문과 나란히 고치기"
description: "AI 번역문을 확인할 때 원문과의 대응, 용어의 통일, 숫자와 고유명사, 존댓말과 명령형의 섞임을 순서대로 고치는 절차를 정리합니다."
category: ai
translation_key: ai-translation-review-check
lang: ko
permalink: /ko/2026/12/15/ai-translation-review-check/
date: "2026-12-15 00:00:00 +0900"
image: "/assets/img/post-52032.svg"
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=ai%20translation%20review%20check&tag=loopbg-22"
affiliate_advertiser: "Amazon"

---

AI 번역은 빠르게 하역문을 만들 수 있지만, 계약서나 안내문에서는 용어의 어긋남이나 주어의 바꿔 씀이 그대로 남습니다. 유창함만으로 판단하지 말고, 원문과 나란히 놓고 의미가 반전하지 않았는지, 용어가 맞춰져 있는지를 확인합니다. 짧은 문장으로 나눠 비교하면 틀림을 알아차리기 쉬워집니다.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="번역 확인은 원문을 나누고, 용어를 맞추고, 수치를 확인하고, 소리 내어 확인하는 순으로 진행한다">
<defs><marker id="arr52032" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. 원문을 나눈다</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr52032)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. 용어를 맞춘다</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr52032)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. 수치를 확인</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr52032)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. 소리 내어 확인</text>
</svg>
<figcaption>원문과 번역문을 나란히 놓고, 한 문장씩 대응을 확인합니다.</figcaption>
</figure>

## 원문과 번역문을 한 문장씩 나란히 놓는다

원문과 번역문을 단락이 아니라 문 단위로 나란히 놓고, 주어·서술어·부정이 대응하고 있는지 봅니다. '~하지 않는다' '~할 수 있을 때까지' '~인 경우에'는 반전하기 쉬운 곳입니다. 생략된 주어는 누구의 동작인지 알 수 있게 보충합니다. 표나 제목은, 항목의 순서가 바뀌지 않았는지도 확인합니다.

## 용어와 표기의 통일표를 만든다

회사 이름, 제품 이름, 직책, 업무 용어는, 처음 나온 곳에서 번역 방법을 정해 전문에 적용합니다. 유의어가 섞이면 다른 것으로 보입니다. 용어집이 있으면 그것을 따르고, 없으면 자기용 대응표를 저장합니다. 존댓말·평서문, 명령형의 강약도 읽는 사람에 맞춰 맞춥니다. Google Translate Help에서도 문서나 웹 사이트의 번역 기능의 쓰는 법이 안내되지만, 업무 문장은 용어 확인을 따로 합니다.

## 숫자·고유명사·증상부터 고친다

| 신경 쓰이는 곳 | 의심할 것 | 확인할 것 |
| --- | --- | --- |
| 금액이나 날짜가 맞지 않는다 | 자릿수·단위·연호의 읽는 틀림 | 원문의 표와 맞춰 본다 |
| 사람의 이름이 바뀐다 | 고유명사의 바꿔 씀 | 원문의 철자와 일치시킨다 |
| 공손해야 할 것이 명령형으로 들린다 | 어미의 기계적인 변환 | 읽는 사람에 맞춰 고친다 |
| 한 문장이 길고 주어가 불명확하다 | 종속절의 바꿔 씀 | 문장을 나누고, 주어를 보충한다 |

기밀 정보나 개인정보가 포함된 원문은, 외부 서비스에 붙여 넣기 전에 사내 규칙을 확인합니다. OpenAI의 이용약관에서도 출력은 정확하지 않을 수 있으므로 사실 정보의 유일한 출처로 의존하지 말고, 이용 전에 평가할 것이 요구되어 있습니다. 중요한 계약·의료·법률 관련의 문은, 1차 정보와 전문가의 확인을 전제로 합니다.

## 정리

- 원문과 번역문을 문 단위로 나란히 놓고, 부정과 주어의 대응을 확인한다
- 고유명사와 업무 용어는 대응표를 만들어, 전문에서 통일한다
- 숫자·날짜·단위는 원문의 표로 돌아가 대조한다
- 기밀 정보는 붙여 넣기 전에 다룸을 확인하고, 중요한 문은 1차 정보로 뒷받침한다

초안의 단계는 [AI 기사의 체크리스트](/sns-affiliate-loop/ko/2026/12/11/ai-article-writing-checklist/) 글, 갖춘 후의 재검토는 [AI 라이팅의 퇴고 체크](/sns-affiliate-loop/2026/12/13/ai-writing-revision-checklist/) 글도 참고하세요.

## 출처

- Google Translate Help "Translate documents & websites": [페이지](https://support.google.com/translate/answer/2534559) (확인일: 2026-12-15)
- OpenAI "Terms of Use": [페이지](https://openai.com/policies/terms-of-use/) (확인일: 2026-12-15)
- Google Gemini Apps Help "Gemini Apps Privacy Hub": [페이지](https://support.google.com/gemini/answer/13594961) (확인일: 2026-12-15)
