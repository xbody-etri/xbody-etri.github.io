---
layout: page
title: 과제 소개
subtitle: About
permalink: /about/
---
{% assign pj = site.data.project %}{% assign pp = site.data.people %}
이 사이트에 XBody 과제의 연구 내용과 성과를 기록하고 공개한다.

## 과제 정보

- 과제명: {{ site.project_name }}
- 코드명: XBody
- 과제 번호: {{ pj.number }}
- 사업명: {{ pj.program }}, 내역사업명: {{ pj.subprogram }}
- 지원 기관: {{ pj.ministry.name }}, {{ pj.agency.name }}
- 연구 기간: {{ pj.period.total }}
  - 1단계: {{ pj.period.phase1 }}
  - 2단계: {{ pj.period.phase2 }}
- 참여기관: {% include xb_org_inline.liquid orgs=pp.orgs %}

## 배경

휴머노이드(Humanoid) 로봇은 제조사와 기종에 따라 팔 길이, 관절 수, 손의 구조, 이동 방식이 다르다. 로봇은 대개 자기 몸으로 모은 데이터로 작업을 학습한다. 이렇게 학습한 결과는 형태가 다른 로봇에 그대로 옮겨 쓸 수 없는 경우가 많다. 그래서 새 로봇을 도입할 때마다 데이터를 다시 모으고 학습을 다시 해야 하며, 이 과정에 시간과 비용이 든다.

## 목표

XBody 과제에서는 형태가 서로 다른 휴머노이드 로봇이 학습한 작업 능력을 서로 나누어 쓰게 하는 기술을 개발한다. 목표는 한 로봇에서 학습한 작업 능력을 형태가 다른 로봇이 적은 양의 추가 데이터로 쓸 수 있게 하는 것이다.

## 연구 내용

연구 내용은 과제명에 나타난 세 가지 주제로 나뉜다.

1. 체화 인지(Embodied Cognition): 로봇이 자기 몸의 형태와 움직일 수 있는 범위를 파악하고 이를 작업 수행에 반영하게 하는 기술이다.
2. 행동 생성(Action Generation): 여러 형태의 로봇이 함께 쓸 수 있는 형식으로 동작을 생성하고, 생성한 동작을 각 로봇의 관절 명령으로 바꾸는 기술이다.
3. 작업 계획(Task Planning): 작업을 순서가 있는 단계로 나누고, 로봇의 형태에 맞추어 각 단계를 수행하게 하는 기술이다.

형태가 다른 로봇 사이에서 학습 결과를 나누어 쓰는 연구를 이종 체화(Cross-Embodiment) 학습이라고 한다. XBody 과제는 이종 체화 학습을 휴머노이드 로봇에 적용한다.

## Overview (English)

XBody is a research project conducted by the Electronics and Telecommunications Research Institute (ETRI), Korea University, Pusan National University, and the Korea Advanced Institute of Science and Technology (KAIST). The project develops methods for transferring task capabilities learned on one humanoid robot to humanoid robots with different morphologies. The research addresses embodied cognition, action generation, and task planning. The project period is {{ pj.period.total_en }}.

## 지원

{% include xb_support.liquid %}
