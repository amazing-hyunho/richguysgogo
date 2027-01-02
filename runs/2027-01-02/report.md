# 데일리 AI 투자위원회 리포트

- 시장 기준일: **2027-01-02**
- 생성 시각(UTC): `2027-01-02T00:59:16.662381+00:00`

## 1) 한눈에 보기
- **위원회 합의**: 코스피는 기관 주도 매도로 약세를 이어갔고 코스닥은 기관·외국인 매수로 강세를 보여, 보수적 중립을 유지할 차별화 장세다.
- **국면 투표**: NEUTRAL=7, RISK_ON=0, RISK_OFF=0
- **다수 국면**: NEUTRAL

## 2) 운영 가이드
- [OpsGuidanceLevel.OK/유지] 코스피 기관·외국인 수급과 지수 반전 신호를 함께 점검한다.
- [OpsGuidanceLevel.CAUTION/주의] 코스닥 강세의 지속성은 후속 순매수와 업종별 상승 확산을 확인한 뒤 판단한다.
- [OpsGuidanceLevel.AVOID/회피] 반도체 급락·유가 급등 경고를 실제 가격 변동으로 간주한 추격 대응을 피한다.

## 3) 시장/매크로 스냅샷
- **국내 지수**: KOSPI -1.16% / KOSDAQ +2.27%
- **미국 지수**: S&P500 -0.90% / NASDAQ -0.96% / DOW -0.88%
- **환율/변동성**: USD/KRW 1329.78 (-0.26%) / VIX 17.7
- **시장 요약 노트**: KOSPI -1.16%, USD/KRW 1329.78. Headlines loaded. Flows loaded.
- **수급 요약**: 외국인 -1713억 / 기관 -7170억 / 개인 +8443억
- **일간 매크로**: 미10년 5.20% / 미2년 4.31% / 2-10 0.89%p / DXY 107.44
- **월간 매크로**: 실업률 4.00% / CPI YoY 3.73% / Core CPI YoY 2.93% / PMI n/a
- **분기/구조**: GDP QoQ 연율 4.30% / 기준금리 3.88% / 실질금리 3.00%

## 4) 위원회 핵심 포인트
- 12월 30일 코스피는 기관 9,307억원·외국인 2,408억원 순매도에 1.16% 하락했고, 코스닥은 두 주체의 순매수와 함께 2.27% 올랐다.
  ↳ 출처: `flow_data, market_data`
- 코스피는 5일 -2.704%, 20일 -3.559%로 반전 신호가 없다. 미국 10년물 5.20%와 강달러 보도는 부담이지만 원·달러는 5일간 0.55% 하락해 방향 판단의 확신을 낮춘다.
  ↳ 출처: `cumulative_context, macro_daily, news`
- 한국의 2026년 11월 생산·수출금액 개선과 선행지수·소매판매 둔화가 엇갈렸고, 12월에는 소비자심리와 경제심리가 모두 전월보다 낮아졌다.
  ↳ 출처: `korea_macro_context`

## 5) AI 에이전트 의견
### 매크로 담당자
- 한줄 요약: 미 고금리·강달러와 한·미 경기 혼조, 코스피 약세·코스닥 강세 괴리가 공존해 보수적 중립 국면으로 판단하며 추가 확인이 필요합니다.
- 국면 태그: NEUTRAL / 신뢰도: MED
- 핵심 주장: 미국 10년물 금리 5.20%·달러인덱스 107.44와 미국 물가(3.73%)·비농업고용(-6) 혼조 속에 코스피는 5일 -2.70%·20일 -3.56% 약세이나, VIX(17.69)와 하이일드 스프레드(3.56%)는 안정적이어서 방향성 불확실성이 크다.
- 핵심 주장: 한국 월별 지표는 2026년 11월 전산업생산(전월 대비 +0.58%)·동행지수(+0.3p)·수출금액지수(전년 동월 대비 +105.6%) 개선과 11월 선행지수(-0.4p)·소매판매(-1.79%) 및 12월 소비자·경제심리(전월 대비 하락) 둔화가 상충한다.
- 핵심 주장: 일별 시장에서는 코스피(-1.16%) 외국인·기관 순매도가 한국 12월 심리 둔화와 맞물리나, 코스닥 강세(+2.27%, 5일 +12.35%)와 원/달러 안정(1329.78, 5일 -0.55%)은 중기 내수·심리 부진 및 강달러와 괴리를 보여 단정적 추세 판단은 어렵다.

### 수급 담당자
- 한줄 요약: 고금리·반도체/AI 경계 속 KOSPI 기관·외인 매도를 개인이 받아내고 KOSDAQ으로 순환매가 유입되는 중립·차별화 수급 국면입니다.
- 국면 태그: NEUTRAL / 신뢰도: MED
- 핵심 주장: [키워드: 고금리·강달러, 반도체/AI, 유가·관세] 전체(외 -1713·기 -7170·개 +8443억) 대비 KOSPI(외 -2408·기 -9307·개 +11490억) 기관·외인 집중 매도가 주도하며 KOSDAQ(외 +695·기 +2137·개 -3047억)은 외인·기관 순매수 유입.
- 핵심 주장: 강달러(DXY 107.44)에도 원/달러 하락(1329.78·5일 -0.55%, 거시 1333.61원 괴리)·신용안정(HY 3.56·IG 0.96)상 외인 매도는 환율발 이탈보다 고금리(US10Y 5.20%·연준 3.88%)·반도체/AI·지정학 경계 리밸런싱(KOSPI 5일 -2.70%·20일 -3.56%).
- 핵심 주장: KOSPI 개인 흡수는 코스닥(5일 +12.35%) 차익실현과 대비된 저가매수로, 국내 거시 혼조(26.12 심리 전월비 악화 vs 26.11 생산 전월비·수출금액 전년비 개선) 속 단독 지속성은 제한적이며 VIX(17.69·5일 평균 16.87)는 미국 지표라 국내 변동성 직접 판단 제한적 (VKOSPI 미제공).

### 섹터 담당자
- 한줄 요약: 세부 섹터 등락 부재 속 반도체/AI 경계와 원자재·관세 테마, 코스피·코스닥 차별화가 맞물린 중립 순환 국면.
- 국면 태그: NEUTRAL / 신뢰도: MED
- 핵심 주장: 헤드라인은 반도체/AI 경계감, 강달러(DXY 107.44), 에너지/원자재 지정학(WTI 80.87), 구리 관세 정책/테마로 분산되며 세부 섹터 등락률은 미제공(n/a)이다.
- 핵심 주장: 미 증시(NASDAQ -0.96%)·KOSPI(20일 -3.56%, 외인·기관 순매도) 약세와 KOSDAQ(5일 +12.35%, 외인·기관 순매수) 강세가 엇갈려 섹터 순환이 혼조다.
- 핵심 주장: 중기 배경인 한국 거시는 2026년 11월 전산업생산(전월비 +0.58%)·수출금액(전년동월비 +105.62%) 개선과 가동률·투자(전월비) 둔화, 12월 심리(전월비) 하락이 상충한다.

### 리스크 담당자
- 한줄 요약: 미 국채금리 상승과 코스피 수급 약화·지정학 헤드라인은 부담이나 변동성·신용스프레드·환율이 안정적이어서 중립(NEUTRAL) 유지.
- 국면 태그: NEUTRAL / 신뢰도: MED
- 핵심 주장: KOSPI는 일간 -1.16%·20일 누적 -3.56% 하락과 외인·기관 매도(-2408억·-9307억)가 부담이나, VIX 17.69(5일 평균 16.87·VIX3M 19.80), HY OAS 3.56%, 원/달러 1329.78원(5일 -0.55%)은 안정적이라 RISK_OFF 근거가 부족함.
- 핵심 주장: 미국 10년물 금리 5.20%·DXY 107.44 및 미 증시 하락(-0.9%대), 이란 공습 관련 헤드라인(추가 원문 검증 미확보)은 경계 요인이나, 코스닥(+2.27%·외인/기관 순매수) 강세와 상충해 중립 대응이 적절함.
- 핵심 주장: 중기 배경인 한국 월별 지표는 2026.12 심리(전월차 하락)·2026.11 선행지수(전월차 -0.4p)·소매판매(전월비 -1.79%) 부진과 2026.11 동행지수(전월차 +0.3p)·전산업생산(전월비 +0.58%) 개선이 상충하며, 2026.11 생산자물가(전년비 +6.56%)는 맥락 확인 필요.

### 이익모멘텀 담당자
- 한줄 요약: 직접적인 실적 추정치·가이던스 변화 없이 단기 헤드라인과 한국 거시·시장 신호가 혼재해 중립 관망이 적절합니다.
- 국면 태그: NEUTRAL / 신뢰도: LOW
- 핵심 주장: 실적 신호 점수(0.0)와 업종 데이터 부재로 광범위한 실적 추정치·가이던스 변화는 확인되지 않으며, AI 폭락·유가 급등 경고와 단일 구리주 목표가 뉴스는 추세적 이익 변화보다 단기 헤드라인 성격이 큽니다.
- 핵심 주장: 일별·누적 시장에서는 코스피 5일 -2.70%·20일 -3.56% 약세와 외인·기관 매도가 이어진 반면 코스닥은 +2.27%(외인·기관 순매수)로 엇갈렸고, 미국 10년물 5.20%·WTI 80.87달러는 향후 이익 마진·할인율 부담 요인입니다.
- 핵심 주장: 중기 배경인 한국 지표는 2026년 11월 수출금액(전년 동월 대비 +105.6%)·전산업생산(전월 대비 +0.58%)이 양호하나 같은 달 가동률·설비투자·소매판매와 12월 심리지표(전월 대비)가 둔화됐고 11월 생산자물가(전년 동월 대비 +6.56%)도 혼재해 판단을 유보합니다.

### 브레드스 담당자
- 한줄 요약: 대형주·미 증시 약세와 코스닥 강세가 엇갈리는 차별화 장세로, VIX 콘탱고 유지 속 중립적 확산 국면입니다.
- 국면 태그: NEUTRAL / 신뢰도: MED
- 핵심 주장: 코스피(-1.16%, 5일 -2.70%, 20일 -3.56%, 반전 신호 없음)와 미 증시(S&P500 -0.90%, 나스닥 -0.96%) 약세 속에 코스닥(+2.27%, 5일 +12.35%)이 강세를 보이며 지수 간 확산이 차별화됨.
- 핵심 주장: 코스피에서 외국인(-2,408억)·기관(-9,307억) 순매도가 이어진 반면 코스닥은 외국인(+695억)·기관(+2,137억) 순매수가 유입돼 브레드스 점수(1.468)가 플러스를 유지하는 순환매 장세임.
- 핵심 주장: 코스피 20일 변동성(1.95)과 VIX(17.69) 부담에도 VIX3M(19.80) 하회 콘탱고 구조가 유지돼 전면 위험회피보다 중립적 차별화 국면으로 판단됨.

### 유동성 담당자
- 한줄 요약: 미 고금리·강달러·고물가 부담과 안정된 변동성·신용·원화 흐름이 상충해 보수적 중립 기조가 적절하다.
- 국면 태그: NEUTRAL / 신뢰도: MED
- 핵심 주장: 미 10년물 5.20%·실질금리 3.00%와 강달러(DXY 107.44), 미 PCE 전년비 3.75%가 완화 여력을 제약하며 코스피 20일 누적 -3.56% 약세 배경으로 작용한다.
- 핵심 주장: 반면 VIX 17.69(5일 평균 16.87), HY OAS 3.56%, 원/달러 5일 -0.55% 안정세는 급격한 신용·유동성 경색이 아직 나타나지 않았음을 시사한다.
- 핵심 주장: 중기 한국 거시는 2026년 11월 전월비 동행지수·생산 개선과 선행·소비·투자 둔화, 12월 전월비 심리 하락이 혼조이며 11월 전년비 PPI +6.56%는 맥락 확인이 필요하다.

## 6) 에이전트 회의록(1라운드)
- 라운드: 1
- 지표 활용 체크: 7/7명이 수치형 지표 근거를 인용했습니다.
- 진행 메모: 오늘은 7명 중 5명이 숫자 지표를 직접 언급했습니다. 분위기는 급하게 베팅하기보다, 근거를 확인하고 천천히 가자는 쪽으로 모였습니다.
- [매크로 담당자] 저는 매크로 담당자 입장에서 '미 고금리·강달러와 한·미 경기 혼조, 코스피 약세·코스닥 강세 괴리가 공존해 보수적 중립 국면으로 판단하며 추가 확인이 필요합니다.' 의견을 유지합니다. 근거 숫자는 dxy=107.44입니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.korea_macro_context, snapshot.market_summary.note, snapshot.markets.kr.kosdaq_pct, snapshot.flow_summary.note, snapshot.cumulative_context.kospi_5d_cum_pct, snapshot.cumulative_context.kospi_20d_cum_pct, snapshot.macro.daily.us10y, snapshot.macro.daily.dxy
- [수급 담당자] 저는 수급 담당자 입장에서 '고금리·반도체/AI 경계 속 KOSPI 기관·외인 매도를 개인이 받아내고 KOSDAQ으로 순환매가 유입되는 중립·차별화 수급 국면입니다.' 의견을 유지합니다. 근거 숫자는 dxy=107.44, vix=17.7입니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.flow_summary.note, snapshot.korean_market_flow, snapshot.markets.fx.usdkrw, snapshot.macro.daily.us10y, snapshot.macro.daily.dxy, snapshot.macro.structural.hy_oas, snapshot.markets.volatility.vix, snapshot.cumulative_context.kospi_5d_cum_pct
- [섹터 담당자] 저는 섹터 담당자 입장에서 '세부 섹터 등락 부재 속 반도체/AI 경계와 원자재·관세 테마, 코스피·코스닥 차별화가 맞물린 중립 순환 국면.' 의견을 유지합니다. 근거 숫자는 dxy=107.44입니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.news_headlines, snapshot.sector_moves, snapshot.markets.kr.kospi_pct, snapshot.markets.kr.kosdaq_pct, snapshot.markets.us.nasdaq_pct, snapshot.korean_market_flow, snapshot.cumulative_context.kospi_20d_cum_pct, snapshot.macro.daily.dxy
- [리스크 담당자] 저는 리스크 담당자 입장에서 '미 국채금리 상승과 코스피 수급 약화·지정학 헤드라인은 부담이나 변동성·신용스프레드·환율이 안정적이어서 중립(NEUTRAL) 유지.' 의견을 유지합니다. 근거 숫자는 vix=17.7입니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.cumulative_context.kospi_20d_cum_pct, snapshot.markets.volatility.vix, snapshot.cumulative_context.vix_5d_avg, snapshot.macro.daily.vix3m, snapshot.macro.structural.hy_oas, snapshot.cumulative_context.usdkrw_5d_change_pct, snapshot.macro.daily.us10y, snapshot.korean_market_flow
- [이익모멘텀 담당자] 저는 이익모멘텀 담당자 입장에서 '직접적인 실적 추정치·가이던스 변화 없이 단기 헤드라인과 한국 거시·시장 신호가 혼재해 중립 관망이 적절합니다.' 의견을 유지합니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.phase_two_signals.earnings_signal_score, snapshot.news_headlines, snapshot.sector_moves, snapshot.cumulative_context.kospi_5d_cum_pct, snapshot.cumulative_context.kospi_20d_cum_pct, snapshot.markets.kr.kosdaq_pct, snapshot.flow_summary.note, snapshot.macro.daily.us10y
- [브레드스 담당자] 저는 브레드스 담당자 입장에서 '대형주·미 증시 약세와 코스닥 강세가 엇갈리는 차별화 장세로, VIX 콘탱고 유지 속 중립적 확산 국면입니다.' 의견을 유지합니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.markets.kr.kospi_pct, snapshot.markets.kr.kosdaq_pct, snapshot.markets.us.sp500_pct, snapshot.markets.us.nasdaq_pct, snapshot.cumulative_context.kospi_5d_cum_pct, snapshot.cumulative_context.note, snapshot.macro.daily.vix, snapshot.macro.daily.vix3m
- [유동성 담당자] 저는 유동성 담당자 입장에서 '미 고금리·강달러·고물가 부담과 안정된 변동성·신용·원화 흐름이 상충해 보수적 중립 기조가 적절하다.' 의견을 유지합니다. 근거 숫자는 real_rate=3.00%, dxy=107.44입니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.macro.daily.us10y, snapshot.macro.structural.real_rate, snapshot.macro.daily.dxy, snapshot.macro.monthly.pce_yoy, snapshot.macro.daily.vix, snapshot.macro.structural.hy_oas, snapshot.cumulative_context.vix_5d_avg, snapshot.cumulative_context.usdkrw_5d_change_pct
- 라운드 결론: 의장 정리: 오늘 다수 의견은 중립입니다. 근거는 KOSPI -1.16%, USD/KRW 1329.78(-0.26%), VIX 17.7, 외국인 -1713억이고, 뉴스는 금리·변동성·지정학 이슈 중심의 경계 톤입니다. 따라서 중립 비중을 유지하면서 확인된 시그널에서만 선별 대응합니다.

## 7) 이견 사항
- 코스피 약세가 시장 전반의 위험회피로 번질 가능성: 다수=위원 전원이 중립에 동의했다. 수급·매크로 담당자는 코스피 누적 약세와 코스닥 매수 유입이 공존하는 시장별 차별화에 무게를 뒀다., 소수=리스크 담당자는 원·달러 하락과 하이일드 가산금리 3.56%를 근거로 전면적 위험회피로 판단하기에는 근거가 부족하다고 봤다., 에이전트=[리스크 담당자]
  - 의미: 원화 흐름은 부담을 덜지만 미국 변동성지수는 5일 평균을 웃돈다. 중립을 유지하되 두 시장의 수급 격차가 줄어드는지 확인할 필요가 있다.

## 8) AI 원문 응답 (디버깅/검토용)
### 매크로 담당자
```text
{"agent_name": "MACRO", "core_claims": ["미국 10년물 금리 5.20%·달러인덱스 107.44와 미국 물가(3.73%)·비농업고용(-6) 혼조 속에 코스피는 5일 -2.70%·20일 -3.56% 약세이나, VIX(17.69)와 하이일드 스프레드(3.56%)는 안정적이어서 방향성 불확실성이 크다.", "한국 월별 지표는 2026년 11월 전산업생산(전월 대비 +0.58%)·동행지수(+0.3p)·수출금액지수(전년 동월 대비 +105.6%) 개선과 11월 선행지수(-0.4p)·소매판매(-1.79%) 및 12월 소비자·경제심리(전월 대비 하락) 둔화가 상충한다.", "일별 시장에서는 코스피(-1.16%) 외국인·기관 순매도가 한국 12월 심리 둔화와 맞물리나, 코스닥 강세(+2.27%, 5일 +12.35%)와 원/달러 안정(1329.78, 5일 -0.55%)은 중기 내수·심리 부진 및 강달러와 괴리를 보여 단정적 추세 판단은 어렵다."], "korean_comment": "미 고금리·강달러와 한·미 경기 혼조, 코스피 약세·코스닥 강세 괴리가 공존해 보수적 중립 국면으로 판단하며 추가 확인이 필요합니다.", "regime_tag": "NEUTRAL", "evidence_ids": ["snapshot.korea_macro_context", "snapshot.market_summary.note", "snapshot.markets.kr.kosdaq_pct", "snapshot.flow_summary.note", "snapshot.cumulative_context.kospi_5d_cum_pct", "snapshot.cumulative_context.kospi_20d_cum_pct", "snapshot.macro.daily.us10y", "snapshot.macro.daily.dxy", "snapshot.macro.daily.vix", "snapshot.macro.structural.hy_oas"], "confidence": "MED"}
```
### 수급 담당자
```text
{"agent_name": "FLOW", "core_claims": ["[키워드: 고금리·강달러, 반도체/AI, 유가·관세] 전체(외 -1713·기 -7170·개 +8443억) 대비 KOSPI(외 -2408·기 -9307·개 +11490억) 기관·외인 집중 매도가 주도하며 KOSDAQ(외 +695·기 +2137·개 -3047억)은 외인·기관 순매수 유입.", "강달러(DXY 107.44)에도 원/달러 하락(1329.78·5일 -0.55%, 거시 1333.61원 괴리)·신용안정(HY 3.56·IG 0.96)상 외인 매도는 환율발 이탈보다 고금리(US10Y 5.20%·연준 3.88%)·반도체/AI·지정학 경계 리밸런싱(KOSPI 5일 -2.70%·20일 -3.56%).", "KOSPI 개인 흡수는 코스닥(5일 +12.35%) 차익실현과 대비된 저가매수로, 국내 거시 혼조(26.12 심리 전월비 악화 vs 26.11 생산 전월비·수출금액 전년비 개선) 속 단독 지속성은 제한적이며 VIX(17.69·5일 평균 16.87)는 미국 지표라 국내 변동성 직접 판단 제한적 (VKOSPI 미제공)."], "korean_comment": "고금리·반도체/AI 경계 속 KOSPI 기관·외인 매도를 개인이 받아내고 KOSDAQ으로 순환매가 유입되는 중립·차별화 수급 국면입니다.", "regime_tag": "NEUTRAL", "evidence_ids": ["snapshot.flow_summary.note", "snapshot.korean_market_flow", "snapshot.markets.fx.usdkrw", "snapshot.macro.daily.us10y", "snapshot.macro.daily.dxy", "snapshot.macro.structural.hy_oas", "snapshot.markets.volatility.vix", "snapshot.cumulative_context.kospi_5d_cum_pct", "snapshot.news_headlines", "snapshot.korea_macro_context"], "confidence": "MED"}
```
### 섹터 담당자
```text
{"agent_name": "SECTOR", "core_claims": ["헤드라인은 반도체/AI 경계감, 강달러(DXY 107.44), 에너지/원자재 지정학(WTI 80.87), 구리 관세 정책/테마로 분산되며 세부 섹터 등락률은 미제공(n/a)이다.", "미 증시(NASDAQ -0.96%)·KOSPI(20일 -3.56%, 외인·기관 순매도) 약세와 KOSDAQ(5일 +12.35%, 외인·기관 순매수) 강세가 엇갈려 섹터 순환이 혼조다.", "중기 배경인 한국 거시는 2026년 11월 전산업생산(전월비 +0.58%)·수출금액(전년동월비 +105.62%) 개선과 가동률·투자(전월비) 둔화, 12월 심리(전월비) 하락이 상충한다."], "korean_comment": "세부 섹터 등락 부재 속 반도체/AI 경계와 원자재·관세 테마, 코스피·코스닥 차별화가 맞물린 중립 순환 국면.", "regime_tag": "NEUTRAL", "evidence_ids": ["snapshot.news_headlines", "snapshot.sector_moves", "snapshot.markets.kr.kospi_pct", "snapshot.markets.kr.kosdaq_pct", "snapshot.markets.us.nasdaq_pct", "snapshot.korean_market_flow", "snapshot.cumulative_context.kospi_20d_cum_pct", "snapshot.macro.daily.dxy", "snapshot.macro.daily.oil_wti", "snapshot.korea_macro_context"], "confidence": "MED"}
```
### 리스크 담당자
```text
{"agent_name": "RISK", "core_claims": ["KOSPI는 일간 -1.16%·20일 누적 -3.56% 하락과 외인·기관 매도(-2408억·-9307억)가 부담이나, VIX 17.69(5일 평균 16.87·VIX3M 19.80), HY OAS 3.56%, 원/달러 1329.78원(5일 -0.55%)은 안정적이라 RISK_OFF 근거가 부족함.", "미국 10년물 금리 5.20%·DXY 107.44 및 미 증시 하락(-0.9%대), 이란 공습 관련 헤드라인(추가 원문 검증 미확보)은 경계 요인이나, 코스닥(+2.27%·외인/기관 순매수) 강세와 상충해 중립 대응이 적절함.", "중기 배경인 한국 월별 지표는 2026.12 심리(전월차 하락)·2026.11 선행지수(전월차 -0.4p)·소매판매(전월비 -1.79%) 부진과 2026.11 동행지수(전월차 +0.3p)·전산업생산(전월비 +0.58%) 개선이 상충하며, 2026.11 생산자물가(전년비 +6.56%)는 맥락 확인 필요."], "korean_comment": "미 국채금리 상승과 코스피 수급 약화·지정학 헤드라인은 부담이나 변동성·신용스프레드·환율이 안정적이어서 중립(NEUTRAL) 유지.", "regime_tag": "NEUTRAL", "evidence_ids": ["snapshot.cumulative_context.kospi_20d_cum_pct", "snapshot.markets.volatility.vix", "snapshot.cumulative_context.vix_5d_avg", "snapshot.macro.daily.vix3m", "snapshot.macro.structural.hy_oas", "snapshot.cumulative_context.usdkrw_5d_change_pct", "snapshot.macro.daily.us10y", "snapshot.korean_market_flow", "snapshot.news_headlines", "snapshot.korea_macro_context"], "confidence": "MED"}
```
### 이익모멘텀 담당자
```text
{"agent_name": "EARNINGS-REVISION", "core_claims": ["실적 신호 점수(0.0)와 업종 데이터 부재로 광범위한 실적 추정치·가이던스 변화는 확인되지 않으며, AI 폭락·유가 급등 경고와 단일 구리주 목표가 뉴스는 추세적 이익 변화보다 단기 헤드라인 성격이 큽니다.", "일별·누적 시장에서는 코스피 5일 -2.70%·20일 -3.56% 약세와 외인·기관 매도가 이어진 반면 코스닥은 +2.27%(외인·기관 순매수)로 엇갈렸고, 미국 10년물 5.20%·WTI 80.87달러는 향후 이익 마진·할인율 부담 요인입니다.", "중기 배경인 한국 지표는 2026년 11월 수출금액(전년 동월 대비 +105.6%)·전산업생산(전월 대비 +0.58%)이 양호하나 같은 달 가동률·설비투자·소매판매와 12월 심리지표(전월 대비)가 둔화됐고 11월 생산자물가(전년 동월 대비 +6.56%)도 혼재해 판단을 유보합니다."], "korean_comment": "직접적인 실적 추정치·가이던스 변화 없이 단기 헤드라인과 한국 거시·시장 신호가 혼재해 중립 관망이 적절합니다.", "regime_tag": "NEUTRAL", "evidence_ids": ["snapshot.phase_two_signals.earnings_signal_score", "snapshot.news_headlines", "snapshot.sector_moves", "snapshot.cumulative_context.kospi_5d_cum_pct", "snapshot.cumulative_context.kospi_20d_cum_pct", "snapshot.markets.kr.kosdaq_pct", "snapshot.flow_summary.note", "snapshot.macro.daily.us10y", "snapshot.macro.daily.oil_wti", "snapshot.korea_macro_context"], "confidence": "LOW"}
```
### 브레드스 담당자
```text
{"agent_name": "BREADTH/TECHNICAL", "core_claims": ["코스피(-1.16%, 5일 -2.70%, 20일 -3.56%, 반전 신호 없음)와 미 증시(S&P500 -0.90%, 나스닥 -0.96%) 약세 속에 코스닥(+2.27%, 5일 +12.35%)이 강세를 보이며 지수 간 확산이 차별화됨.", "코스피에서 외국인(-2,408억)·기관(-9,307억) 순매도가 이어진 반면 코스닥은 외국인(+695억)·기관(+2,137억) 순매수가 유입돼 브레드스 점수(1.468)가 플러스를 유지하는 순환매 장세임.", "코스피 20일 변동성(1.95)과 VIX(17.69) 부담에도 VIX3M(19.80) 하회 콘탱고 구조가 유지돼 전면 위험회피보다 중립적 차별화 국면으로 판단됨."], "korean_comment": "대형주·미 증시 약세와 코스닥 강세가 엇갈리는 차별화 장세로, VIX 콘탱고 유지 속 중립적 확산 국면입니다.", "regime_tag": "NEUTRAL", "evidence_ids": ["snapshot.markets.kr.kospi_pct", "snapshot.markets.kr.kosdaq_pct", "snapshot.markets.us.sp500_pct", "snapshot.markets.us.nasdaq_pct", "snapshot.cumulative_context.kospi_5d_cum_pct", "snapshot.cumulative_context.note", "snapshot.macro.daily.vix", "snapshot.macro.daily.vix3m", "snapshot.korean_market_flow", "snapshot.phase_two_signals.breadth_signal_score"], "confidence": "MED"}
```
### 유동성 담당자
```text
{"agent_name": "LIQUIDITY/POLICY", "core_claims": ["미 10년물 5.20%·실질금리 3.00%와 강달러(DXY 107.44), 미 PCE 전년비 3.75%가 완화 여력을 제약하며 코스피 20일 누적 -3.56% 약세 배경으로 작용한다.", "반면 VIX 17.69(5일 평균 16.87), HY OAS 3.56%, 원/달러 5일 -0.55% 안정세는 급격한 신용·유동성 경색이 아직 나타나지 않았음을 시사한다.", "중기 한국 거시는 2026년 11월 전월비 동행지수·생산 개선과 선행·소비·투자 둔화, 12월 전월비 심리 하락이 혼조이며 11월 전년비 PPI +6.56%는 맥락 확인이 필요하다."], "korean_comment": "미 고금리·강달러·고물가 부담과 안정된 변동성·신용·원화 흐름이 상충해 보수적 중립 기조가 적절하다.", "regime_tag": "NEUTRAL", "evidence_ids": ["snapshot.macro.daily.us10y", "snapshot.macro.structural.real_rate", "snapshot.macro.daily.dxy", "snapshot.macro.monthly.pce_yoy", "snapshot.macro.daily.vix", "snapshot.macro.structural.hy_oas", "snapshot.cumulative_context.vix_5d_avg", "snapshot.cumulative_context.usdkrw_5d_change_pct", "snapshot.cumulative_context.kospi_20d_cum_pct", "snapshot.korea_macro_context"], "confidence": "MED"}
```