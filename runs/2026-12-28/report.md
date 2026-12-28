# 데일리 AI 투자위원회 리포트

- 시장 기준일: **2026-12-28**
- 생성 시각(UTC): `2026-12-28T00:59:24.507232+00:00`

## 1) 한눈에 보기
- **위원회 합의**: 코스피 단기 약세와 코스닥 강세가 엇갈린 가운데 외국인·기관의 순매수가 하방을 완충하는 중립 장세다.
- **국면 투표**: NEUTRAL=7, RISK_ON=0, RISK_OFF=0
- **다수 국면**: NEUTRAL

## 2) 운영 가이드
- [OpsGuidanceLevel.OK/유지] 중립 판단을 유지하고 지수별 외국인·기관 순매수의 지속성을 점검한다.
- [OpsGuidanceLevel.CAUTION/주의] 원·달러와 미국 장기금리, 대중 반도체 수출규제의 적용 범위를 확인한다.
- [OpsGuidanceLevel.AVOID/회피] 코스닥 상승이나 반도체 장비 기사만으로 업종 전반의 강세를 전제하지 않는다.

## 3) 시장/매크로 스냅샷
- **국내 지수**: KOSPI -0.90% / KOSDAQ +0.49%
- **미국 지수**: S&P500 +0.71% / NASDAQ +0.63% / DOW +0.86%
- **환율/변동성**: USD/KRW 1333.80 (+0.12%) / VIX 14.8
- **시장 요약 노트**: KOSPI -0.90%, USD/KRW 1333.80. Headlines loaded. Flows loaded.
- **수급 요약**: 외국인 +671억 / 기관 +937억 / 개인 -1559억
- **일간 매크로**: 미10년 5.03% / 미2년 4.33% / 2-10 0.70%p / DXY 106.15
- **월간 매크로**: 실업률 4.00% / CPI YoY 3.73% / Core CPI YoY 2.93% / PMI n/a
- **분기/구조**: GDP QoQ 연율 4.30% / 기준금리 3.88% / 실질금리 2.86%

## 4) 위원회 핵심 포인트
- 코스피는 0.90% 하락하고 코스닥은 0.49% 상승했다. 기관 937억원·외국인 671억원 순매수에도 코스피는 5일 누적 1.263% 하락했다.
  ↳ 출처: `flow_data, market_data, cumulative_context`
- 미국 증시 상승과 5일 평균을 밑도는 VIX는 완충 요인이다. 다만 미 10년물 금리 5.03%, 원·달러 5일간 0.172% 상승, 대중 반도체 규제 보도가 위험선호 확대를 제약한다.
  ↳ 출처: `macro_daily, market_data, cumulative_context, news`
- 한국의 10월 경기·생산·소비와 11~12월 심리는 전월 대비 약해졌다. 11월 수출금액지수는 전년 동월 대비 105.62% 늘어 내수와 수출 신호가 엇갈렸다.
  ↳ 출처: `korea_macro_context`

## 5) AI 에이전트 의견
### 매크로 담당자
- 한줄 요약: 미국 증시·낮은 VIX와 한국 10~12월 실물·심리 둔화 및 미 고금리가 상충해 중립 국면이나 불확실성이 높습니다.
- 국면 태그: NEUTRAL / 신뢰도: MED
- 핵심 주장: 미국 증시 상승과 낮은 VIX(14.82·5일 평균 15.99), 코스피 20일 누적(+0.54%)은 안정적이나, 미국 10년물 금리(5.03%)·달러(106.15)·물가(PCE 전년비 3.75%) 부담과 고용 둔화(NFP -6.0)가 상충한다.
- 핵심 주장: 한국 중기 월별 지표는 2026년 10월 전월 대비 선행·동행지수(-0.4p)·전산업생산(-2.12%)·소매판매(-4.20%)와 12월 전월 대비 소비자심리(-1.1p)가 둔화돼, 당일 외국인·기관 순매수 및 11월 전년 동월 대비 수출금액지수(+105.62%) 강세와 상충한다.
- 핵심 주장: 코스피 단기 약세(당일 -0.90%, 5일 누적 -1.26%)와 원/달러 소폭 상승(1333.80원), 한국 2026년 11월 전년 동월 대비 CPI(+2.73%)·PPI(+6.56%)의 복합 해석 필요성을 고려하면 불확실성이 커 현 자료만으로 방향을 단정하기 어렵다.

### 수급 담당자
- 한줄 요약: 고금리·규제·지정학 부담 속 외인·기관의 코스닥 중심 선별 매수와 개인 순매도가 맞선 중립적 수급 국면이다.
- 국면 태그: NEUTRAL / 신뢰도: MED
- 핵심 주장: [키워드: 고금리/물가·반도체/AI 규제·지정학/유가] 전체(외+671·기+937·개-1559억)는 기관·외인 주도이며, 외인은 KOSPI(+249억)보다 KOSDAQ(+422억) 매수가 우세(기관 +546/+391억)하고 개인은 양시장(-836/-723억) 순매도로 수급 흡수가 부재하다.
- 핵심 주장: US10Y 5.03%·미 기준금리 3.88%·WTI 80.19달러와 규제·지정학 부담에도, 신용(HY 3.55·IG 0.96)·환율(1333.80원·매크로 1335.33원 소폭 차이, +0.12%) 안정 속 외인은 이탈 대신 선별 매수를 보였으나 코스피(-0.90%) 방어엔 제한적이었다.
- 핵심 주장: KOSPI(5일 -1.26%·20일 +0.54%)·환율(5일 +0.17%)은 중기 보합이며, VIX(14.82·5일평균 15.99)는 미국 지표로 국내 변동성 직접 판단 제한적 (VKOSPI 미제공). 중기 한국은 26.10 선행(-0.4p)·생산(-2.1%, 전월비) 부진과 26.11 수출금액지수(+105.6%, 전년비)가 상충한다.

### 섹터 담당자
- 한줄 요약: 반도체/AI 모멘텀·외국인·기관 순매수와 수출규제·지정학·국내 경기 둔화 신호가 상충해 중립적 선별 접근이 필요하다.
- 국면 태그: NEUTRAL / 신뢰도: MED
- 핵심 주장: 반도체/AI 키워드는 차세대 장비 기대와 미 증시 강세(나스닥 +0.63%)가 우호적이나, 미 대중 AI 칩 수출규제·지정학·금리 부담이 상충하며 세부 섹터 등락 데이터는 미제공 상태다.
- 핵심 주장: 일별 외국인(+671억)·기관(+937억) 순매수에도 코스피(-0.90%, 5일 누적 -1.26%)와 시장폭(-0.941)은 부진해 20일 누적(+0.54%)·유동성(+5.451)과 상충한다.
- 핵심 주장: 중기 배경인 한국 월별 지표는 2026년 10월 전월비 경기·생산·소비와 11~12월 전월비 심리가 둔화됐으나 11월 전년동월비 수출금액지수(+105.6%)는 강세로 상충하며, 한국 물가(11월 전년동월비 CPI +2.7%·PPI +6.6%)는 방향만으로 단정하지 않는다.

### 리스크 담당자
- 한줄 요약: 변동성·신용·환율 지표는 안정적이나 미 고금리·헤드라인과 한국 중기 경기 둔화가 맞물려 중립적 리스크 관리를 유지합니다.
- 국면 태그: NEUTRAL / 신뢰도: MED
- 핵심 주장: VIX 14.82(5일 평균 15.99), HY OAS 3.55%, 원/달러 5일 +0.17%, 코스피 20일 +0.54%(반전 미발생)로 급격한 위험회피 신호는 부재합니다.
- 핵심 주장: 다만 미국 10년물 금리 5.03%, 미국 CPI 전년 대비 3.73%, 미국 비농업고용(-6.0)과 지정학·반도체 수출규제 헤드라인이 위험선호 확대를 제약합니다.
- 핵심 주장: 한국 중기 배경은 2026년 10월 경기·생산·소비와 11~12월 심리가 전월 대비 둔화됐으나 11월 수출금액지수가 전년 동월 대비 증가해 상충 신호가 혼재합니다.

### 이익모멘텀 담당자
- 한줄 요약: 실적 추정치 신호가 중립이고 국내 생산 둔화와 수출 급증·고금리 요인이 상충해 실적 가이던스 확인 전까지 중립을 유지한다.
- 국면 태그: NEUTRAL / 신뢰도: LOW
- 핵심 주장: 실적 신호 점수(0.0)와 업종 등락 미제공으로 이익 추정치 방향성이 불명확하며, ASML 장비 기대와 대중 반도체 규제·지정학 뉴스는 단기 헤드라인 요인이 혼재해 실적 추세 변화로 단정하기 어렵다.
- 핵심 주장: 중기 국내 경기 배경에서 한국 2026년 10월 전산업생산(-2.12%)·설비투자(-0.87%)·가동률(-2.87%)은 전월비 둔화했으나, 2026년 11월 한국 수출금액지수는 전년동월비 +105.62%로 상충하고 11월 생산자물가(+6.56%, 전년동월비)는 비용·수요 맥락 확인이 필요하다.
- 핵심 주장: 누적 흐름상 코스피는 5일 -1.26%·20일 +0.54%로 횡보하며, 미국 증시 강세(S&P500 +0.71%)와 미국 10년물 금리 5.03%·미국 PCE 전년비 3.75% 부담이 공존해 실적 가이던스 확인 전까지 중립 관점이 타당하다.

### 브레드스 담당자
- 한줄 요약: 미 증시 강세·VIX 안정 속 코스피 단기 확산도는 약화됐으나 20일 추세와 외인·기관 수급이 완충해 중립 국면입니다.
- 국면 태그: NEUTRAL / 신뢰도: MED
- 핵심 주장: 미국 증시 상승(S&P500 +0.71%)에도 코스피는 일간 -0.90%·5일 누적 -1.26%로 디커플링되며 확산도 점수(-0.941)가 약화됐으나, 20일 누적 +0.54%와 반전 신호 부재로 추세 훼손은 제한적입니다.
- 핵심 주장: VIX 14.82의 안정적 변동성과 코스닥 +0.49% 반등, 외국인(+671억)·기관(+937억) 동반 순매수가 국내 지수 하방을 완충하며 일별 가격 약세와 상충합니다.
- 핵심 주장: 중기 한국 거시 배경은 2026년 10월 경기·생산·소비(전월 대비)와 11~12월 심리(전월 대비)가 부진한 반면 11월 수출금액지수(전년 동월 대비 +105.6%)가 양호해 혼조 신호를 보입니다.

### 유동성 담당자
- 한줄 요약: 고금리·강달러와 미 물가 부담이 상단을 누르나 낮은 VIX와 안정적 신용스프레드가 하단을 받쳐 유동성 국면은 중립입니다.
- 국면 태그: NEUTRAL / 신뢰도: MED
- 핵심 주장: 미 10년물 금리 5.03%, 실질금리 2.86%, DXY 106.15와 미 PCE(전년비 3.75%) 부담이 커 보수적 기준에서 공격적 위험선호 전환은 제한됩니다.
- 핵심 주장: 반면 VIX 14.82(5일 평균 15.99), HY OAS 3.55%, 원/달러 5일 변동 +0.17%, 유동성 점수 5.451로 단기 변동성·신용 경색은 나타나지 않습니다.
- 핵심 주장: 일별 신호와 구분되는 한국 중기 배경은 경기·생산(2026-10 전월 대비)·심리(2026-11~12 전월 대비) 둔화와 수출금액지수(2026-11 전년동월비 +105.62%) 개선이 상충하며 물가(2026-11 CPI 전년동월비 +2.73%)는 맥락 확인이 필요합니다.

## 6) 에이전트 회의록(1라운드)
- 라운드: 1
- 지표 활용 체크: 7/7명이 수치형 지표 근거를 인용했습니다.
- 진행 메모: 오늘은 7명 중 4명이 숫자 지표를 직접 언급했습니다. 분위기는 급하게 베팅하기보다, 근거를 확인하고 천천히 가자는 쪽으로 모였습니다.
- [매크로 담당자] 저는 매크로 담당자 입장에서 '미국 증시·낮은 VIX와 한국 10~12월 실물·심리 둔화 및 미 고금리가 상충해 중립 국면이나 불확실성이 높습니다.' 의견을 유지합니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.korea_macro_context, snapshot.market_summary.note, snapshot.flow_summary.note, snapshot.markets.us.sp500_pct, snapshot.macro.daily.us10y, snapshot.macro.daily.vix, snapshot.macro.monthly.pce_yoy, snapshot.macro.monthly.nfp_change
- [수급 담당자] 저는 수급 담당자 입장에서 '고금리·규제·지정학 부담 속 외인·기관의 코스닥 중심 선별 매수와 개인 순매도가 맞선 중립적 수급 국면이다.' 의견을 유지합니다. 근거 숫자는 vix=14.8입니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.flow_summary.note, snapshot.korean_market_flow, snapshot.markets.kr.kospi_pct, snapshot.markets.fx.usdkrw, snapshot.macro.daily.us10y, snapshot.macro.structural.hy_oas, snapshot.markets.volatility.vix, snapshot.news_headlines
- [섹터 담당자] 저는 섹터 담당자 입장에서 '반도체/AI 모멘텀·외국인·기관 순매수와 수출규제·지정학·국내 경기 둔화 신호가 상충해 중립적 선별 접근이 필요하다.' 의견을 유지합니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.news_headlines, snapshot.sector_moves, snapshot.markets.kr.kospi_pct, snapshot.markets.us.nasdaq_pct, snapshot.flow_summary.note, snapshot.cumulative_context.kospi_5d_cum_pct, snapshot.cumulative_context.kospi_20d_cum_pct, snapshot.phase_two_signals.breadth_signal_score
- [리스크 담당자] 저는 리스크 담당자 입장에서 '변동성·신용·환율 지표는 안정적이나 미 고금리·헤드라인과 한국 중기 경기 둔화가 맞물려 중립적 리스크 관리를 유지합니다.' 의견을 유지합니다. 근거 숫자는 vix=14.8입니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.markets.volatility.vix, snapshot.cumulative_context.vix_5d_avg, snapshot.macro.structural.hy_oas, snapshot.cumulative_context.usdkrw_5d_change_pct, snapshot.cumulative_context.note, snapshot.macro.daily.us10y, snapshot.macro.monthly.cpi_yoy, snapshot.macro.monthly.nfp_change
- [이익모멘텀 담당자] 저는 이익모멘텀 담당자 입장에서 '실적 추정치 신호가 중립이고 국내 생산 둔화와 수출 급증·고금리 요인이 상충해 실적 가이던스 확인 전까지 중립을 유지한다.' 의견을 유지합니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.phase_two_signals.earnings_signal_score, snapshot.korea_macro_context, snapshot.news_headlines, snapshot.sector_moves, snapshot.cumulative_context.kospi_5d_cum_pct, snapshot.cumulative_context.kospi_20d_cum_pct, snapshot.markets.us.sp500_pct, snapshot.macro.daily.us10y
- [브레드스 담당자] 저는 브레드스 담당자 입장에서 '미 증시 강세·VIX 안정 속 코스피 단기 확산도는 약화됐으나 20일 추세와 외인·기관 수급이 완충해 중립 국면입니다.' 의견을 유지합니다. 근거 숫자는 vix=14.8입니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.markets.kr.kospi_pct, snapshot.markets.kr.kosdaq_pct, snapshot.markets.us.sp500_pct, snapshot.markets.volatility.vix, snapshot.flow_summary.note, snapshot.cumulative_context.kospi_5d_cum_pct, snapshot.cumulative_context.kospi_20d_cum_pct, snapshot.cumulative_context.reversal_signal
- [유동성 담당자] 저는 유동성 담당자 입장에서 '고금리·강달러와 미 물가 부담이 상단을 누르나 낮은 VIX와 안정적 신용스프레드가 하단을 받쳐 유동성 국면은 중립입니다.' 의견을 유지합니다. 근거 숫자는 real_rate=2.86%, dxy=106.15입니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.macro.daily.us10y, snapshot.macro.structural.real_rate, snapshot.macro.daily.dxy, snapshot.macro.monthly.pce_yoy, snapshot.macro.daily.vix, snapshot.cumulative_context.vix_5d_avg, snapshot.cumulative_context.usdkrw_5d_change_pct, snapshot.macro.structural.hy_oas
- 라운드 결론: 의장 정리: 오늘 다수 의견은 중립입니다. 근거는 KOSPI -0.90%, USD/KRW 1333.80(+0.12%), VIX 14.8, 외국인 +671억이고, 뉴스는 금리·변동성·지정학 이슈 중심의 경계 톤입니다. 따라서 중립 비중을 유지하면서 확인된 시그널에서만 선별 대응합니다.

## 7) 이견 사항
- 코스피 단기 약세와 수급 완충의 해석: 다수=위원 7명 모두 중립에 동의했다. 수급 담당자는 외국인의 코스닥 순매수 우위를, 매크로 담당자는 국내 실물·심리 둔화와 미국 고금리를 강조했다., 소수=별도 소수 의견은 없었다. 미국 증시 상승, 낮은 VIX, 코스피 20일 누적 상승은 코스피의 당일·5일 약세와 엇갈린다., 에이전트=[해당 없음]
  - 의미: 방향 판단의 확신을 낮추고 원·달러 상승이 이어지는지, 외국인·기관 매수가 코스피 반등으로 이어지는지 확인해야 한다.

## 8) AI 원문 응답 (디버깅/검토용)
### 매크로 담당자
```text
{"agent_name": "MACRO", "core_claims": ["미국 증시 상승과 낮은 VIX(14.82·5일 평균 15.99), 코스피 20일 누적(+0.54%)은 안정적이나, 미국 10년물 금리(5.03%)·달러(106.15)·물가(PCE 전년비 3.75%) 부담과 고용 둔화(NFP -6.0)가 상충한다.", "한국 중기 월별 지표는 2026년 10월 전월 대비 선행·동행지수(-0.4p)·전산업생산(-2.12%)·소매판매(-4.20%)와 12월 전월 대비 소비자심리(-1.1p)가 둔화돼, 당일 외국인·기관 순매수 및 11월 전년 동월 대비 수출금액지수(+105.62%) 강세와 상충한다.", "코스피 단기 약세(당일 -0.90%, 5일 누적 -1.26%)와 원/달러 소폭 상승(1333.80원), 한국 2026년 11월 전년 동월 대비 CPI(+2.73%)·PPI(+6.56%)의 복합 해석 필요성을 고려하면 불확실성이 커 현 자료만으로 방향을 단정하기 어렵다."], "korean_comment": "미국 증시·낮은 VIX와 한국 10~12월 실물·심리 둔화 및 미 고금리가 상충해 중립 국면이나 불확실성이 높습니다.", "regime_tag": "NEUTRAL", "evidence_ids": ["snapshot.korea_macro_context", "snapshot.market_summary.note", "snapshot.flow_summary.note", "snapshot.markets.us.sp500_pct", "snapshot.macro.daily.us10y", "snapshot.macro.daily.vix", "snapshot.macro.monthly.pce_yoy", "snapshot.macro.monthly.nfp_change", "snapshot.cumulative_context.kospi_5d_cum_pct", "snapshot.cumulative_context.note"], "confidence": "MED"}
```
### 수급 담당자
```text
{"agent_name": "FLOW", "core_claims": ["[키워드: 고금리/물가·반도체/AI 규제·지정학/유가] 전체(외+671·기+937·개-1559억)는 기관·외인 주도이며, 외인은 KOSPI(+249억)보다 KOSDAQ(+422억) 매수가 우세(기관 +546/+391억)하고 개인은 양시장(-836/-723억) 순매도로 수급 흡수가 부재하다.", "US10Y 5.03%·미 기준금리 3.88%·WTI 80.19달러와 규제·지정학 부담에도, 신용(HY 3.55·IG 0.96)·환율(1333.80원·매크로 1335.33원 소폭 차이, +0.12%) 안정 속 외인은 이탈 대신 선별 매수를 보였으나 코스피(-0.90%) 방어엔 제한적이었다.", "KOSPI(5일 -1.26%·20일 +0.54%)·환율(5일 +0.17%)은 중기 보합이며, VIX(14.82·5일평균 15.99)는 미국 지표로 국내 변동성 직접 판단 제한적 (VKOSPI 미제공). 중기 한국은 26.10 선행(-0.4p)·생산(-2.1%, 전월비) 부진과 26.11 수출금액지수(+105.6%, 전년비)가 상충한다."], "korean_comment": "고금리·규제·지정학 부담 속 외인·기관의 코스닥 중심 선별 매수와 개인 순매도가 맞선 중립적 수급 국면이다.", "regime_tag": "NEUTRAL", "evidence_ids": ["snapshot.flow_summary.note", "snapshot.korean_market_flow", "snapshot.markets.kr.kospi_pct", "snapshot.markets.fx.usdkrw", "snapshot.macro.daily.us10y", "snapshot.macro.structural.hy_oas", "snapshot.markets.volatility.vix", "snapshot.news_headlines", "snapshot.cumulative_context.note", "snapshot.korea_macro_context"], "confidence": "MED"}
```
### 섹터 담당자
```text
{"agent_name": "SECTOR", "core_claims": ["반도체/AI 키워드는 차세대 장비 기대와 미 증시 강세(나스닥 +0.63%)가 우호적이나, 미 대중 AI 칩 수출규제·지정학·금리 부담이 상충하며 세부 섹터 등락 데이터는 미제공 상태다.", "일별 외국인(+671억)·기관(+937억) 순매수에도 코스피(-0.90%, 5일 누적 -1.26%)와 시장폭(-0.941)은 부진해 20일 누적(+0.54%)·유동성(+5.451)과 상충한다.", "중기 배경인 한국 월별 지표는 2026년 10월 전월비 경기·생산·소비와 11~12월 전월비 심리가 둔화됐으나 11월 전년동월비 수출금액지수(+105.6%)는 강세로 상충하며, 한국 물가(11월 전년동월비 CPI +2.7%·PPI +6.6%)는 방향만으로 단정하지 않는다."], "korean_comment": "반도체/AI 모멘텀·외국인·기관 순매수와 수출규제·지정학·국내 경기 둔화 신호가 상충해 중립적 선별 접근이 필요하다.", "regime_tag": "NEUTRAL", "evidence_ids": ["snapshot.news_headlines", "snapshot.sector_moves", "snapshot.markets.kr.kospi_pct", "snapshot.markets.us.nasdaq_pct", "snapshot.flow_summary.note", "snapshot.cumulative_context.kospi_5d_cum_pct", "snapshot.cumulative_context.kospi_20d_cum_pct", "snapshot.phase_two_signals.breadth_signal_score", "snapshot.phase_two_signals.liquidity_signal_score", "snapshot.korea_macro_context"], "confidence": "MED"}
```
### 리스크 담당자
```text
{"agent_name": "RISK", "core_claims": ["VIX 14.82(5일 평균 15.99), HY OAS 3.55%, 원/달러 5일 +0.17%, 코스피 20일 +0.54%(반전 미발생)로 급격한 위험회피 신호는 부재합니다.", "다만 미국 10년물 금리 5.03%, 미국 CPI 전년 대비 3.73%, 미국 비농업고용(-6.0)과 지정학·반도체 수출규제 헤드라인이 위험선호 확대를 제약합니다.", "한국 중기 배경은 2026년 10월 경기·생산·소비와 11~12월 심리가 전월 대비 둔화됐으나 11월 수출금액지수가 전년 동월 대비 증가해 상충 신호가 혼재합니다."], "korean_comment": "변동성·신용·환율 지표는 안정적이나 미 고금리·헤드라인과 한국 중기 경기 둔화가 맞물려 중립적 리스크 관리를 유지합니다.", "regime_tag": "NEUTRAL", "evidence_ids": ["snapshot.markets.volatility.vix", "snapshot.cumulative_context.vix_5d_avg", "snapshot.macro.structural.hy_oas", "snapshot.cumulative_context.usdkrw_5d_change_pct", "snapshot.cumulative_context.note", "snapshot.macro.daily.us10y", "snapshot.macro.monthly.cpi_yoy", "snapshot.macro.monthly.nfp_change", "snapshot.news_headlines", "snapshot.korea_macro_context"], "confidence": "MED"}
```
### 이익모멘텀 담당자
```text
{"agent_name": "EARNINGS-REVISION", "core_claims": ["실적 신호 점수(0.0)와 업종 등락 미제공으로 이익 추정치 방향성이 불명확하며, ASML 장비 기대와 대중 반도체 규제·지정학 뉴스는 단기 헤드라인 요인이 혼재해 실적 추세 변화로 단정하기 어렵다.", "중기 국내 경기 배경에서 한국 2026년 10월 전산업생산(-2.12%)·설비투자(-0.87%)·가동률(-2.87%)은 전월비 둔화했으나, 2026년 11월 한국 수출금액지수는 전년동월비 +105.62%로 상충하고 11월 생산자물가(+6.56%, 전년동월비)는 비용·수요 맥락 확인이 필요하다.", "누적 흐름상 코스피는 5일 -1.26%·20일 +0.54%로 횡보하며, 미국 증시 강세(S&P500 +0.71%)와 미국 10년물 금리 5.03%·미국 PCE 전년비 3.75% 부담이 공존해 실적 가이던스 확인 전까지 중립 관점이 타당하다."], "korean_comment": "실적 추정치 신호가 중립이고 국내 생산 둔화와 수출 급증·고금리 요인이 상충해 실적 가이던스 확인 전까지 중립을 유지한다.", "regime_tag": "NEUTRAL", "evidence_ids": ["snapshot.phase_two_signals.earnings_signal_score", "snapshot.korea_macro_context", "snapshot.news_headlines", "snapshot.sector_moves", "snapshot.cumulative_context.kospi_5d_cum_pct", "snapshot.cumulative_context.kospi_20d_cum_pct", "snapshot.markets.us.sp500_pct", "snapshot.macro.daily.us10y", "snapshot.macro.monthly.pce_yoy"], "confidence": "LOW"}
```
### 브레드스 담당자
```text
{"agent_name": "BREADTH/TECHNICAL", "core_claims": ["미국 증시 상승(S&P500 +0.71%)에도 코스피는 일간 -0.90%·5일 누적 -1.26%로 디커플링되며 확산도 점수(-0.941)가 약화됐으나, 20일 누적 +0.54%와 반전 신호 부재로 추세 훼손은 제한적입니다.", "VIX 14.82의 안정적 변동성과 코스닥 +0.49% 반등, 외국인(+671억)·기관(+937억) 동반 순매수가 국내 지수 하방을 완충하며 일별 가격 약세와 상충합니다.", "중기 한국 거시 배경은 2026년 10월 경기·생산·소비(전월 대비)와 11~12월 심리(전월 대비)가 부진한 반면 11월 수출금액지수(전년 동월 대비 +105.6%)가 양호해 혼조 신호를 보입니다."], "korean_comment": "미 증시 강세·VIX 안정 속 코스피 단기 확산도는 약화됐으나 20일 추세와 외인·기관 수급이 완충해 중립 국면입니다.", "regime_tag": "NEUTRAL", "evidence_ids": ["snapshot.markets.kr.kospi_pct", "snapshot.markets.kr.kosdaq_pct", "snapshot.markets.us.sp500_pct", "snapshot.markets.volatility.vix", "snapshot.flow_summary.note", "snapshot.cumulative_context.kospi_5d_cum_pct", "snapshot.cumulative_context.kospi_20d_cum_pct", "snapshot.cumulative_context.reversal_signal", "snapshot.phase_two_signals.breadth_signal_score", "snapshot.korea_macro_context"], "confidence": "MED"}
```
### 유동성 담당자
```text
{"agent_name": "LIQUIDITY/POLICY", "core_claims": ["미 10년물 금리 5.03%, 실질금리 2.86%, DXY 106.15와 미 PCE(전년비 3.75%) 부담이 커 보수적 기준에서 공격적 위험선호 전환은 제한됩니다.", "반면 VIX 14.82(5일 평균 15.99), HY OAS 3.55%, 원/달러 5일 변동 +0.17%, 유동성 점수 5.451로 단기 변동성·신용 경색은 나타나지 않습니다.", "일별 신호와 구분되는 한국 중기 배경은 경기·생산(2026-10 전월 대비)·심리(2026-11~12 전월 대비) 둔화와 수출금액지수(2026-11 전년동월비 +105.62%) 개선이 상충하며 물가(2026-11 CPI 전년동월비 +2.73%)는 맥락 확인이 필요합니다."], "korean_comment": "고금리·강달러와 미 물가 부담이 상단을 누르나 낮은 VIX와 안정적 신용스프레드가 하단을 받쳐 유동성 국면은 중립입니다.", "regime_tag": "NEUTRAL", "evidence_ids": ["snapshot.macro.daily.us10y", "snapshot.macro.structural.real_rate", "snapshot.macro.daily.dxy", "snapshot.macro.monthly.pce_yoy", "snapshot.macro.daily.vix", "snapshot.cumulative_context.vix_5d_avg", "snapshot.cumulative_context.usdkrw_5d_change_pct", "snapshot.macro.structural.hy_oas", "snapshot.phase_two_signals.liquidity_signal_score", "snapshot.korea_macro_context"], "confidence": "MED"}
```