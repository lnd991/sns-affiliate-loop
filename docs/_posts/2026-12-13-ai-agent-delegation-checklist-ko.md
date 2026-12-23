---
layout: post
title: "AI 에이전트에게 작업을 맡길 때의 체크리스트"
description: "AI 에이전트에게 작업을 맡길 때 맡길 범위, 권한, 확인 포인트, 입력 데이터, 로그, 비용, 정지와 복구, 출력 확인, 재검토를 정리합니다."
category: ai
date: "2026-12-13 00:00:00 +0900"
image: "/assets/img/post-1435.svg"
translation_key: "ai-agent-delegation-checklist"
lang: "ko"
permalink: "/ko/2026-12-13-ai-agent-delegation-checklist/"
affiliate: true
affiliate_link: "https://www.amazon.co.jp/s?k=ai%20agent%20delegation&tag=loopbg-22"
affiliate_advertiser: "Amazon"
---

AI 에이전트는 조사하기, 초안 작성하기, 파일 조작하기 등 여러 절차를 한 번에 실행할 수 있습니다. 편리한 반면 잘못된 조작이나 정보 취급에 주의가 필요합니다. 맡기기 전에 범위와 권한을 정하십시오.

## 1. 맡길 작업 고르기

- 읽기만 하는지, 제안만 하는지, 다시 쓰는지
- 되돌릴 수 있는 작업부터 시작
- 송신·구매·삭제·공개는 맡기지 않거나 사람의 확인을 거치기

## 2. 권한을 최소로 하기

- 필요한 파일·폴더만
- 읽기 전용으로 시작
- 관리자 권한을 주지 않기
- 운영 환경을 조작하게 하지 않기

## 3. 확인 포인트 정하기

- 외부로의 송신
- 파일 삭제·덮어쓰기
- 결제·구매
- 공개·게시
- 고객 정보 취급
- 확인하는 사람과 기준 정하기

## 4. 입력 데이터 범위 정하기

- 고객 정보를 넣지 않기
- 학습에 사용되지 않는 설정
- 보존 기간
- 자세한 내용은 [AI 채팅을 안전하게 사용하는 체크리스트](/sns-affiliate-loop/2026/12/13/ai-chat-work-safety-checklist/)와 [데이터 익명화](/sns-affiliate-loop/2026/12/13/ai-data-anonymization-checklist/)

([OpenAI Enterprise Privacy](https://openai.com/enterprise-privacy/))

## 5. 로그 남기기

- 무엇을 지시했는지
- 무엇을 실행했는지
- 변경한 파일
- 비용
- 오류

## 6. 비용과 횟수 제한하기

- 1회당 상한
- 1일 상한
- 과다 사용 알림
- 사용한 시간과 횟수

## 7. 실패했을 때의 정지와 복구

- 멈추는 방법
- 백업에서 복원
- 잘못 송신했을 때의 연락
- 누가 대응하는지

## 8. 출력 확인

- 사실 오류
- 숫자
- 파일 내용
- 원본 데이터와 비교
- 자세한 내용은 [AI 출력을 사실 확인하는 체크리스트](/sns-affiliate-loop/2026/12/13/ai-fact-checking-checklist/)

## 9. 정기적으로 재검토

- 맡겨도 괜찮았는지
- 오류가 늘지 않았는지
- 비용 대비 효과
- 권한을 넓힐지 좁힐지

## 10. 사내 규칙에 맞추기

- 사용해도 되는 도구
- 기록 방법
- 사고 시 연락
- 상세는 [재택근무에서 AI 이용 규칙을 정하는 체크리스트](/sns-affiliate-loop/2026/12/13/ai-workplace-rules-checklist/)
- 이용자는 자신의 계정에서 일어난 조작에 책임을 진다([OpenAI Terms of Use](https://openai.com/policies/terms-of-use/))

## 정리

- 되돌릴 수 있는 작업부터 시작
- 권한을 최소로 하고, 송신·삭제·구매·공개는 사람에게 확인
- 개인 정보를 넣지 않고 로그와 비용을 남기기
- 정지와 복구 방법을 미리 정하기
- 출력을 확인하고 정기적으로 권한 재검토

함께 읽으면 좋은 글: [AI의 답변이 너무 길 때 부탁하는 방법](/sns-affiliate-loop/2026/12/15/iteration-177-ai-answer-too-long/), [AI에 맡길 일과 맡기지 않을 일을 나누는 방법](/sns-affiliate-loop/2026/12/15/iteration-185-ai-good-bad-tasks/), [AI에 맡겨서는 안 되는 일의 판단 — 맡길 범위를 정하는 기준](/sns-affiliate-loop/2026/12/15/iteration-181-ai-not-delegate/)

## 출처

- OpenAI "Enterprise Privacy": [페이지](https://openai.com/enterprise-privacy/) (확인일: 2026-12-13)
- OpenAI "Terms of Use": [페이지](https://openai.com/policies/terms-of-use/) (확인일: 2026-12-13)
- 경제산업성 "AI 사업자 가이드라인 검토회": [페이지](https://www.meti.go.jp/shingikai/mono_info_service/ai_shakai_jisso/index.html) (확인일: 2026-12-13)
