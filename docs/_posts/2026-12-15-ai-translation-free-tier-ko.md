---
layout: "post"
title: "AI 번역의 무료 한도 파악하기 — 문자 수·기능·데이터의 취급으로 비교하기"
description: "DeepL 무료판·Google Cloud Translation·Azure Translator의 공식 정보를 바탕으로, 무료 한도의 문자 수, 쓸 수 있는 기능, 세는 법의 차이, 내 용도에 부족하지 않은지의 산출 방법, 붙여 넣기 전의 데이터 확인을 정리합니다."
category: ai
translation_key: ai-translation-free-tier
lang: ko
permalink: /ko/2026/12/15/ai-translation-free-tier/
date: "2026-12-15 00:00:00 +0900"
image: "/assets/img/post-52194.svg"
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=ai%20translation%20free%20tier&tag=loopbg-22"
affiliate_advertiser: "Amazon"

---

AI 번역의 '무료로 쓸 수 있다'는 말은, 서비스에 따라 내용이 전혀 다릅니다. 화면에서 쓰는 번역 도구는 월의 문자 수와 기능으로 나뉘고, API는 월의 무료분이나 1시간당의 상한으로 나뉩니다. 숫자만의 비교에서는 기능이나 상한의 차이를 놓칩니다. 여기서는 각사의 공식 페이지에서 확인할 수 있었던 범위부터, 무료 한도의 읽는 법과 부족하지 않은지를 확인하는 절차를 정리합니다.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="무료 한도는 문자 수, 쓸 수 있는 기능, 데이터의 취급, 용도로 부족하지 않은지의 순으로 확인한다">
<defs><marker id="arrow-ai-translation-free-tier" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. 문자 수</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arrow-ai-translation-free-tier)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. 쓸 수 있는 기능</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arrow-ai-translation-free-tier)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="14">3. 데이터의 취급</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arrow-ai-translation-free-tier)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="14">4. 용도로 판단</text>
</svg>
<figcaption>문자 수의 크고 작음만으로 정하지 말고, 기능과 데이터의 취급까지 순서대로 확인합니다.</figcaption>
</figure>

## 무료 한도는 '문자 수·기능·데이터의 취급'의 셋으로 정해진다

무료 한도는 문자 수·기능·데이터의 취급의 셋으로 나눠 봅니다. 문자 수는 월당인지 1시간당인지에 따라, 오래 쓸 때의 거동이 달라집니다. 텍스트 번역이 되더라도 파일 번역, 용어집, 레이아웃 유지는 다른 한도인 경우가 있습니다. 무료판에서는 입력 내용의 다룸이 유료판과 다를 수 있으므로, 데이터의 취급은 문자 수보다 먼저 확인합니다.

## 도구형의 무료 한도: DeepL 무료판

DeepL의 요금 페이지에서는 무료판이 텍스트 번역 월 5만 문자, 파일 번역은 월 1회로 1파일 5MB까지, 용어집 1개(언어 쌍마다 5항목), 저장 번역 1건으로 되어 있습니다. 글을 화면에서 번역하기에는 충분하지만, PDF나 Word를 매일 번역하는 쓰임에는 어울리지 않습니다. 파일 번역의 횟수가 무료판에서 부족하지 않은지의 경계가 됩니다.

## API형의 무료 한도: Google Cloud Translation과 Azure Translator

API에도 무료분이 있습니다. Google Cloud Translation의 요금 페이지에서는 Basic·Advanced 모두 첫 달 50만 문자까지가 무료이며, 매월 10달러분의 크레딧으로 적용됩니다. 크레딧은 Basic과 Advanced의 합산이고 이월은 없으며, 정형화된 문서의 번역에는 적용되지 않습니다. Azure Translator의 요금 페이지에서는 무료인 F0층에서 월 200만 문자까지(표준 번역과 커스텀 번역 학습의 조합)가 무료로 되어 있습니다. 다만 Microsoft Learn의 제한 페이지에서는 F0가 1시간당 200만 문자, 1요청당 전체 대상 언어를 합쳐 5만 문자로 적혀 있습니다. API는 무료 한도를 넘으면 과금되므로, 카드의 등록 상태와 지출의 상한 설정을 먼저 확인합니다.

## 같은 문서라도 문자 수의 세는 법은 다르다

문자 수의 세는 법도 서비스마다 다릅니다. Google은 공백도 포함해 1문자(코드 포인트) 단위로 세며, 요청에 포함한 미번역 문자도 대상입니다. Azure는 대상 언어별로 세며, 예를 들어 3,000문자를 3개 언어로 번역하면 9,000문자분으로 다룹니다. DeepL은 월의 합계 문자 수로 나뉩니다. 같은 자료라도 번역할 언어의 수나 공백의 유무로 소모가 달라지므로, 단순히 비교할 수 없습니다.

## 내 용도에서 부족하지 않은지 산출한다

먼저 자주 번역하는 자료의 문자 수를 워드 프로세서의 문자 수 표시로 세고, 1회당의 문자 수에 월의 횟수를 곱합니다. 1만 문자의 자료를 월 5회라면 합계 5만 문자로, DeepL 무료판의 월 한도와 같은 규모입니다. 파일 번역은 문자 수와는 별도로 횟수의 한도도 소모합니다. 상한에 가까워지면, 의뢰를 짧게 나누기, 번역할 언어를 좁히기, 다른 서비스를 함께 쓰기의 순서로 대처합니다. 무엇을 어느 도구에 맡길지는 [AI 번역의 용도 구분](/sns-affiliate-loop/ko/2026/12/15/ai-translation-when-to-use/) 글에, AI 채팅 쪽의 무료 한도와의 차이는 [AI 채팅의 무료 한도 파악하기](/sns-affiliate-loop/ko/2026/12/15/ai-chat-free-tier/) 글에 정리되어 있습니다.

## 무료 한도를 쓰기 전에 확인할 데이터의 취급

입력한 원문의 다룸은, 무료판과 유료판에서 같다고 볼 수 없습니다. DeepL의 비교표에서는 무료판에는 '학습에 쓰지 않는다'의 항목이 붙지 않고, 유료 플랜에는 붙어 있습니다. 고객 이름, 계약 전의 자료, 인사 정보 등은 붙여 넣기 전에 사내 규칙과 프라이버시 정책을 확인하고, 필요하면 고유명사를 바꿉니다. 번역문의 확인 절차는 [AI 번역문의 확인 절차](/sns-affiliate-loop/ko/2026/12/15/ai-translation-review-check/)에 정리되어 있습니다.

## 정리

- 무료 한도는 문자 수·기능·데이터의 취급을 한 세트로 본다
- DeepL 무료판은 월 5만 문자·파일 월 1회, API는 Google이 월 50만 문자, Azure의 F0가 월 200만 문자
- 문자 수의 세는 법은 서비스마다 다르고, 번역할 언어의 수나 공백으로 소모가 달라진다
- 내 자료의 문자 수와 월의 횟수부터 산출하고, 상한이 가까우면 분할·병용으로 대처한다
- 기밀 문서는 무료판에 붙여 넣기 전에, 학습 이용의 설정과 약관을 확인한다

## 출처

- DeepL "Pricing": [페이지](https://www.deepl.com/en/pro) (확인일: 2026-12-15)
- Google Cloud "Cloud Translation pricing": [페이지](https://cloud.google.com/translate/pricing) (확인일: 2026-12-15)
- Microsoft Learn "Service limits - Translator": [페이지](https://learn.microsoft.com/en-us/azure/ai-services/translator/service-limits) (확인일: 2026-12-15)
- Microsoft Azure "Azure Translator in Foundry Tools pricing": [페이지](https://azure.microsoft.com/en-us/pricing/details/cognitive-services/translator/) (확인일: 2026-12-15)
