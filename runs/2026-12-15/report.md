# 데일리 AI 투자위원회 리포트

- 시장 기준일: **2026-12-15**
- 생성 시각(UTC): `2026-12-15T00:57:59.664371+00:00`

## 1) 한눈에 보기
- **위원회 합의**: 위원회는 방어적 입장을 채택하고 위험 노출을 줄입니다.
- **국면 투표**: NEUTRAL=1, RISK_ON=0, RISK_OFF=6
- **다수 국면**: RISK_OFF

## 2) 운영 가이드
- [OpsGuidanceLevel.OK/유지] Keep exposure focused on resilience.
- [OpsGuidanceLevel.CAUTION/주의] Favor defensive positioning.
- [OpsGuidanceLevel.AVOID/회피] Avoid high-beta risk assets.

## 3) 시장/매크로 스냅샷
- **국내 지수**: KOSPI -1.98% / KOSDAQ -0.22%
- **미국 지수**: S&P500 -1.15% / NASDAQ -1.18% / DOW -1.01%
- **환율/변동성**: USD/KRW 1324.77 (+0.31%) / VIX 24.6
- **시장 요약 노트**: KOSPI -1.98%, USD/KRW 1324.77. Headlines loaded. Flows loaded.
- **수급 요약**: 외국인 -8004억 / 기관 +1973억 / 개인 +5360억
- **일간 매크로**: 미10년 4.86% / 미2년 4.26% / 2-10 0.60%p / DXY 105.93
- **월간 매크로**: 실업률 4.00% / CPI YoY 3.73% / Core CPI YoY 2.93% / PMI n/a
- **분기/구조**: GDP QoQ 연율 4.30% / 기준금리 3.88% / 실질금리 2.78%

## 4) 위원회 핵심 포인트
- 다수 국면 태그: RISK_OFF.
  ↳ 출처: `regime_tuner`
- 외국인 순매도 8,004억원 중 7,257억원이 코스피에 집중됐고, 코스피는 1.98% 하락해 코스닥(-0.22%)보다 낙폭이 컸다.
  ↳ 출처: `KEY_FIGURES_FOR_REPORT, korean_market_flow_breakdown`
- 연준 긴축 보도와 함께 원·달러가 5일간 0.57% 올랐고 미국 VIX는 24.61로 5일 평균 23.57을 웃돌았다. 코스피 5일 누적 -5.57%와 20일 누적 +2.53%가 엇갈린다.
  ↳ 출처: `KEY_FIGURES_FOR_REPORT, news_digest`

## 5) AI 에이전트 의견
### 매크로 담당자
- 한줄 요약: 고금리·강달러·고VIX와 한국 내수 둔화로 위험회피가 우세하나, 20일 상승·수출 호조가 상충해 보수적 관망이 필요합니다.
- 국면 태그: RISK_OFF / 신뢰도: MED
- 핵심 주장: 미 10년물 4.86%·달러지수 105.93·VIX 24.61(5일 평균 23.57)과 코스피 5일 -5.57%·외국인 -8,004억으로 위험회피가 우세하나, 20일 +2.53%·HY OAS 3.8%를 감안하면 추세 단정은 이릅니다.
- 핵심 주장: 미국은 CPI 전년비 3.73%·PCE 3.84%와 실질금리 2.78% 부담 속에 NFP -6.0이 겹쳐 긴축과 둔화 우려가 공존하며, 일별 달러·환율 변동성 확대에 따른 거시 불확실성이 높습니다.
- 핵심 주장: 한국 월별(중기)은 2026년 10월 선행지수 전월비 -0.4p·소매판매 -4.2%와 11월 소비자심리 -2.3p가 부진하나, 11월 수출금액지수 전년비 +105.6%·10월 실업률 2.5%(전월비 -0.1%p)는 일별 급락과 상충하며 11월 한국 CPI(+2.73%)는 해석을 유보합니다.

### 수급 담당자
- 한줄 요약: 연준/금리·고환율·관세 부담 속 KOSPI 중심 외국인 대규모 이탈과 5일 약세가 이어지며 개인 저가매수에도 방어적 수급 국면입니다.
- 국면 태그: RISK_OFF / 신뢰도: MED
- 핵심 주장: [키워드: 연준/금리·고환율·관세/정책 리스크] 전체 외국인 -8004억 매도가 KOSPI(-7257억, KOSDAQ -747억)에 집중됐습니다. 연준(3.88%)·US10Y 4.86%·원달러 1324.77(거시 1328.58 괴리, 5일 +0.57%) 부담의 환율발 유출과 20일 +2.53% 후 차익실현이 겹쳤습니다.
- 핵심 주장: 개인 +5360억(KOSPI +4415·KOSDAQ +945)과 기관 +1973억(KOSPI +2084·KOSDAQ -111)이 유입됐으나, KOSPI 5일 -5.57% 속 개인 매수는 반도체/AI 기대에도 환율·금리 부담과 레버리지 미제공으로 지속력이 불확실합니다.
- 핵심 주장: 미국 VIX 24.61(5일 23.57)은 미국 지표로 국내 변동성 직접 판단 제한적 (VKOSPI 미제공)이며, HY OAS 3.8%·IG OAS 0.99%는 안정적입니다. 한국 중기 배경은 26.10월 경기·생산 전월비·11월 심리 전월비 부진과 11월 수출금액 전년동월비 상승이 상충합니다.

### 섹터 담당자
- 한줄 요약: 반도체·AI 정책 호재에도 연준 긴축·달러 강세·외국인 매도와 5일 누적 약세가 맞물려 보수적 섹터 접근이 유효합니다.
- 국면 태그: RISK_OFF / 신뢰도: MED
- 핵심 주장: 헤드라인은 연준 긴축·달러 강세·대미투자 및 관세 협의 등 거시·정책 경계 신호가 우세하며, 반도체·AI·피지컬AI 투자 정책은 선별적 방어 테마로 혼재합니다(개별 섹터 등락은 n/a).
- 핵심 주장: 일별 코스피(-1.98%)·나스닥(-1.18%) 하락과 외국인 -8,004억원 순매도에 더해 5일 누적 코스피 -5.57%·VIX 5일 평균 23.57이 이어져 단기 위험회피 흐름이 뚜렷합니다(20일 누적 +2.53%).
- 핵심 주장: 중기 배경인 한국 월별 지표는 2026년 10월 생산·투자·소비·경기지수 및 11월 심리가 전월 대비 부진하나, 11월 수출금액지수(전년 동월 대비 +105.62%)와 10월 실업률(-0.1%p) 개선이 상충합니다.

### 리스크 담당자
- 한줄 요약: 코스피 5일 -5.57%·VIX 24.61·외국인 -8,004억 등 다일간 위험회피 신호가 뚜렷하나 신용·20일 추세는 완충돼 경계 대응이 필요함.
- 국면 태그: RISK_OFF / 신뢰도: MED
- 핵심 주장: 코스피 일간 -1.98%·5일 누적 -5.57%, 미국 S&P500 -1.15% 하락과 외국인 -8,004억 순매도, VIX 24.61(5일 평균 23.57) 지속으로 다일간 리스크 회피 신호가 구체적임.
- 핵심 주장: 다만 코스피 20일 누적 +2.53%와 미국 HY OAS 3.80%·VIX(24.61)<VIX3M(25.06)으로 신용·변동성 패닉은 제한적이며, 미국 10년물 4.86%·DXY 105.93이 금리·환율 부담으로 작용함.
- 핵심 주장: 중기 배경인 한국 월별 지표는 2026년 10월 경기·생산·소비(전월 대비)와 11월 심리(전월 대비)가 둔화됐으나, 10월 실업률(-0.1%p 전월비)과 11월 수출금액지수(+105.62% 전년동월비)가 상충해 단독 전망 근거로는 제한적임.

### 이익모멘텀 담당자
- 한줄 요약: 실적 추정치 방향성이 중립(0.0)이고 내수 둔화·수출 호조 및 금리·관세 변수가 엇갈려 가이던스 확인 전 중립을 유지합니다.
- 국면 태그: NEUTRAL / 신뢰도: LOW
- 핵심 주장: 실적 신호 점수(0.0)와 5일 코스피 -5.57%·20일 +2.53% 혼조를 고려하면 반도체·AI 투자 발언은 단기 헤드라인에 그쳐 추세적 이익 추정치 상향 확인이 필요합니다.
- 핵심 주장: 중기 한국 거시는 2026년 10월 전월비 생산(-2.1%)·소매(-4.2%)·가동률(-2.9%) 둔화와 11월 전년동월비 수출금액지수(+105.6%)가 상충하며 10월 전년동월비 PPI(+7.2%)의 마진 영향도 단정하기 어렵습니다.
- 핵심 주장: 일별 외국인 -8004억원 순매도, 미국 10년물 금리 4.86% 및 연준 긴축·관세 협의 헤드라인은 기업 가이던스 가시성과 밸류에이션 부담을 높여 보수적 실적 점검이 필요합니다.

### 브레드스 담당자
- 한줄 요약: 코스피 5일 급락과 고변동성·외국인 매도로 단기 위험회피 우세이나 20일 추세와 코스닥 방어로 확산 강도는 제한적입니다.
- 국면 태그: RISK_OFF / 신뢰도: MED
- 핵심 주장: 미 3대 지수(-1%대)와 코스피(-1.98%)가 동반 약세를 보였고, 코스피 5일 누적(-5.57%)·일변동성(2.33%) 확대 속 기술적 반전 신호도 부재합니다.
- 핵심 주장: VIX가 24.61(5일 평균 23.57)로 높고 VIX3M(25.06)과 격차가 좁아 단기 경계감이 크나, 코스피 20일(+2.53%)·코스닥 5일(+0.55%)은 방어적 차별화를 보입니다.
- 핵심 주장: 외국인 순매도(-8,004억)가 대형주에 집중되고 브레드스 점수(0.016)가 미약하며, 중기 배경인 한국 경기(2026년 10월 전월비 둔화)와 수출(2026년 11월 전년비 증가)도 엇갈립니다.

### 유동성 담당자
- 한줄 요약: 고금리·강달러와 5일 평균 23.57의 높은 VIX, 유동성 위축으로 단기 위험회피가 우세해 보수적 접근이 필요합니다.
- 국면 태그: RISK_OFF / 신뢰도: MED
- 핵심 주장: 미국 10년물 금리 4.86%·실질금리 2.78%와 DXY 105.93 강세, 연준 긴축 헤드라인 속 유동성 신호(-0.067)가 긴축적 위험회피 환경을 시사합니다.
- 핵심 주장: 일별·누적 시장에서 VIX 24.61(5일 평균 23.57), 원/달러 5일 +0.57%, 코스피 5일 -5.57%(20일 +2.53%, 반전 없음)로 변동성 부담이 지속됩니다.
- 핵심 주장: 중기 한국 배경은 26년 10월 경기·생산과 11월 심리(전월비 둔화)가 10월 실업률(전월비 개선)·11월 수출금액지수(전년동월비 증가)와 상충하고 11월 물가(전년동월비 2.73%)는 맥락 확인이 필요합니다.

## 6) 에이전트 회의록(1라운드)
- 라운드: 1
- 지표 활용 체크: 7/7명이 수치형 지표 근거를 인용했습니다.
- 진행 메모: 오늘은 7명 중 6명이 숫자 지표를 직접 언급했습니다. 분위기는 급하게 베팅하기보다, 근거를 확인하고 천천히 가자는 쪽으로 모였습니다.
- [매크로 담당자] 저는 매크로 담당자 입장에서 '고금리·강달러·고VIX와 한국 내수 둔화로 위험회피가 우세하나, 20일 상승·수출 호조가 상충해 보수적 관망이 필요합니다.' 의견을 유지합니다. 근거 숫자는 foreign_net=-8004억, dxy=105.93입니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.korea_macro_context, snapshot.market_summary.note, snapshot.flow_summary.foreign_net, snapshot.macro.daily.us10y, snapshot.macro.daily.dxy, snapshot.macro.daily.vix, snapshot.macro.monthly.cpi_yoy, snapshot.macro.monthly.nfp_change
- [수급 담당자] 저는 수급 담당자 입장에서 '연준/금리·고환율·관세 부담 속 KOSPI 중심 외국인 대규모 이탈과 5일 약세가 이어지며 개인 저가매수에도 방어적 수급 국면입니다.' 의견을 유지합니다. 근거 숫자는 foreign_net=-8004억, vix=24.6입니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.flow_summary.foreign_net, snapshot.korean_market_flow, snapshot.markets.fx.usdkrw, snapshot.macro.daily.us10y, snapshot.macro.structural.fed_funds_rate, snapshot.markets.volatility.vix, snapshot.cumulative_context.kospi_5d_cum_pct, snapshot.cumulative_context.kospi_20d_cum_pct
- [섹터 담당자] 저는 섹터 담당자 입장에서 '반도체·AI 정책 호재에도 연준 긴축·달러 강세·외국인 매도와 5일 누적 약세가 맞물려 보수적 섹터 접근이 유효합니다.' 의견을 유지합니다. 근거 숫자는 foreign_net=-8004억입니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.news_headlines, snapshot.sector_moves, snapshot.markets.kr.kospi_pct, snapshot.markets.us.nasdaq_pct, snapshot.flow_summary.foreign_net, snapshot.cumulative_context.kospi_5d_cum_pct, snapshot.cumulative_context.kospi_20d_cum_pct, snapshot.cumulative_context.vix_5d_avg
- [리스크 담당자] 저는 리스크 담당자 입장에서 '코스피 5일 -5.57%·VIX 24.61·외국인 -8,004억 등 다일간 위험회피 신호가 뚜렷하나 신용·20일 추세는 완충돼 경계 대응이 필요함.' 의견을 유지합니다. 근거 숫자는 foreign_net=-8004억, vix=24.6입니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.markets.kr.kospi_pct, snapshot.cumulative_context.kospi_5d_cum_pct, snapshot.cumulative_context.kospi_20d_cum_pct, snapshot.flow_summary.foreign_net, snapshot.markets.us.sp500_pct, snapshot.markets.volatility.vix, snapshot.cumulative_context.vix_5d_avg, snapshot.macro.daily.us10y
- [이익모멘텀 담당자] 저는 이익모멘텀 담당자 입장에서 '실적 추정치 방향성이 중립(0.0)이고 내수 둔화·수출 호조 및 금리·관세 변수가 엇갈려 가이던스 확인 전 중립을 유지합니다.' 의견을 유지합니다. 근거 숫자는 foreign_net=-8004억입니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.phase_two_signals.earnings_signal_score, snapshot.korea_macro_context, snapshot.news_headlines, snapshot.cumulative_context.kospi_5d_cum_pct, snapshot.cumulative_context.kospi_20d_cum_pct, snapshot.cumulative_context.vix_5d_avg, snapshot.flow_summary.foreign_net, snapshot.macro.daily.us10y
- [브레드스 담당자] 저는 브레드스 담당자 입장에서 '코스피 5일 급락과 고변동성·외국인 매도로 단기 위험회피 우세이나 20일 추세와 코스닥 방어로 확산 강도는 제한적입니다.' 의견을 유지합니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.markets.kr.kospi_pct, snapshot.markets.kr.kosdaq_pct, snapshot.markets.us.sp500_pct, snapshot.cumulative_context.kospi_5d_cum_pct, snapshot.cumulative_context.kospi_20d_cum_pct, snapshot.cumulative_context.vix_5d_avg, snapshot.cumulative_context.reversal_signal, snapshot.phase_two_signals.breadth_signal_score
- [유동성 담당자] 저는 유동성 담당자 입장에서 '고금리·강달러와 5일 평균 23.57의 높은 VIX, 유동성 위축으로 단기 위험회피가 우세해 보수적 접근이 필요합니다.' 의견을 유지합니다. 근거 숫자는 real_rate=2.78%, dxy=105.93입니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.macro.daily.us10y, snapshot.macro.structural.real_rate, snapshot.macro.daily.dxy, snapshot.macro.daily.vix, snapshot.cumulative_context.vix_5d_avg, snapshot.cumulative_context.usdkrw_5d_change_pct, snapshot.cumulative_context.kospi_5d_cum_pct, snapshot.phase_two_signals.liquidity_signal_score
- 라운드 결론: 의장 정리: 오늘 다수 의견은 리스크 오프입니다. 근거는 KOSPI -1.98%, USD/KRW 1324.77(+0.31%), VIX 24.6, 외국인 -8004억이고, 뉴스는 금리·변동성·지정학 이슈 중심의 경계 톤입니다. 따라서 비중은 방어적으로 유지하고, 변동성 완화 전까지 공격적 확대는 미룹니다.

## 7) 이견 사항
- 단기 위험회피를 기업 실적 전망에 반영할 범위: 다수=수급·리스크 담당자 등 6명은 외국인 순매도, 코스피 5일 약세, 미국 변동성 상승을 근거로 단기 위험회피가 우세하다고 판단했다., 소수=이익모멘텀 담당자는 실적 추정치 신호가 0.0이고 내수와 수출 지표가 엇갈려 기업 실적 전망을 확인할 때까지 중립을 유지했다., 에이전트=[이익모멘텀 담당자]
  - 의미: 외국인 매도와 주가 하락은 단기 경계를 뒷받침하며, 기업 실적 전망을 낮출 근거는 추가 확인이 필요하다.

## 8) AI 원문 응답 (디버깅/검토용)
### 매크로 담당자
```text
{"agent_name": "MACRO", "core_claims": ["미 10년물 4.86%·달러지수 105.93·VIX 24.61(5일 평균 23.57)과 코스피 5일 -5.57%·외국인 -8,004억으로 위험회피가 우세하나, 20일 +2.53%·HY OAS 3.8%를 감안하면 추세 단정은 이릅니다.", "미국은 CPI 전년비 3.73%·PCE 3.84%와 실질금리 2.78% 부담 속에 NFP -6.0이 겹쳐 긴축과 둔화 우려가 공존하며, 일별 달러·환율 변동성 확대에 따른 거시 불확실성이 높습니다.", "한국 월별(중기)은 2026년 10월 선행지수 전월비 -0.4p·소매판매 -4.2%와 11월 소비자심리 -2.3p가 부진하나, 11월 수출금액지수 전년비 +105.6%·10월 실업률 2.5%(전월비 -0.1%p)는 일별 급락과 상충하며 11월 한국 CPI(+2.73%)는 해석을 유보합니다."], "korean_comment": "고금리·강달러·고VIX와 한국 내수 둔화로 위험회피가 우세하나, 20일 상승·수출 호조가 상충해 보수적 관망이 필요합니다.", "regime_tag": "RISK_OFF", "evidence_ids": ["snapshot.korea_macro_context", "snapshot.market_summary.note", "snapshot.flow_summary.foreign_net", "snapshot.macro.daily.us10y", "snapshot.macro.daily.dxy", "snapshot.macro.daily.vix", "snapshot.macro.monthly.cpi_yoy", "snapshot.macro.monthly.nfp_change", "snapshot.cumulative_context.kospi_5d_cum_pct", "snapshot.cumulative_context.kospi_20d_cum_pct"], "confidence": "MED"}
```
### 수급 담당자
```text
{"agent_name": "FLOW", "core_claims": ["[키워드: 연준/금리·고환율·관세/정책 리스크] 전체 외국인 -8004억 매도가 KOSPI(-7257억, KOSDAQ -747억)에 집중됐습니다. 연준(3.88%)·US10Y 4.86%·원달러 1324.77(거시 1328.58 괴리, 5일 +0.57%) 부담의 환율발 유출과 20일 +2.53% 후 차익실현이 겹쳤습니다.", "개인 +5360억(KOSPI +4415·KOSDAQ +945)과 기관 +1973억(KOSPI +2084·KOSDAQ -111)이 유입됐으나, KOSPI 5일 -5.57% 속 개인 매수는 반도체/AI 기대에도 환율·금리 부담과 레버리지 미제공으로 지속력이 불확실합니다.", "미국 VIX 24.61(5일 23.57)은 미국 지표로 국내 변동성 직접 판단 제한적 (VKOSPI 미제공)이며, HY OAS 3.8%·IG OAS 0.99%는 안정적입니다. 한국 중기 배경은 26.10월 경기·생산 전월비·11월 심리 전월비 부진과 11월 수출금액 전년동월비 상승이 상충합니다."], "korean_comment": "연준/금리·고환율·관세 부담 속 KOSPI 중심 외국인 대규모 이탈과 5일 약세가 이어지며 개인 저가매수에도 방어적 수급 국면입니다.", "regime_tag": "RISK_OFF", "evidence_ids": ["snapshot.flow_summary.foreign_net", "snapshot.korean_market_flow", "snapshot.markets.fx.usdkrw", "snapshot.macro.daily.us10y", "snapshot.macro.structural.fed_funds_rate", "snapshot.markets.volatility.vix", "snapshot.cumulative_context.kospi_5d_cum_pct", "snapshot.cumulative_context.kospi_20d_cum_pct", "snapshot.news_headlines", "snapshot.korea_macro_context"], "confidence": "MED"}
```
### 섹터 담당자
```text
{"agent_name": "SECTOR", "core_claims": ["헤드라인은 연준 긴축·달러 강세·대미투자 및 관세 협의 등 거시·정책 경계 신호가 우세하며, 반도체·AI·피지컬AI 투자 정책은 선별적 방어 테마로 혼재합니다(개별 섹터 등락은 n/a).", "일별 코스피(-1.98%)·나스닥(-1.18%) 하락과 외국인 -8,004억원 순매도에 더해 5일 누적 코스피 -5.57%·VIX 5일 평균 23.57이 이어져 단기 위험회피 흐름이 뚜렷합니다(20일 누적 +2.53%).", "중기 배경인 한국 월별 지표는 2026년 10월 생산·투자·소비·경기지수 및 11월 심리가 전월 대비 부진하나, 11월 수출금액지수(전년 동월 대비 +105.62%)와 10월 실업률(-0.1%p) 개선이 상충합니다."], "korean_comment": "반도체·AI 정책 호재에도 연준 긴축·달러 강세·외국인 매도와 5일 누적 약세가 맞물려 보수적 섹터 접근이 유효합니다.", "regime_tag": "RISK_OFF", "evidence_ids": ["snapshot.news_headlines", "snapshot.sector_moves", "snapshot.markets.kr.kospi_pct", "snapshot.markets.us.nasdaq_pct", "snapshot.flow_summary.foreign_net", "snapshot.cumulative_context.kospi_5d_cum_pct", "snapshot.cumulative_context.kospi_20d_cum_pct", "snapshot.cumulative_context.vix_5d_avg", "snapshot.macro.daily.dxy", "snapshot.korea_macro_context"], "confidence": "MED"}
```
### 리스크 담당자
```text
{"agent_name": "RISK", "core_claims": ["코스피 일간 -1.98%·5일 누적 -5.57%, 미국 S&P500 -1.15% 하락과 외국인 -8,004억 순매도, VIX 24.61(5일 평균 23.57) 지속으로 다일간 리스크 회피 신호가 구체적임.", "다만 코스피 20일 누적 +2.53%와 미국 HY OAS 3.80%·VIX(24.61)<VIX3M(25.06)으로 신용·변동성 패닉은 제한적이며, 미국 10년물 4.86%·DXY 105.93이 금리·환율 부담으로 작용함.", "중기 배경인 한국 월별 지표는 2026년 10월 경기·생산·소비(전월 대비)와 11월 심리(전월 대비)가 둔화됐으나, 10월 실업률(-0.1%p 전월비)과 11월 수출금액지수(+105.62% 전년동월비)가 상충해 단독 전망 근거로는 제한적임."], "korean_comment": "코스피 5일 -5.57%·VIX 24.61·외국인 -8,004억 등 다일간 위험회피 신호가 뚜렷하나 신용·20일 추세는 완충돼 경계 대응이 필요함.", "regime_tag": "RISK_OFF", "evidence_ids": ["snapshot.markets.kr.kospi_pct", "snapshot.cumulative_context.kospi_5d_cum_pct", "snapshot.cumulative_context.kospi_20d_cum_pct", "snapshot.flow_summary.foreign_net", "snapshot.markets.us.sp500_pct", "snapshot.markets.volatility.vix", "snapshot.cumulative_context.vix_5d_avg", "snapshot.macro.daily.us10y", "snapshot.macro.structural.hy_oas", "snapshot.korea_macro_context"], "confidence": "MED"}
```
### 이익모멘텀 담당자
```text
{"agent_name": "EARNINGS-REVISION", "core_claims": ["실적 신호 점수(0.0)와 5일 코스피 -5.57%·20일 +2.53% 혼조를 고려하면 반도체·AI 투자 발언은 단기 헤드라인에 그쳐 추세적 이익 추정치 상향 확인이 필요합니다.", "중기 한국 거시는 2026년 10월 전월비 생산(-2.1%)·소매(-4.2%)·가동률(-2.9%) 둔화와 11월 전년동월비 수출금액지수(+105.6%)가 상충하며 10월 전년동월비 PPI(+7.2%)의 마진 영향도 단정하기 어렵습니다.", "일별 외국인 -8004억원 순매도, 미국 10년물 금리 4.86% 및 연준 긴축·관세 협의 헤드라인은 기업 가이던스 가시성과 밸류에이션 부담을 높여 보수적 실적 점검이 필요합니다."], "korean_comment": "실적 추정치 방향성이 중립(0.0)이고 내수 둔화·수출 호조 및 금리·관세 변수가 엇갈려 가이던스 확인 전 중립을 유지합니다.", "regime_tag": "NEUTRAL", "evidence_ids": ["snapshot.phase_two_signals.earnings_signal_score", "snapshot.korea_macro_context", "snapshot.news_headlines", "snapshot.cumulative_context.kospi_5d_cum_pct", "snapshot.cumulative_context.kospi_20d_cum_pct", "snapshot.cumulative_context.vix_5d_avg", "snapshot.flow_summary.foreign_net", "snapshot.macro.daily.us10y", "snapshot.markets.kr.kospi_pct", "snapshot.markets.fx.usdkrw"], "confidence": "LOW"}
```
### 브레드스 담당자
```text
{"agent_name": "BREADTH/TECHNICAL", "core_claims": ["미 3대 지수(-1%대)와 코스피(-1.98%)가 동반 약세를 보였고, 코스피 5일 누적(-5.57%)·일변동성(2.33%) 확대 속 기술적 반전 신호도 부재합니다.", "VIX가 24.61(5일 평균 23.57)로 높고 VIX3M(25.06)과 격차가 좁아 단기 경계감이 크나, 코스피 20일(+2.53%)·코스닥 5일(+0.55%)은 방어적 차별화를 보입니다.", "외국인 순매도(-8,004억)가 대형주에 집중되고 브레드스 점수(0.016)가 미약하며, 중기 배경인 한국 경기(2026년 10월 전월비 둔화)와 수출(2026년 11월 전년비 증가)도 엇갈립니다."], "korean_comment": "코스피 5일 급락과 고변동성·외국인 매도로 단기 위험회피 우세이나 20일 추세와 코스닥 방어로 확산 강도는 제한적입니다.", "regime_tag": "RISK_OFF", "evidence_ids": ["snapshot.markets.kr.kospi_pct", "snapshot.markets.kr.kosdaq_pct", "snapshot.markets.us.sp500_pct", "snapshot.cumulative_context.kospi_5d_cum_pct", "snapshot.cumulative_context.kospi_20d_cum_pct", "snapshot.cumulative_context.vix_5d_avg", "snapshot.cumulative_context.reversal_signal", "snapshot.phase_two_signals.breadth_signal_score", "snapshot.flow_summary.foreign_net", "snapshot.korea_macro_context"], "confidence": "MED"}
```
### 유동성 담당자
```text
{"agent_name": "LIQUIDITY/POLICY", "core_claims": ["미국 10년물 금리 4.86%·실질금리 2.78%와 DXY 105.93 강세, 연준 긴축 헤드라인 속 유동성 신호(-0.067)가 긴축적 위험회피 환경을 시사합니다.", "일별·누적 시장에서 VIX 24.61(5일 평균 23.57), 원/달러 5일 +0.57%, 코스피 5일 -5.57%(20일 +2.53%, 반전 없음)로 변동성 부담이 지속됩니다.", "중기 한국 배경은 26년 10월 경기·생산과 11월 심리(전월비 둔화)가 10월 실업률(전월비 개선)·11월 수출금액지수(전년동월비 증가)와 상충하고 11월 물가(전년동월비 2.73%)는 맥락 확인이 필요합니다."], "korean_comment": "고금리·강달러와 5일 평균 23.57의 높은 VIX, 유동성 위축으로 단기 위험회피가 우세해 보수적 접근이 필요합니다.", "regime_tag": "RISK_OFF", "evidence_ids": ["snapshot.macro.daily.us10y", "snapshot.macro.structural.real_rate", "snapshot.macro.daily.dxy", "snapshot.macro.daily.vix", "snapshot.cumulative_context.vix_5d_avg", "snapshot.cumulative_context.usdkrw_5d_change_pct", "snapshot.cumulative_context.kospi_5d_cum_pct", "snapshot.phase_two_signals.liquidity_signal_score", "snapshot.news_headlines", "snapshot.korea_macro_context"], "confidence": "MED"}
```