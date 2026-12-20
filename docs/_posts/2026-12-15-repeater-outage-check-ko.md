---
layout: "post"
title: "중계기의 장애인지 확인하기 — 본체·중계기·회선을 순서대로 분리하기"
description: "Wi-Fi 중계기가 불일 때 연결 대상의 확인, 설치 장소, 중계기 설정, 본체나 회선 쪽의 장애를 순서대로 분리하는 절차를 정리합니다."
category: network
translation_key: repeater-outage-check
lang: ko
permalink: /ko/2026/12/15/repeater-outage-check/
date: "2026-12-15 00:00:00 +0900"
image: "/assets/img/post-52223.svg"
affiliate: true
affiliate_link: "https://hb.afl.rakuten.co.jp/hgc/1bcc2248.95c1ec71.1bcc2249.aa9cdb5b/?pc=https%3A%2F%2Fsearch.rakuten.co.jp%2Fsearch%2Fmall%2FWi-Fi%E4%B8%AD%E7%B6%99%E6%A9%9F%2F"
affiliate_advertiser: "라쿠텐 시장"
---

집 안의 Wi-Fi를 늘리기 위해 둔 중계기가 불일 때 본체도 회선도 의심하고 싶어집니다. 하지만 중계기는 "본체와 단말 사이"에 끼어 있는 1홉일 뿐입니다. 분리는 중계기에 연결되어 있는지, 본체에서 전파를 받고 있는지, 회선 쪽인지의 순서로 진행하면 지름길입니다.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="중계기의 장애를 확인할 때는 연결 대상의 확인, 증상의 기록, 설치 장소, 설정과 본체, 회선과 상담의 순서로 진행한다">
<defs><marker id="arr-repeater-outage-check" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="8" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="73" y="82" text-anchor="middle" fill="#ffffff" font-size="14">1. 연결 대상을 확인</text>
<path d="M143 75H167" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-repeater-outage-check)"/>
<rect x="170" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="235" y="82" text-anchor="middle" fill="#ffffff" font-size="14">2. 증상을 기록</text>
<path d="M305 75H329" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-repeater-outage-check)"/>
<rect x="332" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="397" y="82" text-anchor="middle" fill="#ffffff" font-size="14">3. 설치 장소</text>
<path d="M467 75H491" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-repeater-outage-check)"/>
<rect x="494" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="559" y="82" text-anchor="middle" fill="#ffffff" font-size="14">4. 설정·본체</text>
<path d="M629 75H653" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-repeater-outage-check)"/>
<rect x="656" y="45" width="130" height="60" rx="10" fill="#312e81"/>
<text x="721" y="82" text-anchor="middle" fill="#ffffff" font-size="14">5. 회선·상담</text>
</svg>
<figcaption>중계기는 사이에 들어가는 기기이므로 단말 쪽과 본체 쪽 양쪽을 순서대로 확인합니다.</figcaption>
</figure>

## 먼저 "중계기에 연결되어 있는지"를 확인한다

단말이 표시하고 있는 SSID를 확인합니다. 본체와 중계기가 같은 SSID라면 어느 쪽에 연결되어 있는지 구별할 수 없습니다. TP-Link의 설정 절차에서도 본체와 중계기를 확실하게 구별하기 위해 중계기 쪽의 SSID를 바꾸는 것이 권장되고 있습니다. SSID를 나눠 두면 "중계기에는 연결되지만 통신할 수 없다", "중계기의 SSID 자체가 보이지 않는다"를 나눠 생각할 수 있습니다.

## 증상을 기록하고, 의심할 장소를 나눈다

"언제부터, 어느 단말에서, 무엇이 안 되는지"를 한 문장으로 메모합니다. 같은 "연결되지 않는다"라도 의심하는 장소는 증상에 따라 달라집니다.

| 증상 | 먼저 의심할 장소 | 확인 방법 |
| --- | --- | --- |
| 중계기의 SSID가 나오지 않는다 | 중계기의 전원·고장 | 전원, 램프, 관리 화면 |
| 중계기에는 연결되지만 느리거나 끊긴다 | 설치 장소·전파 받기 | 본체와의 거리, 장애물, 대역폭 |
| 중계기 경유로만 통신할 수 없다 | 중계기의 설정·본체와의 궁합 | 관리 화면, 본체의 DHCP나 MAC 필터 |
| 본체에 직접 연결해도 안 된다 | 본체·회선 | 유선으로 시험, 장애 정보 확인 |
| 특정 단말만 안 된다 | 단말 쪽 | 다른 단말로 같은지 비교 |

## 설치 장소와 전파 받기를 확인한다

중계기는 본체의 전파를 받아 다시 보냅니다. 본체에서 너무 멀면 받는 전파가 약해 중계해도 품질이 오르지 않습니다. 본체와 전파가 닿지 않는 장소의 중간쯤에 두고, 장애물이나 전자레인지 등의 간섭원에서 떨어뜨립니다. 위치를 바꿨다면 같은 장소·같은 단말로 같은 확인을 해 결과를 비교하고, 한 번에 여러 조건을 바꾸지 않도록 합니다.

## 중계기의 관리 화면과 설정을 본다

중계기의 관리 화면에서 본체로의 연결 상태, SSID, 보안 방식, 펌웨어 버전을 확인합니다. 초기 설정은 중계기의 SSID에 연결한 뒤 관리 화면을 열고, 본체의 SSID를 스캔하여 비밀번호를 입력하는 흐름이 일반적입니다(TP-Link 절차). 본체 쪽에서 MAC 주소 필터링이 유효, DHCP 서버가 무효, 스텔스 SSID가 유효하면 중계기가 본체에 연결되지 않을 수 있다고 동사는 주의를 들고 있습니다. 설정을 바꿨다면 하나씩 시험합니다.

## 본체·회선 쪽의 가능성을 지운다

중계기 근처에서 본체의 SSID에 직접 연결해 같은 사이트를 열 수 있는지 시험합니다. 본체 직결에서는 쓸 수 있고 중계기 경유만 안 되면 중계기 쪽, 어느 쪽도 안 되면 본체나 회선 쪽입니다. 유선 LAN에서도 같은 증상이면 중계기보다 바깥쪽이 유력합니다. 회선 사업자(NTT 동일본 등)의 장애 정보를 같은 시간대에 확인합니다. 단말이 "연결됨"이어도 DHCP로 주소를 받지 못해 통신할 수 없는 경우가 있으며, 리스가 끝나기 전까지는 오래된 주소를 계속 쓸 수 있습니다(RFC 2131).

## 정리

- 처음에 SSID로 "중계기에 연결되어 있는지"를 확인하고, 본체와 중계기의 SSID는 나눠 둔다
- 증상을 기록하고, 설치 장소를 바꿨다면 같은 조건으로 비교해 하나씩 시험한다
- 본체 직결·유선·장애 정보의 순서로 바깥쪽의 가능성을 지워 간다
- 고쳐지지 않으면 모델명, 펌웨어 버전, 발생 시각, 시험한 절차를 첨부해 상담한다

함께 읽을 거리: 중계기의 두는 장소 정하기 — 본체와의 거리·높이·장애물을 순서대로 확인

## 출처

- TP-Link 「중계기의 초기 설정에 관하여(웹 브라우저)」: [페이지](https://www.tp-link.com/jp/support/faq/1577/) (확인일: 2026-12-15)
- TP-Link 「무선 LAN 중계기의 초기 설정 절차에 대하여」: [페이지](https://www.tp-link.com/jp/support/faq/1699/) (확인일: 2026-12-15)
- NTT 동일본 「고장·장애·재해에 대하여」: [페이지](https://www.ntt-east.co.jp/info/trouble.html) (확인일: 2026-12-15)
- RFC 2131 「Dynamic Host Configuration Protocol」: [페이지](https://www.rfc-editor.org/rfc/rfc2131) (확인일: 2026-12-15)
