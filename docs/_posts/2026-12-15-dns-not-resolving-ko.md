---
layout: "post"
title: "이름 확인이 되지 않을 때의 가려내기 — DNS부터 순서대로 확인한다"
description: "이름 확인이 되지 않을 때, IP 주소로 연결되는지, DNS 캐시, DNS 서버의 설정, 라우터 쪽의 순으로 가려내는 절차를 정리합니다."
category: network
translation_key: dns-not-resolving
lang: ko
permalink: /ko/2026/12/15/dns-not-resolving/
date: "2026-12-15 00:00:00 +0900"
image: "/assets/img/post-52012.svg"
affiliate: true
affiliate_link: "https://px.a8.net/svt/ejp?a8mat=4BIO5B+B4OQWI+5YZG+5ZEMP"
affiliate_advertiser: "Comu"

---

「서버를 찾을 수 없습니다」라고 표시되는데, Wi-Fi 자체는 연결되어 있는 경우가 있습니다. 이때 의심할 것은, 이름 확인을 담당하는 DNS입니다. IP 주소로 연결할 수 있는지로 가려내면, 원인의 장소가 보입니다.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="이름 확인이 되지 않을 때는 IP 연결, 캐시, DNS 설정, 라우터의 순으로 확인한다">
<defs><marker id="arr52012" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. IP로 연결 확인</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr52012)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. 캐시</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr52012)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. DNS 설정</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr52012)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. 라우터 쪽</text>
</svg>
<figcaption>이름으로 열 수 없을 때, 숫자 그대로 열 수 있는지로, DNS의 문제인지를 알 수 있습니다.</figcaption>
</figure>

## IP 주소로 연결되는지 확인한다

먼저, 이름이 아니라 IP 주소의 숫자로 상대에게 닿는지를 봅니다. Windows에서는 명령 프롬프트로 `ping`을 써서, 기본 게이트웨이나 DNS 서버에 응답이 있는지 확인합니다. `ipconfig`로 현재의 IP 주소와 DNS 서버를 확인하는 것이 출발점입니다. 숫자로는 연결되는데 이름으로 열 수 없을 때는, 회선이나 Wi-Fi가 아니라, 이름 확인 쪽의 문제입니다.

## DNS 캐시를 지운다

오래된 해석 결과가 캐시에 남아 있으면, 상대의 주소가 바뀐 직후 등에 이름 확인이 실패할 수 있습니다. Windows에서는 `ipconfig /flushdns`로 DNS 클라이언트 캐시를 삭제할 수 있습니다. Microsoft Learn의 `ipconfig` 해설에도, 이 옵션이 기재되어 있습니다. 지운 다음에 다시 브라우저로 열어 봅니다.

## 이름으로 찾아 본다

`nslookup`을 쓰면, 지정한 이름에 대해 DNS 서버가 무엇을 돌려주는지 확인할 수 있습니다. Microsoft Learn의 `nslookup` 해설에서는, DNS 서버에 문의하는 방법이 설명되어 있습니다. 이름이 찾아지지 않는다든가, 시간 초과가 된다든가 하는 결과가 돌아오면, DNS 서버 쪽의 설정이나 응답의 문제를 의심합니다. Google Public DNS의 문제 해결에서도, DNS에 문의가 닿았는지를 확인하는 절차가 안내되어 있습니다.

## DNS 서버의 설정과 라우터 쪽을 본다

IP 주소의 취득이 자동 설정일 때, DNS 서버도 라우터에서 건네지는 것이 보통입니다. PC 쪽에 수동의 DNS 설정을 넣어 두었다면, 일시적으로 자동 설정으로 되돌려 시도합니다. 어느 기기에서도 이름 확인이 되지 않을 때는, 라우터 쪽의 DNS 설정이나, 라우터의 재시작으로 해소되는 경우가 있습니다. 설정을 변경한 직후부터 불조정이 되었다면, 그 변경을 되돌리는 것을 우선합니다.

## 증상으로 가려내기

| 증상 | 의심할 장소 | 확인할 것 |
| --- | --- | --- |
| 이름만 열 수 없다 | DNS 캐시·설정 | `ipconfig /flushdns`, 자동 설정으로 되돌린다 |
| IP로도 닿지 않는다 | 회선·Wi-Fi | `ping`으로 게이트웨이에 대한 응답 |
| 특정 사이트만 열 수 없다 | 상대 쪽의 이름 확인 | `nslookup`으로 찾아지는지 확인 |
| 전 기기에서 열 수 없다 | 라우터 쪽 | DNS 설정과 재시작 |

## 정리

- 이름으로 열 수 없을 때는, 먼저 IP 주소로 닿는지를 확인한다
- `ipconfig`로 현재의 설정을 보고, 캐시는 `/flushdns`로 지운다
- `nslookup`으로 DNS 서버의 응답을 확인한다
- 전 기기에서 일어나는 경우는, 라우터 쪽의 설정과 재시작을 확인한다

회선 자체의 확인은 [집 인터넷 회선 고르기](/sns-affiliate-loop/ko/2026/12/09/iteration-068-home-internet-line/) 글, 집 전체의 네트워크 환경은 [재택근무의 홈 오피스 네트워크](/sns-affiliate-loop/ko/2026/12/09/iteration-139-home-office-network/) 글도 참고하세요.

함께 읽을거리: [VPN에 연결할 수 없을 때의 확인 — 회선·로그인 정보·앱 설정·사내 연락의 순으로 가려내기](/sns-affiliate-loop/2026/12/15/vpn-connection-fails/), [LAN 케이블의 램프가 켜지지 않을 때의 확인 — 꽂기·포트·케이블·설정의 순으로 보기](/sns-affiliate-loop/2026/12/15/lan-cable-link-light/), [원격 데스크톱의 지연의 가려내기 — 회선·상대 PC·표시 부하·시간대의 순으로 보기](/sns-affiliate-loop/2026/12/15/remote-desktop-lag/), [IPv6로 연결되지 않을 때 — 회선·라우터·단말을 가려내기](/sns-affiliate-loop/2026/12/15/ipv6-connection-trouble/), [5GHz의 SSID가 보이지 않을 때 — 단말과 라우터의 양쪽을 확인하기](/sns-affiliate-loop/ko/2026/12/15/wifi-5ghz-invisible/)

## 출처

- Microsoft Learn 「ipconfig」: [페이지](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/ipconfig) (확인일: 2026-12-15)
- Microsoft Learn 「nslookup」: [페이지](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/nslookup) (확인일: 2026-12-15)
- Google for Developers 「Troubleshooting | Public DNS」: [페이지](https://developers.google.com/speed/public-dns/docs/troubleshooting) (확인일: 2026-12-15)
