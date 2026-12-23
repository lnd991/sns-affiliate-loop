---
layout: post
title: "마이크가 인식되지 않을 때의 확인 순서 — 입력 대상·권한·앱·드라이버 순으로 가려낸다"
description: "마이크가 인식되지 않을 때, 연결과 입력 대상, Windows의 마이크 권한, 앱과 브라우저의 권한, 드라이버와 다른 PC로 가려내는 순서의 확인 절차를 Microsoft와 Google의 공식 지원을 바탕으로 정리합니다."
category: device
translation_key: microphone-not-detected
lang: ko
permalink: /ko/2026/12/15/microphone-not-detected/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52005.svg
affiliate: true
affiliate_link: "https://px.a8.net/svt/ejp?a8mat=4BIPPT+7IATF6+52IU+60H7M"
affiliate_advertiser: "Catchy"

---

「마이크가 인식되지 않는다」고 해도, 목록에 아예 없는지, 목록에는 있는데 미터가 움직이지 않는지, 특정 앱에서만 못 쓰는지에 따라 볼 곳이 달라집니다. 교체 전에 연결, Windows 권한, 앱, 드라이버 순으로 가려내면 고칠 수 있는 곳이 보입니다. Microsoft와 Google의 공식 지원에 따라 정리합니다.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="마이크가 인식되지 않을 때는 연결과 입력 대상, Windows의 권한, 앱과 브라우저, 드라이버와 다른 PC 순으로 확인한다">
<defs><marker id="arr-microphone-not-detected" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. 연결·입력 대상</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-microphone-not-detected)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. Windows 권한</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-microphone-not-detected)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. 앱·브라우저</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-microphone-not-detected)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. 드라이버·다른 PC</text>
</svg>
<figcaption>왼쪽부터 차례로 확인하고, 문제가 발견된 단계에서 그 부분을 고칩니다.</figcaption>
</figure>

## 증상을 4가지로 나눈다

다음 표로 자신의 상태를 구분합니다.

| 증상 | 의심할 곳 | 처음 볼 것 |
| --- | --- | --- |
| 입력 장치 목록에 나오지 않는다 | 연결·드라이버 | 포트, 케이블, 장치 관리자 |
| 목록에는 나오는데 미터가 움직이지 않는다 | 기본 입력 대상·음소거 | 입력 장치의 선택과 볼륨 |
| 특정 앱에서만 못 쓴다 | 앱·브라우저의 권한 | 앱 설정, 사이트별 권한 |
| 다른 PC에서는 쓸 수 있다 | PC 쪽의 설정 | Windows의 권한과 드라이버 |

## 연결과 입력 대상을 확인한다

먼저 마이크가 제대로 연결되어 있는지 봅니다. USB 허브를 쓰고 있다면 허브를 빼고 PC 본체의 다른 USB 포트에 직접 연결합니다. 3.5mm 단자는 Microsoft의 안내대로 핑크가 마이크 입력, 초록이 음성 출력입니다. USB-C 변환 어댑터는 음성에 대응한 것인지도 확인합니다. Bluetooth 마이크는 페어링과 연결을 다시 봅니다.

다음으로 Windows의 입력 대상을 확인합니다. 「설정」→「시스템」→「소리」→「입력」에서 장치를 고르고, 마이크 테스트로 목소리가 미터에 반영되는지 봅니다. 다른 마이크가 선택되어 있었을 뿐으로 해결되는 경우도 있습니다. 연결 방식별 가려내기는 [헤드셋이 인식되지 않을 때의 확인 순서](/sns-affiliate-loop/ko/2026/12/15/headset-not-detected/) 글도 참고하세요.

## Windows의 마이크 권한을 확인한다

목록에 나오지 않을 때는 Windows의 권한도 의심합니다. Microsoft는 업데이트 후 마이크가 검출되지 않는 경우 앱에 대한 권한이 필요하다고 안내합니다. 「설정」→「개인 정보 및 보안」→「마이크」에서 다음 항목이 켜져 있는지 확인합니다.

- 「마이크 액세스」
- 「앱이 마이크에 액세스하도록 허용」
- 쓰는 앱 개별의 토글

데스크톱 앱은 목록에 나오지 않으므로 「데스크톱 앱이 마이크에 액세스하도록 허용」으로 제어합니다. 웹캠 내장 마이크라면 같은 곳의 「카메라」 권한도 필요할 수 있습니다.

## 앱과 브라우저의 권한을 확인한다

Windows 쪽에서 허용되어 있어도 앱 쪽에 권한이 없으면 쓸 수 없습니다. 회의 앱의 설정에서 입력 대상이 목표 마이크인지, 음소거되어 있지 않은지 봅니다. 헤드셋의 음소거 스위치와 서비스 쪽의 음소거도 해제합니다.

브라우저로 회의 서비스를 쓰는 경우 사이트별 권한도 필요합니다. Chrome이라면 「설정」→「개인 정보 및 보안」→「사이트 설정」→「마이크」에서 해당 사이트의 권한과 기본 마이크를 확인합니다. Microsoft Edge도 Windows의 권한에 더해 사이트별 권한이 필요합니다. 반영되지 않으면 브라우저나 PC를 재시작합니다. 앱 쪽 입력 대상의 생각 방식은 [헤드셋의 마이크가 쓰이지 않을 때](/sns-affiliate-loop/ko/2026/12/15/iteration-149-device-headset-mic-not-used/) 글에서도 다룹니다.

## 드라이버와 다른 PC로 가려낸다

여기까지 고쳐지지 않으면 드라이버를 다시 깝니다. 장치 관리자에서 「사운드, 비디오 및 게임 컨트롤러」를 펼치고 음성 장치를 마우스 오른쪽 버튼으로 눌러 「디바이스 제거」를 고릅니다. 「이 디바이스의 드라이버 삭제」에 체크해 실행하고 PC를 재시작합니다. 다시 설치되지 않으면 「작업」→「하드웨어 변경 사항 검색」을 실행하고 「드라이버 업데이트」로 최신화합니다.

그래도 안 되면 같은 마이크를 다른 PC에서 시험합니다. 다른 PC에서 인식된다면 PC 쪽, 어느 PC에서도 안 된다면 마이크 쪽의 문제입니다. 시험한 절차와 오류 표시를 제조사 지원에 전해 상담합니다. 교체 전의 확인은 [PC 마이크 도입 전 확인](/sns-affiliate-loop/ko/2026/12/11/pc-microphone-checklist/) 글도 참고하세요.

## 정리

- 입력 목록에 나오지 않는 것인지, 나오는데 미터가 움직이지 않는 것인지로 볼 곳을 나눈다
- 허브를 빼고 직결하고, 핑크 마이크 단자와 기본 입력 대상을 확인한다
- Windows의 권한과 앱·사이트별 권한을 모두 본다
- 드라이버를 다시 깔고, 다른 PC·다른 마이크로 가려낸다

## 출처

- Microsoft 지원 「Fix microphone problems」: [페이지](https://support.microsoft.com/en-us/windows/hardware/drivers/fix-microphone-problems) (확인일: 2026-12-15)
- Microsoft 지원 「Windows camera, microphone, and privacy」: [페이지](https://support.microsoft.com/en-us/windows/windows-camera-microphone-and-privacy-a83257bc-e990-d54a-d212-b5e41beba857) (확인일: 2026-12-15)
- Microsoft 지원 「Fix sound or audio problems in Windows」: [페이지](https://support.microsoft.com/en-us/windows/fix-sound-or-audio-problems-in-windows-73025246-b61c-40fb-671a-2535c7cd56c8) (확인일: 2026-12-15)
- Google Chrome 도움말 「Use your camera and microphone in Chrome」: [페이지](https://support.google.com/chrome/answer/2693767) (확인일: 2026-12-15)
