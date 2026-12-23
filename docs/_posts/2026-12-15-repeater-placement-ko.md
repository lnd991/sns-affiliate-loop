---
layout: "post"
title: "중계기의 두는 장소 정하기 — 본체와의 거리·높이·장애물을 순서대로 확인"
description: "중계기의 두는 장소를 정할 때 본체와의 거리, 높이와 방향, 장애물, 변경 후의 비교 방법을 제조사의 안내를 바탕으로 순서대로 정리합니다."
category: network
translation_key: repeater-placement
lang: ko
permalink: /ko/2026/12/15/repeater-placement/
date: "2026-12-15 00:00:00 +0900"
image: "/assets/img/post-52256.svg"
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=Wi-Fi%E4%B8%AD%E7%B6%99%E6%A9%9F&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

중계기(리피터)는 본체의 전파를 다시 보내는 기기입니다. 두는 장소를 잘못 정하면 효과가 나오지 않습니다. 제조사의 안내를 바탕으로 정하는 순서를 정리합니다.

<figure class="article-figure">
<svg viewBox="0 0 800 190" width="100%" role="img" aria-label="중계기는 본체와 쓰는 방 사이에서 본체의 전파가 닿는 범위에 둔다">
<defs><marker id="arr-repeater-placement" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<ellipse cx="120" cy="85" rx="230" ry="60" fill="none" stroke="#6366f1" stroke-width="1.5" stroke-dasharray="6 6"/>
<text x="120" y="14" text-anchor="middle" fill="#6366f1" font-size="13">본체의 전파가 닿는 범위</text>
<rect x="35" y="57" width="140" height="56" rx="10" fill="#312e81"/>
<text x="105" y="91" text-anchor="middle" fill="#ffffff" font-size="16">본체</text>
<rect x="330" y="57" width="140" height="56" rx="10" fill="#312e81"/>
<text x="400" y="91" text-anchor="middle" fill="#ffffff" font-size="16">중계기</text>
<rect x="625" y="57" width="140" height="56" rx="10" fill="#312e81"/>
<text x="695" y="91" text-anchor="middle" fill="#ffffff" font-size="16">쓰는 방</text>
<path d="M180 85H320" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-repeater-placement)"/>
<path d="M475 85H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-repeater-placement)"/>
<text x="250" y="168" text-anchor="middle" fill="#4b5563" font-size="13">본체와 쓰는 방의 중간쯤</text>
<text x="545" y="168" text-anchor="middle" fill="#4b5563" font-size="13">너무 가까워도 너무 멀어도 효과가 떨어진다</text>
</svg>
<figcaption>중계기는 본체의 전파가 닿는 범위 중 본체와 쓰는 방의 중간 지점에 둡니다.</figcaption>
</figure>

## 중계기는 "본체와 쓰는 방 사이"에 둔다

TP-Link는 라우터와 사용하는 단말의 중간 지점에 중계기를 두는 것이 좋다고 안내합니다. 단, 본체의 전파가 닿는 범위 안이어야 합니다. 본체 바로 옆에서는 의미가 옅고, 닿지 않는 방 깊숙이에서는 연결되지 않습니다. 먼저 쓰고 싶은 방과 본체를 정하고 그 사이를 찾습니다. 후보지에서는 스마트폰 등을 본체의 SSID에 연결해 웹 페이지가 열리는지도 확인합니다. 열린다면 본체의 범위 안입니다. TP-Link는 장애물이 거의 없고 본체의 전파가 좋은 경우의 기준으로, 안테나 외장형 중계기에서 약 12m, 내장형이면 약 10m 떨어진 장소를 들고 있습니다. 수치는 기준으로 쓰고 실제 연결 상태로 판단합니다. 닿지 않는 장소의 분리는 [Wi-Fi가 닿지 않는 장소가 생겼을 때의 대책](/sns-affiliate-loop/ko/2026/12/15/wifi-dead-zone/) 글에서 다룹니다.

## 높이와 방향을 맞춘다

버팔로는 Wi-Fi의 전파는 라우터를 중심으로 구형으로 퍼지므로 집의 중심에 두는 것이 좋다고 설명합니다. 중계기도 바닥이나 구석을 피하고 시야가 확보되기 쉬운 높이에 둡니다. TP-Link는 본체와 같은 정도의 높이의 선반에 둘 것, 안테나를 수직으로 세울 것, 정면을 본체로 향할 것을 듭니다. 선반은 금속제를 피합니다. 전파는 시야가 좋을수록 닿기 쉬우므로 가구의 그늘이나 TV 뒤도 피합니다.

## 전파를 흡수하는 것·반사하는 것을 피한다

TP-Link는 거울이나 큰 금속, 벽, 캐비닛을 피하고, 전자레인지, 무선 전화, 냉장고 등에서 떨어뜨리도록 안내합니다. 수조 근처도 피합니다. 전자레인지는 사용 중에만 간섭할 수 있으므로 증상이 시간대에 따라 달라지면 근처의 기기를 의심합니다. 장애물을 피할 수 없는 경우에는 중계기를 AP 모드로 하여 LAN 케이블로 연결하는 방법도 있습니다(TP-Link).

## 두는 장소를 바꿨다면 같은 조건으로 비교한다

한 번에 여러 조건을 바꾸면 무엇이 효과가 있었는지 알 수 없습니다. 장소, 높이, 방향을 하나씩 바꾸고, 같은 단말·장소·시간대로 비교합니다. 변경 전후의 장소나 수치를 메모해 두면 원래대로 되돌릴 때도 곤란하지 않습니다. 전원 탭을 쓰면 조정하기 쉬워집니다(TP-Link). 본체와 중계기의 SSID를 나누면 어느 쪽에 연결되어 있는지 확인하기 쉽습니다(TP-Link). 설정의 재검토는 [중계기의 설정을 다시 보는](/sns-affiliate-loop/ko/2026/12/15/repeater-settings-review/) 글도 참고하세요.

## 그래도 개선되지 않는 경우

- 중계기 근처에서도 느리다: 본체에서 멀다, 장애물이 있다
- 쓰는 방에서 개선되지 않는다: 중계기가 너무 멀다, 방향이 다르다
- 가끔 끊긴다: 전자레인지 등의 간섭, 낮은 장소

범위가 넓어지지 않는 경우에는 기기의 조합도 다시 봅니다. TP-Link는 단말이 가까운 액세스 포인트로 자동 전환된다고는 할 수 없으며, 필요하면 메시 대응 기기로의 교체가 필요하다고 설명합니다. 메시화한다면 [메시 Wi-Fi 도입 전 확인](/sns-affiliate-loop/ko/2026/12/11/mesh-wifi-checklist/) 글에서 대수와 두는 장소를 확인합니다.

## 정리

- 본체와 쓰는 방 사이, 본체의 전파가 닿는 범위 안에 둔다
- 바닥이나 구석을 피하고, 본체와 같은 높이에서 정면을 향한다
- 금속·물·전자레인지를 피하고, 조건은 하나씩 바꿔 비교한다

## 출처

- TP-Link 「중계기의 최적 설치 장소 찾는 방법」: [페이지](https://www.tp-link.com/jp/support/faq/3103/) (확인일: 2026-12-15)
- TP-Link 「중계기를 설치해도 생각처럼 범위를 확장할 수 없는 경우는」: [페이지](https://www.tp-link.com/jp/support/faq/3052/) (확인일: 2026-12-15)
- 버팔로 「Wi-Fi의 전파 나가는 방식」: [페이지](https://www.buffalo.jp/topics/select/detail/wifi-radiowave.html) (확인일: 2026-12-15)
