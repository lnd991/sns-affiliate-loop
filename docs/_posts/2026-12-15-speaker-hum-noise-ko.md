---
layout: "post"
title: "스피커의 노이즈·험 음이 신경 쓰일 때 — 케이블과 전원부터 순서대로 확인하기"
description: "스피커에서 노이즈나 험 음이 나올 때 음량과의 관계, 케이블과 연결, 전원 주변의 배치, 음성 설정과 드라이버의 순서로 분리하는 절차를 정리합니다."
category: device
translation_key: speaker-hum-noise
lang: ko
permalink: /ko/2026/12/15/speaker-hum-noise/
date: "2026-12-15 00:00:00 +0900"
image: "/assets/img/post-53003.svg"
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=%E3%82%B9%E3%83%94%E3%83%BC%E3%82%AB%E3%83%BC&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

음악을 멈춰 놓아도 "붕" 하는 소리가 들리거나 음량을 올릴 때만 거칠어질 때는 스피커 본체의 고장에 한정되지 않고, 케이블의 배치나 연결 방법이 원인인 경우가 있습니다. 소리의 나오는 방식을 관찰한 뒤에 순서대로 확인합니다.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="스피커의 노이즈·험 음은 음량과의 관계, 케이블, 전원 주변, 설정의 순서로 확인한다">
<defs><marker id="arr53003" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. 음량과의 관계</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr53003)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. 케이블·연결</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr53003)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. 전원 주변</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr53003)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. 설정·기기</text>
</svg>
<figcaption>음량으로 소리가 달라지는지를 보면 케이블 쪽인지 스피커 쪽인지 가늠이 섭니다.</figcaption>
</figure>

## 음량과의 관계를 본다

무음 상태에서 스피커 쪽의 음량을 올렸다 내렸다 하며 험 음이 함께 커지는지를 봅니다. PC 쪽의 음량만 바꿔도 달라지지 않는다면 스피커 이후의 경로가 의심됩니다. 이어폰이나 헤드폰에서는 노이즈가 나지 않는지도 비교합니다. 헤드폰에서도 같다면 PC 쪽의 출력 설정이나 드라이버를 의심할 재료가 됩니다.

확인을 위해서만 음량을 너무 크게 하지 말고, 귀를 다치는 음량은 피합니다.

## 케이블과 연결을 확인한다

오디오 케이블은 확실히 끝까지 꽂혀 있는지, 흔들림이 없는지를 봅니다. 케이블이 끊어지기 직전이면 만지는 각도에 따라 노이즈가 달라질 수 있습니다. 다른 케이블이나 다른 출력 포트로 비교합니다. 블루투스 스피커는 연결 중인 기기를 PC만으로 하고, 다른 기기에서도 같은지 확인합니다.

## 전원 주변의 배치를 다시 본다

스피커의 케이블이 전원 케이블이나 AC 어댑터와 길게 나란히 가면 노이즈를 줍을 수 있습니다. 떨어뜨려 다시 배선하고 비교합니다. USB 스피커는 허브를 빼고 PC 본체에 직접 연결합니다. 전원 탭을 바꾸거나 다른 콘센트로 시험하면 전원 쪽의 영향인지 나눌 수 있습니다.

## 증상에서 분리하기

| 증상 | 의심할 장소 | 확인할 것 |
| --- | --- | --- |
| 음량과 함께 커진다 | 스피커 이후 | 케이블, 전원, 다른 경로 |
| 케이블을 만지면 달라진다 | 케이블 | 꽂힘, 다른 케이블 |
| 헤드폰에서도 들린다 | PC 쪽의 출력 | 출력 장치, 드라이버 |
| 특정 기기에서만 들린다 | 그 기기 | 다시 연결, 다른 기기 |

## 음성 설정과 드라이버를 확인한다

Windows의 "설정"→"시스템"→"소리"에서 출력 장치가 목표 스피커로 되어 있는지를 확인합니다. Microsoft의 "Fix sound or audio problems in Windows"에서는 출력 장치의 선택이나 드라이버의 갱신이 안내되어 있습니다. Windows Update로 권장 드라이버를 확인하고, 음향 효과가 노이즈를 강화하고 있지 않은지 앱 쪽의 설정도 봅니다.

여기까지 해도 고쳐지지 않으면 다른 스피커나 다른 PC로 분리한 뒤에 제조사에 상담합니다.

## 정리

- 음량으로 험 음이 달라지는지, 헤드폰과 비교해 발생 장소를 나눈다
- 케이블의 꽂힘과 다른 케이블, 다른 포트를 시험한다
- 전원 케이블과의 나란히 가는 것을 해소하고, 허브 경유를 빼고 비교한다
- 출력 장치와 드라이버를 확인하고, 다른 기기로 분리한 뒤에 상담한다

듣기 환경은 [재택근무용 헤드셋 고르기](/sns-affiliate-loop/ko/2026/12/09/iteration-098-home-office-headset/), 음성의 분리는 [웹 회의 음성 체크](/sns-affiliate-loop/ko/2026/12/11/iteration-144-web-meeting-audio-check/) 글도 참고하세요.

함께 읽을 거리: [Bluetooth 이어폰에서 소리가 늦을 때 — 연결 모드와 음성 설정부터 순서대로 확인하기](/sns-affiliate-loop/ko/2026/12/15/bluetooth-audio-delay/), [PC가 멋대로 종료될 때 — 비정상적인 열이나 냄새가 있는 경우의 대응부터 순서대로 확인하기](/sns-affiliate-loop/2026/12/15/pc-sudden-shutdown/)

## 출처

- Microsoft 지원 「Fix sound or audio problems in Windows」: [페이지](https://support.microsoft.com/en-us/windows/hardware/audio/fix-sound-or-audio-problems-in-windows) (확인일: 2026-12-15)
- Microsoft 지원 「Automatically get recommended and updated hardware drivers」: [페이지](https://support.microsoft.com/en-us/windows/hardware/drivers/automatically-get-recommended-and-updated-hardware-drivers) (확인일: 2026-12-15)
- Microsoft 지원 「Fix Bluetooth problems in Windows」: [페이지](https://support.microsoft.com/en-us/windows/hardware/bluetooth/fix-bluetooth-problems-in-windows) (확인일: 2026-12-15)
