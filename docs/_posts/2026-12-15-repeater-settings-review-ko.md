---
layout: "post"
title: "중계기의 설정 다시 보기 — 연결 상태·SSID·병용의 주의를 순서대로 확인"
description: "중계기의 설정을 다시 볼 때 현재 상태의 기록, 본체와의 연결 상태, SSID와 암호화, 메시와의 병용, 펌웨어의 순서로 확인하는 절차를 정리합니다."
category: network
translation_key: repeater-settings-review
lang: ko
permalink: /ko/2026/12/15/repeater-settings-review/
date: "2026-12-15 00:00:00 +0900"
image: "/assets/img/post-52225.svg"
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=repeater%20settings%20review&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

중계기(리피터)는 설치할 때의 설정 그대로 오래 쓰이기 쉽습니다. 본체 교체, 이사, 보안 설정 변경, 연결 단말 증가가 있으면 중계기만 옛 설정을 끌고 가는 경우가 있습니다. 여기서는 중계기의 설정을 다시 볼 때 확인하는 순서를 정리합니다. 화면의 항목명이나 표시되는 정보는 기종에 따라 다르므로 각사의 매뉴얼을 곁에 두고 진행하세요.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="중계기의 설정 재검토는 기록, 연결 상태, SSID와 암호화, 병용과 갱신의 순서로 확인한다">
<defs><marker id="arr-repeater-settings-review" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. 기록</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-repeater-settings-review)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. 연결 상태</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-repeater-settings-review)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. SSID·암호화</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-repeater-settings-review)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. 병용·갱신</text>
</svg>
<figcaption>설정을 바꾸기 전에 현재 상태를 기록하고, 두는 장소와 연결의 확인을 먼저 마칩니다.</figcaption>
</figure>

## 다시 보기 전에 지금의 설정을 적어 둔다

관리 화면에 로그인하고 중계기의 SSID, 본체의 SSID, 연결 모드(중계·브리지 등), 암호화 방식, 비밀번호, 펌웨어 버전을 메모합니다. 항목명은 기종마다 다르므로 화면의 스크린샷이나 설정 파일의 저장이 가능하다면 남겨 둡니다. 변경 후 원래로 되돌리기 위해서뿐 아니라 어느 설정이 지금도 필요한지 판단하는 데도 도움이 됩니다. 라우터 본체의 점검은 [라우터의 설정을 다시 보는](/sns-affiliate-loop/ko/2026/12/15/router-settings-review/) 글과 같은 순서로 하면 이중으로 확인하지 않아도 됩니다.

## 본체와의 연결 상태를 확인한다

중계기는 본체와 단말의 중간 지점에 두는 것이 기본입니다. 본체 가까이에 두면 중계하는 의미가 옅어지고, 전파가 약한 장소에 두면 중계기 자체의 연결이 불안정해집니다. 관리 화면에는 본체와의 전파 강도나 링크 속도가 표시되는 경우가 많고, 수치가 낮으면 두는 장소를 바꿔 비교합니다. 어느 방에 전파가 닿지 않는지의 분리는 [Wi-Fi가 닿지 않는 장소가 생겼을 때의 대책](/sns-affiliate-loop/ko/2026/12/15/wifi-dead-zone/) 글에서 다룹니다.

## SSID와 암호화 설정을 맞춘다

중계기에는 본체와 같은 SSID를 이어받는 설정과, 중계기 고유의 SSID를 내보내는 설정이 있습니다. 단말이 자동으로 전환되지 않는다, 연결 대상이 들쭉날쭉하다 같은 증상은 SSID 내보내는 방법이 원인인 경우가 있습니다. 암호화는 WPA2 또는 WPA3를 고르고, 비밀번호는 추측되기 어려운 것으로 합니다. 일본 총무성의 가정용 가이드라인도 암호화 방식, 비밀번호, 펌웨어 갱신, 설정의 정기 확인을 포인트로 듭니다.

## 메시 기능과의 병용은 제조사의 제한 사항을 본다

메시 Wi-Fi와 중계기를 섞어 쓰면 연결 상태가 불안정해질 수 있습니다. NEC의 Aterm 중계 기능의 연결 확인 정보에서는 메시 네트워크와, 메시 기능을 쓰지 않는 중계기의 병용은 동작을 보증하지 않는다고 명시되어 있습니다. 본체와 중계기의 조합은 모델 단위로 대응이 달라지므로 각사의 연결 확인 정보를 확인하세요. 메시화를 검토하고 있다면 [메시 Wi-Fi 도입 전 확인](/sns-affiliate-loop/ko/2026/12/11/mesh-wifi-checklist/) 글도 참고가 됩니다.

## 펌웨어와 제한 사항을 확인한다

갱신하면 설정이 초기화된다, 일부 기능이 달라진다 같은 주의는 제조사의 안내에 적혀 있습니다. 갱신 전에 설정을 적어 두고, 갱신 후에 다시 연결하는 전제로 작업합니다. Aterm의 안내에서는 중계 기능을 쓸 때는 반드시 최신 버전의 펌웨어로 쓸 것, 주기(제한 사항)를 읽을 것이 요구되고 있습니다. 지원 기간이 끝난 기기는 교체도 선택지가 됩니다.

## 변경 후에 확인하는 항목

| 확인 항목 | 볼 장소 | 판단의 기준 |
| --- | --- | --- |
| 본체와의 전파 강도 | 중계기의 관리 화면 | 약한 장소에 두고 있지 않은가 |
| 단말의 연결 대상 | 단말의 Wi-Fi 설정 | 의도한 SSID에 연결되어 있는가 |
| 암호화 방식 | 중계기의 설정 화면 | WPA2 또는 WPA3인가 |
| 펌웨어 | 관리 화면 | 최신 버전인가 |
| 연결 대수 | 중계기의 관리 화면 | 예상 밖의 단말이 붙어 있지 않은가 |

## 정리

- 변경 전에 SSID, 연결 모드, 암호화, 펌웨어를 기록한다
- 본체와의 전파 강도를 보고, 두는 장소를 먼저 조정한다
- 메시와의 병용은 제조사의 연결 확인 정보와 제한 사항으로 모델별로 확인한다

함께 읽을 거리: [메시 Wi-Fi 기기의 설정 다시 보기 — 노드 배치부터 로밍까지 점검하기](/sns-affiliate-loop/ko/2026/12/15/mesh-device-settings-review/)

## 출처

- 일본 총무성 「무선 LAN(Wi-Fi)의 안전한 이용(보안 확보)에 대하여」: [페이지](https://www.soumu.go.jp/main_sosiki/cybersecurity/wi-fi/) (확인일: 2026-12-15)
- NEC 플랫폼즈 「Aterm 시리즈 Wi-Fi(무선 LAN) 중계 기능 연결 확인 정보」: [페이지](https://www.aterm.jp/support/connect/relay/index.html) (확인일: 2026-12-15)
- 버팔로 「고객 지원」: [페이지](https://www.buffalo.jp/support/) (확인일: 2026-12-15)
