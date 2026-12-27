# 데일리 AI 투자위원회 리포트

- 시장 기준일: **2026-12-27**
- 생성 시각(UTC): `2026-12-27T00:58:05.417501+00:00`

## 1) 한눈에 보기
- **위원회 합의**: 기관 매수가 코스피 상승을 이끌었지만 코스닥 약세와 미국 고금리·강달러 부담이 이어져 보수적 중립 국면이다.
- **국면 투표**: NEUTRAL=7, RISK_ON=0, RISK_OFF=0
- **다수 국면**: NEUTRAL

## 2) 운영 가이드
- [OpsGuidanceLevel.OK/유지] 중립 기조를 유지하며 다음 거래일 기관 매수의 지속성과 코스닥 동반 강세 여부를 확인한다.
- [OpsGuidanceLevel.CAUTION/주의] 미국 10년물 금리와 원·달러 환율이 함께 오를 때 외국인의 코스피 매도가 확대되는지 점검한다.
- [OpsGuidanceLevel.AVOID/회피] 코스피 하루 상승이나 인공지능 관련 헤드라인만으로 시장 전반의 강세를 전제한 추격 매수는 피한다.

## 3) 시장/매크로 스냅샷
- **국내 지수**: KOSPI +0.44% / KOSDAQ -0.45%
- **미국 지수**: S&P500 +0.71% / NASDAQ +0.63% / DOW +0.86%
- **환율/변동성**: USD/KRW 1335.21 (-0.02%) / VIX 14.8
- **시장 요약 노트**: KOSPI 0.44%, USD/KRW 1335.21. Headlines loaded. Flows loaded.
- **수급 요약**: 외국인 -3599억 / 기관 +14927억 / 개인 -11360억
- **일간 매크로**: 미10년 5.03% / 미2년 4.33% / 2-10 0.70%p / DXY 106.06
- **월간 매크로**: 실업률 4.00% / CPI YoY 3.73% / Core CPI YoY 2.93% / PMI n/a
- **분기/구조**: GDP QoQ 연율 4.30% / 기준금리 3.88% / 실질금리 2.86%

## 4) 위원회 핵심 포인트
- 12월 24일 기관은 코스피에서 15,421억원을 순매수했다. 코스피는 0.44% 올랐고 코스닥은 0.45% 하락해 상승세의 확산은 제한적이었다.
  ↳ 출처: `flow_data, market_data`
- 코스피는 5일 누적 0.077%, 20일 누적 1.879% 상승했다. VIX는 5일 평균을 밑돌았지만 원·달러 환율은 5일간 0.278% 올라 미국 금리와 달러 부담을 함께 봐야 한다.
  ↳ 출처: `cumulative_context, macro_daily, news`
- 한국의 10월 생산·소비와 11~12월 심리 지표는 전월 대비 약해졌지만 11월 수출금액지수는 전년 동월 대비 105.6244% 상승해 중기 경기 신호가 엇갈렸다.
  ↳ 출처: `korea_macro_context`

## 5) AI 에이전트 의견
### 매크로 담당자
- 한줄 요약: 코스피 20일 상승과 낮은 VIX에도 미국 고금리·고물가와 한국 월별 내수 둔화가 상충해 보수적 중립이 적절합니다.
- 국면 태그: NEUTRAL / 신뢰도: MED
- 핵심 주장: 일별 미 증시 강세와 코스피 20일 누적 +1.88%·VIX 14.82(5일 평균 15.99)에도, 미 10년물 5.03%·DXY 106.06·PCE 3.75%·NFP -6과 코스닥 5일 -3.81%·외국인 매도가 상충해 방향성 불확실성이 큽니다.
- 핵심 주장: 한국 월별 지표는 2026년 10월 전월 대비 선행(-0.4p)·동행(-0.4p)·전산업생산(-2.12%)·소매판매(-4.20%)와 2026년 12월 전월 대비 소비자심리(-1.1p)가 둔화돼 코스피 일별(+0.44%)·20일 반등과 상충합니다.
- 핵심 주장: 반면 2026년 11월 한국 수출금액지수는 전년 동월 대비 +105.62%로 내수·실업률(전월 대비 +0.1%p)과 엇갈리고, 같은 달 한국 CPI(+2.73%)·PPI(+6.56%, 전년 동월 대비)는 맥락 확인이 필요해 단정적 전망은 유보합니다.

### 수급 담당자
- 한줄 요약: 기관의 KOSPI 대규모 순매수가 외국인·개인 매도를 상쇄한 중립 수급 국면으로, 고금리·AI 경계 속 누적 흐름은 완만한 보합세입니다.
- 국면 태그: NEUTRAL / 신뢰도: MED
- 핵심 주장: 핵심키워드[고금리/연준·환율·반도체/AI·수출통제]: 전체(외-3,599·기+14,927·개-11,360억)는 기관 주도, 외인 매도는 KOSPI(-3,987억) 집중(KOSDAQ +388억). 원/달러·HY/IG(3.55/0.96) 안정 속 환율이탈보다 미10년(5.03%·기준3.88%)·AI 경계 비중조정·차익실현 추정.
- 핵심 주장: 개인은 KOSPI(-11,889억·기관+15,421억) 순매도이며, KOSDAQ(+529억·기관-494억)은 5일 -3.81% 하락 속 단기매수로 지속성 제한. KOSPI 5일 +0.08%·20일 +1.88%, 환율 5일 +0.28%, 미 VIX 14.82(5일 15.99)이나 국내 변동성 직접 판단 제한적 (VKOSPI 미제공).
- 핵심 주장: 중기 한국 거시는 26년10월 경기·생산(선행 -0.4p·전산업 -2.12% 전월비)·12월 소비심리(-1.1p) 부진과 11월 수출금액(+105.62% 전년비) 호조가 상충(물가 맥락 판단). 수급 합계는 일치하나 원/달러(1,335.21 vs 1,332.78)·미2년물(4.33 vs 4.85%) 불일치 및 미 PMI 미제공.

### 섹터 담당자
- 한줄 요약: 반도체/AI·금리 경계감과 KOSPI·KOSDAQ 차별화, 한국 생산·수출 지표 상충이 겹쳐 중립적 섹터 접근이 필요합니다.
- 국면 태그: NEUTRAL / 신뢰도: MED
- 핵심 주장: 헤드라인은 반도체/AI(거품 우려·미 수출통제·GPU 임대)와 미 10년물 금리(5.03%)·환율 변동성 키워드가 중심이나 개별 섹터 등락 데이터는 미제공 상태입니다.
- 핵심 주장: 일별·누적 흐름은 미국 기술주(NASDAQ +0.63%)와 KOSPI(+0.44%, 20일 +1.88%, 기관 순매수) 대비 KOSDAQ(-0.45%, 5일 -3.81%) 약세 및 시장 폭(-0.741) 둔화로 차별화가 큽니다.
- 핵심 주장: 중기 한국 거시 배경은 2026년 10월 전월 대비 제조업 가동률(-2.87%)·전산업생산(-2.12%)·소매판매(-4.20%) 둔화와 2026년 11월 전년 동월 대비 수출금액지수(+105.62%) 강세가 상충합니다.

### 리스크 담당자
- 한줄 요약: 변동성·신용·환율은 안정적이나 미 10년물 5%대 금리, 수급·폭 약화, 상충하는 한국 중기 지표를 감안해 중립 유지.
- 국면 태그: NEUTRAL / 신뢰도: MED
- 핵심 주장: VIX(14.82, 5일 평균 15.99), 하이일드 스프레드(3.55%), 원/달러(1335.21원)가 안정적이고 코스피 20일 누적 +1.88%·반전 신호 부재로 구체적 위험회피 근거는 부족함.
- 핵심 주장: 다만 미 10년물 금리(5.03%) 부담과 시장 폭 약화(브레드스 -0.741), 외국인 순매도(-3,599억)가 상존해 일방적 위험선호보다 중립적 리스크 관리가 타당함.
- 핵심 주장: 중기 한국 거시(일별 수급과 구분)는 2026년 10월 전월 대비 경기·생산·소비 둔화 및 11~12월 전월 대비 심리 하락이 부담이나, 11월 전년 동월 대비 수출금액지수(+105.6%) 강세와 물가(CPI +2.73%)가 상충해 단정 불가.

### 이익모멘텀 담당자
- 한줄 요약: 수출 호조와 내수·생산 둔화가 상충하고 실적 신호도 중립이어서 단기 뉴스보다 기업 가이던스 추세 확인이 필요합니다.
- 국면 태그: NEUTRAL / 신뢰도: MED
- 핵심 주장: 실적 신호 점수(0.0)가 중립이고 헤드라인도 AI 거품·미 수출통제 우려 중심이어서 구조적 실적 추정치 상·하향 근거가 부족하며, 코스피 20일 누적(+1.88%)·5일(+0.08%) 흐름도 완만한 관망세입니다.
- 핵심 주장: 중기 배경인 한국 수출금액지수(2026년 11월 전년 동월 대비 +105.62%)는 긍정적이나 전산업생산(-2.12%)·제조업 가동률(-2.87%)·소매판매(-4.20%)는 2026년 10월 전월 대비 둔화해 실적 신호가 상충합니다.
- 핵심 주장: 한국 생산자물가(2026년 11월 전년 동월 대비 +6.56%)는 원가·수요 맥락 확인이 필요하며, 미 국채 10년물 5.03%와 부진한 시장 폭(-0.741)·외국인 순매도 속 가이던스 확인이 우선입니다.

### 브레드스 담당자
- 한줄 요약: 변동성은 안정적이나 미국 대비 국내 코스닥 부진과 음의 브레드스(-0.741)가 지속돼 중립 국면입니다.
- 국면 태그: NEUTRAL / 신뢰도: MED
- 핵심 주장: 미국 증시는 S&P500 +0.71%, 나스닥 +0.63%, 다우 +0.86%로 고르게 상승했으나, 국내는 코스피 +0.44% 대비 코스닥 -0.45%로 지수 간 확산이 제한적이며 브레드스 점수(-0.741)도 약세를 보입니다.
- 핵심 주장: 누적 흐름에서 코스피는 20일 +1.88% 완만한 상승을 유지했으나 5일은 +0.08%로 둔화됐고 코스닥은 5일 -3.81%로 부진해 반전 신호 없이 대형주 쏠림이 이어지고 있습니다.
- 핵심 주장: VIX는 14.82로 5일 평균(15.99)과 VIX3M(18.71)을 밑도는 안정적 콘탱고 구조를 유지해 투매 국면은 아니나, 국내 시장 내부 확산 부재로 중립 국면으로 판단합니다.

### 유동성 담당자
- 한줄 요약: 고금리·강달러 부담과 낮은 변동성·안정적 신용여건이 상충해 보수적 중립 기조를 유지한다.
- 국면 태그: NEUTRAL / 신뢰도: MED
- 핵심 주장: 미국 10년물 금리 5.03%와 실질금리 2.86%, PCE 전년비 3.75%, 달러인덱스 106.06 등 긴축적 금리·강달러 부담이 위험선호 확장을 제약한다.
- 핵심 주장: 반면 VIX 14.82(5일 평균 15.99), 하이일드 스프레드 3.55%, 유동성 점수 5.47과 원/달러 5일 +0.28% 안정세는 급격한 유동성 경색을 부인한다.
- 핵심 주장: 중기 한국 거시는 2026년 10월 경기·생산·소비 전월비 둔화와 11월 수출금액지수 전년동월비 +105.62%가 상충하며, 11월 한국 CPI(+2.73%)·PPI(+6.56%) 전년동월비 상승도 방향만으로 단정하기 어렵다.

## 6) 에이전트 회의록(1라운드)
- 라운드: 1
- 지표 활용 체크: 7/7명이 수치형 지표 근거를 인용했습니다.
- 진행 메모: 오늘은 7명 중 6명이 숫자 지표를 직접 언급했습니다. 분위기는 급하게 베팅하기보다, 근거를 확인하고 천천히 가자는 쪽으로 모였습니다.
- [매크로 담당자] 저는 매크로 담당자 입장에서 '코스피 20일 상승과 낮은 VIX에도 미국 고금리·고물가와 한국 월별 내수 둔화가 상충해 보수적 중립이 적절합니다.' 의견을 유지합니다. 근거 숫자는 dxy=106.06입니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.korea_macro_context, snapshot.market_summary.note, snapshot.cumulative_context.kospi_20d_cum_pct, snapshot.cumulative_context.vix_5d_avg, snapshot.macro.daily.us10y, snapshot.macro.daily.dxy, snapshot.macro.monthly.pce_yoy, snapshot.macro.monthly.nfp_change
- [수급 담당자] 저는 수급 담당자 입장에서 '기관의 KOSPI 대규모 순매수가 외국인·개인 매도를 상쇄한 중립 수급 국면으로, 고금리·AI 경계 속 누적 흐름은 완만한 보합세입니다.' 의견을 유지합니다. 근거 숫자는 vix=14.8입니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.flow_summary.note, snapshot.korean_market_flow, snapshot.news_headlines, snapshot.markets.fx.usdkrw, snapshot.macro.daily.us10y, snapshot.macro.structural.fed_funds_rate, snapshot.macro.structural.hy_oas, snapshot.markets.volatility.vix
- [섹터 담당자] 저는 섹터 담당자 입장에서 '반도체/AI·금리 경계감과 KOSPI·KOSDAQ 차별화, 한국 생산·수출 지표 상충이 겹쳐 중립적 섹터 접근이 필요합니다.' 의견을 유지합니다. 근거 숫자는 institution_net=+14927억입니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.news_headlines, snapshot.sector_moves, snapshot.markets.us.nasdaq_pct, snapshot.markets.kr.kospi_pct, snapshot.markets.kr.kosdaq_pct, snapshot.cumulative_context.kospi_20d_cum_pct, snapshot.phase_two_signals.breadth_signal_score, snapshot.flow_summary.institution_net
- [리스크 담당자] 저는 리스크 담당자 입장에서 '변동성·신용·환율은 안정적이나 미 10년물 5%대 금리, 수급·폭 약화, 상충하는 한국 중기 지표를 감안해 중립 유지.' 의견을 유지합니다. 근거 숫자는 vix=14.8입니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.markets.volatility.vix, snapshot.cumulative_context.vix_5d_avg, snapshot.macro.structural.hy_oas, snapshot.macro.daily.us10y, snapshot.markets.fx.usdkrw, snapshot.cumulative_context.kospi_20d_cum_pct, snapshot.cumulative_context.reversal_signal, snapshot.phase_two_signals.breadth_signal_score
- [이익모멘텀 담당자] 저는 이익모멘텀 담당자 입장에서 '수출 호조와 내수·생산 둔화가 상충하고 실적 신호도 중립이어서 단기 뉴스보다 기업 가이던스 추세 확인이 필요합니다.' 의견을 유지합니다. 근거 숫자는 foreign_net=-3599억입니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.phase_two_signals.earnings_signal_score, snapshot.phase_two_signals.breadth_signal_score, snapshot.korea_macro_context, snapshot.news_headlines, snapshot.cumulative_context.kospi_5d_cum_pct, snapshot.cumulative_context.kospi_20d_cum_pct, snapshot.macro.daily.us10y, snapshot.flow_summary.foreign_net
- [브레드스 담당자] 저는 브레드스 담당자 입장에서 '변동성은 안정적이나 미국 대비 국내 코스닥 부진과 음의 브레드스(-0.741)가 지속돼 중립 국면입니다.' 의견을 유지합니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.markets.kr.kospi_pct, snapshot.markets.kr.kosdaq_pct, snapshot.markets.us.sp500_pct, snapshot.markets.us.nasdaq_pct, snapshot.phase_two_signals.breadth_signal_score, snapshot.cumulative_context.kospi_5d_cum_pct, snapshot.cumulative_context.kospi_20d_cum_pct, snapshot.cumulative_context.vix_5d_avg
- [유동성 담당자] 저는 유동성 담당자 입장에서 '고금리·강달러 부담과 낮은 변동성·안정적 신용여건이 상충해 보수적 중립 기조를 유지한다.' 의견을 유지합니다. 근거 숫자는 real_rate=2.86%, dxy=106.06입니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.macro.daily.us10y, snapshot.macro.structural.real_rate, snapshot.macro.daily.dxy, snapshot.macro.monthly.pce_yoy, snapshot.macro.daily.vix, snapshot.macro.structural.hy_oas, snapshot.cumulative_context.vix_5d_avg, snapshot.cumulative_context.usdkrw_5d_change_pct
- 라운드 결론: 의장 정리: 오늘 다수 의견은 중립입니다. 근거는 KOSPI +0.44%, USD/KRW 1335.21(-0.02%), VIX 14.8, 외국인 -3599억이고, 뉴스는 방향성이 엇갈려 단정하기 어렵습니다. 따라서 중립 비중을 유지하면서 확인된 시그널에서만 선별 대응합니다.

## 7) 이견 사항
- 기관 주도 상승의 지속성: 다수=위원 7명 모두 중립이다. 기관 매수가 코스피를 지지했으나 코스닥으로 상승세가 확산되지 않았다., 소수=별도 소수 의견은 없었다. 미국 주요 지수 동반 상승과 5일 평균을 밑돈 VIX는 하방 우려를 완화하는 신호다., 에이전트=[해당 없음]
  - 의미: 미국 증시 강세와 낮은 변동성에도 국내 수급이 코스피 기관 매수에 집중돼 중립 판단의 확신을 낮춘다.
- 수출 호조의 국내 경기 파급: 다수=매크로·이익모멘텀 담당자는 내수·생산과 심리 둔화를 함께 보고 경기와 실적 전망을 유보했다., 소수=별도 소수 의견은 없었다. 11월 수출금액지수 상승은 국내 경기 약세를 일부 상쇄하는 근거다., 에이전트=[해당 없음]
  - 의미: 수출금액지수와 내수 지표가 엇갈려 기업 실적 전망의 개선 여부를 추가로 확인해야 한다.

## 8) AI 원문 응답 (디버깅/검토용)
### 매크로 담당자
```text
{"agent_name": "MACRO", "core_claims": ["일별 미 증시 강세와 코스피 20일 누적 +1.88%·VIX 14.82(5일 평균 15.99)에도, 미 10년물 5.03%·DXY 106.06·PCE 3.75%·NFP -6과 코스닥 5일 -3.81%·외국인 매도가 상충해 방향성 불확실성이 큽니다.", "한국 월별 지표는 2026년 10월 전월 대비 선행(-0.4p)·동행(-0.4p)·전산업생산(-2.12%)·소매판매(-4.20%)와 2026년 12월 전월 대비 소비자심리(-1.1p)가 둔화돼 코스피 일별(+0.44%)·20일 반등과 상충합니다.", "반면 2026년 11월 한국 수출금액지수는 전년 동월 대비 +105.62%로 내수·실업률(전월 대비 +0.1%p)과 엇갈리고, 같은 달 한국 CPI(+2.73%)·PPI(+6.56%, 전년 동월 대비)는 맥락 확인이 필요해 단정적 전망은 유보합니다."], "korean_comment": "코스피 20일 상승과 낮은 VIX에도 미국 고금리·고물가와 한국 월별 내수 둔화가 상충해 보수적 중립이 적절합니다.", "regime_tag": "NEUTRAL", "evidence_ids": ["snapshot.korea_macro_context", "snapshot.market_summary.note", "snapshot.cumulative_context.kospi_20d_cum_pct", "snapshot.cumulative_context.vix_5d_avg", "snapshot.macro.daily.us10y", "snapshot.macro.daily.dxy", "snapshot.macro.monthly.pce_yoy", "snapshot.macro.monthly.nfp_change", "snapshot.flow_summary.foreign_net", "snapshot.markets.us.sp500_pct"], "confidence": "MED"}
```
### 수급 담당자
```text
{"agent_name": "FLOW", "core_claims": ["핵심키워드[고금리/연준·환율·반도체/AI·수출통제]: 전체(외-3,599·기+14,927·개-11,360억)는 기관 주도, 외인 매도는 KOSPI(-3,987억) 집중(KOSDAQ +388억). 원/달러·HY/IG(3.55/0.96) 안정 속 환율이탈보다 미10년(5.03%·기준3.88%)·AI 경계 비중조정·차익실현 추정.", "개인은 KOSPI(-11,889억·기관+15,421억) 순매도이며, KOSDAQ(+529억·기관-494억)은 5일 -3.81% 하락 속 단기매수로 지속성 제한. KOSPI 5일 +0.08%·20일 +1.88%, 환율 5일 +0.28%, 미 VIX 14.82(5일 15.99)이나 국내 변동성 직접 판단 제한적 (VKOSPI 미제공).", "중기 한국 거시는 26년10월 경기·생산(선행 -0.4p·전산업 -2.12% 전월비)·12월 소비심리(-1.1p) 부진과 11월 수출금액(+105.62% 전년비) 호조가 상충(물가 맥락 판단). 수급 합계는 일치하나 원/달러(1,335.21 vs 1,332.78)·미2년물(4.33 vs 4.85%) 불일치 및 미 PMI 미제공."], "korean_comment": "기관의 KOSPI 대규모 순매수가 외국인·개인 매도를 상쇄한 중립 수급 국면으로, 고금리·AI 경계 속 누적 흐름은 완만한 보합세입니다.", "regime_tag": "NEUTRAL", "evidence_ids": ["snapshot.flow_summary.note", "snapshot.korean_market_flow", "snapshot.news_headlines", "snapshot.markets.fx.usdkrw", "snapshot.macro.daily.us10y", "snapshot.macro.structural.fed_funds_rate", "snapshot.macro.structural.hy_oas", "snapshot.markets.volatility.vix", "snapshot.cumulative_context.note", "snapshot.korea_macro_context"], "confidence": "MED"}
```
### 섹터 담당자
```text
{"agent_name": "SECTOR", "core_claims": ["헤드라인은 반도체/AI(거품 우려·미 수출통제·GPU 임대)와 미 10년물 금리(5.03%)·환율 변동성 키워드가 중심이나 개별 섹터 등락 데이터는 미제공 상태입니다.", "일별·누적 흐름은 미국 기술주(NASDAQ +0.63%)와 KOSPI(+0.44%, 20일 +1.88%, 기관 순매수) 대비 KOSDAQ(-0.45%, 5일 -3.81%) 약세 및 시장 폭(-0.741) 둔화로 차별화가 큽니다.", "중기 한국 거시 배경은 2026년 10월 전월 대비 제조업 가동률(-2.87%)·전산업생산(-2.12%)·소매판매(-4.20%) 둔화와 2026년 11월 전년 동월 대비 수출금액지수(+105.62%) 강세가 상충합니다."], "korean_comment": "반도체/AI·금리 경계감과 KOSPI·KOSDAQ 차별화, 한국 생산·수출 지표 상충이 겹쳐 중립적 섹터 접근이 필요합니다.", "regime_tag": "NEUTRAL", "evidence_ids": ["snapshot.news_headlines", "snapshot.sector_moves", "snapshot.markets.us.nasdaq_pct", "snapshot.markets.kr.kospi_pct", "snapshot.markets.kr.kosdaq_pct", "snapshot.cumulative_context.kospi_20d_cum_pct", "snapshot.phase_two_signals.breadth_signal_score", "snapshot.flow_summary.institution_net", "snapshot.macro.daily.us10y", "snapshot.korea_macro_context"], "confidence": "MED"}
```
### 리스크 담당자
```text
{"agent_name": "RISK", "core_claims": ["VIX(14.82, 5일 평균 15.99), 하이일드 스프레드(3.55%), 원/달러(1335.21원)가 안정적이고 코스피 20일 누적 +1.88%·반전 신호 부재로 구체적 위험회피 근거는 부족함.", "다만 미 10년물 금리(5.03%) 부담과 시장 폭 약화(브레드스 -0.741), 외국인 순매도(-3,599억)가 상존해 일방적 위험선호보다 중립적 리스크 관리가 타당함.", "중기 한국 거시(일별 수급과 구분)는 2026년 10월 전월 대비 경기·생산·소비 둔화 및 11~12월 전월 대비 심리 하락이 부담이나, 11월 전년 동월 대비 수출금액지수(+105.6%) 강세와 물가(CPI +2.73%)가 상충해 단정 불가."], "korean_comment": "변동성·신용·환율은 안정적이나 미 10년물 5%대 금리, 수급·폭 약화, 상충하는 한국 중기 지표를 감안해 중립 유지.", "regime_tag": "NEUTRAL", "evidence_ids": ["snapshot.markets.volatility.vix", "snapshot.cumulative_context.vix_5d_avg", "snapshot.macro.structural.hy_oas", "snapshot.macro.daily.us10y", "snapshot.markets.fx.usdkrw", "snapshot.cumulative_context.kospi_20d_cum_pct", "snapshot.cumulative_context.reversal_signal", "snapshot.phase_two_signals.breadth_signal_score", "snapshot.flow_summary.foreign_net", "snapshot.korea_macro_context"], "confidence": "MED"}
```
### 이익모멘텀 담당자
```text
{"agent_name": "EARNINGS-REVISION", "core_claims": ["실적 신호 점수(0.0)가 중립이고 헤드라인도 AI 거품·미 수출통제 우려 중심이어서 구조적 실적 추정치 상·하향 근거가 부족하며, 코스피 20일 누적(+1.88%)·5일(+0.08%) 흐름도 완만한 관망세입니다.", "중기 배경인 한국 수출금액지수(2026년 11월 전년 동월 대비 +105.62%)는 긍정적이나 전산업생산(-2.12%)·제조업 가동률(-2.87%)·소매판매(-4.20%)는 2026년 10월 전월 대비 둔화해 실적 신호가 상충합니다.", "한국 생산자물가(2026년 11월 전년 동월 대비 +6.56%)는 원가·수요 맥락 확인이 필요하며, 미 국채 10년물 5.03%와 부진한 시장 폭(-0.741)·외국인 순매도 속 가이던스 확인이 우선입니다."], "korean_comment": "수출 호조와 내수·생산 둔화가 상충하고 실적 신호도 중립이어서 단기 뉴스보다 기업 가이던스 추세 확인이 필요합니다.", "regime_tag": "NEUTRAL", "evidence_ids": ["snapshot.phase_two_signals.earnings_signal_score", "snapshot.phase_two_signals.breadth_signal_score", "snapshot.korea_macro_context", "snapshot.news_headlines", "snapshot.cumulative_context.kospi_5d_cum_pct", "snapshot.cumulative_context.kospi_20d_cum_pct", "snapshot.macro.daily.us10y", "snapshot.flow_summary.foreign_net"], "confidence": "MED"}
```
### 브레드스 담당자
```text
{"agent_name": "BREADTH/TECHNICAL", "core_claims": ["미국 증시는 S&P500 +0.71%, 나스닥 +0.63%, 다우 +0.86%로 고르게 상승했으나, 국내는 코스피 +0.44% 대비 코스닥 -0.45%로 지수 간 확산이 제한적이며 브레드스 점수(-0.741)도 약세를 보입니다.", "누적 흐름에서 코스피는 20일 +1.88% 완만한 상승을 유지했으나 5일은 +0.08%로 둔화됐고 코스닥은 5일 -3.81%로 부진해 반전 신호 없이 대형주 쏠림이 이어지고 있습니다.", "VIX는 14.82로 5일 평균(15.99)과 VIX3M(18.71)을 밑도는 안정적 콘탱고 구조를 유지해 투매 국면은 아니나, 국내 시장 내부 확산 부재로 중립 국면으로 판단합니다."], "korean_comment": "변동성은 안정적이나 미국 대비 국내 코스닥 부진과 음의 브레드스(-0.741)가 지속돼 중립 국면입니다.", "regime_tag": "NEUTRAL", "evidence_ids": ["snapshot.markets.kr.kospi_pct", "snapshot.markets.kr.kosdaq_pct", "snapshot.markets.us.sp500_pct", "snapshot.markets.us.nasdaq_pct", "snapshot.phase_two_signals.breadth_signal_score", "snapshot.cumulative_context.kospi_5d_cum_pct", "snapshot.cumulative_context.kospi_20d_cum_pct", "snapshot.cumulative_context.vix_5d_avg", "snapshot.markets.volatility.vix", "snapshot.macro.daily.vix3m"], "confidence": "MED"}
```
### 유동성 담당자
```text
{"agent_name": "LIQUIDITY/POLICY", "core_claims": ["미국 10년물 금리 5.03%와 실질금리 2.86%, PCE 전년비 3.75%, 달러인덱스 106.06 등 긴축적 금리·강달러 부담이 위험선호 확장을 제약한다.", "반면 VIX 14.82(5일 평균 15.99), 하이일드 스프레드 3.55%, 유동성 점수 5.47과 원/달러 5일 +0.28% 안정세는 급격한 유동성 경색을 부인한다.", "중기 한국 거시는 2026년 10월 경기·생산·소비 전월비 둔화와 11월 수출금액지수 전년동월비 +105.62%가 상충하며, 11월 한국 CPI(+2.73%)·PPI(+6.56%) 전년동월비 상승도 방향만으로 단정하기 어렵다."], "korean_comment": "고금리·강달러 부담과 낮은 변동성·안정적 신용여건이 상충해 보수적 중립 기조를 유지한다.", "regime_tag": "NEUTRAL", "evidence_ids": ["snapshot.macro.daily.us10y", "snapshot.macro.structural.real_rate", "snapshot.macro.daily.dxy", "snapshot.macro.monthly.pce_yoy", "snapshot.macro.daily.vix", "snapshot.macro.structural.hy_oas", "snapshot.cumulative_context.vix_5d_avg", "snapshot.cumulative_context.usdkrw_5d_change_pct", "snapshot.phase_two_signals.liquidity_signal_score", "snapshot.korea_macro_context"], "confidence": "MED"}
```