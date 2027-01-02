---
layout: "post"
title: "라우터의 장애인지 확인하기 — 회선·라우터·단말을 순서대로 분리하기"
description: "인터넷에 연결되지 않을 때 회선 사업자의 장애, 라우터의 불조, 단말 쪽의 문제를 순서대로 분리하는 확인 절차를 정리합니다."
category: network
translation_key: router-outage-check
lang: ko
permalink: /ko/2026/12/15/router-outage-check/
date: "2026-12-15 00:00:00 +0900"
image: "/assets/img/post-52076.svg"
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=Wi-Fi%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

인터넷이 갑자기 연결되지 않게 되면 가장 먼저 라우터를 의심하고 싶어집니다. 하지만 회선 사업자의 장애라면 라우터를 재시작해도 교체해도 달라지지 않습니다. 반대로 라우터가 원인이라면 장애 정보를 기다려도 복구되지 않습니다. 먼저 "회선 쪽인지, 단말 쪽인지"를 나눠 확인합니다.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="라우터의 장애를 확인할 때는 증상의 기록, 램프와 관리 화면, 회선 쪽의 장애 정보, 직결 비교, 재시작과 상담의 순서로 진행한다">
<defs><marker id="arr-router-outage-check" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="8" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="73" y="82" text-anchor="middle" fill="#ffffff" font-size="14">1. 증상을 기록</text>
<path d="M143 75H167" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-router-outage-check)"/>
<rect x="170" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="235" y="82" text-anchor="middle" fill="#ffffff" font-size="14">2. 램프·화면</text>
<path d="M305 75H329" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-router-outage-check)"/>
<rect x="332" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="397" y="82" text-anchor="middle" fill="#ffffff" font-size="14">3. 회선의 장애 정보</text>
<path d="M467 75H491" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-router-outage-check)"/>
<rect x="494" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="559" y="82" text-anchor="middle" fill="#ffffff" font-size="14">4. 직결과 비교</text>
<path d="M629 75H653" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-router-outage-check)"/>
<rect x="656" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="721" y="82" text-anchor="middle" fill="#ffffff" font-size="14">5. 재시작·상담</text>
</svg>
<figcaption>회선 쪽의 가능성을 먼저 지운 뒤에 라우터와 단말을 의심하면 돌아가는 일이 줄어듭니다.</figcaption>
</figure>

## 먼저 증상을 한 문장으로 기록한다

분리하기 전에 "언제부터, 어느 단말에서, 무엇이 안 되는지"를 메모합니다. 웹 페이지가 열리지 않는지, 특정 앱만인지, Wi-Fi에는 연결되어 있는지에 따라 의심할 장소가 달라집니다. 다른 단말에서도 같다면 영향이 넓고, 1대뿐이라면 단말 쪽의 가능성이 높습니다. 시각도 남깁니다.

## 램프와 관리 화면으로 상태를 본다

본체 램프는 전원, 회선 쪽, LAN, Wi-Fi 등으로 나뉘어 있는 것이 일반적입니다. 색이나 점등·점멸의 의미는 기종마다 다르므로 겉모습만으로 고장이라고 정하지 말고 취급 설명서와 대조합니다. 관리 화면에서는 회선 쪽의 연결 상태, IP 주소의 취득 상황, 펌웨어 버전을 확인합니다. 읽는 방법은 [라우터의 램프 의미를 확인하는 글](/sns-affiliate-loop/2026/12/15/router-outage-check/)에서 자세히 다룹니다.

## 회선 사업자·프로바이더의 장애 정보를 본다

NTT 동일본은 통신 서비스의 고장·장애·재해에 관한 공지를 공식 사이트에 공개하고 있습니다. 계약 중인 회선 사업자와 프로바이더의 장애 정보를 같은 시간대에 확인하세요. 지역 일괄의 장애나 점검 중이라면 라우터를 만져도 해결되지 않습니다. 정전이나 공사의 영향도 함께 봅니다.

| 증상 | 먼저 의심할 장소 | 확인 방법 |
| --- | --- | --- |
| 모든 단말에서 연결되지 않는다 | 회선 쪽·라우터 | 장애 정보, 램프, 재시작 |
| 1대만 연결되지 않는다 | 단말 쪽 | 다른 단말로 시험, 단말의 Wi-Fi 설정 |
| Wi-Fi는 보이지만 통신할 수 없다 | 라우터~회선 | 관리 화면의 연결 상태 |
| 속도만 나오지 않는다 | 회선·전파·단말 | 직결과의 비교, 측정 조건을 맞춘다 |

## 직결과 비교하여 장소를 좁힌다

가능하다면 PC를 라우터가 아닌 회선 종단 장치(ONU·모뎀)에 직접 연결해, 같은 사이트를 라우터 경유와 비교합니다. TP-Link도 라우터를 거치는 경우와 거치지 않는 경우로 같은 조건의 다운로드를 비교하는 방법을 안내하고 있습니다. 직결에서 개선되면 라우터 쪽, 안 되면 회선 쪽이나 PC 쪽이 남습니다. 무선이라면 유선과의 차이도 봅니다. 속도는 [라우터의 속도가 나오지 않을 때 확인할 것](/sns-affiliate-loop/2026/12/15/fiber-line-slow-speed/) 글도 참고가 됩니다.

## 재시작과 배선을 하나씩 확인한다

재시작은 회선 종단 장치와 라우터의 전원을 끄고, 조금 기다렸다가 회선 종단 장치, 라우터의 순서로 다시 켜는 것이 기본입니다. 케이블은 회선 쪽과 LAN 쪽의 꽂을 곳을 틀리지 않도록 합니다. TP-Link도 재시작으로 속도가 달라질 수 있다고 안내합니다. 여러 번 반복하지 말고 한 번씩 결과를 확인합니다. 재시작 후에 IP 주소를 취득할 수 없는 경우 DHCP의 응답이 없을 가능성이 있습니다. DHCP는 주소를 일정 기간 빌려주는 구조로, 응답이 없으면 단말이 기한이 끝날 때까지 오래된 주소를 계속 쓸 수 있습니다(RFC 2131).

## 그래도 고쳐지지 않을 때의 상담처

회선 쪽의 장애가 없고, 직결에서도 개선되지 않고, 여러 단말에서 같은 증상이면 프로바이더 또는 회선 사업자에 상담합니다. 직결에서는 쓸 수 있고 라우터 경유만 불조이면 제조사 지원이 적절합니다. 연락 전에 모델명, 펌웨어 버전, 발생 시각, 램프 상태, 시험한 절차를 정리하면 설명이 짧게 끝납니다. 끊김이나 재시작이 잦은 경우는 [라우터의 재연결이나 재시작이 잦을 때의 글](/sns-affiliate-loop/ko/2026/12/15/router-reconnects/)도 확인하세요.

## 정리

- 처음에 "회선 쪽·라우터·단말"의 어디인지를 나누고, 증상과 시각을 기록한다
- 램프는 기종마다 의미가 다르므로 취급 설명서와 관리 화면으로 확인한다
- 사업자의 장애 정보를 본 뒤에 직결과의 비교로 원인의 장소를 좁힌다
- 재시작은 한 번씩 결과를 확인하고, 고쳐지지 않으면 모델명과 경위를 첨부해 상담한다

함께 읽을 거리: [중계기의 장애인지 확인하기 — 본체·중계기·회선을 순서대로 분리하기](/sns-affiliate-loop/ko/2026/12/15/repeater-outage-check/)

## 출처

- NTT 동일본 「고장·장애·재해에 대하여」: [페이지](https://www.ntt-east.co.jp/info/trouble.html) (확인일: 2026-12-15)
- TP-Link 「라우터의 속도에 관하여」: [페이지](https://www.tp-link.com/jp/support/faq/690/) (확인일: 2026-12-15)
- RFC 2131 「Dynamic Host Configuration Protocol」: [페이지](https://www.rfc-editor.org/rfc/rfc2131) (확인일: 2026-12-15)
