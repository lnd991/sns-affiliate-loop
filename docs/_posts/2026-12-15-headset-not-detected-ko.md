---
layout: post
title: "헤드셋이 인식되지 않을 때의 확인 순서"
description: "헤드셋이 인식되지 않을 때, 연결 방식의 정리, 포트와 케이블, Windows의 디바이스 인식, Bluetooth와 앱의 마이크 권한의 순서로 가리는 절차를 정리합니다."
category: device
translation_key: headset-not-detected
lang: ko
permalink: /ko/2026/12/15/headset-not-detected/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52004.svg
affiliate: true
affiliate_link: "https://px.a8.net/svt/ejp?a8mat=4BIPPT+7IATF6+52IU+60H7M"
affiliate_advertiser: "Catchy"

---

「헤드셋이 인식되지 않는다」고 해도, 유선의 USB, USB-C, 3.5mm, Bluetooth에서는 원인의 장소가 달라집니다. 새 기기를 사기 전에 연결 방식별로 가리면, 고칠 수 있는 곳이 보입니다. 여기서는, Windows를 중심으로 확인하는 순서를 정리합니다.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="헤드셋이 인식되지 않을 때는 연결과 포트, 디바이스 인식, 앱과 권한, 다른 PC에서의 확인의 순서로 본다">
<defs><marker id="arrHeadsetNotDetected" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. 연결·포트</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arrHeadsetNotDetected)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. 디바이스 인식</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arrHeadsetNotDetected)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. 앱·권한</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arrHeadsetNotDetected)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. 다른 PC에서 확인</text>
</svg>
<figcaption>연결을 확인하고, Windows 측, 앱 측의 순서로 보고, 마지막에 기기인지 PC인지를 가립니다.</figcaption>
</figure>

## 먼저 연결 방식을 가른다

헤드셋은, 보이는 것이 같아도 몇 가지 연결 방식으로 나뉩니다. USB-A나 USB-C의 케이블로 연결하는 것, 3.5mm의 단자에 꽂는 것, Bluetooth로 무선 연결하는 것입니다. USB-C의 음성 어댑터를 쓰고 있는 경우는, 아날로그와 디지털의 2종류가 있고, Microsoft의 USB-C 지원에서는, 많은 PC는 디지털의 음성 어댑터만 대응한다고 안내되어 있습니다. 먼저, 자신이 어느 방식으로 연결하고 있는지를 확인합니다.

## 물리 연결과 포트를 확인한다

USB 허브를 쓰고 있는 경우는 허브를 빼고, PC 본체의 다른 포트에 직접 연결합니다. 케이블도, 충전 전용이 아니라 데이터 전송에 대응한 것이나, 기기 부속의 것으로 바꾸어 비교합니다. 커넥터에 오염이 있는 경우는, 전원을 끈 위에서 압축 공기를 써서 청소합니다. 금속물을 끼워 넣어 청소하지 않습니다. 헤드셋에 뮤트 버튼이 있는 기종은, 뮤트가 유효화되어 있지 않은지도 봅니다. 마이크가 반응하지 않을 뿐일 때는, 이 확인만으로 고쳐지는 일이 있습니다.

## Windows 측의 인식을 확인한다

디바이스 관리자를 열고, 「사운드, 비디오 및 게임 컨트롤러」를 펼칩니다. 헤드셋으로 보이는 항목이 있으면 마우스 오른쪽 버튼으로 눌러 「디바이스 사용」을 고릅니다. 보이지 않는 경우는 「보기」→「숨겨진 디바이스의 표시」를 고르고, 「동작」→「하드웨어 변경 사항 검사」를 실행합니다. Microsoft의 지원에서도, 이 절차는 음성 출력 디바이스가 보이지 않는 경우의 대처로 안내되어 있습니다. 설정의 「소리」에서 출력 대상과 입력 대상에 헤드셋이 표시되는지, 마이크의 테스트로 레벨이 움직이는지도 확인합니다.

## Bluetooth와 앱 설정을 확인한다

Bluetooth의 헤드셋은, 전원이 들어오고, 충전되고, PC 가까이 있는 것을 확인한 뒤에, 한 번 「디바이스의 제거」를 하고 다시 페어링합니다. 주위의 USB 3.0 기기가 전파와 간섭할 수 있으므로, 가까이 꽂은 기기가 있으면 멀리 하여 시도합니다. 앱 측에서는, Windows의 「설정」→「개인 정보 및 보안」→「마이크」에서 마이크로의 접근이 허가되어 있는지, 회의 앱의 설정에서 입력 기기가 목적의 헤드셋으로 되어 있는지를 확인합니다.

## 증상별의 가리기

| 증상 | 의심할 장소 | 확인할 것 |
| --- | --- | --- |
| 충전 램프는 켜지지만 소리가 나지 않는다 | 케이블·출력 대상 | 데이터 대응 케이블로 바꾸고, 출력 대상을 고른다 |
| 마이크만 반응하지 않는다 | 뮤트·권한 | 뮤트 해제, 마이크 권한, 기본의 입력 대상 |
| Bluetooth의 목록에 나오지 않는다 | 페어링·전파 | 충전, 다시 페어링, USB 3.0 기기에서 멀리한다 |
| 「오디오 출력 디바이스가 없습니다」 | 드라이버 | 디바이스 관리자로 사용·갱신한다 |
| 어느 PC에서도 인식하지 않는다 | 기기 본체 | 케이블·커넥터를 확인하고, 제조사에 상담한다 |

드라이버를 갱신해도 고쳐지지 않는 경우는, 디바이스 관리자에서 음성 디바이스를 마우스 오른쪽 버튼으로 누르고, 드라이버를 삭제한 뒤에 다시 시작합니다. Windows는 시작 시에 드라이버를 다시 설치하려고 합니다. 마지막에, 같은 헤드셋을 다른 PC로 시험합니다. 다른 PC에서는 인식한다면 PC 측, 어느 PC에서도 인식하지 않는다면 기기 측의 문제로, 제조사의 지원에 시도한 절차와 오류 표시를 전하여 상담합니다.

## 정리

- 연결 방식을 확인하고, 허브를 빼고 PC 본체의 다른 포트에 직결한다
- 디바이스 관리자로 사용·숨겨진 디바이스·드라이버를 확인한다
- Bluetooth는 다시 페어링하고, 앱의 마이크 권한과 입력 대상을 확인한다
- 어느 PC에서도 인식하지 않는 경우는 기기 측을 의심하고, 제조사에 문의한다

헤드셋의 고르는 방법은 [재택근무의 헤드셋 고르기](/sns-affiliate-loop/ko/2026/12/09/iteration-098-home-office-headset/) 글에서, USB 연결의 가리기는 [USB 기기가 인식하지 않을 때](/sns-affiliate-loop/ko/2026/12/15/usb-device-not-recognized/) 글에서, 회의 전의 음성 확인은 [화상 회의의 음성 체크](/sns-affiliate-loop/ko/2026/12/11/iteration-144-web-meeting-audio-check/) 글도 참고하세요.

## 출처

- Microsoft 지원 「Fix missing or undetected audio output device in Windows」: [페이지](https://support.microsoft.com/en-us/windows/hardware/audio/fix-missing-or-undetected-audio-output-device-in-windows) (확인일: 2026-12-15)
- Microsoft 지원 「Fix microphone problems」: [페이지](https://support.microsoft.com/en-us/windows/hardware/drivers/fix-microphone-problems) (확인일: 2026-12-15)
- Microsoft 지원 「Fix Bluetooth problems in Windows」: [페이지](https://support.microsoft.com/en-us/windows/hardware/bluetooth/fix-bluetooth-problems-in-windows) (확인일: 2026-12-15)
- Microsoft 지원 「Fix USB-C problems in Windows」: [페이지](https://support.microsoft.com/en-us/windows/hardware/usb/fix-usb-c-problems-in-windows) (확인일: 2026-12-15)
