---
layout: post
title: "마이크 설정을 초기화하기 전에 확인할 것"
description: "마이크의 상태가 나쁠 때 설정을 초기화하기 전에, 사라지는 설정의 정리, 증상의 메모, 음소거와 권한 확인, 기록해둘 항목, 초기화 후 되돌리는 방법을 Microsoft와 Google의 공식 지원을 바탕으로 정리합니다."
category: device
translation_key: microphone-before-reset
lang: ko
permalink: /ko/2026/12/15/microphone-before-reset/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52018.svg
affiliate: true
affiliate_link: "https://px.a8.net/svt/ejp?a8mat=4BIPPT+7IATF6+52IU+60H7M"
affiliate_advertiser: "Catchy"

---

마이크의 상태가 나쁠 때 「설정 초기화」는 빠른 해결책처럼 보입니다. 하지만 초기화는 되돌리는 조작이 아니라 기본값으로 바꾸는 조작입니다. 입력 장치, 볼륨, 앱별 권한, 소리 강조까지 바뀌고, 고쳐지지 않은 채 설정만 잃을 수도 있습니다. 초기화 전에 끝내 둘 확인을 Microsoft와 Google의 공식 지원에서 정리합니다.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="마이크의 초기화는 증상 메모, 설정 기록, 가려내기를 거쳐 마지막에 진행하고, 마지막에 설정을 되돌린다">
<defs><marker id="arr-microphone-before-reset" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="15">1. 증상 메모</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-microphone-before-reset)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="15">2. 설정 기록</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-microphone-before-reset)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="15">3. 가려내기</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-microphone-before-reset)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="15">4. 초기화와 복구</text>
</svg>
<figcaption>초기화는 마지막으로 미루고, 그 전에 증상과 설정을 남겨둡니다.</figcaption>
</figure>

## 초기화로 사라지는 것을 먼저 안다

「마이크 초기화」는 하나가 아닙니다. Windows의 소리 설정, 프라이버시 권한, 회의 앱, 브라우저의 사이트 권한, 드라이버, 헤드셋 같은 기기 본체의 설정입니다. 층이 다르면 고치는 곳도 달라집니다. Microsoft의 문제 해결도 소리 강조, 기본 장치, 오디오 서비스, 드라이버로 단계를 나눠 있습니다. 기기 본체의 초기화는 [헤드셋 설정을 초기화하기 전에 확인할 것](/sns-affiliate-loop/ko/2026/12/15/headset-before-reset/) 글에 정리했습니다.

## 증상과 쓰고 있는 앱을 메모한다

초기화 전에 언제부터·어떤 앱에서·무엇이 생기는지 한 줄로 남깁니다. 녹음이 안 된다, 상대에게 안 들린다, 볼륨이 작다, 끊긴다 중 어느 것인지에 따라 볼 곳이 달라집니다. 웹 회의에서만이라면 앱이나 브라우저, 어디서든 생긴다면 Windows나 기기를 의심합니다. 메모가 있으면 나중에 같은 조건으로 비교할 수 있습니다.

## 초기화 전에 가려낸다

먼저 마이크가 음소거되어 있지 않은지 확인합니다. Microsoft도 음소거를 처음에 꼽습니다. 다음으로 「설정」→「시스템」→「소리」에서 입력 장치를 고르고, 속성의 「마이크 테스트」로 녹음과 재생을 확인합니다. 입력 볼륨이 작으면 슬라이더로 조정합니다. 그래도 안 되면 소리 강조를 끄고 「장치 사용」이 활성인지도 봅니다.

권한도 봅니다. 「설정」→「개인 정보 및 보안」→「마이크」에서 「마이크 액세스」, 「앱이 마이크에 액세스하도록 허용」, 쓰는 앱의 토글이 켜져 있는지 확인합니다. 데스크톱 앱은 목록에 나오지 않으므로 「데스크톱 앱이 마이크에 액세스하도록 허용」으로 제어합니다. 브라우저로 회의를 쓴다면 Chrome의 「설정」→「개인 정보 및 보안」→「사이트 설정」→「마이크」에서 해당 사이트의 권한과 기본 마이크를 확인합니다.

## 기록해 두고 싶은 설정

되돌리고 싶은 항목만 메모나 사진으로 남깁니다.

| 층 | 초기화로 바뀌기 쉬운 것 | 기록하는 곳 |
| --- | --- | --- |
| Windows의 소리 | 기본 입력 장치, 입력 볼륨, 소리 강조 | 「설정」→「시스템」→「소리」 |
| Windows의 프라이버시 | 마이크 액세스, 앱별 권한 | 「설정」→「개인 정보 및 보안」→「마이크」 |
| 회의 앱 | 입력 장치, 음소거, 노이즈 억제 | 각 앱의 음성 설정 |
| 브라우저 | 사이트별 권한, 기본 마이크 | Chrome의 「사이트 설정」→「마이크」 |
| 기기 본체 | 페어링, 본체의 소리 설정 | 제조사의 매뉴얼 |

본체의 항목은 기종에 따라 다르므로 매뉴얼로 확인합니다.

## 초기화할 때의 순서와 되돌리는 방법

먼저 초기화하지 않고 되돌릴 수 있는 것을 되돌립니다. 강조를 껐다면 원래 값, 끈 권한이라면 원래의 켜짐, 지운 브라우저의 예외라면 다시 허용입니다. 드라이버를 다시 깔 때는 장치 관리자에서 「사운드, 비디오 및 게임 컨트롤러」를 열고 대상의 「디바이스 제거」를 실행합니다. 「이 디바이스의 드라이버 삭제」에 체크하고 재시작하면 Windows가 다시 설치를 시도합니다. 돌아오지 않으면 「하드웨어 변경 사항 검색」을 실행합니다.

불조가 계속되면 「Windows Audio」와 「Windows Audio Endpoint Builder」 등의 서비스를 다시 시작합니다. 업데이트 후 나빠졌다면 드라이버 롤백도 선택할 수 있습니다.

초기화 후에는 입력 장치, 볼륨, 소리 강조, 앱의 마이크, 사이트 권한 순으로 다시 넣고 테스트 녹음으로 확인합니다. 고쳐지지 않으면 [마이크가 인식되지 않을 때의 확인 순서](/sns-affiliate-loop/ko/2026/12/15/microphone-not-detected/)나 [웹 회의 음성 체크](/sns-affiliate-loop/ko/2026/12/11/iteration-144-web-meeting-audio-check/) 글로 가려냅니다.

## 정리

- 「초기화」는 층별로 따로. Windows, 앱, 브라우저, 드라이버, 기기 본체를 나눠 생각한다
- 초기화 전에 증상을 메모하고 음소거, 기본 입력 장치, 권한, 소리 강조를 확인한다
- 되돌리고 싶은 설정을 기록한 뒤 초기화하고, 설정 재입력과 테스트 녹음까지를 한 세트로 한다

함께 읽을 거리: [모니터 설정을 초기화하기 전에 확인할 것](/sns-affiliate-loop/ko/2026/12/15/monitor-before-reset/) 글

## 출처

- Microsoft 지원 「Fix microphone problems」: [페이지](https://support.microsoft.com/en-us/windows/hardware/drivers/fix-microphone-problems) (확인일: 2026-12-15)
- Microsoft 지원 「Windows camera, microphone, and privacy」: [페이지](https://support.microsoft.com/en-us/windows/windows-camera-microphone-and-privacy-a83257bc-e990-d54a-d212-b5e41beba857) (확인일: 2026-12-15)
- Microsoft 지원 「Fix sound or audio problems in Windows」: [페이지](https://support.microsoft.com/en-us/windows/fix-sound-or-audio-problems-in-windows-73025246-b61c-40fb-671a-2535c7cd56c8) (확인일: 2026-12-15)
- Google Chrome 도움말 「Use your camera and microphone in Chrome」: [페이지](https://support.google.com/chrome/answer/2693767) (확인일: 2026-12-15)
