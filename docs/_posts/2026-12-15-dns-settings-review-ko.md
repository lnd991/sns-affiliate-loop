---
layout: "post"
title: "DNS 설정을 다시 보기 — 집의 이름 확인을 점검하는 항목과 되돌리는 방법"
description: "DNS 설정을 다시 볼 때, 현재값의 기록, PC·라우터·단말의 어디에서 지정되어 있는지의 확인, 우선해서 볼 항목, 변경 후의 테스트와 되돌리는 방법을 정리합니다."
category: network
translation_key: dns-settings-review
lang: ko
permalink: /ko/2026/12/15/dns-settings-review/
date: "2026-12-15 00:00:00 +0900"
image: "/assets/img/post-52085.svg"
affiliate: true
affiliate_link: "https://px.a8.net/svt/ejp?a8mat=4BIO5B+B4OQWI+5YZG+5ZEMP"
affiliate_advertiser: "Comu"

---

회선의 갈아타기, 라우터의 교체, 업무용 단말의 추가. 이런 기회의 전후로, DNS의 설정만 오래된 채 남아 있을 수 있습니다. 다시 보기의 목적은 「빨라지는 설정」을 넣는 것이 아니라, 지금 어디에서 무엇이 지정되어 있는지를 파악하고, 설명할 수 없는 덮어쓰기를 줄이는 것입니다. 변경하기 전에, 되돌릴 수 있는 상태를 만들어 두는 것이 전제가 됩니다.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="DNS 설정 다시 보기는 기록, 현상 확인, 우선 항목, 하나씩 변경, 확인과 기록의 순으로 진행한다">
<defs><marker id="arr-dns-settings-review" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="8" y="45" width="136" height="60" rx="10" fill="#312e81"/>
<text x="76" y="82" text-anchor="middle" fill="#ffffff" font-size="15">1. 기록</text>
<path d="M144 75H168" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-dns-settings-review)"/>
<rect x="168" y="45" width="136" height="60" rx="10" fill="#312e81"/>
<text x="236" y="82" text-anchor="middle" fill="#ffffff" font-size="15">2. 현상 확인</text>
<path d="M304 75H328" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-dns-settings-review)"/>
<rect x="328" y="45" width="136" height="60" rx="10" fill="#312e81"/>
<text x="396" y="82" text-anchor="middle" fill="#ffffff" font-size="15">3. 우선 항목</text>
<path d="M464 75H488" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-dns-settings-review)"/>
<rect x="488" y="45" width="136" height="60" rx="10" fill="#312e81"/>
<text x="556" y="82" text-anchor="middle" fill="#ffffff" font-size="15">4. 하나씩 변경</text>
<path d="M624 75H648" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-dns-settings-review)"/>
<rect x="648" y="45" width="136" height="60" rx="10" fill="#312e81"/>
<text x="716" y="82" text-anchor="middle" fill="#ffffff" font-size="15">5. 확인과 기록</text>
</svg>
<figcaption>변경하기 전에 기록하고, 우선도가 높은 항목부터 하나씩 진행하고, 끝나면 기록을 갱신합니다.</figcaption>
</figure>

## 다시 보기 전에 현재의 설정을 적어 둔다

Windows라면 명령 프롬프트로 `ipconfig /all`을 실행하면, 각 어댑터의 DNS 서버의 주소까지 포함한 설정을 한눈에 볼 수 있습니다. Microsoft Learn의 해설에도, ipconfig는 TCP/IP의 설정값의 표시나 DNS 설정의 갱신에 쓰는 명령이라고 기재되어 있습니다. 라우터의 관리 화면, 스마트폰의 Wi-Fi 설정도 열어, 같은 식으로 현재값을 적습니다. Google Public DNS의 절차에서도, 변경 전에 현재의 서버 주소를 적어 두는 것이 권장되어 있습니다. 날짜·이유·원래 값의 3점을 메모에 남겨 두면, 불조정이 되었을 때 되돌리는 판단이 빨라집니다.

## 설정은 「PC·라우터·단말」로 나뉜다

DNS의 지정은 한 곳만이 아닙니다. 라우터가 DHCP로 전 단말에 나눠주는 값, PC에 수동으로 넣은 값, 스마트폰의 「프라이빗 DNS」나 브라우저의 DoH(HTTPS 경유의 DNS) 등, 여러 층이 있습니다. Cloudflare의 1.1.1.1의 안내에서도, 기본적으로는 ISP의 DNS 서버가 쓰이며, 단말이나 라우터마다 변경처를 고를 수 있다고 설명되어 있습니다. PC에 수동 설정이 남아 있으면, 라우터 쪽의 값보다 우선되는 경우가 있습니다. 먼저 층별로 「자동인가 수동인가」를 정리하고, 같은 DNS 주소를 프라이머리와 세컨더리의 양쪽에 넣지 않았는지도 확인합니다. Google도, 신뢰성을 위해 적어도 2개의 주소를 설정하고, 같은 값은 지정하지 않도록 안내하고 있습니다.

## 우선해서 볼 항목

전부를 한꺼번에 바꾸지 않고, 다음의 순서로 확인합니다.

- 이유 없는 수동 설정이 남아 있지 않은지(기본은 자동 취득으로 되돌려 경과를 본다)
- 이전 프로바이더나 오래된 라우터의 주소가, IPv4·IPv6의 어느 쪽에 남아 있지 않은지
- 세컨더리가 미설정이거나, 프라이머리와 같은 값이 되어 있지 않은지
- VPN, 브라우저, 단말의 설정이 DNS를 덮어쓰지 않는지
- 가족의 단말도 포함하여, 같은 증상이 나오는지

라우터 쪽의 점검 항목은 [라우터의 설정을 다시 보는 글](/sns-affiliate-loop/ko/2026/12/15/router-settings-review/), Wi-Fi 쪽의 설정은 [Wi-Fi의 설정을 다시 보는 글](/sns-affiliate-loop/2026/12/15/wifi-settings-review/)에서 다룹니다.

## 증상에서 볼 장소를 정한다

DNS는, 문의를 대행하는 리졸버와, 도메인의 정보를 가진 권위 서버로 역할이 나뉩니다(RFC 1034). 어느 사이트만 이상할 때와, 전체의 이름이 찾아지지 않을 때에는, 의심할 장소가 다릅니다.

| 증상 | 먼저 볼 장소 | 확인할 것 |
| --- | --- | --- |
| 모든 단말에서 이름이 찾아지지 않는다 | 라우터 | 상류의 DNS, 재시작 |
| 특정 PC만 | PC의 설정 | 수동 DNS, VPN, hosts |
| 특정 사이트만 열 수 없다 | 단말·브라우저 | 캐시, DoH, 프라이빗 DNS |
| 설정을 바꾼 직후부터 불조정 | 직전의 변경 | 원래 값으로 되돌린다 |
| 외출처에서만 열 수 없다 | 단말 | 네트워크별의 개별 설정 |

## 변경은 하나씩, 확인과 기록까지

변경했다면, `ipconfig /flushdns`로 DNS의 캐시를 지우고, 브라우저로 다시 엽니다. Microsoft Learn도, DNS의 문제 시에 캐시를 삭제하는 용도를 설명하고 있습니다. Google의 절차에서는, 이름으로 열리는지, IP 주소로 열리는지를 시도하는 방법이 안내되어 있습니다. IP로는 열리는데 이름으로 열리지 않을 때는, DNS의 설정을 의심합니다. 반대로 어느 쪽도 열리지 않는다면, 회선이나 Wi-Fi 쪽을 먼저 확인합니다. 이름 확인의 가려내기는 [이름 확인이 되지 않을 때의 글](/sns-affiliate-loop/ko/2026/12/15/dns-not-resolving/)에 정리되어 있습니다. 한동안 써서 문제가 있으면 원래대로 되돌리고, 마지막에 변경일·값·이유를 다시 기록합니다.

## 정리

- 다시 보기는 변경이 아니라, PC·라우터·단말의 현재값을 기록하는 데서 시작한다
- 수동 설정은 이유가 없으면 자동 취득으로 되돌리고, IPv4와 IPv6의 양쪽을 본다
- 프라이머리와 세컨더리는 다른 주소로 하고, 덮어쓰는 곳을 층별로 확인한다
- 변경은 하나씩 행하고, 캐시 삭제와 이름·IP의 양쪽에서의 확인을 세트로 한다
- 문제가 있으면 원래 값으로 되돌리고, 변경일·값·이유를 갱신한다

## 출처

- Google for Developers 「Get Started | Public DNS」: [페이지](https://developers.google.com/speed/public-dns/docs/using) (확인일: 2026-12-15)
- Cloudflare Docs 「Set up | 1.1.1.1」: [페이지](https://developers.cloudflare.com/1.1.1.1/setup/) (확인일: 2026-12-15)
- Microsoft Learn 「ipconfig」: [페이지](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/ipconfig) (확인일: 2026-12-15)
- RFC 1034 「Domain Names - Concepts and Facilities」: [페이지](https://www.rfc-editor.org/rfc/rfc1034.html) (확인일: 2026-12-15)
