# Research-to-Market Radar — AI·반도체·데이터센터

- 기준일: `2026-12-06`
- 현재 단계: **초기 관찰** (`emerging`)
- 체인 성숙도: **11.37/100**
- 근거 확신도: **15.31/100**
- 핵심 가설: AI 연산 수요의 성능 개선과 비용 하락이 메모리·패키징·전력·냉각 병목으로 전달되는지 추적한다.

> 이 점수는 근거 체인의 성숙도와 상장사 연결 강도를 나타낼 뿐, 기대수익률·적정가치·매수 추천이 아닙니다.

## 단계별 판정

| 단계 | 점수 | 확신도 | 근거 | 독립 출처 | 판정 |
|---|---:|---:|---:|---:|---|
| 연구 검증 | 45.47 | 61.25 | 8 | 1 | 미통과 |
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
| 2026-11-25 | 2026-11-25 | 연구 검증 | 긍정 | **L2C2: Enhancing Large-scale Chiplets for Agent Long-Context LLM Inference with Sparse and Distributed Attention** — L2C2는 칩렛 기반 분산 sparse attention LLM 추론에서 통신-메모리 병목을 완화하는 Split-Comm Attention 및 캐시 밸런싱 기법을 제안해, partial-prefill과 디코딩 단계에서 각각 1.45배, 1.53배 속도 향상을 보였다. | [arXiv](https://arxiv.org/abs/2611.33691v1) |
| 2026-11-26 | 2026-11-26 | 연구 검증 | 긍정 | **Upright DRAM on Logic: Edge-Connected Memory Cubes for Bandwidth-Bound LLM Inference** — Upright DRAM on Logic은 DRAM 다이를 엣지로 세워 논리 다이 위에 액체 냉각과 함께 적층함으로써, 기존 HBM 대비 최대 2.4배 LLM 디코드 처리량을 달성할 수 있음을 설계 공간 탐색과 H100 실측 기반 모델로 보였다. | [arXiv](https://arxiv.org/abs/2611.35524v1) |
| 2026-11-27 | 2026-11-27 | 연구 검증 | 긍정 | **NoP Generator: Package-Aware Co-Design of Chiplet Systems** — NoP Generator는 칩렛 시스템의 경계, 공정, 인터커넥트, 패키징을 통합적으로 탐색하여 패키지 비용과 대역폭을 최적화할 수 있음을 7개 상용 프로세서/가속기 벤치마크로 보였다. | [arXiv](https://arxiv.org/abs/2611.37169v1) |
| 2026-11-30 | 2026-11-30 | 연구 검증 | 긍정 | **TAMER: Taming Write Amplification and Wear to Extend High-Bandwidth Flash Lifetime for LLM Serving** — TAMER는 HBF 기반 LLM 서빙 시스템에서 소프트웨어 기반 wear-leveling과 write amplification 저감 기법을 도입해, 플래시 내구성 병목을 최대 123배까지 개선할 수 있음을 여러 LLM과 실제 트레이스 평가로 입증했다. | [arXiv](https://arxiv.org/abs/2611.40457v1) |
| 2026-11-30 | 2026-11-30 | 연구 검증 | 긍정 | **Let2Gain: Efficient LLM Inference on 2.5D Chiplet Architecture using 2T Gain-Cell Memory** — Let2Gain은 2.5D 칩렛 기반 LLM 추론 가속기에서 SRAM 대신 2T GainCell 메모리를 캐시로 활용하여 에너지 효율을 최대 2.83배 개선할 수 있음을 시뮬레이션 및 설계 공간 탐색으로 보였다. | [arXiv](https://arxiv.org/abs/2611.40538v1) |
| 2026-11-30 | 2026-11-30 | 연구 검증 | 긍정 | **Cost-Aware cHBM-Array Accelerator for LLM Decoding** — CASCADE는 compute-enabled HBM chiplet array를 활용해 LLM 디코딩의 메모리 대역폭 병목을 완화하고, D2D 대역폭·HBM stack height·패키징 비용을 공동 최적화하여 기존 대비 최대 4.65배 처리량과 8.26배 에너지 효율을 달성한다. | [arXiv](https://arxiv.org/abs/2611.40808v1) |
| 2026-12-02 | 2026-12-02 | 연구 검증 | 긍정 | **PACER: Accelerating Mixture-of-Experts LLM Inference on High Bandwidth Flash Memory via Resource-Aware Expert Prefetching and Caching** — PACER는 고대역폭 플래시(HBF) 기반 AI 추론 가속기에서 Mixture-of-Experts LLM의 전문가(prefetching) 캐싱을 HBM 대역폭·용량·플래시 읽기 자원에 맞춰 동적으로 조절하여, HBF와 HBM 간 병목을 완화하고 추론 처리량을 높인다. | [arXiv](https://arxiv.org/abs/2612.02987v1) |
| 2026-12-02 | 2026-12-02 | 연구 검증 | 긍정 | **SynerPart: System-Performance- and Physical-Design-Guided SoC Partitioning for 2.5D Integration** — SynerPart는 2.5D 집적을 위한 SoC 파티셔닝 프레임워크로, 물리적 설계와 시스템 성능을 통합적으로 고려하여 칩렛 수와 모듈 할당을 최적화하고, 실제 아키텍처 시뮬레이션을 통해 칩렛 분할이 애플리케이션 성능과 생산 비용에 미치는 영향을 정량적으로 평가한다. | [arXiv](https://arxiv.org/abs/2612.03273v1) |

## 데이터 공백과 한계

- 연구 검증: 순신호 45.47점으로 단계 통과 기준에 미달합니다.
- 인재 이동·창업: 기준일 현재 사용 가능한 근거가 없습니다.
- 자본 형성: 기준일 현재 사용 가능한 근거가 없습니다.
- 인프라 병목: 기준일 현재 사용 가능한 근거가 없습니다.
- 상장사 실적 확인: 기준일 현재 사용 가능한 근거가 없습니다.
- 반증·부정 근거가 없어 낙관 편향을 별도로 점검해야 합니다.
- 근거와 연결된 상장사가 없습니다.
- 주간 논문 레이더는 제목·초록만 해석하며 동료평가, 본문 재현성, 상용화를 자동으로 확정하지 않습니다.
- 논문 수와 기술 진전은 투자수익이나 기업 실적을 직접 의미하지 않습니다.
- 논문은 기술 가능성을 보여줄 뿐 설비투자·수주·실적을 직접 증명하지 않습니다.

## 판정 규칙

- 단계 순서: 연구 검증 → 인재 이동·창업 → 자본 형성 → 인프라 병목 → 상장사 실적 확인
- 단계 통과: 점수 60 이상이면서 확신도 50 이상
- 시점 계약: `known_at <= as_of`인 근거만 사용
- 체인 성숙도: 다섯 단계 점수의 고정 가중합
- 상장사 연결 강도: 근거 품질·강도와 연결 유형을 반영하며 밸류에이션은 반영하지 않음
