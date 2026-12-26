---
layout: "post"
title: "AI 번역의 틀림 찾기 — 반전·누락·숫자를 우선해 원문과 대조하기"
description: "AI 번역의 오류를 의미의 반전·누락·추가·용어의 어긋남·표기의 어수선함으로 나누고, 원문과 대조해 찾는 순서와, 찾은 뒤의 기록 방법을 정리합니다."
category: ai
translation_key: ai-translation-find-errors
lang: ko
permalink: /ko/2026/12/15/ai-translation-find-errors/
date: "2026-12-15 00:00:00 +0900"
image: "/assets/img/post-52199.svg"
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=ai%20translation%20find%20errors&tag=loopbg-22"
affiliate_advertiser: "Amazon"

---

AI 번역은 문법적으로 자연스러운 문장을 돌려주는 경우가 많습니다. 하지만 자연스럽게 읽히는 것과, 원문의 의미를 바르게 전하는 것은 별개입니다. 오류는 의미가 반전하거나, 조건이 빠지거나, 숫자가 바뀌는 형태로 조용히 섞여 들어옵니다. 여기서는 번역문을 처음부터 끝까지 고르게 다시 읽는 대신, 오류가 나오기 쉬운 곳부터 순서대로 찾아 분류하는 절차를 정리합니다.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="AI 번역의 오류는 위험한 부분을 먼저 읽고, 원문과 나란히 놓고, 종류로 나누고, 다른 번역으로 확인하는 순서로 찾는다">
<defs><marker id="arrfinderrors" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. 위험 부분부터</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arrfinderrors)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. 원문과 나란히</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arrfinderrors)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. 종류로 나눈다</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arrfinderrors)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. 다른 번역으로 확인</text>
</svg>
<figcaption>모두를 고르게 읽지 말고, 오류가 나오기 쉬운 부분부터 순서대로 원문과 대응시켜 확인합니다.</figcaption>
</figure>

## 유창함은 바름의 증거가 되지 않는다

AI 번역의 출력은 앞뒤의 낱말에서 그럴듯한 문장을 이어 붙이기 때문에, 원문에 없는 보충을 넣거나 반대로 조건절을 빠뜨려도 한국어로는 매끄럽게 완성됩니다. 읽는 사람으로서 자연스럽게 느낄수록, 오류를 놓치기 쉬워집니다. 그래서 번역문만 반복해서 읽지 말고, 원문과 대응시키는 작업을 나눠 합니다. 용도별로 어디까지 사람이 확인할지는 [AI 번역의 용도 구분](/sns-affiliate-loop/ko/2026/12/15/ai-translation-when-to-use/) 글에서 정리하고 있습니다.

## 먼저 볼 곳을 정한다

전문을 고르게 읽으면 시간이 걸리고, 게다가 중요한 오류를 빠뜨립니다. 다음 요소를 포함하는 문장에는 표시를 하고, 거기부터 확인합니다.

- 숫자, 금액, 날짜, 시각, 단위, 모델명
- '~하지 않는다' '~까지' '~인 경우에 한한다' 등의 부정과 조건
- 사람 이름, 회사 이름, 제품 이름, 법령이나 규격의 이름
- 주어가 긴 문장, 수동태, '이것' '동일 회사' 같은 지시어
- 개조식의 항목 수와, 표의 행·열의 대응

Google 번역의 도움말에는 힌트와 조언, 오해를 불러일으킬 수 있는 표현에 관한 항목이 준비되어 있습니다. 기본적인 주의점을 파악한 다음, 내 문서에서 어디가 위험한지를 정합니다.

## 오류를 종류로 나눈다

MQM은 번역 품질을 평가하기 위한 틀로, 오류를 7개의 큰 분류로 나눕니다. 그중 Accuracy에는 원문에 없는 내용을 더하는 Addition, 의미를 바꿔 쓰는 Mistranslation, 정보를 빠뜨리는 Omission이 포함됩니다. 무작정 고치기보다 종류를 붙인 다음 고치면, 같은 원인의 오류를 한꺼번에 찾을 수 있습니다.

| 종류 | 번역문에서 자주 나타나는 형태 | 찾는 방법 |
| --- | --- | --- |
| 의미의 반전 | '~하지 않는다'가 '~한다'로, '이상'이 '이하'로 된다 | 부정·비교·기한의 문장을 원문과 한 단어씩 대조한다 |
| 누락 | 단서, 조건, 개조식의 한 항목이 사라진다 | 원문과 번역문의 항목 수·단락 수를 센다 |
| 추가 | 원문에 없는 설명, 수치, 주어가 늘어난다 | 원문에 없는 명사나 숫자에 선을 긋는다 |
| 용어의 어긋남 | 같은 말이 다른 번역어가 된다, 제품 이름이 일반 명사가 된다 | 처음 나온 번역어를 정하고, 전문에서 같은지 검색한다 |
| 표기·조판 | 단위, 통화, 전각·반각, 표의 위치가 어긋난다 | 숫자 앞뒤의 단위와 기호를 기계적으로 대조한다 |

## 원문과 나란히 놓고 확인한다

한 문장씩 대응시켜, 원문의 요소를 번역문에 옮겨 적어 갑니다. 단락 단위가 아니라 문 단위로 나누고, 원문의 명사·숫자·부정에 표시를 해서, 번역문에 해당하는 곳이 있는지 확인합니다. 번역문에서 원문으로 돌아가는 방향으로도 같은 일을 하면, 번역문에 끌리기 어려워집니다. 표는 행을 맞추고, 빈칸과 합계가 일치하는지 봅니다. 찾은 오류는 어느 분류인지 붙여 메모해 두면, 고친 뒤의 재확인이 편해집니다.

## 다른 번역 방법으로 약점을 찌른다

같은 문장을 원래의 언어로 다시 번역하는 역번역은, 의미의 어긋남을 표면에 내기 쉬운 방법입니다. 다만 역번역도 같은 종류의 바꿔 쓰기를 하므로, 바름의 증명이 되지는 않습니다. 어디까지나 발견의 보조로 쓰고, 최종 판단은 원문으로 합니다. 용어를 고정할 수 있는 도구에서는 용어집을 설정해, 같은 말이 흔들리지 않게 합니다. Azure Translator의 문서에는 레이아웃을 지키는 문서 번역이나, 번역 메모리로 자체 번역 시스템을 만드는 Custom Translator가 안내되어 있습니다. 도구의 기능이 늘어나도, 원문과 번역문의 대조는 남습니다. 확인의 세밀한 절차는 [AI 번역문의 확인 절차](/sns-affiliate-loop/ko/2026/12/15/ai-translation-review-check/)에 정리되어 있습니다.

## 정리

- 번역문이 자연스러워도 바르다고 볼 수 없다. 원문과의 대응으로 확인한다
- 숫자·부정·조건·고유명사·지시어를 먼저 본다
- 오류는 '반전·누락·추가·용어·조판'으로 나눠 기록한다
- 역번역은 발견의 보조로 쓰고, 최종 판단은 원문으로 한다

원문을 넘기기 전의 준비는 [AI 번역을 쓰기 전의 확인 체크리스트](/sns-affiliate-loop/ko/2026/12/12/ai-translation-review-checklist/) 글을 참고하세요.

함께 읽을 거리: [AI 회의록의 틀림 찾기 — 결정·숫자·이름·부정을 원문과 대조하는 절차](/sns-affiliate-loop/2026/12/15/ai-minutes-find-errors/)

## 출처

- MQM Council "The MQM Error Typology": [페이지](https://themqm.org/mqm-pillars/typology/) (확인일: 2026-12-15)
- Google Translate 도움말: [페이지](https://support.google.com/translate/?hl=ja) (확인일: 2026-12-15)
- Microsoft Learn "Azure Translator 문서": [페이지](https://learn.microsoft.com/ja-jp/azure/ai-services/translator/) (확인일: 2026-12-15)
