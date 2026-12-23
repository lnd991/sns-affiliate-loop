---
layout: "post"
title: "AI 번역의 출력 검증 — 합격 기준과 틀림의 분류부터 시작하는 평가 절차"
description: "AI 번역의 번역문을 어디까지 허용할지 먼저 정하고, 틀림을 분류해 세고, 샘플의 고르는 법과 기록 방법을 맞춰, 같은 조건에서 비교할 수 있게 하는 절차를 정리합니다."
category: ai
translation_key: ai-translation-verify-output
lang: ko
permalink: /ko/2026/12/15/ai-translation-verify-output/
date: "2026-12-15 00:00:00 +0900"
image: "/assets/img/post-52179.svg"
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=ai%20translation%20verify%20output&tag=loopbg-22"
affiliate_advertiser: "Amazon"

---

AI 번역의 번역문은, 자연스러워 보여도 의미가 반전해 있거나 숫자가 하나 빠져 있을 때가 있습니다. 반대로 조금 허술한 말투라도, 읽는 사람이 이해하고 바르게 행동할 수 있다면 충분합니다. 그래서 '그럴듯한지'가 아니라, 용도별 합격 기준을 먼저 정하고, 틀림을 분류해 세고, 매번 같은 절차로 비교할 수 있는 형태로 만듭니다.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="AI 번역의 검증은 합격 기준을 정하고, 틀림을 분류하고, 샘플을 확인하고, 기록해서 비교하는 순으로 진행한다">
<defs><marker id="arr-ai-translation-verify-output" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. 기준을 정한다</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-ai-translation-verify-output)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. 틀림을 분류</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-ai-translation-verify-output)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. 샘플 확인</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-ai-translation-verify-output)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. 기록해서 비교</text>
</svg>
<figcaption>검증은 기준부터 시작해, 센 틀림과 조건을 기록해서, 다음번과 같은 잣대로 비교합니다.</figcaption>
</figure>

## 먼저 '합격'의 기준을 정한다

처음에 평가의 기준을 정합니다. 누가 읽는 문서인지, 틀리면 무엇이 일어나는지, 어디까지의 틀림을 허용할지를, 번역문을 보기 전에 말로 옮깁니다. 계약·의료·안전에 관련된 문은 중대한 틀림이 한 건이라도 있으면 불합격, 안내 메일이라면 가벼운 틀림이 몇 건까지 같은 선을 그어 둡니다. 기준을 나중에 정하면, 번역문의 인상에 맞춰 선이 움직입니다. 원문의 넘기는 방법은 [AI 번역을 쓰기 전의 확인 체크리스트](/sns-affiliate-loop/ko/2026/12/12/ai-translation-review-checklist/) 글에서 정리하고 있습니다.

## 틀림을 분류해서 센다

'여기저기 이상하다'라고만 기록하면, 다음에 비교할 수 없습니다. MQM의 오류 유형은 용어, 정확성, 언어적 관습(유창함), 양식, 로케일 관습, 읽는 사람에의 적합, 디자인과 마크업의 7개의 큰 차원으로 구성되어 있습니다. 용도에 맞춰 항목을 좁히고, 매번 같은 항목을 씁니다. 정확성은 '누락·추가·오역', 용어는 '지정한 번역어와 다르다'처럼 증상을 짧게 덧붙입니다. 같은 곳에 여러 틀림을 겹치면 건수가 부풀어 오르므로, 가장 무거운 것을 하나로 합니다. 원문 자체가 수상할 때는, 번역문의 틀림과는 별도의 칸으로 나눕니다.

| 차원 | 볼 예 | 놓치기 쉬운 점 |
| --- | --- | --- |
| 정확성 | 부정의 반전, 조건의 누락, 주어의 바꿔 씀 | 유창하게 읽히므로 의미의 어긋남이 눈에 띄지 않는다 |
| 용어 | 제품 이름, 직책, 업무 용어의 번역어가 제각각 | 유의어로 바꿔 말해 다른 것으로 보인다 |
| 로케일 관습 | 날짜, 통화, 주소, 단위의 형식 | 원문의 형식을 그대로 남겨 버린다 |
| 디자인과 마크업 | 제목, 표의 행, 링크, Markdown 기호 | 번역문만 붙여 넣어 구조가 부서진다 |

## 전문을 읽을지, 샘플을 뽑을지

MQM의 가이드라인은 전문 평가가 가장 안전하지만, 비용의 면에서 샘플 평가가 많다고 설명합니다. 뽑는 방법에는 무작위와 층별이 있습니다. 층별에서는 제목이나 머리, 표·캡션·각주, 기계 번역인 채의 구간 등 위험의 치우침을 의식해 고릅니다. 뽑는 방법과 범위는 기록하고, 다음번에도 같은 조건으로 합니다. 매번 다른 곳을 읽으면, 개선된 것인지, 쉬웠던 것인지를 구별할 수 없습니다.

## 숫자·고유명사·구조는 기계적으로 대조한다

사람에 의한 읽기 전에, 정해진 대조를 마칩니다. 원문과 번역문의 숫자를 나란히 놓고, 금액, 날짜, 모델명, 비율이 일치하는지 봅니다. URL, 코드, 제품 이름이 번역문에서 변하지 않았는지도 검색으로 확인합니다. 제목의 수, 표의 행과 열, 개조식의 항목 수도 셉니다. 표의 수치 검산은 [AI가 만든 표의 수치를 검산하는 절차](/sns-affiliate-loop/2026/12/15/iteration-184-ai-check-table-numbers/) 글이 그대로 쓰입니다. 이 단계의 틀림은 '기계 체크'로 사람에 의한 평가와 나눠 기록하면, 번역문의 품질과 작업의 품질을 나눠 볼 수 있습니다.

## 비교할 수 있는 형태로 기록한다

한 번의 평가에서는, 모델명과 버전, 날짜, 프롬프트, 용어집이나 스타일 지정, 원문, 번역문, 판정자, 각 틀림의 분류와 중대도, 합부를 남깁니다. 용어집이나 스타일 규칙을 고쳤을 때는, 같은 테스트 세트로 다시 번역해 앞뒤를 비교합니다. DeepL의 API는 용어집으로 번역어를 고정하고, 스타일 규칙으로 날짜나 숫자, 문장부호의 형식을 지정할 수 있으며, 번역 메모리로 승인된 번역을 재사용할 수 있습니다. 설정을 바꿨을 때는, 좋아진 곳과 나빠진 곳을 둘 다 봐서 채용을 정합니다. 다시 번역할지 손으로 고칠지도 틀림의 종류로 나눕니다. 용어는 용어집으로, 문체는 손으로 고치고, 의미가 무너지는 구간은 조건을 바꿔 다시 번역합니다.

## 자주 있는 함정

- 유창함에 끌려, 의미의 틀림을 놓친다
- AI에 내 번역을 채점하게 하고, 그 결과를 그대로 합격으로 한다
- 역번역으로 되돌린 문장이 비슷하다는 것만을 근거로 삼는다
- 테스트 세트를 매번 바꿔, 개선을 비교할 수 없게 만든다

마지막은, [AI 번역문의 확인 절차](/sns-affiliate-loop/ko/2026/12/15/ai-translation-review-check/)처럼 원문과 번역문을 나란히 놓고 마무리합니다.

## 정리

- 합격 기준은, 번역문을 보기 전에 정한다
- 틀림은 같은 분류와 중대도로 센다
- 샘플은 뽑는 방법을 기록하고, 매번 같은 조건으로 한다
- 숫자와 구조는 기계적으로 대조하고, 사람의 평가와 나눠 남긴다
- 설정을 바꿨을 때는 같은 테스트 세트로 앞뒤를 비교한다

## 출처

- MQM Council "The MQM Error Typology": [페이지](https://themqm.org/mqm-pillars/typology/) (확인일: 2026-12-15)
- MQM Council "Sampling": [페이지](https://themqm.org/guidance/sampling/) (확인일: 2026-12-15)
- 일본번역연맹 "번역 품질 평가 가이드라인": [페이지](https://www.jtf.jp/tips/translation_quality_guidelines) (확인일: 2026-12-15)
- DeepL "Customize": [페이지](https://developers.deepl.com/docs/customize/overview.md) (확인일: 2026-12-15)
