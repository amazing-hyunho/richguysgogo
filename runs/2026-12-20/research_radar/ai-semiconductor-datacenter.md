# Research-to-Market Radar — AI·반도체·데이터센터

- 기준일: `2026-12-20`
- 현재 단계: **초기 관찰** (`emerging`)
- 체인 성숙도: **11.90/100**
- 근거 확신도: **15.31/100**
- 핵심 가설: AI 연산 수요의 성능 개선과 비용 하락이 메모리·패키징·전력·냉각 병목으로 전달되는지 추적한다.

> 이 점수는 근거 체인의 성숙도와 상장사 연결 강도를 나타낼 뿐, 기대수익률·적정가치·매수 추천이 아닙니다.

## 단계별 판정

| 단계 | 점수 | 확신도 | 근거 | 독립 출처 | 판정 |
|---|---:|---:|---:|---:|---|
| 연구 검증 | 47.62 | 61.25 | 10 | 1 | 미통과 |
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
| 2026-12-09 | 2026-12-09 | 연구 검증 | 긍정 | **UnifiedSparse: Cross-Phase KV Pooling for Disaggregated Sparse LLM Serving** — 분리형 희소 어텐션 LLM 서빙에서 디코드 측 HBM 용량이 연산보다 먼저 포화되는 병목을 해결하기 위해, 동일 NVLink 도메인 내 프리필 GPU의 유휴 HBM에 콜드 KV 페이지를 풀링하는 UnifiedSparse를 제안하고 3개 프런티어 희소 어텐션 MoE 모델의 장문맥 에이전트 워크로드에서 SLO 제약 유효 처리량을 vLLM 대비 1.49~1.77배, HiSparse 대비 1.51~1.70배(엄격한 지연 SLO에서 최대 5.30배) 개선했다. | [arXiv](https://arxiv.org/abs/2612.15197v2) |
| 2026-12-10 | 2026-12-10 | 연구 검증 | 긍정 | **Zero-Overhead Online Tile Planning for Expert-Parallel MoE Decoding** — 전문가 병렬 MoE 디코딩의 HBM 가중치 읽기 병목과 GPU 간 파이프라인 지연을 줄이기 위해 통신 전용 실행 유닛(EU) 분할과 2단계 push-then-pull 기반 온라인 타일 패킹(ECO)을 제안하고, 8~32 GPU 프로덕션 트레이스 평가에서 MoE 계층 지연시간을 최대 29.1% 줄였으며 실제 32-GPU SGLang 서빙에서 종단간 TPOT를 10.8~11.7% 단축(최대 516.7k tok/s)했다. | [arXiv](https://arxiv.org/abs/2612.16465v3) |
| 2026-12-10 | 2026-12-10 | 연구 검증 | 긍정 | **Latency Tolerant Integration of High-Bandwidth Flash for Capacity-Intensive LLM Inference on a Single GPU** — MoE 모델의 GPU HBM 용량 한계를 완화하기 위해 전문가 가중치를 고밀도 HBF에 저장하고 유휴 HBM 대역폭과 GPU 주도 카피 리스트·간섭 인지 스케줄링으로 HBM에 사전 이주하는 이종 메모리 아키텍처 HBFetch를 제안해, 단일 GPU에서 최대 5.8배 큰 모델을 초당 15~52토큰으로 서빙하며 PCIe 오프로딩 대비 평균 7.96배, 백엔드 프리페칭 대비 1.21배의 디코드 처리량 향상을 보고했다. | [arXiv](https://arxiv.org/abs/2612.17137v1) |
| 2026-12-11 | 2026-12-11 | 연구 검증 | 긍정 | **TAME: Training-Free Approximate Multiplier Error Compensation for Transformer Accelerators** — AI 가속기의 전력·지연 저감을 위한 정수 근사 곱셈기(AxM)의 누적 오차를 재학습 없이 폐형식 회귀로 보정하는 TAME을 제안해, Llama-2-7B를 RTX 4090에서 1.4시간 만에 정확도 손실 거의 없이 보정하고 시스톨릭 어레이 코어의 면적·지연·전력을 최대 24.0%, 19.8%, 34.9% 절감했다고 보고한다. | [arXiv](https://arxiv.org/abs/2612.18973v1) |
| 2026-12-12 | 2026-12-12 | 연구 검증 | 긍정 | **NexTron: Next-Generation Training Engine for Frontier Models** — 영속 모델 상태를 호스트 RAM에 두고 GPU HBM에는 연산 작업 집합만 유지하는 RAM 중심 학습 엔진 NexTron을 구현해, 8~224개 H100과 8개 AMD MI325X·H200 환경의 14개 모델(4B~2.8T)에서 최대 54.9% MFU(BF16), Megatron·ZeRO-3 대비 1.13~21.4배의 GPU당 처리량과 2.8T 모델 100만 토큰 문맥 학습을 실증했다고 보고한다. | [arXiv](https://arxiv.org/abs/2612.20313v1) |
| 2026-12-14 | 2026-12-14 | 연구 검증 | 긍정 | **MOCHA: Modeling and Optimization of Carbon for Hybrid-Bonded LLM Accelerators** — 하이브리드 본딩 기반 LLM 가속기의 제조(내재 탄소)와 프리필·디코드 단계별 운용 전력을 함께 평가하는 전주기 탄소 모델링 프레임워크 MOCHA를 제안하고, 동일 적층 공정 기준 3D 칩렛 설계가 단일 다이 대비 내재 탄소를 최대 39.8% 줄이며 아키텍처 최적화로 총 탄소 지연 곱(tCDP)을 단문 1.53배, 장문 5.28배 개선함을 모델 평가로 보였다. | [arXiv](https://arxiv.org/abs/2612.22383v1) |
| 2026-12-15 | 2026-12-15 | 연구 검증 | 긍정 | **CoPI: Efficient Near-State Replay for Speculative Decoding with Linear Attention** — 선형 어텐션 기반 추측 디코딩의 상태 복원 메모리·연산 병목을 줄이기 위해 HBM 내부 순환 상태 인접 위치에서 업데이트를 재생하는 PIM 아키텍처 CoPI를 제안했으며, 3개 모델군 대상 트레이스 기반 시뮬레이션에서 GPU 재생 대비 선형 블록 최대 14.0%, 검증 단계 최대 22.6%의 속도 향상을 예측했다. | [arXiv](https://arxiv.org/abs/2612.23679v2) |
| 2026-12-16 | 2026-12-16 | 연구 검증 | 긍정 | **PD Next: Reconciling Prefill and Decode for High-Goodput Sparse-Attention MoE Serving** — 장문맥 다중 턴 에이전트 워크로드에서 MoE 가중치와 KV 캐시의 HBM 용량 경합이 FLOPs보다 핵심 병목임을 분석하고, 통합 KV 풀과 CUDA Graph 경계 선점형 전문가 공유를 결합한 PD Next를 8-GPU NVLink 노드에서 검증해 744B·1.6T 모델 기준 기존 1P1D·DP8·AFD 대비 1.73~6.74배의 유효 처리량 향상을 달성했다. | [arXiv](https://arxiv.org/abs/2612.26609v1) |
| 2026-12-16 | 2026-12-16 | 연구 검증 | 긍정 | **Yield-Aware I/O Planning for Hybrid-Bonded Chiplets** — 3D 적층 칩렛의 하이브리드 본딩에서 ESD 위험, 다이 가장자리 결함, 기계적 응력을 통합한 수율 모델을 구축해 본딩 결함의 패드 위치 의존성을 규명하고, I/O 핀 배치 최적화 프레임워크로 예제 시스템에서 무작위 범프 배치 대비 최대 19.9%p의 수율 개선을 제시했다. | [arXiv](https://arxiv.org/abs/2612.27558v1) |
| 2026-12-16 | 2026-12-16 | 연구 검증 | 긍정 | **Phase-MoE: A Co-Design to Bound the Expert Explosion in Block Diffusion Language Models** — 블록 확산 언어모델(BDLM)의 MoE 디코딩에서 발생하는 HBM 대역폭 병목(Expert Explosion)을 디노이징 단계 기반 라우팅 제약과 스케줄링 공동 설계(Phase-MoE)로 완화해, Top-128 기준 활성 전문가 수를 44.9%, MoE 커널 지연시간을 31.8% 줄이고 종단간 처리량을 7.3%(동일 체크포인트 대비 12.8%) 높였다고 보고한다. | [arXiv](https://arxiv.org/abs/2612.27657v1) |

## 데이터 공백과 한계

- 연구 검증: 순신호 47.62점으로 단계 통과 기준에 미달합니다.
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
