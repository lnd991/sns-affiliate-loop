---
layout: "post"
title: "AI 이미지 생성에 넘기는 데이터 정리 — 소재·형식·권리·기록의 순서로 갖추기"
description: "AI 이미지 생성에 참조 이미지나 소재를 넘기기 전에, 용도와 출력 형식의 결정, 소재의 역할 나눔, 파일 형식·크기의 통일, 권리와 개인정보 확인, 생성 기록 남기는 방법을 정리합니다."
category: ai
translation_key: ai-image-data-prep
lang: ko
permalink: /ko/2026/12/15/ai-image-data-prep/
date: "2026-12-15 00:00:00 +0900"
image: "/assets/img/post-52187.svg"
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=ai%20image%20data%20prep&tag=loopbg-22"
affiliate_advertiser: "Amazon"

---

AI 이미지 생성은 프롬프트만 넘기는 도구가 아닙니다. 기존 사진의 편집이나, 인물·상품의 참조 이미지 조합처럼 손에 있는 소재를 입력으로 쓰는 장면이 늘고 있습니다. 소재의 이름과 형식이 제각각이면 어느 이미지가 어떤 역할인지 알 수 없어 다시 만드는 일이 늘어납니다. 넘기기 전에 데이터를 '용도와 출력·소재의 역할·형식과 크기·권리와 기록'의 넷으로 나눠 정리하는 절차를 정리합니다.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="이미지 생성에 넘기는 데이터 정리는 용도와 출력, 소재의 역할, 형식과 크기, 권리와 기록의 순으로 진행한다">
<defs><marker id="arraidataprep" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. 용도와 출력</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arraidataprep)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. 소재의 역할</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arraidataprep)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. 형식과 크기</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arraidataprep)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. 권리와 기록</text>
</svg>
<figcaption>용도를 정한 뒤 소재를 고르고, 형식을 갖춘 다음, 권리 확인과 기록까지를 한 세트로 합니다.</figcaption>
</figure>

## 용도와 출력 형식을 먼저 정한다

먼저 이미지를 무엇에 쓰는지 정합니다. 블로그의 아이캐치, 자료의 삽화, SNS 게시물, 상품의 오려내기는 필요한 가로세로 비율도 해상도도 다릅니다. OpenAI의 이미지 생성 가이드는 출력 크기로 1024x1024(정사각형), 1536x1024(가로형), 1024x1536(세로형) 등을 제시하고, 커스텀 크기는 가로세로 모두 16의 배수, 비율은 1:3에서 3:1까지로 안내합니다. Google Cloud의 Imagen 가이드에도 1:1, 4:3, 3:4, 16:9, 9:16 비율이 정리되어 있습니다. 투명 처리가 필요하면 PNG나 WebP를 고릅니다. 어떤 이미지에 AI를 쓸지의 판단은 [AI 이미지 생성의 용도 구분](/sns-affiliate-loop/ko/2026/12/15/ai-image-when-to-use/)에서 정리하고 있습니다.

## 소재를 역할별로 나눈다

참조 이미지는 한꺼번에 넘기지 않고 한 장씩 역할을 정합니다. OpenAI의 프롬프트 가이드는 각 입력 이미지를 번호와 목적(피사체, 스타일, 의상, 배경 등)으로 특정하고, 어떻게 조합하며 어느 요소를 어디로 옮길지 설명하도록 권합니다. 폴더는 '피사체' '스타일' '배경' '문자'로 나누고, 파일 이름에도 역할을 넣습니다. 중복이나 오래된 판을 섞지 않도록 각 역할마다 최신 1~2장으로 좁힙니다.

| 소재 | 역할의 예 | 넘기기 전 확인 |
| --- | --- | --- |
| 인물 사진 | 피사체, 의상 | 본인의 동의, 배경에 찍힌 사람 |
| 상품 사진 | 형태, 질감 | 모델명이 최신인지, 배경 |
| 로고·문자 | 분위기, 제약 | 사용권, 생성 후에 겹칠 수 있는지 |
| 참조 이미지 | 스타일, 배색 | 입수처, 상업 이용 가능 여부 |

## 파일의 형식과 크기를 맞춘다

AI에 넘기기 전에 형식, 픽셀 수, 가로세로 비율, 파일 크기를 확인합니다. OpenAI의 이미지 생성 가이드에 따르면 편집의 입력은 PNG, JPEG, WebP 같은 래스터 이미지이며, SVG를 출력하는 경우에도 입력은 래스터가 전제입니다. 마크업(원으로 둘러싸는 지시용 투명 이미지)을 쓸 때는 원본 이미지와 같은 폭과 높이의 투명 PNG를 만듭니다. 원본 이미지와 주석 이미지는 각각 16,777,216픽셀까지, 주석 파일은 50MB까지입니다. 마스크의 형식과 크기는 모델과 엔드포인트에 따라 다르므로 서비스 사양을 확인합니다. 투명 처리를 하려면 배경을 오려낸 PNG를 준비하고, 출력 후에 불투명하게 되지 않았는지 눈으로 확인합니다. 파일 이름은 '날짜_용도_역할_연번'으로 하면 기록과 대조하기 쉬워집니다. 구도의 지정은 [AI 이미지 생성에서 구도를 지정하는 요령](/sns-affiliate-loop/ko/2026/12/15/iteration-180-ai-image-composition/) 글도 참고가 됩니다.

## 권리와 개인정보를 확인한다

소재에는 찍힌 사람의 동의와 이미지의 이용 허락이 관련됩니다. 인물이 찍힌 사진은 본인의 동의를 받은 것만 쓰고, SNS나 검색 결과에서 주운 이미지는 쓰지 않는 것이 원칙입니다. 고객의 사진, 대외비 자료, 타인의 작품이나 로고도 마찬가지로 사내 규칙과 서비스 약관을 확인합니다. 개인정보의 다룸은 일본 개인정보보호위원회의 '개인정보보호법 등'에서 확인할 수 있습니다. 사진에는 촬영 장소나 날짜·시각 같은 부수 정보가 남으므로, 넘길 용도의 복사본에서 불필요한 정보를 빼고, 원본 파일은 따로 보관합니다. 클라우드를 쓸 때는 학습에 쓰이지 않는 설정인지 보존 기간도 확인합니다. 익명화의 절차는 [AI에 넘기기 전에 데이터를 익명화하는 체크리스트](/sns-affiliate-loop/2026/12/13/ai-data-anonymization-checklist/) 글에 정리되어 있습니다.

## 생성 기록을 남긴다

다시 만드는 일을 줄이려면 무엇을 넘기고 무엇이 나왔는지 남깁니다. 비교하기 전에 대표적인 프롬프트, 참조 이미지, 출력을 기준으로 저장해 두면 나중의 차이를 비교하기 쉬워집니다. 비교할 때는 프롬프트, 참조 이미지, 크기, 품질, 출력 형식을 맞추고, 하나씩 조건을 바꿉니다. 표에는 날짜, 용도, 모델명, 프롬프트, 참조 이미지의 파일 이름과 입수처, 가로세로 비율, 출력 파일 이름, 채용 이유를 기록합니다. 같은 출력을 재현하고 싶을 때는 seed 같은 난수 설정을 쓸 수 있는지 공식 문서에서 확인합니다(대응 여부는 서비스에 따라 다릅니다).

## 정리

- 용도와 출력 형식(비율, 크기, 투명)을 먼저 정한다
- 참조 이미지는 역할별로 나누고, 최신 1~2장으로 좁힌다
- 형식·픽셀·크기의 제한을 확인하고, 원본 파일은 보존한다
- 인물·권리·개인정보의 확인과 생성 기록을 한 세트로 남긴다

## 출처

- OpenAI "Image prompting": [페이지](https://developers.openai.com/api/docs/guides/image-prompting) (확인일: 2026-12-15)
- OpenAI "Image generation": [페이지](https://developers.openai.com/api/docs/guides/image-generation) (확인일: 2026-12-15)
- Google Cloud "Imagen prompt guide": [페이지](https://cloud.google.com/vertex-ai/generative-ai/docs/image/img-gen-prompt-guide) (확인일: 2026-12-15)
- 일본 개인정보보호위원회 "개인정보보호법 등": [페이지](https://www.ppc.go.jp/personalinfo/) (확인일: 2026-12-15)
