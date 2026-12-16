# Research-to-Market Radar — 로봇·자동화·자율주행

- 기준일: `2026-12-13`
- 현재 단계: **초기 관찰** (`emerging`)
- 체인 성숙도: **7.03/100**
- 근거 확신도: **14.11/100**
- 핵심 가설: 월드모델·VLA·범용 로봇 학습의 반복 가능한 성능 개선이 센서·액추에이터·제조 자동화 수요로 전달되는지 추적한다.

> 이 점수는 근거 체인의 성숙도와 상장사 연결 강도를 나타낼 뿐, 기대수익률·적정가치·매수 추천이 아닙니다.

## 단계별 판정

| 단계 | 점수 | 확신도 | 근거 | 독립 출처 | 판정 |
|---|---:|---:|---:|---:|---|
| 연구 검증 | 28.12 | 56.43 | 12 | 1 | 미통과 |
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
| 2026-12-10 | 2026-12-10 | 연구 검증 | 긍정 | **GeoRefiner: Geometry-Conditioned Plug-and-Play Action Refinement for Vision-Language-Action Models** — GeoRefiner는 기반 VLA 백본에 독립적인 플러그인 형태로 과제 관련 3D 기하 특징을 활용해 추론 시점의 잔여 행동 보정을 수행하며, 다수의 벤치마크와 다양한 기반 VLA 모델에서 적은 추가 학습만으로 일관된 성능 향상을 달성했다고 주장한다. | [arXiv](https://arxiv.org/abs/2612.16438v1) |
| 2026-12-10 | 2026-12-10 | 연구 검증 | 긍정 | **FocalRoute: Where to Focus, What to Preserve for Visual Token Compression in Vision-Language-Action Models** — FocalRoute는 과제 조건부 시각 토큰 선택기와 집계기를 결합해 다중 카메라 시점의 시각 예산을 동적으로 재배분함으로써, LIBERO에서 pi_0.5에 64·128개 시각 토큰만 사용해 각각 95.60%와 97.05% 성공률을 유지하고 NVIDIA RTX 4090 종단간 추론 지연을 27.39ms(512토큰)에서 15.57ms(1.76배) 및 16.76ms(1.63배)로 단축했다고 보고한다. | [arXiv](https://arxiv.org/abs/2612.16444v1) |
| 2026-12-10 | 2026-12-10 | 연구 검증 | 중립 | **Brain-VPA: A Unified Eight-Part Cortico-Cerebellar Architecture for Multi-Rate Embodied Control** — Brain-VPA는 단일체 VLA의 엣지 메모리 대역폭 병목(68 GB/s 모듈에서 3B FP16 디코더 4토큰 최소 353ms)을 지적하고, 2천만 파라미터 미만 잠재 예측기 기반 VPA를 중심으로 한 8부분 다중 속도 피질-소뇌 제어 아키텍처와 오프라인 통합·자원 제약 제어기 및 사전등록 평가 프로토콜을 제안한다. | [arXiv](https://arxiv.org/abs/2612.16461v1) |
| 2026-12-10 | 2026-12-10 | 연구 검증 | 긍정 | **REUSE: REgrasping for USE in Task-Conditioned In-Hand Manipulation** — REUSE는 VLM 기반 파지 적합성 판단과 VLA로 증류된 손안 재파지 정책을 결합해 3종 도구 시뮬레이션 벤치마크에서 망치·연필 사용 성공률을 직접 사용 대비 50.2%→99.7% 및 46.7%→89.7%(VLA 단독 실행 시 97.0%, 75.9%)로 높였으며, 미세조정 플래너가 범용 멀티모달 모델(28.9%)보다 높은 77.1%의 판단 정확도를 보였다고 보고한다. | [arXiv](https://arxiv.org/abs/2612.16579v1) |
| 2026-12-10 | 2026-12-10 | 연구 검증 | 부정 | **PhAIL: Real-Robot Policy Benchmarking from First Principles** — 289개 DROID 과제에서 3,800회 실제 로봇 시행을 수행한 PhAIL 벤치마크는 영상·월드 행동 모델(61~68%)이 표준 VLA(37~52%)를 상회하고 제로샷 GPT-6.2 Astra가 81.1%를 기록했으나, 모든 자율 패러다임이 다단계 과제에서 37% 이하(인간 원격조작 95.6%)에 머물며 공개 시뮬레이터 리더보드와 실제 물리 순위 간 상관이 낮음(Kendall tau 0.42~0.50)을 실증한다. | [arXiv](https://arxiv.org/abs/2612.16633v1) |
| 2026-12-10 | 2026-12-10 | 연구 검증 | 긍정 | **Learn, Then Edit: LLM-Agent Weight-Space Programming for Continual VLA Learning** — ALTER는 LoRA 미세조정 후 LLM 에이전트(GPT-6 Astra)가 가중치 공간 편집 프로그램을 작성해 신규 과제 입력에서만 업데이트를 활성화하도록 함으로써, pi_0.5와 LIBERO-PRO 객체 교체 과제에서 기존 과제 망각을 88~94% 줄이고 고정 편집 프로그램이 EWC·O-LoRA·InfLoRA 대비 기존 과제 성공률을 30~58%p 더 유지한다고 보고한다. | [arXiv](https://arxiv.org/abs/2612.16706v1) |
| 2026-12-10 | 2026-12-10 | 연구 검증 | 긍정 | **MiDiVLA: Pretraining Vision-Language-Action Models with Multi-Scale Decoupled Latent Actions from Internet Videos** — MiDiVLA는 비라벨 인터넷 영상에서 다중 스케일 분리 동역학 모델링으로 잠재 행동을 추출해 VLA 사전학습에 활용함으로써 원격조작 데이터 의존도를 낮추고, EgoDex 사전학습 적용 시 SimplerEnv 평균 성공률을 52.1%에서 64.6%로, 실제 Franka 4개 조작 과제 성공률을 38.7%에서 61.7%로 개선했다고 보고한다. | [arXiv](https://arxiv.org/abs/2612.16918v1) |
| 2026-12-10 | 2026-12-10 | 연구 검증 | 긍정 | **DoS-VLA: Distilling Optimized Safety Policies into Vision-Language-Action Models** — DoS-VLA는 제어 장벽 함수 기반 안전 교사 정책을 이벤트 인식 플로우 매칭으로 VLA 학생 모델에 증류해 온라인 최적화나 특권 기하 정보 없이도 안전한 조작을 수행하도록 했으며, SafeLIBERO 32개 설정에서 66.94%의 안전 성공률(균일 샘플링 64.50%, 적응형 교사 64.25%)과 81.00%의 과제 성공률을 달성했다고 보고한다. | [arXiv](https://arxiv.org/abs/2612.17024v1) |
| 2026-12-10 | 2026-12-10 | 연구 검증 | 중립 | **From My Robot to Yours: Turning Local Experience into Transferable Robot Skills** — 오픈소스 로봇 스킬 공유 플랫폼 OpenSauce는 플랫폼 독립적 과제 스킬과 환경 MCP를 분리해 가중치 재학습 없이 8개 시뮬레이터와 2개 실제 로봇에서 심투리얼(30.0%→89.4%)·리얼투리얼(30.0%→94.4%) 전이 성공률을 높였으며, 비교 대상 VLA·WAM 대비 교차 플랫폼 전이(100% 대 최대 61.3%)와 장면 섭동 일반화(83.3% 대 최대 70.7%)에서 우위와 100배 이상 낮은 적응 비용($0.88 대 $192)을 보였다고 보고한다. | [arXiv](https://arxiv.org/abs/2612.17072v1) |
| 2026-12-10 | 2026-12-10 | 연구 검증 | 긍정 | **Real-Time VLAs with World Model Foresight** — WM4VLA는 실행 시점의 관측을 직접 예측하는 호라이즌 조건부 월드모델과 가속 기법을 결합해 NVIDIA RTX 4090에서 월드모델 지연을 4.18초에서 31.3ms로 단축했으며, Kinetix·Meta-World 시뮬레이션과 실제 동적 컨베이어 피킹 과제에서 비동기 VLA 기준선 대비 우수한 실시간 제어 성능을 보였다고 보고한다. | [arXiv](https://arxiv.org/abs/2612.17132v1) |
| 2026-12-10 | 2026-12-10 | 연구 검증 | 긍정 | **PyRUA-Coder 1.0: Towards a Real-Time Open-World Robot-Use Agent** — 시뮬레이션만으로 학습된 27B 코드 기반 로봇 에이전트 PyRUA-Coder 1.0은 잔여 문맥 추론(RCR)을 통해 5개 시뮬레이션 벤치마크에서 동급 추론 에이전트 대비 토큰 사용량을 18~45배 줄이고 턴당 약 1초 추론을 달성했으며, RoboTwin 2.0에서 57.1% 성공률로 비교 대상 VLA·WAM 최고치의 3.8배를 기록하고 미경험 실제 양팔 로봇에서도 제로샷 실시간 구동이 가능함을 보고한다. | [arXiv](https://arxiv.org/abs/2612.17172v1) |
| 2026-12-10 | 2026-12-10 | 연구 검증 | 긍정 | **Warp Your View, Rethink Your Action: Geometry-Predictive VLA for Fine-Grained UAV Navigation** — WarpGeo-VLA는 현재 깊이 추정과 VLA 동작 제안을 이용한 미래 시점 워핑·기하 예측을 결합해 언어 기반 UAV 항법 성능을 개선했으며, UAV-Flow-Sim에서 전체 성공률 83.88%(평균 82.34%)로 WorldVLN 대비 각각 5.86 및 8.96%p, IndoorUAV-VLA에서 성공률 61.13%와 NDTW 21.28%로 각각 19.37 및 7.80p 향상을 보고한다. | [arXiv](https://arxiv.org/abs/2612.17206v1) |

## 데이터 공백과 한계

- 연구 검증: 순신호 28.12점으로 단계 통과 기준에 미달합니다.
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
