# Research-to-Market Radar — 로봇·자동화·자율주행

- 기준일: `2026-12-27`
- 현재 단계: **초기 관찰** (`emerging`)
- 체인 성숙도: **10.78/100**
- 근거 확신도: **15.31/100**
- 핵심 가설: 월드모델·VLA·범용 로봇 학습의 반복 가능한 성능 개선이 센서·액추에이터·제조 자동화 수요로 전달되는지 추적한다.

> 이 점수는 근거 체인의 성숙도와 상장사 연결 강도를 나타낼 뿐, 기대수익률·적정가치·매수 추천이 아닙니다.

## 단계별 판정

| 단계 | 점수 | 확신도 | 근거 | 독립 출처 | 판정 |
|---|---:|---:|---:|---:|---|
| 연구 검증 | 43.12 | 61.25 | 12 | 1 | 미통과 |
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
| 2026-12-24 | 2026-12-24 | 연구 검증 | 긍정 | **SuTaR: Surrogate-Guided Tactile Residual Learning for Vision-Language-Action Models** — 동결된 사전학습 촉각 인코더와 경량 어댑터를 대리 모델 기반 잔차 감독(SuTaR)으로 사후 학습해 VLA에 통합함으로써, UniVTAC 6개 시뮬레이션 과제에서 GR00T 72.0%(+24.7%p)·SmolVLA 69.0%(+41.8%p)를 달성했고, 실제 로봇 3개 과제에서도 평균 62.7% 성공률로 대리 감독 없는 촉각 잔차(49.3%) 및 GR00T(26.7%)를 상회했다. | [arXiv](https://arxiv.org/abs/2612.40558v1) |
| 2026-12-24 | 2026-12-24 | 연구 검증 | 긍정 | **EquiKey: Object-Centric SE(3)-Equivariant Keypose Guidance for One-Shot VLA Adaptation** — 객체 중심 SE(3)-등변 키포즈 예측기(EQUIKEY)와 동결된 키포즈 조건부 VLA(EQUIKEY-VLA)를 결합한 계층 프레임워크가 RoboTwin 2.0 원샷 OOD 10개 과제에서 77.1%(Easy)·76.9%(Hard) 성공률(최강 VLA 베이스라인 대비 42.5%·44.6% 향상)을 기록했고, 실제 로봇 원샷 Task-OOD 실험에서도 73.3% 성공률로 최강 베이스라인(18.3%)을 크게 상회했다. | [arXiv](https://arxiv.org/abs/2612.40587v1) |
| 2026-12-24 | 2026-12-24 | 연구 검증 | 긍정 | **GRAM: Geometric Relational Action Model for Robotic Manipulation** — 미래 시각 목표 조건부 VLA가 기하 정보를 추가해도 시각적 지름길 학습으로 공간 일반화가 제한됨을 지적하고, 기하 지각·관계 모델링·행동 제안을 통합한 GRAM을 제안하여 RoboCasa GR1 Tabletop·OOD 변형·신규 RoboCasa-Geom 벤치마크와 실제 IRON 휴머노이드 로봇 실험에서 우수한 공간 추론 성능을 달성했다고 보고한다. | [arXiv](https://arxiv.org/abs/2612.40603v1) |
| 2026-12-24 | 2026-12-24 | 연구 검증 | 긍정 | **Auriga-Atom: Hierarchical Composition of Deliberative Planners and Action Models for Bimanual Manipulation** — 동결된 System 2 시각-언어 플래너와 System 1 양팔 원자 행동 모델(Auriga-Atom)을 계층 결합한 시뮬레이션 스택이 12개 행동 모델 벤치마크(RoboAtomic)에서 45.97점으로 1위(WALL-OSS 38.95점)를 기록했고, 16개 RoboDojo 과제(시스템당 800 에피소드)에서 System 2 단독(49.5%) 대비 52.3% 완료율과 총 토큰 14.1% 절감을 달성했으며, 상위 플래너 교체 시 재학습 없이 88.9%(N=45)로 향상되었다. | [arXiv](https://arxiv.org/abs/2612.40608v1) |
| 2026-12-24 | 2026-12-24 | 연구 검증 | 긍정 | **R3M-WAM: Rethinking End-to-End Memory Supervision for History-Dependent Robotic Manipulation** — 행동 디노이징 목표만으로는 이력 의존적 조작의 메모리 학습 신호가 부족하다는 문제의식 아래, 사전학습 VLA·WAM에 고정 크기 순환 상태와 잠재 행동·미래 특징 예측 보조 감독을 추가하는 R3M-WAM을 제안했으며, 저자들은 시뮬레이션과 실제 로봇 실험에서 기억 의존적 의사결정·조작의 강한 성능을 확인했다고 보고한다. | [arXiv](https://arxiv.org/abs/2612.40741v1) |
| 2026-12-24 | 2026-12-24 | 연구 검증 | 긍정 | **ORIGIN-0: Embracing Action-Centric Physical AI Pretraining** — 저자들은 픽셀 생성 없이 잠재 공간 다음 상태 예측과 행동 디코딩을 통합한 1B 파라미터 규모의 액션 중심 물리 AI 파운데이션 모델 ORIGIN-0(World Transformer 백본)을 주행·조작·내비게이션·1인칭 데이터 28,000시간으로 단일 단계 사전학습했으며, 자율주행 및 체화 AI 다중 도메인 벤치마크에서 프런티어급 성능을 달성했다고 주장한다. | [arXiv](https://arxiv.org/abs/2612.40796v1) |
| 2026-12-24 | 2026-12-24 | 연구 검증 | 긍정 | **SplatWorlds: Scaling Visual Environment Diversity with 3D Gaussian Splatting World Model for Generalizable Robot Manipulation** — 정적 3D 가우시안 스플래팅(3DGS) 환경과 물리 기반 상호작용 시드를 분리·재조합하는 월드모델 데이터 엔진 SplatWorlds가 단일 H20 GPU에서 샘플당 3.2초(Cosmos 3 대비 2,076.8배 한계 속도 향상)로 데이터를 생성해, π_{0.5} 정책의 미학습 환경 벤치마크 성공률을 82.7%(RoboSplat 최고 72.4%)로 높이고 소량 실제 데이터 결합 시 실제 로봇 성공률을 72.2%에서 91.1%로 개선했다. | [arXiv](https://arxiv.org/abs/2612.40948v1) |
| 2026-12-24 | 2026-12-24 | 연구 검증 | 긍정 | **$η_0$: On the Emergence of Robot Use Capabilities in Agentic Models** — 27B 에이전틱 로봇 제어 모델 η_0가 시뮬레이션 궤적(38개 LIBERO 과제 2,083개)만의 미세조정으로 24개 RoboCasa 과제 성공률을 25.0%에서 50.4%로 높이고 실제 Franka 로봇 5/5회 이동 물체 조작에 성공했으며, 실·가상 혼합 학습 모델은 Franka 29/30회 성공, 미학습 Piper 양팔 플랫폼 제어 및 LIBERO-Pro 과제 변경 시 81.0% 성공률(기존 3개 VLA 공개 수치 0.0~0.8%)을 달성했다. | [arXiv](https://arxiv.org/abs/2612.40976v1) |
| 2026-12-24 | 2026-12-24 | 연구 검증 | 중립 | **WSP4VLA: Cross-Task Generalization in Weight Space Programming for Vision-Language-Action Models** — LLM이 작성한 가중치 편집 프로그램으로 VLA(SmolVLA, X-VLA)의 단일 시각 투영층을 수정한 결과, 카메라 회전에서 타 과제 업데이트 직접 재사용은 성공률이 59.6%에서 58.0%로 하락했으나 과제별 이미지 적용 시 77.7%로 상승했고, 시각 변화당 공동 편집은 보정 이미지 없는 과제 8개 설정 중 7개에서 성능을 개선했으나 그중 3개에서 정상 이미지 성공률이 떨어졌다. | [arXiv](https://arxiv.org/abs/2612.41035v1) |
| 2026-12-24 | 2026-12-24 | 연구 검증 | 긍정 | **MF-OPD: On-Policy Distillation for Multi-Task Flow VLAs** — 플로우 기반 VLA의 다중 과제 사후 학습을 위해 확률적 플로우 샘플링, 오프라인 관측 버퍼, 교사 신뢰도 가중치를 결합한 온-폴리시 증류 프레임워크 MF-OPD가 기존 사후 학습 베이스라인 대비 시뮬레이션에서 평균 19.3%, 실제 로봇 과제에서 평균 36.7%의 성능 향상을 달성했다. | [arXiv](https://arxiv.org/abs/2612.41128v1) |
| 2026-12-24 | 2026-12-24 | 연구 검증 | 긍정 | **Self-Evolving Agentic Verification of Driving VLAs via Action-Level Prior Corrections** — 자율주행 VLA 정책(SimLingo, ORION)을 제한된 폐루프 시뮬레이션 예산(144회 요청)으로 검증하는 에이전트 TestDrive가 행동 수준 사전 확률 보정 학습을 통해 B2D-VerQA-192·CVC-VerQA-50 벤치마크에서 최강 베이스라인 대비 단일 세션 정확도를 2.6~6.2%p, 연속 검증 초기 정확도를 각각 9.2%p·16.8%p 높였다. | [arXiv](https://arxiv.org/abs/2612.41273v1) |
| 2026-12-24 | 2026-12-24 | 연구 검증 | 긍정 | **WAM Beats VLA on Most Tasks in a Controlled Comparison** — 동일한 638M 플로우 매칭 액션 엑스퍼트와 데이터·학습 일정을 통제한 비교에서, 학습 시 미래 비디오 프레임 예측을 활용한 월드 액션 모델(W-WAM)이 VLA(Q-VLA)보다 LIBERO·RoboTwin·RoboCasa 114개 과제 중 62개에서 우세(20개 동률)했고, 교란 환경(LIBERO-Plus 29/40, LIBERO-Pro 32/40) 및 실제 로봇 4개 과제(표준 78% 대 72%, 방해물 40% 대 26.67%)와 데이터 2배 확장(60.25%→64.92% 대 57.25%→51.50%)에서도 일관된 성능 우위를 보였다. | [arXiv](https://arxiv.org/abs/2612.41454v1) |

## 데이터 공백과 한계

- 연구 검증: 순신호 43.12점으로 단계 통과 기준에 미달합니다.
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
