---
layout: "post"
title: "밤에만 Wi-Fi가 느리게 느껴질 때 — 같은 조건으로 확인하는 순서"
description: "밤에만 Wi-Fi가 느리게 느껴질 때 시간대와 장소, 단말의 연결 대상, 붐비는 사용 방식, 유선과의 비교, 라우터의 재시작의 순서로 분리하는 절차를 정리합니다."
category: network
translation_key: wifi-slow-at-night
lang: ko
permalink: /ko/2026/12/15/wifi-slow-at-night/
date: "2026-12-15 00:00:00 +0900"
image: "/assets/img/post-54021.svg"
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=Wi-Fi%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

낮에는 문제가 없는데 밤이 되면 Wi-Fi가 무겁게 느껴지는 경우가 있습니다. 가족의 이용이 겹치는 시간대, 단말이 먼 방으로 이동하고 있다, 백그라운드에서 동기화나 갱신이 돌아가고 있다 같은 이유도 생각할 수 있습니다. 떠오르는 순서가 아니라 같은 조건으로 비교하면서 확인합니다.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="밤에만 느릴 때는 시간대와 장소, 단말의 연결 대상, 붐비는 사용 방식, 유선과의 비교의 순서로 확인한다">
<defs><marker id="arr54021" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. 시간대와 장소</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr54021)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. 단말의 연결 대상</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr54021)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. 붐비는 사용 방식</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr54021)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. 유선으로 비교</text>
</svg>
<figcaption>밤에 쓰는 조건을 맞춰 비교하면 시간대의 문제인지, 장소나 단말의 문제인지 가려내기 쉬워집니다.</figcaption>
</figure>

## 시간대와 장소를 맞춰 비교한다

처음에 낮과 밤에서 쓰는 장소와 단말을 맞춥니다. 밤에만 침실에서 쓴다, 낮에는 라우터 근처에서 쓴다 같은 차이가 있으면 시간대 탓인지 장소 탓인지 알 수 없습니다. 같은 단말로, 가능한 한 같은 장소에서 낮과 밤 양쪽을 시험합니다. 다른 단말에서도 느린지, 특정 단말만인지도 확인합니다.

## 단말이 연결된 SSID를 본다

단말에 따라서는 2.4GHz와 5GHz에서 SSID가 나뉘어 있는 경우에 자동으로 먼 쪽의 SSID에 연결되어 있을 수 있습니다. 밤에 쓰는 방에서 연결된 SSID 이름을 확인하고, 라우터 근처에서도 같은 SSID인지를 봅니다. Microsoft의 안내에서도 연결 중인 Wi-Fi 네트워크를 확인하고, 필요하면 라우터에 가까이 가서 다시 연결하는 것이 권장되고 있습니다.

## 밤에 겹치는 사용 방식을 멈춰 본다

가족이 동시에 동영상을 보거나, 게임을 다운로드하는 시간대는 회선의 사용 방식 자체가 겹칩니다. 클라우드로의 사진이나 동영상 동기화, OS나 앱의 갱신도 밤에 돌아갈 수 있습니다. 먼저 동기화나 갱신을 일시 중지하고 같은 작업을 시험해 개선되는지를 봅니다. 순서대로 멈추면 어느 것이 영향을 주었는지 알기 쉬워집니다.

## 유선으로 비교한다

가능하다면 같은 단말을 유선 LAN으로 연결해 같은 페이지나 작업을 시험합니다. 유선에서도 밤에 무거우면 Wi-Fi가 아니라 회선 쪽이나 시간대의 붐빔을 의심합니다. Wi-Fi만 무거운 경우에는 라우터의 설치 장소, 주변의 전자 기기와의 위치 관계, 단말과 라우터의 거리를 다시 봅니다. Apple의 라우터 설정 권장 사항도 설치 장소나 설정의 재검토를 촉구합니다.

## 증상에서 분리하기

| 증상 | 의심할 장소 | 확인할 것 |
| --- | --- | --- |
| 밤에만 어느 단말도 느리다 | 회선의 붐빔 | 사용 방식을 멈추고 재확인한다 |
| 특정 단말만 느리다 | 단말의 연결 | SSID, 재연결, 재시작 |
| 먼 방만 느리다 | 설치 장소와 거리 | 라우터의 위치, SSID의 전환 |
| 유선에서도 느리다 | 회선 쪽 | 시간대를 바꿔 비교한다 |

여기까지 개선되지 않으면 라우터를 재시작한 뒤 같은 조건으로 시험합니다. 재시작으로 일시적으로 고쳐져도 반복되는 경우에는 제조사의 지원에서 모델별 안내를 확인합니다.

## 정리

- 낮과 밤에서 장소와 단말을 맞춰 비교한다
- 연결된 SSID와 먼 방에서의 연결 상태를 본다
- 밤에 겹치는 동기화·갱신·다운로드를 멈추고 시험한다
- 유선과 비교해 Wi-Fi 쪽인지 회선 쪽인지 분리한다

회선 자체의 확인은 [자택 인터넷 회선의 고르기](/sns-affiliate-loop/ko/2026/12/09/iteration-068-home-internet-line/), 전파의 닿기 어려움은 [메시 Wi-Fi의 확인 목록](/sns-affiliate-loop/ko/2026/12/11/mesh-wifi-checklist/), 끊기는 증상은 [라우터가 재연결을 반복할 때](/sns-affiliate-loop/ko/2026/12/15/router-reconnects/) 글도 참고하세요.

## 출처

- Microsoft 지원 「Why is my Internet connection so slow?」: [페이지](https://support.microsoft.com/en-us/windows/experience/connectivity-networking/why-is-my-internet-connection-so-slow) (확인일: 2026-12-15)
- Microsoft 지원 「Fix Wi-Fi connection issues in Windows」: [페이지](https://support.microsoft.com/en-us/windows/experience/connectivity-networking/fix-wi-fi-connection-issues-in-windows) (확인일: 2026-12-15)
- Apple 지원 「Recommended settings for Wi-Fi routers and access points」: [페이지](https://support.apple.com/en-us/102766) (확인일: 2026-12-15)
