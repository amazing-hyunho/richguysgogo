# 데일리 AI 투자위원회 리포트

- 시장 기준일: **2026-12-23**
- 생성 시각(UTC): `2026-12-23T00:57:43.669306+00:00`

## 1) 한눈에 보기
- **위원회 합의**: 위원회는 엄격한 리스크 통제를 전제로 위험자산 비중 확대를 지지합니다.
- **국면 투표**: NEUTRAL=5, RISK_ON=2, RISK_OFF=0
- **다수 국면**: NEUTRAL

## 2) 운영 가이드
- [OpsGuidanceLevel.OK/유지] 확인된 모멘텀 주도주 중심으로 대응합니다.
- [OpsGuidanceLevel.CAUTION/주의] 변동성 한도를 기준으로 포지션 규모를 조절합니다.
- [OpsGuidanceLevel.AVOID/회피] 과열된 돌파 구간 추격 매수는 피합니다.

## 3) 시장/매크로 스냅샷
- **국내 지수**: KOSPI +2.29% / KOSDAQ +0.04%
- **미국 지수**: S&P500 +0.66% / NASDAQ -1.08% / DOW +0.45%
- **환율/변동성**: USD/KRW 1337.54 (+0.08%) / VIX 17.4
- **시장 요약 노트**: KOSPI 2.29%, USD/KRW 1337.54. Headlines loaded. Flows loaded.
- **수급 요약**: 외국인 +830억 / 기관 +4618억 / 개인 -5396억
- **일간 매크로**: 미10년 5.01% / 미2년 4.33% / 2-10 0.68%p / DXY 106.13
- **월간 매크로**: 실업률 4.00% / CPI YoY 3.73% / Core CPI YoY 2.93% / PMI n/a
- **분기/구조**: GDP QoQ 연율 4.30% / 기준금리 3.88% / 실질금리 2.85%

## 4) 위원회 핵심 포인트
- 다수 국면 태그: RISK_ON.
  ↳ 출처: `regime_tuner`
- 코스피는 2.29% 올랐고 코스닥은 0.04% 상승에 그쳤다. 기관과 외국인은 코스피에서 각각 4,844억원, 1,798억원 순매수했고 코스닥에서는 모두 순매도했다.
  ↳ 출처: `KEY_FIGURES_FOR_REPORT, korean_market_flow_breakdown`
- 코스피는 5일 4.995%, 20일 12.728% 상승했다. 원·달러의 5일 하락과 5일 평균을 밑도는 변동성지수는 우호적이나 미국 10년물 5.01%, 나스닥 1.08% 하락과 반도체 수출규제가 상승 확산의 신뢰도를 낮춘다.
  ↳ 출처: `KEY_FIGURES_FOR_REPORT, news_digest`

## 5) AI 에이전트 의견
### 매크로 담당자
- 한줄 요약: 코스피 누적 강세·수출 호조와 한국 10~11월 내수·심리 부진, 미국 5%대 금리·물가 부담이 상충해 중립적 경계가 필요합니다.
- 국면 태그: NEUTRAL / 신뢰도: MED
- 핵심 주장: 코스피는 당일 +2.29%·20일 누적 +12.73% 상승했고 VIX(17.35)·HY OAS(3.57%)와 5일 환율(-1.16%)도 안정적이나, 미국 10년물 금리 5.01%·PCE 3.84%·고용(NFP -6) 둔화 및 나스닥(-1.08%) 약세가 상충해 위험선호 전환을 단정하기 어렵습니다.
- 핵심 주장: 한국 월별 지표(중기 배경)는 2026년 10월 선행(-0.4p)·동행(-0.4p)지수와 생산(-2.1%)·소매판매(-4.2%) 전월비 둔화, 11월 소비심리(-2.3p) 하락이 일별 증시 강세 및 11월 수출금액지수(전년동월비 +105.6%)와 크게 상충합니다.
- 핵심 주장: 한국 11월 소비자물가(+2.73%)·생산자물가(+6.56%, 전년동월비)는 경기·비용 맥락 확인이 필요하며, 미국 반도체 규제와 금리 경로 불확실성이 커 현 지표만으로 방향성이나 현금 비중을 단정하지 않고 중립을 유지합니다.

### 수급 담당자
- 한줄 요약: 기관·외국인의 KOSPI 대형주 집중 매수와 원화 5일 강세가 위험선호 수급을 주도하나, 고금리·수출규제 속 KOSDAQ 이탈로 차별화 양상.
- 국면 태그: RISK_ON / 신뢰도: MED
- 핵심 주장: [반도체/AI·연준/금리·정책 리스크] 전체(외+830·기+4618·개-5396억)는 KOSPI(외+1798·기+4844·개-6604억) 기관·외인 매수가 주도. 외인은 반도체·금리정점 기대에 KOSPI 유입, KOSDAQ(-968억·기-226억)선 수출규제에 리밸런싱 매도해 개인(+1208억) 흡수 지속성 제한적.
- 핵심 주장: KOSPI 5일 +5.00%·20일 +12.73%, 원/달러 1337.54원(5일 -1.16%) 및 HY 3.57%·IG 0.96% 안정이 대형주 유입을 지지하나 미10년 5.01%(기준금리 3.88%) 부담 상존. 미국 VIX 17.35(5일평균 18.89)로 국내 변동성 직접 판단 제한적 (VKOSPI 미제공).
- 핵심 주장: 중기 국내 배경(일별 수급과 구분): 26.10월 선행(전월차 -0.4p)·생산(MoM -2.12%)·소매(MoM -4.20%)와 11월 수출금액(YoY +105.62%)이 상충, 11월 CPI(YoY +2.73%)는 맥락 확인 필요(미 us2y 4.33%≠us_2y_yield 4.86%).

### 섹터 담당자
- 한줄 요약: 반도체/AI 수출규제·고금리 부담과 코스피 누적 강세·한국 수출 호조가 상충해 섹터 관점은 중립 유지.
- 국면 태그: NEUTRAL / 신뢰도: MED
- 핵심 주장: 핵심 키워드는 반도체/AI 수출규제와 금리/연준으로, 미 나스닥(-1.08%) 약세에도 국내는 코스피(+2.29%·20일 +12.73%) 중심 외국인·기관 순매수가 이어지며 섹터 신호가 엇갈림(세부 섹터 등락 미제공).
- 핵심 주장: 미 10년물 금리 5.01%와 1월 연준 금리 인상 경계가 나스닥·코스닥(외국인·기관 순매도) 부담 요인이나, 5일 원/달러 -1.16%와 VIX 17.35 안정으로 코스피 대형주 흐름이 완충됨.
- 핵심 주장: 중기 한국 거시는 2026년 10월 전월 대비 경기·생산·소비 및 11월 전월 대비 심리 부진과 11월 전년 동월 대비 수출금액지수(+105.6%) 급증이 상충해 일별 시장·수급과 구분해 해석 필요.

### 리스크 담당자
- 한줄 요약: 변동성·신용·환율은 안정적이나 미국 고금리·반도체 규제와 한국 10~11월 실물 둔화 등 상충 요인으로 중립 경계를 유지한다.
- 국면 태그: NEUTRAL / 신뢰도: MED
- 핵심 주장: VIX 17.35·VIX3M 20.13 정상 구조, HY OAS 3.57%, 원/달러 5일 -1.16% 및 코스피 20일 +12.73%(반전 없음)로 시스템 리스크 징후는 제한적이다.
- 핵심 주장: 다만 미국 10년물 금리 5.01%, 미국 CPI 전년비 3.73%, 나스닥 -1.08%(반도체 규제·금리 경계)와 코스피 20일 변동성 2.79가 하방 경계 요인이다.
- 핵심 주장: 한국 중기 거시는 2026년 10월 경기·생산·소비와 11월 심리·실업률이 전월비 둔화된 반면 11월 수출금액지수는 전년동월비 강세, 물가는 맥락 확인이 필요해 신호가 상충한다.

### 이익모멘텀 담당자
- 한줄 요약: 반도체 수출과 코스피 누적 강세는 긍정적이나 실적 점수 중립, 미 규제·고금리, 국내 내수 부진이 혼재해 중립 관점을 유지함.
- 국면 태그: NEUTRAL / 신뢰도: MED
- 핵심 주장: 코스피 20일 누적 +12.73%(반전 신호 없음)와 2026년 11월 한국 수출금액지수 전년 동월 대비 +105.62% 급증이 반도체 실적 기대를 지지하나, 실적 신호 점수(0.0)는 광범위한 이익 상향 확산을 아직 확인하지 못함.
- 핵심 주장: 미 반도체 수출규제·엔비디아 강등 헤드라인으로 나스닥이 -1.08% 하락한 반면 국내는 기관 순매수(+4618억)와 코스피 +2.29% 상승이 나타나 단기 규제 충격과 중기 업황 기대가 엇갈림.
- 핵심 주장: 중기 배경인 2026년 10월 한국 전산업생산(-2.12%)·소매판매(-4.20%) 전월 대비 부진과 미 10년물 금리 5.01%가 비반도체 이익 확산을 제약하며, 11월 한국 PPI 전년 동월 대비 +6.56%는 비용·수요 맥락 확인이 필요함.

### 브레드스 담당자
- 한줄 요약: 코스피 중기 상승 추세는 견조하나 코스닥·나스닥 괴리로 확산 질이 제한돼 중간 신뢰도의 위험선호 국면으로 판단합니다.
- 국면 태그: RISK_ON / 신뢰도: MED
- 핵심 주장: 코스피 20일 누적 +12.73%·5일 +5.00% 상승과 반전 신호 부재, 브레드스 점수 +1.157이 중기 기술적 상승 추세를 지지합니다.
- 핵심 주장: 당일 코스피(+2.29%) 대비 코스닥(+0.04%) 정체와 외국인·기관 수급의 코스피 쏠림, 미 S&P500(+0.66%)·나스닥(-1.08%) 괴리로 지수 간 확산 질은 제한적입니다.
- 핵심 주장: VIX가 17.35로 5일 평균(18.89)을 하회해 단기 변동성 압력은 완화됐으나 20일 변동성(2.79)이 남아 중소형주 확산 지속성 확인이 필요합니다.

### 유동성 담당자
- 한줄 요약: 미 고금리·강달러와 연준 인상 경계가 부담이나, 안정된 변동성·크레딧과 원화 강세가 상쇄해 보수적 중립을 유지합니다.
- 국면 태그: NEUTRAL / 신뢰도: MED
- 핵심 주장: 미국 10년물 금리 5.01%, 실질금리 2.85%, 달러인덱스 106.13에 미국 CPI 전년비 3.73%와 1월 연준 금리인상 경계가 겹쳐 긴축 압력이 큽니다.
- 핵심 주장: 반면 VIX 17.35(5일 평균 18.89)와 HY OAS 3.57%는 안정적이고 원/달러도 5일간 1.16% 하락해 단기 유동성 경색 징후는 제한적입니다.
- 핵심 주장: 중기 배경인 한국 지표는 2026년 10월 경기·생산·소비 전월 대비 둔화와 11월 수출금액지수 전년동월비 증가가 상충하며, 11월 물가는 별도 맥락 확인이 필요합니다.

## 6) 에이전트 회의록(1라운드)
- 라운드: 1
- 지표 활용 체크: 7/7명이 수치형 지표 근거를 인용했습니다.
- 진행 메모: 오늘은 7명 중 1명이 숫자 지표를 직접 언급했습니다. 분위기는 급하게 베팅하기보다, 근거를 확인하고 천천히 가자는 쪽으로 모였습니다.
- [매크로 담당자] 저는 매크로 담당자 입장에서 '코스피 누적 강세·수출 호조와 한국 10~11월 내수·심리 부진, 미국 5%대 금리·물가 부담이 상충해 중립적 경계가 필요합니다.' 의견을 유지합니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.korea_macro_context, snapshot.markets.kr.kospi_pct, snapshot.cumulative_context.kospi_20d_cum_pct, snapshot.cumulative_context.usdkrw_5d_change_pct, snapshot.markets.us.nasdaq_pct, snapshot.macro.daily.us10y, snapshot.macro.monthly.pce_yoy, snapshot.macro.monthly.nfp_change
- [수급 담당자] 저는 수급 담당자 입장에서 '기관·외국인의 KOSPI 대형주 집중 매수와 원화 5일 강세가 위험선호 수급을 주도하나, 고금리·수출규제 속 KOSDAQ 이탈로 차별화 양상.' 의견을 유지합니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.korea_macro_context, snapshot.flow_summary.note, snapshot.korean_market_flow, snapshot.news_headlines, snapshot.markets.fx.usdkrw, snapshot.macro.daily.us10y, snapshot.macro.daily.vix, snapshot.macro.structural.hy_oas
- [섹터 담당자] 저는 섹터 담당자 입장에서 '반도체/AI 수출규제·고금리 부담과 코스피 누적 강세·한국 수출 호조가 상충해 섹터 관점은 중립 유지.' 의견을 유지합니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.news_headlines, snapshot.sector_moves, snapshot.markets.kr.kospi_pct, snapshot.markets.us.nasdaq_pct, snapshot.flow_summary.note, snapshot.cumulative_context.kospi_20d_cum_pct, snapshot.cumulative_context.usdkrw_5d_change_pct, snapshot.macro.daily.us10y
- [리스크 담당자] 저는 리스크 담당자 입장에서 '변동성·신용·환율은 안정적이나 미국 고금리·반도체 규제와 한국 10~11월 실물 둔화 등 상충 요인으로 중립 경계를 유지한다.' 의견을 유지합니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.macro.daily.vix, snapshot.macro.daily.vix3m, snapshot.macro.structural.hy_oas, snapshot.macro.daily.us10y, snapshot.macro.monthly.cpi_yoy, snapshot.markets.us.nasdaq_pct, snapshot.news_headlines, snapshot.cumulative_context.usdkrw_5d_change_pct
- [이익모멘텀 담당자] 저는 이익모멘텀 담당자 입장에서 '반도체 수출과 코스피 누적 강세는 긍정적이나 실적 점수 중립, 미 규제·고금리, 국내 내수 부진이 혼재해 중립 관점을 유지함.' 의견을 유지합니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.phase_two_signals.earnings_signal_score, snapshot.cumulative_context.kospi_20d_cum_pct, snapshot.cumulative_context.kospi_5d_cum_pct, snapshot.cumulative_context.reversal_signal, snapshot.markets.kr.kospi_pct, snapshot.markets.us.nasdaq_pct, snapshot.news_headlines, snapshot.korea_macro_context
- [브레드스 담당자] 저는 브레드스 담당자 입장에서 '코스피 중기 상승 추세는 견조하나 코스닥·나스닥 괴리로 확산 질이 제한돼 중간 신뢰도의 위험선호 국면으로 판단합니다.' 의견을 유지합니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.cumulative_context.kospi_5d_cum_pct, snapshot.cumulative_context.note, snapshot.phase_two_signals.breadth_signal_score, snapshot.markets.kr.kospi_pct, snapshot.markets.kr.kosdaq_pct, snapshot.korean_market_flow, snapshot.markets.us.sp500_pct, snapshot.markets.us.nasdaq_pct
- [유동성 담당자] 저는 유동성 담당자 입장에서 '미 고금리·강달러와 연준 인상 경계가 부담이나, 안정된 변동성·크레딧과 원화 강세가 상쇄해 보수적 중립을 유지합니다.' 의견을 유지합니다. 근거 숫자는 real_rate=2.85%, dxy=106.13입니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.macro.daily.us10y, snapshot.macro.structural.real_rate, snapshot.macro.daily.dxy, snapshot.macro.monthly.cpi_yoy, snapshot.news_headlines, snapshot.macro.daily.vix, snapshot.cumulative_context.vix_5d_avg, snapshot.macro.structural.hy_oas
- 라운드 결론: 의장 정리: 오늘 다수 의견은 중립입니다. 근거는 KOSPI +2.29%, USD/KRW 1337.54(+0.08%), VIX 17.4, 외국인 +830억이고, 뉴스는 금리·변동성·지정학 이슈 중심의 경계 톤입니다. 따라서 중립 비중을 유지하면서 확인된 시그널에서만 선별 대응합니다.

## 7) 이견 사항
- 코스피 강세를 위험선호 국면으로 볼 수 있는 범위: 다수=매크로·섹터·리스크·이익모멘텀·유동성 담당자는 코스피 강세를 인정하면서도 미국 고금리와 반도체 규제, 국내 내수 둔화를 근거로 중립을 유지했다., 소수=수급 담당자는 기관·외국인의 코스피 동반 순매수와 최근 원화 강세를, 시장 확산 담당자는 코스피 누적 상승과 반전 신호 부재를 근거로 제한적인 위험선호로 판단했다., 에이전트=[수급 담당자, 브레드스 담당자]
  - 의미: 코스피 상승의 지속 여부는 기관 매수로 점검할 수 있고, 시장 전반으로의 확산 여부는 코스닥 외국인·기관 수급이 개선되는지에 달려 있다.

## 8) AI 원문 응답 (디버깅/검토용)
### 매크로 담당자
```text
{"agent_name": "MACRO", "core_claims": ["코스피는 당일 +2.29%·20일 누적 +12.73% 상승했고 VIX(17.35)·HY OAS(3.57%)와 5일 환율(-1.16%)도 안정적이나, 미국 10년물 금리 5.01%·PCE 3.84%·고용(NFP -6) 둔화 및 나스닥(-1.08%) 약세가 상충해 위험선호 전환을 단정하기 어렵습니다.", "한국 월별 지표(중기 배경)는 2026년 10월 선행(-0.4p)·동행(-0.4p)지수와 생산(-2.1%)·소매판매(-4.2%) 전월비 둔화, 11월 소비심리(-2.3p) 하락이 일별 증시 강세 및 11월 수출금액지수(전년동월비 +105.6%)와 크게 상충합니다.", "한국 11월 소비자물가(+2.73%)·생산자물가(+6.56%, 전년동월비)는 경기·비용 맥락 확인이 필요하며, 미국 반도체 규제와 금리 경로 불확실성이 커 현 지표만으로 방향성이나 현금 비중을 단정하지 않고 중립을 유지합니다."], "korean_comment": "코스피 누적 강세·수출 호조와 한국 10~11월 내수·심리 부진, 미국 5%대 금리·물가 부담이 상충해 중립적 경계가 필요합니다.", "regime_tag": "NEUTRAL", "evidence_ids": ["snapshot.korea_macro_context", "snapshot.markets.kr.kospi_pct", "snapshot.cumulative_context.kospi_20d_cum_pct", "snapshot.cumulative_context.usdkrw_5d_change_pct", "snapshot.markets.us.nasdaq_pct", "snapshot.macro.daily.us10y", "snapshot.macro.monthly.pce_yoy", "snapshot.macro.monthly.nfp_change", "snapshot.macro.daily.vix", "snapshot.macro.structural.hy_oas"], "confidence": "MED"}
```
### 수급 담당자
```text
{"agent_name": "FLOW", "core_claims": ["[반도체/AI·연준/금리·정책 리스크] 전체(외+830·기+4618·개-5396억)는 KOSPI(외+1798·기+4844·개-6604억) 기관·외인 매수가 주도. 외인은 반도체·금리정점 기대에 KOSPI 유입, KOSDAQ(-968억·기-226억)선 수출규제에 리밸런싱 매도해 개인(+1208억) 흡수 지속성 제한적.", "KOSPI 5일 +5.00%·20일 +12.73%, 원/달러 1337.54원(5일 -1.16%) 및 HY 3.57%·IG 0.96% 안정이 대형주 유입을 지지하나 미10년 5.01%(기준금리 3.88%) 부담 상존. 미국 VIX 17.35(5일평균 18.89)로 국내 변동성 직접 판단 제한적 (VKOSPI 미제공).", "중기 국내 배경(일별 수급과 구분): 26.10월 선행(전월차 -0.4p)·생산(MoM -2.12%)·소매(MoM -4.20%)와 11월 수출금액(YoY +105.62%)이 상충, 11월 CPI(YoY +2.73%)는 맥락 확인 필요(미 us2y 4.33%≠us_2y_yield 4.86%)."], "korean_comment": "기관·외국인의 KOSPI 대형주 집중 매수와 원화 5일 강세가 위험선호 수급을 주도하나, 고금리·수출규제 속 KOSDAQ 이탈로 차별화 양상.", "regime_tag": "RISK_ON", "evidence_ids": ["snapshot.korea_macro_context", "snapshot.flow_summary.note", "snapshot.korean_market_flow", "snapshot.news_headlines", "snapshot.markets.fx.usdkrw", "snapshot.macro.daily.us10y", "snapshot.macro.daily.vix", "snapshot.macro.structural.hy_oas", "snapshot.cumulative_context.kospi_20d_cum_pct", "snapshot.cumulative_context.usdkrw_5d_change_pct"], "confidence": "MED"}
```
### 섹터 담당자
```text
{"agent_name": "SECTOR", "core_claims": ["핵심 키워드는 반도체/AI 수출규제와 금리/연준으로, 미 나스닥(-1.08%) 약세에도 국내는 코스피(+2.29%·20일 +12.73%) 중심 외국인·기관 순매수가 이어지며 섹터 신호가 엇갈림(세부 섹터 등락 미제공).", "미 10년물 금리 5.01%와 1월 연준 금리 인상 경계가 나스닥·코스닥(외국인·기관 순매도) 부담 요인이나, 5일 원/달러 -1.16%와 VIX 17.35 안정으로 코스피 대형주 흐름이 완충됨.", "중기 한국 거시는 2026년 10월 전월 대비 경기·생산·소비 및 11월 전월 대비 심리 부진과 11월 전년 동월 대비 수출금액지수(+105.6%) 급증이 상충해 일별 시장·수급과 구분해 해석 필요."], "korean_comment": "반도체/AI 수출규제·고금리 부담과 코스피 누적 강세·한국 수출 호조가 상충해 섹터 관점은 중립 유지.", "regime_tag": "NEUTRAL", "evidence_ids": ["snapshot.news_headlines", "snapshot.sector_moves", "snapshot.markets.kr.kospi_pct", "snapshot.markets.us.nasdaq_pct", "snapshot.flow_summary.note", "snapshot.cumulative_context.kospi_20d_cum_pct", "snapshot.cumulative_context.usdkrw_5d_change_pct", "snapshot.macro.daily.us10y", "snapshot.markets.volatility.vix", "snapshot.korea_macro_context"], "confidence": "MED"}
```
### 리스크 담당자
```text
{"agent_name": "RISK", "core_claims": ["VIX 17.35·VIX3M 20.13 정상 구조, HY OAS 3.57%, 원/달러 5일 -1.16% 및 코스피 20일 +12.73%(반전 없음)로 시스템 리스크 징후는 제한적이다.", "다만 미국 10년물 금리 5.01%, 미국 CPI 전년비 3.73%, 나스닥 -1.08%(반도체 규제·금리 경계)와 코스피 20일 변동성 2.79가 하방 경계 요인이다.", "한국 중기 거시는 2026년 10월 경기·생산·소비와 11월 심리·실업률이 전월비 둔화된 반면 11월 수출금액지수는 전년동월비 강세, 물가는 맥락 확인이 필요해 신호가 상충한다."], "korean_comment": "변동성·신용·환율은 안정적이나 미국 고금리·반도체 규제와 한국 10~11월 실물 둔화 등 상충 요인으로 중립 경계를 유지한다.", "regime_tag": "NEUTRAL", "evidence_ids": ["snapshot.macro.daily.vix", "snapshot.macro.daily.vix3m", "snapshot.macro.structural.hy_oas", "snapshot.macro.daily.us10y", "snapshot.macro.monthly.cpi_yoy", "snapshot.markets.us.nasdaq_pct", "snapshot.news_headlines", "snapshot.cumulative_context.usdkrw_5d_change_pct", "snapshot.cumulative_context.note", "snapshot.korea_macro_context"], "confidence": "MED"}
```
### 이익모멘텀 담당자
```text
{"agent_name": "EARNINGS-REVISION", "core_claims": ["코스피 20일 누적 +12.73%(반전 신호 없음)와 2026년 11월 한국 수출금액지수 전년 동월 대비 +105.62% 급증이 반도체 실적 기대를 지지하나, 실적 신호 점수(0.0)는 광범위한 이익 상향 확산을 아직 확인하지 못함.", "미 반도체 수출규제·엔비디아 강등 헤드라인으로 나스닥이 -1.08% 하락한 반면 국내는 기관 순매수(+4618억)와 코스피 +2.29% 상승이 나타나 단기 규제 충격과 중기 업황 기대가 엇갈림.", "중기 배경인 2026년 10월 한국 전산업생산(-2.12%)·소매판매(-4.20%) 전월 대비 부진과 미 10년물 금리 5.01%가 비반도체 이익 확산을 제약하며, 11월 한국 PPI 전년 동월 대비 +6.56%는 비용·수요 맥락 확인이 필요함."], "korean_comment": "반도체 수출과 코스피 누적 강세는 긍정적이나 실적 점수 중립, 미 규제·고금리, 국내 내수 부진이 혼재해 중립 관점을 유지함.", "regime_tag": "NEUTRAL", "evidence_ids": ["snapshot.phase_two_signals.earnings_signal_score", "snapshot.cumulative_context.kospi_20d_cum_pct", "snapshot.cumulative_context.kospi_5d_cum_pct", "snapshot.cumulative_context.reversal_signal", "snapshot.markets.kr.kospi_pct", "snapshot.markets.us.nasdaq_pct", "snapshot.news_headlines", "snapshot.korea_macro_context", "snapshot.flow_summary.institution_net", "snapshot.macro.daily.us10y"], "confidence": "MED"}
```
### 브레드스 담당자
```text
{"agent_name": "BREADTH_TECHNICAL", "core_claims": ["코스피 20일 누적 +12.73%·5일 +5.00% 상승과 반전 신호 부재, 브레드스 점수 +1.157이 중기 기술적 상승 추세를 지지합니다.", "당일 코스피(+2.29%) 대비 코스닥(+0.04%) 정체와 외국인·기관 수급의 코스피 쏠림, 미 S&P500(+0.66%)·나스닥(-1.08%) 괴리로 지수 간 확산 질은 제한적입니다.", "VIX가 17.35로 5일 평균(18.89)을 하회해 단기 변동성 압력은 완화됐으나 20일 변동성(2.79)이 남아 중소형주 확산 지속성 확인이 필요합니다."], "korean_comment": "코스피 중기 상승 추세는 견조하나 코스닥·나스닥 괴리로 확산 질이 제한돼 중간 신뢰도의 위험선호 국면으로 판단합니다.", "regime_tag": "RISK_ON", "evidence_ids": ["snapshot.cumulative_context.kospi_5d_cum_pct", "snapshot.cumulative_context.note", "snapshot.phase_two_signals.breadth_signal_score", "snapshot.markets.kr.kospi_pct", "snapshot.markets.kr.kosdaq_pct", "snapshot.korean_market_flow", "snapshot.markets.us.sp500_pct", "snapshot.markets.us.nasdaq_pct", "snapshot.markets.volatility.vix", "snapshot.cumulative_context.vix_5d_avg"], "confidence": "MED"}
```
### 유동성 담당자
```text
{"agent_name": "LIQUIDITY/POLICY", "core_claims": ["미국 10년물 금리 5.01%, 실질금리 2.85%, 달러인덱스 106.13에 미국 CPI 전년비 3.73%와 1월 연준 금리인상 경계가 겹쳐 긴축 압력이 큽니다.", "반면 VIX 17.35(5일 평균 18.89)와 HY OAS 3.57%는 안정적이고 원/달러도 5일간 1.16% 하락해 단기 유동성 경색 징후는 제한적입니다.", "중기 배경인 한국 지표는 2026년 10월 경기·생산·소비 전월 대비 둔화와 11월 수출금액지수 전년동월비 증가가 상충하며, 11월 물가는 별도 맥락 확인이 필요합니다."], "korean_comment": "미 고금리·강달러와 연준 인상 경계가 부담이나, 안정된 변동성·크레딧과 원화 강세가 상쇄해 보수적 중립을 유지합니다.", "regime_tag": "NEUTRAL", "evidence_ids": ["snapshot.macro.daily.us10y", "snapshot.macro.structural.real_rate", "snapshot.macro.daily.dxy", "snapshot.macro.monthly.cpi_yoy", "snapshot.news_headlines", "snapshot.macro.daily.vix", "snapshot.cumulative_context.vix_5d_avg", "snapshot.macro.structural.hy_oas", "snapshot.cumulative_context.usdkrw_5d_change_pct", "snapshot.korea_macro_context"], "confidence": "MED"}
```