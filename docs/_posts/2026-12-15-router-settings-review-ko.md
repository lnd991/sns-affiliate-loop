---
layout: "post"
title: "라우터의 설정 다시 보기 — 정기 점검으로 남길 설정·지울 설정을 정리하기"
description: "라우터의 설정을 정기적으로 다시 볼 때 현재 상태의 기록, 우선 확인할 항목, Wi-Fi와 네트워크 전체의 설정, 쓰지 않게 된 기능의 정리, 바꾸면 안 되는 곳을 순서대로 정리합니다."
category: network
translation_key: router-settings-review
lang: ko
permalink: /ko/2026/12/15/router-settings-review/
date: "2026-12-15 00:00:00 +0900"
image: "/assets/img/post-52081.svg"
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=Wi-Fi%E3%83%AB%E3%83%BC%E3%82%BF%E3%83%BC&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

라우터는 설치할 때의 설정 그대로 몇 년이나 쓰이는 경우가 있습니다. 이사, 회선 갈아타기, 단말 교체, 손님용 Wi-Fi 추가 등이 겹치면 관리 화면에는 "지금도 필요한 설정"과 "옛날의 흔적"이 섞입니다. 재검토는 설정을 전부 바꾸는 것이 아니라, 현재 상태를 기록하고 우선순위가 높은 항목부터 하나씩 확인하는 것입니다. 관리 화면의 기본은 [라우터의 관리 화면에서 초기 설정을 확인하는 체크리스트](/sns-affiliate-loop/2026/12/12/router-admin-settings-checklist/), 변경 전의 저장은 [라우터 설정 백업 전 체크리스트](/sns-affiliate-loop/2026/12/12/router-backup-config-checklist/), 점검의 관점은 [자택 Wi-Fi의 보안 점검을 시작하기 전의 확인 체크리스트](/sns-affiliate-loop/2026/12/12/wifi-security-audit-checklist/) 글도 참고하세요.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="라우터의 설정 재검토는 기록, 우선 항목, Wi-Fi, 전체 설정, 기록 갱신의 순서로 진행한다">
<defs><marker id="arr-router-settings-review" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="8" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="78" y="82" text-anchor="middle" fill="#ffffff" font-size="15">1. 기록</text>
<path d="M153 75H183" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-router-settings-review)"/>
<rect x="188" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="258" y="82" text-anchor="middle" fill="#ffffff" font-size="15">2. 우선 항목</text>
<path d="M333 75H363" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-router-settings-review)"/>
<rect x="368" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="438" y="82" text-anchor="middle" fill="#ffffff" font-size="15">3. Wi-Fi</text>
<path d="M513 75H543" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-router-settings-review)"/>
<rect x="548" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="618" y="82" text-anchor="middle" fill="#ffffff" font-size="15">4. 전체 설정</text>
<path d="M693 75H723" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-router-settings-review)"/>
<rect x="728" y="45" width="64" height="60" rx="10" fill="#312e81"/>
<text x="760" y="82" text-anchor="middle" fill="#ffffff" font-size="15">5. 기록</text>
</svg>
<figcaption>바꾸기 전에 기록하고, 우선순위가 높은 항목부터 진행하고, 끝나면 기록을 갱신합니다.</figcaption>
</figure>

## 재검토 전에 "지금의 설정"을 남긴다

먼저 관리 화면에 로그인하여 SSID, 암호화 방식, DHCP, 포트 개방, 원격 관리 등 주요 화면을 스크린샷이나 설정 내보내기로 남깁니다. Apple의 지원 페이지도 설정을 바꾸기 전에 백업을 하라고 권장합니다. "바꾼 날짜·이유·원래 값"을 메모해 두면 연결이 안 될 때 되돌리는 판단이 빨라집니다. 작업은 설정 변경 중에 연결이 끊기기 어려운 유선 LAN의 PC에서 하는 것이 안전합니다.

## 우선순위가 높은 항목부터 본다

일본 총무성의 가정용 Wi-Fi 안내는 암호화를 "WPA2 또는 WPA3"로 할 것, 제3자가 추측하기 어려운 비밀번호로 할 것, 지원 기간 내의 라우터를 쓸 것, 펌웨어를 최신으로 할 것, 라우터의 설정을 정기적으로 확인할 것을 듭니다. 이 5가지는 재검토할 때마다 처음에 확인합니다.

특히 지원 기간은 놓치기 쉬운 항목입니다. 제조사의 지원 페이지에서 모델명과 종료 예정을 확인하고, 종료되었다면 설정의 재검토보다 교체를 먼저 검토합니다. 펌웨어는 자동 갱신이 있으면 유효화하고, 수동인 경우에는 갱신 후 재시작이 필요한지 설명서로 확인합니다.

## Wi-Fi의 설정을 하나씩 확인한다

SSID는 초기값이나 "linksys", "buffalo" 같은 일반적인 이름을 피하고 자신만의 이름으로 합니다. Apple은 대응하는 모든 대역에서 같은 이름으로 할 것을 권장합니다. 네트워크 이름을 숨겨도 주변에서 발견되지 않게 되는 것도 안전해지는 것도 아니므로, 무효인 채로 둡니다. MAC 주소에 의한 연결 제한도 MAC 주소는 위장할 수 있으므로 암호화의 대체가 되지 않습니다.

암호화는 WPA3 Personal을 첫 후보로 하고, 오래된 단말이 있으면 WPA2/WPA3 전환 모드를 고릅니다. WEP나 TKIP를 포함한 설정이 남아 있지 않은지도 확인합니다. 2.4GHz 대역의 채널 폭은 20MHz, 채널은 자동을 기본으로 하면 간섭을 받기 어려워집니다.

## 네트워크 전체의 설정과 남은 기능을 정리한다

| 설정 항목 | 재검토의 관점 | 판단의 예 |
| --- | --- | --- |
| DHCP 서버 | 모뎀과 라우터 양쪽이 할당하고 있지 않은가 | 1대만 유효화한다 |
| NAT | 이중 NAT가 되어 있지 않은가 | 라우터 1대만 유효화한다 |
| DNS | 기본 그대로인지, 스스로 지정한 것인지 | 이유가 없으면 기본. 바꾼다면 값을 기록한다 |
| 원격 관리 | 외출처에서 조작할 계획이 있는가 | 쓰지 않으면 무효화한다 |
| UPnP·포트 개방 | 무엇을 위해 열었는지 설명할 수 있는가 | 쓰지 않는 것은 닫는다 |
| 손님용 SSID | 지금도 손님용으로 쓰는가 | 쓰지 않으면 중지한다 |

옛날 게임기나 오래된 앱을 위해 연 포트는 그 기기를 손에 떼넘긴 뒤에도 남기 쉽습니다. 무엇을 위한 설정인지 설명할 수 없는 것부터 닫아 갑니다. 한편, 광전화나 프로바이더 쪽의 지정 등, 만지면 전화나 회선을 쓸 수 없게 되는 항목도 있습니다. 설명서에 "변경하지 마세요"라고 적힌 설정은 남깁니다.

## 재검토의 빈도와 변경 후의 확인

재검토의 기준은 반년에 한 번, 그리고 이사·회선 변경·라우터 교체 직후, 가족의 단말이 늘었을 때입니다. 변경은 한 번에 하나만 하고, 그때마다 PC와 스마트폰으로 연결, 웹 회의, 동영상 재생을 확인합니다. 연결되지 않을 때는 Microsoft의 안내에 있는 것처럼 모뎀과 라우터를 순서대로 재시작합니다. 유선 연결로 분리한 뒤, 직전 설정으로 되돌립니다.

## 정리

- 재검토는 변경이 아니라 화면의 기록과 설정의 백업부터 시작한다
- 암호화·비밀번호·지원 기간·펌웨어·정기 확인의 5가지를 우선한다
- SSID·암호화·채널 폭 등 Wi-Fi의 항목을 하나씩 확인한다
- 포트 개방이나 UPnP 등 설명할 수 없는 설정을 정리하고, 만지지 않을 항목은 남긴다
- 변경은 한 번에 하나, 연결 확인과 기록의 갱신까지 한다

함께 읽을 거리: [DNS의 설정 다시 보기 — 자택의 이름 해석을 점검하는 항목과 되돌리는 방법](/sns-affiliate-loop/ko/2026/12/15/dns-settings-review/), [VPN의 설정 다시 보기 — 연결처·인증·통신 범위·이름 해석을 순서대로 점검하기](/sns-affiliate-loop/2026/12/15/vpn-settings-review/)

## 출처

- 일본 총무성 「무선 LAN(Wi-Fi)의 안전한 이용(보안 확보)에 대하여」: [페이지](https://www.soumu.go.jp/main_sosiki/cybersecurity/wi-fi/) (확인일: 2026-12-15)
- Apple 지원 「Recommended settings for Wi-Fi routers and access points」: [페이지](https://support.apple.com/en-us/102766) (확인일: 2026-12-15)
- Microsoft 지원 「Fix Wi-Fi connection issues in Windows」: [페이지](https://support.microsoft.com/en-us/windows/experience/connectivity-networking/fix-wi-fi-connection-issues-in-windows) (확인일: 2026-12-15)
