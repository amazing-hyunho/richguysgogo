# 데일리 AI 투자위원회 리포트

- 시장 기준일: **2026-12-19**
- 생성 시각(UTC): `2026-12-19T00:58:30.788369+00:00`

## 1) 한눈에 보기
- **위원회 합의**: 위원회는 엄격한 리스크 통제를 전제로 위험자산 비중 확대를 지지합니다.
- **국면 투표**: NEUTRAL=7, RISK_ON=0, RISK_OFF=0
- **다수 국면**: NEUTRAL

## 2) 운영 가이드
- [OpsGuidanceLevel.OK/유지] 확인된 모멘텀 주도주 중심으로 대응합니다.
- [OpsGuidanceLevel.CAUTION/주의] 변동성 한도를 기준으로 포지션 규모를 조절합니다.
- [OpsGuidanceLevel.AVOID/회피] 과열된 돌파 구간 추격 매수는 피합니다.

## 3) 시장/매크로 스냅샷
- **국내 지수**: KOSPI -0.06% / KOSDAQ +0.47%
- **미국 지수**: S&P500 +1.46% / NASDAQ +1.92% / DOW +1.23%
- **환율/변동성**: USD/KRW 1343.96 (+0.31%) / VIX 17.4
- **시장 요약 노트**: KOSPI -0.06%, USD/KRW 1343.96. Headlines loaded. Flows loaded.
- **수급 요약**: 외국인 -1878억 / 기관 +5475억 / 개인 -3988억
- **일간 매크로**: 미10년 4.98% / 미2년 4.29% / 2-10 0.69%p / DXY 106.44
- **월간 매크로**: 실업률 4.00% / CPI YoY 3.73% / Core CPI YoY 2.93% / PMI n/a
- **분기/구조**: GDP QoQ 연율 4.30% / 기준금리 3.88% / 실질금리 2.84%

## 4) 위원회 핵심 포인트
- 다수 국면 태그: RISK_ON.
  ↳ 출처: `regime_tuner`
- 12월 18일 기관은 양 시장에서 5,475억원을 순매수했다. 외국인은 코스피에서 2,675억원을 순매도하고 코스닥에서 797억원을 순매수해 시장별로 엇갈렸다.
  ↳ 출처: `korean_market_flow_breakdown, CORE_SIGNALS`
- 코스피는 20일 누적 10.03%, 5일 누적 0.371% 올랐다. 나스닥 강세와 낮아진 변동성에도 원·달러 환율의 5일간 1.566% 상승과 미국 물가 경계가 지수 상승의 확산을 제약한다.
  ↳ 출처: `CORE_SIGNALS, SUPPORTING_SIGNALS, news_digest`

## 5) AI 에이전트 의견
### 매크로 담당자
- 한줄 요약: 미국 증시·20일 누적 강세와 고금리·고환율·한국 내수 월별 둔화가 상충해 보수적 중립 관점을 유지하며 불확실성을 주시합니다.
- 국면 태그: NEUTRAL / 신뢰도: MED
- 핵심 주장: 미국 증시 반등과 VIX 17.39 안정, 코스피 20일 누적 +10.03% 흐름은 양호하나, 미국 10년물 금리 4.98%·CPI 전년비 3.73%·NFP -6.0 및 원/달러 5일 +1.57% 상승이 거시 부담으로 상충해 중립 국면으로 판단합니다.
- 핵심 주장: 한국 중기 지표는 2026년 10월 선행·동행지수(전월 대비 각 -0.4p)·전산업생산(-2.12%)·소매판매(-4.20%)와 2026년 11월 소비자심리(전월 대비 -2.3p)가 둔화돼, 단기 증시 강세 및 2026년 11월 수출금액지수(전년 동월 대비 +105.62%)와 상충합니다.
- 핵심 주장: 일별로는 코스피 -0.06%·외국인 순매도(-1878억)·환율 1343.96원이 부담이며, 한국 2026년 11월 CPI(전년 동월 대비 +2.73%)는 방향만으로 단정하기 어렵고 지표 간 괴리가 커 추세 지속 여부에 불확실성이 높습니다.

### 수급 담당자
- 한줄 요약: 20일 급등 후 기관 주도로 외인 KOSPI·개인 매물을 흡수하며 고환율·고금리와 업황 기대가 맞서는 중립 순환매 수급 국면입니다.
- 국면 태그: NEUTRAL / 신뢰도: MED
- 핵심 주장: 핵심 키워드(고환율·연준/금리·반도체/AI·정책리스크): 기관(+5475억: KOSPI+4440·KOSDAQ+1035)이 전체 외인(-1878억)·개인(-3988억) 매물을 흡수. 외인은 KOSPI(-2675억) 매도·KOSDAQ(+797억) 매수로 20일 +10.03% 후 차익·환율매도 혼재, 개인은 양시장 매도로 흡수 비해당.
- 핵심 주장: 원/달러 1343.96(5일+1.57%)·US10Y 4.98%·연준 3.88%·미 CPI 부담과 반도체 이익률·관세환급·HY/IG OAS(3.71/0.99) 안정이 상충. 미 VIX 17.39(5일 21.53)로 국내 변동성 직접 판단 제한적 (VKOSPI 미제공); us2y(4.29%)·us_2y_yield(4.81%) 불일치.
- 핵심 주장: 일별 KOSPI -0.06%는 5일 +0.37%·20일 +10.03%(반전없음) 속 숨고르기. 중기 한국 지표는 2026-10 선행(-0.4p 전월차)·생산(-2.12% MoM), 2026-11 소비심리(-2.3p 전월차) 둔화와 수출금액(+105.62% YoY) 강세가 상충하며 동월 한국 CPI(+2.73% YoY)는 맥락 확인.

### 섹터 담당자
- 한줄 요약: 반도체/AI·수출·나스닥 강세와 고금리·내수 부진·브레드스 약세가 상충해 중립적 선별 접근이 적절하다.
- 국면 태그: NEUTRAL / 신뢰도: MED
- 핵심 주장: 헤드라인상 반도체/AI 고수익성과 미국 관세 환급·국방비 증액 정책 테마가 부각됐으나, 업종 등락 데이터 부재와 미국 CPI·금리(US10Y 4.98%) 부담이 병존한다.
- 핵심 주장: 미국 나스닥(+1.92%) 강세와 KOSPI 20일 누적(+10.03%)·기관 매수에도 KOSPI 외국인 매도, 환율 5일 상승(+1.57%), 브레드스 약세(-1.328)가 혼재한다.
- 핵심 주장: 중기 배경으로 한국 2026년 10월 생산·소비·경기 및 11월 심리 지표는 전월비 부진하나, 11월 수출금액지수는 전년동월비 +105.62%로 상충해 선별 대응이 필요하다.

### 리스크 담당자
- 한줄 요약: 변동성·신용과 20일 추세는 안정적이나 미 금리·환율·인플레와 한국 중기 경기 둔화가 상충해 중립을 유지한다.
- 국면 태그: NEUTRAL / 신뢰도: MED
- 핵심 주장: 일별 위험지표는 안정적이다. VIX 17.39(5일 평균 21.53 하회), HY OAS 3.71%로 신용·변동성 경색이 없고 코스피 20일 누적 +10.03%(반전신호 없음)와 기관 순매수(+5475억)가 하단을 지지해 RISK_OFF 근거는 부족하다.
- 핵심 주장: 다만 미국 10년물 금리 4.98%와 물가 부담(미국 CPI 전년비 3.73%·PCE 3.84%, NFP -6.0), 원/달러 5일 +1.57% 상승, 외국인 순매도(-1878억), 시장폭 약화(-1.328)가 경계 요인으로 남아 있다.
- 핵심 주장: 중기 배경인 한국 월별 지표는 2026년 10월 선행·동행지수·전산업생산·소매판매(전월 대비)와 11월 소비자심리(전월 대비)가 둔화했으나 11월 수출금액지수(전년 동월 대비 +105.6%)는 개선돼 상충하며, 물가는 단정하기 어렵다.

### 이익모멘텀 담당자
- 한줄 요약: 반도체 이익률·수출 호조와 국내 생산 부진·미 고금리가 엇갈려 광범위한 실적 추정치 상향 확인 전 중립 유지.
- 국면 태그: NEUTRAL / 신뢰도: MED
- 핵심 주장: 실적 신호 점수(0.0)가 중립이고 시장 폭(-1.328)도 취약해, 반도체 고이익률 헤드라인과 나스닥(+1.92%)·코스피 20일 누적(+10.03%, 5일 +0.37%) 상승이 광범위한 이익 추정치 상향으로 이어졌다고 단정하기 어렵습니다.
- 핵심 주장: 한국 월별 중기 배경은 2026년 11월 수출금액지수 전년 동월 대비 +105.62%로 강하나, 10월 전산업생산(-2.12%)·제조업 가동률(-2.87%)·소매판매(-4.20%)가 전월 대비 부진하고 10월 생산자물가(전년 동월 대비 +7.21%)는 원가·수요 맥락 확인이 필요합니다.
- 핵심 주장: 미국 10년물 금리(4.98%)와 소비자물가(전년 대비 3.73%) 부담, 코스피 외국인 순매도(-2675억) 대 기관 순매수(+4440억) 엇갈림 속에 관세 환급 등 단기 헤드라인과 지속적 가이던스 개선을 구분해야 합니다.

### 브레드스 담당자
- 한줄 요약: 중기 상승추세와 변동성 안정은 유지되나 브레드스 약화·환율 상승·외국인 코스피 매도로 확산 질 점검이 필요한 중립 국면입니다.
- 국면 태그: NEUTRAL / 신뢰도: MED
- 핵심 주장: 코스피는 20일 누적 +10.03%(반전신호 없음)로 중기 상승추세를 유지하나 최근 5일 +0.37%로 둔화됐고, 일간 코스닥(+0.47%)과 5일(+2.22%) 상대 강세로 지수 간 확산이 차별화됨.
- 핵심 주장: 미 나스닥 +1.92% 등 강세와 VIX 하락(17.39, 5일 평균 21.53 하회)은 우호적이나, 브레드스 점수(-1.328) 부진과 원/달러 5일 +1.57% 상승이 내부 확산 질을 제약함.
- 핵심 주장: 일간 수급은 기관(+5,475억) 방어와 코스피 외국인 매도(-2,675억)가 엇갈리며, 중기 배경인 2026년 10~11월 한국 경기·내수·심리 전월 대비 부진과 11월 수출금액지수 전년 동월 대비 급증도 상충함.

### 유동성 담당자
- 한줄 요약: 고금리·강달러와 5일 평균 VIX 21.53 부담이 신용·일간 변동성 안정과 맞서 보수적 중립 구간입니다.
- 국면 태그: NEUTRAL / 신뢰도: MED
- 핵심 주장: 미국 10년물 금리 4.98%, 실질금리 2.84%와 미 CPI 전년비 3.73%가 연준 긴축 경계를 높이고, 달러지수 106.44 및 원/달러 5일 +1.57% 상승이 유동성 부담을 키웁니다.
- 핵심 주장: 일간 VIX 17.39는 VIX3M(20.29)을 하회하고 하이일드 스프레드 3.71%와 유동성 점수 +3.724는 안정적이나, 5일 평균 VIX 21.53이 단기 변동성 잔존을 시사합니다.
- 핵심 주장: 한국 중기 배경은 2026년 10월 경기·생산·소비 전월비 하락과 11월 심리 전월비 악화가 부담이나 11월 수출금액지수 전년동월비 +105.6%가 상충하며 11월 CPI(+2.73%)는 맥락 확인이 필요합니다.

## 6) 에이전트 회의록(1라운드)
- 라운드: 1
- 지표 활용 체크: 7/7명이 수치형 지표 근거를 인용했습니다.
- 진행 메모: 오늘은 7명 중 3명이 숫자 지표를 직접 언급했습니다. 분위기는 급하게 베팅하기보다, 근거를 확인하고 천천히 가자는 쪽으로 모였습니다.
- [매크로 담당자] 저는 매크로 담당자 입장에서 '미국 증시·20일 누적 강세와 고금리·고환율·한국 내수 월별 둔화가 상충해 보수적 중립 관점을 유지하며 불확실성을 주시합니다.' 의견을 유지합니다. 근거 숫자는 foreign_net=-1878억입니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.korea_macro_context, snapshot.market_summary.note, snapshot.flow_summary.foreign_net, snapshot.markets.us.sp500_pct, snapshot.macro.daily.us10y, snapshot.macro.daily.vix, snapshot.macro.monthly.cpi_yoy, snapshot.macro.monthly.nfp_change
- [수급 담당자] 저는 수급 담당자 입장에서 '20일 급등 후 기관 주도로 외인 KOSPI·개인 매물을 흡수하며 고환율·고금리와 업황 기대가 맞서는 중립 순환매 수급 국면입니다.' 의견을 유지합니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.flow_summary.note, snapshot.korean_market_flow, snapshot.cumulative_context.kospi_20d_cum_pct, snapshot.cumulative_context.usdkrw_5d_change_pct, snapshot.markets.fx.usdkrw, snapshot.macro.daily.us10y, snapshot.macro.daily.vix, snapshot.macro.structural.hy_oas
- [섹터 담당자] 저는 섹터 담당자 입장에서 '반도체/AI·수출·나스닥 강세와 고금리·내수 부진·브레드스 약세가 상충해 중립적 선별 접근이 적절하다.' 의견을 유지합니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.news_headlines, snapshot.sector_moves, snapshot.markets.us.nasdaq_pct, snapshot.markets.kr.kospi_pct, snapshot.cumulative_context.kospi_20d_cum_pct, snapshot.cumulative_context.usdkrw_5d_change_pct, snapshot.flow_summary.note, snapshot.macro.daily.us10y
- [리스크 담당자] 저는 리스크 담당자 입장에서 '변동성·신용과 20일 추세는 안정적이나 미 금리·환율·인플레와 한국 중기 경기 둔화가 상충해 중립을 유지한다.' 의견을 유지합니다. 근거 숫자는 vix=17.4입니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.markets.volatility.vix, snapshot.cumulative_context.vix_5d_avg, snapshot.macro.structural.hy_oas, snapshot.cumulative_context.note, snapshot.flow_summary.note, snapshot.macro.daily.us10y, snapshot.macro.monthly.cpi_yoy, snapshot.cumulative_context.usdkrw_5d_change_pct
- [이익모멘텀 담당자] 저는 이익모멘텀 담당자 입장에서 '반도체 이익률·수출 호조와 국내 생산 부진·미 고금리가 엇갈려 광범위한 실적 추정치 상향 확인 전 중립 유지.' 의견을 유지합니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.phase_two_signals.earnings_signal_score, snapshot.phase_two_signals.breadth_signal_score, snapshot.news_headlines, snapshot.korea_macro_context, snapshot.cumulative_context.kospi_20d_cum_pct, snapshot.cumulative_context.kospi_5d_cum_pct, snapshot.markets.us.nasdaq_pct, snapshot.macro.daily.us10y
- [브레드스 담당자] 저는 브레드스 담당자 입장에서 '중기 상승추세와 변동성 안정은 유지되나 브레드스 약화·환율 상승·외국인 코스피 매도로 확산 질 점검이 필요한 중립 국면입니다.' 의견을 유지합니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.cumulative_context.note, snapshot.cumulative_context.kospi_5d_cum_pct, snapshot.phase_two_signals.breadth_signal_score, snapshot.markets.us.nasdaq_pct, snapshot.markets.kr.kosdaq_pct, snapshot.macro.daily.vix, snapshot.cumulative_context.vix_5d_avg, snapshot.cumulative_context.usdkrw_5d_change_pct
- [유동성 담당자] 저는 유동성 담당자 입장에서 '고금리·강달러와 5일 평균 VIX 21.53 부담이 신용·일간 변동성 안정과 맞서 보수적 중립 구간입니다.' 의견을 유지합니다. 근거 숫자는 real_rate=2.84%, dxy=106.44입니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.macro.daily.us10y, snapshot.macro.structural.real_rate, snapshot.macro.monthly.cpi_yoy, snapshot.macro.daily.dxy, snapshot.cumulative_context.usdkrw_5d_change_pct, snapshot.macro.daily.vix, snapshot.cumulative_context.vix_5d_avg, snapshot.macro.structural.hy_oas
- 라운드 결론: 의장 정리: 오늘 다수 의견은 중립입니다. 근거는 KOSPI -0.06%, USD/KRW 1343.96(+0.31%), VIX 17.4, 외국인 -1878억이고, 뉴스는 금리·변동성·지정학 이슈 중심의 경계 톤입니다. 따라서 중립 비중을 유지하면서 확인된 시그널에서만 선별 대응합니다.

## 7) 이견 사항
- 미국 기술주 강세의 국내 확산 가능성: 다수=위원들은 기관 순매수에도 원·달러 환율 상승과 코스피 외국인 순매도가 이어져 중립 판단을 유지했다., 소수=별도의 방향성 소수 의견은 없었다. 섹터 담당자는 나스닥 강세와 반도체 수익성 보도에 따른 선별 기회를, 이익모멘텀 담당자는 실적 추정치 상향 확인의 필요성을 강조했다., 에이전트=[해당 없음]
  - 의미: 외국인 매수가 코스피로 확산되는지와 반도체 수익성 보도가 국내 기업 실적 추정치에 반영되는지를 확인해야 상승의 지속성을 판단할 수 있다.

## 8) AI 원문 응답 (디버깅/검토용)
### 매크로 담당자
```text
{"agent_name": "MACRO", "core_claims": ["미국 증시 반등과 VIX 17.39 안정, 코스피 20일 누적 +10.03% 흐름은 양호하나, 미국 10년물 금리 4.98%·CPI 전년비 3.73%·NFP -6.0 및 원/달러 5일 +1.57% 상승이 거시 부담으로 상충해 중립 국면으로 판단합니다.", "한국 중기 지표는 2026년 10월 선행·동행지수(전월 대비 각 -0.4p)·전산업생산(-2.12%)·소매판매(-4.20%)와 2026년 11월 소비자심리(전월 대비 -2.3p)가 둔화돼, 단기 증시 강세 및 2026년 11월 수출금액지수(전년 동월 대비 +105.62%)와 상충합니다.", "일별로는 코스피 -0.06%·외국인 순매도(-1878억)·환율 1343.96원이 부담이며, 한국 2026년 11월 CPI(전년 동월 대비 +2.73%)는 방향만으로 단정하기 어렵고 지표 간 괴리가 커 추세 지속 여부에 불확실성이 높습니다."], "korean_comment": "미국 증시·20일 누적 강세와 고금리·고환율·한국 내수 월별 둔화가 상충해 보수적 중립 관점을 유지하며 불확실성을 주시합니다.", "regime_tag": "NEUTRAL", "evidence_ids": ["snapshot.korea_macro_context", "snapshot.market_summary.note", "snapshot.flow_summary.foreign_net", "snapshot.markets.us.sp500_pct", "snapshot.macro.daily.us10y", "snapshot.macro.daily.vix", "snapshot.macro.monthly.cpi_yoy", "snapshot.macro.monthly.nfp_change", "snapshot.cumulative_context.kospi_20d_cum_pct", "snapshot.cumulative_context.usdkrw_5d_change_pct"], "confidence": "MED"}
```
### 수급 담당자
```text
{"agent_name": "FLOW", "core_claims": ["핵심 키워드(고환율·연준/금리·반도체/AI·정책리스크): 기관(+5475억: KOSPI+4440·KOSDAQ+1035)이 전체 외인(-1878억)·개인(-3988억) 매물을 흡수. 외인은 KOSPI(-2675억) 매도·KOSDAQ(+797억) 매수로 20일 +10.03% 후 차익·환율매도 혼재, 개인은 양시장 매도로 흡수 비해당.", "원/달러 1343.96(5일+1.57%)·US10Y 4.98%·연준 3.88%·미 CPI 부담과 반도체 이익률·관세환급·HY/IG OAS(3.71/0.99) 안정이 상충. 미 VIX 17.39(5일 21.53)로 국내 변동성 직접 판단 제한적 (VKOSPI 미제공); us2y(4.29%)·us_2y_yield(4.81%) 불일치.", "일별 KOSPI -0.06%는 5일 +0.37%·20일 +10.03%(반전없음) 속 숨고르기. 중기 한국 지표는 2026-10 선행(-0.4p 전월차)·생산(-2.12% MoM), 2026-11 소비심리(-2.3p 전월차) 둔화와 수출금액(+105.62% YoY) 강세가 상충하며 동월 한국 CPI(+2.73% YoY)는 맥락 확인."], "korean_comment": "20일 급등 후 기관 주도로 외인 KOSPI·개인 매물을 흡수하며 고환율·고금리와 업황 기대가 맞서는 중립 순환매 수급 국면입니다.", "regime_tag": "NEUTRAL", "evidence_ids": ["snapshot.flow_summary.note", "snapshot.korean_market_flow", "snapshot.cumulative_context.kospi_20d_cum_pct", "snapshot.cumulative_context.usdkrw_5d_change_pct", "snapshot.markets.fx.usdkrw", "snapshot.macro.daily.us10y", "snapshot.macro.daily.vix", "snapshot.macro.structural.hy_oas", "snapshot.news_headlines", "snapshot.korea_macro_context"], "confidence": "MED"}
```
### 섹터 담당자
```text
{"agent_name": "SECTOR", "core_claims": ["헤드라인상 반도체/AI 고수익성과 미국 관세 환급·국방비 증액 정책 테마가 부각됐으나, 업종 등락 데이터 부재와 미국 CPI·금리(US10Y 4.98%) 부담이 병존한다.", "미국 나스닥(+1.92%) 강세와 KOSPI 20일 누적(+10.03%)·기관 매수에도 KOSPI 외국인 매도, 환율 5일 상승(+1.57%), 브레드스 약세(-1.328)가 혼재한다.", "중기 배경으로 한국 2026년 10월 생산·소비·경기 및 11월 심리 지표는 전월비 부진하나, 11월 수출금액지수는 전년동월비 +105.62%로 상충해 선별 대응이 필요하다."], "korean_comment": "반도체/AI·수출·나스닥 강세와 고금리·내수 부진·브레드스 약세가 상충해 중립적 선별 접근이 적절하다.", "regime_tag": "NEUTRAL", "evidence_ids": ["snapshot.news_headlines", "snapshot.sector_moves", "snapshot.markets.us.nasdaq_pct", "snapshot.markets.kr.kospi_pct", "snapshot.cumulative_context.kospi_20d_cum_pct", "snapshot.cumulative_context.usdkrw_5d_change_pct", "snapshot.flow_summary.note", "snapshot.macro.daily.us10y", "snapshot.phase_two_signals.breadth_signal_score", "snapshot.korea_macro_context"], "confidence": "MED"}
```
### 리스크 담당자
```text
{"agent_name": "RISK", "core_claims": ["일별 위험지표는 안정적이다. VIX 17.39(5일 평균 21.53 하회), HY OAS 3.71%로 신용·변동성 경색이 없고 코스피 20일 누적 +10.03%(반전신호 없음)와 기관 순매수(+5475억)가 하단을 지지해 RISK_OFF 근거는 부족하다.", "다만 미국 10년물 금리 4.98%와 물가 부담(미국 CPI 전년비 3.73%·PCE 3.84%, NFP -6.0), 원/달러 5일 +1.57% 상승, 외국인 순매도(-1878억), 시장폭 약화(-1.328)가 경계 요인으로 남아 있다.", "중기 배경인 한국 월별 지표는 2026년 10월 선행·동행지수·전산업생산·소매판매(전월 대비)와 11월 소비자심리(전월 대비)가 둔화했으나 11월 수출금액지수(전년 동월 대비 +105.6%)는 개선돼 상충하며, 물가는 단정하기 어렵다."], "korean_comment": "변동성·신용과 20일 추세는 안정적이나 미 금리·환율·인플레와 한국 중기 경기 둔화가 상충해 중립을 유지한다.", "regime_tag": "NEUTRAL", "evidence_ids": ["snapshot.markets.volatility.vix", "snapshot.cumulative_context.vix_5d_avg", "snapshot.macro.structural.hy_oas", "snapshot.cumulative_context.note", "snapshot.flow_summary.note", "snapshot.macro.daily.us10y", "snapshot.macro.monthly.cpi_yoy", "snapshot.cumulative_context.usdkrw_5d_change_pct", "snapshot.phase_two_signals.breadth_signal_score", "snapshot.korea_macro_context"], "confidence": "MED"}
```
### 이익모멘텀 담당자
```text
{"agent_name": "EARNINGS-REVISION", "core_claims": ["실적 신호 점수(0.0)가 중립이고 시장 폭(-1.328)도 취약해, 반도체 고이익률 헤드라인과 나스닥(+1.92%)·코스피 20일 누적(+10.03%, 5일 +0.37%) 상승이 광범위한 이익 추정치 상향으로 이어졌다고 단정하기 어렵습니다.", "한국 월별 중기 배경은 2026년 11월 수출금액지수 전년 동월 대비 +105.62%로 강하나, 10월 전산업생산(-2.12%)·제조업 가동률(-2.87%)·소매판매(-4.20%)가 전월 대비 부진하고 10월 생산자물가(전년 동월 대비 +7.21%)는 원가·수요 맥락 확인이 필요합니다.", "미국 10년물 금리(4.98%)와 소비자물가(전년 대비 3.73%) 부담, 코스피 외국인 순매도(-2675억) 대 기관 순매수(+4440억) 엇갈림 속에 관세 환급 등 단기 헤드라인과 지속적 가이던스 개선을 구분해야 합니다."], "korean_comment": "반도체 이익률·수출 호조와 국내 생산 부진·미 고금리가 엇갈려 광범위한 실적 추정치 상향 확인 전 중립 유지.", "regime_tag": "NEUTRAL", "evidence_ids": ["snapshot.phase_two_signals.earnings_signal_score", "snapshot.phase_two_signals.breadth_signal_score", "snapshot.news_headlines", "snapshot.korea_macro_context", "snapshot.cumulative_context.kospi_20d_cum_pct", "snapshot.cumulative_context.kospi_5d_cum_pct", "snapshot.markets.us.nasdaq_pct", "snapshot.macro.daily.us10y", "snapshot.macro.monthly.cpi_yoy", "snapshot.flow_summary.note"], "confidence": "MED"}
```
### 브레드스 담당자
```text
{"agent_name": "breadth_technical", "core_claims": ["코스피는 20일 누적 +10.03%(반전신호 없음)로 중기 상승추세를 유지하나 최근 5일 +0.37%로 둔화됐고, 일간 코스닥(+0.47%)과 5일(+2.22%) 상대 강세로 지수 간 확산이 차별화됨.", "미 나스닥 +1.92% 등 강세와 VIX 하락(17.39, 5일 평균 21.53 하회)은 우호적이나, 브레드스 점수(-1.328) 부진과 원/달러 5일 +1.57% 상승이 내부 확산 질을 제약함.", "일간 수급은 기관(+5,475억) 방어와 코스피 외국인 매도(-2,675억)가 엇갈리며, 중기 배경인 2026년 10~11월 한국 경기·내수·심리 전월 대비 부진과 11월 수출금액지수 전년 동월 대비 급증도 상충함."], "korean_comment": "중기 상승추세와 변동성 안정은 유지되나 브레드스 약화·환율 상승·외국인 코스피 매도로 확산 질 점검이 필요한 중립 국면입니다.", "regime_tag": "NEUTRAL", "evidence_ids": ["snapshot.cumulative_context.note", "snapshot.cumulative_context.kospi_5d_cum_pct", "snapshot.phase_two_signals.breadth_signal_score", "snapshot.markets.us.nasdaq_pct", "snapshot.markets.kr.kosdaq_pct", "snapshot.macro.daily.vix", "snapshot.cumulative_context.vix_5d_avg", "snapshot.cumulative_context.usdkrw_5d_change_pct", "snapshot.flow_summary.note", "snapshot.korea_macro_context"], "confidence": "MED"}
```
### 유동성 담당자
```text
{"agent_name": "LIQUIDITY/POLICY", "core_claims": ["미국 10년물 금리 4.98%, 실질금리 2.84%와 미 CPI 전년비 3.73%가 연준 긴축 경계를 높이고, 달러지수 106.44 및 원/달러 5일 +1.57% 상승이 유동성 부담을 키웁니다.", "일간 VIX 17.39는 VIX3M(20.29)을 하회하고 하이일드 스프레드 3.71%와 유동성 점수 +3.724는 안정적이나, 5일 평균 VIX 21.53이 단기 변동성 잔존을 시사합니다.", "한국 중기 배경은 2026년 10월 경기·생산·소비 전월비 하락과 11월 심리 전월비 악화가 부담이나 11월 수출금액지수 전년동월비 +105.6%가 상충하며 11월 CPI(+2.73%)는 맥락 확인이 필요합니다."], "korean_comment": "고금리·강달러와 5일 평균 VIX 21.53 부담이 신용·일간 변동성 안정과 맞서 보수적 중립 구간입니다.", "regime_tag": "NEUTRAL", "evidence_ids": ["snapshot.macro.daily.us10y", "snapshot.macro.structural.real_rate", "snapshot.macro.monthly.cpi_yoy", "snapshot.macro.daily.dxy", "snapshot.cumulative_context.usdkrw_5d_change_pct", "snapshot.macro.daily.vix", "snapshot.cumulative_context.vix_5d_avg", "snapshot.macro.structural.hy_oas", "snapshot.phase_two_signals.liquidity_signal_score", "snapshot.korea_macro_context"], "confidence": "MED"}
```