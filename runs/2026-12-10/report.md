# 데일리 AI 투자위원회 리포트

- 시장 기준일: **2026-12-10**
- 생성 시각(UTC): `2026-12-10T02:57:00.965588+00:00`

## 1) 한눈에 보기
- **위원회 합의**: 기관이 코스피 반등을 주도했지만 외국인 양시장 순매도와 5일 누적 약세가 이어져 연준 회의 전 보수적 중립을 유지한다.
- **국면 투표**: NEUTRAL=7, RISK_ON=0, RISK_OFF=0
- **다수 국면**: NEUTRAL

## 2) 운영 가이드
- [OpsGuidanceLevel.OK/유지] 중립 기조에서 수급과 실적 근거가 함께 확인되는 종목을 선별한다.
- [OpsGuidanceLevel.CAUTION/주의] 연준 회의 이후 원·달러와 외국인 수급, 코스닥의 상승 동참을 확인한다.
- [OpsGuidanceLevel.AVOID/회피] 당일 지수 상승이나 반도체 기사만 근거로 추격 매수하는 것은 피한다.

## 3) 시장/매크로 스냅샷
- **국내 지수**: KOSPI +1.88% / KOSDAQ +0.58%
- **미국 지수**: S&P500 +0.01% / NASDAQ +0.16% / DOW -0.01%
- **환율/변동성**: USD/KRW 1319.26 (+0.11%) / VIX 20.7
- **시장 요약 노트**: KOSPI 1.88%, USD/KRW 1319.26. Headlines loaded. Flows loaded.
- **수급 요약**: 외국인 -860억 / 기관 +2327억 / 개인 -3836억
- **일간 매크로**: 미10년 4.94% / 미2년 4.24% / 2-10 0.69%p / DXY 104.67
- **월간 매크로**: 실업률 4.00% / CPI YoY 4.08% / Core CPI YoY 2.87% / PMI n/a
- **분기/구조**: GDP QoQ 연율 4.30% / 기준금리 3.88% / 실질금리 2.83%

## 4) 위원회 핵심 포인트
- 코스피는 1.88%, 코스닥은 0.58% 올랐다. 기관 순매수 2,327억원 중 2,294억원이 코스피에 집중됐고, 외국인은 양시장에서 총 860억원을 순매도했다.
  ↳ 출처: `market_data, flow_data`
- 코스피 5일 누적 -2.738%와 20일 누적 +1.557%가 엇갈린다. VIX가 5일 평균을 밑돌지만 원·달러는 5일간 0.218% 올라 반등 지속에 대한 확신은 낮다.
  ↳ 출처: `cumulative_context, macro_daily`
- 한국의 10월 경기·생산·소비와 11월 심리는 전월보다 약해졌지만, 10월 수출금액지수는 전년 동월보다 상승했고 실업률은 전월보다 하락했다.
  ↳ 출처: `korea_macro_context`

## 5) AI 에이전트 의견
### 매크로 담당자
- 한줄 요약: 미 고금리·고물가와 한국 내수 지표 둔화가 일간 반등·수출 호조와 상충해, FOMC 전 보수적 중립 관점을 유지합니다.
- 국면 태그: NEUTRAL / 신뢰도: MED
- 핵심 주장: 미국은 10년물 국채금리 4.94%와 소비자물가 전년비 4.08%·PCE 3.84%의 고물가 부담, 비농업고용(-6.0) 둔화가 겹치나 하이일드 스프레드(3.6%)는 안정적이어서 FOMC 전 불확실성이 큽니다.
- 핵심 주장: 일간 코스피(+1.88%) 반등에도 5일 누적(-2.74%) 약세와 VIX 20.73(5일 평균 21.50)·원/달러 1,319원대 변동성이 남아 있어 20일 누적(+1.56%)만으로 위험선호 전환을 단정하기 어렵습니다.
- 핵심 주장: 한국은 2026년 10월 전월비 경기(선행·동행 -0.4p)·전산업생산(-2.12%)·소매판매(-4.20%)와 11월 전월비 소비자심리(-2.3p)가 둔화돼 일간 반등과 상충하나, 10월 수출금액지수(전년비 +107.61%)·실업률(전월비 -0.1%p)은 양호하고 11월 소비자물가(전년비 +2.73%)는 맥락 확인이 필요합니다.

### 수급 담당자
- 한줄 요약: 기관의 KOSPI 순매수가 5일 하락 속 반등을 이끌었으나 외국인 양시장 매도와 FOMC·고금리 경계로 중립 수급 국면이다.
- 국면 태그: NEUTRAL / 신뢰도: MED
- 핵심 주장: [금리/연준·인플레이션·환율·반도체/AI] 전체 기관(+2327억)이 KOSPI(+2294억) 반등(+1.88%)을 주도했고, 외국인(-860억)은 KOSPI(-454억)·KOSDAQ(-406억)에 고루 매도하며 FOMC·캐나다 인상·US10Y(4.94%)·환율(1319.26원) 경계성 이탈을 보였다.
- 핵심 주장: 개인은 전체 -3836억(KOSPI -4290억) 매도 속 KOSDAQ(+454억)만 흡수했으나 5일 하락(KOSPI -2.74%·KOSDAQ -3.44%, 20일 +1.56%) 내 반등으로 지속성은 제한적이며, 미국 VIX(20.73, 5일 21.50)만으로 국내 변동성 직접 판단 제한적 (VKOSPI 미제공)이다.
- 핵심 주장: HY OAS(3.60%)·IG OAS(0.95%) 안정·연준금리(3.88%) 속 5일 환율(+0.22%) 및 us2y(4.24%·4.83%) 불일치에 유의하며, 중기 한국 26년10월 선행(전월비 -0.4p)·소매(-4.2% MoM)·11월 소비심리(-2.3p) 부진과 10월 수출금액지수(+107.6% YoY)가 상충한다.

### 섹터 담당자
- 한줄 요약: 반도체/AI·수출 모멘텀과 금리·인플레·내수 부진이 혼재하고 섹터 등락 정보가 부재해 중립적 신호로 분류됩니다.
- 국면 태그: NEUTRAL / 신뢰도: MED
- 핵심 주장: 섹터 등락 데이터(n/a) 부재 속 헤드라인은 반도체/AI의 성장·투자 충격 경계와 캐나다 금리 인상·FOMC 앞둔 인플레·환율(1,319원대) 부담이 혼재합니다.
- 핵심 주장: 일별 코스피(+1.88%)는 기관 순매수(+2,327억)로 반등했고 20일 누적(+1.56%)은 플러스이나, 외국인 순매도(-860억)·5일 누적 약세(-2.74%)·VIX(20.73)·반전 신호 부재가 부담입니다.
- 핵심 주장: 한국 중기 배경은 2026년 10월 수출금액지수(전년동월비 +107.61%)가 긍정이나 10월 생산·소매판매(전월비 하락)·11월 심리(전월 대비 하락)는 부진해 상충하며 11월 CPI·10월 PPI는 맥락 확인 대상입니다.

### 리스크 담당자
- 한줄 요약: 신용·환율 안정과 VIX 콘탱고로 위험회피 근거는 부족하나 미국 고금리·단기 변동성과 한국 경기 혼조로 중립 유지.
- 국면 태그: NEUTRAL / 신뢰도: MED
- 핵심 주장: VIX(20.73, 5일 평균 21.50)가 VIX3M(22.08) 하회 콘탱고를 유지하고 HY OAS(3.60%)·IG OAS(0.95%)와 원/달러(1319.26, 5일 +0.22%)도 안정적이며 코스피 20일 누적(+1.56%)이 플러스로 급격한 위험회피 근거는 부족함.
- 핵심 주장: 다만 미국 10년물 금리(4.94%)·CPI(전년비 4.08%)·고용(-6.0) 부담과 캐나다 금리 인상·FOMC 경계 속 코스피 5일 누적(-2.74%)·일평균 변동폭(2.10%)과 외국인 순매도(-860억)가 상존해 위험선호 전환도 이름.
- 핵심 주장: 중기 한국 경기 배경은 2026년 10월 선행(-0.4p)·소매판매(-4.20%) 및 11월 소비심리(-2.3p)의 전월 대비 둔화와 10월 실업률(전월비 -0.1%p)·수출금액지수(전년비 +107.61%) 개선이 상충해 중립 대응이 타당함.

### 이익모멘텀 담당자
- 한줄 요약: 실적 신호 중립과 상충하는 한국 수출·내수 지표, 고금리 부담 속에 추세적 이익 상향 확인 전 중립 관망이 적절합니다.
- 국면 태그: NEUTRAL / 신뢰도: MED
- 핵심 주장: 실적 신호(0.0)가 중립이고 코스피 일간 반등(+1.88%)에도 5일 누적(-2.74%)과 20일 누적(+1.56%)이 엇갈려, 반도체·AI 헤드라인을 추세적 이익 상향으로 보기 어렵습니다.
- 핵심 주장: 중기 배경인 한국 2026년 10월 수출금액지수(전년동월비 +107.6%)는 개선됐으나, 10월 전산업생산(전월비 -2.1%)·설비투자(-0.9%)와 11월 소비자심리(전월 대비 -2.3p)가 둔화돼 이익 배경이 상충합니다.
- 핵심 주장: 미국 10년물 금리(4.94%)·물가(CPI 전년비 4.08%)와 캐나다 금리 인상, AI 투자 부담 헤드라인 및 한국 2026년 10월 생산자물가(전년동월비 +7.2%, 비용·수요 혼재)가 가이던스 불확실성을 키웁니다.

### 브레드스 담당자
- 한줄 요약: 일간 코스피 급반등에도 코스닥·미국 증시 확산이 제한적이고 5일 약세와 고변동성이 지속돼 중립 관망이 적절합니다.
- 국면 태그: NEUTRAL / 신뢰도: MED
- 핵심 주장: 코스피(+1.88%)가 코스닥(+0.58%)을 크게 상회하고 S&P500(+0.01%)이 보합권에 머문 가운데 기관(+2,327억) 주도와 외국인 순매도(-860억)가 엇갈려 확산의 질이 제한적입니다.
- 핵심 주장: 코스피는 20일 누적 +1.56%를 유지하나 5일 누적 -2.74%로 단기 약세이며, 추세 반전 신호도 확인되지 않아 일간 반등만으로 위험선호 전환을 단정하기 어렵습니다.
- 핵심 주장: 5일 평균 절대변동폭 2.10과 VIX 5일 평균 21.50으로 변동성 부담이 이어지나, 확산 점수(+1.176)가 완충 작용을 해 중립적 기술 국면으로 판단합니다.

### 유동성 담당자
- 한줄 요약: 고금리·물가·VIX 20대 부담으로 위험선호가 제약되나 신용스프레드·환율 안정과 상충해 보수적 중립을 유지합니다.
- 국면 태그: NEUTRAL / 신뢰도: MED
- 핵심 주장: 미국 10년물 금리 4.94%, 실질금리 2.83%와 미국 CPI 전년비 4.08%가 유동성 여건을 제약하며, 캐나다 연속 인상과 FOMC 경계 속 DXY 104.67·원/달러 1,319.26원(5일 +0.22%)이 보수적 태도를 요구합니다.
- 핵심 주장: VIX 20.73과 5일 평균 21.50, 코스피 5일 누적 -2.74%는 일간 반등(+1.88%)에도 변동성 경계를 시사하나, VIX3M 22.08 콘탱고·HY OAS 3.60·코스피 20일 누적 +1.56%로 극단적 유동성 경색은 제한적입니다.
- 핵심 주장: 중기 배경인 한국 지표는 2026년 10월 전월비 경기·생산 둔화와 11월 전월비 심리 약세가 부담이나 10월 실업률(전월비 -0.1%p)·수출금액지수(전년동월비 +107.61%)와 상충하며, 11월 소비자물가(전년동월비 +2.73%)는 맥락 확인이 필요합니다.

## 6) 에이전트 회의록(1라운드)
- 라운드: 1
- 지표 활용 체크: 7/7명이 수치형 지표 근거를 인용했습니다.
- 진행 메모: 오늘은 7명 중 4명이 숫자 지표를 직접 언급했습니다. 분위기는 급하게 베팅하기보다, 근거를 확인하고 천천히 가자는 쪽으로 모였습니다.
- [매크로 담당자] 저는 매크로 담당자 입장에서 '미 고금리·고물가와 한국 내수 지표 둔화가 일간 반등·수출 호조와 상충해, FOMC 전 보수적 중립 관점을 유지합니다.' 의견을 유지합니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.korea_macro_context, snapshot.market_summary.note, snapshot.cumulative_context.kospi_5d_cum_pct, snapshot.cumulative_context.kospi_20d_cum_pct, snapshot.cumulative_context.vix_5d_avg, snapshot.macro.daily.us10y, snapshot.macro.monthly.cpi_yoy, snapshot.macro.monthly.nfp_change
- [수급 담당자] 저는 수급 담당자 입장에서 '기관의 KOSPI 순매수가 5일 하락 속 반등을 이끌었으나 외국인 양시장 매도와 FOMC·고금리 경계로 중립 수급 국면이다.' 의견을 유지합니다. 근거 숫자는 vix=20.7입니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.flow_summary.note, snapshot.korean_market_flow, snapshot.markets.kr.kospi_pct, snapshot.markets.fx.usdkrw, snapshot.macro.daily.us10y, snapshot.macro.structural.hy_oas, snapshot.markets.volatility.vix, snapshot.cumulative_context.kospi_5d_cum_pct
- [섹터 담당자] 저는 섹터 담당자 입장에서 '반도체/AI·수출 모멘텀과 금리·인플레·내수 부진이 혼재하고 섹터 등락 정보가 부재해 중립적 신호로 분류됩니다.' 의견을 유지합니다. 근거 숫자는 vix=20.7입니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.news_headlines, snapshot.sector_moves, snapshot.markets.kr.kospi_pct, snapshot.flow_summary.note, snapshot.cumulative_context.kospi_5d_cum_pct, snapshot.cumulative_context.kospi_20d_cum_pct, snapshot.cumulative_context.reversal_signal, snapshot.markets.volatility.vix
- [리스크 담당자] 저는 리스크 담당자 입장에서 '신용·환율 안정과 VIX 콘탱고로 위험회피 근거는 부족하나 미국 고금리·단기 변동성과 한국 경기 혼조로 중립 유지.' 의견을 유지합니다. 근거 숫자는 vix=20.7입니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.markets.volatility.vix, snapshot.macro.daily.vix3m, snapshot.macro.structural.hy_oas, snapshot.macro.structural.ig_oas, snapshot.macro.daily.us10y, snapshot.macro.monthly.cpi_yoy, snapshot.cumulative_context.kospi_5d_cum_pct, snapshot.cumulative_context.kospi_20d_cum_pct
- [이익모멘텀 담당자] 저는 이익모멘텀 담당자 입장에서 '실적 신호 중립과 상충하는 한국 수출·내수 지표, 고금리 부담 속에 추세적 이익 상향 확인 전 중립 관망이 적절합니다.' 의견을 유지합니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.phase_two_signals.earnings_signal_score, snapshot.markets.kr.kospi_pct, snapshot.cumulative_context.kospi_5d_cum_pct, snapshot.cumulative_context.kospi_20d_cum_pct, snapshot.news_headlines, snapshot.korea_macro_context, snapshot.macro.daily.us10y, snapshot.macro.monthly.cpi_yoy
- [브레드스 담당자] 저는 브레드스 담당자 입장에서 '일간 코스피 급반등에도 코스닥·미국 증시 확산이 제한적이고 5일 약세와 고변동성이 지속돼 중립 관망이 적절합니다.' 의견을 유지합니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.markets.kr.kospi_pct, snapshot.markets.kr.kosdaq_pct, snapshot.markets.us.sp500_pct, snapshot.flow_summary.note, snapshot.cumulative_context.kospi_5d_cum_pct, snapshot.cumulative_context.kospi_20d_cum_pct, snapshot.cumulative_context.kospi_abs_move_5d_avg, snapshot.cumulative_context.reversal_signal
- [유동성 담당자] 저는 유동성 담당자 입장에서 '고금리·물가·VIX 20대 부담으로 위험선호가 제약되나 신용스프레드·환율 안정과 상충해 보수적 중립을 유지합니다.' 의견을 유지합니다. 근거 숫자는 real_rate=2.83%, dxy=104.67입니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.macro.daily.us10y, snapshot.macro.structural.real_rate, snapshot.macro.monthly.cpi_yoy, snapshot.macro.daily.dxy, snapshot.macro.daily.vix, snapshot.cumulative_context.vix_5d_avg, snapshot.macro.structural.hy_oas, snapshot.cumulative_context.kospi_5d_cum_pct
- 라운드 결론: 의장 정리: 오늘 다수 의견은 중립입니다. 근거는 KOSPI +1.88%, USD/KRW 1319.26(+0.11%), VIX 20.7, 외국인 -860억이고, 뉴스는 방향성이 엇갈려 단정하기 어렵습니다. 따라서 중립 비중을 유지하면서 확인된 시그널에서만 선별 대응합니다.

## 7) 이견 사항
- 반등의 지속성을 판단하는 근거: 다수=위원 7명 모두 중립이다. 수급·시장 확산 담당자는 외국인 양시장 매도와 5일 누적 약세에 무게를 뒀다., 소수=별도 방향 의견은 없었다. 리스크·유동성 담당자는 하이일드 스프레드 3.60%와 코스피 20일 누적 상승을 근거로 급격한 위험회피 가능성도 제한적이라고 봤다., 에이전트=[해당 없음]
  - 의미: 단기 반등의 지속성과 시장 전반의 위험회피 여부를 구분해야 한다.

## 8) AI 원문 응답 (디버깅/검토용)
### 매크로 담당자
```text
{"agent_name": "MACRO", "core_claims": ["미국은 10년물 국채금리 4.94%와 소비자물가 전년비 4.08%·PCE 3.84%의 고물가 부담, 비농업고용(-6.0) 둔화가 겹치나 하이일드 스프레드(3.6%)는 안정적이어서 FOMC 전 불확실성이 큽니다.", "일간 코스피(+1.88%) 반등에도 5일 누적(-2.74%) 약세와 VIX 20.73(5일 평균 21.50)·원/달러 1,319원대 변동성이 남아 있어 20일 누적(+1.56%)만으로 위험선호 전환을 단정하기 어렵습니다.", "한국은 2026년 10월 전월비 경기(선행·동행 -0.4p)·전산업생산(-2.12%)·소매판매(-4.20%)와 11월 전월비 소비자심리(-2.3p)가 둔화돼 일간 반등과 상충하나, 10월 수출금액지수(전년비 +107.61%)·실업률(전월비 -0.1%p)은 양호하고 11월 소비자물가(전년비 +2.73%)는 맥락 확인이 필요합니다."], "korean_comment": "미 고금리·고물가와 한국 내수 지표 둔화가 일간 반등·수출 호조와 상충해, FOMC 전 보수적 중립 관점을 유지합니다.", "regime_tag": "NEUTRAL", "evidence_ids": ["snapshot.korea_macro_context", "snapshot.market_summary.note", "snapshot.cumulative_context.kospi_5d_cum_pct", "snapshot.cumulative_context.kospi_20d_cum_pct", "snapshot.cumulative_context.vix_5d_avg", "snapshot.macro.daily.us10y", "snapshot.macro.monthly.cpi_yoy", "snapshot.macro.monthly.nfp_change", "snapshot.macro.structural.hy_oas", "snapshot.news_headlines"], "confidence": "MED"}
```
### 수급 담당자
```text
{"agent_name": "FLOW", "core_claims": ["[금리/연준·인플레이션·환율·반도체/AI] 전체 기관(+2327억)이 KOSPI(+2294억) 반등(+1.88%)을 주도했고, 외국인(-860억)은 KOSPI(-454억)·KOSDAQ(-406억)에 고루 매도하며 FOMC·캐나다 인상·US10Y(4.94%)·환율(1319.26원) 경계성 이탈을 보였다.", "개인은 전체 -3836억(KOSPI -4290억) 매도 속 KOSDAQ(+454억)만 흡수했으나 5일 하락(KOSPI -2.74%·KOSDAQ -3.44%, 20일 +1.56%) 내 반등으로 지속성은 제한적이며, 미국 VIX(20.73, 5일 21.50)만으로 국내 변동성 직접 판단 제한적 (VKOSPI 미제공)이다.", "HY OAS(3.60%)·IG OAS(0.95%) 안정·연준금리(3.88%) 속 5일 환율(+0.22%) 및 us2y(4.24%·4.83%) 불일치에 유의하며, 중기 한국 26년10월 선행(전월비 -0.4p)·소매(-4.2% MoM)·11월 소비심리(-2.3p) 부진과 10월 수출금액지수(+107.6% YoY)가 상충한다."], "korean_comment": "기관의 KOSPI 순매수가 5일 하락 속 반등을 이끌었으나 외국인 양시장 매도와 FOMC·고금리 경계로 중립 수급 국면이다.", "regime_tag": "NEUTRAL", "evidence_ids": ["snapshot.flow_summary.note", "snapshot.korean_market_flow", "snapshot.markets.kr.kospi_pct", "snapshot.markets.fx.usdkrw", "snapshot.macro.daily.us10y", "snapshot.macro.structural.hy_oas", "snapshot.markets.volatility.vix", "snapshot.cumulative_context.kospi_5d_cum_pct", "snapshot.news_headlines", "snapshot.korea_macro_context"], "confidence": "MED"}
```
### 섹터 담당자
```text
{"agent_name": "SECTOR", "core_claims": ["섹터 등락 데이터(n/a) 부재 속 헤드라인은 반도체/AI의 성장·투자 충격 경계와 캐나다 금리 인상·FOMC 앞둔 인플레·환율(1,319원대) 부담이 혼재합니다.", "일별 코스피(+1.88%)는 기관 순매수(+2,327억)로 반등했고 20일 누적(+1.56%)은 플러스이나, 외국인 순매도(-860억)·5일 누적 약세(-2.74%)·VIX(20.73)·반전 신호 부재가 부담입니다.", "한국 중기 배경은 2026년 10월 수출금액지수(전년동월비 +107.61%)가 긍정이나 10월 생산·소매판매(전월비 하락)·11월 심리(전월 대비 하락)는 부진해 상충하며 11월 CPI·10월 PPI는 맥락 확인 대상입니다."], "korean_comment": "반도체/AI·수출 모멘텀과 금리·인플레·내수 부진이 혼재하고 섹터 등락 정보가 부재해 중립적 신호로 분류됩니다.", "regime_tag": "NEUTRAL", "evidence_ids": ["snapshot.news_headlines", "snapshot.sector_moves", "snapshot.markets.kr.kospi_pct", "snapshot.flow_summary.note", "snapshot.cumulative_context.kospi_5d_cum_pct", "snapshot.cumulative_context.kospi_20d_cum_pct", "snapshot.cumulative_context.reversal_signal", "snapshot.markets.volatility.vix", "snapshot.markets.fx.usdkrw", "snapshot.korea_macro_context"], "confidence": "MED"}
```
### 리스크 담당자
```text
{"agent_name": "RISK", "core_claims": ["VIX(20.73, 5일 평균 21.50)가 VIX3M(22.08) 하회 콘탱고를 유지하고 HY OAS(3.60%)·IG OAS(0.95%)와 원/달러(1319.26, 5일 +0.22%)도 안정적이며 코스피 20일 누적(+1.56%)이 플러스로 급격한 위험회피 근거는 부족함.", "다만 미국 10년물 금리(4.94%)·CPI(전년비 4.08%)·고용(-6.0) 부담과 캐나다 금리 인상·FOMC 경계 속 코스피 5일 누적(-2.74%)·일평균 변동폭(2.10%)과 외국인 순매도(-860억)가 상존해 위험선호 전환도 이름.", "중기 한국 경기 배경은 2026년 10월 선행(-0.4p)·소매판매(-4.20%) 및 11월 소비심리(-2.3p)의 전월 대비 둔화와 10월 실업률(전월비 -0.1%p)·수출금액지수(전년비 +107.61%) 개선이 상충해 중립 대응이 타당함."], "korean_comment": "신용·환율 안정과 VIX 콘탱고로 위험회피 근거는 부족하나 미국 고금리·단기 변동성과 한국 경기 혼조로 중립 유지.", "regime_tag": "NEUTRAL", "evidence_ids": ["snapshot.markets.volatility.vix", "snapshot.macro.daily.vix3m", "snapshot.macro.structural.hy_oas", "snapshot.macro.structural.ig_oas", "snapshot.macro.daily.us10y", "snapshot.macro.monthly.cpi_yoy", "snapshot.cumulative_context.kospi_5d_cum_pct", "snapshot.cumulative_context.kospi_20d_cum_pct", "snapshot.cumulative_context.vix_5d_avg", "snapshot.korea_macro_context"], "confidence": "MED"}
```
### 이익모멘텀 담당자
```text
{"agent_name": "EARNINGS-REVISION", "core_claims": ["실적 신호(0.0)가 중립이고 코스피 일간 반등(+1.88%)에도 5일 누적(-2.74%)과 20일 누적(+1.56%)이 엇갈려, 반도체·AI 헤드라인을 추세적 이익 상향으로 보기 어렵습니다.", "중기 배경인 한국 2026년 10월 수출금액지수(전년동월비 +107.6%)는 개선됐으나, 10월 전산업생산(전월비 -2.1%)·설비투자(-0.9%)와 11월 소비자심리(전월 대비 -2.3p)가 둔화돼 이익 배경이 상충합니다.", "미국 10년물 금리(4.94%)·물가(CPI 전년비 4.08%)와 캐나다 금리 인상, AI 투자 부담 헤드라인 및 한국 2026년 10월 생산자물가(전년동월비 +7.2%, 비용·수요 혼재)가 가이던스 불확실성을 키웁니다."], "korean_comment": "실적 신호 중립과 상충하는 한국 수출·내수 지표, 고금리 부담 속에 추세적 이익 상향 확인 전 중립 관망이 적절합니다.", "regime_tag": "NEUTRAL", "evidence_ids": ["snapshot.phase_two_signals.earnings_signal_score", "snapshot.markets.kr.kospi_pct", "snapshot.cumulative_context.kospi_5d_cum_pct", "snapshot.cumulative_context.kospi_20d_cum_pct", "snapshot.news_headlines", "snapshot.korea_macro_context", "snapshot.macro.daily.us10y", "snapshot.macro.monthly.cpi_yoy"], "confidence": "MED"}
```
### 브레드스 담당자
```text
{"agent_name": "BREADTH/TECHNICAL", "core_claims": ["코스피(+1.88%)가 코스닥(+0.58%)을 크게 상회하고 S&P500(+0.01%)이 보합권에 머문 가운데 기관(+2,327억) 주도와 외국인 순매도(-860억)가 엇갈려 확산의 질이 제한적입니다.", "코스피는 20일 누적 +1.56%를 유지하나 5일 누적 -2.74%로 단기 약세이며, 추세 반전 신호도 확인되지 않아 일간 반등만으로 위험선호 전환을 단정하기 어렵습니다.", "5일 평균 절대변동폭 2.10과 VIX 5일 평균 21.50으로 변동성 부담이 이어지나, 확산 점수(+1.176)가 완충 작용을 해 중립적 기술 국면으로 판단합니다."], "korean_comment": "일간 코스피 급반등에도 코스닥·미국 증시 확산이 제한적이고 5일 약세와 고변동성이 지속돼 중립 관망이 적절합니다.", "regime_tag": "NEUTRAL", "evidence_ids": ["snapshot.markets.kr.kospi_pct", "snapshot.markets.kr.kosdaq_pct", "snapshot.markets.us.sp500_pct", "snapshot.flow_summary.note", "snapshot.cumulative_context.kospi_5d_cum_pct", "snapshot.cumulative_context.kospi_20d_cum_pct", "snapshot.cumulative_context.kospi_abs_move_5d_avg", "snapshot.cumulative_context.reversal_signal", "snapshot.cumulative_context.vix_5d_avg", "snapshot.phase_two_signals.breadth_signal_score"], "confidence": "MED"}
```
### 유동성 담당자
```text
{"agent_name": "LIQUIDITY/POLICY", "core_claims": ["미국 10년물 금리 4.94%, 실질금리 2.83%와 미국 CPI 전년비 4.08%가 유동성 여건을 제약하며, 캐나다 연속 인상과 FOMC 경계 속 DXY 104.67·원/달러 1,319.26원(5일 +0.22%)이 보수적 태도를 요구합니다.", "VIX 20.73과 5일 평균 21.50, 코스피 5일 누적 -2.74%는 일간 반등(+1.88%)에도 변동성 경계를 시사하나, VIX3M 22.08 콘탱고·HY OAS 3.60·코스피 20일 누적 +1.56%로 극단적 유동성 경색은 제한적입니다.", "중기 배경인 한국 지표는 2026년 10월 전월비 경기·생산 둔화와 11월 전월비 심리 약세가 부담이나 10월 실업률(전월비 -0.1%p)·수출금액지수(전년동월비 +107.61%)와 상충하며, 11월 소비자물가(전년동월비 +2.73%)는 맥락 확인이 필요합니다."], "korean_comment": "고금리·물가·VIX 20대 부담으로 위험선호가 제약되나 신용스프레드·환율 안정과 상충해 보수적 중립을 유지합니다.", "regime_tag": "NEUTRAL", "evidence_ids": ["snapshot.macro.daily.us10y", "snapshot.macro.structural.real_rate", "snapshot.macro.monthly.cpi_yoy", "snapshot.macro.daily.dxy", "snapshot.macro.daily.vix", "snapshot.cumulative_context.vix_5d_avg", "snapshot.macro.structural.hy_oas", "snapshot.cumulative_context.kospi_5d_cum_pct", "snapshot.news_headlines", "snapshot.korea_macro_context"], "confidence": "MED"}
```