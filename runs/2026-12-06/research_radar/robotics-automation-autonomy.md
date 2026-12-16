# Research-to-Market Radar — 로봇·자동화·자율주행

- 기준일: `2026-12-06`
- 현재 단계: **초기 관찰** (`emerging`)
- 체인 성숙도: **12.84/100**
- 근거 확신도: **15.31/100**
- 핵심 가설: 월드모델·VLA·범용 로봇 학습의 반복 가능한 성능 개선이 센서·액추에이터·제조 자동화 수요로 전달되는지 추적한다.

> 이 점수는 근거 체인의 성숙도와 상장사 연결 강도를 나타낼 뿐, 기대수익률·적정가치·매수 추천이 아닙니다.

## 단계별 판정

| 단계 | 점수 | 확신도 | 근거 | 독립 출처 | 판정 |
|---|---:|---:|---:|---:|---|
| 연구 검증 | 51.37 | 61.25 | 10 | 1 | 미통과 |
| 인재 이동·창업 | 0.00 | 0.00 | 0 | 0 | 미통과 |
| 자본 형성 | 0.00 | 0.00 | 0 | 0 | 미통과 |
| 인프라 병목 | 0.00 | 0.00 | 0 | 0 | 미통과 |
| 상장사 실적 확인 | 0.00 | 0.00 | 0 | 0 | 미통과 |

## 공개시장 연결고리

| 종목 | 기업 | 역할 | 연결 유형 | 연결 강도 | 사용 근거 |
|---|---|---|---|---:|---|
| - | - | - | - | 0.00 | 연결된 상장사 없음 |

## 증거 타임라인

| 사건일 | 인지일 | 단계 | 방향 | 근거와 주장 | 출처 |
|---|---|---|---|---|---|
| 2026-12-03 | 2026-12-03 | 연구 검증 | 긍정 | **Next-WAM: Any-to-any World Action Model for Robotic Manipulation** — Next-WAM은 이해·생성·행동 전문가를 결합한 멀티모달 프레임워크로, 실제 로봇 실험에서 기존 WAM 대비 높은 조작 성공률을 달성함을 보였다. | [arXiv](https://arxiv.org/abs/2612.05971v1) |
| 2026-12-03 | 2026-12-03 | 연구 검증 | 긍정 | **DriveZip: Geometry- and Semantics-Guided Visual Token Compression for Driving Vision-Language-Action Models** — DriveZip은 자율주행 VLA 모델에서 기하·의미 기반 토큰 압축을 통해 연산 비용을 줄이면서도 경로 계획 성능을 기존 압축법 대비 유지 또는 개선함을 다양한 벤치마크에서 실험적으로 보였다. | [arXiv](https://arxiv.org/abs/2612.06007v1) |
| 2026-12-03 | 2026-12-03 | 연구 검증 | 긍정 | **DemoPrior: Learning a One-Shot Demo-to-Action Policy for Unseen Robot Tasks** — DemoPrior는 단일 시연 영상만으로도 미지의 조작 과제를 모방할 수 있는 VLA 정책을 학습하여, 실제 로봇 실험에서 기존 방법 대비 높은 성공률을 달성함을 보였다. | [arXiv](https://arxiv.org/abs/2612.06043v1) |
| 2026-12-03 | 2026-12-03 | 연구 검증 | 긍정 | **Exploration through Splicing** — 스플라이싱 연산자를 도입하여 VLA, 월드모델 플래너, 디퓨전 플래너 등에서 경로 다양성과 성공률을 실험적으로 개선함을 보였다. | [arXiv](https://arxiv.org/abs/2612.06076v1) |
| 2026-12-03 | 2026-12-03 | 연구 검증 | 긍정 | **SageVLA-A2: Zero-Shot Instruction Following with Unified Autoregressive Reasoning** — SageVLA-A2는 통합 오토리그레시브 추론을 통해 사전학습 로봇에서 제로샷으로 새로운 조작 과제를 수행하고, 시각적 이력 활용 및 다양한 벤치마크에서 우수한 성능을 보였다. | [arXiv](https://arxiv.org/abs/2612.06090v1) |
| 2026-12-03 | 2026-12-03 | 연구 검증 | 긍정 | **S$^2$Mem: From Sparse Cues to Decision-Relevant Memory in Vision-Language-Action Models** — S$^2$Mem 메모리 프레임워크를 통해 VLA 모델이 과거 시각 정보를 효과적으로 활용하여 장기 조작 과제에서 기존 방법 대비 높은 성공률을 달성함을 실험적으로 보였다. | [arXiv](https://arxiv.org/abs/2612.06133v1) |
| 2026-12-03 | 2026-12-03 | 연구 검증 | 긍정 | **RoboMo: Bridging Humanoid Motion Generation and Whole-Body Dynamics via a Motion-Tracker-Guided Differentiable World Model** — RoboMo 프레임워크가 텍스트·음악 기반 고차원 휴머노이드 모션을 생성하고, 미분 가능한 월드모델과 모션 트래킹 정책을 통해 실제 및 시뮬레이션에서 물리적으로 실행 가능한 동작을 향상시킴을 보였다. | [arXiv](https://arxiv.org/abs/2612.06159v1) |
| 2026-12-03 | 2026-12-03 | 연구 검증 | 긍정 | **Agentic Data Curation: Coding Agents Can Train Policies to Privileged-Code Success Rates** — Agentic Data Curation을 통해 코딩 에이전트가 시뮬레이션에서 정책을 반복적으로 개선하여, 기존 데이터 대비 로봇 정책의 성공률을 크게 향상시키고 일부 정책은 실제 로봇에 제로샷 전이됨을 보였다. | [arXiv](https://arxiv.org/abs/2612.06252v1) |
| 2026-12-03 | 2026-12-03 | 연구 검증 | 긍정 | **SuGA: Surgical Gradient Alignment for Multi-Task Robot Learning** — SuGA 프레임워크를 통해 멀티태스크 로봇 파운데이션 모델의 교차과제 전이 문제를 완화하고, 실제 이매뉴얼 로봇에서 단일태스크 전문가보다 높은 성공률을 달성함을 보였다. | [arXiv](https://arxiv.org/abs/2612.06289v1) |
| 2026-12-03 | 2026-12-03 | 연구 검증 | 긍정 | **Introspective Features for Failure Prediction in Vision-Language-Action Models** — WAIT라는 내성적 특성 집합을 도입하여 VLA(비전-언어-행동) 모델의 실패를 기존 방법보다 더 빠르고 정확하게 예측할 수 있음을 다양한 정책군과 과제에서 실험적으로 보였다. | [arXiv](https://arxiv.org/abs/2612.06308v1) |

## 데이터 공백과 한계

- 연구 검증: 순신호 51.37점으로 단계 통과 기준에 미달합니다.
- 인재 이동·창업: 기준일 현재 사용 가능한 근거가 없습니다.
- 자본 형성: 기준일 현재 사용 가능한 근거가 없습니다.
- 인프라 병목: 기준일 현재 사용 가능한 근거가 없습니다.
- 상장사 실적 확인: 기준일 현재 사용 가능한 근거가 없습니다.
- 반증·부정 근거가 없어 낙관 편향을 별도로 점검해야 합니다.
- 근거와 연결된 상장사가 없습니다.
- 주간 논문 레이더는 제목·초록만 해석하며 동료평가, 본문 재현성, 상용화를 자동으로 확정하지 않습니다.
- 논문 수와 기술 진전은 투자수익이나 기업 실적을 직접 의미하지 않습니다.
- 실험실 성능이 실제 공장·도로의 경제성으로 이어지는지는 별도 검증이 필요합니다.

## 판정 규칙

- 단계 순서: 연구 검증 → 인재 이동·창업 → 자본 형성 → 인프라 병목 → 상장사 실적 확인
- 단계 통과: 점수 60 이상이면서 확신도 50 이상
- 시점 계약: `known_at <= as_of`인 근거만 사용
- 체인 성숙도: 다섯 단계 점수의 고정 가중합
- 상장사 연결 강도: 근거 품질·강도와 연결 유형을 반영하며 밸류에이션은 반영하지 않음
