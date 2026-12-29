# 데일리 AI 투자위원회 리포트

- 시장 기준일: **2026-12-29**
- 생성 시각(UTC): `2026-12-29T00:58:03.776689+00:00`

## 1) 한눈에 보기
- **위원회 합의**: 개인이 코스피 기관 매도를 흡수하고 외국인이 코스닥에 집중한 동반 반등으로, 원·달러 하락과 낮은 미국 변동성에도 수급과 20일 흐름을 감안해 중립을 유지한다.
- **국면 투표**: NEUTRAL=7, RISK_ON=0, RISK_OFF=0
- **다수 국면**: NEUTRAL

## 2) 운영 가이드
- [OpsGuidanceLevel.OK/유지] 코스피 외국인·기관 수급과 20일 누적 수익률을 함께 점검한다.
- [OpsGuidanceLevel.CAUTION/주의] 원·달러 5일 흐름, 미국 장기금리와 반도체 규제 후속 보도를 확인한다.
- [OpsGuidanceLevel.AVOID/회피] 하루 지수 상승이나 양 시장 합산 외국인 순매수만 근거로 한 추격 매수는 피한다.

## 3) 시장/매크로 스냅샷
- **국내 지수**: KOSPI +1.42% / KOSDAQ +1.10%
- **미국 지수**: S&P500 -0.16% / NASDAQ -0.38% / DOW -0.11%
- **환율/변동성**: USD/KRW 1338.60 (-0.19%) / VIX 15.4
- **시장 요약 노트**: KOSPI 1.42%, USD/KRW 1338.60. Headlines loaded. Flows loaded.
- **수급 요약**: 외국인 +425억 / 기관 -2073억 / 개인 +1905억
- **일간 매크로**: 미10년 5.04% / 미2년 4.31% / 2-10 0.73%p / DXY 106.42
- **월간 매크로**: 실업률 4.00% / CPI YoY 3.73% / Core CPI YoY 2.93% / PMI n/a
- **분기/구조**: GDP QoQ 연율 4.30% / 기준금리 3.88% / 실질금리 2.87%

## 4) 위원회 핵심 포인트
- 코스피 +1.42%, 코스닥 +1.10%로 동반 상승했으나 코스피 5일 누적 +1.217%와 20일 누적 -0.406%가 엇갈렸고 반전 신호는 없었다.
  ↳ 출처: `CORE_SIGNALS`
- 기관은 양 시장에서 총 2,073억원을 순매도했다. 코스피는 개인 순매수 2,040억원, 코스닥은 외국인 순매수 511억원이 수급을 주도했다.
  ↳ 출처: `CORE_SIGNALS, korean_market_flow_breakdown`
- 당일 원·달러 하락에도 5일 누적 환율은 상승했다. 미국 10년물 5.04%와 나스닥 약세, 한국 월별 내수·심리 둔화는 반등의 지속성을 낮춰 보는 근거다.
  ↳ 출처: `CORE_SIGNALS, SUPPORTING_SIGNALS, korea_macro_context, news_digest`

## 5) AI 에이전트 의견
### 매크로 담당자
- 한줄 요약: 미국 고금리·물가 부담과 한국 내수·심리 둔화가 일별 반등·낮은 변동성과 상충해 보수적 중립 대응이 적절합니다.
- 국면 태그: NEUTRAL / 신뢰도: MED
- 핵심 주장: 미국 10년물 국채금리(5.04%)·달러지수(106.42)·소비자물가(전년비 3.73%)와 비농업고용(-6) 부진이 부담이나 변동성지수(15.43)·하이일드 스프레드(3.53)는 안정적이어서 거시 신호가 혼재됩니다.
- 핵심 주장: 한국 월별 지표는 2026년 10월 선행·동행지수(전월비 -0.4p)·생산·소비 및 12월 심리(전월비 하락)가 둔화돼 일별 코스피(+1.42%)·11월 수출금액지수(전년비 +105.6%)와 상충하며, 11월 물가도 맥락 확인이 필요합니다.
- 핵심 주장: 코스피는 5일 누적 +1.22%이나 20일 누적 -0.41%로 추세 반전이 미확인됐고, 미국 증시 약세와 연준 독립성·지정학 불확실성까지 겹쳐 보수적 중립 관점이 타당합니다.

### 수급 담당자
- 한줄 요약: KOSPI 개인 흡수·기관 매도와 KOSDAQ 외국인 유입이 엇갈린 중립 수급 장세로, 고금리·규제 속 추세 전환은 미확인이다.
- 국면 태그: NEUTRAL / 신뢰도: MED
- 핵심 주장: 핵심 키워드는 연준/금리·반도체/AI·지정학/관세다. 전체 외국인 +425억은 KOSDAQ(+511억) 집중 유입이며 KOSPI(-86억)는 원/달러 1338.60원(-0.19%) 속 환율 이탈보다 5일 반등(+1.22%)·규제 부담에 따른 소폭 비중조절이다.
- 핵심 주장: 전체 기관 -2,073억(KOSPI -1,877·KOSDAQ -196) 매도를 개인 +1,905억(KOSPI +2,040·KOSDAQ -135)이 흡수했으나, 미10년 5.04%·기준금리 3.88%·실질금리 2.87% 부담과 신용스프레드 안정(HY 3.53·IG 0.96)이 혼재해 펀더멘털보다 단기 추격 성격이 커 지속성은 제한적이다.
- 핵심 주장: KOSPI 20일 -0.41%·환율 5일 +0.17%로 추세 전환은 미확인이며 VIX(15.43·5일 15.98)는 미국 지표라 국내 변동성 직접 판단 제한적 (VKOSPI 미제공)이다. 중기 한국지표는 26.10월 경기·생산 전월비 약세와 26.11월 수출금액지수 전년비 +105.6%가 상충하며 환율·US2Y 불일치도 유의한다.

### 섹터 담당자
- 한줄 요약: 반도체·전기차 정책 부담과 국내 생산·심리 둔화, 수출 호조·단기 반등이 교차해 섹터 중립 관점이 적절합니다.
- 국면 태그: NEUTRAL / 신뢰도: MED
- 핵심 주장: 핵심 키워드는 반도체/AI(미중 규제·엔비디아 의존), 전기차(중국 공세·관세), 금리·지정학이며, 일별 코스피(+1.42%) 반등에도 20일 누적(-0.41%)과 나스닥(-0.38%) 약세가 혼조를 보입니다.
- 핵심 주장: 섹터별 등락 지표가 부재(n/a)한 가운데 미 10년물 금리(5.04%)와 기관 순매도(-2073억) 부담이 외국인 코스닥 순매수(+511억) 및 낮은 VIX(15.43)와 상충해 중립 신호가 우세합니다.
- 핵심 주장: 중기 한국 경기 배경은 2026년 10월 전산업생산(전월비 -2.12%)·제조업 가동률(전월비 -2.87%), 2026년 12월 경제심리(전월비 -2.2p) 둔화와 2026년 11월 수출금액지수(전년 동월비 +105.62%) 호조가 상충합니다.

### 리스크 담당자
- 한줄 요약: 변동성·신용지표는 안정적이나 미 고금리·지정학 변수와 상충하는 국내 중기 지표를 고려해 중립 유지가 타당함.
- 국면 태그: NEUTRAL / 신뢰도: MED
- 핵심 주장: VIX 15.43(5일 평균 15.98), 하이일드 스프레드 3.53%, 원/달러 -0.19%로 시장 스트레스가 낮고 코스피 20일 누적 -0.41%·반전 신호 부재로 위험회피 전환 근거가 부족함.
- 핵심 주장: 다만 미국 10년물 금리 5.04%와 미국 비농업고용 -6.0, 연준 독립성 논란·미중 반도체 규제·쿠바 공습 보도가 잠재 하방 리스크로 작용해 적극적 위험선호도 경계해야 함.
- 핵심 주장: 중기 국내 배경은 2026년 10월 경기·생산·소비와 12월 심리가 전월 대비 둔화된 반면 11월 수출금액지수가 전년 동월 대비 105.6% 급증해 신호가 상충하며 일별 수급과 구분해 해석해야 함.

### 이익모멘텀 담당자
- 한줄 요약: 실적 신호는 중립이며, 단기 반도체·지정학 노이즈와 상충하는 한국 수출·내수 배경 속 기업 가이던스 확인이 필요합니다.
- 국면 태그: NEUTRAL / 신뢰도: MED
- 핵심 주장: 실적 신호 점수(0.0)가 중립이며 코스피 1일(+1.42%) 반등에도 20일 누적(-0.41%, 반전 없음)이 부진해, 미중 반도체 규제·지정학 헤드라인을 추세적 실적 하향으로 단정하기 어렵습니다.
- 핵심 주장: 중기 한국 배경은 2026년 11월 수출금액지수(전년 동월 대비 +105.6%) 급증과 2026년 10월 전산업생산(-2.1%)·가동률(-2.9%)·소매판매(-4.2%) 및 12월 심리 전월 대비 둔화가 상충합니다.
- 핵심 주장: 한국 2026년 11월 생산자물가(전년 동월 대비 +6.6%)는 비용·수요 요인이 혼재해 마진 영향을 단정하기 어렵고, 미국 10년물 금리(5.04%)·물가 부담 속 실제 기업 가이던스 확인이 필요합니다.

### 브레드스 담당자
- 한줄 요약: 국내 지수 반등과 낮은 VIX에도 20일 누적 약보합·코스피 수급 편중·미 증시 약세가 맞물려 중립 박스권으로 판단합니다.
- 국면 태그: NEUTRAL / 신뢰도: MED
- 핵심 주장: 코스피(+1.42%)·코스닥(+1.10%)이 동반 반등했으나 미국 나스닥(-0.38%)·S&P500(-0.16%)은 약세였고, 코스피 20일 누적(-0.41%)·반전신호 부재(false)를 감안하면 추세 전환보다 박스권 등락 국면입니다.
- 핵심 주장: VIX(15.43, 5일 평균 15.98)와 VIX3M(18.25)은 변동성 안정을 시사하나, 코스피 상승이 개인 순매수(+2040억) 중심이고 기관(-1877억)·외국인(-86억) 매도와 섹터 데이터 부재로 확산 질은 제한적입니다.
- 핵심 주장: 일별 수급과 별개인 한국 중기 배경은 2026년 10월 선행·동행지수(전월 대비 각 -0.4p)·전산업생산(전월비 -2.12%)과 12월 심리(전월 대비) 둔화가 11월 수출금액지수(전년동월비 +105.62%) 강세와 상충합니다.

### 유동성 담당자
- 한줄 요약: 고금리·강달러 및 정책 불확실성과 저변동성·안정적 신용여건이 맞서며 보수적 중립 유동성 국면이 이어진다.
- 국면 태그: NEUTRAL / 신뢰도: MED
- 핵심 주장: 미국 10년물 국채금리(5.04%)와 실질금리(2.87%), 달러인덱스(106.42)가 높은 수준이고 미국 CPI(3.73%) 및 연준 독립성 논란이 겹쳐 정책·금리발 유동성 제약이 지속된다.
- 핵심 주장: 반면 VIX(15.43, 5일 평균 15.98)와 VIX3M(18.25) 콘탱고, 안정적 신용스프레드(HY OAS 3.53), 유동성 점수(3.861)는 위험선호를 지지해 5일 환율(+0.17%)과 혼조를 보인다.
- 핵심 주장: 중기 배경인 한국 월별 지표는 2026년 10월 경기·생산·소비(전월차·전월비)와 12월 심리(전월차)가 부진하나 11월 수출금액지수(전년동월비 +105.62%)가 개선됐고 11월 물가는 맥락 점검이 필요하다.

## 6) 에이전트 회의록(1라운드)
- 라운드: 1
- 지표 활용 체크: 7/7명이 수치형 지표 근거를 인용했습니다.
- 진행 메모: 오늘은 7명 중 6명이 숫자 지표를 직접 언급했습니다. 분위기는 급하게 베팅하기보다, 근거를 확인하고 천천히 가자는 쪽으로 모였습니다.
- [매크로 담당자] 저는 매크로 담당자 입장에서 '미국 고금리·물가 부담과 한국 내수·심리 둔화가 일별 반등·낮은 변동성과 상충해 보수적 중립 대응이 적절합니다.' 의견을 유지합니다. 근거 숫자는 kospi_change_pct=+1.42%, dxy=106.42입니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.korea_macro_context, snapshot.market_summary.kospi_change_pct, snapshot.macro.daily.us10y, snapshot.macro.daily.dxy, snapshot.macro.daily.vix, snapshot.macro.monthly.cpi_yoy, snapshot.macro.monthly.nfp_change, snapshot.macro.structural.hy_oas
- [수급 담당자] 저는 수급 담당자 입장에서 'KOSPI 개인 흡수·기관 매도와 KOSDAQ 외국인 유입이 엇갈린 중립 수급 장세로, 고금리·규제 속 추세 전환은 미확인이다.' 의견을 유지합니다. 근거 숫자는 vix=15.4입니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.flow_summary.note, snapshot.korean_market_flow, snapshot.news_headlines, snapshot.markets.fx.usdkrw, snapshot.macro.daily.us10y, snapshot.macro.structural.hy_oas, snapshot.markets.volatility.vix, snapshot.cumulative_context.kospi_5d_cum_pct
- [섹터 담당자] 저는 섹터 담당자 입장에서 '반도체·전기차 정책 부담과 국내 생산·심리 둔화, 수출 호조·단기 반등이 교차해 섹터 중립 관점이 적절합니다.' 의견을 유지합니다. 근거 숫자는 institution_net=-2073억입니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.news_headlines, snapshot.sector_moves, snapshot.markets.kr.kospi_pct, snapshot.markets.us.nasdaq_pct, snapshot.cumulative_context.kospi_20d_cum_pct, snapshot.flow_summary.institution_net, snapshot.korean_market_flow, snapshot.macro.daily.us10y
- [리스크 담당자] 저는 리스크 담당자 입장에서 '변동성·신용지표는 안정적이나 미 고금리·지정학 변수와 상충하는 국내 중기 지표를 고려해 중립 유지가 타당함.' 의견을 유지합니다. 근거 숫자는 vix=15.4입니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.markets.volatility.vix, snapshot.cumulative_context.vix_5d_avg, snapshot.macro.structural.hy_oas, snapshot.markets.fx.usdkrw_pct, snapshot.cumulative_context.kospi_20d_cum_pct, snapshot.cumulative_context.reversal_signal, snapshot.macro.daily.us10y, snapshot.macro.monthly.nfp_change
- [이익모멘텀 담당자] 저는 이익모멘텀 담당자 입장에서 '실적 신호는 중립이며, 단기 반도체·지정학 노이즈와 상충하는 한국 수출·내수 배경 속 기업 가이던스 확인이 필요합니다.' 의견을 유지합니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.phase_two_signals.earnings_signal_score, snapshot.korea_macro_context, snapshot.news_headlines, snapshot.markets.kr.kospi_pct, snapshot.cumulative_context.kospi_20d_cum_pct, snapshot.cumulative_context.reversal_signal, snapshot.macro.daily.us10y, snapshot.macro.monthly.cpi_yoy
- [브레드스 담당자] 저는 브레드스 담당자 입장에서 '국내 지수 반등과 낮은 VIX에도 20일 누적 약보합·코스피 수급 편중·미 증시 약세가 맞물려 중립 박스권으로 판단합니다.' 의견을 유지합니다. 근거 숫자는 vix=15.4입니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.markets.kr.kospi_pct, snapshot.markets.kr.kosdaq_pct, snapshot.markets.us.nasdaq_pct, snapshot.cumulative_context.kospi_5d_cum_pct, snapshot.cumulative_context.kospi_20d_cum_pct, snapshot.cumulative_context.reversal_signal, snapshot.korean_market_flow, snapshot.markets.volatility.vix
- [유동성 담당자] 저는 유동성 담당자 입장에서 '고금리·강달러 및 정책 불확실성과 저변동성·안정적 신용여건이 맞서며 보수적 중립 유동성 국면이 이어진다.' 의견을 유지합니다. 근거 숫자는 real_rate=2.87%, dxy=106.42입니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.macro.daily.us10y, snapshot.macro.structural.real_rate, snapshot.macro.daily.dxy, snapshot.macro.monthly.cpi_yoy, snapshot.news_headlines, snapshot.cumulative_context.vix_5d_avg, snapshot.macro.structural.hy_oas, snapshot.phase_two_signals.liquidity_signal_score
- 라운드 결론: 의장 정리: 오늘 다수 의견은 중립입니다. 근거는 KOSPI +1.42%, USD/KRW 1338.60(-0.19%), VIX 15.4, 외국인 +425억이고, 뉴스는 금리·변동성·지정학 이슈 중심의 경계 톤입니다. 따라서 중립 비중을 유지하면서 확인된 시그널에서만 선별 대응합니다.

## 7) 이견 사항
- 동반 반등의 지속성: 다수=담당자 7명은 중립에 동의했다. 수급 담당자는 시장별 매수 주체 차이를, 시장 폭 담당자는 20일 약세와 코스피 수급 편중을 강조했다., 소수=당일 환율 하락과 5일 평균을 밑도는 미국 변동성지수는 단기 위험선호 개선을 뒷받침한다., 에이전트=[해당 없음]
  - 의미: 의견 차이는 지표 간에 있다. 코스피 외국인·기관 수급이 함께 개선되는지에 따라 반등 해석이 달라진다.

## 8) AI 원문 응답 (디버깅/검토용)
### 매크로 담당자
```text
{"agent_name": "MACRO", "core_claims": ["미국 10년물 국채금리(5.04%)·달러지수(106.42)·소비자물가(전년비 3.73%)와 비농업고용(-6) 부진이 부담이나 변동성지수(15.43)·하이일드 스프레드(3.53)는 안정적이어서 거시 신호가 혼재됩니다.", "한국 월별 지표는 2026년 10월 선행·동행지수(전월비 -0.4p)·생산·소비 및 12월 심리(전월비 하락)가 둔화돼 일별 코스피(+1.42%)·11월 수출금액지수(전년비 +105.6%)와 상충하며, 11월 물가도 맥락 확인이 필요합니다.", "코스피는 5일 누적 +1.22%이나 20일 누적 -0.41%로 추세 반전이 미확인됐고, 미국 증시 약세와 연준 독립성·지정학 불확실성까지 겹쳐 보수적 중립 관점이 타당합니다."], "korean_comment": "미국 고금리·물가 부담과 한국 내수·심리 둔화가 일별 반등·낮은 변동성과 상충해 보수적 중립 대응이 적절합니다.", "regime_tag": "NEUTRAL", "evidence_ids": ["snapshot.korea_macro_context", "snapshot.market_summary.kospi_change_pct", "snapshot.macro.daily.us10y", "snapshot.macro.daily.dxy", "snapshot.macro.daily.vix", "snapshot.macro.monthly.cpi_yoy", "snapshot.macro.monthly.nfp_change", "snapshot.macro.structural.hy_oas", "snapshot.cumulative_context.kospi_20d_cum_pct", "snapshot.news_headlines"], "confidence": "MED"}
```
### 수급 담당자
```text
{"agent_name": "FLOW", "core_claims": ["핵심 키워드는 연준/금리·반도체/AI·지정학/관세다. 전체 외국인 +425억은 KOSDAQ(+511억) 집중 유입이며 KOSPI(-86억)는 원/달러 1338.60원(-0.19%) 속 환율 이탈보다 5일 반등(+1.22%)·규제 부담에 따른 소폭 비중조절이다.", "전체 기관 -2,073억(KOSPI -1,877·KOSDAQ -196) 매도를 개인 +1,905억(KOSPI +2,040·KOSDAQ -135)이 흡수했으나, 미10년 5.04%·기준금리 3.88%·실질금리 2.87% 부담과 신용스프레드 안정(HY 3.53·IG 0.96)이 혼재해 펀더멘털보다 단기 추격 성격이 커 지속성은 제한적이다.", "KOSPI 20일 -0.41%·환율 5일 +0.17%로 추세 전환은 미확인이며 VIX(15.43·5일 15.98)는 미국 지표라 국내 변동성 직접 판단 제한적 (VKOSPI 미제공)이다. 중기 한국지표는 26.10월 경기·생산 전월비 약세와 26.11월 수출금액지수 전년비 +105.6%가 상충하며 환율·US2Y 불일치도 유의한다."], "korean_comment": "KOSPI 개인 흡수·기관 매도와 KOSDAQ 외국인 유입이 엇갈린 중립 수급 장세로, 고금리·규제 속 추세 전환은 미확인이다.", "regime_tag": "NEUTRAL", "evidence_ids": ["snapshot.flow_summary.note", "snapshot.korean_market_flow", "snapshot.news_headlines", "snapshot.markets.fx.usdkrw", "snapshot.macro.daily.us10y", "snapshot.macro.structural.hy_oas", "snapshot.markets.volatility.vix", "snapshot.cumulative_context.kospi_5d_cum_pct", "snapshot.cumulative_context.kospi_20d_cum_pct", "snapshot.korea_macro_context"], "confidence": "MED"}
```
### 섹터 담당자
```text
{"agent_name": "SECTOR", "core_claims": ["핵심 키워드는 반도체/AI(미중 규제·엔비디아 의존), 전기차(중국 공세·관세), 금리·지정학이며, 일별 코스피(+1.42%) 반등에도 20일 누적(-0.41%)과 나스닥(-0.38%) 약세가 혼조를 보입니다.", "섹터별 등락 지표가 부재(n/a)한 가운데 미 10년물 금리(5.04%)와 기관 순매도(-2073억) 부담이 외국인 코스닥 순매수(+511억) 및 낮은 VIX(15.43)와 상충해 중립 신호가 우세합니다.", "중기 한국 경기 배경은 2026년 10월 전산업생산(전월비 -2.12%)·제조업 가동률(전월비 -2.87%), 2026년 12월 경제심리(전월비 -2.2p) 둔화와 2026년 11월 수출금액지수(전년 동월비 +105.62%) 호조가 상충합니다."], "korean_comment": "반도체·전기차 정책 부담과 국내 생산·심리 둔화, 수출 호조·단기 반등이 교차해 섹터 중립 관점이 적절합니다.", "regime_tag": "NEUTRAL", "evidence_ids": ["snapshot.news_headlines", "snapshot.sector_moves", "snapshot.markets.kr.kospi_pct", "snapshot.markets.us.nasdaq_pct", "snapshot.cumulative_context.kospi_20d_cum_pct", "snapshot.flow_summary.institution_net", "snapshot.korean_market_flow", "snapshot.macro.daily.us10y", "snapshot.markets.volatility.vix", "snapshot.korea_macro_context"], "confidence": "MED"}
```
### 리스크 담당자
```text
{"agent_name": "RISK", "core_claims": ["VIX 15.43(5일 평균 15.98), 하이일드 스프레드 3.53%, 원/달러 -0.19%로 시장 스트레스가 낮고 코스피 20일 누적 -0.41%·반전 신호 부재로 위험회피 전환 근거가 부족함.", "다만 미국 10년물 금리 5.04%와 미국 비농업고용 -6.0, 연준 독립성 논란·미중 반도체 규제·쿠바 공습 보도가 잠재 하방 리스크로 작용해 적극적 위험선호도 경계해야 함.", "중기 국내 배경은 2026년 10월 경기·생산·소비와 12월 심리가 전월 대비 둔화된 반면 11월 수출금액지수가 전년 동월 대비 105.6% 급증해 신호가 상충하며 일별 수급과 구분해 해석해야 함."], "korean_comment": "변동성·신용지표는 안정적이나 미 고금리·지정학 변수와 상충하는 국내 중기 지표를 고려해 중립 유지가 타당함.", "regime_tag": "NEUTRAL", "evidence_ids": ["snapshot.markets.volatility.vix", "snapshot.cumulative_context.vix_5d_avg", "snapshot.macro.structural.hy_oas", "snapshot.markets.fx.usdkrw_pct", "snapshot.cumulative_context.kospi_20d_cum_pct", "snapshot.cumulative_context.reversal_signal", "snapshot.macro.daily.us10y", "snapshot.macro.monthly.nfp_change", "snapshot.news_headlines", "snapshot.korea_macro_context"], "confidence": "MED"}
```
### 이익모멘텀 담당자
```text
{"agent_name": "EARNINGS-REVISION", "core_claims": ["실적 신호 점수(0.0)가 중립이며 코스피 1일(+1.42%) 반등에도 20일 누적(-0.41%, 반전 없음)이 부진해, 미중 반도체 규제·지정학 헤드라인을 추세적 실적 하향으로 단정하기 어렵습니다.", "중기 한국 배경은 2026년 11월 수출금액지수(전년 동월 대비 +105.6%) 급증과 2026년 10월 전산업생산(-2.1%)·가동률(-2.9%)·소매판매(-4.2%) 및 12월 심리 전월 대비 둔화가 상충합니다.", "한국 2026년 11월 생산자물가(전년 동월 대비 +6.6%)는 비용·수요 요인이 혼재해 마진 영향을 단정하기 어렵고, 미국 10년물 금리(5.04%)·물가 부담 속 실제 기업 가이던스 확인이 필요합니다."], "korean_comment": "실적 신호는 중립이며, 단기 반도체·지정학 노이즈와 상충하는 한국 수출·내수 배경 속 기업 가이던스 확인이 필요합니다.", "regime_tag": "NEUTRAL", "evidence_ids": ["snapshot.phase_two_signals.earnings_signal_score", "snapshot.korea_macro_context", "snapshot.news_headlines", "snapshot.markets.kr.kospi_pct", "snapshot.cumulative_context.kospi_20d_cum_pct", "snapshot.cumulative_context.reversal_signal", "snapshot.macro.daily.us10y", "snapshot.macro.monthly.cpi_yoy"], "confidence": "MED"}
```
### 브레드스 담당자
```text
{"agent_name": "BREADTH/TECHNICAL", "core_claims": ["코스피(+1.42%)·코스닥(+1.10%)이 동반 반등했으나 미국 나스닥(-0.38%)·S&P500(-0.16%)은 약세였고, 코스피 20일 누적(-0.41%)·반전신호 부재(false)를 감안하면 추세 전환보다 박스권 등락 국면입니다.", "VIX(15.43, 5일 평균 15.98)와 VIX3M(18.25)은 변동성 안정을 시사하나, 코스피 상승이 개인 순매수(+2040억) 중심이고 기관(-1877억)·외국인(-86억) 매도와 섹터 데이터 부재로 확산 질은 제한적입니다.", "일별 수급과 별개인 한국 중기 배경은 2026년 10월 선행·동행지수(전월 대비 각 -0.4p)·전산업생산(전월비 -2.12%)과 12월 심리(전월 대비) 둔화가 11월 수출금액지수(전년동월비 +105.62%) 강세와 상충합니다."], "korean_comment": "국내 지수 반등과 낮은 VIX에도 20일 누적 약보합·코스피 수급 편중·미 증시 약세가 맞물려 중립 박스권으로 판단합니다.", "regime_tag": "NEUTRAL", "evidence_ids": ["snapshot.markets.kr.kospi_pct", "snapshot.markets.kr.kosdaq_pct", "snapshot.markets.us.nasdaq_pct", "snapshot.cumulative_context.kospi_5d_cum_pct", "snapshot.cumulative_context.kospi_20d_cum_pct", "snapshot.cumulative_context.reversal_signal", "snapshot.korean_market_flow", "snapshot.markets.volatility.vix", "snapshot.phase_two_signals.breadth_signal_score", "snapshot.korea_macro_context"], "confidence": "MED"}
```
### 유동성 담당자
```text
{"agent_name": "LIQUIDITY/POLICY", "core_claims": ["미국 10년물 국채금리(5.04%)와 실질금리(2.87%), 달러인덱스(106.42)가 높은 수준이고 미국 CPI(3.73%) 및 연준 독립성 논란이 겹쳐 정책·금리발 유동성 제약이 지속된다.", "반면 VIX(15.43, 5일 평균 15.98)와 VIX3M(18.25) 콘탱고, 안정적 신용스프레드(HY OAS 3.53), 유동성 점수(3.861)는 위험선호를 지지해 5일 환율(+0.17%)과 혼조를 보인다.", "중기 배경인 한국 월별 지표는 2026년 10월 경기·생산·소비(전월차·전월비)와 12월 심리(전월차)가 부진하나 11월 수출금액지수(전년동월비 +105.62%)가 개선됐고 11월 물가는 맥락 점검이 필요하다."], "korean_comment": "고금리·강달러 및 정책 불확실성과 저변동성·안정적 신용여건이 맞서며 보수적 중립 유동성 국면이 이어진다.", "regime_tag": "NEUTRAL", "evidence_ids": ["snapshot.macro.daily.us10y", "snapshot.macro.structural.real_rate", "snapshot.macro.daily.dxy", "snapshot.macro.monthly.cpi_yoy", "snapshot.news_headlines", "snapshot.cumulative_context.vix_5d_avg", "snapshot.macro.structural.hy_oas", "snapshot.phase_two_signals.liquidity_signal_score", "snapshot.cumulative_context.usdkrw_5d_change_pct", "snapshot.korea_macro_context"], "confidence": "MED"}
```