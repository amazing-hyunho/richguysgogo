# Research-to-Market Radar — 로봇·자동화·자율주행

- 기준일: `2026-12-20`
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
| 2026-12-17 | 2026-12-17 | 연구 검증 | 중립 | **KART: Key-Value Adapter for Rig Transfer to Generalize a Driving VLA Across Vehicle Platforms** — 자율주행 VLA(Alpamayo 2 Edge)는 카메라 리그 변경만으로 검증 장면 점수가 승용차 0.953에서 트럭 0.775·버스 0.698로 급락하며 재투영·지도 미세조정으로도 폐루프 개선에 실패했으나, 410만 파라미터 키-값 어댑터 KART 적용 시 트럭 시험 점수가 0.670에서 0.732로(과실 충돌률 0.144→0.096), 미학습 버스 리그는 0.657에서 0.710으로 개선되고 실제 승용차 변위 오차도 14% 감소했다고 보고함. | [arXiv](https://arxiv.org/abs/2612.28003v1) |
| 2026-12-17 | 2026-12-17 | 연구 검증 | 긍정 | **Dependency-guided Partitioning and Scheduling for Accelerating Vision-Language-Action Inference** — 계산 근사 없이 데이터플로우 의존성 분석으로 재사용 가능 서브그래프를 분할·병렬 스케줄링하는 VLA-DPS가 LIBERO와 DROID 평가에서 GR00T-N1.6 1.82배, GR00T-N1.7 1.73배, π0.5 1.45배의 평균 추론 가속을 달성했다고 보고함. | [arXiv](https://arxiv.org/abs/2612.28082v1) |
| 2026-12-17 | 2026-12-17 | 연구 검증 | 긍정 | **GrimoDex: How Far Can Robot-Use Agents Reach in Cross-Embodiment Dexterous Manipulation?** — 물리 지식과 촉각 피드백을 결합한 코드 기반 로봇 에이전트 GrimoDex가 Bench2Dex의 26개 양팔 접촉 조작 과제와 12개 팔-손 구성에서 80.3% 성공률로 기존 VLA·WAM·RUA를 모두 상회하며, 테스트 시 시연이나 언어모델 호출 없이 독립 프로그램으로 실행된다고 보고함. | [arXiv](https://arxiv.org/abs/2612.28344v1) |
| 2026-12-17 | 2026-12-17 | 연구 검증 | 긍정 | **One Space, Dynamically Many Detectors: OOD and Few-Shot Detection of Adversarial Inputs to VLA Policies, Toward Self-Evolving Robot Defenses** — VLA 정책의 내부 활성화 공간에서 OOD 탐지와 소수샷 공격 방향 은행을 결합해 적대적 패치·악성 지시·백도어 트리거 등을 실행 지연 없이 82~97% 탐지율로 식별하는 방어 프레임워크를 제시하고 평가했다고 보고함. | [arXiv](https://arxiv.org/abs/2612.28459v1) |
| 2026-12-17 | 2026-12-17 | 연구 검증 | 긍정 | **Graph2Act-VLA: Enhancing Long-Horizon Manipulation with Object-Centric Graph Representations of Stage Goals** — 중간 목표를 객체 중심 상태 그래프로 표현하고 3D 거친 경로점을 통해 세밀한 행동을 생성하는 Graph2Act-VLA가 7개 시뮬레이션 과제 평균 62.4%(최강 기준선 대비 +9.7%p), 4개 장기 실제 로봇 과제 평균 73.5%(+22.5%p)의 성공률을 달성했다고 보고함. | [arXiv](https://arxiv.org/abs/2612.28606v1) |
| 2026-12-17 | 2026-12-17 | 연구 검증 | 긍정 | **SOFT-VLA: Vision-Language-Action Policy for Proprioception-free Soft Robot Control and Continual Manipulation** — 고유수용 센서나 명시적 로봇 모델 없이 시각·목표·이전 압력 명령만으로 공압 변화를 예측하는 경량 VLA 정책 SOFT-VLA가 MuJoCo 시뮬레이션에서 6개 형상 궤적 추적 평균 오차 1.60mm와 3개 물체 연속 집기-놓기 정확도 83.3%를 기록해 Diffusion Policy·RDT를 상회했다고 보고함. | [arXiv](https://arxiv.org/abs/2612.28667v1) |
| 2026-12-17 | 2026-12-17 | 연구 검증 | 긍정 | **Native-RUA: Learning to Use Robots Beyond Action Policies** — RGB 영상과 로봇 상태에서 실행 가능한 Python 하위목표를 생성하고 보정된 카메라 기하로 3D 앵커를 계산하는 오픈웨이트 VLM 기반 로봇 에이전트 Native-RUA-9B가 RoboDojo 51.3%, 무작위화 RoboTwin 2.0 55.6%, LIBERO 계열 평균 84.4% 성공률을 달성하고 실제 양팔 하드웨어 시연으로 런타임 구동을 확인했다고 보고함. | [arXiv](https://arxiv.org/abs/2612.28879v1) |
| 2026-12-17 | 2026-12-17 | 연구 검증 | 긍정 | **ForceLab: A Benchmark for Exploring Force Integration in Contact-Rich Manipulation** — 접촉 중심 조작 8개 과제 시뮬레이션 벤치마크 ForceLab에서 다단계 힘/토크 입력을 통합하면 단일 단계 대비 평균 성공률이 11.50%p 오르고, Diffusion Policy와 VLA 모델 GR00T N1.7의 평균 성공률이 무힘 기준선 대비 각각 24.38%p, 23.50%p 향상되었다고 보고함. | [arXiv](https://arxiv.org/abs/2612.28978v1) |
| 2026-12-17 | 2026-12-17 | 연구 검증 | 긍정 | **DirectAct: Action Experts Can Just Predict the Action Chunk without Denoising** — 반복적 디노이징 없이 단일 순전파로 행동 청크를 직접 예측하는 DirectAct가 Fast-WAM(RoboTwin)과 π0.5 기반 VLA(LIBERO)에서 10단계 플로우 매칭 대비 0.25~0.5%p 이내 격차를 유지하면서 행동 전문가 속도를 7.74~9.47배(전체 정책 1.19~1.98배) 높였고, 실제 Franka 4개 과제에서도 유사한 성공률을 보였다고 보고함. | [arXiv](https://arxiv.org/abs/2612.29037v1) |
| 2026-12-17 | 2026-12-17 | 연구 검증 | 긍정 | **URA: Universal Real-World Adaptation for Humanoid Motion Tracking in Minutes** — 61개 휴머노이드로 사전학습한 월드모델(WAV)을 5~10분의 실제 롤아웃으로 보정하는 URA가 정상 및 노후 Unitree-G1의 12개 조건 모두에서 전역 추적 오차를 5~21% 줄이고, 댄스 특화 트래커는 4분 보정으로 오차를 69% 감소시켰다고 보고함. | [arXiv](https://arxiv.org/abs/2612.29055v1) |
| 2026-12-17 | 2026-12-17 | 연구 검증 | 긍정 | **Imitative Autonomous Play for Robotic World Model Data Collection** — 소량의 인간 원격조작 플레이 데이터로 행동 복제 기반 자율 플레이 정책(IAP)을 학습해 로봇 월드모델 학습 데이터를 수집하면, 원격조작 데이터 대비 인간 개입을 줄이면서 효율적인 데이터 수집 경로를 제공할 수 있다고 보고함. | [arXiv](https://arxiv.org/abs/2612.29261v1) |
| 2026-12-17 | 2026-12-17 | 연구 검증 | 긍정 | **EgoCraft: A Recipe for Turning Human Experience into Robot Skills** — 10만 시간 이상의 1인칭 인간 영상을 시각 역학·VQA·행동 궤적으로 자동 가공해 사전학습한 VLA 모델 EgoCraft가 RoboCasa365 평균 성공률 58.56%, RoboCasa GR1 Tabletop 87.08%를 달성했으며 시뮬레이션과 실제 로봇 평가에서 효과를 보였다고 보고함. | [arXiv](https://arxiv.org/abs/2612.29351v1) |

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
