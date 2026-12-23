---
layout: post
title: "모니터 설정을 초기화하기 전에 확인할 것"
description: "초기화로 사라지는 설정을 기록하고, 증상을 가려낸 뒤 리셋하기 위한 절차를, 모니터 측과 OS 측의 차이도 포함해 정리합니다."
category: device
translation_key: monitor-before-reset
lang: ko
permalink: /ko/2026/12/15/monitor-before-reset/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-56014.svg
affiliate: true
affiliate_link: "https://px.a8.net/svt/ejp?a8mat=4BIPPT+7IATF6+52IU+60H7M"
affiliate_advertiser: "Catchy"

---

모니터의 상태가 좋지 않을 때 「설정을 초기화하면 고쳐진다」고 생각할 수 있습니다. 하지만 초기화는 되돌리는 조작이 아니라 공장 출하 시의 값으로 바꿔 놓는 조작입니다. 밝기, 색, 입력 전환, 게이밍용 설정까지 한꺼번에 바뀝니다. 증상의 원인이 다른 곳에 있으면 설정을 다시 하는 수고만 늘어납니다. 여기서는 리셋 전에 끝내 두고 싶은 확인을 정리합니다.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="초기화 전에 증상 메모, 설정 기록, 가려내기를 하고, 초기화 후에 설정을 되돌린다">
<defs><marker id="arr-monitor-before-reset" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="80" y="82" text-anchor="middle" fill="#ffffff" font-size="15">증상 메모</text>
<path d="M155 75H185" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-monitor-before-reset)"/>
<rect x="195" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="265" y="82" text-anchor="middle" fill="#ffffff" font-size="15">설정 기록</text>
<path d="M340 75H370" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-monitor-before-reset)"/>
<rect x="380" y="45" width="140" height="60" rx="10" fill="#312e81"/>
<text x="450" y="82" text-anchor="middle" fill="#ffffff" font-size="15">가려내기</text>
<path d="M525 75H555" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-monitor-before-reset)"/>
<rect x="565" y="45" width="100" height="60" rx="10" fill="#312e81"/>
<text x="615" y="82" text-anchor="middle" fill="#ffffff" font-size="15">초기화</text>
<path d="M670 75H690" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr-monitor-before-reset)"/>
<rect x="695" y="45" width="95" height="60" rx="10" fill="#312e81"/>
<text x="742" y="82" text-anchor="middle" fill="#ffffff" font-size="15">되돌리기</text>
</svg>
<figcaption>초기화는 최후의 수단입니다. 증상과 설정을 남긴 뒤 실행하면 되돌릴 수 없는 경우에도 다시 세우기 쉬워집니다.</figcaption>
</figure>

## 초기화로 무엇이 바뀌는지 알기

모니터의 「리셋」「초기화」에는 화질만 되돌리는 것과 입력 설정이나 절전, OSD 언어까지 되돌리는 것이 있습니다. 되돌아가는 범위는 기종마다 다르므로, 취급설명서의 「초기화」「공장 출하 시 설정」을 먼저 확인합니다. 특히 알아차리기 어려운 것이 입력 자동 전환, HDR, 응답 속도, 화면 회전, USB 허브와 키보드·마우스 공유 기능입니다. 이들은 사용 방식에 맞춰 바꿔 놓은 경우가 많고, 초기화로 원래대로 돌아갑니다.

## 먼저 지금의 설정을 기록한다

초기화 전에 지금의 값을 사진이나 메모로 남깁니다. 모두 베낄 필요는 없고, 나중에 되돌리고 싶은 항목만으로 충분합니다.

| 기록할 항목 | 예 | 확인하는 곳 |
| --- | --- | --- |
| 화질 | 밝기, 명암비, 색온도, 감마, 색 모드 | 모니터의 OSD 메뉴 |
| 입력 | 사용 중인 단자, 자동 전환, 화면 분할 | OSD의 입력 메뉴 |
| 표시 | 해상도, 확대율, 방향, 주사율 | OS의 디스플레이 설정 |
| 색 관리 | ICC 프로파일, 야간 모드 설정 | OS의 색 관리·모니터 설정 |

각 화면을 스마트폰으로 촬영해 두면 항목 이름을 다시 찾지 않아도 됩니다. 값의 이름은 기종마다 다르므로 숫자뿐 아니라 항목 이름도 남깁니다.

## 증상을 가려낸 뒤 리셋한다

초기화 전에 증상이 설정이 원인인지 확인합니다. 화면이 표시되지 않는 경우는 신호 케이블의 연결과 「입력 선택」을 확인합니다. BenQ의 지원 FAQ에도 같은 절차가 안내되어 있습니다(대상 제품은 페이지에 기재되어 있습니다). 입력이 다른 단자로 바뀌어 있을 뿐이라면 초기화는 필요 없습니다.

어둡거나 색이 이상할 때는 케이블을 바꿔 끼우거나 다른 입력 단자에서 증상이 달라지는지 봅니다. 번인처럼 보이는 잔상도 설정만의 문제라고는 할 수 없습니다. BenQ의 FAQ에서는 LCD의 잔상은 일반적으로 영구적이지 않고 일부 모델에는 잔상 클리너 기능이 있다고 설명하고 있습니다. 화면에 대해서는 [모니터 화면이 어두운 채로 돌아오지 않을 때의 확인](/sns-affiliate-loop/ko/2026/12/15/monitor-too-dark/)에, 연결이 의심스러울 때는 [모니터가 인식되지 않을 때의 확인](/sns-affiliate-loop/2026/12/15/monitor-not-detected/) 글에 정리되어 있습니다.

## OS 쪽 설정과 모니터 쪽을 나눠서 생각한다

모니터의 OSD와 Windows 같은 OS의 표시 설정은 따로따로 움직입니다. Microsoft의 지원 페이지에서는 Windows의 「디스플레이」 설정에서 해상도, 확대율, 방향을 모니터별로 변경할 수 있다고 안내합니다. 해상도가 멋대로 바뀌는 경우는 그래픽 드라이버 업데이트를 확인합니다. 글자가 흐릿하다, 배치가 어긋난다 같은 증상은 초기화보다 OS 쪽의 해상도와 확대율 확인이 지름길입니다. 모니터를 초기화해도 OS의 설정은 돌아오지 않고, 그 반대도 마찬가지입니다.

## 초기화한 뒤의 되돌리는 방법

초기화 직후에 화면이 완전히 어두워져도 고장이라고는 할 수 없습니다. 입력이 다른 단자로 돌아가 있을 수 있으므로 케이블이 꽂힌 단자를 다시 선택합니다. 화면이 나오면 기록해 둔 화질과 입력 설정을 되돌립니다. 색과 밝기의 조정은 [모니터 색 조정 전에 확인할 것](/sns-affiliate-loop/2026/12/12/monitor-calibration-checklist/) 글의 절차도 참고하세요.

초기화해도 증상이 변하지 않는 경우나 같은 증상이 다른 PC에서도 나타나는 경우는 설정의 문제가 아니라 본체의 결함도 생각할 수 있습니다. 보증 기간이나 수리 창구는 제조사의 안내를 확인하고 무리하게 혼자 해결하지 말고 상담합니다.

## 정리

- 초기화는 되돌리는 조작이 아니라 공장 출하값으로 바꾸는 조작. 먼저 지금의 설정을 기록한다
- 화면이 안 나온다, 어둡다, 잔상이 남는다 같은 증상은 입력·케이블·OS 설정 등 다른 원인을 먼저 가려낸다
- 초기화 후에는 입력 단자와 화질 설정을 되돌리고 변화가 없으면 제조사의 수리 안내를 확인한다

함께 읽을 거리: [키보드 설정을 초기화하기 전에 확인할 것](/sns-affiliate-loop/2026/12/15/keyboard-before-reset/), [마이크 설정을 초기화하기 전에 확인할 것](/sns-affiliate-loop/ko/2026/12/15/microphone-before-reset/), [마우스 설정을 초기화하기 전에 확인할 것](/sns-affiliate-loop/2026/12/15/mouse-before-reset/)

## 출처

- Microsoft 「Change your screen resolution and layout in Windows」: [페이지](https://support.microsoft.com/en-us/windows/change-screen-resolution-in-windows-5effefe3-2eac-e306-0b5d-2073b765876b) (확인일: 2026-12-15)
- BenQ 「화면이 표시되지 않습니다」: [페이지](https://www.benq.com/ja-jp/support/faq/0117012r.html) (확인일: 2026-12-15)
- BenQ 「번인이란 무엇입니까? 그것을 회피하거나 해소하는 방법을 알려주세요.」: [페이지](https://www.benq.com/ja-jp/support/faq/0122011.html) (확인일: 2026-12-15)
