# 데일리 AI 투자위원회 리포트

- 시장 기준일: **2026-12-14**
- 생성 시각(UTC): `2026-12-14T00:57:58.115941+00:00`

## 1) 한눈에 보기
- **위원회 합의**: 기관 순매수와 원화 강세로 양대 지수가 반등했지만 외국인 수급 분화와 미국 금리 부담이 이어져 경계적 중립을 유지한다.
- **국면 투표**: NEUTRAL=6, RISK_ON=0, RISK_OFF=1
- **다수 국면**: NEUTRAL

## 2) 운영 가이드
- [OpsGuidanceLevel.OK/유지] 중립 기조에서 기관 순매수의 지속성과 외국인 매수 확산 여부를 점검한다.
- [OpsGuidanceLevel.CAUTION/주의] 원/달러 재상승과 미국 장기금리 부담이 겹칠 경우 반등의 지속성을 재평가한다.
- [OpsGuidanceLevel.AVOID/회피] AI 헤드라인이나 하루 지수 상승률만으로 업종 전반의 추세 전환을 전제하지 않는다.

## 3) 시장/매크로 스냅샷
- **국내 지수**: KOSPI +2.11% / KOSDAQ +3.67%
- **미국 지수**: S&P500 +0.28% / NASDAQ +1.09% / DOW -0.31%
- **환율/변동성**: USD/KRW 1325.31 (-0.36%) / VIX 23.2
- **시장 요약 노트**: KOSPI 2.11%, USD/KRW 1325.31. Headlines loaded. Flows loaded.
- **수급 요약**: 외국인 -891억 / 기관 +2178억 / 개인 -2061억
- **일간 매크로**: 미10년 4.88% / 미2년 4.24% / 2-10 0.64%p / DXY 105.50
- **월간 매크로**: 실업률 4.00% / CPI YoY 3.73% / Core CPI YoY 2.93% / PMI n/a
- **분기/구조**: GDP QoQ 연율 4.30% / 기준금리 3.88% / 실질금리 2.79%

## 4) 위원회 핵심 포인트
- 기관이 2,178억원 순매수하며 양대 시장의 반등을 이끌었다. 외국인은 코스피에서 1,567억원 순매도하고 코스닥에서 676억원 순매수했다.
  ↳ 출처: `flow_data, market_data`
- 원/달러는 당일 0.36% 하락했지만 5일간 1.037% 상승했다. 코스피도 5일 -0.802%, 20일 +2.711%로 기간별 방향이 엇갈린다.
  ↳ 출처: `market_data, cumulative_context`
- 한국의 10월 경기·생산·소비와 11월 심리는 전월 대비 둔화했으나 10월 수출금액지수와 실업률은 개선됐다. 한일 AI 공급망 공조와 데이터센터 투자 둔화 우려도 교차한다.
  ↳ 출처: `korea_macro_context, news`

## 5) AI 에이전트 의견
### 매크로 담당자
- 한줄 요약: 일별 반등과 20일 누적 상승에도 고금리·고변동성과 한국 내수·경기 월별 둔화가 엇갈려 보수적 중립 국면으로 판단합니다.
- 국면 태그: NEUTRAL / 신뢰도: MED
- 핵심 주장: 일별 코스피(+2.11%) 반등과 20일 누적(+2.71%)은 우호적이나, 5일 누적 코스피(-0.80%)·원/달러(+1.04%) 및 VIX 5일 평균(23.14)의 고변동성이 상충해 방향성 불확실성이 큽니다.
- 핵심 주장: 미국 10년물 금리(4.88%)와 PCE(전년비 3.84%) 부담 속 비농업고용(-6.0) 둔화가 겹치나, HY OAS(3.76) 등 신용 스프레드는 안정적이어서 위험선호·회피 신호가 혼재합니다.
- 핵심 주장: 한국 2026년 10월 선행(-0.4p)·전산업생산(-2.12%)·소매판매(-4.20%, 이상 전월비)와 11월 소비자심리(-2.3p, 전월비) 둔화는 일별 반등 및 10월 수출금액(전년비 +107.6%)·실업률(전월비 -0.1%p) 개선과 상충합니다.

### 수급 담당자
- 한줄 요약: 기관 주도 반등 속 외국인 KOSPI 매도·KOSDAQ 매수 분화와 고금리·변동성 부담이 공존하는 중립 수급 국면입니다.
- 국면 태그: NEUTRAL / 신뢰도: MED
- 핵심 주장: 키워드(반도체/AI·고금리·관세) 속 기관(전체 +2178억: KOSPI +1961·KOSDAQ +217) 주도 반등. 외국인(-891억)은 KOSPI(-1567억) 환율발 이탈보다 차익실현·비중조절, KOSDAQ(+676억)은 선별매수. 개인은 순매도(-2061억: KOSPI -1184·KOSDAQ -877)로 흡수 부재.
- 핵심 주장: 미10년물 4.88%(연준금리 3.88%)·인플레 우려에도 크레딧(HY 3.76·IG 0.97)은 안정적이나, 원/달러(일 -0.36%, 5일 +1.04%)·KOSPI 5일 -0.80%(20일 +2.71%)로 단기 과열 해석 경계. 미국 지표인 VIX(23.25, 5일평균 23.14)로 국내 변동성 직접 판단 제한적 (VKOSPI 미제공).
- 핵심 주장: 데이터 점검: 수급 합산은 일치하나 환율(1325.31·1320.09)과 미2년물(4.24%·4.78%) 수치 불일치. 중기 국내 배경은 26.10 경기·생산·소비(전월비)·26.11 심리 둔화와 26.10 수출금액지수(전년비 +107.61%)·실업률(2.5%) 개선, 26.11 물가(전년비 +2.73%, 맥락확인)가 상충.

### 섹터 담당자
- 한줄 요약: 한일 AI·공급망 공조와 코스닥·나스닥 강세에도 반도체 갈등·구리 약세·고변동성 및 한국 지표 혼조로 중립입니다.
- 국면 태그: NEUTRAL / 신뢰도: MED
- 핵심 주장: 반도체/AI·정책/테마·국내지수 헤드라인은 한일 AI·공급망 공조와 코스닥 AI 상장 기대 속에 미중 반도체 갈등이 공존하며, 코스닥(+3.67%)·나스닥(+1.09%) 강세와 기관 순매수(+2178억)·외국인 순매도(-891억)가 엇갈립니다.
- 핵심 주장: 인플레이션·에너지/원자재 헤드라인은 AI발 컴퓨터값 급등과 데이터센터 투자 둔화·미국 금리(10년물 4.88%) 우려에 따른 구리 약세를 보이며, 코스피 5일 -0.80%(20일 +2.71%)·VIX 23.25에 섹터 등락 자료도 부재합니다.
- 핵심 주장: 일별 시장·수급과 구분되는 중기 한국 월별 지표는 2026년 10월 경기·생산·소비와 11월 심리가 전월비 둔화했으나 10월 수출금액지수(전년비)·실업률(전월비)은 개선됐고 11월 CPI·10월 PPI(전년비)는 맥락 확인이 필요합니다.

### 리스크 담당자
- 한줄 요약: 고변동성·미 금리 부담과 한국 내수 둔화가 존재하나 신용스프레드 안정 및 중기 추세 유지로 경계적 중립 국면임.
- 국면 태그: NEUTRAL / 신뢰도: MED
- 핵심 주장: VIX(23.25·5일평균 23.14)와 코스피 5일 변동성(2.49%)이 높고 미국 10년물(4.88%)·고용 위축(NFP -6) 부담이 있으나, VIX3M(24.22) 콘탱고·안정적 HY OAS(3.76)·코스피 20일(+2.71%) 추세로 구체적 위기 전이는 제한적임.
- 핵심 주장: 일별로는 코스피(+2.11%)·코스닥(+3.67%) 반등과 기관 순매수(+2178억)·환율 안정(-0.36%)이 나타났으나, 외국인 코스피 매도(-1567억)와 원/달러 5일(+1.04%) 상승이 남아 경계적 중립이 타당함.
- 핵심 주장: 한국 중기 배경은 2026년 10월 전월비 선행·동행지수(-0.4p)·생산·소비 부진과 11월 전월비 심리 둔화가 부담이나, 10월 실업률(전월비 -0.1%p)·수출금액지수(전년동월비 +107.6%) 개선과 상충해 11월 소비자물가(전년동월비 +2.73%)와 함께 추가 확인이 필요함.

### 이익모멘텀 담당자
- 한줄 요약: 단기 반등에도 실적 신호(0.0)와 국내 생산·수출, AI 헤드라인이 엇갈려 추정치 상향 추세 확인 전 중립을 유지한다.
- 국면 태그: NEUTRAL / 신뢰도: MED
- 핵심 주장: 실적 신호 점수(0.0)가 중립인 가운데 단기 반등(코스피 +2.11%)과 달리 5일 누적(-0.80%)·외국인 순매도(-891억)를 보면 추세적 이익 추정치 상향 확인은 이르다.
- 핵심 주장: 중기 국내 배경(2026년 10월)은 수출금액지수(전년 동월 대비 +107.61%)가 양호하나 전산업생산(-2.12%)·가동률(-2.87%)·설비투자(-0.87%·전월 대비)가 둔화됐고, 생산자물가(전년 동월 대비 +7.21%)는 비용·판가 혼재로 마진 영향을 단정하기 어렵다.
- 핵심 주장: 헤드라인의 AI발 PC 가격 급등과 데이터센터 투자 둔화·반도체 규제 우려가 교차하고 미국 10년물 금리(4.88%)·VIX 5일 평균(23.14)도 높아 단기 테마와 지속적 가이던스 변화를 구분해야 한다.

### 브레드스 담당자
- 한줄 요약: 국내 반등과 20일 추세는 긍정적이나 5일 변동성·고VIX·미 지수 차별화와 상충하는 한국 중기 지표로 중립 국면입니다.
- 국면 태그: NEUTRAL / 신뢰도: MED
- 핵심 주장: 코스피(+2.11%)·코스닥(+3.67%) 반등과 20일 누적(+2.71%)은 우호적이나, 5일 누적(-0.80%)·일평균 변동폭(2.49%)과 미국 다우(-0.31%)·나스닥(+1.09%) 차별화로 광범위한 확산은 제한적입니다.
- 핵심 주장: VIX 5일 평균(23.14)의 경계감이 잔존하며, 기관(코스피 +1,961억·코스닥 +217억) 주도 반등 속 외국인 코스피 순매도(-1,567억)·코스닥 순매수(+676억)로 내부 수급이 엇갈립니다.
- 핵심 주장: 중기 한국 배경은 10월 경기·생산·소비 및 11월 심리(전월비) 둔화와 10월 수출금액지수(전년동월비)·실업률(전월비) 개선이 상충하며, 11월 소비자물가(전년동월비)는 별도 맥락 확인이 필요해 일별 반등 확정을 제약합니다.

### 유동성 담당자
- 한줄 요약: 고금리(미 10년물 4.88%)·강달러·VIX 23대 지속으로 보수적 위험회피 우위이나, 신용스프레드 안정으로 신용경색 우려는 제한적입니다.
- 국면 태그: RISK_OFF / 신뢰도: MED
- 핵심 주장: 미 10년물 금리 4.88%·실질금리 2.79%와 미 CPI 3.73%·PCE 3.84%가 겹쳐 긴축적 유동성 환경이 지속되며 추가 금리 인상 우려도 위험선호를 제약합니다.
- 핵심 주장: DXY 105.50·원/달러 5일 +1.04% 및 VIX 23.25(5일 평균 23.14)로 경계가 높으나, 일별 원화 반등(-0.36%)과 HY OAS 3.76 안정은 극단적 신용경색 부재를 시사합니다.
- 핵심 주장: 중기 한국 월별 지표는 2026년 10월 선행·동행지수(전월비 -0.4p)와 생산·소비 둔화가 부담이나, 10월 수출금액지수(전년비 +107.6%)·실업률(전월비 -0.1%p) 개선 및 11월 CPI(전년비 +2.73%) 맥락이 혼재합니다.

## 6) 에이전트 회의록(1라운드)
- 라운드: 1
- 지표 활용 체크: 7/7명이 수치형 지표 근거를 인용했습니다.
- 진행 메모: 오늘은 7명 중 6명이 숫자 지표를 직접 언급했습니다. 분위기는 급하게 베팅하기보다, 근거를 확인하고 천천히 가자는 쪽으로 모였습니다.
- [매크로 담당자] 저는 매크로 담당자 입장에서 '일별 반등과 20일 누적 상승에도 고금리·고변동성과 한국 내수·경기 월별 둔화가 엇갈려 보수적 중립 국면으로 판단합니다.' 의견을 유지합니다. 근거 숫자는 kospi_change_pct=+2.11%입니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.market_summary.kospi_change_pct, snapshot.cumulative_context.kospi_5d_cum_pct, snapshot.cumulative_context.kospi_20d_cum_pct, snapshot.cumulative_context.usdkrw_5d_change_pct, snapshot.cumulative_context.vix_5d_avg, snapshot.macro.daily.us10y, snapshot.macro.monthly.pce_yoy, snapshot.macro.monthly.nfp_change
- [수급 담당자] 저는 수급 담당자 입장에서 '기관 주도 반등 속 외국인 KOSPI 매도·KOSDAQ 매수 분화와 고금리·변동성 부담이 공존하는 중립 수급 국면입니다.' 의견을 유지합니다. 근거 숫자는 vix=23.2입니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.korean_market_flow, snapshot.flow_summary.note, snapshot.markets.kr.kospi_pct, snapshot.markets.fx.usdkrw_pct, snapshot.macro.daily.us10y, snapshot.macro.structural.hy_oas, snapshot.markets.volatility.vix, snapshot.news_headlines
- [섹터 담당자] 저는 섹터 담당자 입장에서 '한일 AI·공급망 공조와 코스닥·나스닥 강세에도 반도체 갈등·구리 약세·고변동성 및 한국 지표 혼조로 중립입니다.' 의견을 유지합니다. 근거 숫자는 vix=23.2입니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.news_headlines, snapshot.sector_moves, snapshot.markets.kr.kosdaq_pct, snapshot.markets.us.nasdaq_pct, snapshot.cumulative_context.kospi_5d_cum_pct, snapshot.cumulative_context.kospi_20d_cum_pct, snapshot.markets.volatility.vix, snapshot.macro.daily.us10y
- [리스크 담당자] 저는 리스크 담당자 입장에서 '고변동성·미 금리 부담과 한국 내수 둔화가 존재하나 신용스프레드 안정 및 중기 추세 유지로 경계적 중립 국면임.' 의견을 유지합니다. 근거 숫자는 vix=23.2입니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.markets.volatility.vix, snapshot.macro.daily.vix3m, snapshot.macro.structural.hy_oas, snapshot.macro.daily.us10y, snapshot.macro.monthly.nfp_change, snapshot.cumulative_context.kospi_20d_cum_pct, snapshot.cumulative_context.kospi_abs_move_5d_avg, snapshot.cumulative_context.usdkrw_5d_change_pct
- [이익모멘텀 담당자] 저는 이익모멘텀 담당자 입장에서 '단기 반등에도 실적 신호(0.0)와 국내 생산·수출, AI 헤드라인이 엇갈려 추정치 상향 추세 확인 전 중립을 유지한다.' 의견을 유지합니다. 근거 숫자는 foreign_net=-891억입니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.phase_two_signals.earnings_signal_score, snapshot.markets.kr.kospi_pct, snapshot.cumulative_context.kospi_5d_cum_pct, snapshot.cumulative_context.kospi_20d_cum_pct, snapshot.flow_summary.foreign_net, snapshot.korea_macro_context, snapshot.news_headlines, snapshot.macro.daily.us10y
- [브레드스 담당자] 저는 브레드스 담당자 입장에서 '국내 반등과 20일 추세는 긍정적이나 5일 변동성·고VIX·미 지수 차별화와 상충하는 한국 중기 지표로 중립 국면입니다.' 의견을 유지합니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.markets.kr.kospi_pct, snapshot.markets.kr.kosdaq_pct, snapshot.markets.us.nasdaq_pct, snapshot.markets.us.dow_pct, snapshot.cumulative_context.kospi_5d_cum_pct, snapshot.cumulative_context.kospi_20d_cum_pct, snapshot.cumulative_context.kospi_abs_move_5d_avg, snapshot.cumulative_context.vix_5d_avg
- [유동성 담당자] 저는 유동성 담당자 입장에서 '고금리(미 10년물 4.88%)·강달러·VIX 23대 지속으로 보수적 위험회피 우위이나, 신용스프레드 안정으로 신용경색 우려는 제한적입니다.' 의견을 유지합니다. 근거 숫자는 real_rate=2.79%, dxy=105.50입니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.macro.daily.us10y, snapshot.macro.structural.real_rate, snapshot.macro.monthly.cpi_yoy, snapshot.macro.monthly.pce_yoy, snapshot.macro.daily.dxy, snapshot.cumulative_context.usdkrw_5d_change_pct, snapshot.markets.volatility.vix, snapshot.cumulative_context.vix_5d_avg
- 라운드 결론: 의장 정리: 오늘 다수 의견은 중립입니다. 근거는 KOSPI +2.11%, USD/KRW 1325.31(-0.36%), VIX 23.2, 외국인 -891억이고, 뉴스는 금리·변동성·지정학 이슈 중심의 경계 톤입니다. 따라서 중립 비중을 유지하면서 확인된 시그널에서만 선별 대응합니다.

## 7) 이견 사항
- 기관 주도 반등에 부여할 무게: 다수=수급·매크로·리스크 담당자 등 6명은 기관 순매수와 코스피 20일 누적 상승을 감안해 경계적 중립을 유지했다., 소수=유동성 담당자는 미국 10년물 4.88%, 달러지수 105.50, VIX 23.25를 들어 위험회피에 더 무게를 뒀다., 에이전트=[유동성 담당자]
  - 의미: 당일 원화 강세와 5일간의 원/달러 상승이 엇갈린다. 중립 판단은 유지하되 확신은 낮추고 환율 안정과 외국인 코스피 수급을 확인한다.

## 8) AI 원문 응답 (디버깅/검토용)
### 매크로 담당자
```text
{"agent_name": "MACRO", "core_claims": ["일별 코스피(+2.11%) 반등과 20일 누적(+2.71%)은 우호적이나, 5일 누적 코스피(-0.80%)·원/달러(+1.04%) 및 VIX 5일 평균(23.14)의 고변동성이 상충해 방향성 불확실성이 큽니다.", "미국 10년물 금리(4.88%)와 PCE(전년비 3.84%) 부담 속 비농업고용(-6.0) 둔화가 겹치나, HY OAS(3.76) 등 신용 스프레드는 안정적이어서 위험선호·회피 신호가 혼재합니다.", "한국 2026년 10월 선행(-0.4p)·전산업생산(-2.12%)·소매판매(-4.20%, 이상 전월비)와 11월 소비자심리(-2.3p, 전월비) 둔화는 일별 반등 및 10월 수출금액(전년비 +107.6%)·실업률(전월비 -0.1%p) 개선과 상충합니다."], "korean_comment": "일별 반등과 20일 누적 상승에도 고금리·고변동성과 한국 내수·경기 월별 둔화가 엇갈려 보수적 중립 국면으로 판단합니다.", "regime_tag": "NEUTRAL", "evidence_ids": ["snapshot.market_summary.kospi_change_pct", "snapshot.cumulative_context.kospi_5d_cum_pct", "snapshot.cumulative_context.kospi_20d_cum_pct", "snapshot.cumulative_context.usdkrw_5d_change_pct", "snapshot.cumulative_context.vix_5d_avg", "snapshot.macro.daily.us10y", "snapshot.macro.monthly.pce_yoy", "snapshot.macro.monthly.nfp_change", "snapshot.macro.structural.hy_oas", "snapshot.korea_macro_context"], "confidence": "MED"}
```
### 수급 담당자
```text
{"agent_name": "FLOW", "core_claims": ["키워드(반도체/AI·고금리·관세) 속 기관(전체 +2178억: KOSPI +1961·KOSDAQ +217) 주도 반등. 외국인(-891억)은 KOSPI(-1567억) 환율발 이탈보다 차익실현·비중조절, KOSDAQ(+676억)은 선별매수. 개인은 순매도(-2061억: KOSPI -1184·KOSDAQ -877)로 흡수 부재.", "미10년물 4.88%(연준금리 3.88%)·인플레 우려에도 크레딧(HY 3.76·IG 0.97)은 안정적이나, 원/달러(일 -0.36%, 5일 +1.04%)·KOSPI 5일 -0.80%(20일 +2.71%)로 단기 과열 해석 경계. 미국 지표인 VIX(23.25, 5일평균 23.14)로 국내 변동성 직접 판단 제한적 (VKOSPI 미제공).", "데이터 점검: 수급 합산은 일치하나 환율(1325.31·1320.09)과 미2년물(4.24%·4.78%) 수치 불일치. 중기 국내 배경은 26.10 경기·생산·소비(전월비)·26.11 심리 둔화와 26.10 수출금액지수(전년비 +107.61%)·실업률(2.5%) 개선, 26.11 물가(전년비 +2.73%, 맥락확인)가 상충."], "korean_comment": "기관 주도 반등 속 외국인 KOSPI 매도·KOSDAQ 매수 분화와 고금리·변동성 부담이 공존하는 중립 수급 국면입니다.", "regime_tag": "NEUTRAL", "evidence_ids": ["snapshot.korean_market_flow", "snapshot.flow_summary.note", "snapshot.markets.kr.kospi_pct", "snapshot.markets.fx.usdkrw_pct", "snapshot.macro.daily.us10y", "snapshot.macro.structural.hy_oas", "snapshot.markets.volatility.vix", "snapshot.news_headlines", "snapshot.cumulative_context.kospi_20d_cum_pct", "snapshot.korea_macro_context"], "confidence": "MED"}
```
### 섹터 담당자
```text
{"agent_name": "SECTOR", "core_claims": ["반도체/AI·정책/테마·국내지수 헤드라인은 한일 AI·공급망 공조와 코스닥 AI 상장 기대 속에 미중 반도체 갈등이 공존하며, 코스닥(+3.67%)·나스닥(+1.09%) 강세와 기관 순매수(+2178억)·외국인 순매도(-891억)가 엇갈립니다.", "인플레이션·에너지/원자재 헤드라인은 AI발 컴퓨터값 급등과 데이터센터 투자 둔화·미국 금리(10년물 4.88%) 우려에 따른 구리 약세를 보이며, 코스피 5일 -0.80%(20일 +2.71%)·VIX 23.25에 섹터 등락 자료도 부재합니다.", "일별 시장·수급과 구분되는 중기 한국 월별 지표는 2026년 10월 경기·생산·소비와 11월 심리가 전월비 둔화했으나 10월 수출금액지수(전년비)·실업률(전월비)은 개선됐고 11월 CPI·10월 PPI(전년비)는 맥락 확인이 필요합니다."], "korean_comment": "한일 AI·공급망 공조와 코스닥·나스닥 강세에도 반도체 갈등·구리 약세·고변동성 및 한국 지표 혼조로 중립입니다.", "regime_tag": "NEUTRAL", "evidence_ids": ["snapshot.news_headlines", "snapshot.sector_moves", "snapshot.markets.kr.kosdaq_pct", "snapshot.markets.us.nasdaq_pct", "snapshot.cumulative_context.kospi_5d_cum_pct", "snapshot.cumulative_context.kospi_20d_cum_pct", "snapshot.markets.volatility.vix", "snapshot.macro.daily.us10y", "snapshot.flow_summary.note", "snapshot.korea_macro_context"], "confidence": "MED"}
```
### 리스크 담당자
```text
{"agent_name": "RISK", "core_claims": ["VIX(23.25·5일평균 23.14)와 코스피 5일 변동성(2.49%)이 높고 미국 10년물(4.88%)·고용 위축(NFP -6) 부담이 있으나, VIX3M(24.22) 콘탱고·안정적 HY OAS(3.76)·코스피 20일(+2.71%) 추세로 구체적 위기 전이는 제한적임.", "일별로는 코스피(+2.11%)·코스닥(+3.67%) 반등과 기관 순매수(+2178억)·환율 안정(-0.36%)이 나타났으나, 외국인 코스피 매도(-1567억)와 원/달러 5일(+1.04%) 상승이 남아 경계적 중립이 타당함.", "한국 중기 배경은 2026년 10월 전월비 선행·동행지수(-0.4p)·생산·소비 부진과 11월 전월비 심리 둔화가 부담이나, 10월 실업률(전월비 -0.1%p)·수출금액지수(전년동월비 +107.6%) 개선과 상충해 11월 소비자물가(전년동월비 +2.73%)와 함께 추가 확인이 필요함."], "korean_comment": "고변동성·미 금리 부담과 한국 내수 둔화가 존재하나 신용스프레드 안정 및 중기 추세 유지로 경계적 중립 국면임.", "regime_tag": "NEUTRAL", "evidence_ids": ["snapshot.markets.volatility.vix", "snapshot.macro.daily.vix3m", "snapshot.macro.structural.hy_oas", "snapshot.macro.daily.us10y", "snapshot.macro.monthly.nfp_change", "snapshot.cumulative_context.kospi_20d_cum_pct", "snapshot.cumulative_context.kospi_abs_move_5d_avg", "snapshot.cumulative_context.usdkrw_5d_change_pct", "snapshot.flow_summary.note", "snapshot.korea_macro_context"], "confidence": "MED"}
```
### 이익모멘텀 담당자
```text
{"agent_name": "EARNINGS-REVISION", "core_claims": ["실적 신호 점수(0.0)가 중립인 가운데 단기 반등(코스피 +2.11%)과 달리 5일 누적(-0.80%)·외국인 순매도(-891억)를 보면 추세적 이익 추정치 상향 확인은 이르다.", "중기 국내 배경(2026년 10월)은 수출금액지수(전년 동월 대비 +107.61%)가 양호하나 전산업생산(-2.12%)·가동률(-2.87%)·설비투자(-0.87%·전월 대비)가 둔화됐고, 생산자물가(전년 동월 대비 +7.21%)는 비용·판가 혼재로 마진 영향을 단정하기 어렵다.", "헤드라인의 AI발 PC 가격 급등과 데이터센터 투자 둔화·반도체 규제 우려가 교차하고 미국 10년물 금리(4.88%)·VIX 5일 평균(23.14)도 높아 단기 테마와 지속적 가이던스 변화를 구분해야 한다."], "korean_comment": "단기 반등에도 실적 신호(0.0)와 국내 생산·수출, AI 헤드라인이 엇갈려 추정치 상향 추세 확인 전 중립을 유지한다.", "regime_tag": "NEUTRAL", "evidence_ids": ["snapshot.phase_two_signals.earnings_signal_score", "snapshot.markets.kr.kospi_pct", "snapshot.cumulative_context.kospi_5d_cum_pct", "snapshot.cumulative_context.kospi_20d_cum_pct", "snapshot.flow_summary.foreign_net", "snapshot.korea_macro_context", "snapshot.news_headlines", "snapshot.macro.daily.us10y", "snapshot.cumulative_context.vix_5d_avg"], "confidence": "MED"}
```
### 브레드스 담당자
```text
{"agent_name": "BREADTH/TECHNICAL", "core_claims": ["코스피(+2.11%)·코스닥(+3.67%) 반등과 20일 누적(+2.71%)은 우호적이나, 5일 누적(-0.80%)·일평균 변동폭(2.49%)과 미국 다우(-0.31%)·나스닥(+1.09%) 차별화로 광범위한 확산은 제한적입니다.", "VIX 5일 평균(23.14)의 경계감이 잔존하며, 기관(코스피 +1,961억·코스닥 +217억) 주도 반등 속 외국인 코스피 순매도(-1,567억)·코스닥 순매수(+676억)로 내부 수급이 엇갈립니다.", "중기 한국 배경은 10월 경기·생산·소비 및 11월 심리(전월비) 둔화와 10월 수출금액지수(전년동월비)·실업률(전월비) 개선이 상충하며, 11월 소비자물가(전년동월비)는 별도 맥락 확인이 필요해 일별 반등 확정을 제약합니다."], "korean_comment": "국내 반등과 20일 추세는 긍정적이나 5일 변동성·고VIX·미 지수 차별화와 상충하는 한국 중기 지표로 중립 국면입니다.", "regime_tag": "NEUTRAL", "evidence_ids": ["snapshot.markets.kr.kospi_pct", "snapshot.markets.kr.kosdaq_pct", "snapshot.markets.us.nasdaq_pct", "snapshot.markets.us.dow_pct", "snapshot.cumulative_context.kospi_5d_cum_pct", "snapshot.cumulative_context.kospi_20d_cum_pct", "snapshot.cumulative_context.kospi_abs_move_5d_avg", "snapshot.cumulative_context.vix_5d_avg", "snapshot.korean_market_flow", "snapshot.korea_macro_context"], "confidence": "MED"}
```
### 유동성 담당자
```text
{"agent_name": "LIQUIDITY/POLICY", "core_claims": ["미 10년물 금리 4.88%·실질금리 2.79%와 미 CPI 3.73%·PCE 3.84%가 겹쳐 긴축적 유동성 환경이 지속되며 추가 금리 인상 우려도 위험선호를 제약합니다.", "DXY 105.50·원/달러 5일 +1.04% 및 VIX 23.25(5일 평균 23.14)로 경계가 높으나, 일별 원화 반등(-0.36%)과 HY OAS 3.76 안정은 극단적 신용경색 부재를 시사합니다.", "중기 한국 월별 지표는 2026년 10월 선행·동행지수(전월비 -0.4p)와 생산·소비 둔화가 부담이나, 10월 수출금액지수(전년비 +107.6%)·실업률(전월비 -0.1%p) 개선 및 11월 CPI(전년비 +2.73%) 맥락이 혼재합니다."], "korean_comment": "고금리(미 10년물 4.88%)·강달러·VIX 23대 지속으로 보수적 위험회피 우위이나, 신용스프레드 안정으로 신용경색 우려는 제한적입니다.", "regime_tag": "RISK_OFF", "evidence_ids": ["snapshot.macro.daily.us10y", "snapshot.macro.structural.real_rate", "snapshot.macro.monthly.cpi_yoy", "snapshot.macro.monthly.pce_yoy", "snapshot.macro.daily.dxy", "snapshot.cumulative_context.usdkrw_5d_change_pct", "snapshot.markets.volatility.vix", "snapshot.cumulative_context.vix_5d_avg", "snapshot.macro.structural.hy_oas", "snapshot.korea_macro_context"], "confidence": "MED"}
```