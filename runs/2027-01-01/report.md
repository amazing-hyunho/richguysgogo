# 데일리 AI 투자위원회 리포트

- 시장 기준일: **2027-01-01**
- 생성 시각(UTC): `2026-12-31T16:03:41.056414+00:00`

## 1) 한눈에 보기
- **위원회 합의**: 기관 매도가 코스피에 집중되고 외국인과 기관의 코스닥 순매수가 이어지는 가운데, 미국 고금리와 변동성 부담을 감안해 보수적 중립을 유지한다.
- **국면 투표**: NEUTRAL=6, RISK_ON=0, RISK_OFF=1
- **다수 국면**: NEUTRAL

## 2) 운영 가이드
- [OpsGuidanceLevel.OK/유지] 중립 기조에서 양 시장의 외국인·기관 수급 지속성을 확인한다.
- [OpsGuidanceLevel.CAUTION/주의] 미국 장기금리와 VIX가 높은 수준을 이어가는지, 원·달러 하락이 지속되는지 점검한다.
- [OpsGuidanceLevel.AVOID/회피] 코스닥 하루 강세나 구리 급등을 근거로 시장 전반의 반등을 추격하는 대응은 피한다.

## 3) 시장/매크로 스냅샷
- **국내 지수**: KOSPI -1.16% / KOSDAQ +2.27%
- **미국 지수**: S&P500 -0.95% / NASDAQ -1.17% / DOW -0.93%
- **환율/변동성**: USD/KRW 1333.88 (-0.41%) / VIX 18.4
- **시장 요약 노트**: KOSPI -1.16%, USD/KRW 1333.88. Headlines loaded. Flows loaded.
- **수급 요약**: 외국인 -1713억 / 기관 -7170억 / 개인 +8443억
- **일간 매크로**: 미10년 5.18% / 미2년 4.29% / 2-10 0.89%p / DXY 107.25
- **월간 매크로**: 실업률 4.00% / CPI YoY 3.73% / Core CPI YoY 2.93% / PMI n/a
- **분기/구조**: GDP QoQ 연율 4.30% / 기준금리 3.88% / 실질금리 3.02%

## 4) 위원회 핵심 포인트
- 12월 30일 기관 순매도 7,170억원이 양 시장 수급을 주도했다. 코스피는 1.16% 하락했고, 외국인과 기관이 동반 순매수한 코스닥은 2.27% 상승했다.
  ↳ 출처: `CORE_SIGNALS, korean_market_flow_breakdown`
- 미국 10년물 금리 5.18%와 5일 평균을 웃도는 VIX 18.40은 경계 요인이다. 원·달러는 당일 0.41% 하락했지만 5일간 0.048% 상승해 환율 완화의 지속성은 더 지켜봐야 한다.
  ↳ 출처: `CORE_SIGNALS, SUPPORTING_SIGNALS, news_digest`
- 한국의 2026년 11월 동행지수와 전산업생산은 전월 대비 개선됐지만 선행지수와 소매판매는 하락했고, 12월 소비자·경제심리도 전월보다 약해졌다.
  ↳ 출처: `korea_macro_context`

## 5) AI 에이전트 의견
### 매크로 담당자
- 한줄 요약: 미 고금리·코스피 누적 약세와 신용·코스닥·한국 지표 혼조가 상충해 불확실성이 커 보수적 중립을 유지합니다.
- 국면 태그: NEUTRAL / 신뢰도: LOW
- 핵심 주장: 미국 10년물 금리(5.18%)·CPI(3.73%) 부담과 고용 둔화(NFP -6) 속 코스피는 5일(-3.59%)·20일(-2.73%) 약세이나, HY OAS(3.56)·VIX(18.40) 안정으로 전면 위험회피는 미확정입니다.
- 핵심 주장: 한국 월별 지표는 2026년 11월 동행지수(전월비 +0.3p)·전산업생산(전월비 +0.58%)·수출금액지수(전년동월비 +105.6%) 개선과 선행지수(-0.4p)·소매판매(-1.79%) 및 12월 소비자심리(-1.1p) 둔화가 혼재합니다.
- 핵심 주장: 일별 코스닥 반등(+2.27%, 5일 +10.14%)과 원/달러 하락(-0.41%)은 코스피 약세(-1.16%)·외국인·기관 매도 및 11~12월 한국 내수·심리 둔화와 상충해 방향성 확신이 어렵습니다.

### 수급 담당자
- 한줄 요약: 고금리·AI 부담 속 KOSPI 기관·외인 매도를 개인이 흡수하고 KOSDAQ으로 외인·기관이 순환하는 혼조·중립 수급 국면.
- 국면 태그: NEUTRAL / 신뢰도: MED
- 핵심 주장: 핵심키워드[고금리·연준,강달러·환율,AI속도조절,관세·유가]: 기관 주도 매도 속 전체(외-1713·기-7170·개+8443억)와 달리 KOSPI(외-2408·기-9307)에 매도 집중, KOSDAQ(외+695·기+2137)은 매수 전환. 원/달러 -0.41%로 환율발 이탈보다 고금리·AI 부담 리밸런싱 성격.
- 핵심 주장: KOSPI 개인 +11490억(KOSDAQ -3047억) 저가매수 방어 중이나 5일 -3.59%·20일 -2.73%(KOSDAQ 5일 +10.14%) 누적 약세 속 펀더멘털 기반 지속성은 제한적. 미 금리(10Y 5.18%,기준 3.88%) 부담·신용(HY 3.56,IG 0.96) 안정 병존, 환율(1333.88 vs 1329.69) 괴리 유의.
- 핵심 주장: 미국 VIX 18.40(5일 평균 16.85)·원/달러 5일 +0.05%는 완만하나 국내 변동성 직접 판단 제한적 (VKOSPI 미제공). 중기 한국 지표는 11월 전월비 생산+0.58%·전년비 수출금액+105.6% 개선과 11월 선행-0.4p·소매-1.79%·12월 전월차 심리 둔화가 혼조.

### 섹터 담당자
- 한줄 요약: 금리·유가·관세·AI 부담으로 코스피는 약세이나 코스닥 외인·기관 유입과 혼조 한국 거시로 중립적 차별화 국면.
- 국면 태그: NEUTRAL / 신뢰도: MED
- 핵심 주장: 세부 섹터 등락(n/a) 미제공 속 헤드라인 핵심 신호는 금리·유가(WTI 81.27)·AI 속도 조절론·트럼프 관세·구리 급등이며, 나스닥(-1.17%) 약세와 에너지/원자재·정책/테마 경계가 혼재한다.
- 핵심 주장: 일별·누적 수급은 코스피(-1.16%, 5일 -3.59%, 20일 -2.73%)의 외인(-2408억)·기관(-9307억) 순매도와 코스닥(+2.27%, 5일 +10.14%)의 외인(+695억)·기관(+2137억) 순매수가 극명히 엇갈린다.
- 핵심 주장: 중기 배경인 한국 지표는 2026년 11월 전산업생산(전월비 +0.58%)·수출금액지수(전년동월비 +105.62%) 개선과 제조업 가동률(-1.52%)·설비투자(-1.25%)·소매판매(-1.79%) 전월비 둔화 및 12월 심리(전월차 하락) 부진이 상충한다.

### 리스크 담당자
- 한줄 요약: 코스피 수급 약세와 미국 고금리 부담이 있으나 변동성·신용스프레드·환율이 안정적이어서 중립 기조를 유지합니다.
- 국면 태그: NEUTRAL / 신뢰도: MED
- 핵심 주장: 코스피 5일(-3.59%)·20일(-2.73%) 약세와 외인(-2408억)·기관(-9307억) 매도에도 VIX 18.40(VIX3M 19.97)·HY OAS 3.56%·환율 1333.88원(-0.41%)과 코스닥(+2.27%) 강세로 구체적 위험회피 징후는 부족합니다.
- 핵심 주장: 다만 미국 10년물 금리 5.18%, CPI 전년비 3.73%, 비농업고용 -6.0, 미 증시 약세(S&P500 -0.95%) 및 관세·유가(81.27달러) 부담이 남아 있어 위험선호 전환 대신 중립 기조가 타당합니다.
- 핵심 주장: 중기 국내 배경은 2026년 11월 동행지수(+0.3p)·생산(+0.58%) 개선과 선행(-0.4p)·소매판매(-1.79%)·12월 심리 하락(이상 전월비)이 상충하며, 11월 생산자물가(전년동월비 +6.56%)는 맥락 확인이 필요합니다.

### 이익모멘텀 담당자
- 한줄 요약: 이익 추정치 추세 전환 근거가 부족하고 거시·수급·한국 월별 지표가 혼조여서 실적 모멘텀은 중립 관망이 적절합니다.
- 국면 태그: NEUTRAL / 신뢰도: LOW
- 핵심 주장: 실적신호 점수(0.0)가 중립이고 코스피 5일(-3.59%)·20일(-2.73%) 약세와 코스닥 5일(+10.14%)·당일(+2.27%) 강세가 엇갈려, AI 속도조절·관세 헤드라인을 추세적 이익 하향으로 단정하기 어렵습니다.
- 핵심 주장: 미국 10년물 금리(5.18%)·WTI(81.27달러)와 코스피 외인·기관 일별 순매도는 마진·밸류에이션 부담을 시사하나, 직접적 기업 가이던스 하향 근거는 아직 부족합니다.
- 핵심 주장: 중기 한국 월별 지표는 2026년 11월 수출금액지수(전년동월비 +105.6%)·전산업생산(전월비 +0.58%) 개선과 설비투자(전월비 -1.25%)·12월 경제심리(전월차 -2.2p) 둔화가 상충하며, 11월 PPI(전년동월비 +6.56%)도 비용·수요 해석이 엇갈립니다.

### 브레드스 담당자
- 한줄 요약: 코스피·미 기술주 조정 속 코스닥 순환매와 정상 VIX 기간구조가 공존해 전면 위험회피보다 차별화 중립 국면입니다.
- 국면 태그: NEUTRAL / 신뢰도: MED
- 핵심 주장: 코스피는 일간 -1.16%·5일 -3.59%·20일 -2.73% 약세이고 나스닥(-1.17%)도 조정받았으나 코스닥(+2.27%, 5일 +10.14%)이 강세를 보여 지수 확산이 엇갈립니다.
- 핵심 주장: 수급도 코스피(외국인 -2408억·기관 -9307억) 매도와 코스닥(외국인 +695억·기관 +2137억) 매수로 엇갈리며 폭 점수(1.569)가 양수여서 순환매 차별화 장세에 가깝습니다.
- 핵심 주장: VIX(18.40)가 VIX3M(19.97) 아래 콘탱고이고 20일 반전 신호도 없어 패닉은 제한적이며, 2026년 11월 한국 선행·동행지수(전월비 -0.4p/+0.3p) 등 중기 배경도 혼조입니다.

### 유동성 담당자
- 한줄 요약: 5%대 미 국채금리·강달러와 변동성 상승이 누적 약세와 맞물려 보수적 위험회피 기조 유지가 타당함.
- 국면 태그: RISK_OFF / 신뢰도: MED
- 핵심 주장: 미 국채 10년물 5.18%와 실질금리 3.02%, 달러인덱스 107.25로 긴축적 유동성 환경이 지속되며 미 CPI(3.73%)·PCE(3.75%)가 정책 완화 여력을 제약함.
- 핵심 주장: VIX가 5일 평균(16.85)을 웃도는 18.40으로 상승했고 코스피도 5일 -3.59%·20일 -2.73% 누적 약세를 이어가 보수적 위험회피 대응이 필요함.
- 핵심 주장: HY OAS(3.56%)·VIX3M(19.97)과 원/달러 5일(+0.05%)은 급격한 경색 부재를 시사하나, 중기 배경인 한국 2026년 12월 심리(전월비 하락)와 11월 생산·소비(전월비) 혼조가 공존함.

## 6) 에이전트 회의록(1라운드)
- 라운드: 1
- 지표 활용 체크: 7/7명이 수치형 지표 근거를 인용했습니다.
- 진행 메모: 오늘은 7명 중 4명이 숫자 지표를 직접 언급했습니다. 분위기는 급하게 베팅하기보다, 근거를 확인하고 천천히 가자는 쪽으로 모였습니다.
- [매크로 담당자] 저는 매크로 담당자 입장에서 '미 고금리·코스피 누적 약세와 신용·코스닥·한국 지표 혼조가 상충해 불확실성이 커 보수적 중립을 유지합니다.' 의견을 유지합니다. 근거 숫자는 vix=18.4입니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.korea_macro_context, snapshot.market_summary.note, snapshot.flow_summary.note, snapshot.markets.kr.kosdaq_pct, snapshot.markets.volatility.vix, snapshot.macro.daily.us10y, snapshot.macro.monthly.cpi_yoy, snapshot.macro.structural.hy_oas
- [수급 담당자] 저는 수급 담당자 입장에서 '고금리·AI 부담 속 KOSPI 기관·외인 매도를 개인이 흡수하고 KOSDAQ으로 외인·기관이 순환하는 혼조·중립 수급 국면.' 의견을 유지합니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.flow_summary.note, snapshot.korean_market_flow, snapshot.markets.kr.kospi_pct, snapshot.markets.kr.kosdaq_pct, snapshot.markets.fx.usdkrw, snapshot.macro.daily.us10y, snapshot.macro.structural.hy_oas, snapshot.cumulative_context.kospi_5d_cum_pct
- [섹터 담당자] 저는 섹터 담당자 입장에서 '금리·유가·관세·AI 부담으로 코스피는 약세이나 코스닥 외인·기관 유입과 혼조 한국 거시로 중립적 차별화 국면.' 의견을 유지합니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.news_headlines, snapshot.sector_moves, snapshot.markets.kr.kospi_pct, snapshot.markets.kr.kosdaq_pct, snapshot.markets.us.nasdaq_pct, snapshot.korean_market_flow, snapshot.macro.daily.oil_wti, snapshot.cumulative_context.kospi_5d_cum_pct
- [리스크 담당자] 저는 리스크 담당자 입장에서 '코스피 수급 약세와 미국 고금리 부담이 있으나 변동성·신용스프레드·환율이 안정적이어서 중립 기조를 유지합니다.' 의견을 유지합니다. 근거 숫자는 vix=18.4입니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.cumulative_context.kospi_5d_cum_pct, snapshot.cumulative_context.kospi_20d_cum_pct, snapshot.markets.volatility.vix, snapshot.macro.daily.vix3m, snapshot.macro.structural.hy_oas, snapshot.markets.fx.usdkrw, snapshot.macro.daily.us10y, snapshot.korean_market_flow
- [이익모멘텀 담당자] 저는 이익모멘텀 담당자 입장에서 '이익 추정치 추세 전환 근거가 부족하고 거시·수급·한국 월별 지표가 혼조여서 실적 모멘텀은 중립 관망이 적절합니다.' 의견을 유지합니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.phase_two_signals.earnings_signal_score, snapshot.cumulative_context.kospi_5d_cum_pct, snapshot.cumulative_context.kospi_20d_cum_pct, snapshot.markets.kr.kosdaq_pct, snapshot.news_headlines, snapshot.macro.daily.us10y, snapshot.macro.daily.oil_wti, snapshot.korean_market_flow
- [브레드스 담당자] 저는 브레드스 담당자 입장에서 '코스피·미 기술주 조정 속 코스닥 순환매와 정상 VIX 기간구조가 공존해 전면 위험회피보다 차별화 중립 국면입니다.' 의견을 유지합니다. 근거 숫자는 vix=18.4입니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.markets.kr.kospi_pct, snapshot.markets.kr.kosdaq_pct, snapshot.markets.us.nasdaq_pct, snapshot.korean_market_flow, snapshot.markets.volatility.vix, snapshot.macro.daily.vix3m, snapshot.phase_two_signals.breadth_signal_score, snapshot.cumulative_context.kospi_5d_cum_pct
- [유동성 담당자] 저는 유동성 담당자 입장에서 '5%대 미 국채금리·강달러와 변동성 상승이 누적 약세와 맞물려 보수적 위험회피 기조 유지가 타당함.' 의견을 유지합니다. 근거 숫자는 real_rate=3.02%, dxy=107.25입니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.macro.daily.us10y, snapshot.macro.structural.real_rate, snapshot.macro.daily.dxy, snapshot.macro.monthly.cpi_yoy, snapshot.macro.daily.vix, snapshot.cumulative_context.vix_5d_avg, snapshot.macro.structural.hy_oas, snapshot.cumulative_context.usdkrw_5d_change_pct
- 라운드 결론: 의장 정리: 오늘 다수 의견은 중립입니다. 근거는 KOSPI -1.16%, USD/KRW 1333.88(-0.41%), VIX 18.4, 외국인 -1713억이고, 뉴스는 금리·변동성·지정학 이슈 중심의 경계 톤입니다. 따라서 중립 비중을 유지하면서 확인된 시그널에서만 선별 대응합니다.

## 7) 이견 사항
- 미국 고금리와 변동성을 국내 위험회피 신호로 볼지: 다수=수급·매크로 담당자 등 6명은 코스피 누적 약세에도 코스닥 외국인·기관 순매수와 원·달러 당일 하락이 공존해 중립을 유지했다., 소수=유동성 담당자는 미국 실질금리 3.02%, 달러인덱스 107.25, VIX의 5일 평균 상회를 들어 위험회피를 선호했다., 에이전트=[liquidity]
  - 의미: 미국 금융 여건과 국내 지수별 수급이 엇갈려 중립 판단의 확신을 낮춘다. 코스닥 순매수가 유지되는지와 변동성 부담이 커지는지가 판단을 가른다.

## 8) AI 원문 응답 (디버깅/검토용)
### 매크로 담당자
```text
{"agent_name": "MACRO", "core_claims": ["미국 10년물 금리(5.18%)·CPI(3.73%) 부담과 고용 둔화(NFP -6) 속 코스피는 5일(-3.59%)·20일(-2.73%) 약세이나, HY OAS(3.56)·VIX(18.40) 안정으로 전면 위험회피는 미확정입니다.", "한국 월별 지표는 2026년 11월 동행지수(전월비 +0.3p)·전산업생산(전월비 +0.58%)·수출금액지수(전년동월비 +105.6%) 개선과 선행지수(-0.4p)·소매판매(-1.79%) 및 12월 소비자심리(-1.1p) 둔화가 혼재합니다.", "일별 코스닥 반등(+2.27%, 5일 +10.14%)과 원/달러 하락(-0.41%)은 코스피 약세(-1.16%)·외국인·기관 매도 및 11~12월 한국 내수·심리 둔화와 상충해 방향성 확신이 어렵습니다."], "korean_comment": "미 고금리·코스피 누적 약세와 신용·코스닥·한국 지표 혼조가 상충해 불확실성이 커 보수적 중립을 유지합니다.", "regime_tag": "NEUTRAL", "evidence_ids": ["snapshot.korea_macro_context", "snapshot.market_summary.note", "snapshot.flow_summary.note", "snapshot.markets.kr.kosdaq_pct", "snapshot.markets.volatility.vix", "snapshot.macro.daily.us10y", "snapshot.macro.monthly.cpi_yoy", "snapshot.macro.structural.hy_oas", "snapshot.cumulative_context.kospi_5d_cum_pct", "snapshot.cumulative_context.kospi_20d_cum_pct"], "confidence": "LOW"}
```
### 수급 담당자
```text
{"agent_name": "FLOW", "core_claims": ["핵심키워드[고금리·연준,강달러·환율,AI속도조절,관세·유가]: 기관 주도 매도 속 전체(외-1713·기-7170·개+8443억)와 달리 KOSPI(외-2408·기-9307)에 매도 집중, KOSDAQ(외+695·기+2137)은 매수 전환. 원/달러 -0.41%로 환율발 이탈보다 고금리·AI 부담 리밸런싱 성격.", "KOSPI 개인 +11490억(KOSDAQ -3047억) 저가매수 방어 중이나 5일 -3.59%·20일 -2.73%(KOSDAQ 5일 +10.14%) 누적 약세 속 펀더멘털 기반 지속성은 제한적. 미 금리(10Y 5.18%,기준 3.88%) 부담·신용(HY 3.56,IG 0.96) 안정 병존, 환율(1333.88 vs 1329.69) 괴리 유의.", "미국 VIX 18.40(5일 평균 16.85)·원/달러 5일 +0.05%는 완만하나 국내 변동성 직접 판단 제한적 (VKOSPI 미제공). 중기 한국 지표는 11월 전월비 생산+0.58%·전년비 수출금액+105.6% 개선과 11월 선행-0.4p·소매-1.79%·12월 전월차 심리 둔화가 혼조."], "korean_comment": "고금리·AI 부담 속 KOSPI 기관·외인 매도를 개인이 흡수하고 KOSDAQ으로 외인·기관이 순환하는 혼조·중립 수급 국면.", "regime_tag": "NEUTRAL", "evidence_ids": ["snapshot.flow_summary.note", "snapshot.korean_market_flow", "snapshot.markets.kr.kospi_pct", "snapshot.markets.kr.kosdaq_pct", "snapshot.markets.fx.usdkrw", "snapshot.macro.daily.us10y", "snapshot.macro.structural.hy_oas", "snapshot.cumulative_context.kospi_5d_cum_pct", "snapshot.news_headlines", "snapshot.korea_macro_context"], "confidence": "MED"}
```
### 섹터 담당자
```text
{"agent_name": "SECTOR", "core_claims": ["세부 섹터 등락(n/a) 미제공 속 헤드라인 핵심 신호는 금리·유가(WTI 81.27)·AI 속도 조절론·트럼프 관세·구리 급등이며, 나스닥(-1.17%) 약세와 에너지/원자재·정책/테마 경계가 혼재한다.", "일별·누적 수급은 코스피(-1.16%, 5일 -3.59%, 20일 -2.73%)의 외인(-2408억)·기관(-9307억) 순매도와 코스닥(+2.27%, 5일 +10.14%)의 외인(+695억)·기관(+2137억) 순매수가 극명히 엇갈린다.", "중기 배경인 한국 지표는 2026년 11월 전산업생산(전월비 +0.58%)·수출금액지수(전년동월비 +105.62%) 개선과 제조업 가동률(-1.52%)·설비투자(-1.25%)·소매판매(-1.79%) 전월비 둔화 및 12월 심리(전월차 하락) 부진이 상충한다."], "korean_comment": "금리·유가·관세·AI 부담으로 코스피는 약세이나 코스닥 외인·기관 유입과 혼조 한국 거시로 중립적 차별화 국면.", "regime_tag": "NEUTRAL", "evidence_ids": ["snapshot.news_headlines", "snapshot.sector_moves", "snapshot.markets.kr.kospi_pct", "snapshot.markets.kr.kosdaq_pct", "snapshot.markets.us.nasdaq_pct", "snapshot.korean_market_flow", "snapshot.macro.daily.oil_wti", "snapshot.cumulative_context.kospi_5d_cum_pct", "snapshot.cumulative_context.kospi_20d_cum_pct", "snapshot.korea_macro_context"], "confidence": "MED"}
```
### 리스크 담당자
```text
{"agent_name": "RISK", "core_claims": ["코스피 5일(-3.59%)·20일(-2.73%) 약세와 외인(-2408억)·기관(-9307억) 매도에도 VIX 18.40(VIX3M 19.97)·HY OAS 3.56%·환율 1333.88원(-0.41%)과 코스닥(+2.27%) 강세로 구체적 위험회피 징후는 부족합니다.", "다만 미국 10년물 금리 5.18%, CPI 전년비 3.73%, 비농업고용 -6.0, 미 증시 약세(S&P500 -0.95%) 및 관세·유가(81.27달러) 부담이 남아 있어 위험선호 전환 대신 중립 기조가 타당합니다.", "중기 국내 배경은 2026년 11월 동행지수(+0.3p)·생산(+0.58%) 개선과 선행(-0.4p)·소매판매(-1.79%)·12월 심리 하락(이상 전월비)이 상충하며, 11월 생산자물가(전년동월비 +6.56%)는 맥락 확인이 필요합니다."], "korean_comment": "코스피 수급 약세와 미국 고금리 부담이 있으나 변동성·신용스프레드·환율이 안정적이어서 중립 기조를 유지합니다.", "regime_tag": "NEUTRAL", "evidence_ids": ["snapshot.cumulative_context.kospi_5d_cum_pct", "snapshot.cumulative_context.kospi_20d_cum_pct", "snapshot.markets.volatility.vix", "snapshot.macro.daily.vix3m", "snapshot.macro.structural.hy_oas", "snapshot.markets.fx.usdkrw", "snapshot.macro.daily.us10y", "snapshot.korean_market_flow", "snapshot.markets.us.sp500_pct", "snapshot.korea_macro_context"], "confidence": "MED"}
```
### 이익모멘텀 담당자
```text
{"agent_name": "EARNINGS-REVISION", "core_claims": ["실적신호 점수(0.0)가 중립이고 코스피 5일(-3.59%)·20일(-2.73%) 약세와 코스닥 5일(+10.14%)·당일(+2.27%) 강세가 엇갈려, AI 속도조절·관세 헤드라인을 추세적 이익 하향으로 단정하기 어렵습니다.", "미국 10년물 금리(5.18%)·WTI(81.27달러)와 코스피 외인·기관 일별 순매도는 마진·밸류에이션 부담을 시사하나, 직접적 기업 가이던스 하향 근거는 아직 부족합니다.", "중기 한국 월별 지표는 2026년 11월 수출금액지수(전년동월비 +105.6%)·전산업생산(전월비 +0.58%) 개선과 설비투자(전월비 -1.25%)·12월 경제심리(전월차 -2.2p) 둔화가 상충하며, 11월 PPI(전년동월비 +6.56%)도 비용·수요 해석이 엇갈립니다."], "korean_comment": "이익 추정치 추세 전환 근거가 부족하고 거시·수급·한국 월별 지표가 혼조여서 실적 모멘텀은 중립 관망이 적절합니다.", "regime_tag": "NEUTRAL", "evidence_ids": ["snapshot.phase_two_signals.earnings_signal_score", "snapshot.cumulative_context.kospi_5d_cum_pct", "snapshot.cumulative_context.kospi_20d_cum_pct", "snapshot.markets.kr.kosdaq_pct", "snapshot.news_headlines", "snapshot.macro.daily.us10y", "snapshot.macro.daily.oil_wti", "snapshot.korean_market_flow", "snapshot.korea_macro_context"], "confidence": "LOW"}
```
### 브레드스 담당자
```text
{"agent_name": "BREADTH/TECHNICAL", "core_claims": ["코스피는 일간 -1.16%·5일 -3.59%·20일 -2.73% 약세이고 나스닥(-1.17%)도 조정받았으나 코스닥(+2.27%, 5일 +10.14%)이 강세를 보여 지수 확산이 엇갈립니다.", "수급도 코스피(외국인 -2408억·기관 -9307억) 매도와 코스닥(외국인 +695억·기관 +2137억) 매수로 엇갈리며 폭 점수(1.569)가 양수여서 순환매 차별화 장세에 가깝습니다.", "VIX(18.40)가 VIX3M(19.97) 아래 콘탱고이고 20일 반전 신호도 없어 패닉은 제한적이며, 2026년 11월 한국 선행·동행지수(전월비 -0.4p/+0.3p) 등 중기 배경도 혼조입니다."], "korean_comment": "코스피·미 기술주 조정 속 코스닥 순환매와 정상 VIX 기간구조가 공존해 전면 위험회피보다 차별화 중립 국면입니다.", "regime_tag": "NEUTRAL", "evidence_ids": ["snapshot.markets.kr.kospi_pct", "snapshot.markets.kr.kosdaq_pct", "snapshot.markets.us.nasdaq_pct", "snapshot.korean_market_flow", "snapshot.markets.volatility.vix", "snapshot.macro.daily.vix3m", "snapshot.phase_two_signals.breadth_signal_score", "snapshot.cumulative_context.kospi_5d_cum_pct", "snapshot.cumulative_context.note", "snapshot.korea_macro_context"], "confidence": "MED"}
```
### 유동성 담당자
```text
{"agent_name": "LIQUIDITY/POLICY", "core_claims": ["미 국채 10년물 5.18%와 실질금리 3.02%, 달러인덱스 107.25로 긴축적 유동성 환경이 지속되며 미 CPI(3.73%)·PCE(3.75%)가 정책 완화 여력을 제약함.", "VIX가 5일 평균(16.85)을 웃도는 18.40으로 상승했고 코스피도 5일 -3.59%·20일 -2.73% 누적 약세를 이어가 보수적 위험회피 대응이 필요함.", "HY OAS(3.56%)·VIX3M(19.97)과 원/달러 5일(+0.05%)은 급격한 경색 부재를 시사하나, 중기 배경인 한국 2026년 12월 심리(전월비 하락)와 11월 생산·소비(전월비) 혼조가 공존함."], "korean_comment": "5%대 미 국채금리·강달러와 변동성 상승이 누적 약세와 맞물려 보수적 위험회피 기조 유지가 타당함.", "regime_tag": "RISK_OFF", "evidence_ids": ["snapshot.macro.daily.us10y", "snapshot.macro.structural.real_rate", "snapshot.macro.daily.dxy", "snapshot.macro.monthly.cpi_yoy", "snapshot.macro.daily.vix", "snapshot.cumulative_context.vix_5d_avg", "snapshot.macro.structural.hy_oas", "snapshot.cumulative_context.usdkrw_5d_change_pct", "snapshot.cumulative_context.kospi_5d_cum_pct", "snapshot.korea_macro_context"], "confidence": "MED"}
```