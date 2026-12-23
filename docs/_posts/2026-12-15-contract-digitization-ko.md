---
layout: "post"
title: "계약서의 디지털화 — 전자계약·스캔 보존·전자거래의 보존을 나눠 정리"
description: "계약서의 전자화에서 혼동하기 쉬운, 전자계약·종이의 스캔 보존·전자거래 데이터의 보존을 나누고, 수령 후의 확인, 파일의 정리, 백업과 일람표의 만드는 방법을 정리합니다."
category: business
translation_key: contract-digitization
lang: ko
permalink: /ko/2026/12/15/contract-digitization/
date: "2026-12-15 00:00:00 +0900"
image: "/assets/img/post-52162.svg"
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=contract%20digitization&tag=loopbg-22"
affiliate_advertiser: "Amazon"

---

계약서의 디지털화에는, 전자계약, 종이의 계약서의 스캔, 도착한 데이터의 보존이라는 별개의 작업이 섞여 있습니다. 필요한 확인이 다르므로, 재택근무나 부업에서 계약서를 다루는 사람을 위해, 받은 뒤의 정리까지를 순서대로 정리합니다.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="계약서는 받으면 종이인지 전자인지를 나누고, 보존의 요건을 확인한 다음 정리와 백업을 진행한다">
<defs><marker id="arrcontractdigitization" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. 받는다</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arrcontractdigitization)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. 종류를 나눈다</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arrcontractdigitization)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. 요건을 확인</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arrcontractdigitization)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. 정리와 보존</text>
</svg>
<figcaption>계약서는 받은 단계에서 종이인지 전자인지를 나누고, 보존의 요건을 확인한 다음, 정리와 백업으로 나아갑니다.</figcaption>
</figure>

## 먼저 3가지의 장면을 나눈다

계약서의 디지털화는, 다음의 3가지로 나눠 생각하면 헤매기 어렵습니다.

- 전자계약: 상대와 전자 데이터로 체결한다. 전자서명이나 서비스상의 기록이 남는다.
- 스캔 보존: 종이의 계약서를 읽어 데이터로 만든다. 종이의 원본을 어떻게 할지를 미리 정해 둔다.
- 전자 데이터의 보존: 메일 등으로 받은 계약서를, 요건에 따라 보관한다.

세법상의 보존의 이야기에서는, 전자장부보존법이 관계합니다. 같은 법 제7조는, 전자거래를 한 경우에 거래 정보의 전자기록을 보존할 것을 요구하고, 제2조에서는 전자거래에 계약서의 교부도 포함하고 있습니다. 종이의 국세 관계 서류도, 요건을 충족하면 스캔한 전자기록으로 보존할 수 있습니다(같은 법 제4조 제3항).

## 전자계약에서 확인할 것

전자계약에서는, 누가 서명했는지를 나중에 보여 줄 수 있는지가 요점입니다. 전자서명법 제3조는, 전자기록에 본인에 의한 전자서명이 행해졌을 때, 그 기록이 진정하게 성립한 것으로 추정한다고 하고 있습니다. 같은 법 제2조에서는, 전자서명을, 정보가 본인의 작성에 관계됨을 나타내고, 변경의 유무를 확인할 수 있는 것으로 정의하고 있습니다.

서비스의 선정에서는, 다음의 점을 확인합니다.

| 확인 항목 | 볼 포인트 |
| --- | --- |
| 서명의 방법 | 상대의 본인 확인이나 서명의 기록이 남는지 |
| 받을 파일 | PDF 등, 나중에 읽을 수 있는 형식으로 저장할 수 있는지 |
| 타임스탬프 | 보존 데이터에 부여되는지 |
| 검색과 보관 | 날짜·금액·거래처 등으로 찾을 수 있는지 |
| 상대가 쓸 수 있는지 | 거래처가 계정을 만들지 않고 서명할 수 있는지 |
| 종료 시의 취급 | 해지나 서비스 종료 시에 데이터를 꺼낼 수 있는지 |

타임스탬프는, 어느 시점에 데이터가 존재했던 것과, 그 이후에 변경되지 않았다는 것을 증명하는 기술입니다(일본 총무성). 상대가 전자계약에 익숙하지 않은 경우는, 방법을 메일 등으로 합의하고, 그 주고받음도 계약서와 같은 장소에 저장합니다.

## 종이의 계약서를 스캔할 때

종이의 계약서를 데이터화하는 경우도, 원본을 곧 버리지 않도록 합니다. 스캔한 파일은, 해상도나 방향, 페이지의 빠짐을 확인하고, 문자를 검색하고 싶은 경우는 OCR을 거친 PDF로 합니다. 영수증의 데이터화와 마찬가지로, 종이와 데이터의 어느 쪽을 원본으로 할지를 정해 두는 것이 중요합니다. 절차는 [영수증의 디지털화](/sns-affiliate-loop/ko/2026/12/15/receipt-digitization/) 글도 참고하세요.

세무상의 보존 요건에서는, 일본 국세청의 Q&A가, 전자거래 데이터에 대해 「진실성의 확보」와 「가시성의 확보」의 관점에서 요건을 설명하고 있습니다. 진실성은 타임스탬프나 정정·삭제의 이력이고, 가시성은 디스플레이나 프린터의 비치, 검색 기능 등입니다. 자기의 신고 구분에 필요한 요건은, 공식 정보로 확인합니다.

## 파일 이름과 보관 장소를 정한다

디지털화로 찾기 어려워지는 원인은, 보존 요건보다 명명의 편차입니다. 「2026-12-15_거래처명_업무위탁계약_체결판.pdf」처럼, 날짜·상대·계약명·상태를 나란히 두는 규칙을 정합니다. 판을 덮어쓰지 말고, 개정판은 별도의 파일로 남깁니다. 저장처는 클라우드와 손에 두는 드라이브의 양쪽에 두고, 정기적으로 복원할 수 있는지 확인합니다.

종이의 계약서를 보관하는 경우의 확인은 [계약서의 보관 전 확인](/sns-affiliate-loop/ko/2026/12/11/contract-checklist/) 글에 정리하고 있습니다.

## 일람표로 갱신과 기한을 관리한다

계약서는 저장으로 끝이 아닙니다. 계약명, 상대, 체결일, 계약 기간, 갱신일, 저장처를 일람표로 해 두면, 갱신 시기나 해지 기한의 놓침을 줄일 수 있습니다. 갱신 전의 확인은 [계약 갱신 전에 확인할 것](/sns-affiliate-loop/ko/2026/12/15/contract-renewal-check/)에서 정리하고 있습니다. 헷갈릴 때는, 계약의 효력 그 자체에 대해 전문가에 상담하는 것도 검토합니다.

## 정리

- 전자계약, 스캔 보존, 전자 데이터 보존을 나눠 생각한다
- 전자계약에서는, 전자서명의 기록과 받을 파일 형식을 확인한다
- 종이의 원본은 곧 버리지 않고, 스캔 후의 검색과 방향을 확인한다
- 명명 규칙과 일람표를 준비하고, 클라우드와 손에 두는 양쪽에 백업한다

## 출처

- e-Gov 법령 검색 「전자서명 및 인증업무에 관한 법률」: [조문 데이터](https://laws.e-gov.go.jp/api/1/lawdata/412AC0000000102) (확인일: 2026-12-15)
- e-Gov 법령 검색 「전자계산기를 사용해 작성하는 국세 관계 장부 서류의 보존 방법 등의 특례에 관한 법률」: [조문 데이터](https://laws.e-gov.go.jp/api/1/lawdata/410AC0000000025) (확인일: 2026-12-15)
- 일본 국세청 「전자장부보존법 일문일답 【전자거래 관계】」: [페이지](https://www.nta.go.jp/law/joho-zeikaishaku/sonota/jirei/07denshi/index.htm) (확인일: 2026-12-15)
- 일본 총무성 「타임스탬프에 대하여」: [페이지](https://www.soumu.go.jp/main_sosiki/joho_tsusin/top/ninshou-law/timestamp.html) (확인일: 2026-12-15)
