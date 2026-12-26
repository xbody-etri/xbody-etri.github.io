---
layout: page
title: 과제 소개
subtitle: About
permalink: /about/
---
{% assign pj = site.data.project %}{% assign pp = site.data.people %}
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

## 목표

다양한 형태의 휴머노이드 간 지능과 학습 경험을 공유하고 최소의 재학습을 통해 새로운 환경에서 적응·행동할 수 있는 체화 인지 기반 작업 계획과 행동 생성 기술 개발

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

## 관련 과제

- [LBA 에이전트](https://lbaa2022.github.io): 스스로 불확실성을 자각하며 질문하면서 성장하는 에이전트 기술 개발 과제
