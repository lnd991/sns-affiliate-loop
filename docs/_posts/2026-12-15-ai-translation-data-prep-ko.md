---
layout: "post"
title: "AI 번역에 넘기는 데이터 정리 — 원문·용어·기호를 갖추는 절차"
description: "AI 번역에 원문을 넘기기 전에 목적을 정하고, 불필요한 요소를 빼고, 문장을 짧게 나누고, 용어집과 끼워 넣기 기호를 지키는 정리 절차를 정리합니다."
category: ai
translation_key: ai-translation-data-prep
lang: ko
permalink: /ko/2026/12/15/ai-translation-data-prep/
date: "2026-12-15 00:00:00 +0900"
image: "/assets/img/post-52189.svg"
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=ai%20translation%20data%20prep&tag=loopbg-22"
affiliate_advertiser: "Amazon"

---

AI 번역의 결과가 부자연스러울 때, 원인은 번역문 쪽만이 아니라 넘긴 원문에 있는 경우가 적지 않습니다. 원문을 짧게 정리하고, 용어를 정하고, 기호의 위치를 지키는 것만으로도 번역문의 확인은 편해집니다. AI 번역에 넘기기 전의 정리 절차를 정리합니다.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="AI 번역에 넘기는 데이터는 목적, 원문, 용어, 기호의 순서로 갖춘다">
<defs><marker id="arrow-ai-translation-data-prep" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. 목적</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arrow-ai-translation-data-prep)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. 원문</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arrow-ai-translation-data-prep)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. 용어</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arrow-ai-translation-data-prep)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. 기호</text>
</svg>
<figcaption>원문을 그대로 넘기지 말고, 목적·원문·용어·기호의 순서로 갖춥니다.</figcaption>
</figure>

## 목적과 읽는 사람을 먼저 정한다

'무엇을 위해 번역하는지'를 한 문장으로 적습니다. 자료를 읽는 것만이라면 대의(大意)로 충분하지만, 고객에게 보내는 메일이나 공개하는 안내문은 그대로 쓸 수 있는 정확성이 필요합니다. 사내용과 고객용은 설명을 보완하는 방법이 다릅니다. 문체, 날짜와 통화의 쓰는 법, 번역할지 망설여지는 상품 이름도 이 단계에서 정하면 수정이 줄어듭니다. 용도별 도구의 고르는 법은 [AI 번역의 용도 구분](/sns-affiliate-loop/ko/2026/12/15/ai-translation-when-to-use/) 글에서 정리하고 있습니다.

## 원문에서 번역하지 않아도 되는 것을 뺀다

PDF나 웹 페이지에서 복사한 원문에는, 페이지 번호, 헤더, 목차, 광고, 각주의 찌꺼기, OCR의 잘못된 인식 등 번역할 필요가 없는 요소가 섞입니다. 이것을 남기면 짧은 단편이 대량으로 번역되어, 본문의 연결이 알기 어려워집니다. 본문만 뽑아 내고, 단락 도중의 줄바꿈은 이어 붙이고, 한 줄에 뭉친 여러 단락은 나눕니다. 표는 셀별로 확인하고, 병합 셀이나 빈칸에는 표시를 합니다. 그림의 캡션이나 표의 제목은 본문과 나눠 다룹니다.

## 한 문장을 짧게, 한 단락을 한 주제로 나눈다

AI 번역은, 한 문장이 길고, 주어가 생략되고, 지시어가 많을수록 잘못 읽기 쉬워집니다. 한 문장에 두 개 이상의 화제가 들어간다면, 의미의 끊어지는 지점에서 나눕니다. '~하지 않는다'라는 조건이나 'A인 경우는 B'의 대응 관계는, 나눈 뒤에도 이어지도록 합니다. '이것' '그것' '동일 회사'는 구체적인 이름으로 바꿉니다. 한 단락에는 한 주제만 놓고, 절차는 개조식으로 합니다. 제목은 본문과 섞지 않고 독립된 짧은 문으로 하면, 번역문에서도 구조가 유지됩니다.

## 용어집과 표기 규칙을 먼저 만든다

고유명사와 업무 용어는 번역하기 전에 정합니다. Cloud Translation의 용어집은 분야 고유의 용어를 일관되게 번역하는 사전으로, 1단어 또는 5단어 미만의 짧은 표현에 어울립니다. 파일은 TSV·CSV·TMX를 쓸 수 있고, TSV/CSV는 제목 행 없이, 언어는 등록 시에 지정합니다. 기본 설정에서는 대문자와 소문자를 구별합니다. DeepL의 용어집도 TSV/CSV의 대역(對譯)을 등록할 수 있으며, 크기나 1항목의 길이에 상한이 있습니다. Azure Translator의 문서 번역도 CSV·XLIFF·TSV의 용어집에 대응합니다. 상품 이름, 회사 이름, 직책, 번역하지 않는 약어를 넣고, 존칭이나 날짜의 형식, 단위의 표기도 별도의 표로 정리합니다.

## 끼워 넣기 기호와 서식을 부수지 않는다

서식과 기호는, 번역문에서 사라지거나 움직이기 쉬운 부분입니다. HTML의 태그, Markdown의 기호, 끼워 넣기 변수({name} 등), URL, 메일 주소, 코드, 파일 이름은 번역의 대상이 아닙니다. 포함되어 있다면, 고유한 임시 토큰으로 바꿔 번역하고, 번역 후에 원래대로 되돌리면 확실합니다. 임시 토큰은 본문에 나타나지 않는 문자열로 하고, 대응표를 남깁니다. 표는 열의 순서를 맞추고, 줄바꿈 코드와 문자 코드(UTF-8)도 확인합니다.

## 보내기 전의 체크리스트

보내기 전에는, 다음 항목을 위에서부터 확인합니다.

| 확인하는 장소 | 자주 나타나는 무너짐 | 넘기기 전의 대처 |
| --- | --- | --- |
| 이름·연락처·고객 이름 | 개인정보나 기밀이 원문에 남는다 | 치환·삭제하고, 서비스 쪽의 다룸을 확인한다 |
| 제목·줄바꿈 | 단락이 도중에 끊긴다 | 단락 단위로 되돌리고, 제목을 나눈다 |
| 용어 | 같은 말이 다른 번역이 된다 | 용어집에 넣고, 번역할지 여부를 정한다 |
| 기호·변수 | 태그나 { }가 사라진다 | 고유한 임시 토큰으로 치환하고, 번역 후에 되돌린다 |
| 숫자·날짜·단위 | 자릿수 구분이나 형식이 바뀐다 | 형식을 정하고, 번역 후에 원문과 대조한다 |

일본 개인정보보호위원회는 생성 AI 서비스의 이용에 관한 주의 환기를 공표하고 있습니다. 이름이나 연락처 등이 포함된 원문은, 보내기 전에 서비스 쪽의 다룸을 확인하고, 필요하면 빼거나 바꿉니다. 파일 이름, 작성자, 변경 이력, 숨겨진 행이나 열도 확인하세요.

## 정리

- 목적과 읽는 사람을 정하고, 번역할 범위를 좁힌다
- 번역하지 않아도 되는 요소를 빼고, 한 문장을 짧게, 한 단락을 한 주제로 한다
- 용어집과 표기 규칙을 먼저 만들고, 끼워 넣기 기호는 임시 토큰으로 지킨다
- 보내기 전에 개인정보를 확인하고, 번역 후에는 원문과 나란히 확인한다

AI에 넘기기 전의 일반적인 데이터 정리는 [AI 채팅에 넘기는 데이터 정리](/sns-affiliate-loop/2026/12/15/ai-chat-data-prep/) 글을, 번역문의 확인은 [AI 번역문의 확인 절차](/sns-affiliate-loop/ko/2026/12/15/ai-translation-review-check/)를 참고하세요.

## 출처

- 일본 개인정보보호위원회 "생성 AI 서비스의 이용에 관한 주의 환기 등에 대하여": [페이지](https://www.ppc.go.jp/news/careful_information/230602_AI_utilize_alert) (확인일: 2026-12-15)
- Google Cloud "Creating and using glossaries (Advanced)": [페이지](https://cloud.google.com/translate/docs/advanced/glossary) (확인일: 2026-12-15)
- Microsoft Learn "What is Azure Translator document translation?": [페이지](https://learn.microsoft.com/en-us/azure/ai-services/translator/document-translation/overview) (확인일: 2026-12-15)
- DeepL "Create a glossary": [페이지](https://developers.deepl.com/docs/api-reference/glossaries) (확인일: 2026-12-15)
