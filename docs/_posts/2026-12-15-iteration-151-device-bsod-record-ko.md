---
layout: post
title: "블루스크린이 나왔을 때의 기록 남기는 방법"
description: "블루스크린(정지 코드 오류)이 나왔을 때, 화면의 정보·이벤트 로그·덤프 파일을 남겨서 원인의 가리기에 쓰는 절차를 정리합니다."
category: device
translation_key: iteration-151-device-bsod-record
lang: ko
permalink: /ko/2026/12/15/iteration-151-device-bsod-record/
date: 2026-12-15 00:00:00 +0900
image: /assets/img/post-51007.svg
affiliate: true
affiliate_link: "https://px.a8.net/svt/ejp?a8mat=4BIPPT+7IATF6+52IU+60H7M"
affiliate_advertiser: "Catchy"

---

블루스크린은, Windows가 안전하게 동작을 계속할 수 없다고 판단했을 때 처리를 멈추는 「버그 체크(정지 코드 오류)」의 화면입니다. 많은 것은 다시 시작으로 평소의 조작으로 돌아갈 수 있지만, 같은 정지 코드로 반복되는 경우는, 원인을 좁히기 위한 기록이 도움이 됩니다. 여기서는, 화면이 나온 직후부터 남겨 두고 싶은 정보와, 그 보관 장소·쓰는 방법을 정리합니다.

<figure class="article-figure">
<svg viewBox="0 0 800 150" width="100%" role="img" aria-label="블루스크린이 나오면, 화면을 촬영하고, 정지 코드를 적고, 덤프와 로그를 저장한 다음에 검색이나 상담으로 나아간다">
<defs><marker id="arr151" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M1 1L9 5L1 9" fill="none" stroke="#a855f7" stroke-width="1.6" stroke-linecap="round"/></marker></defs>
<rect x="10" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="90" y="82" text-anchor="middle" fill="#ffffff" font-size="16">1. 화면을 촬영</text>
<path d="M175 75H205" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr151)"/>
<rect x="215" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="295" y="82" text-anchor="middle" fill="#ffffff" font-size="16">2. 정지 코드</text>
<path d="M380 75H410" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr151)"/>
<rect x="420" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="500" y="82" text-anchor="middle" fill="#ffffff" font-size="16">3. 덤프와 로그</text>
<path d="M585 75H615" stroke="#a855f7" stroke-width="3" fill="none" marker-end="url(#arr151)"/>
<rect x="625" y="45" width="160" height="60" rx="10" fill="#312e81"/>
<text x="705" y="82" text-anchor="middle" fill="#ffffff" font-size="16">4. 검색·상담</text>
</svg>
<figcaption>다시 시작하기 전에 화면을 찍고, 정지 코드를 적고, 덤프와 로그를 저장한 다음에 검색이나 상담으로 나아갑니다.</figcaption>
</figure>

## 먼저 화면의 정보를 적어 둔다

정지 코드의 화면에는, 아래에 `PAGE_FAULT_IN_NONPAGED_AREA`나 `MEMORY_MANAGEMENT` 같은 정지 코드와, 실행 중이던 모듈명이 표시되는 일이 있습니다. 화면은 스마트폰으로 촬영하는 것만으로도 충분합니다. 함께, 발생 일시나 직전의 조작을 메모해 두면, 나중의 가리기에 쓸 수 있습니다.

- 정지 코드(영문자의 코드명과, `0x...` 형식의 번호)
- 표시되어 있다면 모듈명(`~.sys` 등)
- 발생 일시와, 그 직전에 한 조작(갱신, 기기의 탈착, 소프트의 설치)
- 다시 시작한 뒤에 같은 증상이 계속되는지, 한 번으로 돌아갔는지

또한, Windows 11의 24H2 이후에서는 정지 시의 화면이 검게 되는 등, 색이나 표시는 버전에 따라 다르다고 Microsoft는 설명하고 있습니다. 겉모습이 달라도, 정지 코드로서의 취급은 같습니다.

## 자동 다시 시작을 멈추고 덤프를 남긴다

정지 후에 PC가 곧 다시 시작하면, 화면을 확인할 틈이 없습니다. 먼저 「고급 시스템 설정」을 열고, **시스템 속성 → 고급 → 시작 및 복구 → 설정**으로 나아가, **디버깅 정보 쓰기**를 **자동 메모리 덤프**로 합니다. Microsoft의 절차에서는, 설정 후에 다시 시작하여 반영시킵니다.

덤프 파일의 저장 장소는 종류에 따라 정해져 있습니다.

| 덤프의 종류 | 저장 장소 |
| --- | --- |
| 작은 메모리 덤프(256KB) | `%SystemRoot%\Minidump` |
| 커널 메모리 덤프 | `%SystemRoot%\MEMORY.DMP` |
| 완전 메모리 덤프 | `%SystemRoot%\MEMORY.DMP` |
| 자동 메모리 덤프 | `%SystemRoot%\MEMORY.DMP` |

덤프는 원인 조사의 재료가 되지만, 용량을 씁니다. 디스크의 빈 공간이 적은 경우는, 먼저 [PC의 빈 용량의 글](/sns-affiliate-loop/2026/12/13/pc-disk-space-cleanup-checklist/) 같은 정리를 끝내 두면 안심입니다.

## 이벤트 로그로 발생 일시를 확인한다

다시 시작한 뒤에는, 이벤트 뷰어의 「Windows 로그 → 시스템」을 열고, 정지가 일어난 일시의 전후에 나오는 심각한 오류를 확인합니다. Microsoft도 문제 해결의 첫 절차로서, 이벤트 로그 위의 정지 코드의 확인을 들고 있습니다. 화면을 찍지 못한 경우에도, 여기서 정지 코드의 단서를 얻을 수 있는 일이 있습니다.

## 재발했을 때 가리는 순서

기록이 갖춰졌다면, Microsoft가 드는 기본 절차에 따라 가립니다.

1. 직전에 추가한 하드웨어가 있으면 빼고 다시 시작한다
2. 기동할 수 없는 경우는 세이프 모드로 띄운다
3. 디바이스 관리자에서 「!」가 붙은 기기를 확인하고, 드라이버를 갱신한다
4. 디스크의 빈 용량을 확보한다(Microsoft는 10~15%를 기준으로 듭니다)
5. Windows Update를 적용한다
6. 개선되지 않으면, 시스템 복원 등 복구 옵션을 쓴다

Microsoft의 분석에서는, 정지 오류의 원인은 서드파티제 드라이버가 약 70%, 하드웨어가 약 10%, Microsoft의 코드가 약 5%, 나머지 약 15%는 메모리의 손상으로 해석할 수 없는 것으로 되어 있습니다. 즉, 기록에서 반드시 원인이 특정될 수 있다고는 할 수 없습니다. 갱신의 확인은 [재택근무의 PC 유지보수](/sns-affiliate-loop/ko/2026/12/09/iteration-079-home-office-pc-maintenance/)의 글도 참고가 됩니다.

## 기록 메모의 템플릿

다음 항목을 메모로 정리해 두면, 검색이나 지원에의 상담이 매끄러워집니다.

- 발생 일시와, 그때 쓰고 있던 소프트
- 정지 코드와 모듈명(화면의 사진이 있으면 곁들인다)
- 직전의 조작(갱신, 주변 기기의 연결, 설정 변경)
- 덤프 파일의 이름과 저장 장소
- 시도한 대처와, 그 후의 증상

전원의 꺼지는 방식이나 다시 시작하는 방식이 부자연한 경우는, 전원이나 배선의 확인도 병행하여 행합니다. [재택근무의 전원과 배선의 글](/sns-affiliate-loop/ko/2026/12/09/iteration-083-home-office-power/)에 확인 항목을 정리하고 있습니다. 또, 작업 데이터를 지키기 위해, 증상이 가라앉아 있는 동안에 [백업의 글](/sns-affiliate-loop/ko/2026/12/09/iteration-081-home-office-backup/)의 절차로 피난시켜 두면 안전합니다.

## 정리

- 정지 코드의 화면은, 일시·직전의 조작과 함께 촬영하여 적어 둔다
- 자동 다시 시작을 멈추고, `MEMORY.DMP`나 `Minidump`의 덤프를 남긴다
- 이벤트 로그와 기록 메모를 갖춘 다음에, 드라이버·하드웨어·빈 용량의 순서로 가린다

## 출처

- Microsoft 지원 「Troubleshooting Windows unexpected restarts and stop code errors」: [페이지](https://support.microsoft.com/windows/resolving-blue-screen-errors-in-windows-60b01860-58f2-be66-7516-5c45a66ae3c6) (확인일: 2026-12-15)
- Microsoft Learn 「Stop code error or bug check troubleshooting - Windows Client」: [페이지](https://learn.microsoft.com/en-us/troubleshoot/windows-client/performance/stop-code-error-troubleshooting) (확인일: 2026-12-15)
- Microsoft Learn 「Bug Check Code Reference - Windows drivers」: [페이지](https://learn.microsoft.com/en-us/windows-hardware/drivers/debugger/bug-check-code-reference2) (확인일: 2026-12-15)
