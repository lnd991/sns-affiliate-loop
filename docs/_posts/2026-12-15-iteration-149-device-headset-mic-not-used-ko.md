---
layout: post
title: "헤드셋의 마이크가 쓰이지 않을 때 — 입력 디바이스부터 순서대로 확인한다"
description: "헤드셋의 마이크가 쓰이지 않을 때, OS의 입력 디바이스, 마이크의 프라이버시 설정, 앱이나 브라우저의 권한, 뮤트 스위치와 연결의 순서로 가리는 절차를 정리합니다."
category: device
translation_key: iteration-149-device-headset-mic-not-used
lang: ko
permalink: /ko/2026/12/15/iteration-149-device-headset-mic-not-used/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-51005.svg
affiliate: true
affiliate_link: "https://px.a8.net/svt/ejp?a8mat=4BIPPT+7IATF6+52IU+60H7M"
affiliate_advertiser: "Catchy"

---

헤드셋을 쓰고 있는데 목소리가 닿지 않을 때, 원인은 기기의 고장이라고 할 수 없습니다. 다른 마이크가 선택되어 있다, 권한이 허가되어 있지 않다, 뮤트가 남아 있다, 중 하나인 일이 많습니다. 부담이 적은 순서로 확인합니다.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="마이크가 쓰이지 않을 때는 입력 디바이스, OS의 허가, 앱의 허가, 뮤트와 연결의 순서로 확인한다">
<defs><marker id="arr149" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. 입력 디바이스</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr149)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. OS의 허가</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr149)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. 앱의 허가</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr149)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. 뮤트·연결</text>
</svg>
<figcaption>상류부터 순서대로 확인하면, 고쳐야 할 곳을 찾기 쉬워집니다.</figcaption>
</figure>

## 입력 디바이스의 선택을 본다

먼저, 마이크로 무엇이 선택되어 있는지를 봅니다. Windows라면 「설정」→「시스템」→「소리」→「입력」입니다. 모니터나 웹카메라 내장의 마이크가 선택되어 있는 일이 있습니다. 회의 앱에도 고유의 마이크 설정이 있으므로, OS와 앱의 양쪽을 헤드셋에 맞춥니다. Google Meet의 도움말도, 올바른 마이크의 선택을 첫 확인 사항으로 들고 있습니다.

## OS의 마이크 허가를 확인한다

Windows에서는 「설정」→「개인 정보 및 보안」→「마이크」를 열고, 「마이크로의 접근」과 「앱에 마이크로의 접근 허가」, 쓰는 앱의 개별 토글을 확인합니다. 목록에 없는 데스크톱 앱은 「데스크톱 앱이 마이크에 접근할 수 있게 하기」로 제어됩니다. 사용 중에는 작업 표시줄에 마이크의 아이콘이 나옵니다. Edge에서는 사이트별의 허가도 필요합니다.

## 브라우저와 사이트의 권한을 확인한다

Chrome은 「설정」→「개인 정보 및 보안」→「사이트 설정」→「마이크」에서, 허가 상태와 기본의 마이크를 확인합니다. Meet은, Meet 그 자체, 브라우저, OS의 세 단계 모두에서 허가가 필요하다고 설명하고 있습니다. 반영되지 않을 때는 `chrome://restart`로 Chrome을 다시 시작한 뒤에 다시 참가합니다.

## 뮤트와 연결을 확인한다

케이블의 뮤트 스위치와, 회의 서비스 측의 뮤트를 해제합니다. Bluetooth에서는, 켜져 있는지, 올바른 음성 디바이스에 연결되어 있는지를 봅니다. 유선의 마이크 입력은 보통 분홍색의 잭입니다. 다른 USB 포트로 바꾼다, 허브를 뺀다 같은 가리기도 유효합니다.

## 증상으로 가린다

| 증상 | 의심할 장소 | 확인할 것 |
| --- | --- | --- |
| 미터가 움직이지 않는다 | 입력 디바이스 | OS와 앱에서 같은 기기를 고른다 |
| 다른 앱에서는 쓸 수 있다 | 사이트의 권한 | 브라우저와 Meet의 허가 |
| 갑자기 쓸 수 없게 되었다 | 뮤트·연결 | 스위치, Bluetooth, 다시 시작 |
| 어느 앱에서도 안 된다 | 드라이버·기기 | 다른 포트, 다른 PC, 제조사 |

여기까지에서 고쳐지지 않는 경우는, 녹음 디바이스가 무효화되어 있지 않은지, 드라이버가 최신인지를 확인하고, 마지막은 제조사의 지원에 상담합니다.

## 정리

- OS와 회의 앱의 양쪽에서 입력 디바이스를 확인한다
- 마이크의 허가와, 브라우저의 사이트별의 허가를 확인한다
- 뮤트 스위치, Bluetooth 연결, 앱의 뮤트를 해제한다
- 고쳐지지 않을 때는 증상에서 의심할 장소를 좁히고, 마지막은 제조사에 문의한다

마이크 고르기는 [재택근무의 헤드셋 고르기](/sns-affiliate-loop/ko/2026/12/09/iteration-098-home-office-headset/) 글에서, 들리기 어려움의 가리기는 [화상 회의의 음성 체크](/sns-affiliate-loop/ko/2026/12/11/iteration-144-web-meeting-audio-check/) 글에서, PC 측의 확인은 [PC 마이크의 도입 전 확인](/sns-affiliate-loop/ko/2026/12/11/pc-microphone-checklist/) 글도 참고하세요.

함께 읽을거리: [스캐너가 읽어 들이지 않을 때 — 전원·연결·앱의 순서로 확인한다](/sns-affiliate-loop/ko/2026/12/15/scanner-wont-scan/), [마우스가 끊긴다·커서가 튈 때 — 연결과 설정부터 순서대로 확인한다](/sns-affiliate-loop/ko/2026/12/15/mouse-disconnects/), [헤드폰의 한쪽 귀만 들릴 때 — 꽂기와 좌우 밸런스부터 확인한다](/sns-affiliate-loop/ko/2026/12/15/headset-one-ear/), [터치패드의 제스처가 듣지 않을 때 — 설정의 켜기·끄기부터 드라이버까지 순서대로 확인한다](/sns-affiliate-loop/2026/12/15/touchpad-gesture-not-working/), [소리의 출력 대상이 멋대로 전환될 때 — 기본 디바이스와 앱 측의 선택에서 확인한다](/sns-affiliate-loop/ko/2026/12/15/audio-output-device-switch/), [PC의 기동이 느릴 때 — 스타트업 앱부터 클린 부트까지 순서대로 확인한다](/sns-affiliate-loop/2026/12/15/pc-boot-slow/)

## 출처

- Google Meet 도움말 「Fix audio issues in Google Meet」: [페이지](https://support.google.com/meet/answer/10620276) (확인일: 2026-12-15)
- Google Chrome 도움말 「Use your camera and microphone in Chrome」: [페이지](https://support.google.com/chrome/answer/2693767) (확인일: 2026-12-15)
- Microsoft 지원 「Windows camera, microphone, and privacy」: [페이지](https://support.microsoft.com/en-us/windows/windows-camera-microphone-and-privacy-a83257bc-e990-d54a-d212-b5e41beba857) (확인일: 2026-12-15)
- Microsoft 지원 「Fix sound or audio problems in Windows」: [페이지](https://support.microsoft.com/en-us/windows/fix-sound-or-audio-problems-in-windows-73025246-b61c-40fb-671a-2535c7cd56c8) (확인일: 2026-12-15)
