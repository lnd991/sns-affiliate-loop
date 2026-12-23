---
layout: "post"
title: "소리 출력 대상이 멋대로 바뀔 때 — 기본 장치와 앱 쪽 선택부터 확인한다"
description: "소리 출력 대상이 멋대로 바뀔 때, Windows의 기본 출력 장치, 앱별 스피커 설정, 연결의 타이밍, Bluetooth 재연결의 순으로 확인하는 절차를 정리합니다."
category: device
translation_key: audio-output-device-switch
lang: ko
permalink: /ko/2026/12/15/audio-output-device-switch/
date: "2026-12-15 00:00:00 +0900"
image: "/assets/img/post-54006.svg"
affiliate: true
affiliate_link: "https://px.a8.net/svt/ejp?a8mat=4BIPPT+7IATF6+52IU+60H7M"
affiliate_advertiser: "Catchy"

---

헤드셋으로 듣고 있으리라 생각했는데 모니터의 스피커에서 소리가 나거나, 회의 중에 바뀌는 일이 있습니다. 대부분의 경우는 고장이 아니라, 기본 출력 장치가 바뀌었거나 앱 쪽에서 다른 기기가 선택되어 있는 경우입니다. 순서대로 확인합니다.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="소리 출력 대상이 멋대로 바뀔 때는 기본 출력 장치, 앱의 스피커 설정, 연결의 타이밍, Bluetooth 재연결의 순으로 확인한다">
<defs><marker id="arr54006" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. 기본 출력</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr54006)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. 앱 설정</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr54006)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. 연결의 타이밍</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr54006)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. Bluetooth 재연결</text>
</svg>
<figcaption>OS의 기본값과 앱의 선택이 어긋나면, 바뀐 것처럼 보입니다.</figcaption>
</figure>

## 기본 출력 장치를 본다

먼저, Windows에서 무엇이 출력 장치로 선택되어 있는지 봅니다. 「설정」→「시스템」→「소리」→「출력」에서, 사용하려는 스피커나 헤드셋을 선택할 수 있습니다. Microsoft의 「Windows의 소리 문제를 해결하는 방법」 안내도, 먼저 출력 장치의 확인을 안내하고 있습니다. HDMI 모니터 중에는 스피커가 내장된 것이 있어, 모니터 이름이 출력 대상으로 선택되어 있는 경우가 있습니다. 작업 표시줄의 음량 아이콘에서도 전환할 수 있습니다.

## 앱별 스피커 설정을 본다

Windows에서 고쳐졌는데 회의 앱만 소리가 나지 않는 경우는, 앱 쪽의 스피커 설정을 봅니다. Teams나 Meet, Zoom 등에는 각자 고유의 스피커 선택이 있습니다. OS의 설정을 바꿨는데도 앱이 이전 선택을 유지하고 있는 경우가 있으므로, 앱 쪽도 같은 기기에 맞춥니다. Windows에는 앱별로 음량과 출력 대상을 지정하는 기능도 있으므로, 특정 앱만 다른 기기가 되어 있는 경우도 확인합니다.

## 연결의 타이밍을 본다

모니터의 전원을 켠 뒤나, USB 헤드셋을 다시 꽂은 뒤에 바뀌는 경우는, 연결의 순서가 영향을 주고 있습니다. Microsoft의 「음성 출력 장치를 찾을 수 없는 경우의 해결 방법」 안내에서도, 연결과 기본 장치의 확인이 절차에 올라 있습니다. 대책으로는, 회의 전에 기기를 연결한 다음 앱을 여는 것, 쓰지 않는 출력 장치를 소리 설정에서 비활성화해 두는 것 같은 정리가 유효합니다. 독이나 허브를 통해 연결하고 있는 경우는, 허브를 빼고 직접 연결에서도 확인합니다.

## Bluetooth의 재연결을 확인한다

Bluetooth 헤드셋에서는, 전원을 껐다 켜거나 절전 모드 복귀로 재연결되고, 그 타이밍에 출력 대상이 바뀌는 일이 있습니다. 작업 표시줄의 음량 아이콘으로 현재 출력 대상을 확인하고, 다르면 다시 선택합니다. 그래도 바뀌는 경우는, 일단 연결을 끊고 다시 연결해, PC 쪽의 기본 장치를 헤드셋에 고정합니다. 다른 앱에서는 정상인데 특정 상황에서만 바뀌는 경우는, 앱의 기기 설정을 우선해 다시 봅니다.

## 증상으로 가른다

| 증상 | 의심할 곳 | 확인할 것 |
| --- | --- | --- |
| 모니터에서 소리가 난다 | 기본 출력 | 소리 설정에서 헤드셋을 선택한다 |
| 회의에서만 소리가 나지 않는다 | 앱의 선택 | 앱 안의 스피커 설정 |
| 절전 모드 복귀로 바뀐다 | 연결의 타이밍 | 복귀 후 작업 표시줄에서 다시 선택한다 |
| 어떤 앱에서도 불안정하다 | 장치·드라이버 | 재연결과 제조사 지원 |

## 정리

- Windows의 기본 출력 장치를 확인한다
- 회의 앱 쪽의 스피커 선택도 같은 기기에 맞춘다
- 연결의 순서를 정돈하고, 쓰지 않는 출력은 비활성화해 둔다
- Bluetooth는 연결 해제와 재연결로 기본값을 다시 고정한다

헤드셋 고르기는 [재택근무의 헤드셋 고르기](/sns-affiliate-loop/ko/2026/12/09/iteration-098-home-office-headset/) 글, 마이크 쪽은 [PC 마이크의 도입 전 확인](/sns-affiliate-loop/ko/2026/12/11/pc-microphone-checklist/) 글, 전체의 점검은 [웹 회의의 음성 체크](/sns-affiliate-loop/ko/2026/12/11/iteration-144-web-meeting-audio-check/) 글도 참고하세요.

## 출처

- Microsoft 지원 「Fix sound or audio problems in Windows」: [페이지](https://support.microsoft.com/en-us/windows/hardware/audio/fix-sound-or-audio-problems-in-windows) (확인일: 2026-12-15)
- Microsoft 지원 「Fix missing or undetected audio output device in Windows」: [페이지](https://support.microsoft.com/en-us/windows/hardware/audio/fix-missing-or-undetected-audio-output-device-in-windows) (확인일: 2026-12-15)
