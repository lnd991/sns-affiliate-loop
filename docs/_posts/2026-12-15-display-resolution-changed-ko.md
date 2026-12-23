---
layout: "post"
title: "화면 해상도가 멋대로 바뀔 때 — 설정과 연결부터 순서대로 확인한다"
description: "화면 해상도가 멋대로 바뀌었을 때, 디스플레이 설정의 권장 해상도, 확대율, 모니터의 연결과 입력 전환, 드라이버의 업데이트의 순으로 가려내는 절차를 정리합니다."
category: device
translation_key: display-resolution-changed
lang: ko
permalink: /ko/2026/12/15/display-resolution-changed/
date: "2026-12-15 00:00:00 +0900"
image: "/assets/img/post-55001.svg"
affiliate: true
affiliate_link: "https://px.a8.net/svt/ejp?a8mat=4BIPPT+7IATF6+52IU+60H7M"
affiliate_advertiser: "Catchy"

---

화면이 갑자기 작게 보이거나, 글자가 거칠게 보이면, 모니터의 고장이 아닌가 걱정됩니다. 실제로는 해상도의 설정이 바뀌었다든가, 확대율만 바뀌었다든가, 연결이나 입력이 전환되었다는 이유가 많습니다. 고치기 쉬운 순서로 확인합니다.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="화면의 해상도가 바뀌었을 때는 해상도의 설정, 확대율, 연결과 입력, 드라이버의 순으로 확인한다">
<defs><marker id="arr55001" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. 해상도</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr55001)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. 확대율</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr55001)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. 연결·입력</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr55001)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. 드라이버</text>
</svg>
<figcaption>해상도와 확대율은 별개입니다. 「설정」→「시스템」→「디스플레이」에서 순서대로 봅니다.</figcaption>
</figure>

## 디스플레이 설정에서 해상도를 본다

먼저, Windows의 「설정」→「시스템」→「디스플레이」에서 「디스플레이 해상도」를 확인합니다. Microsoft의 지원에서는, 이 항목에서 「권장」이라고 표시된 것을 고르도록 안내하고 있습니다. 해상도가 권장보다 낮아져 있으면, 화면 전체가 거칠고 크게 보입니다. 권장으로 되돌려, 보이는 방식이 원래대로 돌아오는지 비교합니다. 여러 화면을 쓰고 있을 때는 화면마다 해상도가 설정되므로, 대상의 디스플레이를 고른 다음에 확인합니다.

## 해상도와 확대율을 구별한다

글자나 아이콘만 커졌다면, 해상도가 아니라 확대율(스케일)이 바뀌었을 수 있습니다. 같은 「디스플레이」 설정의 「확대율과 레이아웃」에서, 권장의 표시가 되어 있는지 봅니다. Microsoft의 지원에서도, 확대율은 권장의 것을 고르도록 안내하고 있습니다. 해상도를 바꾸지 않고 확대율만 되돌리면, 작업 영역의 넓이는 그대로 두고, 글자의 크기만 고칠 수 있는 경우가 있습니다. 앱을 다시 시작한 다음에 비교해 보면, 반영의 유무를 알기 쉬워집니다.

## 모니터의 연결과 입력을 확인한다

케이블을 다시 꽂고, 모니터 쪽의 입력 전환이 연결되어 있는 단자와 일치하는지 확인합니다. 도중에 뽑았다 꽂은 다음이나, 절전에서 돌아온 직후에 해상도가 바뀌었다면, 연결의 검출이 다시 이루어졌을 가능성이 있습니다. Microsoft의 외부 모니터 연결의 문제 해결에서도, 연결과 검출의 확인이 기본 절차로 되어 있습니다. 다른 포트나 다른 케이블로 같은 모니터에 연결하면, 케이블 쪽의 문제인지도 가려낼 수 있습니다.

## 드라이버의 업데이트 시기를 돌아본다

Windows Update나 그래픽스 드라이버의 업데이트의 직후부터 바뀌었다면, 드라이버 쪽의 영향을 의심합니다. Microsoft의 지원에서는, 권장 드라이버와 업데이트된 하드웨어용 드라이버를 자동으로 얻는 방법이 안내되어 있습니다. 도킹이나 변환 어댑터를 거치고 있을 때는, 그것들을 빼고 PC 본체의 단자에 직접 연결하여, 해상도가 돌아오는지 봅니다. 설정을 바꾸기 전에는, 현재의 해상도와 확대율을 메모해 두면, 되돌릴 때의 기준이 됩니다. 연결되어 있는 화면마다 설정이 나뉘는 점도, 함께 확인해 두면 안심입니다. 고쳐지지 않을 때는, 형번과 증상을 기록해 제조업체에 상담합니다.

## 증상으로 가려내기

| 증상 | 의심할 장소 | 확인할 것 |
| --- | --- | --- |
| 전체가 거칠고 크다 | 해상도 | 권장의 해상도로 되돌린다 |
| 글자만 크다 | 확대율 | 권장의 스케일로 되돌린다 |
| 뽑았다 꽂은 후에 바뀌었다 | 연결·입력 | 다시 꽂기와 입력 전환 |
| 업데이트 후에 바뀌었다 | 드라이버 | 업데이트의 유무, 직접 연결 |

## 정리

- 「디스플레이 해상도」에서 권장의 표시로 되돌려 비교한다
- 글자만의 변화는 확대율(스케일)을 본다
- 케이블의 다시 꽂기와 모니터의 입력 전환을 확인한다
- 업데이트 직후라면 드라이버를 의심하고, 마지막은 제조업체에 상담한다

모니터 고르기의 전체 그림은 [모니터 구입 전 체크리스트](/sns-affiliate-loop/ko/2026/12/11/monitor-checklist/) 글, 화면이 어두운 채일 때의 확인은 [모니터의 화면이 어두운 채로 돌아오지 않을 때의 확인](/sns-affiliate-loop/ko/2026/12/15/monitor-too-dark/) 글도 참고하세요.

## 출처

- Microsoft 지원 「Change your screen resolution and layout in Windows」: [페이지](https://support.microsoft.com/en-us/windows/hardware/display-graphics/change-your-screen-resolution-and-layout-in-windows) (확인일: 2026-12-15)
- Microsoft 지원 「Troubleshoot external monitor connections in Windows」: [페이지](https://support.microsoft.com/en-us/windows/hardware/display-graphics/troubleshoot-external-monitor-connections-in-windows) (확인일: 2026-12-15)
- Microsoft 지원 「Automatically get recommended and updated hardware drivers」: [페이지](https://support.microsoft.com/en-us/windows/hardware/drivers/automatically-get-recommended-and-updated-hardware-drivers) (확인일: 2026-12-15)
