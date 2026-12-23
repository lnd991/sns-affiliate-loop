---
layout: "post"
title: "Wi-Fi 재연결이 잦을 때의 분리 절차"
description: "Wi-Fi가 잦아끊기고 재연결될 때 단말의 절전 설정, 전파와 채널, IP 주소 취득, 라우터의 설정과 펌웨어의 순서로 확인하는 절차를 정리합니다."
category: network
translation_key: router-reconnects
lang: ko
permalink: /ko/2026/12/15/router-reconnects/
date: "2026-12-15 00:00:00 +0900"
image: "/assets/img/post-52101.svg"
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=Wi-Fi%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

Wi-Fi가 몇 분마다 끊겼다가 다시 연결되면 웹 회의나 온라인 작업이 도중에 멈춥니다. 라우터의 램프가 꺼졌다가 다시 켜진다면 "재시작", 램프가 켜진 채 단말만 끊긴다면 "재연결"로, 의심할 장소가 다릅니다. 부담이 적은 순서로 분리하는 절차를 정리합니다.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="Wi-Fi 재연결이 잦을 때는 단말의 설정, 전파와 간섭, IP 주소, 라우터 본체의 순서로 확인한다">
<defs><marker id="arrRouterReconnects" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. 단말의 설정</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arrRouterReconnects)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. 전파·간섭</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arrRouterReconnects)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. IP 주소</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arrRouterReconnects)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. 라우터 본체</text>
</svg>
<figcaption>재연결이 잦을 때는 단말 쪽부터 순서대로 확인하고, 집 안의 단말에서 일어나면 라우터 본체를 봅니다.</figcaption>
</figure>

## "재연결"과 "재시작"을 나눈다

먼저 현상이 어느 쪽인지 확인합니다. 재시작은 램프가 한 번 꺼지고 다시 켜질 때까지 수십 초에서 수분 걸립니다. 재연결은 램프가 켜진 채 Wi-Fi 아이콘만 끊기고, 몇 초 뒤에 다시 연결됩니다. Microsoft의 지원에서는 신호 막대가 위아래로 움직이는 동안은 연결 처리 중이라고 설명됩니다. 재연결이라면 전원이나 열보다 먼저 단말과 IP 주소를 확인합니다. 재시작 쪽의 확인은 [라우터의 재시작이 잦을 때의 확인](/sns-affiliate-loop/2026/12/15/router-reboot-frequent/) 글에 정리되어 있습니다.

## 단말의 절전 설정을 확인한다

Windows 노트북 등에서는 절전을 위해 Wi-Fi 어댑터가 일정 시간에 끊기고, 쓸 때마다 다시 연결되는 경우가 있습니다. Microsoft의 지원은 다음 두 점을 듭니다. 장치 관리자의 Wi-Fi 어댑터 속성에서 "전원 절약을 위해 이 장치를 끄기"의 체크를 푸는 것. 전원 옵션의 "무선 어댑터 설정"을 최대 성능으로 하는 것. 함께 드라이버를 최신으로 하면 끊기는 방식의 변화를 비교하기 쉬워집니다.

## 전파와 채널을 다시 본다

다음은 전파입니다. Apple은 각 밴드의 SSID를 하나의 이름으로 통일하고, 채널은 자동, 2.4GHz 대역의 폭은 20MHz로 하는 설정을 권장합니다. 2.4GHz 대역은 전자레인지나 블루투스 기기와 간섭하기 쉽고, 이웃의 라우터와 같은 채널이 되기도 합니다. Microsoft도 간섭을 줄이는 채널 변경 방법을 안내합니다. 거리나 벽, 금속제 가구도 영향을 주므로 두는 장소의 확인은 [Wi-Fi가 닿지 않는 장소에 대한 대책](/sns-affiliate-loop/ko/2026/12/15/wifi-dead-zone/) 글도 참고하세요.

## IP 주소를 받고 있는지 확인한다

끊길 때마다 "인터넷 없음"이 되는 경우에는 IP 주소의 취득을 의심합니다. Windows에서는 명령 프롬프트로 `ipconfig`를 실행해 IPv4 주소가 169.254.x.x가 아닌지를 봅니다. Microsoft의 지원에 따르면 이는 라우터에서 IP 주소를 받지 못한 상태로, DHCP가 유효한지 확인이 필요합니다. `ipconfig /release`와 `ipconfig /renew`로 다시 받고, 고쳐지지 않으면 라우터의 DHCP 설정을 봅니다. DHCP 서버가 여러 대면 주소가 중복되어 불안정해지므로, Apple은 1대만 두는 것을 권장합니다. 리스(대여 기간)도 끊기는 간격과 관계가 있습니다. RFC 2131에서는 단말이 연장을 요구하고, 주소가 올바르지 않으면 서버가 거부 응답을 보내고, 단말이 설정을 다시 받는 흐름이 정의되어 있습니다.

## 라우터의 설정과 펌웨어를 확인한다

마지막은 라우터 쪽입니다. 일본 총무성의 자택 Wi-Fi용 가이드라인이 드는 것은 5가지입니다. WPA2/WPA3에서의 암호화, 추측되기 어려운 비밀번호, 지원 기한 내의 기기, 최신 펌웨어, 설정의 정기 확인입니다. Apple도 펌웨어 자동 갱신과, WPA3(미대응 기기가 있으면 WPA2/WPA3 전환 모드)를 권장합니다. 설정을 바꿨다면 각 단말에서 네트워크를 삭제한 뒤 다시 참여하면 반영됩니다.

## 증상에서 분리하기

| 증상 | 의심할 장소 | 확인할 것 |
| --- | --- | --- |
| 일정한 시간마다 끊긴다 | 단말의 절전 | 어댑터의 전원 관리, 전원 플랜 |
| 특정 방이나 시간대에 끊긴다 | 전파·간섭 | 채널, 2.4GHz의 폭, 거리 |
| 끊긴 뒤 "인터넷 없음" | IP 주소 | 169.254.x.x, release와 renew |
| 집 안의 단말이 동시에 끊긴다 | 라우터 본체 | 펌웨어, 램프, 연결 대수 |

## 정리

- 램프가 다시 켜지면 재시작, 켜진 채면 재연결로 나눈다
- 단말의 Wi-Fi 어댑터 절전 설정과 드라이버를 먼저 확인한다
- 채널과 2.4GHz의 폭, SSID의 통일을 다시 본다
- IP 주소를 받고 있는지를 확인하고, DHCP의 중복과 리스를 조사한다
- 그래도 계속되면 펌웨어와 암호화 설정을 최신으로 한다

자택 Wi-Fi 전체의 설정은 [자택 Wi-Fi의 보안 설정](/sns-affiliate-loop/ko/2026/12/09/iteration-073-home-wifi-security/)도 참고하세요.

함께 읽을 거리: [밤에만 Wi-Fi가 느리게 느껴질 때 — 같은 조건으로 확인하는 순서](/sns-affiliate-loop/ko/2026/12/15/wifi-slow-at-night/)

## 출처

- Microsoft 지원 「Fix Wi-Fi connection issues in Windows」: [페이지](https://support.microsoft.com/en-us/windows/experience/connectivity-networking/fix-wi-fi-connection-issues-in-windows) (확인일: 2026-12-15)
- Apple 지원 「Recommended settings for Wi-Fi routers and access points」: [페이지](https://support.apple.com/en-us/102766) (확인일: 2026-12-15)
- 일본 총무성 「무선 LAN(Wi-Fi)의 안전한 이용(보안 확보)에 대하여」: [페이지](https://www.soumu.go.jp/main_sosiki/cybersecurity/wi-fi/) (확인일: 2026-12-15)
- IETF RFC 2131 「Dynamic Host Configuration Protocol」: [페이지](https://www.rfc-editor.org/rfc/rfc2131) (확인일: 2026-12-15)
