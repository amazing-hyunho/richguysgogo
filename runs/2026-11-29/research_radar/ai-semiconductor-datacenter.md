# Research-to-Market Radar — AI·반도체·데이터센터

- 기준일: `2026-11-29`
- 현재 단계: **초기 관찰** (`emerging`)
- 체인 성숙도: **11.48/100**
- 근거 확신도: **15.31/100**
- 핵심 가설: AI 연산 수요의 성능 개선과 비용 하락이 메모리·패키징·전력·냉각 병목으로 전달되는지 추적한다.

> 이 점수는 근거 체인의 성숙도와 상장사 연결 강도를 나타낼 뿐, 기대수익률·적정가치·매수 추천이 아닙니다.

## 단계별 판정

| 단계 | 점수 | 확신도 | 근거 | 독립 출처 | 판정 |
|---|---:|---:|---:|---:|---|
| 연구 검증 | 45.94 | 61.25 | 8 | 1 | 미통과 |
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
| 2026-11-17 | 2026-11-17 | 연구 검증 | 긍정 | **Computed Permutation Trellis Coding: Near-Optimal Quantization from Two Multiplications and a 64-Byte Table** — CPTC는 LLM 가중치 양자화에서 기존 코드북 대비 모든 비트폭에서 더 낮은 KL divergence를 달성하며, AWS Trainium 4 AI 가속기에 실제 구현되어 네이티브 포맷과 동등한 처리량을 보였다. | [arXiv](https://arxiv.org/abs/2611.22019v1) |
| 2026-11-17 | 2026-11-17 | 연구 검증 | 긍정 | **PAISF: A Partially Adaptive In-Order Selection Function for Routing in On-Chip, Inter-Chiplet, and Wafer-Scale Networks** — PAISF는 칩렛 및 웨이퍼스케일 네트워크의 비정규 토폴로지에서 순서 보장 및 적응형 라우팅을 제공하여, 기존 전략 대비 최대 15.2% 처리량, 12.1% 에너지, 11.3% 지연 개선을 실험적으로 보였다. | [arXiv](https://arxiv.org/abs/2611.22772v1) |
| 2026-11-17 | 2026-11-17 | 연구 검증 | 중립 | **How well does graph superoptimization transfer? Adapting tensor-graph superoptimizer to a Triton-based NPU** — 그래프 기반 슈퍼옵티마이저 Mirage를 CUDA에서 Triton 기반 NPU로 이식하여, 일부 워크로드에서 최대 87% 성능 향상을 보였으나, 텐서 형태와 워크로드 구조에 따라 성능 편차가 크고, 최적화 공간의 이식성 한계를 확인했다. | [arXiv](https://arxiv.org/abs/2611.22844v1) |
| 2026-11-17 | 2026-11-17 | 연구 검증 | 긍정 | **LASH-PAT: Deadlock-Free Adaptive Shortest-Path Routing for Inter-Chiplet Interconnects** — LASH-PAT는 칩렛 기반 비정규 토폴로지에서 데드락 없는 적응형 최단경로 라우팅을 제안하여, 기존 라우팅 대비 최대 21.15% 처리량 및 12.77% 에너지 절감, 유사한 지연을 실험적으로 달성했다. | [arXiv](https://arxiv.org/abs/2611.22937v1) |
| 2026-11-20 | 2026-11-20 | 연구 검증 | 긍정 | **Contexture: Runtime Context Eviction for High-Throughput Agent Serving** — Contexture는 LLM 에이전트 서비스에서 GPU HBM의 KV 캐시 병목을 완화하는 런타임 컨텍스트 제거 아키텍처로, 실제 모델·벤치마크에서 기존 방법 대비 최대 73% 처리량, 최대 11% 에너지 절감, 정확도 손실 최소화를 실험적으로 입증했다. | [arXiv](https://arxiv.org/abs/2611.26980v1) |
| 2026-11-23 | 2026-11-23 | 연구 검증 | 긍정 | **Synapse: An HBM-Coordinated HBF Near-Memory Computing Architecture for Pipelined Agentic AI Execution** — Synapse는 HBM과 HBF를 연계한 근접 메모리 컴퓨팅 아키텍처로, 멀티에이전트 AI 실행에서 GPU 대비 최대 2.98배 처리량, 최대 66.6% 지연 감소, 최대 64.48% 에너지 절감, HBF 수명 46% 연장 효과를 실제 모델 실험과 시뮬레이션으로 보였다. | [arXiv](https://arxiv.org/abs/2611.29901v1) |
| 2026-11-23 | 2026-11-23 | 연구 검증 | 긍정 | **Real-Time AI Acceleration on a 2D Spatial Dataflow Architecture** — Tenstorrent Blackhole와 같은 2D 공간 데이터플로우 AI 가속기에서 실시간 워크로드의 타이밍 분석 모델을 개발하고, 실제 플랫폼에서 12,567개 워크로드에 대해 모델의 보수적 예측이 관측된 최악의 실행 시간보다 항상 높음을 실험적으로 검증했다. | [arXiv](https://arxiv.org/abs/2611.31556v1) |
| 2026-11-25 | 2026-11-25 | 연구 검증 | 긍정 | **L2C2: Enhancing Large-scale Chiplets for Agent Long-Context LLM Inference with Sparse and Distributed Attention** — L2C2는 대규모 칩렛 기반 LLM 장기 문맥 추론에서 분산 sparse attention의 메모리 접근 및 통신 병목을 완화하는 시스템 최적화를 제안하며, 실제 칩렛 시스템에서 부분 prefill 및 디코딩 단계에서 각각 1.45배, 1.53배의 속도 향상을 실험적으로 보였다. | [arXiv](https://arxiv.org/abs/2611.33691v1) |

## 데이터 공백과 한계

- 연구 검증: 순신호 45.94점으로 단계 통과 기준에 미달합니다.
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
