# 데일리 AI 투자위원회 리포트

- 시장 기준일: **2026-12-21**
- 생성 시각(UTC): `2026-12-21T00:58:15.557201+00:00`

## 1) 한눈에 보기
- **위원회 합의**: 위원회는 엄격한 리스크 통제를 전제로 위험자산 비중 확대를 지지합니다.
- **국면 투표**: NEUTRAL=7, RISK_ON=0, RISK_OFF=0
- **다수 국면**: NEUTRAL

## 2) 운영 가이드
- [OpsGuidanceLevel.OK/유지] 확인된 모멘텀 주도주 중심으로 대응합니다.
- [OpsGuidanceLevel.CAUTION/주의] 변동성 한도를 기준으로 포지션 규모를 조절합니다.
- [OpsGuidanceLevel.AVOID/회피] 과열된 돌파 구간 추격 매수는 피합니다.

## 3) 시장/매크로 스냅샷
- **국내 지수**: KOSPI +0.60% / KOSDAQ +1.70%
- **미국 지수**: S&P500 +1.46% / NASDAQ +1.92% / DOW +1.23%
- **환율/변동성**: USD/KRW 1342.24 (-0.46%) / VIX 17.4
- **시장 요약 노트**: KOSPI 0.60%, USD/KRW 1342.24. Headlines loaded. Flows loaded.
- **수급 요약**: 외국인 -2392억 / 기관 +3757억 / 개인 -1132억
- **일간 매크로**: 미10년 4.98% / 미2년 4.29% / 2-10 0.69%p / DXY 106.27
- **월간 매크로**: 실업률 4.00% / CPI YoY 3.73% / Core CPI YoY 2.93% / PMI n/a
- **분기/구조**: GDP QoQ 연율 4.30% / 기준금리 3.88% / 실질금리 2.84%

## 4) 위원회 핵심 포인트
- 다수 국면 태그: RISK_ON.
  ↳ 출처: `regime_tuner`
- 기관이 양시장에서 3,757억원을 순매수했다. 외국인은 코스피에서 3,427억원을 순매도하고 코스닥에서 1,035억원을 순매수해 시장별로 엇갈렸다.
  ↳ 출처: `flow_data, market_data`
- 원·달러는 당일 0.46% 하락했지만 5일간 1.44% 올랐다. 미국 변동성지수는 17.39로 5일 평균 21.53을 밑돌았으나 미국 10년물 금리 4.98%와 매파 연준 보도가 경계 요인이다.
  ↳ 출처: `macro_daily, cumulative_context, news`

## 5) AI 에이전트 의견
### 매크로 담당자
- 한줄 요약: 중기 증시 강세와 미국 고금리·한국 월별 경기 둔화가 상충해 불확실성이 크므로 보수적 중립 국면으로 판단합니다.
- 국면 태그: NEUTRAL / 신뢰도: MED
- 핵심 주장: 코스피는 일간 +0.60%, 20일 누적 +10.69% 상승하고 VIX도 17.39로 5일 평균(21.53) 대비 진정됐으나, 미국 10년물 금리 4.98%·DXY 106.27·미국 CPI 전년비 3.73%와 5일 환율 +1.44% 상승이 상충합니다.
- 핵심 주장: 한국 중기 지표는 2026년 10월 선행지수(-0.4p)·전산업생산(-2.12%)·소매판매(-4.20%)와 11월 소비자심리(-2.3p)가 전월 대비 둔화해 일별 증시 강세와 엇갈리며, 11월 수출금액지수만 전년 동월 대비 +105.62%로 상반됩니다.
- 핵심 주장: 한국 2026년 11월 소비자물가(전년 동월 대비 +2.73%)와 미국 고용 둔화(NFP -6.0) 등 상충 신호가 혼재해 방향 단정이 어려우므로 중립 국면으로 보수적 해석하며 전망·비중 확정은 유보합니다.

### 수급 담당자
- 한줄 요약: 고금리·반도체 규제 경계 속 외국인의 KOSPI 차익실현(-3427억)을 기관 양시장 순매수(+3757억)가 방어하는 중립 수급 국면.
- 국면 태그: NEUTRAL / 신뢰도: MED
- 핵심 주장: 키워드(고금리·매파 연준, 강달러, 반도체·AI) 속 기관(전체 +3757억: KOSPI +2755, KOSDAQ +1002)이 수급을 주도했다. 외국인(전체 -2392억)은 KOSDAQ(+1035) 순매수에도 KOSPI(-3427)에 매도가 집중돼 20일 +10.69%(5일 +1.03%) 급등 후 차익실현·비중조절 성격이 짙다.
- 핵심 주장: US10Y 4.98%(연준 3.88%)·환율 5일 +1.44%(당일 1342.24, -0.46%·macro 1337.78 괴리)와 AI 규제가 부담이나 HY OAS 3.71%·IG 0.99%는 안정적이다. 개인은 전체 -1132억(KOSDAQ -1809, KOSPI +677)으로 추격 과열은 아니며 단독 흡수력은 제한적이다.
- 핵심 주장: 미국 VIX 17.39(5일 평균 21.53)는 미국 변동성 지표로 국내 변동성 직접 판단 제한적 (VKOSPI 미제공)이며 업종 등락·PMI도 미제공이다. 한국 중기 지표는 2026-10 경기·생산·소비 및 2026-11 심리(전월비) 부진과 2026-11 수출금액지수(전년동월비 +105.62%) 강세가 상충한다.

### 섹터 담당자
- 한줄 요약: 반도체/AI 수출·누적 증시 모멘텀은 양호하나 고금리·수출 규제·국내 내수 둔화 및 섹터 데이터 부재로 중립 기조를 유지합니다.
- 국면 태그: NEUTRAL / 신뢰도: MED
- 핵심 주장: 반도체/AI 섹터는 12월 중순 반도체 주도 수출 호조와 나스닥(+1.92%)·코스닥(+1.70%, 5일 누적 +3.44%)·코스피(20일 누적 +10.69%) 강세가 긍정적이나, 미 의회 AI 반도체 수출 추적 규제와 섹터 수익률 부재(n/a)로 선별 접근이 필요합니다.
- 핵심 주장: 바이오/헬스케어는 미 특허 분쟁 리스크가 부각됐고, 미국 10년물 금리 4.98%·고물가·5일 원/달러 +1.44% 부담 속 코스피 외국인 순매도(-3427억)와 시장 폭 약화(-0.383)가 기관·코스닥 수급 호조와 상충합니다.
- 핵심 주장: 중기 국내 경기 배경은 한국 2026년 11월 수출금액지수(전년 동월비 +105.62%) 강세와 2026년 10월 전산업생산(-2.12%)·소매판매(-4.20%)·제조업 가동률(-2.87%) 전월비 둔화가 엇갈려 일별 시장·수급과 구분해 해석해야 합니다.

### 리스크 담당자
- 한줄 요약: 추세·신용·변동성 안정으로 위험회피 근거는 부족하나 미 고금리·5일 환율 부담 및 한국 내수·수출 상충으로 중립을 유지합니다.
- 국면 태그: NEUTRAL / 신뢰도: MED
- 핵심 주장: 코스피 20일 누적 +10.69%(반전 신호 없음), VIX 17.39(VIX3M 20.29 하회)와 안정적 신용스프레드(HY OAS 3.71·IG OAS 0.99)를 감안하면 구체적 위험회피 징후는 제한적입니다.
- 핵심 주장: 다만 미국 10년물 금리 4.98%·CPI 3.73%·NFP -6.0 등 거시 부담과 5일 원/달러 +1.44%·VIX 5일 평균 21.53, 코스피 외국인 순매도(-3,427억원)가 경계 요인으로 혼재합니다.
- 핵심 주장: 중기 배경인 한국 월별 지표는 2026년 10월 선행·동행지수 및 생산·소비 전월 대비 부진과 11월 심리 하락이 11월 수출금액지수 전년 동월 대비 +105.62% 강세와 상충하며, 물가는 별도 맥락 확인이 필요합니다.

### 이익모멘텀 담당자
- 한줄 요약: 반도체 수출 강세와 국내 실물 둔화·고금리·AI 규제 우려가 상충해 실적 추정치 상향 확산 확인 전까지 중립 관점이 적절합니다.
- 국면 태그: NEUTRAL / 신뢰도: MED
- 핵심 주장: 12월 중순 반도체 중심 수출 호조와 2026년 11월 한국 수출금액지수(전년 동월 대비 +105.62%) 강세가 이익 기대를 지지하나, 실적 신호 점수(0.0)와 좁은 시장 확산(-0.383)으로 광범위한 추정치 상향은 미확인입니다.
- 핵심 주장: 중기 배경인 2026년 10월 한국 전산업생산(-2.12%, 전월 대비)·설비투자(-0.87%, 전월 대비)·소매판매(-4.20%, 전월 대비) 둔화가 내수 이익에 부담이며, 같은 달 한국 PPI(+7.21%, 전년 동월 대비)는 비용·수요 맥락 확인이 필요합니다.
- 핵심 주장: 코스피 20일 누적 +10.69%(반전 신호 없음)에도 일별 외국인 순매도와 미 10년물 금리 4.98%, 미 의회 AI 칩 추적 규제 우려가 맞물려 추세적 가이던스 개선 여부는 추가 확인이 필요합니다.

### 브레드스 담당자
- 한줄 요약: 중기 상승 추세와 단기 변동성 완화는 긍정적이나, 음수 시장폭과 코스피 외국인 이탈·높은 5일 변동성으로 중립 유지.
- 국면 태그: NEUTRAL / 신뢰도: MED
- 핵심 주장: 코스피 20일 누적 +10.69%·5일 +1.03%로 반전 신호 없이 상승 추세를 유지하고, 코스닥(+1.70%)과 나스닥(+1.92%) 강세로 단기 지수 확산이 개선됨.
- 핵심 주장: 그러나 시장폭 점수(-0.383)가 음수이고 코스피에서 외국인(-3,427억) 매도를 기관(+2,755억)이 방어하는 수급 괴리가 내부 확산의 질을 제약함.
- 핵심 주장: VIX(17.39)가 VIX3M(20.29) 아래로 안정됐으나 5일 평균 VIX(21.53)·20일 변동성(3.31)·5일 환율(+1.44%) 부담이 남아 중립 국면으로 판단함.

### 유동성 담당자
- 한줄 요약: 고금리·강달러와 5일 평균 VIX(21.53) 부담이 남아 있어, 신용스프레드 안정에도 위험선호 확대보다 보수적 중립이 적절합니다.
- 국면 태그: NEUTRAL / 신뢰도: MED
- 핵심 주장: 미국 10년물 금리(4.98%)·실질금리(2.84%)와 높은 PCE(3.84% YoY)가 매파 연준 경계와 강달러(DXY 106.27, 원/달러 5일 +1.44%)를 자극해 유동성을 제약함.
- 핵심 주장: 일간 VIX(17.39) 하락과 안정된 HY OAS(3.71)·유동성 신호(+3.76)는 완화적이나, 5일 평균 VIX(21.53)가 높아 보수적 중립 대응이 타당함.
- 핵심 주장: 한국 중기 경기 배경은 2026년 11월 CPI(+2.73% YoY)·10월 PPI(+7.21% YoY)의 맥락 확인이 필요하며, 10~11월 전월 대비 내수·심리 부진과 11월 수출금액지수(+105.62% YoY)가 상충함.

## 6) 에이전트 회의록(1라운드)
- 라운드: 1
- 지표 활용 체크: 7/7명이 수치형 지표 근거를 인용했습니다.
- 진행 메모: 오늘은 7명 중 5명이 숫자 지표를 직접 언급했습니다. 분위기는 급하게 베팅하기보다, 근거를 확인하고 천천히 가자는 쪽으로 모였습니다.
- [매크로 담당자] 저는 매크로 담당자 입장에서 '중기 증시 강세와 미국 고금리·한국 월별 경기 둔화가 상충해 불확실성이 크므로 보수적 중립 국면으로 판단합니다.' 의견을 유지합니다. 근거 숫자는 dxy=106.27입니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.market_summary.note, snapshot.cumulative_context.kospi_20d_cum_pct, snapshot.cumulative_context.usdkrw_5d_change_pct, snapshot.cumulative_context.vix_5d_avg, snapshot.macro.daily.vix, snapshot.macro.daily.us10y, snapshot.macro.daily.dxy, snapshot.macro.monthly.cpi_yoy
- [수급 담당자] 저는 수급 담당자 입장에서 '고금리·반도체 규제 경계 속 외국인의 KOSPI 차익실현(-3427억)을 기관 양시장 순매수(+3757억)가 방어하는 중립 수급 국면.' 의견을 유지합니다. 근거 숫자는 vix=17.4입니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.flow_summary.note, snapshot.korean_market_flow, snapshot.cumulative_context.kospi_20d_cum_pct, snapshot.cumulative_context.usdkrw_5d_change_pct, snapshot.cumulative_context.vix_5d_avg, snapshot.markets.volatility.vix, snapshot.macro.daily.us10y, snapshot.macro.structural.hy_oas
- [섹터 담당자] 저는 섹터 담당자 입장에서 '반도체/AI 수출·누적 증시 모멘텀은 양호하나 고금리·수출 규제·국내 내수 둔화 및 섹터 데이터 부재로 중립 기조를 유지합니다.' 의견을 유지합니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.news_headlines, snapshot.sector_moves, snapshot.markets.us.nasdaq_pct, snapshot.markets.kr.kosdaq_pct, snapshot.cumulative_context.kospi_20d_cum_pct, snapshot.cumulative_context.usdkrw_5d_change_pct, snapshot.korean_market_flow, snapshot.phase_two_signals.breadth_signal_score
- [리스크 담당자] 저는 리스크 담당자 입장에서 '추세·신용·변동성 안정으로 위험회피 근거는 부족하나 미 고금리·5일 환율 부담 및 한국 내수·수출 상충으로 중립을 유지합니다.' 의견을 유지합니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.cumulative_context.kospi_20d_cum_pct, snapshot.cumulative_context.reversal_signal, snapshot.cumulative_context.vix_5d_avg, snapshot.cumulative_context.usdkrw_5d_change_pct, snapshot.macro.daily.vix, snapshot.macro.daily.vix3m, snapshot.macro.structural.hy_oas, snapshot.macro.daily.us10y
- [이익모멘텀 담당자] 저는 이익모멘텀 담당자 입장에서 '반도체 수출 강세와 국내 실물 둔화·고금리·AI 규제 우려가 상충해 실적 추정치 상향 확산 확인 전까지 중립 관점이 적절합니다.' 의견을 유지합니다. 근거 숫자는 foreign_net=-2392억입니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.korea_macro_context, snapshot.news_headlines, snapshot.phase_two_signals.earnings_signal_score, snapshot.phase_two_signals.breadth_signal_score, snapshot.cumulative_context.kospi_20d_cum_pct, snapshot.cumulative_context.reversal_signal, snapshot.flow_summary.foreign_net, snapshot.macro.daily.us10y
- [브레드스 담당자] 저는 브레드스 담당자 입장에서 '중기 상승 추세와 단기 변동성 완화는 긍정적이나, 음수 시장폭과 코스피 외국인 이탈·높은 5일 변동성으로 중립 유지.' 의견을 유지합니다. 근거 숫자는 vix=17.4입니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.cumulative_context.note, snapshot.cumulative_context.kospi_5d_cum_pct, snapshot.cumulative_context.vix_5d_avg, snapshot.cumulative_context.usdkrw_5d_change_pct, snapshot.phase_two_signals.breadth_signal_score, snapshot.markets.kr.kosdaq_pct, snapshot.markets.us.nasdaq_pct, snapshot.markets.volatility.vix
- [유동성 담당자] 저는 유동성 담당자 입장에서 '고금리·강달러와 5일 평균 VIX(21.53) 부담이 남아 있어, 신용스프레드 안정에도 위험선호 확대보다 보수적 중립이 적절합니다.' 의견을 유지합니다. 근거 숫자는 real_rate=2.84%, dxy=106.27입니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.macro.daily.us10y, snapshot.macro.structural.real_rate, snapshot.macro.monthly.pce_yoy, snapshot.macro.daily.dxy, snapshot.cumulative_context.usdkrw_5d_change_pct, snapshot.macro.daily.vix, snapshot.cumulative_context.vix_5d_avg, snapshot.macro.structural.hy_oas
- 라운드 결론: 의장 정리: 오늘 다수 의견은 중립입니다. 근거는 KOSPI +0.60%, USD/KRW 1342.24(-0.46%), VIX 17.4, 외국인 -2392억이고, 뉴스는 금리·변동성·지정학 이슈 중심의 경계 톤입니다. 따라서 중립 비중을 유지하면서 확인된 시그널에서만 선별 대응합니다.

## 7) 이견 사항
- 당일 위험선호 개선의 지속성: 다수=위원들은 기관 매수와 지수 상승을 인정하면서도 코스피 외국인 매도, 최근 5일간의 환율 상승, 미국 고금리를 감안해 중립에 합의했다., 소수=별도의 소수 결론은 없었다. 양 지수 상승과 미국 변동성지수의 5일 평균 하회는 위험선호 개선을 뒷받침하는 상반 신호다., 에이전트=[해당 없음]
  - 의미: 코스피 외국인 수급과 환율의 5일 방향이 함께 개선돼야 당일 강세의 지속성에 대한 확신이 높아진다.

## 8) AI 원문 응답 (디버깅/검토용)
### 매크로 담당자
```text
{"agent_name": "MACRO", "core_claims": ["코스피는 일간 +0.60%, 20일 누적 +10.69% 상승하고 VIX도 17.39로 5일 평균(21.53) 대비 진정됐으나, 미국 10년물 금리 4.98%·DXY 106.27·미국 CPI 전년비 3.73%와 5일 환율 +1.44% 상승이 상충합니다.", "한국 중기 지표는 2026년 10월 선행지수(-0.4p)·전산업생산(-2.12%)·소매판매(-4.20%)와 11월 소비자심리(-2.3p)가 전월 대비 둔화해 일별 증시 강세와 엇갈리며, 11월 수출금액지수만 전년 동월 대비 +105.62%로 상반됩니다.", "한국 2026년 11월 소비자물가(전년 동월 대비 +2.73%)와 미국 고용 둔화(NFP -6.0) 등 상충 신호가 혼재해 방향 단정이 어려우므로 중립 국면으로 보수적 해석하며 전망·비중 확정은 유보합니다."], "korean_comment": "중기 증시 강세와 미국 고금리·한국 월별 경기 둔화가 상충해 불확실성이 크므로 보수적 중립 국면으로 판단합니다.", "regime_tag": "NEUTRAL", "evidence_ids": ["snapshot.market_summary.note", "snapshot.cumulative_context.kospi_20d_cum_pct", "snapshot.cumulative_context.usdkrw_5d_change_pct", "snapshot.cumulative_context.vix_5d_avg", "snapshot.macro.daily.vix", "snapshot.macro.daily.us10y", "snapshot.macro.daily.dxy", "snapshot.macro.monthly.cpi_yoy", "snapshot.macro.monthly.nfp_change", "snapshot.korea_macro_context"], "confidence": "MED"}
```
### 수급 담당자
```text
{"agent_name": "flow", "core_claims": ["키워드(고금리·매파 연준, 강달러, 반도체·AI) 속 기관(전체 +3757억: KOSPI +2755, KOSDAQ +1002)이 수급을 주도했다. 외국인(전체 -2392억)은 KOSDAQ(+1035) 순매수에도 KOSPI(-3427)에 매도가 집중돼 20일 +10.69%(5일 +1.03%) 급등 후 차익실현·비중조절 성격이 짙다.", "US10Y 4.98%(연준 3.88%)·환율 5일 +1.44%(당일 1342.24, -0.46%·macro 1337.78 괴리)와 AI 규제가 부담이나 HY OAS 3.71%·IG 0.99%는 안정적이다. 개인은 전체 -1132억(KOSDAQ -1809, KOSPI +677)으로 추격 과열은 아니며 단독 흡수력은 제한적이다.", "미국 VIX 17.39(5일 평균 21.53)는 미국 변동성 지표로 국내 변동성 직접 판단 제한적 (VKOSPI 미제공)이며 업종 등락·PMI도 미제공이다. 한국 중기 지표는 2026-10 경기·생산·소비 및 2026-11 심리(전월비) 부진과 2026-11 수출금액지수(전년동월비 +105.62%) 강세가 상충한다."], "korean_comment": "고금리·반도체 규제 경계 속 외국인의 KOSPI 차익실현(-3427억)을 기관 양시장 순매수(+3757억)가 방어하는 중립 수급 국면.", "regime_tag": "NEUTRAL", "evidence_ids": ["snapshot.flow_summary.note", "snapshot.korean_market_flow", "snapshot.cumulative_context.kospi_20d_cum_pct", "snapshot.cumulative_context.usdkrw_5d_change_pct", "snapshot.cumulative_context.vix_5d_avg", "snapshot.markets.volatility.vix", "snapshot.macro.daily.us10y", "snapshot.macro.structural.hy_oas", "snapshot.news_headlines", "snapshot.korea_macro_context"], "confidence": "MED"}
```
### 섹터 담당자
```text
{"agent_name": "SECTOR", "core_claims": ["반도체/AI 섹터는 12월 중순 반도체 주도 수출 호조와 나스닥(+1.92%)·코스닥(+1.70%, 5일 누적 +3.44%)·코스피(20일 누적 +10.69%) 강세가 긍정적이나, 미 의회 AI 반도체 수출 추적 규제와 섹터 수익률 부재(n/a)로 선별 접근이 필요합니다.", "바이오/헬스케어는 미 특허 분쟁 리스크가 부각됐고, 미국 10년물 금리 4.98%·고물가·5일 원/달러 +1.44% 부담 속 코스피 외국인 순매도(-3427억)와 시장 폭 약화(-0.383)가 기관·코스닥 수급 호조와 상충합니다.", "중기 국내 경기 배경은 한국 2026년 11월 수출금액지수(전년 동월비 +105.62%) 강세와 2026년 10월 전산업생산(-2.12%)·소매판매(-4.20%)·제조업 가동률(-2.87%) 전월비 둔화가 엇갈려 일별 시장·수급과 구분해 해석해야 합니다."], "korean_comment": "반도체/AI 수출·누적 증시 모멘텀은 양호하나 고금리·수출 규제·국내 내수 둔화 및 섹터 데이터 부재로 중립 기조를 유지합니다.", "regime_tag": "NEUTRAL", "evidence_ids": ["snapshot.news_headlines", "snapshot.sector_moves", "snapshot.markets.us.nasdaq_pct", "snapshot.markets.kr.kosdaq_pct", "snapshot.cumulative_context.kospi_20d_cum_pct", "snapshot.cumulative_context.usdkrw_5d_change_pct", "snapshot.korean_market_flow", "snapshot.phase_two_signals.breadth_signal_score", "snapshot.macro.daily.us10y", "snapshot.korea_macro_context"], "confidence": "MED"}
```
### 리스크 담당자
```text
{"agent_name": "RISK", "core_claims": ["코스피 20일 누적 +10.69%(반전 신호 없음), VIX 17.39(VIX3M 20.29 하회)와 안정적 신용스프레드(HY OAS 3.71·IG OAS 0.99)를 감안하면 구체적 위험회피 징후는 제한적입니다.", "다만 미국 10년물 금리 4.98%·CPI 3.73%·NFP -6.0 등 거시 부담과 5일 원/달러 +1.44%·VIX 5일 평균 21.53, 코스피 외국인 순매도(-3,427억원)가 경계 요인으로 혼재합니다.", "중기 배경인 한국 월별 지표는 2026년 10월 선행·동행지수 및 생산·소비 전월 대비 부진과 11월 심리 하락이 11월 수출금액지수 전년 동월 대비 +105.62% 강세와 상충하며, 물가는 별도 맥락 확인이 필요합니다."], "korean_comment": "추세·신용·변동성 안정으로 위험회피 근거는 부족하나 미 고금리·5일 환율 부담 및 한국 내수·수출 상충으로 중립을 유지합니다.", "regime_tag": "NEUTRAL", "evidence_ids": ["snapshot.cumulative_context.kospi_20d_cum_pct", "snapshot.cumulative_context.reversal_signal", "snapshot.cumulative_context.vix_5d_avg", "snapshot.cumulative_context.usdkrw_5d_change_pct", "snapshot.macro.daily.vix", "snapshot.macro.daily.vix3m", "snapshot.macro.structural.hy_oas", "snapshot.macro.daily.us10y", "snapshot.korean_market_flow", "snapshot.korea_macro_context"], "confidence": "MED"}
```
### 이익모멘텀 담당자
```text
{"agent_name": "EARNINGS-REVISION", "core_claims": ["12월 중순 반도체 중심 수출 호조와 2026년 11월 한국 수출금액지수(전년 동월 대비 +105.62%) 강세가 이익 기대를 지지하나, 실적 신호 점수(0.0)와 좁은 시장 확산(-0.383)으로 광범위한 추정치 상향은 미확인입니다.", "중기 배경인 2026년 10월 한국 전산업생산(-2.12%, 전월 대비)·설비투자(-0.87%, 전월 대비)·소매판매(-4.20%, 전월 대비) 둔화가 내수 이익에 부담이며, 같은 달 한국 PPI(+7.21%, 전년 동월 대비)는 비용·수요 맥락 확인이 필요합니다.", "코스피 20일 누적 +10.69%(반전 신호 없음)에도 일별 외국인 순매도와 미 10년물 금리 4.98%, 미 의회 AI 칩 추적 규제 우려가 맞물려 추세적 가이던스 개선 여부는 추가 확인이 필요합니다."], "korean_comment": "반도체 수출 강세와 국내 실물 둔화·고금리·AI 규제 우려가 상충해 실적 추정치 상향 확산 확인 전까지 중립 관점이 적절합니다.", "regime_tag": "NEUTRAL", "evidence_ids": ["snapshot.korea_macro_context", "snapshot.news_headlines", "snapshot.phase_two_signals.earnings_signal_score", "snapshot.phase_two_signals.breadth_signal_score", "snapshot.cumulative_context.kospi_20d_cum_pct", "snapshot.cumulative_context.reversal_signal", "snapshot.flow_summary.foreign_net", "snapshot.macro.daily.us10y"], "confidence": "MED"}
```
### 브레드스 담당자
```text
{"agent_name": "BREADTH/TECHNICAL", "core_claims": ["코스피 20일 누적 +10.69%·5일 +1.03%로 반전 신호 없이 상승 추세를 유지하고, 코스닥(+1.70%)과 나스닥(+1.92%) 강세로 단기 지수 확산이 개선됨.", "그러나 시장폭 점수(-0.383)가 음수이고 코스피에서 외국인(-3,427억) 매도를 기관(+2,755억)이 방어하는 수급 괴리가 내부 확산의 질을 제약함.", "VIX(17.39)가 VIX3M(20.29) 아래로 안정됐으나 5일 평균 VIX(21.53)·20일 변동성(3.31)·5일 환율(+1.44%) 부담이 남아 중립 국면으로 판단함."], "korean_comment": "중기 상승 추세와 단기 변동성 완화는 긍정적이나, 음수 시장폭과 코스피 외국인 이탈·높은 5일 변동성으로 중립 유지.", "regime_tag": "NEUTRAL", "evidence_ids": ["snapshot.cumulative_context.note", "snapshot.cumulative_context.kospi_5d_cum_pct", "snapshot.cumulative_context.vix_5d_avg", "snapshot.cumulative_context.usdkrw_5d_change_pct", "snapshot.phase_two_signals.breadth_signal_score", "snapshot.markets.kr.kosdaq_pct", "snapshot.markets.us.nasdaq_pct", "snapshot.markets.volatility.vix", "snapshot.macro.daily.vix3m", "snapshot.korean_market_flow"], "confidence": "MED"}
```
### 유동성 담당자
```text
{"agent_name": "LIQUIDITY/POLICY", "core_claims": ["미국 10년물 금리(4.98%)·실질금리(2.84%)와 높은 PCE(3.84% YoY)가 매파 연준 경계와 강달러(DXY 106.27, 원/달러 5일 +1.44%)를 자극해 유동성을 제약함.", "일간 VIX(17.39) 하락과 안정된 HY OAS(3.71)·유동성 신호(+3.76)는 완화적이나, 5일 평균 VIX(21.53)가 높아 보수적 중립 대응이 타당함.", "한국 중기 경기 배경은 2026년 11월 CPI(+2.73% YoY)·10월 PPI(+7.21% YoY)의 맥락 확인이 필요하며, 10~11월 전월 대비 내수·심리 부진과 11월 수출금액지수(+105.62% YoY)가 상충함."], "korean_comment": "고금리·강달러와 5일 평균 VIX(21.53) 부담이 남아 있어, 신용스프레드 안정에도 위험선호 확대보다 보수적 중립이 적절합니다.", "regime_tag": "NEUTRAL", "evidence_ids": ["snapshot.macro.daily.us10y", "snapshot.macro.structural.real_rate", "snapshot.macro.monthly.pce_yoy", "snapshot.macro.daily.dxy", "snapshot.cumulative_context.usdkrw_5d_change_pct", "snapshot.macro.daily.vix", "snapshot.cumulative_context.vix_5d_avg", "snapshot.macro.structural.hy_oas", "snapshot.phase_two_signals.liquidity_signal_score", "snapshot.korea_macro_context"], "confidence": "MED"}
```