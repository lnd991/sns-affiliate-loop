---
layout: "post"
title: "스캐너가 읽어 들이지 않을 때 — 전원·연결·앱의 순서로 확인하기"
description: "스캐너가 읽어 들이지 않을 때 전원과 연결, Windows에 스캐너 추가, 읽기 앱의 선택, 원고와 커버 상태의 순서로 분리하는 절차를 정리합니다."
category: device
translation_key: scanner-wont-scan
lang: ko
permalink: /ko/2026/12/15/scanner-wont-scan/
date: "2026-12-15 00:00:00 +0900"
image: "/assets/img/post-56033.svg"
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=%E3%82%B9%E3%82%AD%E3%83%A3%E3%83%8A%E3%83%BC&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

스캐너로 읽기가 시작되지 않을 때 원인은 스캐너 본체에 한정되지 않습니다. 전원이 켜져 있지 않다, PC에 기기로 추가되어 있지 않다, 읽기 앱이 선택되어 있지 않다 중 하나인 경우가 많습니다. 부담이 적은 순서로 확인합니다.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="스캐너가 읽어 들이지 않을 때는 전원과 연결, 스캐너 추가, 앱의 선택, 원고와 커버의 순서로 확인한다">
<defs><marker id="arr52005" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. 전원·연결</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr52005)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. 스캐너 추가</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr52005)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. 앱의 선택</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr52005)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. 원고·커버</text>
</svg>
<figcaption>먼저 기기가 PC에서 보이는지 확인하고, 다음으로 앱 쪽을 봅니다.</figcaption>
</figure>

## 전원과 연결을 확인한다

스캐너의 전원이 켜져 있는지, USB 케이블이나 LAN 케이블이 빠지지 않았는지를 봅니다. 무선 연결인 경우에는 스캐너와 PC가 같은 네트워크에 있는지를 확인합니다. 복합기에서는 프린터로는 인식되는데 스캐너로는 추가되지 않은 경우가 있습니다. Microsoft의 지원에서도 스캐너 추가 전에 전원과 연결의 확인이 안내되어 있습니다. USB 허브 경유라면 한 번 직접 연결해 봅니다.

## Windows에 스캐너를 추가한다

"설정"→"Bluetooth 및 장치"→"프린터 및 스캐너"에서 목표 스캐너가 목록에 있는지를 봅니다. 목록에 없으면 추가를 고르고, 제조사의 드라이버나 앱을 넣은 뒤에 재시도합니다. Microsoft의 "Install and use a scanner in Windows"에서도 Windows에 스캐너를 추가하는 절차가 안내되어 있습니다. 네트워크상의 스캐너는 IP 주소가 바뀌면 찾을 수 없게 될 수 있습니다.

## 읽기 앱을 확인한다

Windows의 "Windows Fax and Scan"이나 제조사 앱으로 읽기를 시험합니다. 앱에 따라 쓸 스캐너를 개별적으로 고르는 설정이 있습니다. 읽기 해상도가 너무 높으면 도중에 멈춘 것처럼 보일 수 있습니다. 먼저 해상도를 표준 설정으로 되돌려 시험하고, 잘 되면 조금씩 올립니다. 저장 폴더에의 쓰기 권한도 다시 봅니다.

## 원고와 커버의 상태를 본다

원고는 읽는 면을 아래로 하여 올바른 위치에 둡니다. ADF(자동 원고 송지)를 쓸 때는 원고를 맞춰 가이드에 붙이고, 매수를 사양 안으로 합니다. 커버가 뜨면 밝기 센서가 오작동할 수 있습니다. 유리면의 얼룩이나 지문은 부드러운 천으로 가볍게 닦아 냅니다. 두꺼운 책을 읽을 때는 커버를 세게 누르지 않도록 합니다.

## 증상에서 분리하기

| 증상 | 의심할 장소 | 확인할 것 |
| --- | --- | --- |
| 목록에 나오지 않는다 | 연결·추가 | 전원, 케이블, 기기의 추가 |
| 읽기가 시작되지 않는다 | 앱·선택 | 앱 내의 스캐너 선택, 해상도 |
| 도중에 멈춘다 | 원고·ADF | 원고의 맞춤 방법, 유리의 얼룩 |
| 프린터는 쓸 수 있다 | 스캐너 기능 | 스캐너로 추가되어 있는가 |

## 고쳐지지 않을 때의 확인

여기까지 해도 고쳐지지 않으면 다른 USB 포트나 다른 PC로 시험하고, 드라이버가 최신인지 확인합니다. Microsoft의 프린터 지원에서도 기기를 찾을 수 없을 때의 분리가 안내되어 있습니다. 어느 PC에서도 읽을 수 없다면 스캐너 본체나 ADF의 고장도 생각하고, 제조사의 지원에 상담합니다.

## 정리

- 전원, 케이블, 네트워크 연결을 처음에 확인한다
- Windows의 프린터 및 스캐너 목록에 추가되어 있는지 본다
- 앱 내의 스캐너 선택과 해상도 설정을 확인한다
- 원고의 두는 방법과 ADF, 유리의 얼룩을 다시 보고, 고쳐지지 않으면 제조사에 문의한다

PC 주변 손질은 [재택근무 PC의 유지보수](/sns-affiliate-loop/ko/2026/12/09/iteration-079-home-office-pc-maintenance/), 주변 기기 고르기는 [재택근무의 주변 기기 고르기](/sns-affiliate-loop/ko/2026/12/09/iteration-105-home-office-peripherals/) 글도 참고하세요.

함께 읽을 거리: [프린터의 인쇄가 느릴 때 — 큐·연결·설정의 순서로 확인하기](/sns-affiliate-loop/2026/12/15/printer-printing-slow/), [모니터의 화면이 어두운 채 돌아오지 않을 때 — 밝기 설정과 연결부터 순서대로 확인하기](/sns-affiliate-loop/ko/2026/12/15/monitor-too-dark/)

## 출처

- Microsoft 지원 「Install and use a scanner in Windows」: [페이지](https://support.microsoft.com/en-us/windows/hardware/printer/install-and-use-a-scanner-in-windows) (확인일: 2026-12-15)
- Microsoft 지원 「Fix printer connection and printing problems in Windows」: [페이지](https://support.microsoft.com/en-us/windows/hardware/printer/fix-printer-connection-and-printing-problems-in-windows) (확인일: 2026-12-15)
- Microsoft 지원 「Fix printer not found and printer not recognized errors in Windows」: [페이지](https://support.microsoft.com/en-us/windows/hardware/printer/fix-printer-not-found-and-printer-not-recognized-errors-in-windows) (확인일: 2026-12-15)
