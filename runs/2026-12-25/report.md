# 데일리 AI 투자위원회 리포트

- 시장 기준일: **2026-12-25**
- 생성 시각(UTC): `2026-12-25T00:58:38.766373+00:00`

## 1) 한눈에 보기
- **위원회 합의**: 12월 25일 위원회는 24일 기관 주도 코스피 상승에도 코스닥 약세와 미국 고금리 부담이 이어져 보수적 중립을 유지한다.
- **국면 투표**: NEUTRAL=7, RISK_ON=0, RISK_OFF=0
- **다수 국면**: NEUTRAL

## 2) 운영 가이드
- [OpsGuidanceLevel.OK/유지] 중립을 유지하며 코스피 기관 순매수의 지속 여부를 확인한다.
- [OpsGuidanceLevel.CAUTION/주의] 미 10년물 금리와 원·달러 환율이 함께 오르는지, 코스닥이 반등하는지 점검한다.
- [OpsGuidanceLevel.AVOID/회피] 반도체 기사나 코스피 하루 상승률만으로 업종 전반을 추격하는 대응은 피한다.

## 3) 시장/매크로 스냅샷
- **국내 지수**: KOSPI +0.44% / KOSDAQ -0.45%
- **미국 지수**: S&P500 +0.71% / NASDAQ +0.63% / DOW +0.86%
- **환율/변동성**: USD/KRW 1334.69 (+0.00%) / VIX 14.8
- **시장 요약 노트**: KOSPI 0.44%, USD/KRW 1334.69. Headlines loaded. Flows loaded.
- **수급 요약**: 외국인 -3599억 / 기관 +14927억 / 개인 -11360억
- **일간 매크로**: 미10년 5.03% / 미2년 4.33% / 2-10 0.70%p / DXY 106.06
- **월간 매크로**: 실업률 4.00% / CPI YoY 3.73% / Core CPI YoY 2.93% / PMI n/a
- **분기/구조**: GDP QoQ 연율 4.30% / 기준금리 3.88% / 실질금리 2.86%

## 4) 위원회 핵심 포인트
- 24일 기관이 14,927억원 순매수하며 코스피는 0.44% 올랐지만, 외국인은 3,599억원 순매도했고 코스닥은 0.45% 하락했다.
  ↳ 출처: `flow_data, market_data`
- 코스피는 5일 2.352%, 20일 7.653% 올랐고 원·달러는 5일간 0.574% 하락했다. 미국 변동성지수도 5일 평균을 밑돌지만, 미 10년물 금리 5.03%와 반도체 수출 규제 발언이 상승 확산에 부담이다.
  ↳ 출처: `cumulative_context, macro_daily, news`
- 한국의 10월 경기·생산·소비와 11~12월 심리는 전월보다 약해졌지만, 11월 수출금액지수는 전년 동월 대비 105.62% 상승했다. 내수와 수출의 온도 차가 중기 경기 판단을 제약한다.
  ↳ 출처: `korea_macro_context`

## 5) AI 에이전트 의견
### 매크로 담당자
- 한줄 요약: 누적 증시 강세와 낮은 변동성에도 미 5%대 금리·고용 둔화와 한국 월별 내수·심리 부진이 상충해 보수적 중립이 적절합니다.
- 국면 태그: NEUTRAL / 신뢰도: MED
- 핵심 주장: 코스피 20일 누적 +7.65%(반전 신호 없음)·원/달러 1334.69·VIX 5일 평균 16.49·HY OAS 3.55는 단기 안정 신호이나, 미 10년물 5.03%·달러지수 106.06·미 CPI 전년비 3.73%·NFP -6.0이 거시 부담으로 상충합니다.
- 핵심 주장: 한국 월별 지표는 2026년 10월 선행·동행지수(전월 대비 각 -0.4p)·전산업생산(-2.12%)·소매판매(-4.20%)와 2026년 12월 소비자심리(전월 대비 -1.1p)가 부진해 일별 코스피 강세(+0.44%) 및 2026년 11월 수출금액지수(전년 동월 대비 +105.62%)와 상충합니다.
- 핵심 주장: 한국 2026년 11월 소비자물가(전년 동월 대비 +2.73%)·생산자물가(+6.56%)는 경기 맥락 점검이 필요하고, 기관 순매수(+14927억)와 외국인 순매도(-3599억)도 엇갈려 거시 불확실성이 커 보수적 중립으로 판단합니다.

### 수급 담당자
- 한줄 요약: 기관 주도 KOSPI 강세 속 외국인 차익실현·리밸런싱과 KOSDAQ 약세가 교차하는 혼조 수급 국면이며, 고금리·수출규제 경계 속 중기 경기 지표도 상충합니다.
- 국면 태그: NEUTRAL / 신뢰도: MED
- 핵심 주장: [고금리·반도체/AI 수출규제·원화안정] 전체(기관+14,927·외국인-3,599·개인-11,360억)는 KOSPI 기관(+15,421억) 주도. 외국인 매도는 KOSPI(-3,987·KOSDAQ+388억) 집중이나 USD/KRW 1334.69원(5일-0.57%) 안정으로 환율발 이탈보다 20일+7.65% 후 차익실현·리밸런싱 성격.
- 핵심 주장: 개인은 KOSPI(-11,889억) 차익매도·KOSDAQ(+529억, 기관-494억, 5일-1.73%) 소폭 매수에 그쳐 개인 주도의 흡수 지속성은 제한적. US10Y 5.03%(연준 3.88%)·DXY 106.06 부담 속 HY/IG OAS(3.55/0.96)·미국 VIX 14.82(5일평균 16.49)는 안정적.
- 핵심 주장: KOSPI 5일+2.35%·20일+7.65%(반전 없음)로 단기 과잉해석을 피하며 미국 VIX 지표 한계로 국내 변동성 직접 판단 제한적 (VKOSPI 미제공). 한국 중기(26.10 선행-0.4p·생산-2.12% 전월비, 26.12 소비심리-1.1p) 둔화와 26.11 수출금액(+105.62% 전년비) 상충.

### 섹터 담당자
- 한줄 요약: 반도체/AI 호재와 수출 규제·미 금리 5%대 부담, 코스피 강세와 코스닥·내수 경기 부진이 엇갈려 중립 스탠스입니다.
- 국면 태그: NEUTRAL / 신뢰도: MED
- 핵심 주장: 핵심 키워드인 반도체/AI는 엔비디아 상승과 산타랠리 기대가 우호적이나, 트럼프 수출 규제 발언과 미 국채금리 5.03% 유지가 부담으로 상충하며 업종별 등락 데이터는 미집계 상태입니다.
- 핵심 주장: 일별·누적 시장 신호는 코스피(5일 +2.35%, 20일 +7.65%)·기관 매수(+14927억) 강세와 코스닥(당일 -0.45%, 5일 -1.73%)·외국인 매도(-3599억)·시장 폭(-0.741) 부진이 엇갈립니다.
- 핵심 주장: 한국 중기 배경은 2026년 10월 경기·생산·소비(전월비)와 11~12월 심리(전월비)가 부진하나 11월 수출금액지수(전년동월비 +105.62%)는 개선됐고 11월 물가(전년동월비)는 맥락 확인이 필요합니다.

### 리스크 담당자
- 한줄 요약: 저변동성·안정적 신용스프레드로 리스크오프 근거는 부족하나 미 국채 5%대와 한국 중기 내수 둔화가 상존해 중립을 유지한다.
- 국면 태그: NEUTRAL / 신뢰도: MED
- 핵심 주장: 일별·누적 시장 지표상 VIX 14.82(5일 평균 16.49 하회)·VIX3M 18.71, HY OAS 3.55, 원/달러 5일 -0.57% 및 코스피 20일 +7.65%(반전신호 없음)로 뚜렷한 리스크오프 스트레스는 제한적이다.
- 핵심 주장: 다만 미국 10년물 금리 5.03%·미국 CPI 전년비 3.73%·비농업고용 -6과 함께 외국인 순매도(-3599억), 시장폭 부진(-0.741), 수출 규제 헤드라인 등 경계 요인이 공존한다.
- 핵심 주장: 중기 한국 경기 배경은 2026.10 선행지수(전월비 -0.4p)·전산업생산(전월비 -2.12%)과 2026.12 소비자심리(전월비 -1.1p)가 둔화됐으나 2026.11 수출금액지수(전년동월비 +105.62%)와 상충한다.

### 이익모멘텀 담당자
- 한줄 요약: 단기 AI·규제 헤드라인과 중기 한국 거시 혼조 속에 실적 신호가 중립(0.0)이어서 가이던스 확인 전까지 중립 관점을 유지한다.
- 국면 태그: NEUTRAL / 신뢰도: MED
- 핵심 주장: 실적 신호 점수(0.0)가 중립이며 엔비디아 반등과 수출규제 발언은 단기 헤드라인 성격이 커 추세적 추정치 상향으로 보기 어렵고, 코스피 20일 누적(+7.65%) 강세에도 확인이 필요하다.
- 핵심 주장: 중기 한국 거시는 2026년 11월 수출금액지수(전년동월비 +105.6%) 개선과 10월 전산업생산(전월비 -2.1%)·소매판매(전월비 -4.2%) 둔화가 상충해 실적 확산 여부를 단정하기 어렵고, 11월 생산자물가(전년동월비 +6.6%)도 맥락 점검이 필요하다.
- 핵심 주장: 미국 10년물 금리(5.03%)와 실질금리(2.86%) 부담 속에 AI 투자·금리 변수가 상존해, 코스피 5일(+2.35%)·나스닥(+0.63%) 강세에도 시장 폭 신호(-0.741) 부진을 감안해 실적 관점은 중립을 유지한다.

### 브레드스 담당자
- 한줄 요약: 코스피 누적 추세와 낮은 VIX는 양호하나 코스닥 부진·음(-)의 확산점수·기관 편중 수급으로 내부 확산이 미흡해 중립 유지.
- 국면 태그: NEUTRAL / 신뢰도: MED
- 핵심 주장: 코스피는 5일(+2.35%)·20일(+7.65%) 누적 상승과 반전신호 부재, 미 증시 동반 강세(S&P500 +0.71%, 다우 +0.86%)로 추세는 양호하나 코스닥(-0.45%, 5일 -1.73%) 부진으로 국내 확산도가 미흡함.
- 핵심 주장: 확산 신호 점수(-0.741)가 음수이고 코스피 상승이 기관 순매수(+15,421억)에 편중된 반면 외국인(-3,987억)은 순매도해 내부 탄력이 약하며, 업종별 등락 데이터도 확인 불가함.
- 핵심 주장: VIX(14.82)가 5일 평균(16.49)·VIX3M(18.71)을 하회해 변동성은 안정적이나, 중기 경기 배경(2026년 10월 전월비 경기·생산 둔화 대 11월 수출금액지수 전년비 급등)도 상충해 중립 국면임.

### 유동성 담당자
- 한줄 요약: 미 10년물 5%대·강달러·정책 불확실성과 저VIX·원화 안정·신용스프레드 안정을 감안해 보수적 중립을 유지합니다.
- 국면 태그: NEUTRAL / 신뢰도: MED
- 핵심 주장: 미 국채 10년물 5.03%·실질금리 2.86%·DXY 106.06과 미 CPI 3.73%·PCE 3.75%가 긴축 부담을 유지하며, 미 수출규제 서명 발언이 정책 경계감을 높임.
- 핵심 주장: 반면 VIX 14.82(5일 평균 16.49 하회)·HY OAS 3.55%·원/달러 5일 -0.57%와 유동성 점수 5.47은 단기 금융여건 안정 및 위험선호 완충을 시사함.
- 핵심 주장: 중기 배경인 한국 2026년 10월 경기·생산·소비(전월비)와 11~12월 심리(전월비)는 둔화했으나 11월 수출금액지수(전년동월비 +105.6%)와 상충하고 11월 한국 물가(전년동월비)도 맥락 확인이 필요해 보수적 중립 유지.

## 6) 에이전트 회의록(1라운드)
- 라운드: 1
- 지표 활용 체크: 7/7명이 수치형 지표 근거를 인용했습니다.
- 진행 메모: 오늘은 7명 중 5명이 숫자 지표를 직접 언급했습니다. 분위기는 급하게 베팅하기보다, 근거를 확인하고 천천히 가자는 쪽으로 모였습니다.
- [매크로 담당자] 저는 매크로 담당자 입장에서 '누적 증시 강세와 낮은 변동성에도 미 5%대 금리·고용 둔화와 한국 월별 내수·심리 부진이 상충해 보수적 중립이 적절합니다.' 의견을 유지합니다. 근거 숫자는 dxy=106.06입니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.korea_macro_context, snapshot.market_summary.note, snapshot.flow_summary.note, snapshot.cumulative_context.note, snapshot.cumulative_context.vix_5d_avg, snapshot.macro.daily.us10y, snapshot.macro.daily.dxy, snapshot.macro.monthly.cpi_yoy
- [수급 담당자] 저는 수급 담당자 입장에서 '기관 주도 KOSPI 강세 속 외국인 차익실현·리밸런싱과 KOSDAQ 약세가 교차하는 혼조 수급 국면이며, 고금리·수출규제 경계 속 중기 경기 지표도 상충합니다.' 의견을 유지합니다. 근거 숫자는 vix=14.8입니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.flow_summary.note, snapshot.korean_market_flow, snapshot.markets.fx.usdkrw, snapshot.macro.daily.us10y, snapshot.macro.structural.hy_oas, snapshot.markets.volatility.vix, snapshot.cumulative_context.kospi_20d_cum_pct, snapshot.cumulative_context.usdkrw_5d_change_pct
- [섹터 담당자] 저는 섹터 담당자 입장에서 '반도체/AI 호재와 수출 규제·미 금리 5%대 부담, 코스피 강세와 코스닥·내수 경기 부진이 엇갈려 중립 스탠스입니다.' 의견을 유지합니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.news_headlines, snapshot.sector_moves, snapshot.macro.daily.us10y, snapshot.markets.us.nasdaq_pct, snapshot.cumulative_context.kospi_5d_cum_pct, snapshot.cumulative_context.kospi_20d_cum_pct, snapshot.markets.kr.kosdaq_pct, snapshot.flow_summary.note
- [리스크 담당자] 저는 리스크 담당자 입장에서 '저변동성·안정적 신용스프레드로 리스크오프 근거는 부족하나 미 국채 5%대와 한국 중기 내수 둔화가 상존해 중립을 유지한다.' 의견을 유지합니다. 근거 숫자는 vix=14.8, foreign_net=-3599억입니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.markets.volatility.vix, snapshot.macro.daily.vix3m, snapshot.macro.structural.hy_oas, snapshot.macro.daily.us10y, snapshot.cumulative_context.kospi_20d_cum_pct, snapshot.cumulative_context.vix_5d_avg, snapshot.cumulative_context.usdkrw_5d_change_pct, snapshot.flow_summary.foreign_net
- [이익모멘텀 담당자] 저는 이익모멘텀 담당자 입장에서 '단기 AI·규제 헤드라인과 중기 한국 거시 혼조 속에 실적 신호가 중립(0.0)이어서 가이던스 확인 전까지 중립 관점을 유지한다.' 의견을 유지합니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.phase_two_signals.earnings_signal_score, snapshot.phase_two_signals.breadth_signal_score, snapshot.news_headlines, snapshot.korea_macro_context, snapshot.cumulative_context.kospi_5d_cum_pct, snapshot.cumulative_context.kospi_20d_cum_pct, snapshot.cumulative_context.reversal_signal, snapshot.macro.daily.us10y
- [브레드스 담당자] 저는 브레드스 담당자 입장에서 '코스피 누적 추세와 낮은 VIX는 양호하나 코스닥 부진·음(-)의 확산점수·기관 편중 수급으로 내부 확산이 미흡해 중립 유지.' 의견을 유지합니다. 근거 숫자는 vix=14.8입니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.cumulative_context.kospi_5d_cum_pct, snapshot.cumulative_context.kospi_20d_cum_pct, snapshot.cumulative_context.reversal_signal, snapshot.markets.kr.kosdaq_pct, snapshot.markets.us.sp500_pct, snapshot.phase_two_signals.breadth_signal_score, snapshot.korean_market_flow, snapshot.markets.volatility.vix
- [유동성 담당자] 저는 유동성 담당자 입장에서 '미 10년물 5%대·강달러·정책 불확실성과 저VIX·원화 안정·신용스프레드 안정을 감안해 보수적 중립을 유지합니다.' 의견을 유지합니다. 근거 숫자는 real_rate=2.86%, dxy=106.06입니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.macro.daily.us10y, snapshot.macro.structural.real_rate, snapshot.macro.daily.dxy, snapshot.macro.daily.vix, snapshot.macro.structural.hy_oas, snapshot.cumulative_context.vix_5d_avg, snapshot.cumulative_context.usdkrw_5d_change_pct, snapshot.phase_two_signals.liquidity_signal_score
- 라운드 결론: 의장 정리: 오늘 다수 의견은 중립입니다. 근거는 KOSPI +0.44%, USD/KRW 1334.69(+0.00%), VIX 14.8, 외국인 -3599억이고, 뉴스는 반등·회복 기대가 섞인 완화 톤입니다. 따라서 중립 비중을 유지하면서 확인된 시그널에서만 선별 대응합니다.

## 7) 이견 사항
- 코스피 상승의 확산 가능성: 다수=수급·시장 폭 담당자는 기관 매수가 코스피에 집중되고 코스닥은 하락해 중립이 적절하다고 봤다., 소수=코스피 누적 상승과 낮은 미국 변동성은 추가 상승을 뒷받침하는 신호이나, 방향 판단에서 별도 소수 의견은 없었다., 에이전트=[해당 없음]
  - 의미: 다음 거래에서 코스닥 반등과 외국인의 코스피 매수 참여가 확인되면 상승의 지속성을 다시 평가할 수 있다.
- 금융시장 안정과 고금리 부담: 다수=매크로·유동성 담당자는 미 10년물 5.03%와 달러지수 106.06을 경계 요인으로 봤다., 소수=미국 변동성지수 14.82와 원·달러의 5일 하락은 완충 신호이며, 위원들의 최종 판단은 모두 중립이었다., 에이전트=[해당 없음]
  - 의미: 금리와 환율이 함께 오르는지에 따라 외국인 매도를 해석하는 근거가 달라진다.

## 8) AI 원문 응답 (디버깅/검토용)
### 매크로 담당자
```text
{"agent_name": "MACRO", "core_claims": ["코스피 20일 누적 +7.65%(반전 신호 없음)·원/달러 1334.69·VIX 5일 평균 16.49·HY OAS 3.55는 단기 안정 신호이나, 미 10년물 5.03%·달러지수 106.06·미 CPI 전년비 3.73%·NFP -6.0이 거시 부담으로 상충합니다.", "한국 월별 지표는 2026년 10월 선행·동행지수(전월 대비 각 -0.4p)·전산업생산(-2.12%)·소매판매(-4.20%)와 2026년 12월 소비자심리(전월 대비 -1.1p)가 부진해 일별 코스피 강세(+0.44%) 및 2026년 11월 수출금액지수(전년 동월 대비 +105.62%)와 상충합니다.", "한국 2026년 11월 소비자물가(전년 동월 대비 +2.73%)·생산자물가(+6.56%)는 경기 맥락 점검이 필요하고, 기관 순매수(+14927억)와 외국인 순매도(-3599억)도 엇갈려 거시 불확실성이 커 보수적 중립으로 판단합니다."], "korean_comment": "누적 증시 강세와 낮은 변동성에도 미 5%대 금리·고용 둔화와 한국 월별 내수·심리 부진이 상충해 보수적 중립이 적절합니다.", "regime_tag": "NEUTRAL", "evidence_ids": ["snapshot.korea_macro_context", "snapshot.market_summary.note", "snapshot.flow_summary.note", "snapshot.cumulative_context.note", "snapshot.cumulative_context.vix_5d_avg", "snapshot.macro.daily.us10y", "snapshot.macro.daily.dxy", "snapshot.macro.monthly.cpi_yoy", "snapshot.macro.monthly.nfp_change", "snapshot.macro.structural.hy_oas"], "confidence": "MED"}
```
### 수급 담당자
```text
{"agent_name": "FLOW", "core_claims": ["[고금리·반도체/AI 수출규제·원화안정] 전체(기관+14,927·외국인-3,599·개인-11,360억)는 KOSPI 기관(+15,421억) 주도. 외국인 매도는 KOSPI(-3,987·KOSDAQ+388억) 집중이나 USD/KRW 1334.69원(5일-0.57%) 안정으로 환율발 이탈보다 20일+7.65% 후 차익실현·리밸런싱 성격.", "개인은 KOSPI(-11,889억) 차익매도·KOSDAQ(+529억, 기관-494억, 5일-1.73%) 소폭 매수에 그쳐 개인 주도의 흡수 지속성은 제한적. US10Y 5.03%(연준 3.88%)·DXY 106.06 부담 속 HY/IG OAS(3.55/0.96)·미국 VIX 14.82(5일평균 16.49)는 안정적.", "KOSPI 5일+2.35%·20일+7.65%(반전 없음)로 단기 과잉해석을 피하며 미국 VIX 지표 한계로 국내 변동성 직접 판단 제한적 (VKOSPI 미제공). 한국 중기(26.10 선행-0.4p·생산-2.12% 전월비, 26.12 소비심리-1.1p) 둔화와 26.11 수출금액(+105.62% 전년비) 상충."], "korean_comment": "기관 주도 KOSPI 강세 속 외국인 차익실현·리밸런싱과 KOSDAQ 약세가 교차하는 혼조 수급 국면이며, 고금리·수출규제 경계 속 중기 경기 지표도 상충합니다.", "regime_tag": "NEUTRAL", "evidence_ids": ["snapshot.flow_summary.note", "snapshot.korean_market_flow", "snapshot.markets.fx.usdkrw", "snapshot.macro.daily.us10y", "snapshot.macro.structural.hy_oas", "snapshot.markets.volatility.vix", "snapshot.cumulative_context.kospi_20d_cum_pct", "snapshot.cumulative_context.usdkrw_5d_change_pct", "snapshot.news_headlines", "snapshot.korea_macro_context"], "confidence": "MED"}
```
### 섹터 담당자
```text
{"agent_name": "SECTOR", "core_claims": ["핵심 키워드인 반도체/AI는 엔비디아 상승과 산타랠리 기대가 우호적이나, 트럼프 수출 규제 발언과 미 국채금리 5.03% 유지가 부담으로 상충하며 업종별 등락 데이터는 미집계 상태입니다.", "일별·누적 시장 신호는 코스피(5일 +2.35%, 20일 +7.65%)·기관 매수(+14927억) 강세와 코스닥(당일 -0.45%, 5일 -1.73%)·외국인 매도(-3599억)·시장 폭(-0.741) 부진이 엇갈립니다.", "한국 중기 배경은 2026년 10월 경기·생산·소비(전월비)와 11~12월 심리(전월비)가 부진하나 11월 수출금액지수(전년동월비 +105.62%)는 개선됐고 11월 물가(전년동월비)는 맥락 확인이 필요합니다."], "korean_comment": "반도체/AI 호재와 수출 규제·미 금리 5%대 부담, 코스피 강세와 코스닥·내수 경기 부진이 엇갈려 중립 스탠스입니다.", "regime_tag": "NEUTRAL", "evidence_ids": ["snapshot.news_headlines", "snapshot.sector_moves", "snapshot.macro.daily.us10y", "snapshot.markets.us.nasdaq_pct", "snapshot.cumulative_context.kospi_5d_cum_pct", "snapshot.cumulative_context.kospi_20d_cum_pct", "snapshot.markets.kr.kosdaq_pct", "snapshot.flow_summary.note", "snapshot.phase_two_signals.breadth_signal_score", "snapshot.korea_macro_context"], "confidence": "MED"}
```
### 리스크 담당자
```text
{"agent_name": "RISK", "core_claims": ["일별·누적 시장 지표상 VIX 14.82(5일 평균 16.49 하회)·VIX3M 18.71, HY OAS 3.55, 원/달러 5일 -0.57% 및 코스피 20일 +7.65%(반전신호 없음)로 뚜렷한 리스크오프 스트레스는 제한적이다.", "다만 미국 10년물 금리 5.03%·미국 CPI 전년비 3.73%·비농업고용 -6과 함께 외국인 순매도(-3599억), 시장폭 부진(-0.741), 수출 규제 헤드라인 등 경계 요인이 공존한다.", "중기 한국 경기 배경은 2026.10 선행지수(전월비 -0.4p)·전산업생산(전월비 -2.12%)과 2026.12 소비자심리(전월비 -1.1p)가 둔화됐으나 2026.11 수출금액지수(전년동월비 +105.62%)와 상충한다."], "korean_comment": "저변동성·안정적 신용스프레드로 리스크오프 근거는 부족하나 미 국채 5%대와 한국 중기 내수 둔화가 상존해 중립을 유지한다.", "regime_tag": "NEUTRAL", "evidence_ids": ["snapshot.markets.volatility.vix", "snapshot.macro.daily.vix3m", "snapshot.macro.structural.hy_oas", "snapshot.macro.daily.us10y", "snapshot.cumulative_context.kospi_20d_cum_pct", "snapshot.cumulative_context.vix_5d_avg", "snapshot.cumulative_context.usdkrw_5d_change_pct", "snapshot.flow_summary.foreign_net", "snapshot.phase_two_signals.breadth_signal_score", "snapshot.korea_macro_context"], "confidence": "MED"}
```
### 이익모멘텀 담당자
```text
{"agent_name": "EARNINGS-REVISION", "core_claims": ["실적 신호 점수(0.0)가 중립이며 엔비디아 반등과 수출규제 발언은 단기 헤드라인 성격이 커 추세적 추정치 상향으로 보기 어렵고, 코스피 20일 누적(+7.65%) 강세에도 확인이 필요하다.", "중기 한국 거시는 2026년 11월 수출금액지수(전년동월비 +105.6%) 개선과 10월 전산업생산(전월비 -2.1%)·소매판매(전월비 -4.2%) 둔화가 상충해 실적 확산 여부를 단정하기 어렵고, 11월 생산자물가(전년동월비 +6.6%)도 맥락 점검이 필요하다.", "미국 10년물 금리(5.03%)와 실질금리(2.86%) 부담 속에 AI 투자·금리 변수가 상존해, 코스피 5일(+2.35%)·나스닥(+0.63%) 강세에도 시장 폭 신호(-0.741) 부진을 감안해 실적 관점은 중립을 유지한다."], "korean_comment": "단기 AI·규제 헤드라인과 중기 한국 거시 혼조 속에 실적 신호가 중립(0.0)이어서 가이던스 확인 전까지 중립 관점을 유지한다.", "regime_tag": "NEUTRAL", "evidence_ids": ["snapshot.phase_two_signals.earnings_signal_score", "snapshot.phase_two_signals.breadth_signal_score", "snapshot.news_headlines", "snapshot.korea_macro_context", "snapshot.cumulative_context.kospi_5d_cum_pct", "snapshot.cumulative_context.kospi_20d_cum_pct", "snapshot.cumulative_context.reversal_signal", "snapshot.macro.daily.us10y", "snapshot.macro.structural.real_rate", "snapshot.markets.us.nasdaq_pct"], "confidence": "MED"}
```
### 브레드스 담당자
```text
{"agent_name": "BREADTH/TECHNICAL", "core_claims": ["코스피는 5일(+2.35%)·20일(+7.65%) 누적 상승과 반전신호 부재, 미 증시 동반 강세(S&P500 +0.71%, 다우 +0.86%)로 추세는 양호하나 코스닥(-0.45%, 5일 -1.73%) 부진으로 국내 확산도가 미흡함.", "확산 신호 점수(-0.741)가 음수이고 코스피 상승이 기관 순매수(+15,421억)에 편중된 반면 외국인(-3,987억)은 순매도해 내부 탄력이 약하며, 업종별 등락 데이터도 확인 불가함.", "VIX(14.82)가 5일 평균(16.49)·VIX3M(18.71)을 하회해 변동성은 안정적이나, 중기 경기 배경(2026년 10월 전월비 경기·생산 둔화 대 11월 수출금액지수 전년비 급등)도 상충해 중립 국면임."], "korean_comment": "코스피 누적 추세와 낮은 VIX는 양호하나 코스닥 부진·음(-)의 확산점수·기관 편중 수급으로 내부 확산이 미흡해 중립 유지.", "regime_tag": "NEUTRAL", "evidence_ids": ["snapshot.cumulative_context.kospi_5d_cum_pct", "snapshot.cumulative_context.kospi_20d_cum_pct", "snapshot.cumulative_context.reversal_signal", "snapshot.markets.kr.kosdaq_pct", "snapshot.markets.us.sp500_pct", "snapshot.phase_two_signals.breadth_signal_score", "snapshot.korean_market_flow", "snapshot.markets.volatility.vix", "snapshot.cumulative_context.vix_5d_avg", "snapshot.korea_macro_context"], "confidence": "MED"}
```
### 유동성 담당자
```text
{"agent_name": "LIQUIDITY/POLICY", "core_claims": ["미 국채 10년물 5.03%·실질금리 2.86%·DXY 106.06과 미 CPI 3.73%·PCE 3.75%가 긴축 부담을 유지하며, 미 수출규제 서명 발언이 정책 경계감을 높임.", "반면 VIX 14.82(5일 평균 16.49 하회)·HY OAS 3.55%·원/달러 5일 -0.57%와 유동성 점수 5.47은 단기 금융여건 안정 및 위험선호 완충을 시사함.", "중기 배경인 한국 2026년 10월 경기·생산·소비(전월비)와 11~12월 심리(전월비)는 둔화했으나 11월 수출금액지수(전년동월비 +105.6%)와 상충하고 11월 한국 물가(전년동월비)도 맥락 확인이 필요해 보수적 중립 유지."], "korean_comment": "미 10년물 5%대·강달러·정책 불확실성과 저VIX·원화 안정·신용스프레드 안정을 감안해 보수적 중립을 유지합니다.", "regime_tag": "NEUTRAL", "evidence_ids": ["snapshot.macro.daily.us10y", "snapshot.macro.structural.real_rate", "snapshot.macro.daily.dxy", "snapshot.macro.daily.vix", "snapshot.macro.structural.hy_oas", "snapshot.cumulative_context.vix_5d_avg", "snapshot.cumulative_context.usdkrw_5d_change_pct", "snapshot.phase_two_signals.liquidity_signal_score", "snapshot.news_headlines", "snapshot.korea_macro_context"], "confidence": "MED"}
```