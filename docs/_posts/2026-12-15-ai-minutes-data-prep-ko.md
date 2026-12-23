---
layout: "post"
title: "AI 회의록에 넘기는 데이터 정리 — 음성·자료·참가자 정보를 갖추는 절차"
description: "AI 회의록의 정확도는 입력 데이터로 정해집니다. 회의의 목적, 음성과 받아쓰기, 배포 자료와 참가자 이름, 가릴 정보, 안건별 구분을 넘기기 전에 정리하는 절차를 정리합니다."
category: ai
translation_key: ai-minutes-data-prep
lang: ko
permalink: /ko/2026/12/15/ai-minutes-data-prep/
date: "2026-12-15 00:00:00 +0900"
image: "/assets/img/post-52188.svg"
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=ai%20minutes%20data%20prep&tag=loopbg-22"
affiliate_advertiser: "Amazon"

---

회의의 음성이나 자료를 그대로 AI 회의록에 넘기면, 요점이 흐려지거나 말하지 않은 내용이 보충되기도 합니다. AI 회의록의 결과는 요약의 지시보다 입력 데이터에 따라 크게 달라집니다. 여기서는 회의의 전후로 갖춰 둘 데이터와, 넘기기 전에 다시 보는 순서를 정리합니다.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="AI 회의록에 넘기는 데이터는 목적과 안건, 음성과 원고, 자료와 참가자, 가릴 정보와 구분을 순서대로 정리한다">
<defs><marker id="arr-ai-minutes-data-prep" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. 목적과 안건</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-ai-minutes-data-prep)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. 음성과 원고</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-ai-minutes-data-prep)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. 자료·참가자</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-ai-minutes-data-prep)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. 가리고·나누기</text>
</svg>
<figcaption>목적부터 순서대로 데이터를 갖추고, 마지막에 개인정보를 가리고 안건별로 나눕니다.</figcaption>
</figure>

## 먼저 '무엇을 남길지'를 정한다

AI에 넘기기 전에, 회의의 목적과 남기고 싶은 것을 한 줄로 정합니다. 결정 사항인지, ToDo인지, 논의의 흐름인지, 발언의 원문인지에 따라 필요한 데이터가 달라집니다. 안건(아젠다)이 있으면 그 제목을 그대로 구분의 단위로 쓸 수 있습니다. 참가자에게 '이 회의는 AI로 기록합니다'라고 미리 알려 두는 것도, 나중의 확인을 줄입니다. 회의별 어울림은 [AI 회의록의 용도 구분](/sns-affiliate-loop/ko/2026/12/15/ai-minutes-when-to-use/)에서 정리하고 있습니다.

## 음성과 받아쓰기를 갖춘다

음성과 원고는 AI 회의록의 중심이 되는 데이터입니다. Google Meet의 도움말에서는 받아쓰기에 포함되는 것은 회의에서 말해진 말뿐이며, 채팅의 발언은 포함되지 않는다고 되어 있습니다. 받아쓰기는 주최자의 Google Drive에 저장되고, 일시 정지는 할 수 없으며, 시작할 때마다 다른 파일이 만들어집니다. 회의가 길어질수록 처리에 시간이 걸린다는 점도 안내되어 있습니다.

녹화에는 8시간의 상한이 있고, 자막을 함께 저장할 수도 있습니다. 그래서 회의가 도중에 끊기거나 여러 파일로 나뉠 때는, 시각과 안건의 메모를 붙여 앞뒤 관계를 보충합니다. 듣기 어려운 부분에는 표시를 하고, 필요하면 배포 자료로 내용을 확인해 둡니다.

## 자료와 참가자 이름을 먼저 넘긴다

회의록의 틀림은 고유명사나 약어의 듣는 틀림에서 생기기 쉽습니다. 배포 자료, 안건, 참가자의 이름과 역할, 사내에서만 통하는 약어의 뜻을 음성과 함께 넘겨 두면, AI가 문맥을 잘못 이해하기 어려워집니다. 표나 그래프는 모양이 무너질 수 있으므로, 요점만 글로 뽑아 내면 다루기 쉬워집니다. 파일 이름에도 날짜와 회의 이름을 넣어, 나중에 대응 관계를 따라갈 수 있게 합니다.

## 개인정보와 기밀 정보를 뺀다

녹음과 받아쓰기에는, 동의와 공유 범위의 확인이 필요합니다. 이름이나 연락처, 건강, 평가 등 요약에 불필요한 정보는 가리거나 줄입니다. 개인정보의 다룸이 불안할 때는, 일본 개인정보보호위원회가 공개하는 가이드라인(통칙편 등)을 확인합니다.

외부의 AI 서비스에 넘길 때는, 학습에 쓰이는지 보존 기간은 어떤지도 확인합니다. OpenAI의 법인용 설명에서는 기본 설정으로는 고객 데이터를 모델의 학습에 쓰지 않으며, Enterprise 등 일부 플랜에서는 보존 기간을 고를 수 있다고 되어 있습니다. 다만 개인용과 법인용, 플랜에 따라 조건이 다르므로, 계약 내용과 자사의 규칙을 맞춰 봅니다.

## 긴 회의는 안건으로 나눈다

전부를 한꺼번에 넘기면, 요점이 앞뒤로 섞이는 일이 있습니다. 안건별로 나누고, 각 구분의 처음에 '일시·안건·참가자·자료 이름'을 적습니다. 구분마다 '결정 사항만' 'ToDo만'이라고 부탁하고, 전체의 요약은 마지막에 정리하면, 결과를 확인하기 쉬워집니다. AI에는 '자료에 없는 것은 보충하지 않는다' '불명확한 점은 불명확하다고 쓴다'고 미리 전해 둡니다.

## 넘기기 전의 체크리스트

| 항목 | 확인할 것 |
| --- | --- |
| 목적 | 무엇을 남길 회의인가, 산출물이 정해져 있는가 |
| 음성·원고 | 빠진 부분이나 여러 파일, 듣기 어려운 부분의 표시 |
| 자료·이름 | 배포 자료, 참가자 이름, 약어의 뜻 |
| 기밀 | 동의, 가릴 정보, 보존 기간과 공유 범위 |
| 구분 | 안건별 분할과, 각 구분의 제목 |
| 지시 | 데이터와 지시를 나누고, 출력의 형식을 지정한다 |

넘긴 후에도, 고유명사와 수치는 사람이 대조합니다. 원고를 고칠 때의 절차는 [AI 받아쓰기 원고를 고칠 때의 확인](/sns-affiliate-loop/2026/12/15/ai-transcript-proofread-check/) 글에, 회의록 전체의 확인 항목은 [AI 회의록을 일에 쓰는 체크리스트](/sns-affiliate-loop/2026/12/13/ai-meeting-minutes-checklist/) 글에 정리되어 있습니다.

## 정리

- 목적과 산출물을 먼저 정하고, 안건을 제목의 단위로 삼는다
- 받아쓰기는 여러 파일이 될 수 있으므로, 시각과 안건으로 앞뒤를 보충한다
- 자료·참가자 이름·약어를 넘겨, 고유명사의 틀림을 줄인다
- 개인정보는 가리고, 외부 서비스의 학습 이용과 보존 기간을 확인한다
- 긴 회의는 나누고, 불명확한 점은 불명확하다고 쓰도록 지시한다

함께 읽을 거리: [AI 번역에 넘기는 데이터 정리 — 원문·용어·기호를 갖추는 절차](/sns-affiliate-loop/ko/2026/12/15/ai-translation-data-prep/)

## 출처

- Google Meet 도움말 "Use Transcripts with Google Meet": [페이지](https://support.google.com/meet/answer/12849897) (확인일: 2026-12-15)
- Google Meet 도움말 "Record a video meeting": [페이지](https://support.google.com/meet/answer/9308681) (확인일: 2026-12-15)
- OpenAI "Enterprise privacy at OpenAI": [페이지](https://openai.com/enterprise-privacy/) (확인일: 2026-12-15)
- 일본 개인정보보호위원회 "개인정보보호법 등": [페이지](https://www.ppc.go.jp/personalinfo/) (확인일: 2026-12-15)
