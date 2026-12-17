# 데일리 AI 투자위원회 리포트

- 시장 기준일: **2026-12-17**
- 생성 시각(UTC): `2026-12-17T00:58:08.772077+00:00`

## 1) 한눈에 보기
- **위원회 합의**: 위원회는 방어적 입장을 채택하고 위험 노출을 줄입니다.
- **국면 투표**: NEUTRAL=5, RISK_ON=0, RISK_OFF=2
- **다수 국면**: NEUTRAL

## 2) 운영 가이드
- [OpsGuidanceLevel.OK/유지] Keep exposure focused on resilience.
- [OpsGuidanceLevel.CAUTION/주의] Favor defensive positioning.
- [OpsGuidanceLevel.AVOID/회피] Avoid high-beta risk assets.

## 3) 시장/매크로 스냅샷
- **국내 지수**: KOSPI +1.97% / KOSDAQ +1.07%
- **미국 지수**: S&P500 -1.30% / NASDAQ +1.48% / DOW -1.20%
- **환율/변동성**: USD/KRW 1353.95 (-0.03%) / VIX 23.8
- **시장 요약 노트**: KOSPI 1.97%, USD/KRW 1353.95. Headlines loaded. Flows loaded.
- **수급 요약**: 외국인 -1379억 / 기관 +2024억 / 개인 -734억
- **일간 매크로**: 미10년 4.89% / 미2년 4.28% / 2-10 0.62%p / DXY 106.59
- **월간 매크로**: 실업률 4.00% / CPI YoY 3.73% / Core CPI YoY 2.93% / PMI n/a
- **분기/구조**: GDP QoQ 연율 4.30% / 기준금리 3.88% / 실질금리 2.80%

## 4) 위원회 핵심 포인트
- 다수 국면 태그: RISK_OFF.
  ↳ 출처: `regime_tuner`
- 코스피는 1.97%, 코스닥은 1.07% 올랐다. 기관은 두 시장에서 총 2,024억원을 순매수했고, 외국인은 코스피에서 1,616억원을 순매도하고 코스닥에서 237억원을 순매수했다.
  ↳ 출처: `market_data, flow_data`
- 코스피는 5거래일 누적 3.84% 하락, 20거래일 누적 1.33% 상승이다. 원·달러 5거래일 상승률 2.12%와 미국 주요 지수 간 엇갈림을 감안하면 반등의 지속성에 대한 확신은 낮다.
  ↳ 출처: `cumulative_context, market_data, news`

## 5) AI 에이전트 의견
### 매크로 담당자
- 한줄 요약: 고금리·고변동성과 한국 10~11월 중기 경기·내수 둔화가 일간 반등과 상충해 보수적 위험회피 관점이 적절합니다.
- 국면 태그: RISK_OFF / 신뢰도: MED
- 핵심 주장: 미 10년물 국채금리 4.89%, 실질금리 2.80%, DXY 106.59와 VIX 23.77(5일 평균 24.23)의 긴축·고변동성 환경에 미 CPI 3.73%·NFP -6.0의 경기·물가 상충이 겹쳐 보수적 경계가 필요합니다.
- 핵심 주장: 한국 월별 지표(ECOS)는 2026년 10월 선행·동행지수(전월비 각 -0.4p)·생산·소비와 11월 심리(전월비)가 둔화된 반면 11월 수출금액지수(전년비 +105.6%)는 강해 일간 코스피 반등(+1.97%)과 상충합니다.
- 핵심 주장: 일간 코스피(+1.97%)·나스닥(+1.48%) 반등에도 5일 누적 코스피 -3.84%·원/달러 +2.12%, 외국인 순매도(-1379억), S&P500(-1.30%) 약세가 이어져 추세 전환을 단정하기 어렵습니다.

### 수급 담당자
- 한줄 요약: 기관 주도 반등 속 외국인 KOSPI 매도·개인 이탈과 고금리·고환율 압박이 교차하는 중립적 경계 수급 국면.
- 국면 태그: NEUTRAL / 신뢰도: MED
- 핵심 주장: [연준/고금리·고환율·반도체/AI] 전체 기관(+2024억; KOSPI +1735·KOSDAQ +289)이 주도했고, 외국인(-1379억)은 KOSPI(-1616억) 매도·KOSDAQ(+237억) 매수로 갈렸으며 개인(-734억; KOSPI -204·KOSDAQ -530) 동반 매도로 흡수력은 부재함.
- 핵심 주장: 외국인 KOSPI 매도는 US10Y 4.89%·기준금리 3.88%·5일 USD/KRW +2.12%(1353.95) 부담과 연준 금리인상·AI 경계론 속 환율성 이탈·비중조절 성격이며, HY OAS 3.91·IG OAS 1.03·미 VIX 23.77이나 국내 변동성 직접 판단 제한적 (VKOSPI 미제공).
- 핵심 주장: KOSPI 당일 +1.97%이나 5일 -3.84%·20일 +1.33%·미 VIX 5일평균 24.23으로 추세 전환 단정은 이르며, 국내 중기 배경은 26.10월 경기·생산·소비 및 11월 심리 전월비 부진과 11월 수출금액 전년비 개선이 상충(11월 물가 별도 확인).

### 섹터 담당자
- 한줄 요약: AI 반도체 강세에 따른 반등과 고금리·연준 경계감, 5일 누적 하락·한국 거시 혼조가 맞물려 중립 시각이 적절합니다.
- 국면 태그: NEUTRAL / 신뢰도: MED
- 핵심 주장: 핵심 키워드는 반도체/AI와 금리/연준·인플레이션이며, 나스닥(+1.48%)과 코스피(+1.97%)는 AI 반도체 강세와 기관 순매수(+2024억)로 반등했으나 S&P500(-1.30%)·외국인 매도(-1379억)와 엇갈립니다.
- 핵심 주장: 미 10년물 금리(4.895%)와 연준 부의장의 AI 투자 경계 발언, VIX 5일 평균 24.23·코스피 5일 누적 -3.84%가 부담이며 업종별 등락 데이터는 미집계 상태입니다.
- 핵심 주장: 중기 배경인 한국 지표는 2026년 10월 전산업생산(-2.12%·전월비)·선행지수(-0.4p·전월비)와 11월 소비자심리(-2.3p·전월비)가 부진한 반면 11월 수출금액지수(+105.62%·전년 동월비)는 호조로 상충합니다.

### 리스크 담당자
- 한줄 요약: 고금리·5일 변동성과 10~11월 한국 내수 둔화는 부담이나 신용스프레드 안정·20일 상승·기관 매수로 중립을 유지한다.
- 국면 태그: NEUTRAL / 신뢰도: MED
- 핵심 주장: 최근 5거래일 코스피 누적 -3.84%, 원/달러 +2.12%, VIX 5일 평균 24.23과 미 10년물 금리 4.895%·외국인 순매도(-1,379억)는 단기 경계 요인이다.
- 핵심 주장: 다만 HY OAS 3.91%로 신용경색 징후가 제한적이고 VIX(23.77)<VIX3M(24.51) 정상 구조와 코스피 20일 +1.33%·기관 순매수(+2,024억)가 하방을 지지한다.
- 핵심 주장: 중기 한국 경기 배경은 2026년 10월 선행·동행지수·전산업생산과 11월 소비자심리의 전월 대비 하락이 부담이나, 11월 수출금액지수의 전년 동월 대비 급증이 상충해 단정적 위험회피는 이르다.

### 이익모멘텀 담당자
- 한줄 요약: AI 반도체 반등에도 실적 신호 중립과 미 고금리·한국 내수 부진이 엇갈려, 추세적 이익 상향 확인 전까지 중립 관망이 적절합니다.
- 국면 태그: NEUTRAL / 신뢰도: MED
- 핵심 주장: 실적 신호 점수(0.0)가 중립인 가운데 나스닥(+1.48%)·코스피(+1.97%) 반등은 AI 반도체 헤드라인 영향이 커, 코스피 5일 누적(-3.84%)과 S&P500(-1.30%) 대비 추세적 이익 상향으로 단정하기 어렵습니다.
- 핵심 주장: 미 10년물 금리(4.895%)·실질금리(2.805%) 상승과 연준의 AI 투자 과열 경계, VIX 5일 평균(24.23)은 기업 자금조달 및 이익 추정치 상향 폭을 제약하는 요인입니다.
- 핵심 주장: 한국 중기 배경은 2026년 10월 생산(-2.12%, 전월비)·소매(-4.20%, 전월비)와 11월 소비자심리(-2.3p, 전월차) 부진 속 11월 수출금액지수(+105.62%, 전년동월비) 급증이 상충하며 10월 PPI(+7.21%, 전년동월비)는 맥락 확인이 필요합니다.

### 브레드스 담당자
- 한줄 요약: 국내 반등에도 미국 지수 편중과 5일 누적 약세·고변동성이 지속돼 반전 확인 전 중립 기조가 적절합니다.
- 국면 태그: NEUTRAL / 신뢰도: MED
- 핵심 주장: 국내 증시는 코스피(+1.97%)·코스닥(+1.07%) 동반 반등했으나, 미국은 나스닥(+1.48%) 강세 대비 S&P500(-1.30%)·다우(-1.20%) 하락으로 지수 간 확산력이 취약하다.
- 핵심 주장: 코스피 20일 누적은 +1.33%이나 5일 누적 -3.84%, 일평균 변동폭 2.32%, VIX 23.77(5일 평균 24.23) 및 반전 신호 부재(false)로 단기 변동성 국면이 지속 중이다.
- 핵심 주장: 코스피 반등은 기관(+1735억) 주도 속 외국인(-1616억) 매도가 이어졌고, 중기 배경인 한국 2026년 10~11월 경기·심리(전월비) 둔화와 11월 수출(전년비) 급증이 상충해 중립이다.

### 유동성 담당자
- 한줄 요약: 미 고금리·강달러·고변동성과 연준 매파 기조가 5일 누적 환율·증시 압박으로 이어져 보수적 위험회피 스탠스가 적절합니다.
- 국면 태그: RISK_OFF / 신뢰도: MED
- 핵심 주장: 미 국채 10년물 4.89%·실질금리 2.80%와 미 CPI 3.73%·PCE 3.84%, 연준 매파 발언 및 달러인덱스 106.59가 긴축적 유동성 압력을 높입니다.
- 핵심 주장: 일별 코스피 반등(+1.97%)에도 5일 누적 -3.84%, 원/달러 5일 +2.12%, VIX 5일 평균 24.23과 외국인 순매도(-1,379억)가 경계 요인이나, HY OAS 3.91·VIX3M 24.51은 급격한 신용경색 전 단계를 시사합니다.
- 핵심 주장: 중기 한국 배경은 2026년 10월 선행지수(전월차 -0.4p)·소매판매(전월비 -4.20%) 둔화와 11월 수출금액지수(전년동월비 +105.62%) 강세가 상충하며, 11월 한국 CPI(전년동월비 +2.73%)는 맥락 확인이 필요합니다.

## 6) 에이전트 회의록(1라운드)
- 라운드: 1
- 지표 활용 체크: 7/7명이 수치형 지표 근거를 인용했습니다.
- 진행 메모: 오늘은 7명 중 3명이 숫자 지표를 직접 언급했습니다. 분위기는 급하게 베팅하기보다, 근거를 확인하고 천천히 가자는 쪽으로 모였습니다.
- [매크로 담당자] 저는 매크로 담당자 입장에서 '고금리·고변동성과 한국 10~11월 중기 경기·내수 둔화가 일간 반등과 상충해 보수적 위험회피 관점이 적절합니다.' 의견을 유지합니다. 근거 숫자는 kospi_change_pct=+1.97%, foreign_net=-1379억입니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.korea_macro_context, snapshot.market_summary.kospi_change_pct, snapshot.markets.us.sp500_pct, snapshot.flow_summary.foreign_net, snapshot.macro.daily.us10y, snapshot.macro.daily.dxy, snapshot.macro.monthly.cpi_yoy, snapshot.macro.monthly.nfp_change
- [수급 담당자] 저는 수급 담당자 입장에서 '기관 주도 반등 속 외국인 KOSPI 매도·개인 이탈과 고금리·고환율 압박이 교차하는 중립적 경계 수급 국면.' 의견을 유지합니다. 근거 숫자는 vix=23.8입니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.flow_summary.note, snapshot.korean_market_flow, snapshot.markets.kr.kospi_pct, snapshot.markets.fx.usdkrw, snapshot.macro.daily.us10y, snapshot.macro.structural.hy_oas, snapshot.markets.volatility.vix, snapshot.news_headlines
- [섹터 담당자] 저는 섹터 담당자 입장에서 'AI 반도체 강세에 따른 반등과 고금리·연준 경계감, 5일 누적 하락·한국 거시 혼조가 맞물려 중립 시각이 적절합니다.' 의견을 유지합니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.news_headlines, snapshot.sector_moves, snapshot.markets.kr.kospi_pct, snapshot.markets.us.nasdaq_pct, snapshot.markets.us.sp500_pct, snapshot.flow_summary.note, snapshot.macro.daily.us10y, snapshot.cumulative_context.kospi_5d_cum_pct
- [리스크 담당자] 저는 리스크 담당자 입장에서 '고금리·5일 변동성과 10~11월 한국 내수 둔화는 부담이나 신용스프레드 안정·20일 상승·기관 매수로 중립을 유지한다.' 의견을 유지합니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.cumulative_context.kospi_5d_cum_pct, snapshot.cumulative_context.kospi_20d_cum_pct, snapshot.cumulative_context.usdkrw_5d_change_pct, snapshot.cumulative_context.vix_5d_avg, snapshot.macro.daily.vix, snapshot.macro.daily.vix3m, snapshot.macro.daily.us10y, snapshot.macro.structural.hy_oas
- [이익모멘텀 담당자] 저는 이익모멘텀 담당자 입장에서 'AI 반도체 반등에도 실적 신호 중립과 미 고금리·한국 내수 부진이 엇갈려, 추세적 이익 상향 확인 전까지 중립 관망이 적절합니다.' 의견을 유지합니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.phase_two_signals.earnings_signal_score, snapshot.news_headlines, snapshot.markets.kr.kospi_pct, snapshot.markets.us.nasdaq_pct, snapshot.markets.us.sp500_pct, snapshot.cumulative_context.kospi_5d_cum_pct, snapshot.cumulative_context.vix_5d_avg, snapshot.macro.daily.us10y
- [브레드스 담당자] 저는 브레드스 담당자 입장에서 '국내 반등에도 미국 지수 편중과 5일 누적 약세·고변동성이 지속돼 반전 확인 전 중립 기조가 적절합니다.' 의견을 유지합니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.markets.kr.kospi_pct, snapshot.markets.kr.kosdaq_pct, snapshot.markets.us.sp500_pct, snapshot.markets.us.nasdaq_pct, snapshot.cumulative_context.kospi_5d_cum_pct, snapshot.cumulative_context.kospi_20d_cum_pct, snapshot.cumulative_context.vix_5d_avg, snapshot.cumulative_context.reversal_signal
- [유동성 담당자] 저는 유동성 담당자 입장에서 '미 고금리·강달러·고변동성과 연준 매파 기조가 5일 누적 환율·증시 압박으로 이어져 보수적 위험회피 스탠스가 적절합니다.' 의견을 유지합니다. 근거 숫자는 real_rate=2.80%, dxy=106.59입니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.macro.daily.us10y, snapshot.macro.structural.real_rate, snapshot.macro.daily.dxy, snapshot.macro.daily.vix3m, snapshot.macro.structural.hy_oas, snapshot.macro.monthly.pce_yoy, snapshot.cumulative_context.usdkrw_5d_change_pct, snapshot.cumulative_context.vix_5d_avg
- 라운드 결론: 의장 정리: 오늘 다수 의견은 중립입니다. 근거는 KOSPI +1.97%, USD/KRW 1353.95(-0.03%), VIX 23.8, 외국인 -1379억이고, 뉴스는 반등·회복 기대가 섞인 완화 톤입니다. 따라서 중립 비중을 유지하면서 확인된 시그널에서만 선별 대응합니다.

## 7) 이견 사항
- 기관 주도 반등을 중립으로 볼지 위험회피로 볼지: 다수=수급·섹터·리스크·이익모멘텀·시장 폭 담당자 5명은 기관 순매수와 코스피 20거래일 누적 상승을 감안해 중립을 유지한다., 소수=매크로 담당자는 한국 내수 둔화와 고변동성을, 유동성 담당자는 미국 고금리와 달러 강세를 들어 위험회피를 선호한다., 에이전트=[macro, liquidity]
  - 의미: 기관 매수는 당일 지수를 지탱했지만 외국인의 코스피 매도와 최근 환율 상승은 반등의 지속성에 대한 확신을 낮춘다.

## 8) AI 원문 응답 (디버깅/검토용)
### 매크로 담당자
```text
{"agent_name": "MACRO", "core_claims": ["미 10년물 국채금리 4.89%, 실질금리 2.80%, DXY 106.59와 VIX 23.77(5일 평균 24.23)의 긴축·고변동성 환경에 미 CPI 3.73%·NFP -6.0의 경기·물가 상충이 겹쳐 보수적 경계가 필요합니다.", "한국 월별 지표(ECOS)는 2026년 10월 선행·동행지수(전월비 각 -0.4p)·생산·소비와 11월 심리(전월비)가 둔화된 반면 11월 수출금액지수(전년비 +105.6%)는 강해 일간 코스피 반등(+1.97%)과 상충합니다.", "일간 코스피(+1.97%)·나스닥(+1.48%) 반등에도 5일 누적 코스피 -3.84%·원/달러 +2.12%, 외국인 순매도(-1379억), S&P500(-1.30%) 약세가 이어져 추세 전환을 단정하기 어렵습니다."], "korean_comment": "고금리·고변동성과 한국 10~11월 중기 경기·내수 둔화가 일간 반등과 상충해 보수적 위험회피 관점이 적절합니다.", "regime_tag": "RISK_OFF", "evidence_ids": ["snapshot.korea_macro_context", "snapshot.market_summary.kospi_change_pct", "snapshot.markets.us.sp500_pct", "snapshot.flow_summary.foreign_net", "snapshot.macro.daily.us10y", "snapshot.macro.daily.dxy", "snapshot.macro.monthly.cpi_yoy", "snapshot.macro.monthly.nfp_change", "snapshot.cumulative_context.kospi_5d_cum_pct", "snapshot.cumulative_context.vix_5d_avg"], "confidence": "MED"}
```
### 수급 담당자
```text
{"agent_name": "FLOW", "core_claims": ["[연준/고금리·고환율·반도체/AI] 전체 기관(+2024억; KOSPI +1735·KOSDAQ +289)이 주도했고, 외국인(-1379억)은 KOSPI(-1616억) 매도·KOSDAQ(+237억) 매수로 갈렸으며 개인(-734억; KOSPI -204·KOSDAQ -530) 동반 매도로 흡수력은 부재함.", "외국인 KOSPI 매도는 US10Y 4.89%·기준금리 3.88%·5일 USD/KRW +2.12%(1353.95) 부담과 연준 금리인상·AI 경계론 속 환율성 이탈·비중조절 성격이며, HY OAS 3.91·IG OAS 1.03·미 VIX 23.77이나 국내 변동성 직접 판단 제한적 (VKOSPI 미제공).", "KOSPI 당일 +1.97%이나 5일 -3.84%·20일 +1.33%·미 VIX 5일평균 24.23으로 추세 전환 단정은 이르며, 국내 중기 배경은 26.10월 경기·생산·소비 및 11월 심리 전월비 부진과 11월 수출금액 전년비 개선이 상충(11월 물가 별도 확인)."], "korean_comment": "기관 주도 반등 속 외국인 KOSPI 매도·개인 이탈과 고금리·고환율 압박이 교차하는 중립적 경계 수급 국면.", "regime_tag": "NEUTRAL", "evidence_ids": ["snapshot.flow_summary.note", "snapshot.korean_market_flow", "snapshot.markets.kr.kospi_pct", "snapshot.markets.fx.usdkrw", "snapshot.macro.daily.us10y", "snapshot.macro.structural.hy_oas", "snapshot.markets.volatility.vix", "snapshot.news_headlines", "snapshot.cumulative_context.kospi_5d_cum_pct", "snapshot.korea_macro_context"], "confidence": "MED"}
```
### 섹터 담당자
```text
{"agent_name": "SECTOR", "core_claims": ["핵심 키워드는 반도체/AI와 금리/연준·인플레이션이며, 나스닥(+1.48%)과 코스피(+1.97%)는 AI 반도체 강세와 기관 순매수(+2024억)로 반등했으나 S&P500(-1.30%)·외국인 매도(-1379억)와 엇갈립니다.", "미 10년물 금리(4.895%)와 연준 부의장의 AI 투자 경계 발언, VIX 5일 평균 24.23·코스피 5일 누적 -3.84%가 부담이며 업종별 등락 데이터는 미집계 상태입니다.", "중기 배경인 한국 지표는 2026년 10월 전산업생산(-2.12%·전월비)·선행지수(-0.4p·전월비)와 11월 소비자심리(-2.3p·전월비)가 부진한 반면 11월 수출금액지수(+105.62%·전년 동월비)는 호조로 상충합니다."], "korean_comment": "AI 반도체 강세에 따른 반등과 고금리·연준 경계감, 5일 누적 하락·한국 거시 혼조가 맞물려 중립 시각이 적절합니다.", "regime_tag": "NEUTRAL", "evidence_ids": ["snapshot.news_headlines", "snapshot.sector_moves", "snapshot.markets.kr.kospi_pct", "snapshot.markets.us.nasdaq_pct", "snapshot.markets.us.sp500_pct", "snapshot.flow_summary.note", "snapshot.macro.daily.us10y", "snapshot.cumulative_context.kospi_5d_cum_pct", "snapshot.cumulative_context.vix_5d_avg", "snapshot.korea_macro_context"], "confidence": "MED"}
```
### 리스크 담당자
```text
{"agent_name": "RISK", "core_claims": ["최근 5거래일 코스피 누적 -3.84%, 원/달러 +2.12%, VIX 5일 평균 24.23과 미 10년물 금리 4.895%·외국인 순매도(-1,379억)는 단기 경계 요인이다.", "다만 HY OAS 3.91%로 신용경색 징후가 제한적이고 VIX(23.77)<VIX3M(24.51) 정상 구조와 코스피 20일 +1.33%·기관 순매수(+2,024억)가 하방을 지지한다.", "중기 한국 경기 배경은 2026년 10월 선행·동행지수·전산업생산과 11월 소비자심리의 전월 대비 하락이 부담이나, 11월 수출금액지수의 전년 동월 대비 급증이 상충해 단정적 위험회피는 이르다."], "korean_comment": "고금리·5일 변동성과 10~11월 한국 내수 둔화는 부담이나 신용스프레드 안정·20일 상승·기관 매수로 중립을 유지한다.", "regime_tag": "NEUTRAL", "evidence_ids": ["snapshot.cumulative_context.kospi_5d_cum_pct", "snapshot.cumulative_context.kospi_20d_cum_pct", "snapshot.cumulative_context.usdkrw_5d_change_pct", "snapshot.cumulative_context.vix_5d_avg", "snapshot.macro.daily.vix", "snapshot.macro.daily.vix3m", "snapshot.macro.daily.us10y", "snapshot.macro.structural.hy_oas", "snapshot.flow_summary.note", "snapshot.korea_macro_context"], "confidence": "MED"}
```
### 이익모멘텀 담당자
```text
{"agent_name": "EARNINGS-REVISION", "core_claims": ["실적 신호 점수(0.0)가 중립인 가운데 나스닥(+1.48%)·코스피(+1.97%) 반등은 AI 반도체 헤드라인 영향이 커, 코스피 5일 누적(-3.84%)과 S&P500(-1.30%) 대비 추세적 이익 상향으로 단정하기 어렵습니다.", "미 10년물 금리(4.895%)·실질금리(2.805%) 상승과 연준의 AI 투자 과열 경계, VIX 5일 평균(24.23)은 기업 자금조달 및 이익 추정치 상향 폭을 제약하는 요인입니다.", "한국 중기 배경은 2026년 10월 생산(-2.12%, 전월비)·소매(-4.20%, 전월비)와 11월 소비자심리(-2.3p, 전월차) 부진 속 11월 수출금액지수(+105.62%, 전년동월비) 급증이 상충하며 10월 PPI(+7.21%, 전년동월비)는 맥락 확인이 필요합니다."], "korean_comment": "AI 반도체 반등에도 실적 신호 중립과 미 고금리·한국 내수 부진이 엇갈려, 추세적 이익 상향 확인 전까지 중립 관망이 적절합니다.", "regime_tag": "NEUTRAL", "evidence_ids": ["snapshot.phase_two_signals.earnings_signal_score", "snapshot.news_headlines", "snapshot.markets.kr.kospi_pct", "snapshot.markets.us.nasdaq_pct", "snapshot.markets.us.sp500_pct", "snapshot.cumulative_context.kospi_5d_cum_pct", "snapshot.cumulative_context.vix_5d_avg", "snapshot.macro.daily.us10y", "snapshot.macro.structural.real_rate", "snapshot.korea_macro_context"], "confidence": "MED"}
```
### 브레드스 담당자
```text
{"agent_name": "breadth_technical", "core_claims": ["국내 증시는 코스피(+1.97%)·코스닥(+1.07%) 동반 반등했으나, 미국은 나스닥(+1.48%) 강세 대비 S&P500(-1.30%)·다우(-1.20%) 하락으로 지수 간 확산력이 취약하다.", "코스피 20일 누적은 +1.33%이나 5일 누적 -3.84%, 일평균 변동폭 2.32%, VIX 23.77(5일 평균 24.23) 및 반전 신호 부재(false)로 단기 변동성 국면이 지속 중이다.", "코스피 반등은 기관(+1735억) 주도 속 외국인(-1616억) 매도가 이어졌고, 중기 배경인 한국 2026년 10~11월 경기·심리(전월비) 둔화와 11월 수출(전년비) 급증이 상충해 중립이다."], "korean_comment": "국내 반등에도 미국 지수 편중과 5일 누적 약세·고변동성이 지속돼 반전 확인 전 중립 기조가 적절합니다.", "regime_tag": "NEUTRAL", "evidence_ids": ["snapshot.markets.kr.kospi_pct", "snapshot.markets.kr.kosdaq_pct", "snapshot.markets.us.sp500_pct", "snapshot.markets.us.nasdaq_pct", "snapshot.cumulative_context.kospi_5d_cum_pct", "snapshot.cumulative_context.kospi_20d_cum_pct", "snapshot.cumulative_context.vix_5d_avg", "snapshot.cumulative_context.reversal_signal", "snapshot.korean_market_flow", "snapshot.korea_macro_context"], "confidence": "MED"}
```
### 유동성 담당자
```text
{"agent_name": "LIQUIDITY/POLICY", "core_claims": ["미 국채 10년물 4.89%·실질금리 2.80%와 미 CPI 3.73%·PCE 3.84%, 연준 매파 발언 및 달러인덱스 106.59가 긴축적 유동성 압력을 높입니다.", "일별 코스피 반등(+1.97%)에도 5일 누적 -3.84%, 원/달러 5일 +2.12%, VIX 5일 평균 24.23과 외국인 순매도(-1,379억)가 경계 요인이나, HY OAS 3.91·VIX3M 24.51은 급격한 신용경색 전 단계를 시사합니다.", "중기 한국 배경은 2026년 10월 선행지수(전월차 -0.4p)·소매판매(전월비 -4.20%) 둔화와 11월 수출금액지수(전년동월비 +105.62%) 강세가 상충하며, 11월 한국 CPI(전년동월비 +2.73%)는 맥락 확인이 필요합니다."], "korean_comment": "미 고금리·강달러·고변동성과 연준 매파 기조가 5일 누적 환율·증시 압박으로 이어져 보수적 위험회피 스탠스가 적절합니다.", "regime_tag": "RISK_OFF", "evidence_ids": ["snapshot.macro.daily.us10y", "snapshot.macro.structural.real_rate", "snapshot.macro.daily.dxy", "snapshot.macro.daily.vix3m", "snapshot.macro.structural.hy_oas", "snapshot.macro.monthly.pce_yoy", "snapshot.cumulative_context.usdkrw_5d_change_pct", "snapshot.cumulative_context.vix_5d_avg", "snapshot.news_headlines", "snapshot.korea_macro_context"], "confidence": "MED"}
```