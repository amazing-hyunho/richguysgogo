# Research-to-Market Radar — 로봇·자동화·자율주행

- 기준일: `2026-11-29`
- 현재 단계: **초기 관찰** (`emerging`)
- 체인 성숙도: **7.42/100**
- 근거 확신도: **13.77/100**
- 핵심 가설: 월드모델·VLA·범용 로봇 학습의 반복 가능한 성능 개선이 센서·액추에이터·제조 자동화 수요로 전달되는지 추적한다.

> 이 점수는 근거 체인의 성숙도와 상장사 연결 강도를 나타낼 뿐, 기대수익률·적정가치·매수 추천이 아닙니다.

## 단계별 판정

| 단계 | 점수 | 확신도 | 근거 | 독립 출처 | 판정 |
|---|---:|---:|---:|---:|---|
| 연구 검증 | 29.66 | 55.08 | 11 | 1 | 미통과 |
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
| 2026-11-25 | 2026-11-25 | 연구 검증 | 긍정 | **Beyond Natural-Language Instructions: Temporal Logic as a Task Language for VLA Models with Visual-Logical Fusion** — 자연어 대신 시계열 논리(temporal logic)를 과제 언어로 활용한 TL-VLA가 복잡한 로봇 작업에서 논리적 조건 부여와 전이 성능을 향상시킴을 다양한 벤치마크에서 보인다. | [arXiv](https://arxiv.org/abs/2611.34352v1) |
| 2026-11-25 | 2026-11-25 | 연구 검증 | 부정 | **Can Visual World Models See Force?** — 시각 기반 월드모델 및 정책 모델은 접촉력의 발생 시점은 감지하지만, 힘의 크기 등 정량적 정보는 거의 포착하지 못함을 실험적으로 보인다. | [arXiv](https://arxiv.org/abs/2611.34422v1) |
| 2026-11-25 | 2026-11-25 | 연구 검증 | 긍정 | **HoloBrain-0.5 Technical Report** — HoloBrain-0.5는 다양한 로봇 형태에 적용 가능한 VLA 정책을 대규모 데이터로 사전학습·후학습하여, 실제 및 시뮬레이션 작업에서 높은 성공률과 제로샷 전이 성능을 보인다. | [arXiv](https://arxiv.org/abs/2611.34449v1) |
| 2026-11-25 | 2026-11-25 | 연구 검증 | 부정 | **Dynamic Task Update Benchmark (DTU-Bench): Evaluating Runtime Task Adaptation in Robotic Manipulation** — DTU-Bench를 통해 VLA 정책이 실행 중 동적 과제 변경에 거의 적응하지 못함을 시뮬레이션에서 실증하고, 기존 벤치마크의 한계를 드러낸다. | [arXiv](https://arxiv.org/abs/2611.34538v1) |
| 2026-11-25 | 2026-11-25 | 연구 검증 | 긍정 | **M$^{2}$AdaptVLA: Multimodal Memory-Augmented Vision-Language-Action Model with Predictive Test-Time Adaptation** — M$^{2}$AdaptVLA는 시각·힘 센서 메모리와 예측 기반 적응을 결합해 실제 로봇 조작 작업에서 기존 대비 높은 성공률과 견고성을 달성한다. | [arXiv](https://arxiv.org/abs/2611.34560v1) |
| 2026-11-25 | 2026-11-25 | 연구 검증 | 긍정 | **Commit2Drive: Perception-Grounded Language Decisions as Commitments for Trajectory Planning in Vision-Language-Action Driving Models** — Commit2Drive는 VLA 기반 자율주행에서 언어적 의사결정과 궤적 계획의 일관성을 강화하여, 실제 환경에서 해석 가능성과 성공률을 높인다. | [arXiv](https://arxiv.org/abs/2611.34614v1) |
| 2026-11-25 | 2026-11-25 | 연구 검증 | 긍정 | **RoboEvo$^2$: Recursive Robot Self-Improvement via Harness-Policy Co-Evolution** — RoboEvo$^2$는 하니스-정책 상호 진화로 추가 시연 없이 실제 및 시뮬레이션 로봇에서 반복적 성능 개선과 자율적 과제 습득을 실현한다. | [arXiv](https://arxiv.org/abs/2611.34675v1) |
| 2026-11-25 | 2026-11-25 | 연구 검증 | 긍정 | **A Failure-Driven Data Flywheel for Post-Training Vision-Language-Action Models** — 실패 기반 데이터 플라이휠을 통해 VLA 모델의 실제 차량 및 시뮬레이션에서 안전성(충돌 회피, 정지선 준수 등)을 반복적으로 개선할 수 있음을 보인다. | [arXiv](https://arxiv.org/abs/2611.34698v1) |
| 2026-11-25 | 2026-11-25 | 연구 검증 | 중립 | **Toward Agentic Robotics: A Large-Scale Study of Harness Design for Robot-Use Agents** — 에이전트형 로봇의 하니스 설계가 VLM과 VLA/WAM의 조합 성능에 큰 영향을 미침을 대규모 시뮬레이션 실험으로 규명하고, 효과적인 설계 원칙을 제시한다. | [arXiv](https://arxiv.org/abs/2611.34778v1) |
| 2026-11-25 | 2026-11-25 | 연구 검증 | 긍정 | **RePace: Reasoning about Demonstration Speedup for Faster Vision-Language-Action Policies** — RePace는 시연 속도 가속을 오프라인에서 합리적으로 결정하여, 실제 로봇(Franka) 및 시뮬레이션 벤치마크에서 VLA 정책의 작업 효율과 성공률을 개선한다. | [arXiv](https://arxiv.org/abs/2611.34864v1) |
| 2026-11-25 | 2026-11-25 | 연구 검증 | 긍정 | **Cairn: Object-Centric 3D Trajectory Priors for Steering Frozen VLAs** — Cairn은 기존 VLA를 동결한 채 3D 궤적 사전(prior)으로 장애물 회피와 배치 위치 적응을 실현하여, 다양한 실제 및 시뮬레이션 환경에서 성공률을 크게 향상시킨다. | [arXiv](https://arxiv.org/abs/2611.34914v1) |

## 데이터 공백과 한계

- 연구 검증: 순신호 29.66점으로 단계 통과 기준에 미달합니다.
- 인재 이동·창업: 기준일 현재 사용 가능한 근거가 없습니다.
- 자본 형성: 기준일 현재 사용 가능한 근거가 없습니다.
- 인프라 병목: 기준일 현재 사용 가능한 근거가 없습니다.
- 상장사 실적 확인: 기준일 현재 사용 가능한 근거가 없습니다.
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
