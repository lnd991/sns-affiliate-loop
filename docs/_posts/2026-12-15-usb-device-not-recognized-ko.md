---
layout: "post"
title: "USB 기기가 인식되지 않을 때 — 포트와 케이블부터 순서대로 분리하기"
description: "USB 기기가 인식되지 않을 때 다른 포트와 허브 빼기 확인, 케이블 교체, 장치 관리자에서의 상태 확인, 다른 PC에서의 분리 순서로 절차를 정리합니다."
category: device
translation_key: usb-device-not-recognized
lang: ko
permalink: /ko/2026/12/15/usb-device-not-recognized/
date: "2026-12-15 00:00:00 +0900"
image: "/assets/img/post-56024.svg"
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=USB%E3%83%8F%E3%83%96&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

USB 기기를 꽂아도 반응이 없을 때 기기의 고장에 한정되지 않고, 포트나 케이블, 허브가 원인인 경우가 많습니다. 먼저 다른 포트에 직접 연결하는 등 부담이 적은 분리부터 시험합니다. 장치 관리자에서 상태를 보면 원인의 좁히기가 쉬워집니다.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="USB 기기가 인식되지 않을 때는 다른 포트와 직결, 케이블 교체, 장치 확인, 다른 PC 확인의 순서로 본다">
<defs><marker id="arr52007" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. 다른 포트·직결</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr52007)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. 케이블 교체</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr52007)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. 장치 확인</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr52007)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. 다른 PC로 확인</text>
</svg>
<figcaption>허브 경유로 불안정해지는 기기는 적지 않습니다. 한 번 직결로 시험합니다.</figcaption>
</figure>

## 다른 포트에 직결해 본다

USB 허브를 쓰고 있다면 허브를 빼고, PC 본체의 포트에 직접 연결해 봅니다. 앞면 포트가 아니라 뒷면 포트 등 다른 포트로도 바꿉니다. 기기의 전원이 켜져 있는지, 스위치가 있는 기종은 켜져 있는지도 확인합니다. Microsoft의 USB-C 지원에서도 다른 포트나 케이블에서의 확인이 안내되어 있습니다. 다시 꽂을 때 커넥터의 방향이나 먼지 막힘도 봅니다.

## 케이블을 교체해 본다

충전 전용 케이블은 데이터 통신을 할 수 없고, 기기가 인식되지 않는 원인이 됩니다. 데이터 전송 대응 케이블로 바꿔 시험합니다. 케이블이 너무 길거나 도중에 끊어져 있는 경우에도 짧은 다른 케이블로 비교합니다. USB-C 케이블은 전송 속도나 영상 출력의 대응이 제품에 따라 다르므로, 기기 부속 케이블로 시험하는 것이 확실합니다. 케이블을 바꿔 고쳐진다면 기기 본체의 고장이 아닙니다.

## 장치 관리자에서 상태를 본다

장치 관리자를 열어 기기 이름이 표시되는지, 경고 표시나 알 수 없는 장치가 없는지를 봅니다. Microsoft의 "Error codes in Device Manager in Windows"에서는 오류 코드별로 생각할 수 있는 원인과 대처가 정리되어 있습니다. 목록에 없으면 PC 재시작 후에 다시 꽂습니다. 드라이버의 갱신은 제조사의 공식 페이지에서 하는 것이 안전합니다.

## 증상에서 분리하기

| 증상 | 의심할 장소 | 확인할 것 |
| --- | --- | --- |
| 허브 경유로만 인식되지 않는다 | 허브·전원 공급 | 허브를 빼고 직결한다 |
| 충전은 되지만 데이터가 안 보인다 | 케이블 | 데이터 전송 대응 케이블로 바꾼다 |
| 경고 표시가 나와 있다 | 드라이버·오류 코드 | 장치 관리자에서 코드를 확인한다 |
| 어느 PC에서도 인식되지 않는다 | 기기 본체 | 커넥터의 파손이나 고장을 검토한다 |

## 다른 PC로 시험한 뒤에 판단한다

같은 기기를 다른 PC에 연결해 인식되는지로 PC 쪽인지 기기 쪽인지 나눌 수 있습니다. 반대로 다른 USB 기기를 지금의 PC로 시험하는 것도 유효합니다. 어느 PC에서도 인식되지 않는다면 케이블이나 커넥터의 파손, 기기의 고장이 생각됩니다. 제조사의 지원에 시험한 절차와 오류 표시를 전해 상담합니다. 데이터의 저장이 필요한 기기는 억지로 분해하지 말고 상담합니다.

## 정리

- 허브를 빼고 PC 본체의 다른 포트에 직결해 본다
- 데이터 전송에 대응한 케이블로 바꿔 시험한다
- 장치 관리자에서 경고 표시나 오류 코드를 확인한다
- 다른 PC에서도 인식되지 않으면 기기 쪽의 고장을 생각하고, 제조사에 문의한다

PC 주변 손질은 [재택근무 PC의 유지보수](/sns-affiliate-loop/ko/2026/12/09/iteration-079-home-office-pc-maintenance/), 중고 PC의 보는 방법은 [중고 PC와 Windows 11](/sns-affiliate-loop/ko/2026/12/09/iteration-066-used-pc-windows11/) 글도 참고하세요.

함께 읽을 거리: [USB 허브 경유로 기기가 끊길 때의 확인 — 허브를 빼고 직접 연결하는 분리](/sns-affiliate-loop/2026/12/15/usb-hub-device-drop/), [스마트폰 충전이 느릴 때의 확인 — 케이블·충전기와 온도부터 순서대로 나누기](/sns-affiliate-loop/ko/2026/12/15/smartphone-charging-slow/)

## 출처

- Microsoft 지원 「Fix USB-C problems in Windows」: [페이지](https://support.microsoft.com/en-us/windows/hardware/usb/fix-usb-c-problems-in-windows) (확인일: 2026-12-15)
- Microsoft 지원 「Error codes in Device Manager in Windows」: [페이지](https://support.microsoft.com/en-us/windows/hardware/drivers/error-codes-in-device-manager-in-windows) (확인일: 2026-12-15)
