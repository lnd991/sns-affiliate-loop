---
layout: post
title: "마우스가 인식되지 않을 때의 확인 순서 — 연결·페어링·드라이버를 순서대로 가려낸다"
description: "마우스가 반응하지 않거나 인식되지 않을 때, USB 포트와 케이블, 무선의 페어링, 디바이스 관리자, 다른 PC에서의 가려내기의 순서로 확인하는 절차를 Microsoft의 지원 정보를 바탕으로 정리합니다."
category: device
translation_key: mouse-not-detected
lang: ko
permalink: /ko/2026/12/15/mouse-not-detected/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-56021.svg
affiliate: true
affiliate_link: "https://px.a8.net/svt/ejp?a8mat=4BIPPT+7IATF6+52IU+60H7M"
affiliate_advertiser: "Catchy"

---

마우스가 반응하지 않을 때, 원인은 마우스 본체라고는 할 수 없습니다. 전원 공급, USB 포트, 허브, 배터리, 페어링, 드라이버의 어딘가에서 멈춰 있는 경우가 많습니다. 여기서는 Microsoft의 지원 정보를 바탕으로, 부담이 적은 순서로 확인하는 절차를 정리합니다.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="마우스가 인식되지 않을 때는 연결과 전원, 페어링, 드라이버, 다른 PC에서의 확인의 순으로 본다">
<defs><marker id="arr-mouse-not-detected" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. 연결과 전원</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-mouse-not-detected)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. 페어링</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-mouse-not-detected)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. 드라이버</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-mouse-not-detected)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. 다른 PC로 확인</text>
</svg>
<figcaption>왼쪽부터 순서대로 확인하고, 원인이 발견된 단계에서 그곳을 고칩니다.</figcaption>
</figure>

## 먼저 증상을 나눈다

한마디로 「인식되지 않는다」고 해도, 보는 곳은 증상에 따라 달라집니다.

| 증상 | 의심할 곳 | 처음에 할 일 |
| --- | --- | --- |
| 램프도 켜지지 않는다 | 전원 공급·케이블·배터리 | 다른 포트에 직접 연결하고 배터리를 갈는다 |
| 램프는 켜지지만 커서가 나오지 않는다 | 인식·드라이버 | 디바이스 관리자를 본다 |
| Bluetooth 마우스만 연결되지 않는다 | 페어링 | 한 번 삭제하고 다시 추가한다 |
| 다른 PC에서는 움직인다 | PC 쪽 | 포트와 드라이버를 확인한다 |

## 연결과 전원을 확인한다

처음에, 전기가 닿는지와 USB 기기로 잡히는지를 봅니다. Microsoft의 지원에서도 USB 케이블을 뺐다가 잠시 기다려 드라이버가 해제된 뒤 다시 꽂는 방법이 안내되어 있습니다.

- 10초 정도 기다린 뒤 다시 꽂는다
- 다른 USB 포트(앞면·뒷면, USB 2.0·3.0)를 시도한다
- 허브를 빼고 직접 연결하고, 허브를 쓴다면 전원 공급을 확인한다
- 케이블의 상처, 배터리 방전, 충전 부족, 밑면의 전원 스위치, 센서의 얼룩을 본다

## 무선의 연결을 확인한다

수신기를 10초 뺐다가 다시 꽂습니다. 밑면이나 수신기에 리셋 버튼이 있으면 누릅니다. Bluetooth는 「설정 > Bluetooth 및 디바이스」에서 켜짐을 확인하고, 목록에 나오지 않는 경우는 디바이스 검색을 「상세」로 합니다. 그래도 안 되면 「디바이스 제거」를 하고 다시 추가합니다. Bluetooth 자체가 의심스러울 때는 문제 해결과 어댑터의 드라이버 업데이트를 합니다.

## 디바이스 관리자에서 상태를 본다

커서가 나오지 않을 때는 시작을 오른쪽 클릭해 디바이스 관리자를 열고, 「마우스 및 기타 포인팅 디바이스」「휴먼 인터페이스 디바이스」「범용 직렬 버스 컨트롤러」를 봅니다. 경고 표시가 있는 항목은 「디바이스 상태」의 코드를 읽습니다.

- 코드 10: 시작할 수 없음 → 드라이버를 업데이트
- 코드 28: 드라이버 미설치 → 삭제하고 다시 스캔
- 코드 43: 문제를 보고하고 중지 → 다시 설치
- 코드 22: 사용 안 함 → 사용으로 설정

드라이버는 「드라이버 업데이트」나 Windows Update로 업데이트하고, 개선되지 않으면 제거한 뒤 「하드웨어 변경 사항 검색」을 실행합니다. USB 기기 전반에서 같은 증상이라면, [USB 기기가 인식되지 않을 때의 글](/sns-affiliate-loop/ko/2026/12/15/usb-device-not-recognized/)을 먼저 확인하세요.

## 다른 PC·다른 마우스로 가려낸다

같은 마우스를 다른 PC에서 시도합니다. 거기서도 움직이지 않으면 마우스 본체, 움직이면 PC 쪽입니다. 반대로 다른 마우스를 지금의 PC에서 시도해 움직이면 원래의 마우스, 움직이지 않으면 PC 쪽으로 판단할 수 있습니다. 커서는 나오지만 끊기거나 튀는 경우는, 「설정 > Bluetooth 및 디바이스 > 마우스」에서 포인터 속도나 「포인터 정확도 향상」을 확인하고, 자세한 것은 [마우스가 끊길 때의 글](/sns-affiliate-loop/ko/2026/12/15/mouse-disconnects/)을 보세요. 키보드도 반응하지 않는다면, [키보드가 인식되지 않을 때의 글](/sns-affiliate-loop/2026/12/15/keyboard-not-detected/)도 함께 보세요.

## 정리

- 전원 공급과 USB 연결을 먼저 보고, 포트·허브 없이·배터리의 순으로 시도한다
- 무선은 수신기의 다시 꽂기, 리셋, 재페어링을 본다
- 디바이스 관리자의 코드로 드라이버인지 사용 중지인지 판단한다
- 다른 PC·다른 마우스로 비교해, 본체인지 PC 쪽인지 나눈다
- 문의 전에 증상, 시도한 것, 오류 코드를 적어 둔다

함께 읽을 거리: [마이크가 인식되지 않을 때의 확인 순서 — 입력 대상·허용·앱·드라이버를 순서대로 가려낸다](/sns-affiliate-loop/ko/2026/12/15/microphone-not-detected/)

## 출처

- Microsoft 지원 「Mouse and keyboard problems in Windows」: [페이지](https://support.microsoft.com/en-us/windows/hardware/input-devices/mouse-and-keyboard-problems-in-windows) (확인일: 2026-12-15)
- Microsoft 지원 「Change mouse settings」: [페이지](https://support.microsoft.com/en-us/windows/hardware/input-devices/change-mouse-settings) (확인일: 2026-12-15)
- Microsoft 지원 「Error codes in Device Manager in Windows」: [페이지](https://support.microsoft.com/en-us/windows/hardware/drivers/error-codes-in-device-manager-in-windows) (확인일: 2026-12-15)
- Microsoft 지원 「Fix Bluetooth problems in Windows」: [페이지](https://support.microsoft.com/en-us/windows/hardware/bluetooth/fix-bluetooth-problems-in-windows) (확인일: 2026-12-15)
