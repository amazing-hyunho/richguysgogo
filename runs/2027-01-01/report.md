# 데일리 AI 투자위원회 리포트

- 시장 기준일: **2027-01-01**
- 생성 시각(UTC): `2027-01-01T00:58:44.471657+00:00`

## 1) 한눈에 보기
- **위원회 합의**: 12월 30일 국내 증시는 미국 고금리 부담 속에 외국인과 기관의 코스피 순매도와 코스닥 순매수가 맞물린 경계적 중립 장세였다.
- **국면 투표**: NEUTRAL=6, RISK_ON=0, RISK_OFF=1
- **다수 국면**: NEUTRAL

## 2) 운영 가이드
- [OpsGuidanceLevel.OK/유지] 시장별 외국인·기관 순매수의 연속성과 코스피 반전 신호를 확인한다.
- [OpsGuidanceLevel.CAUTION/주의] 미 장기금리와 원·달러 환율이 함께 오를 때 코스닥 매수세가 유지되는지 점검한다.
- [OpsGuidanceLevel.AVOID/회피] 코스닥 하루 상승이나 개별 인공지능 반도체 호실적을 근거로 추세 전환을 단정하는 대응은 피한다.

## 3) 시장/매크로 스냅샷
- **국내 지수**: KOSPI -1.16% / KOSDAQ +2.27%
- **미국 지수**: S&P500 -0.90% / NASDAQ -0.96% / DOW -0.88%
- **환율/변동성**: USD/KRW 1329.67 (+0.00%) / VIX 17.7
- **시장 요약 노트**: KOSPI -1.16%, USD/KRW 1329.67. Headlines loaded. Flows loaded.
- **수급 요약**: 외국인 -1713억 / 기관 -7170억 / 개인 +8443억
- **일간 매크로**: 미10년 5.20% / 미2년 4.31% / 2-10 0.89%p / DXY 107.45
- **월간 매크로**: 실업률 4.00% / CPI YoY 3.73% / Core CPI YoY 2.93% / PMI n/a
- **분기/구조**: GDP QoQ 연율 4.30% / 기준금리 3.88% / 실질금리 3.00%

## 4) 위원회 핵심 포인트
- 코스피는 1.16% 하락했고 기관 순매도 9,307억원이 하방 압력을 주도했다. 코스닥은 외국인과 기관의 동반 순매수 속에 2.27% 상승했다.
  ↳ 출처: `market_data, flow_data`
- 미 10년물 금리 5.20%와 코스피 5일 누적 3.59% 하락은 경계 요인이다. 원·달러 환율의 5일간 0.269% 하락과 코스닥 자금 유입은 전면적 위험회피 판단의 신뢰도를 낮춘다.
  ↳ 출처: `macro_daily, cumulative_context, flow_data, news`
- 한국은 2026년 11월 동행지수와 전산업생산이 전월보다 개선됐지만 선행지수와 소매판매가 하락했고, 12월에는 소비자·경제심리가 모두 전월보다 약해졌다.
  ↳ 출처: `korea_macro_context`

## 5) AI 에이전트 의견
### 매크로 담당자
- 한줄 요약: 미 고금리·코스피 누적 약세와 안정적 VIX·신용스프레드, 혼조된 한국 월별 지표가 상충해 불확실성이 큰 중립 국면입니다.
- 국면 태그: NEUTRAL / 신뢰도: MED
- 핵심 주장: 미 10년물 금리 5.20%·달러지수 107.45와 미 CPI 3.73%·NFP -6.0이 부담이나, VIX 17.69(5일 평균 16.70)와 HY OAS 3.56은 안정적이어서 전면적 위험회피로 단정하기 어렵습니다.
- 핵심 주장: 코스피는 일간 -1.16%, 5일 누적 -3.59%, 20일 -2.73%로 약세이나, 코스닥(+2.27%, 5일 +10.14%) 강세와 원/달러 1329.67원(5일 -0.27%) 안정이 상충해 중립적 경계가 적절합니다.
- 핵심 주장: 한국 월별 지표는 2026년 11월 동행지수(전월 대비 +0.3p)·전산업생산(+0.58%) 개선과 11월 선행지수(-0.4p)·소매판매(-1.79%) 및 12월 소비자·경제심리(전월 대비 -1.1p, -2.2p) 둔화가 혼조이며, 일별 코스닥 강세·환율 안정과도 상충합니다.

### 수급 담당자
- 한줄 요약: 고금리·강달러 부담 속 외인·기관의 KOSPI 매도와 개인 단독 방어, KOSDAQ 순환매가 엇갈린 경계적 혼조 수급 국면입니다.
- 국면 태그: NEUTRAL / 신뢰도: MED
- 핵심 주장: 키워드[고금리·강달러·관세/지정학·반도체/AI]: 전체 외인 -1713·기관 -7170억 매도가 KOSPI(외 -2408·기관 -9307억)에 집중, KOSDAQ(외 +695·기관 +2137억)은 유입돼 환율발 이탈(5일 -0.27%)보다 미10년 5.20%·기준금리 3.88%·DXY 107.45 부담의 대형주 리밸런싱 성격.
- 핵심 주장: 개인은 전체 +8443억(KOSPI +11490·KOSDAQ -3047억)으로 KOSPI 5일 -3.59%·20일 -2.73%(KOSDAQ 5일 +10.14%) 약세를 방어하나 중기 국내지표(26.11 동행 +0.3p·선행 -0.4p 전월비, 수출금액 +105.6% YoY, 26.12 심리 전월비 하락) 혼조 속 단독 흡수 지속성 제한적.
- 핵심 주장: HY OAS 3.56·IG OAS 0.96으로 신용경색은 제한적이며, 미국 지표인 VIX(17.69, 5일 평균 16.70)만으로 국내 변동성 직접 판단 제한적 (VKOSPI 미제공); 스냅샷 내 USD/KRW(1329.67 vs 1333.61) 및 미2년물(4.31% vs 4.83%) 수치 불일치 유의.

### 섹터 담당자
- 한줄 요약: 미 고금리·반도체·AI 경계 속 코스피 누적 약세와 코스닥 수급 강세가 엇갈리는 중립·차별화 장세입니다.
- 국면 태그: NEUTRAL / 신뢰도: MED
- 핵심 주장: 핵심 키워드는 금리·연준, 정책·테마(관세·이란), 반도체·AI이며, 미 10년물 5.20% 급등과 강달러 속 AI 반도체(브로드컴) 사흘째 하락과 미 증시 약세가 위험선호를 제약합니다.
- 핵심 주장: 세부 섹터 등락이 부재(n/a)한 가운데, 코스피는 5일 누적 -3.59%·20일 -2.73%와 외인·기관 매도로 부진한 반면 코스닥은 5일 +10.14%(당일 +2.27%) 및 외인·기관 순매수로 차별화됩니다.
- 핵심 주장: 중기 한국 거시(2026년 11월)는 수출금액(전년동월비 +105.6%)·전산업생산(전월비 +0.6%) 개선과 소매판매·설비투자·가동률(전월비 하락) 및 12월 심리(전월차 하락) 부진이 혼조이며, 11월 생산자물가(전년동월비 +6.6%)는 맥락 확인이 필요합니다.

### 리스크 담당자
- 한줄 요약: 고금리와 코스피 누적 약세·수급 이탈 부담이 있으나 VIX·신용스프레드·환율이 안정적이어서 중립 리스크 국면으로 판단합니다.
- 국면 태그: NEUTRAL / 신뢰도: MED
- 핵심 주장: 미 10년물 금리 5.20% 급등과 코스피 5일 누적 -3.59%·20일 -2.73% 약세, 코스피 외인·기관 동반 매도가 단기 하방 압력으로 작용합니다.
- 핵심 주장: 다만 VIX 17.69(5일 평균 16.70)·VIX3M 19.80 정상 콘탱고, HY OAS 3.56%, 원/달러 5일 -0.27% 안정과 코스닥 수급 유입으로 위험회피 신호는 제한적입니다.
- 핵심 주장: 중기 배경인 한국 월별 지표는 2026년 11월 전산업생산(전월비 +0.58%)·동행지수(전월차 +0.3p) 개선과 11월 선행지수(전월차 -0.4p)·12월 경제심리(전월차 -2.2p) 둔화가 상충합니다.

### 이익모멘텀 담당자
- 한줄 요약: AI 호실적에도 미 고금리와 한국 중기 경기지표 혼조가 맞물려 이익 추정치 추세 전환을 단정하기 어려운 중립 국면입니다.
- 국면 태그: NEUTRAL / 신뢰도: MED
- 핵심 주장: 이익 신호 점수(0.0)가 중립이고 브로드컴 AI 호실적도 사흘 연속 하락으로 이어져 단기 호재의 추세 확산이 제한적이며, 코스피 5일(-3.59%)·20일(-2.73%) 약세와 코스닥(+2.27%, 5일 +10.14%) 강세가 엇갈립니다.
- 핵심 주장: 미국 10년물 국채금리(5.20%)·실질금리(3.00%) 급등과 관세 우려, 미 CPI(전년비 3.73%) 및 고용(-6.0) 둔화가 기업 비용·할인율 부담을 키워 광범위한 이익 추정치 상향을 제약합니다.
- 핵심 주장: 중기 한국 지표는 2026년 11월 수출금액(전년동월비 +105.6%)·전산업생산(전월비 +0.6%) 개선과 가동률·설비투자(전월비 -1.5%, -1.3%)·2026년 12월 경제심리(전월비 -2.2p) 둔화가 혼재하며, 2026년 11월 생산자물가(전년동월비 +6.6%)는 비용·수요 맥락 확인이 필요합니다.

### 브레드스 담당자
- 한줄 요약: 코스피·미 증시 약세와 코스닥 강세가 엇갈리고 변동성 기간구조도 안정적이어서 중립적 차별화 장세로 판단합니다.
- 국면 태그: NEUTRAL / 신뢰도: MED
- 핵심 주장: 코스피는 5일 -3.59%, 20일 -2.73% 누적 약세와 반전 신호 부재(false)로 하락 압력이 이어지나, 코스닥(+2.27%, 5일 +10.14%)으로 외인·기관 수급이 쏠리며 지수 간 극심한 차별화가 나타남.
- 핵심 주장: 미국 S&P500(-0.90%)·나스닥(-0.96%)·다우(-0.88%)가 동반 조정받으며 글로벌 대형주 확산도가 약화된 가운데, 업종별 등락 정보 부재로 세부 확산 확인에는 제약이 있음.
- 핵심 주장: VIX(17.69)가 5일 평균(16.70)을 소폭 상회했으나 VIX3M(19.80) 대비 콘탱고가 유지되고 확산 점수(1.468)도 양호해 전면 위험회피보다는 중립적 순환장 성격이 강함.

### 유동성 담당자
- 한줄 요약: 미 10년물 5.20%·실질금리 3.00%·강달러가 유동성을 압박해 보수적 위험회피가 타당하나, 신용스프레드 안정으로 신뢰도는 중간 수준임.
- 국면 태그: RISK_OFF / 신뢰도: MED
- 핵심 주장: 미 국채 10년물 5.20%와 실질금리 3.00%, 달러지수 107.45, 미 CPI 전년비 3.73%가 정책 완화 여력을 제약하며 보수적 위험회피 환경을 형성함.
- 핵심 주장: VIX 17.69로 5일 평균(16.70)을 웃돌고 코스피 20일 누적 -2.73%(반전신호 부재) 약세가 이어지나, HY OAS 3.56%와 원달러 5일 -0.27%는 급격한 신용·외환 경색이 아직 없음을 시사함.
- 핵심 주장: 일별 유동성과 구분되는 한국 중기 배경은 2026년 11월 전산업생산(전월비 +0.58%) 개선과 선행지수(전월비 -0.4p)·12월 경제심리(전월비 -2.2p) 둔화가 혼재하며, 11월 생산자물가(전년동월비 +6.56%)는 맥락 확인이 필요함.

## 6) 에이전트 회의록(1라운드)
- 라운드: 1
- 지표 활용 체크: 7/7명이 수치형 지표 근거를 인용했습니다.
- 진행 메모: 오늘은 7명 중 4명이 숫자 지표를 직접 언급했습니다. 분위기는 급하게 베팅하기보다, 근거를 확인하고 천천히 가자는 쪽으로 모였습니다.
- [매크로 담당자] 저는 매크로 담당자 입장에서 '미 고금리·코스피 누적 약세와 안정적 VIX·신용스프레드, 혼조된 한국 월별 지표가 상충해 불확실성이 큰 중립 국면입니다.' 의견을 유지합니다. 근거 숫자는 dxy=107.45입니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.korea_macro_context, snapshot.market_summary.note, snapshot.markets.kr.kosdaq_pct, snapshot.macro.daily.us10y, snapshot.macro.daily.dxy, snapshot.macro.monthly.cpi_yoy, snapshot.macro.monthly.nfp_change, snapshot.macro.structural.hy_oas
- [수급 담당자] 저는 수급 담당자 입장에서 '고금리·강달러 부담 속 외인·기관의 KOSPI 매도와 개인 단독 방어, KOSDAQ 순환매가 엇갈린 경계적 혼조 수급 국면입니다.' 의견을 유지합니다. 근거 숫자는 dxy=107.45입니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.flow_summary.note, snapshot.korean_market_flow, snapshot.news_headlines, snapshot.macro.daily.us10y, snapshot.macro.daily.dxy, snapshot.macro.structural.hy_oas, snapshot.cumulative_context.kospi_5d_cum_pct, snapshot.cumulative_context.usdkrw_5d_change_pct
- [섹터 담당자] 저는 섹터 담당자 입장에서 '미 고금리·반도체·AI 경계 속 코스피 누적 약세와 코스닥 수급 강세가 엇갈리는 중립·차별화 장세입니다.' 의견을 유지합니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.news_headlines, snapshot.sector_moves, snapshot.markets.kr.kospi_pct, snapshot.markets.kr.kosdaq_pct, snapshot.markets.us.nasdaq_pct, snapshot.macro.daily.us10y, snapshot.flow_summary.note, snapshot.cumulative_context.kospi_5d_cum_pct
- [리스크 담당자] 저는 리스크 담당자 입장에서 '고금리와 코스피 누적 약세·수급 이탈 부담이 있으나 VIX·신용스프레드·환율이 안정적이어서 중립 리스크 국면으로 판단합니다.' 의견을 유지합니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.macro.daily.us10y, snapshot.macro.daily.vix, snapshot.macro.daily.vix3m, snapshot.macro.structural.hy_oas, snapshot.cumulative_context.kospi_5d_cum_pct, snapshot.cumulative_context.kospi_20d_cum_pct, snapshot.cumulative_context.vix_5d_avg, snapshot.cumulative_context.usdkrw_5d_change_pct
- [이익모멘텀 담당자] 저는 이익모멘텀 담당자 입장에서 'AI 호실적에도 미 고금리와 한국 중기 경기지표 혼조가 맞물려 이익 추정치 추세 전환을 단정하기 어려운 중립 국면입니다.' 의견을 유지합니다. 근거 숫자는 real_rate=3.00%입니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.phase_two_signals.earnings_signal_score, snapshot.news_headlines, snapshot.cumulative_context.kospi_5d_cum_pct, snapshot.cumulative_context.kospi_20d_cum_pct, snapshot.markets.kr.kosdaq_pct, snapshot.macro.daily.us10y, snapshot.macro.structural.real_rate, snapshot.macro.monthly.cpi_yoy
- [브레드스 담당자] 저는 브레드스 담당자 입장에서 '코스피·미 증시 약세와 코스닥 강세가 엇갈리고 변동성 기간구조도 안정적이어서 중립적 차별화 장세로 판단합니다.' 의견을 유지합니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.markets.kr.kospi_pct, snapshot.markets.kr.kosdaq_pct, snapshot.markets.us.sp500_pct, snapshot.korean_market_flow, snapshot.cumulative_context.kospi_5d_cum_pct, snapshot.cumulative_context.kospi_20d_cum_pct, snapshot.cumulative_context.reversal_signal, snapshot.macro.daily.vix
- [유동성 담당자] 저는 유동성 담당자 입장에서 '미 10년물 5.20%·실질금리 3.00%·강달러가 유동성을 압박해 보수적 위험회피가 타당하나, 신용스프레드 안정으로 신뢰도는 중간 수준임.' 의견을 유지합니다. 근거 숫자는 real_rate=3.00%, dxy=107.45입니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.macro.daily.us10y, snapshot.macro.structural.real_rate, snapshot.macro.daily.dxy, snapshot.macro.monthly.cpi_yoy, snapshot.macro.daily.vix, snapshot.macro.structural.hy_oas, snapshot.cumulative_context.vix_5d_avg, snapshot.cumulative_context.usdkrw_5d_change_pct
- 라운드 결론: 의장 정리: 오늘 다수 의견은 중립입니다. 근거는 KOSPI -1.16%, USD/KRW 1329.67(+0.00%), VIX 17.7, 외국인 -1713억이고, 뉴스는 금리·변동성·지정학 이슈 중심의 경계 톤입니다. 따라서 중립 비중을 유지하면서 확인된 시그널에서만 선별 대응합니다.

## 7) 이견 사항
- 미국 고금리 부담이 국내 증시 전반의 위험회피로 이어졌는가: 다수=7명 중 6명은 중립이다. 수급 담당자는 코스피 매도 집중과 코스닥 유입을, 리스크 담당자는 원·달러 환율과 신용스프레드의 완충을 강조했다., 소수=유동성 담당자는 미 10년물 5.20%, 실질금리 3.00%, 달러지수 107.45를 근거로 보수적 위험회피를 주장했다., 에이전트=[liquidity]
  - 의미: 미 고금리와 코스피 누적 약세가 경계 수준을 높이지만 코스닥 동반 매수와 원·달러 환율의 5일 하락이 상충한다. 중립 판단의 신뢰도를 중간으로 두고 코스닥 매수의 지속성을 확인한다.

## 8) AI 원문 응답 (디버깅/검토용)
### 매크로 담당자
```text
{"agent_name": "MACRO", "core_claims": ["미 10년물 금리 5.20%·달러지수 107.45와 미 CPI 3.73%·NFP -6.0이 부담이나, VIX 17.69(5일 평균 16.70)와 HY OAS 3.56은 안정적이어서 전면적 위험회피로 단정하기 어렵습니다.", "코스피는 일간 -1.16%, 5일 누적 -3.59%, 20일 -2.73%로 약세이나, 코스닥(+2.27%, 5일 +10.14%) 강세와 원/달러 1329.67원(5일 -0.27%) 안정이 상충해 중립적 경계가 적절합니다.", "한국 월별 지표는 2026년 11월 동행지수(전월 대비 +0.3p)·전산업생산(+0.58%) 개선과 11월 선행지수(-0.4p)·소매판매(-1.79%) 및 12월 소비자·경제심리(전월 대비 -1.1p, -2.2p) 둔화가 혼조이며, 일별 코스닥 강세·환율 안정과도 상충합니다."], "korean_comment": "미 고금리·코스피 누적 약세와 안정적 VIX·신용스프레드, 혼조된 한국 월별 지표가 상충해 불확실성이 큰 중립 국면입니다.", "regime_tag": "NEUTRAL", "evidence_ids": ["snapshot.korea_macro_context", "snapshot.market_summary.note", "snapshot.markets.kr.kosdaq_pct", "snapshot.macro.daily.us10y", "snapshot.macro.daily.dxy", "snapshot.macro.monthly.cpi_yoy", "snapshot.macro.monthly.nfp_change", "snapshot.macro.structural.hy_oas", "snapshot.cumulative_context.kospi_5d_cum_pct", "snapshot.cumulative_context.vix_5d_avg"], "confidence": "MED"}
```
### 수급 담당자
```text
{"agent_name": "FLOW", "core_claims": ["키워드[고금리·강달러·관세/지정학·반도체/AI]: 전체 외인 -1713·기관 -7170억 매도가 KOSPI(외 -2408·기관 -9307억)에 집중, KOSDAQ(외 +695·기관 +2137억)은 유입돼 환율발 이탈(5일 -0.27%)보다 미10년 5.20%·기준금리 3.88%·DXY 107.45 부담의 대형주 리밸런싱 성격.", "개인은 전체 +8443억(KOSPI +11490·KOSDAQ -3047억)으로 KOSPI 5일 -3.59%·20일 -2.73%(KOSDAQ 5일 +10.14%) 약세를 방어하나 중기 국내지표(26.11 동행 +0.3p·선행 -0.4p 전월비, 수출금액 +105.6% YoY, 26.12 심리 전월비 하락) 혼조 속 단독 흡수 지속성 제한적.", "HY OAS 3.56·IG OAS 0.96으로 신용경색은 제한적이며, 미국 지표인 VIX(17.69, 5일 평균 16.70)만으로 국내 변동성 직접 판단 제한적 (VKOSPI 미제공); 스냅샷 내 USD/KRW(1329.67 vs 1333.61) 및 미2년물(4.31% vs 4.83%) 수치 불일치 유의."], "korean_comment": "고금리·강달러 부담 속 외인·기관의 KOSPI 매도와 개인 단독 방어, KOSDAQ 순환매가 엇갈린 경계적 혼조 수급 국면입니다.", "regime_tag": "NEUTRAL", "evidence_ids": ["snapshot.flow_summary.note", "snapshot.korean_market_flow", "snapshot.news_headlines", "snapshot.macro.daily.us10y", "snapshot.macro.daily.dxy", "snapshot.macro.structural.hy_oas", "snapshot.cumulative_context.kospi_5d_cum_pct", "snapshot.cumulative_context.usdkrw_5d_change_pct", "snapshot.cumulative_context.vix_5d_avg", "snapshot.korea_macro_context"], "confidence": "MED"}
```
### 섹터 담당자
```text
{"agent_name": "SECTOR", "core_claims": ["핵심 키워드는 금리·연준, 정책·테마(관세·이란), 반도체·AI이며, 미 10년물 5.20% 급등과 강달러 속 AI 반도체(브로드컴) 사흘째 하락과 미 증시 약세가 위험선호를 제약합니다.", "세부 섹터 등락이 부재(n/a)한 가운데, 코스피는 5일 누적 -3.59%·20일 -2.73%와 외인·기관 매도로 부진한 반면 코스닥은 5일 +10.14%(당일 +2.27%) 및 외인·기관 순매수로 차별화됩니다.", "중기 한국 거시(2026년 11월)는 수출금액(전년동월비 +105.6%)·전산업생산(전월비 +0.6%) 개선과 소매판매·설비투자·가동률(전월비 하락) 및 12월 심리(전월차 하락) 부진이 혼조이며, 11월 생산자물가(전년동월비 +6.6%)는 맥락 확인이 필요합니다."], "korean_comment": "미 고금리·반도체·AI 경계 속 코스피 누적 약세와 코스닥 수급 강세가 엇갈리는 중립·차별화 장세입니다.", "regime_tag": "NEUTRAL", "evidence_ids": ["snapshot.news_headlines", "snapshot.sector_moves", "snapshot.markets.kr.kospi_pct", "snapshot.markets.kr.kosdaq_pct", "snapshot.markets.us.nasdaq_pct", "snapshot.macro.daily.us10y", "snapshot.flow_summary.note", "snapshot.cumulative_context.kospi_5d_cum_pct", "snapshot.cumulative_context.kospi_20d_cum_pct", "snapshot.korea_macro_context"], "confidence": "MED"}
```
### 리스크 담당자
```text
{"agent_name": "RISK", "core_claims": ["미 10년물 금리 5.20% 급등과 코스피 5일 누적 -3.59%·20일 -2.73% 약세, 코스피 외인·기관 동반 매도가 단기 하방 압력으로 작용합니다.", "다만 VIX 17.69(5일 평균 16.70)·VIX3M 19.80 정상 콘탱고, HY OAS 3.56%, 원/달러 5일 -0.27% 안정과 코스닥 수급 유입으로 위험회피 신호는 제한적입니다.", "중기 배경인 한국 월별 지표는 2026년 11월 전산업생산(전월비 +0.58%)·동행지수(전월차 +0.3p) 개선과 11월 선행지수(전월차 -0.4p)·12월 경제심리(전월차 -2.2p) 둔화가 상충합니다."], "korean_comment": "고금리와 코스피 누적 약세·수급 이탈 부담이 있으나 VIX·신용스프레드·환율이 안정적이어서 중립 리스크 국면으로 판단합니다.", "regime_tag": "NEUTRAL", "evidence_ids": ["snapshot.macro.daily.us10y", "snapshot.macro.daily.vix", "snapshot.macro.daily.vix3m", "snapshot.macro.structural.hy_oas", "snapshot.cumulative_context.kospi_5d_cum_pct", "snapshot.cumulative_context.kospi_20d_cum_pct", "snapshot.cumulative_context.vix_5d_avg", "snapshot.cumulative_context.usdkrw_5d_change_pct", "snapshot.flow_summary.note", "snapshot.korea_macro_context"], "confidence": "MED"}
```
### 이익모멘텀 담당자
```text
{"agent_name": "EARNINGS-REVISION", "core_claims": ["이익 신호 점수(0.0)가 중립이고 브로드컴 AI 호실적도 사흘 연속 하락으로 이어져 단기 호재의 추세 확산이 제한적이며, 코스피 5일(-3.59%)·20일(-2.73%) 약세와 코스닥(+2.27%, 5일 +10.14%) 강세가 엇갈립니다.", "미국 10년물 국채금리(5.20%)·실질금리(3.00%) 급등과 관세 우려, 미 CPI(전년비 3.73%) 및 고용(-6.0) 둔화가 기업 비용·할인율 부담을 키워 광범위한 이익 추정치 상향을 제약합니다.", "중기 한국 지표는 2026년 11월 수출금액(전년동월비 +105.6%)·전산업생산(전월비 +0.6%) 개선과 가동률·설비투자(전월비 -1.5%, -1.3%)·2026년 12월 경제심리(전월비 -2.2p) 둔화가 혼재하며, 2026년 11월 생산자물가(전년동월비 +6.6%)는 비용·수요 맥락 확인이 필요합니다."], "korean_comment": "AI 호실적에도 미 고금리와 한국 중기 경기지표 혼조가 맞물려 이익 추정치 추세 전환을 단정하기 어려운 중립 국면입니다.", "regime_tag": "NEUTRAL", "evidence_ids": ["snapshot.phase_two_signals.earnings_signal_score", "snapshot.news_headlines", "snapshot.cumulative_context.kospi_5d_cum_pct", "snapshot.cumulative_context.kospi_20d_cum_pct", "snapshot.markets.kr.kosdaq_pct", "snapshot.macro.daily.us10y", "snapshot.macro.structural.real_rate", "snapshot.macro.monthly.cpi_yoy", "snapshot.macro.monthly.nfp_change", "snapshot.korea_macro_context"], "confidence": "MED"}
```
### 브레드스 담당자
```text
{"agent_name": "BREADTH/TECHNICAL", "core_claims": ["코스피는 5일 -3.59%, 20일 -2.73% 누적 약세와 반전 신호 부재(false)로 하락 압력이 이어지나, 코스닥(+2.27%, 5일 +10.14%)으로 외인·기관 수급이 쏠리며 지수 간 극심한 차별화가 나타남.", "미국 S&P500(-0.90%)·나스닥(-0.96%)·다우(-0.88%)가 동반 조정받으며 글로벌 대형주 확산도가 약화된 가운데, 업종별 등락 정보 부재로 세부 확산 확인에는 제약이 있음.", "VIX(17.69)가 5일 평균(16.70)을 소폭 상회했으나 VIX3M(19.80) 대비 콘탱고가 유지되고 확산 점수(1.468)도 양호해 전면 위험회피보다는 중립적 순환장 성격이 강함."], "korean_comment": "코스피·미 증시 약세와 코스닥 강세가 엇갈리고 변동성 기간구조도 안정적이어서 중립적 차별화 장세로 판단합니다.", "regime_tag": "NEUTRAL", "evidence_ids": ["snapshot.markets.kr.kospi_pct", "snapshot.markets.kr.kosdaq_pct", "snapshot.markets.us.sp500_pct", "snapshot.korean_market_flow", "snapshot.cumulative_context.kospi_5d_cum_pct", "snapshot.cumulative_context.kospi_20d_cum_pct", "snapshot.cumulative_context.reversal_signal", "snapshot.macro.daily.vix", "snapshot.macro.daily.vix3m", "snapshot.phase_two_signals.breadth_signal_score"], "confidence": "MED"}
```
### 유동성 담당자
```text
{"agent_name": "LIQUIDITY/POLICY", "core_claims": ["미 국채 10년물 5.20%와 실질금리 3.00%, 달러지수 107.45, 미 CPI 전년비 3.73%가 정책 완화 여력을 제약하며 보수적 위험회피 환경을 형성함.", "VIX 17.69로 5일 평균(16.70)을 웃돌고 코스피 20일 누적 -2.73%(반전신호 부재) 약세가 이어지나, HY OAS 3.56%와 원달러 5일 -0.27%는 급격한 신용·외환 경색이 아직 없음을 시사함.", "일별 유동성과 구분되는 한국 중기 배경은 2026년 11월 전산업생산(전월비 +0.58%) 개선과 선행지수(전월비 -0.4p)·12월 경제심리(전월비 -2.2p) 둔화가 혼재하며, 11월 생산자물가(전년동월비 +6.56%)는 맥락 확인이 필요함."], "korean_comment": "미 10년물 5.20%·실질금리 3.00%·강달러가 유동성을 압박해 보수적 위험회피가 타당하나, 신용스프레드 안정으로 신뢰도는 중간 수준임.", "regime_tag": "RISK_OFF", "evidence_ids": ["snapshot.macro.daily.us10y", "snapshot.macro.structural.real_rate", "snapshot.macro.daily.dxy", "snapshot.macro.monthly.cpi_yoy", "snapshot.macro.daily.vix", "snapshot.macro.structural.hy_oas", "snapshot.cumulative_context.vix_5d_avg", "snapshot.cumulative_context.usdkrw_5d_change_pct", "snapshot.cumulative_context.note", "snapshot.korea_macro_context"], "confidence": "MED"}
```