# 데일리 AI 투자위원회 리포트

- 시장 기준일: **2026-12-07**
- 생성 시각(UTC): `2026-12-07T00:52:14.465903+00:00`

## 1) 한눈에 보기
- **위원회 합의**: 위원회는 방어적 입장을 채택하고 위험 노출을 줄입니다.
- **국면 투표**: NEUTRAL=5, RISK_ON=0, RISK_OFF=2
- **다수 국면**: NEUTRAL

## 2) 운영 가이드
- [OpsGuidanceLevel.OK/유지] Keep exposure focused on resilience.
- [OpsGuidanceLevel.CAUTION/주의] Favor defensive positioning.
- [OpsGuidanceLevel.AVOID/회피] Avoid high-beta risk assets.

## 3) 시장/매크로 스냅샷
- **국내 지수**: KOSPI -1.16% / KOSDAQ -0.76%
- **미국 지수**: S&P500 -1.47% / NASDAQ -2.37% / DOW -0.77%
- **환율/변동성**: USD/KRW 1317.64 (-0.12%) / VIX 21.7
- **시장 요약 노트**: KOSPI -1.16%, USD/KRW 1317.64. Headlines loaded. Flows loaded.
- **수급 요약**: 외국인 -2759억 / 기관 +3695억 / 개인 -1680억
- **일간 매크로**: 미10년 5.02% / 미2년 4.22% / 2-10 0.80%p / DXY 104.95
- **월간 매크로**: 실업률 4.00% / CPI YoY 4.08% / Core CPI YoY 2.87% / PMI n/a
- **분기/구조**: GDP QoQ 연율 4.30% / 기준금리 3.88% / 실질금리 2.91%

## 4) 위원회 핵심 포인트
- 다수 국면 태그: RISK_OFF.
  ↳ 출처: `regime_tuner`
- 코스피는 5,180.80으로 1.16% 하락했고 외국인 -2,759억원을 기관 +3,695억원이 흡수했다. 20일 누적 +4.50% 뒤 조정 성격이나 단기 변동성은 높아졌다.
  ↳ 출처: `flow_data, market_data, cumulative_context`
- FOMC·CPI 및 금리 경계가 핵심 단기 변수다. VIX 21.67은 5일 평균 20.45를 웃돌지만, 달러/원은 1,317.64원으로 5일간 0.48% 하락해 환율발 위험회피는 제한적이다.
  ↳ 출처: `market_data, macro_daily, news`

## 5) AI 에이전트 의견
### 매크로 담당자
- 한줄 요약: 월별 지표와 단기 시장 흐름이 상충하여 신중한 해석이 필요합니다.
- 국면 태그: NEUTRAL / 신뢰도: MED
- 핵심 주장: 한국 월별 경기·심리지표(2026년 10~11월)는 전반적으로 부정적입니다.
- 핵심 주장: 최근 20일간 KOSPI는 누적 상승(+4.5%)을 보였으나 단기 변동성 확대와 외국인 순매도 등 불안 요인도 있습니다.
- 핵심 주장: 중기적으로 경기 부진 신호와 단기 시장 약세가 혼재되어 방향성 확신은 어렵습니다.

### 수급 담당자
- 한줄 요약: 외국인 차익실현 매도와 기관 중심의 수급 전환이 뚜렷합니다.
- 국면 태그: NEUTRAL / 신뢰도: HIGH
- 핵심 주장: 외국인은 KOSPI에서 집중적으로 순매도하며, 이는 최근 20일간 누적 상승(+4.5%)에 따른 차익실현 성격이 강합니다.
- 핵심 주장: 고금리/연준, 반도체/AI, 인플레이션, 환율/달러 불확실성 등 핵심 키워드가 외국인 매도와 시장 변동성 확대에 영향을 주었습니다.
- 핵심 주장: 개인 매수세는 KOSPI와 KOSDAQ 모두에서 약화되었으며, 기관이 주로 매수세를 흡수하는 구도입니다.

### 섹터 담당자
- 한줄 요약: 경기와 심리 부진, 수출과 고용 개선이 동시에 나타나 혼조세입니다.
- 국면 태그: NEUTRAL / 신뢰도: MED
- 핵심 주장: 한국 경기 및 심리지표는 전반적으로 부정적 신호를 보이고 있습니다.
- 핵심 주장: 수출과 고용은 긍정적이나 생산·소비·투자 지표는 모두 약세입니다.
- 핵심 주장: 중기적으로는 상반된 신호가 혼재되어 방향성 확정이 어렵습니다.

### 리스크 담당자
- 한줄 요약: 경기 부진과 심리 악화가 중기적 부담으로 작용합니다.
- 국면 태그: NEUTRAL / 신뢰도: HIGH
- 핵심 주장: 한국 경기·심리·생산지표 모두 부진
- 핵심 주장: 수출·고용은 긍정적이나 전반적 개선 신호 부족
- 핵심 주장: 단기 급락은 아니나 중기적 부담 지속

### 이익모멘텀 담당자
- 한줄 요약: 실적 추정치 변화가 뚜렷하지 않아 관망이 필요합니다.
- 국면 태그: NEUTRAL / 신뢰도: MED
- 핵심 주장: 실적 모멘텀 신호는 중립적이며 뚜렷한 상향/하향 전환 없음
- 핵심 주장: 20일 누적 코스피 강세에도 최근 5일간 모멘텀 둔화
- 핵심 주장: 수급·헤드라인 영향이 단기적, 실적 추정치 방향성은 제한적

### 브레드스 담당자
- 한줄 요약: 단기적으로 시장 내부 확산이 약화되고 있습니다.
- 국면 태그: RISK_OFF / 신뢰도: HIGH
- 핵심 주장: KOSPI 5일 누적 약세와 변동성 확대가 확인됨.
- 핵심 주장: 20일 누적 상승세는 유지되나 단기 확산 약화가 뚜렷함.
- 핵심 주장: 수급·섹터 전반에 걸친 확산 둔화로 단기 위험 신호 우위.

### 유동성 담당자
- 한줄 요약: 정책 민감 유동성 환경이 보수적으로 전환되고 있습니다.
- 국면 태그: RISK_OFF / 신뢰도: HIGH
- 핵심 주장: VIX와 변동성 지표가 높고, 외국인 순매도 지속.
- 핵심 주장: KOSPI 5일 누적 하락과 유동성 신호 약화.
- 핵심 주장: 달러/원 환율은 안정적이나 위험회피 심리 우세.

## 6) 에이전트 회의록(1라운드)
- 라운드: 1
- 지표 활용 체크: 6/7명이 수치형 지표 근거를 인용했습니다.
- 진행 메모: 오늘은 7명 중 4명이 숫자 지표를 직접 언급했습니다. 분위기는 급하게 베팅하기보다, 근거를 확인하고 천천히 가자는 쪽으로 모였습니다.
- [매크로 담당자] 저는 매크로 담당자 입장에서 '월별 지표와 단기 시장 흐름이 상충하여 신중한 해석이 필요합니다.' 의견을 유지합니다. 근거 숫자는 foreign_net=-2759억입니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.korea_macro_context, snapshot.cumulative_context.kospi_20d_cum_pct, snapshot.cumulative_context.kospi_5d_cum_pct, snapshot.flow_summary.foreign_net, snapshot.markets.kr.kospi_pct, snapshot.cumulative_context.vix_5d_avg
- [수급 담당자] 저는 수급 담당자 입장에서 '외국인 차익실현 매도와 기관 중심의 수급 전환이 뚜렷합니다.' 의견을 유지합니다. 근거 숫자는 kospi_change_pct=-1.16%, dxy=104.95입니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.flow_summary.note, snapshot.korean_market_flow, snapshot.market_summary.kospi_change_pct, snapshot.cumulative_context.kospi_20d_cum_pct, snapshot.cumulative_context.kospi_5d_cum_pct, snapshot.macro.daily.us10y, snapshot.macro.daily.dxy, snapshot.macro.daily.vix
- [섹터 담당자] 저는 섹터 담당자 입장에서 '경기와 심리 부진, 수출과 고용 개선이 동시에 나타나 혼조세입니다.' 의견을 유지합니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.korea_macro_context, snapshot.cumulative_context.kospi_20d_cum_pct, snapshot.cumulative_context.note
- [리스크 담당자] 저는 리스크 담당자 입장에서 '경기 부진과 심리 악화가 중기적 부담으로 작용합니다.' 의견을 유지합니다. 근거 숫자는 kospi_change_pct=-1.16%입니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.korea_macro_context, snapshot.cumulative_context.kospi_20d_cum_pct, snapshot.cumulative_context.kospi_5d_cum_pct, snapshot.market_summary.kospi_change_pct, snapshot.flow_summary.note
- [이익모멘텀 담당자] 저는 이익모멘텀 담당자 입장에서 '실적 추정치 변화가 뚜렷하지 않아 관망이 필요합니다.' 의견을 유지합니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.phase_two_signals.earnings_signal_score, snapshot.cumulative_context.kospi_20d_cum_pct, snapshot.cumulative_context.kospi_5d_cum_pct, snapshot.cumulative_context.kospi_abs_move_5d_avg, snapshot.market_summary.note
- [브레드스 담당자] 저는 브레드스 담당자 입장에서 '단기적으로 시장 내부 확산이 약화되고 있습니다.' 의견을 유지합니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.cumulative_context.kospi_5d_cum_pct, snapshot.cumulative_context.kospi_20d_cum_pct, snapshot.cumulative_context.kospi_abs_move_5d_avg, snapshot.cumulative_context.vix_5d_avg, snapshot.flow_summary.note, snapshot.markets.kr.kospi_pct, snapshot.markets.kr.kosdaq_pct, snapshot.phase_two_signals.breadth_signal_score
- [유동성 담당자] 저는 유동성 담당자 입장에서 '정책 민감 유동성 환경이 보수적으로 전환되고 있습니다.' 의견을 유지합니다. 근거 숫자는 vix=21.7, foreign_net=-2759억입니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.markets.volatility.vix, snapshot.flow_summary.foreign_net, snapshot.cumulative_context.kospi_5d_cum_pct, snapshot.phase_two_signals.liquidity_signal_score, snapshot.cumulative_context.vix_5d_avg, snapshot.cumulative_context.usdkrw_5d_change_pct
- 라운드 결론: 의장 정리: 오늘 다수 의견은 중립입니다. 근거는 KOSPI -1.16%, USD/KRW 1317.64(-0.12%), VIX 21.7, 외국인 -2759억이고, 뉴스는 반등·회복 기대가 섞인 완화 톤입니다. 따라서 중립 비중을 유지하면서 확인된 시그널에서만 선별 대응합니다.

## 7) 이견 사항
- 당일 약세의 지속성: 다수=매크로·수급·섹터·리스크·이익모멘텀 담당자는 20일 누적 상승 이후의 조정 가능성을 포함한 중립 대응을 제시했다., 소수=시장 내부 확산과 유동성 약화가 확인돼 단기 위험회피 국면으로 봐야 한다., 에이전트=[breadth, liquidity]
  - 의미: 외국인 순매도가 이어지고 VIX가 추가 상승하면 기관 매수만으로 하방을 방어하기 어려워질 수 있다.
- 국내 경기 신호의 해석: 다수=경기·심리·생산·소비의 동반 약화를 중기 부담으로 본다., 소수=수출과 고용의 개선이 경기 하방 우려를 일부 완충한다., 에이전트=[sector]
  - 의미: 수출·고용 회복이 생산·소비 둔화로 이어지는지 여부가 지수의 조정 후 회복력을 좌우한다.

## 8) AI 원문 응답 (디버깅/검토용)
### 매크로 담당자
```text
{
  "agent_name": "MACRO pre-analysis agent",
  "core_claims": [
    "한국 월별 경기·심리지표(2026년 10~11월)는 전반적으로 부정적입니다.",
    "최근 20일간 KOSPI는 누적 상승(+4.5%)을 보였으나 단기 변동성 확대와 외국인 순매도 등 불안 요인도 있습니다.",
    "중기적으로 경기 부진 신호와 단기 시장 약세가 혼재되어 방향성 확신은 어렵습니다."
  ],
  "korean_comment": "월별 지표와 단기 시장 흐름이 상충하여 신중한 해석이 필요합니다.",
  "regime_tag": "NEUTRAL",
  "evidence_ids": [
    "snapshot.korea_macro_context",
    "snapshot.cumulative_context.kospi_20d_cum_pct",
    "snapshot.cumulative_context.kospi_5d_cum_pct",
    "snapshot.flow_summary.foreign_net",
    "snapshot.markets.kr.kospi_pct",
    "snapshot.cumulative_context.vix_5d_avg"
  ],
  "confidence": "MED"
}
```
### 수급 담당자
```text
{
  "agent_name": "FLOW pre-analysis agent (Korean market)",
  "core_claims": [
    "외국인은 KOSPI에서 집중적으로 순매도하며, 이는 최근 20일간 누적 상승(+4.5%)에 따른 차익실현 성격이 강합니다.",
    "고금리/연준, 반도체/AI, 인플레이션, 환율/달러 불확실성 등 핵심 키워드가 외국인 매도와 시장 변동성 확대에 영향을 주었습니다.",
    "개인 매수세는 KOSPI와 KOSDAQ 모두에서 약화되었으며, 기관이 주로 매수세를 흡수하는 구도입니다."
  ],
  "korean_comment": "외국인 차익실현 매도와 기관 중심의 수급 전환이 뚜렷합니다.",
  "regime_tag": "NEUTRAL",
  "confidence": "HIGH",
  "evidence_ids": [
    "snapshot.flow_summary.note",
    "snapshot.korean_market_flow",
    "snapshot.market_summary.kospi_change_pct",
    "snapshot.cumulative_context.kospi_20d_cum_pct",
    "snapshot.cumulative_context.kospi_5d_cum_pct",
    "snapshot.macro.daily.us10y",
    "snapshot.macro.daily.dxy",
    "snapshot.macro.daily.vix",
    "snapshot.news_headlines",
    "snapshot.cumulative_context.vix_5d_avg"
  ]
}
```
### 섹터 담당자
```text
{
  "agent_name": "SECTOR",
  "core_claims": [
    "한국 경기 및 심리지표는 전반적으로 부정적 신호를 보이고 있습니다.",
    "수출과 고용은 긍정적이나 생산·소비·투자 지표는 모두 약세입니다.",
    "중기적으로는 상반된 신호가 혼재되어 방향성 확정이 어렵습니다."
  ],
  "korean_comment": "경기와 심리 부진, 수출과 고용 개선이 동시에 나타나 혼조세입니다.",
  "regime_tag": "NEUTRAL",
  "evidence_ids": [
    "snapshot.korea_macro_context",
    "snapshot.cumulative_context.kospi_20d_cum_pct",
    "snapshot.cumulative_context.note"
  ],
  "confidence": "MED"
}
```
### 리스크 담당자
```text
{
  "agent_name": "RISK_pre_analysis_agent",
  "core_claims": [
    "한국 경기·심리·생산지표 모두 부진",
    "수출·고용은 긍정적이나 전반적 개선 신호 부족",
    "단기 급락은 아니나 중기적 부담 지속"
  ],
  "korean_comment": "경기 부진과 심리 악화가 중기적 부담으로 작용합니다.",
  "regime_tag": "NEUTRAL",
  "evidence_ids": [
    "snapshot.korea_macro_context",
    "snapshot.cumulative_context.kospi_20d_cum_pct",
    "snapshot.cumulative_context.kospi_5d_cum_pct",
    "snapshot.market_summary.kospi_change_pct",
    "snapshot.flow_summary.note"
  ],
  "confidence": "HIGH"
}
```
### 이익모멘텀 담당자
```text
{
  "agent_name": "EARNINGS-REVISION",
  "core_claims": [
    "실적 모멘텀 신호는 중립적이며 뚜렷한 상향/하향 전환 없음",
    "20일 누적 코스피 강세에도 최근 5일간 모멘텀 둔화",
    "수급·헤드라인 영향이 단기적, 실적 추정치 방향성은 제한적"
  ],
  "korean_comment": "실적 추정치 변화가 뚜렷하지 않아 관망이 필요합니다.",
  "regime_tag": "NEUTRAL",
  "evidence_ids": [
    "snapshot.phase_two_signals.earnings_signal_score",
    "snapshot.cumulative_context.kospi_20d_cum_pct",
    "snapshot.cumulative_context.kospi_5d_cum_pct",
    "snapshot.cumulative_context.kospi_abs_move_5d_avg",
    "snapshot.market_summary.note"
  ],
  "confidence": "MED"
}
```
### 브레드스 담당자
```text
{
  "agent_name": "BREADTH/TECHNICAL",
  "core_claims": [
    "KOSPI 5일 누적 약세와 변동성 확대가 확인됨.",
    "20일 누적 상승세는 유지되나 단기 확산 약화가 뚜렷함.",
    "수급·섹터 전반에 걸친 확산 둔화로 단기 위험 신호 우위."
  ],
  "korean_comment": "단기적으로 시장 내부 확산이 약화되고 있습니다.",
  "regime_tag": "RISK_OFF",
  "evidence_ids": [
    "snapshot.cumulative_context.kospi_5d_cum_pct",
    "snapshot.cumulative_context.kospi_20d_cum_pct",
    "snapshot.cumulative_context.kospi_abs_move_5d_avg",
    "snapshot.cumulative_context.vix_5d_avg",
    "snapshot.flow_summary.note",
    "snapshot.markets.kr.kospi_pct",
    "snapshot.markets.kr.kosdaq_pct",
    "snapshot.phase_two_signals.breadth_signal_score"
  ],
  "confidence": "HIGH"
}
```
### 유동성 담당자
```text
{
  "agent_name": "LIQUIDITY/POLICY",
  "core_claims": [
    "VIX와 변동성 지표가 높고, 외국인 순매도 지속.",
    "KOSPI 5일 누적 하락과 유동성 신호 약화.",
    "달러/원 환율은 안정적이나 위험회피 심리 우세."
  ],
  "korean_comment": "정책 민감 유동성 환경이 보수적으로 전환되고 있습니다.",
  "regime_tag": "RISK_OFF",
  "evidence_ids": [
    "snapshot.markets.volatility.vix",
    "snapshot.flow_summary.foreign_net",
    "snapshot.cumulative_context.kospi_5d_cum_pct",
    "snapshot.phase_two_signals.liquidity_signal_score",
    "snapshot.cumulative_context.vix_5d_avg",
    "snapshot.cumulative_context.usdkrw_5d_change_pct"
  ],
  "confidence": "HIGH"
}
```