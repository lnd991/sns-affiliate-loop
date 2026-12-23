---
layout: "post"
title: "5GHz의 SSID가 보이지 않을 때 — 단말과 라우터 양쪽을 확인하기"
description: "5GHz의 SSID가 단말의 목록에 나오지 않을 때 단말의 대응, SSID의 이름과 설정, 라우터 쪽의 무선 설정, 거리와 재시작의 순서로 확인하는 절차를 정리합니다."
category: network
translation_key: wifi-5ghz-invisible
lang: ko
permalink: /ko/2026/12/15/wifi-5ghz-invisible/
date: "2026-12-15 00:00:00 +0900"
image: "/assets/img/post-54022.svg"
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=Wi-Fi%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

2.4GHz의 SSID는 보이는데 5GHz의 SSID만 목록에 나오지 않는 경우가 있습니다. 단말 쪽이 5GHz에 대응하지 않는다, 라우터 쪽에서 5GHz의 SSID가 무효화되어 있다, 이름 붙이는 방법이 구별하기 어렵다 같은 이유가 생각됩니다. 단말과 라우터 양쪽에서 순서대로 확인합니다.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="5GHz의 SSID가 보이지 않을 때는 단말의 대응, SSID의 표시, 라우터의 무선 설정, 거리와 재시작의 순서로 확인한다">
<defs><marker id="arr54022" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. 단말의 대응</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr54022)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. SSID의 표시</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr54022)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. 라우터의 설정</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr54022)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. 거리와 재시작</text>
</svg>
<figcaption>보이지 않는 것이 단말 쪽인지 라우터 쪽인지 먼저 나누면 설정을 바꿀 장소를 틀리기 어렵습니다.</figcaption>
</figure>

## 단말이 5GHz에 대응하고 있는지 본다

처음에 그 단말 자체가 5GHz의 Wi-Fi에 대응하고 있는지를 확인합니다. 오래된 단말이나 일부 기기는 2.4GHz만인 경우가 있습니다. 다른 새 단말에서 5GHz의 SSID가 보이는지도 시험합니다. 다른 단말에서도 보이지 않으면 라우터 쪽을 의심합니다. 단말의 취급 설명서나 제조사의 제품 페이지에서 대응하는 무선의 종류를 확인할 수 있습니다.

## 보이고 있는 SSID의 이름을 확인한다

목록에 나오는 SSID가 2.4GHz와 5GHz에서 같은 이름이 되어 있지 않은지를 봅니다. 같은 이름의 경우 단말은 자동으로 연결 대상을 전환하므로, 5GHz의 SSID가 별도로 표시되지 않습니다. 라우터의 설정 화면에서 2.4GHz용과 5GHz용으로 다른 이름이 붙어 있는지, 1개의 SSID로 통합하는 설정이 아닌지를 확인합니다. Apple의 권장 설정에서도 대역별로 이름을 나누는 구성이 안내되어 있습니다.

## 라우터 쪽의 무선 설정을 본다

라우터의 관리 화면에서 5GHz의 무선이 유효화되어 있는지, SSID의 방송이 켜져 있는지를 확인합니다. 손님용 Wi-Fi나 게스트 기능 등 별도의 SSID만 유효한 설정이 아닌지도 봅니다. 설정을 변경한 직후라면 반영에 시간이 걸리는 경우도 있습니다. 펌웨어가 오래되었다면 제조사 안내에 따라 갱신합니다.

## 거리를 가까이 하고 다시 확인한다

단말을 라우터 가까이로 옮겨 목록을 갱신합니다. 먼 방에서는 찾기 어려워도 가까이에서는 보이는 경우라면 설치 장소나 중계의 검토 대상이 됩니다. 목록의 갱신은 Wi-Fi를 켰다 끄거나, 단말을 재시작해도 한 번 더 봅니다. Microsoft의 안내에서도 네트워크 목록의 갱신과, 라우터로의 접근을 시험하는 절차가 제시되어 있습니다.

## 증상에서 분리하기

| 증상 | 의심할 장소 | 확인할 것 |
| --- | --- | --- |
| 다른 단말에서는 보인다 | 단말의 대응 | 단말의 사양과 Wi-Fi 설정 |
| 가까이에서는 보인다 | 설치 장소와 거리 | 장애물과 두는 장소 |
| 어느 단말에서도 보이지 않는다 | 라우터의 설정 | 5GHz 무선의 유효·무효 |
| 같은 이름으로 하나만 보인다 | SSID의 통합 설정 | 대역별 이름 나누기 |

SSID 이름이나 비밀번호를 바꿨다면 연결되어 있는 단말에서 네트워크를 한 번 삭제한 뒤 다시 참여합니다. 고쳐지지 않으면 모델별 안내를 제조사의 지원에서 확인합니다.

## 정리

- 단말이 5GHz에 대응하고 있는지, 다른 단말에서도 보이는지를 비교한다
- 2.4GHz와 5GHz에서 같은 SSID 이름이 되어 있지 않은지 본다
- 라우터 쪽에서 5GHz의 무선이 유효한지를 확인한다
- 가까이 다가가 목록을 갱신하고, 필요에 따라 재시작한다

설정 전체의 재검토는 [라우터 설정의 재검토](/sns-affiliate-loop/ko/2026/12/15/router-settings-review/), 닿기 어려움은 [메시 Wi-Fi의 확인 목록](/sns-affiliate-loop/ko/2026/12/11/mesh-wifi-checklist/), 자택 Wi-Fi의 안전 설정은 [자택 Wi-Fi의 보안](/sns-affiliate-loop/ko/2026/12/09/iteration-073-home-wifi-security/) 글도 참고하세요.

## 출처

- Microsoft 지원 「Fix Wi-Fi connection issues in Windows」: [페이지](https://support.microsoft.com/en-us/windows/experience/connectivity-networking/fix-wi-fi-connection-issues-in-windows) (확인일: 2026-12-15)
- Apple 지원 「Recommended settings for Wi-Fi routers and access points」: [페이지](https://support.apple.com/en-us/102766) (확인일: 2026-12-15)
- 버팔로 「자주 있는 질문」: [페이지](https://www.buffalo.jp/support/faq/) (확인일: 2026-12-15)
