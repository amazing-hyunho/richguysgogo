# 데일리 AI 투자위원회 리포트

- 시장 기준일: **2026-12-24**
- 생성 시각(UTC): `2026-12-24T00:58:00.179451+00:00`

## 1) 한눈에 보기
- **위원회 합의**: 위원회는 엄격한 리스크 통제를 전제로 위험자산 비중 확대를 지지합니다.
- **국면 투표**: NEUTRAL=7, RISK_ON=0, RISK_OFF=0
- **다수 국면**: NEUTRAL

## 2) 운영 가이드
- [OpsGuidanceLevel.OK/유지] 확인된 모멘텀 주도주 중심으로 대응합니다.
- [OpsGuidanceLevel.CAUTION/주의] 변동성 한도를 기준으로 포지션 규모를 조절합니다.
- [OpsGuidanceLevel.AVOID/회피] 과열된 돌파 구간 추격 매수는 피합니다.

## 3) 시장/매크로 스냅샷
- **국내 지수**: KOSPI +0.58% / KOSDAQ +0.26%
- **미국 지수**: S&P500 +0.82% / NASDAQ +1.14% / DOW +0.65%
- **환율/변동성**: USD/KRW 1338.19 (-0.05%) / VIX 15.7
- **시장 요약 노트**: KOSPI 0.58%, USD/KRW 1338.19. Headlines loaded. Flows loaded.
- **수급 요약**: 외국인 -667억 / 기관 +2182억 / 개인 -1296억
- **일간 매크로**: 미10년 5.03% / 미2년 4.34% / 2-10 0.69%p / DXY 106.35
- **월간 매크로**: 실업률 4.00% / CPI YoY 3.73% / Core CPI YoY 2.93% / PMI n/a
- **분기/구조**: GDP QoQ 연율 4.30% / 기준금리 3.88% / 실질금리 2.86%

## 4) 위원회 핵심 포인트
- 다수 국면 태그: RISK_ON.
  ↳ 출처: `regime_tuner`
- 코스피는 0.58%, 코스닥은 0.26% 올랐다. 기관은 코스피에서 2,287억원을 순매수했고, 외국인은 코스피에서 836억원을 순매도했으나 코스닥에서는 169억원을 순매수했다.
  ↳ 출처: `CORE_SIGNALS, korean_market_flow_breakdown`
- 코스피는 5일간 1.994%, 20일간 11.696% 올랐고 VIX는 15.68로 5일 평균 17.62를 밑돌았다. 다만 미국 10년물 금리 5.03%와 연준 인상 경계가 겹쳐 상승 확산에 대한 확신은 낮췄다.
  ↳ 출처: `CORE_SIGNALS, SUPPORTING_SIGNALS, news_digest`

## 5) AI 에이전트 의견
### 매크로 담당자
- 한줄 요약: 증시 20일 강세와 낮은 VIX에도 미 5%대 장기금리 및 한국 10~12월 내수·경기 부진이 상충해 신중한 중립 관점이 적절합니다.
- 국면 태그: NEUTRAL / 신뢰도: MED
- 핵심 주장: KOSPI는 20일 누적 +11.70%(당일 +0.58%), VIX는 15.68로 위험선호 흐름이나, 미 10년물 금리 5.03%·DXY 106.35·미 CPI 전년비 3.73%·비농업고용 -6 및 외국인 순매도(-667억)가 상충해 중립 국면으로 해석합니다.
- 핵심 주장: 중기 배경인 한국 월별 지표는 2026년 10월 선행(-0.4p)·동행(-0.4p)·전산업생산(-2.12%)·소매판매(-4.20%)와 2026년 12월 소비자심리(-1.1p)가 전월 대비 부진해 일별·20일 증시 강세와 괴리를 보입니다.
- 핵심 주장: 반면 2026년 11월 한국 수출금액지수는 전년 동월 대비 +105.62%로 대조적이나 실업률은 전월 대비 +0.1%p 상승했고, 11월 한국 소비자물가(전년 동월 대비 +2.73%)는 방향만으로 단정하기 어려워 불확실성이 큽니다.

### 수급 담당자
- 한줄 요약: KOSPI 20일 급등 후 외국인 KOSPI 차익매도를 기관 매수가 완충하는 중립 수급 국면이나, 미 고금리·관세 리스크와 VKOSPI 미제공이 제약 요인입니다.
- 국면 태그: NEUTRAL / 신뢰도: MED
- 핵심 주장: 기관(전체 +2182억·KOSPI +2287억·KOSDAQ -105억) 주도 장세며, 외국인(전체 -667억·KOSPI -836억·KOSDAQ +169억)은 환율(1338.19원,5일 -0.05%) 안정 속 KOSPI 20일 +11.70%(5일 +1.99%) 급등 후 연준/고금리·관세 리스크에 따른 KOSPI 차익실현입니다.
- 핵심 주장: 개인은 전체 -1296억·KOSPI -1601억 매도, KOSDAQ +305억 소폭 매수로 과열 추격은 아니나 지속성은 중립적이며, 반도체/AI 투자와 안정적 신용스프레드(HY 3.58%·IG 0.97%), 미국 VIX 15.68(5일 17.62)이 하단을 지지하나 국내 변동성 직접 판단 제한적 (VKOSPI 미제공)입니다.
- 핵심 주장: 중기 배경인 한국 월별 지표는 2026년 10월 선행지수(-0.4p)·전산업생산(-2.12%,전월비) 및 12월 소비자심리(-1.1p,전월비) 부진과 11월 수출금액지수(+105.6%,전년동월비) 개선이 상충하며 미 고금리(US10Y 5.03%·기준금리 3.88%)·강달러(DXY 106.35) 부담이 공존합니다.

### 섹터 담당자
- 한줄 요약: 반도체/AI 호재와 증시 상승 추세에도 관세·미 고금리·외국인 매도 및 한국 경기·소비 둔화가 상충하는 중립 국면입니다.
- 국면 태그: NEUTRAL / 신뢰도: MED
- 핵심 주장: 반도체/AI(SK하이닉스 100억달러 출자) 호재와 나스닥(+1.14%)·코스피 5일(+1.99%)·20일(+11.70%) 상승, 기관 순매수(+2182억)가 QQQ·XLK 및 반도체/AI 신호를 지지합니다.
- 핵심 주장: 반면 한중일 대상 관세 발언, 미 10년물(5.03%)·물가 경계, 외국인 순매도(-667억), 시장 확산 부진(breadth -0.454) 및 개별 섹터 등락 부재(n/a)로 상방은 제약됩니다.
- 핵심 주장: 중기 한국 거시는 2026년 10월 경기(전월차)·생산·소비(전월비)와 11~12월 심리(전월차)가 둔화된 반면 11월 수출금액지수(전년동월비 +105.6%)는 강세로 상충하며, 11월 물가는 맥락 확인이 필요합니다.

### 리스크 담당자
- 한줄 요약: 변동성·신용은 안정적이나 미 5%대 금리·고용 둔화와 한국 중기 내수 부진이 겹쳐 리스크 중립을 유지합니다.
- 국면 태그: NEUTRAL / 신뢰도: MED
- 핵심 주장: VIX 15.68(5일 평균 17.62), HY OAS 3.58%, 원/달러 1338.19원(5일 -0.05%)과 코스피 20일 +11.70%(반전 없음)로 단기 시스템 리스크 징후는 낮습니다.
- 핵심 주장: 다만 미 10년물 금리 5.03%, 미 CPI 3.73%·PCE 3.75%, 비농업고용 -6.0과 관세 경계, 외국인 소폭 순매도(-667억)가 상단 변동성 요인으로 잔존합니다.
- 핵심 주장: 중기 배경인 한국 2026년 10월 선행·동행지수(전월비 -0.4p)와 소매판매(-4.20%)·12월 소비심리(-1.1p)는 둔화됐으나 11월 수출금액지수(전년비 +105.62%)와 상충합니다.

### 이익모멘텀 담당자
- 한줄 요약: 주가 누적 강세와 한국 수출 급증에도 실적 시그널 중립·내수 둔화·관세 및 고금리 부담이 엇갈려 추정치 상향 확인이 필요합니다.
- 국면 태그: NEUTRAL / 신뢰도: MED
- 핵심 주장: 실적 시그널(0.0)은 중립이며 코스피 20일 누적(+11.70%)·5일(+1.99%) 및 나스닥(+1.14%) 강세에도 폭 점수(-0.454)가 부진해 이익 추정치의 광범위한 상향은 미확인입니다.
- 핵심 주장: SK하이닉스 100억달러 AI 펀드 출자는 중장기 생태계 이슈로 단기 EPS 상향과 구분해야 하며, 미 관세 발언·미 10년물(5.03%)·미 CPI(전년비 3.73%)는 마진·가이던스 부담 요인입니다.
- 핵심 주장: 중기 배경상 한국 2026년 11월 수출금액지수(전년동월비 +105.62%)는 강하나 10월 전산업생산(전월비 -2.12%)·소매판매(-4.20%)와 12월 소비자심리(-1.1p)는 둔화됐고 11월 한국 PPI(전년동월비 +6.56%)는 판가·원가 양면 확인이 필요합니다.

### 브레드스 담당자
- 한줄 요약: 대형주 추세와 VIX 구조는 양호하나 음(-)의 확산 점수와 코스닥·외국인 소외로 중립적 내부 확산 국면입니다.
- 국면 태그: NEUTRAL / 신뢰도: MED
- 핵심 주장: 코스피는 20일 누적 +11.70%, 5일 +1.99%로 반전 신호 없이 상승 추세를 유지하고 미 나스닥(+1.14%) 강세와 VIX 15.68(VIX3M 19.16 하회)의 안정적 변동성 구조가 동반됩니다.
- 핵심 주장: 다만 내부 확산 점수(-0.454)가 음수이고 코스닥(+0.26%, 5일 -0.10%) 상대 부진 및 코스피 기관(+2,287억) 편중·외국인 순매도(-836억)로 지수 간·수급 확산의 질은 제한적입니다.
- 핵심 주장: 중기 배경인 한국 거시지표도 2026년 10월 선행지수(-0.4p, 전월비)·전산업생산(-2.12%, 전월비) 둔화와 11월 수출금액지수(+105.62%, 전년동월비) 급증이 엇갈려 일별 기술 신호와 분리해 볼 필요가 있습니다.

### 유동성 담당자
- 한줄 요약: 변동성·신용·5일 환율은 안정적이나 미 10년물 5%대·강달러·물가 부담이 상존해 보수적 중립을 유지합니다.
- 국면 태그: NEUTRAL / 신뢰도: MED
- 핵심 주장: 미 10년물 금리 5.03%, 실질금리 2.86%, DXY 106.35와 미 CPI 3.73%·관세 경계감이 정책·유동성 위험선호를 제약합니다.
- 핵심 주장: 반면 VIX 15.68(5일 평균 17.62), HY OAS 3.58%, 5일 원/달러 -0.05%, 유동성 점수 4.75로 단기 신용·변동성 여건은 안정적입니다.
- 핵심 주장: 한국 중기 배경은 2026년 10월 선행지수(-0.4p, 전월비)·생산(-2.12%, 전월비) 둔화와 11월 수출금액지수(+105.62%, 전년비) 호조가 엇갈리며 11월 물가(+2.73%, 전년비)는 맥락 확인이 필요합니다.

## 6) 에이전트 회의록(1라운드)
- 라운드: 1
- 지표 활용 체크: 7/7명이 수치형 지표 근거를 인용했습니다.
- 진행 메모: 오늘은 7명 중 4명이 숫자 지표를 직접 언급했습니다. 분위기는 급하게 베팅하기보다, 근거를 확인하고 천천히 가자는 쪽으로 모였습니다.
- [매크로 담당자] 저는 매크로 담당자 입장에서 '증시 20일 강세와 낮은 VIX에도 미 5%대 장기금리 및 한국 10~12월 내수·경기 부진이 상충해 신중한 중립 관점이 적절합니다.' 의견을 유지합니다. 근거 숫자는 dxy=106.35입니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.cumulative_context.kospi_20d_cum_pct, snapshot.markets.kr.kospi_pct, snapshot.markets.us.nasdaq_pct, snapshot.macro.daily.us10y, snapshot.macro.daily.dxy, snapshot.macro.daily.vix, snapshot.macro.monthly.cpi_yoy, snapshot.macro.monthly.nfp_change
- [수급 담당자] 저는 수급 담당자 입장에서 'KOSPI 20일 급등 후 외국인 KOSPI 차익매도를 기관 매수가 완충하는 중립 수급 국면이나, 미 고금리·관세 리스크와 VKOSPI 미제공이 제약 요인입니다.' 의견을 유지합니다. 근거 숫자는 vix=15.7입니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.flow_summary.note, snapshot.korean_market_flow, snapshot.cumulative_context.kospi_20d_cum_pct, snapshot.cumulative_context.kospi_5d_cum_pct, snapshot.markets.fx.usdkrw, snapshot.macro.daily.us10y, snapshot.macro.structural.hy_oas, snapshot.markets.volatility.vix
- [섹터 담당자] 저는 섹터 담당자 입장에서 '반도체/AI 호재와 증시 상승 추세에도 관세·미 고금리·외국인 매도 및 한국 경기·소비 둔화가 상충하는 중립 국면입니다.' 의견을 유지합니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.news_headlines, snapshot.sector_moves, snapshot.watchlist, snapshot.markets.us.nasdaq_pct, snapshot.cumulative_context.kospi_20d_cum_pct, snapshot.cumulative_context.kospi_5d_cum_pct, snapshot.flow_summary.note, snapshot.phase_two_signals.breadth_signal_score
- [리스크 담당자] 저는 리스크 담당자 입장에서 '변동성·신용은 안정적이나 미 5%대 금리·고용 둔화와 한국 중기 내수 부진이 겹쳐 리스크 중립을 유지합니다.' 의견을 유지합니다. 근거 숫자는 vix=15.7입니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.markets.volatility.vix, snapshot.cumulative_context.vix_5d_avg, snapshot.cumulative_context.kospi_20d_cum_pct, snapshot.cumulative_context.reversal_signal, snapshot.macro.structural.hy_oas, snapshot.macro.daily.us10y, snapshot.macro.monthly.cpi_yoy, snapshot.macro.monthly.nfp_change
- [이익모멘텀 담당자] 저는 이익모멘텀 담당자 입장에서 '주가 누적 강세와 한국 수출 급증에도 실적 시그널 중립·내수 둔화·관세 및 고금리 부담이 엇갈려 추정치 상향 확인이 필요합니다.' 의견을 유지합니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.phase_two_signals.earnings_signal_score, snapshot.phase_two_signals.breadth_signal_score, snapshot.news_headlines, snapshot.korea_macro_context, snapshot.cumulative_context.kospi_20d_cum_pct, snapshot.cumulative_context.kospi_5d_cum_pct, snapshot.markets.us.nasdaq_pct, snapshot.macro.daily.us10y
- [브레드스 담당자] 저는 브레드스 담당자 입장에서 '대형주 추세와 VIX 구조는 양호하나 음(-)의 확산 점수와 코스닥·외국인 소외로 중립적 내부 확산 국면입니다.' 의견을 유지합니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.cumulative_context.kospi_5d_cum_pct, snapshot.cumulative_context.kospi_20d_cum_pct, snapshot.cumulative_context.reversal_signal, snapshot.phase_two_signals.breadth_signal_score, snapshot.markets.kr.kosdaq_pct, snapshot.markets.us.nasdaq_pct, snapshot.macro.daily.vix, snapshot.macro.daily.vix3m
- [유동성 담당자] 저는 유동성 담당자 입장에서 '변동성·신용·5일 환율은 안정적이나 미 10년물 5%대·강달러·물가 부담이 상존해 보수적 중립을 유지합니다.' 의견을 유지합니다. 근거 숫자는 dxy=106.35, real_rate=2.86%입니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.macro.daily.us10y, snapshot.macro.daily.dxy, snapshot.macro.structural.real_rate, snapshot.macro.monthly.cpi_yoy, snapshot.macro.daily.vix, snapshot.macro.structural.hy_oas, snapshot.cumulative_context.vix_5d_avg, snapshot.cumulative_context.usdkrw_5d_change_pct
- 라운드 결론: 의장 정리: 오늘 다수 의견은 중립입니다. 근거는 KOSPI +0.58%, USD/KRW 1338.19(-0.05%), VIX 15.7, 외국인 -667억이고, 뉴스는 금리·변동성·지정학 이슈 중심의 경계 톤입니다. 따라서 중립 비중을 유지하면서 확인된 시그널에서만 선별 대응합니다.

## 7) 이견 사항
- 코스피 상승세의 지속과 확산: 다수=위원 전원은 중립이다. 수급 담당자는 기관 매수가 코스피 외국인 매도를 완충했다고 봤고, 시장 확산 담당자는 지수 간 상승 폭과 수급 차이를 지적했다., 소수=별도 소수 의견은 없었다. 다만 나스닥 상승과 반도체·인공지능 투자 소식은 상승세 지속을 뒷받침하는 근거로 제시됐다., 에이전트=[해당 없음]
  - 의미: 미국 기술주 강세와 국내 투자 소식이 코스피 외국인 매수 전환이나 업종 전반의 상승으로 이어지는지에 따라 상승세에 대한 확신이 달라진다.

## 8) AI 원문 응답 (디버깅/검토용)
### 매크로 담당자
```text
{"agent_name": "MACRO", "core_claims": ["KOSPI는 20일 누적 +11.70%(당일 +0.58%), VIX는 15.68로 위험선호 흐름이나, 미 10년물 금리 5.03%·DXY 106.35·미 CPI 전년비 3.73%·비농업고용 -6 및 외국인 순매도(-667억)가 상충해 중립 국면으로 해석합니다.", "중기 배경인 한국 월별 지표는 2026년 10월 선행(-0.4p)·동행(-0.4p)·전산업생산(-2.12%)·소매판매(-4.20%)와 2026년 12월 소비자심리(-1.1p)가 전월 대비 부진해 일별·20일 증시 강세와 괴리를 보입니다.", "반면 2026년 11월 한국 수출금액지수는 전년 동월 대비 +105.62%로 대조적이나 실업률은 전월 대비 +0.1%p 상승했고, 11월 한국 소비자물가(전년 동월 대비 +2.73%)는 방향만으로 단정하기 어려워 불확실성이 큽니다."], "korean_comment": "증시 20일 강세와 낮은 VIX에도 미 5%대 장기금리 및 한국 10~12월 내수·경기 부진이 상충해 신중한 중립 관점이 적절합니다.", "regime_tag": "NEUTRAL", "evidence_ids": ["snapshot.cumulative_context.kospi_20d_cum_pct", "snapshot.markets.kr.kospi_pct", "snapshot.markets.us.nasdaq_pct", "snapshot.macro.daily.us10y", "snapshot.macro.daily.dxy", "snapshot.macro.daily.vix", "snapshot.macro.monthly.cpi_yoy", "snapshot.macro.monthly.nfp_change", "snapshot.korea_macro_context", "snapshot.flow_summary.foreign_net"], "confidence": "MED"}
```
### 수급 담당자
```text
{"agent_name": "FLOW", "core_claims": ["기관(전체 +2182억·KOSPI +2287억·KOSDAQ -105억) 주도 장세며, 외국인(전체 -667억·KOSPI -836억·KOSDAQ +169억)은 환율(1338.19원,5일 -0.05%) 안정 속 KOSPI 20일 +11.70%(5일 +1.99%) 급등 후 연준/고금리·관세 리스크에 따른 KOSPI 차익실현입니다.", "개인은 전체 -1296억·KOSPI -1601억 매도, KOSDAQ +305억 소폭 매수로 과열 추격은 아니나 지속성은 중립적이며, 반도체/AI 투자와 안정적 신용스프레드(HY 3.58%·IG 0.97%), 미국 VIX 15.68(5일 17.62)이 하단을 지지하나 국내 변동성 직접 판단 제한적 (VKOSPI 미제공)입니다.", "중기 배경인 한국 월별 지표는 2026년 10월 선행지수(-0.4p)·전산업생산(-2.12%,전월비) 및 12월 소비자심리(-1.1p,전월비) 부진과 11월 수출금액지수(+105.6%,전년동월비) 개선이 상충하며 미 고금리(US10Y 5.03%·기준금리 3.88%)·강달러(DXY 106.35) 부담이 공존합니다."], "korean_comment": "KOSPI 20일 급등 후 외국인 KOSPI 차익매도를 기관 매수가 완충하는 중립 수급 국면이나, 미 고금리·관세 리스크와 VKOSPI 미제공이 제약 요인입니다.", "regime_tag": "NEUTRAL", "evidence_ids": ["snapshot.flow_summary.note", "snapshot.korean_market_flow", "snapshot.cumulative_context.kospi_20d_cum_pct", "snapshot.cumulative_context.kospi_5d_cum_pct", "snapshot.markets.fx.usdkrw", "snapshot.macro.daily.us10y", "snapshot.macro.structural.hy_oas", "snapshot.markets.volatility.vix", "snapshot.news_headlines", "snapshot.korea_macro_context"], "confidence": "MED"}
```
### 섹터 담당자
```text
{"agent_name": "SECTOR", "core_claims": ["반도체/AI(SK하이닉스 100억달러 출자) 호재와 나스닥(+1.14%)·코스피 5일(+1.99%)·20일(+11.70%) 상승, 기관 순매수(+2182억)가 QQQ·XLK 및 반도체/AI 신호를 지지합니다.", "반면 한중일 대상 관세 발언, 미 10년물(5.03%)·물가 경계, 외국인 순매도(-667억), 시장 확산 부진(breadth -0.454) 및 개별 섹터 등락 부재(n/a)로 상방은 제약됩니다.", "중기 한국 거시는 2026년 10월 경기(전월차)·생산·소비(전월비)와 11~12월 심리(전월차)가 둔화된 반면 11월 수출금액지수(전년동월비 +105.6%)는 강세로 상충하며, 11월 물가는 맥락 확인이 필요합니다."], "korean_comment": "반도체/AI 호재와 증시 상승 추세에도 관세·미 고금리·외국인 매도 및 한국 경기·소비 둔화가 상충하는 중립 국면입니다.", "regime_tag": "NEUTRAL", "evidence_ids": ["snapshot.news_headlines", "snapshot.sector_moves", "snapshot.watchlist", "snapshot.markets.us.nasdaq_pct", "snapshot.cumulative_context.kospi_20d_cum_pct", "snapshot.cumulative_context.kospi_5d_cum_pct", "snapshot.flow_summary.note", "snapshot.phase_two_signals.breadth_signal_score", "snapshot.macro.daily.us10y", "snapshot.korea_macro_context"], "confidence": "MED"}
```
### 리스크 담당자
```text
{"agent_name": "RISK", "core_claims": ["VIX 15.68(5일 평균 17.62), HY OAS 3.58%, 원/달러 1338.19원(5일 -0.05%)과 코스피 20일 +11.70%(반전 없음)로 단기 시스템 리스크 징후는 낮습니다.", "다만 미 10년물 금리 5.03%, 미 CPI 3.73%·PCE 3.75%, 비농업고용 -6.0과 관세 경계, 외국인 소폭 순매도(-667억)가 상단 변동성 요인으로 잔존합니다.", "중기 배경인 한국 2026년 10월 선행·동행지수(전월비 -0.4p)와 소매판매(-4.20%)·12월 소비심리(-1.1p)는 둔화됐으나 11월 수출금액지수(전년비 +105.62%)와 상충합니다."], "korean_comment": "변동성·신용은 안정적이나 미 5%대 금리·고용 둔화와 한국 중기 내수 부진이 겹쳐 리스크 중립을 유지합니다.", "regime_tag": "NEUTRAL", "evidence_ids": ["snapshot.markets.volatility.vix", "snapshot.cumulative_context.vix_5d_avg", "snapshot.cumulative_context.kospi_20d_cum_pct", "snapshot.cumulative_context.reversal_signal", "snapshot.macro.structural.hy_oas", "snapshot.macro.daily.us10y", "snapshot.macro.monthly.cpi_yoy", "snapshot.macro.monthly.nfp_change", "snapshot.flow_summary.foreign_net", "snapshot.korea_macro_context"], "confidence": "MED"}
```
### 이익모멘텀 담당자
```text
{"agent_name": "EARNINGS-REVISION", "core_claims": ["실적 시그널(0.0)은 중립이며 코스피 20일 누적(+11.70%)·5일(+1.99%) 및 나스닥(+1.14%) 강세에도 폭 점수(-0.454)가 부진해 이익 추정치의 광범위한 상향은 미확인입니다.", "SK하이닉스 100억달러 AI 펀드 출자는 중장기 생태계 이슈로 단기 EPS 상향과 구분해야 하며, 미 관세 발언·미 10년물(5.03%)·미 CPI(전년비 3.73%)는 마진·가이던스 부담 요인입니다.", "중기 배경상 한국 2026년 11월 수출금액지수(전년동월비 +105.62%)는 강하나 10월 전산업생산(전월비 -2.12%)·소매판매(-4.20%)와 12월 소비자심리(-1.1p)는 둔화됐고 11월 한국 PPI(전년동월비 +6.56%)는 판가·원가 양면 확인이 필요합니다."], "korean_comment": "주가 누적 강세와 한국 수출 급증에도 실적 시그널 중립·내수 둔화·관세 및 고금리 부담이 엇갈려 추정치 상향 확인이 필요합니다.", "regime_tag": "NEUTRAL", "evidence_ids": ["snapshot.phase_two_signals.earnings_signal_score", "snapshot.phase_two_signals.breadth_signal_score", "snapshot.news_headlines", "snapshot.korea_macro_context", "snapshot.cumulative_context.kospi_20d_cum_pct", "snapshot.cumulative_context.kospi_5d_cum_pct", "snapshot.markets.us.nasdaq_pct", "snapshot.macro.daily.us10y", "snapshot.macro.monthly.cpi_yoy"], "confidence": "MED"}
```
### 브레드스 담당자
```text
{"agent_name": "BREADTH/TECHNICAL", "core_claims": ["코스피는 20일 누적 +11.70%, 5일 +1.99%로 반전 신호 없이 상승 추세를 유지하고 미 나스닥(+1.14%) 강세와 VIX 15.68(VIX3M 19.16 하회)의 안정적 변동성 구조가 동반됩니다.", "다만 내부 확산 점수(-0.454)가 음수이고 코스닥(+0.26%, 5일 -0.10%) 상대 부진 및 코스피 기관(+2,287억) 편중·외국인 순매도(-836억)로 지수 간·수급 확산의 질은 제한적입니다.", "중기 배경인 한국 거시지표도 2026년 10월 선행지수(-0.4p, 전월비)·전산업생산(-2.12%, 전월비) 둔화와 11월 수출금액지수(+105.62%, 전년동월비) 급증이 엇갈려 일별 기술 신호와 분리해 볼 필요가 있습니다."], "korean_comment": "대형주 추세와 VIX 구조는 양호하나 음(-)의 확산 점수와 코스닥·외국인 소외로 중립적 내부 확산 국면입니다.", "regime_tag": "NEUTRAL", "evidence_ids": ["snapshot.cumulative_context.kospi_5d_cum_pct", "snapshot.cumulative_context.kospi_20d_cum_pct", "snapshot.cumulative_context.reversal_signal", "snapshot.phase_two_signals.breadth_signal_score", "snapshot.markets.kr.kosdaq_pct", "snapshot.markets.us.nasdaq_pct", "snapshot.macro.daily.vix", "snapshot.macro.daily.vix3m", "snapshot.flow_summary.note", "snapshot.korea_macro_context"], "confidence": "MED"}
```
### 유동성 담당자
```text
{"agent_name": "LIQUIDITY/POLICY", "core_claims": ["미 10년물 금리 5.03%, 실질금리 2.86%, DXY 106.35와 미 CPI 3.73%·관세 경계감이 정책·유동성 위험선호를 제약합니다.", "반면 VIX 15.68(5일 평균 17.62), HY OAS 3.58%, 5일 원/달러 -0.05%, 유동성 점수 4.75로 단기 신용·변동성 여건은 안정적입니다.", "한국 중기 배경은 2026년 10월 선행지수(-0.4p, 전월비)·생산(-2.12%, 전월비) 둔화와 11월 수출금액지수(+105.62%, 전년비) 호조가 엇갈리며 11월 물가(+2.73%, 전년비)는 맥락 확인이 필요합니다."], "korean_comment": "변동성·신용·5일 환율은 안정적이나 미 10년물 5%대·강달러·물가 부담이 상존해 보수적 중립을 유지합니다.", "regime_tag": "NEUTRAL", "evidence_ids": ["snapshot.macro.daily.us10y", "snapshot.macro.daily.dxy", "snapshot.macro.structural.real_rate", "snapshot.macro.monthly.cpi_yoy", "snapshot.macro.daily.vix", "snapshot.macro.structural.hy_oas", "snapshot.cumulative_context.vix_5d_avg", "snapshot.cumulative_context.usdkrw_5d_change_pct", "snapshot.phase_two_signals.liquidity_signal_score", "snapshot.korea_macro_context"], "confidence": "MED"}
```