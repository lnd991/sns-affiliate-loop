---
layout: post
title: "메시 Wi-Fi 기기 설정 다시 보기 — 노드 배치부터 로밍까지 점검한다"
description: "메시 Wi-Fi 설정을 다시 볼 때, 현 상태의 기록, 노드의 배치와 연결 방식, SSID와 주파수 대역, 로밍, IP 주소, 업데이트와 보호 순으로 확인하는 절차를 정리합니다."
category: network
translation_key: mesh-device-settings-review
lang: ko
permalink: /ko/2026/12/15/mesh-device-settings-review/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-52226.svg
affiliate: true
affiliate_link: "https://px.a8.net/svt/ejp?a8mat=4BIO5B+B4OQWI+5YZG+5ZEMP"
affiliate_advertiser: "Comu"

---

메시 Wi-Fi는 여러 기기가 하나의 네트워크로 작동하는 방식입니다. 노드를 늘렸을 때, 이사나 가구 배치 변경으로 둔 곳이 바뀌었을 때, 펌웨어가 업데이트되었을 때, 설정은 어느새 「지금의 집」과 맞지 않게 됩니다. 점검의 목적은 전부 초기화하는 것이 아니라, 현 상태를 남긴 채 효과 없는 설정과 위험한 설정을 하나씩 고치는 것입니다.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="메시 Wi-Fi의 설정 점검은 기록, 배치와 연결, SSID와 대역, 로밍, 업데이트와 보호 순으로 진행한다">
<defs><marker id="arr-mesh-device-settings-review" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="8" y="45" width="144" height="60" rx="10" fill="#312e81"/>
<text x="80" y="82" text-anchor="middle" fill="#ffffff" font-size="14">1. 기록</text>
<path d="M152 75H168" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-mesh-device-settings-review)"/>
<rect x="168" y="45" width="144" height="60" rx="10" fill="#312e81"/>
<text x="240" y="82" text-anchor="middle" fill="#ffffff" font-size="14">2. 배치·연결</text>
<path d="M312 75H328" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-mesh-device-settings-review)"/>
<rect x="328" y="45" width="144" height="60" rx="10" fill="#312e81"/>
<text x="400" y="82" text-anchor="middle" fill="#ffffff" font-size="14">3. SSID·대역</text>
<path d="M472 75H488" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-mesh-device-settings-review)"/>
<rect x="488" y="45" width="144" height="60" rx="10" fill="#312e81"/>
<text x="560" y="82" text-anchor="middle" fill="#ffffff" font-size="14">4. 로밍</text>
<path d="M632 75H648" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-mesh-device-settings-review)"/>
<rect x="648" y="45" width="144" height="60" rx="10" fill="#312e81"/>
<text x="720" y="82" text-anchor="middle" fill="#ffffff" font-size="14">5. 업데이트·보호</text>
</svg>
<figcaption>변경은 한꺼번에 하지 말고 기록한 뒤 항목별로 진행하면, 문제가 생겼을 때 가려낼 수 있습니다.</figcaption>
</figure>

## 점검 순서를 정하고 현 상태를 기록한다

관리 화면에 들어가기 전에 어떤 노드가 부모 기기이고 어떤 것이 자식 기기인지, 각 노드가 유선인지 무선으로 연결되어 있는지, 펌웨어 버전이 맞춰져 있는지 적어냅니다. SSID, 비밀번호, DHCP 범위, 고정한 기기의 목록도 적어둡니다. 변경 전에 설정을 적어두면 가려낼 수 있습니다. 라우터 단독 설정의 정리는 [라우터 설정 다시 보기](/sns-affiliate-loop/ko/2026/12/15/router-settings-review/) 글, 도입 전 확인 항목은 [메시 Wi-Fi 도입 전 확인](/sns-affiliate-loop/ko/2026/12/11/mesh-wifi-checklist/) 글도 참고하세요.

## 노드 배치와 백홀을 확인한다

메시에서는 노드끼리 연결되어 전파를 중계합니다. 자식 기기를 부모 기기에서 너무 멀리 두면, 단말에 전파가 닿아 있어도 노드 사이를 잇는 회선(백홀)이 가늘어져 속도가 나오지 않습니다. 층당 1대를 기준으로, 바닥과 벽을 넘는 횟수를 줄이고 전자레인지나 금속 선반, 수조 옆을 피합니다. 집 안에 LAN 배선이 있다면 유선 백홀로 바꿔 노드 간 무선을 줄일 수 있습니다. 닿지 않는 방의 가려내기는 [Wi-Fi가 닿지 않는 곳이 생겼을 때의 대책](/sns-affiliate-loop/ko/2026/12/15/wifi-dead-zone/) 글에 정리했습니다.

## SSID와 주파수 대역의 설계를 정리한다

Wi-Fi Alliance는 Wi-Fi EasyMesh가 여러 액세스 포인트를 연동해 하나의 네트워크를 만들고, 상황 변화에 따라 단말을 더 나은 액세스 포인트로 유도한다고 설명합니다. 단말이 오래된 SSID에 남지 않도록 쓰지 않는 SSID는 지우고, 평소 쓰는 네트워크와 손님용은 나눕니다. 2.4GHz는 가전과 IoT 기기, 5GHz·6GHz는 일하는 PC와 웹 회의용처럼 역할을 정하면 연결 대상의 판단이 쉬워집니다. 밴드 스티어링의 작동은 단말에 따라 다르므로, 가려내는 중에는 일시적으로 대역별 SSID를 마련하는 방법도 있습니다.

## 로밍과 연결 대상을 확인한다

같은 집 안에서도 단말이 가까운 노드로 전환되지 않고 먼 노드에 연결된 채 있을 수 있습니다. 단말의 관리 화면에서 연결 대상 노드와 전파 강도를 보면서 방을 이동해 확인합니다. EasyMesh는 단말을 최적 연결로 유도하고 간섭을 피하는 기능을 갖춘 것으로 알려져 있지만, 대응은 기기와 단말의 조합에 좌우됩니다. 전환되지 않는 경우 노드의 위치, 펌웨어, 단말 쪽의 절전 설정 순으로 의심합니다.

## IP 주소와 DHCP를 정리한다

집 안의 IP 주소는 RFC 1918에서 정해진 프라이빗 주소(10.x, 172.16〜31.x, 192.168.x)를 쓰는 것이 일반적입니다. DHCP는 RFC 2131에서 자동·동적·수동 할당이 정의되어 있습니다. 메시로 이중 라우터가 되면 기기별로 별도의 DHCP 서버가 돌아 프린터나 NAS가 보이지 않는 원인이 됩니다. DHCP를 주는 기기를 1대로 좁히고, 프린터 등은 고정 할당이나 예약으로 관리합니다. 로컬 이름 해석에는 home.arpa가 예약되어 있으므로 기기명 설정도 이 흐름으로 정리할 수 있습니다(RFC 8375).

## 업데이트와 관리자 설정을 다진다

마지막으로 모든 노드의 펌웨어를 같은 계열로 업데이트하고, 관리 화면의 비밀번호를 기기별로 강한 것으로 바꿉니다. 암호화는 대응하는 가장 새로운 방식(WPA3, 어렵다면 WPA2)을 고르고, 쓰지 않는 기능(외부에서의 관리, WPS 상시 활성화, 오래된 호환 모드)은 필요해졌을 때만 켭니다. 변경 후에는 설정을 백업하고 목록에 날짜를 붙여 남깁니다.

## 정리

- 변경 전에 연결된 노드, 연결 방식, SSID, DHCP 범위를 기록한다
- 노드 간은 거리와 장애물을 줄이고, 가능하면 유선 백홀로 한다
- SSID와 대역의 역할을 정하고, 로밍은 연결 대상과 전파 강도로 확인한다
- DHCP를 주는 기기를 1대로 좁히고 고정 할당을 목록화한다
- 모든 노드를 업데이트하고 관리자 비밀번호와 암호화 방식을 맞춘다

## 출처

- Wi-Fi Alliance 「Alternative Topologies」(Wi-Fi EasyMesh 설명): [페이지](https://www.wi-fi.org/alternative-topologies) (확인일: 2026-12-15)
- IETF RFC 1918 「Address Allocation for Private Internets」: [문서](https://www.rfc-editor.org/rfc/rfc1918.html) (확인일: 2026-12-15)
- IETF RFC 2131 「Dynamic Host Configuration Protocol」: [문서](https://www.rfc-editor.org/rfc/rfc2131.html) (확인일: 2026-12-15)
- IETF RFC 8375 「Special-Use Domain 'home.arpa.'」: [문서](https://www.rfc-editor.org/rfc/rfc8375.html) (확인일: 2026-12-15)
