# Research-to-Market Radar — AI·반도체·데이터센터

- 기준일: `2026-12-27`
- 현재 단계: **초기 관찰** (`emerging`)
- 체인 성숙도: **9.63/100**
- 근거 확신도: **15.31/100**
- 핵심 가설: AI 연산 수요의 성능 개선과 비용 하락이 메모리·패키징·전력·냉각 병목으로 전달되는지 추적한다.

> 이 점수는 근거 체인의 성숙도와 상장사 연결 강도를 나타낼 뿐, 기대수익률·적정가치·매수 추천이 아닙니다.

## 단계별 판정

| 단계 | 점수 | 확신도 | 근거 | 독립 출처 | 판정 |
|---|---:|---:|---:|---:|---|
| 연구 검증 | 38.52 | 61.25 | 11 | 1 | 미통과 |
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
| 2026-12-19 | 2026-12-19 | 연구 검증 | 긍정 | **Verti-Channel HBM for Thermal and Datapath Locality in 3D Memory-on-Processor Stack** — 3D 프로세서 상부 HBM4 적층의 발열과 데이터패스 병목을 완화하기 위해 연산 유닛 직상에 국소 TSV 배열을 둔 수직 채널 구조(VC-HBM)를 제안해, 중앙집중 TSV 평면 HBM 대비 최대 DRAM 온도를 FLAME-MoE에서 27.5°C, Llama-3.1에서 22.6°C 낮추고 105°C 상한 내 부하 수용량 1.28배, 리프레시 최대 49.4%·메모리 에너지 9.8% 절감, KV 스캔 처리율 5.4배를 보고했다. | [arXiv](https://arxiv.org/abs/2612.32492v1) |
| 2026-12-20 | 2026-12-20 | 연구 검증 | 긍정 | **Same Answer, Different Path: Tolerance-Free, Single-Device Oracles for Silent Data Corruption on AI Accelerators** — A100·H100·L40S GPU에서 출력 비트를 바꾸지 않는 입력 변환을 단일 장치 오라클로 검증해 12,810건의 보류 테스트와 865,280건의 신규 테스트에서 오탐 없이 동작했으며, 라이브러리 커널 기계어 결함 주입 실험에서 단순 재실행이 놓친 오염 출력의 4분의 3과 21개 명령어 수준 결함 시나리오 전부를 탐지했다. | [arXiv](https://arxiv.org/abs/2612.32694v1) |
| 2026-12-20 | 2026-12-20 | 연구 검증 | 긍정 | **Understanding the "Recursive" in Recursive Self-Improvement: Lessons from Automated Kernel Optimization** — AI 가속기 커널 최적화에 2중 루프 재귀적 자기개선(RSI-Kernel)을 적용해 약 1,600만 토큰의 초기 정책 학습 후 4비트 가중치 행렬곱에서 2.42~2.60배 기하평균 가속을 달성했고, 실제 서빙 워크로드의 Kimi Delta Attention(KDA) 단독 연산자를 1.53배, 전체 모델 KDA 코어를 1.41~1.51배 가속했다고 보고했다. | [arXiv](https://arxiv.org/abs/2612.33075v1) |
| 2026-12-20 | 2026-12-20 | 연구 검증 | 중립 | **Bit-Level Characterization of Matrix Arithmetic in Google TPUs and AWS Trainium3** — Google TPU v5e·v6e·v7과 AWS Trainium3 실장치를 수치 프로빙해 BF16·FP8 행렬 연산 마이크로아키텍처를 비트 단위로 규명했으며, BF16은 Blackwell 계열 대비 FLOP당 면적이 1.6~3.1배지만 퍼플렉서티 영향이 0.05% 이내인 반면, FP8에서는 TPU v7의 9비트 누산이 GPT-2 퍼플렉서티를 2.2% 높이고 Trainium3는 정확도를 유지하되 FLOP당 면적 2.1배·에너지 1.7배를 요구함을 보였다. | [arXiv](https://arxiv.org/abs/2612.33741v1) |
| 2026-12-21 | 2026-12-21 | 연구 검증 | 긍정 | **From Design Automation to Research Automation: A Thermal Modeling Case Study in Advanced Packaging** — 첨단 패키징·칩렛 설계용 열 대리 모델 연구를 AI 에이전트에 위임하는 ThermArena를 제안해 21회 자율 실행과 3,000개 보류 온도장 평가에서 인간 설계 기준선 9종 대비 중앙값 RMSE 27.0% 및 피크 온도 오차 53.0%를 줄였고, 14개 레시피가 배치·소재 변화 과제에서도 최강 기준선을 능가했으며 코드·로그·가중치를 공개했다. | [arXiv](https://arxiv.org/abs/2612.34105v1) |
| 2026-12-21 | 2026-12-21 | 연구 검증 | 중립 | **A System-Level Typed-Graph Environment for Traceable Cycle-Level Co-Design of Heterogeneous AI Accelerators** — 이기종 AI 가속기의 시스템 수준 공동설계를 위한 타입 그래프 기반 시뮬레이션 환경 STAGE를 제안해 47개 구성에서 Timeloop·Accelergy·BookSim2 결과를 재현했으며, 광전자 사례 연구에서 변환·큐잉·인터페이스 비용을 반영하면 국소 데이터패스 고속화가 전송 완료 시간이나 인터커넥트 에너지 절감으로 직결되지 않음을 보였다. | [arXiv](https://arxiv.org/abs/2612.34402v1) |
| 2026-12-21 | 2026-12-21 | 연구 검증 | 긍정 | **Multi-Stage Approximate Top-k Selection with Hardware-Aware Optimizer on Vector Processors** — RAG 및 장문 희소 어텐션에서 AI 가속기 벡터 유닛 병목이 되는 top-k 선택을 완화하기 위해 다단계 근사 알고리즘과 레지스터 스트리밍 융합 데이터플로우를 제안해, Google TPU v6e(재현율 90%)에서 정확 방식 대비 8.1~125배, 2단계 근사 대비 2.7~8.8배, Ara2에서 정확 방식 대비 2.4~30배 가속을 달성했다. | [arXiv](https://arxiv.org/abs/2612.34744v1) |
| 2026-12-22 | 2026-12-22 | 연구 검증 | 긍정 | **ARTISAN: Unlocking LLM Kernel Optimization on Hardware Agents Have Yet to Master** — 소수의 전문가 커널과 에이전트 간 차이를 활용해 가중치 갱신 없이 하드웨어 특화 최적화 지식을 습득하는 ARTISAN을 제안하고, 미학습 Trainium 2 커널 40개에서 학술 기준선 대비 1.16~3.43배, Trainium 2·3 벤더 컴파일러 대비 각각 1.58배·1.71배 속도 향상을 실측했으며 Tenstorrent Wormhole·Blackhole에도 적용했다. | [arXiv](https://arxiv.org/abs/2612.36066v1) |
| 2026-12-22 | 2026-12-22 | 연구 검증 | 긍정 | **VG-HBM: A Variable-Granularity High Bandwidth Memory for Heterogeneous Spatial Locality** — LLM 가중치의 순차 접근과 희소 어텐션 KV 캐시의 불규칙 접근을 함께 처리하도록 128B~4KB 가변 전송 단위를 지원하는 VG-HBM 아키텍처를 제안해, DeepSeek-V3.2·Llama 4 평가에서 HBM4 기준선 대비 디코드 성능 8.7~14.1% 향상, 동등한 메모리 에너지, 0.1% 미만 로직 다이 면적 오버헤드를 보고했다. | [arXiv](https://arxiv.org/abs/2612.36913v1) |
| 2026-12-23 | 2026-12-23 | 연구 검증 | 긍정 | **HBFound: Rebuilding the Foundations of HBF for Next-Generation AI Infrastructure** — HBF의 3D NAND 이력·기하 의존 읽기 특성을 반영한 시뮬레이터(HSim)와 LLM 인지 배치·스케줄링(DALS)을 제안해, vLLM·SGLang 가중치 및 KV 캐시 평가에서 접근 이력에 따른 완료 시간 5~8배 변화, 배치에 따른 대역폭 최대 24배 변화, FIFO 대비 최대 2.72배 대역폭 향상을 제시했다. | [arXiv](https://arxiv.org/abs/2612.39128v1) |
| 2026-12-23 | 2026-12-23 | 연구 검증 | 긍정 | **Characterizing and Optimizing LLM Serving on Chiplet GPUs** — 8-GPU MI300X 서버의 vLLM 기반 LLM 서빙(30B~671B 모델 4종)에서 칩렛 GPU의 다이 간 동기화·공유 I/O 경합·물리 링크 비대칭·격리 부족이 성능 이상을 유발함을 규명하고, 칩렛 인지 서빙 프로토타입으로 공존 서빙 대비 처리량 최대 5.08배, 꼬리 지연 16.3배 개선 및 텐서 병렬 충돌 제거를 보고했다. | [arXiv](https://arxiv.org/abs/2612.39729v1) |

## 데이터 공백과 한계

- 연구 검증: 순신호 38.52점으로 단계 통과 기준에 미달합니다.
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
