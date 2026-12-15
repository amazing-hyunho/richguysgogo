# 데일리 AI 투자위원회 리포트

- 시장 기준일: **2026-12-11**
- 생성 시각(UTC): `2026-12-11T00:57:23.205750+00:00`

## 1) 한눈에 보기
- **위원회 합의**: 위원회는 방어적 입장을 채택하고 위험 노출을 줄입니다.
- **국면 투표**: NEUTRAL=1, RISK_ON=0, RISK_OFF=6
- **다수 국면**: RISK_OFF

## 2) 운영 가이드
- [OpsGuidanceLevel.OK/유지] Keep exposure focused on resilience.
- [OpsGuidanceLevel.CAUTION/주의] Favor defensive positioning.
- [OpsGuidanceLevel.AVOID/회피] Avoid high-beta risk assets.

## 3) 시장/매크로 스냅샷
- **국내 지수**: KOSPI -3.24% / KOSDAQ -2.20%
- **미국 지수**: S&P500 -2.91% / NASDAQ -3.03% / DOW -3.13%
- **환율/변동성**: USD/KRW 1325.55 (+0.15%) / VIX 26.2
- **시장 요약 노트**: KOSPI -3.24%, USD/KRW 1325.55. Headlines loaded. Flows loaded.
- **수급 요약**: 외국인 -7966억 / 기관 -2672억 / 개인 +9168억
- **일간 매크로**: 미10년 4.93% / 미2년 4.24% / 2-10 0.69%p / DXY 105.70
- **월간 매크로**: 실업률 4.00% / CPI YoY 3.73% / Core CPI YoY 2.93% / PMI n/a
- **분기/구조**: GDP QoQ 연율 4.30% / 기준금리 3.88% / 실질금리 2.80%

## 4) 위원회 핵심 포인트
- 다수 국면 태그: RISK_OFF.
  ↳ 출처: `regime_tuner`
- 외국인은 코스피에서 6,631억원, 코스닥에서 1,335억원을 순매도했다. 기관도 두 시장에서 순매도했고, 개인의 9,168억원 순매수는 지수 하락을 막기에 부족했다.
  ↳ 출처: `korean_market_flow_breakdown, CORE_SIGNALS`
- 원/달러는 5일간 0.73% 올랐고 미국 VIX는 26.23으로 5일 평균 23.02를 웃돌았다. 연준 추가 인상 우려와 일치하지만 코스피 20일 누적 수익률은 -0.88%다.
  ↳ 출처: `CORE_SIGNALS, news_digest`

## 5) AI 에이전트 의견
### 매크로 담당자
- 한줄 요약: 고금리·변동성 급등과 한국 내수 둔화로 위험회피 우세이나, 누적 낙폭 제한·수출 호조와 상충해 보수적 경계가 필요합니다.
- 국면 태그: RISK_OFF / 신뢰도: MED
- 핵심 주장: 미 10년물 금리 4.93%·VIX 26.23·고착된 미 물가(CPI 전년비 3.73%) 속 코스피(-3.24%)와 S&P500(-2.91%)이 급락했으나, 코스피 20일 누적(-0.88%)과 상충해 추세적 하락 단정은 이릅니다.
- 핵심 주장: 한국은 2026년 10월 선행·동행지수(전월비 각 -0.4p)·전산업생산(전월비 -2.12%)과 11월 소비심리(전월비 -2.3p) 둔화가 일별 급락과 겹치나, 10월 수출금액지수(전년비 +107.6%)·실업률(2.5%) 개선은 일별 위험회피와 상충합니다.
- 핵심 주장: 유동성 악화(-0.95)와 원/달러 5일 +0.73% 상승이 위험회피를 압박하나, 미 하이일드 스프레드(3.65) 안정과 한국 2026년 11월 CPI(전년비 +2.73%)의 양면성을 고려할 때 거시 불확실성이 커 신중한 대응이 필요합니다.

### 수급 담당자
- 한줄 요약: 고금리·강달러·AI 우려 속 KOSPI 중심 외인·기관 동반 매도를 개인이 부분 흡수하는 위험회피 수급 국면이며, 누적 흐름상 단기 과민해석은 경계할 필요가 있다.
- 국면 태그: RISK_OFF / 신뢰도: MED
- 핵심 주장: 핵심 키워드 [연준/고금리·강달러·인플레이션·AI 우려]: 환율 불일치(시장 1325.55 vs 거시 1331.98) 유의 속 전체 외인 -7,966억(KOSPI -6,631억·KOSDAQ -1,335억)·기관 -2,672억 매도는 누적상승 부재로 차익실현보다 KOSPI 중심 환율연동 이탈 성격이다.
- 핵심 주장: 미 10년물 4.93%(연준 3.88%)·HY/IG OAS 3.65/0.95·VIX 26.23(5일평균 23.02)·5일 환율 +0.73%가 부담이나 5·20일 KOSPI -1.13%/-0.88%로 단기 과민해석은 경계하며, 미국 VIX 한계로 국내 변동성 직접 판단 제한적 (VKOSPI 미제공).
- 핵심 주장: 개인 +9,168억(KOSPI +7,426억·KOSDAQ +1,742억)은 급락 저가매수로 고금리·강달러 속 흡수 지속성 불확실하며, 중기 배경인 한국 26년 10~11월 경기·심리(전월차↓)·생산(전월비↓) 부진과 10월 실업률(전월차↓)·수출금액지수(전년비↑) 개선이 혼재한다.

### 섹터 담당자
- 한줄 요약: 금리·강달러와 반도체/AI 우려가 겹친 위험회피 구간이며, 한국 중기 지표도 내수·생산 둔화와 수출 개선이 엇갈려 섹터 선별에 유의해야 한다.
- 국면 태그: RISK_OFF / 신뢰도: MED
- 핵심 주장: 헤드라인상 반도체/AI(AI 투자 우려·엔비디아 서버 통제)와 금리·물가·강달러 압력이 동시 부각되며 위험회피 신호가 강하나, 세부 섹터 등락 수치는 미제공 상태다.
- 핵심 주장: 일별 미·한 증시 급락과 외국인(-7966억)·기관(-2672억) 순매도에 더해 5일 누적 코스피 -1.13%, 원/달러 +0.73%, VIX 5일 평균 23.02(당일 26.23)로 위험회피 흐름이 이어졌다.
- 핵심 주장: 중기 배경인 한국 지표는 2026년 10월 전산업생산(-2.12%)·소매판매(-4.20%) 전월비 및 11월 소비자심리(-2.3p) 전월차가 부진한 반면 10월 수출금액지수(+107.61% 전년동월비)는 개선돼 상충한다.

### 리스크 담당자
- 한줄 요약: VIX 역전·5일 평균 상승과 미 금리·외국인 매도가 겹쳐 RISK_OFF가 타당하나, 20일 누적 낙폭과 한국 중기 혼재 신호도 함께 고려해야 합니다.
- 국면 태그: RISK_OFF / 신뢰도: MED
- 핵심 주장: 코스피(-3.24%)·S&P500(-2.91%) 동반 급락과 외국인(-7,966억)·기관(-2,672억) 매도에 VIX 26.23(VIX3M 25.83 상회)·5일 평균 23.02로 위험이 구체화됐습니다.
- 핵심 주장: 미 10년물 금리 4.93%와 유동성 신호(-0.947)가 위험 회피를 강화하나, 코스피 20일 누적(-0.88%)은 완만한 수준이라 과도한 단정은 경계합니다.
- 핵심 주장: 중기 배경인 한국 2026년 10월 전월 대비 경기·생산·소매와 11월 심리는 둔화됐으나, 10월 실업률(전월 대비 -0.1%p)·수출금액지수(전년 동월 대비 +107.6%)는 상충합니다.

### 이익모멘텀 담당자
- 한줄 요약: 단기 매크로·AI 우려로 변동성이 커졌으나 실적 추정치 하향과 중기 경기 신호가 엇갈려 중립 관망이 적절합니다.
- 국면 태그: NEUTRAL / 신뢰도: LOW
- 핵심 주장: 일별 급락(KOSPI -3.24%, 나스닥 -3.03%)은 FOMC·AI 투자 우려 등 단기 헤드라인 충격 비중이 크며, 20일 누적(-0.88%)과 이익신호(0.0) 기준 실적 추정치의 추세적 하향은 미확인 상태입니다.
- 핵심 주장: 한국 월별 지표는 2026년 10월 전월 대비 전산업생산(-2.12%)·가동률(-2.87%)·소매판매(-4.20%) 둔화와 전년 동월 대비 수출금액지수(+107.61%) 급증이 상충해 이익 방향성이 엇갈립니다.
- 핵심 주장: 미 10년물 금리(4.93%)·CPI(전년비 3.73%)와 한국 2026년 10월 전년 동월 대비 PPI(+7.21%, 비용·수요 맥락 확인 필요)가 마진 부담 변수여서 AI 설비투자 가이던스 확인이 필요합니다.

### 브레드스 담당자
- 한줄 요약: 한·미 동반 급락과 VIX 기간구조 역전, 반전 신호 부재로 위험회피 우위이나 20일 누적 낙폭은 제한적입니다.
- 국면 태그: RISK_OFF / 신뢰도: MED
- 핵심 주장: 한·미 주요 지수가 동반 급락(코스피 -3.24%, 코스닥 -2.20%, S&P500 -2.91%, 나스닥 -3.03%)하며 지수 간 하방 확산이 강하게 나타났습니다.
- 핵심 주장: VIX(26.23)가 VIX3M(25.83)을 상회하는 단기 변동성 역전이 발생했고 5일 평균 VIX도 23.02로 높아 위험회피 압력이 누적되고 있습니다.
- 핵심 주장: 코스피 5일(-1.13%)·20일(-0.88%) 누적 수익률이 약세권이고 반전 신호가 부재하나, 확산 점수(0.304)와 제한적 20일 낙폭을 감안해 중간 신뢰도로 판단합니다.

### 유동성 담당자
- 한줄 요약: 고금리·강달러와 VIX 백워데이션 및 다일 변동성 확대가 맞물려 유동성 여건이 위축된 보수적 위험회피 국면입니다.
- 국면 태그: RISK_OFF / 신뢰도: HIGH
- 핵심 주장: 미 10년물 금리 4.93%·실질금리 2.80%와 높은 미 물가(CPI 3.73%·PCE 3.84%)로 긴축 부담이 커지며 유동성 점수(-0.947)가 뚜렷한 위축을 보입니다.
- 핵심 주장: 강달러(DXY 105.70)·원/달러 5일 +0.73% 상승과 VIX 26.23(VIX3M 25.83 상회, 5일 평균 23.02) 및 반전 신호 부재로 다일 위험회피가 지속되나 크레딧(HY OAS 3.65)은 아직 제한적입니다.
- 핵심 주장: 한국 중기 배경은 2026년 10월 전월비 경기·생산·소매판매 및 11월 심리 둔화와 10월 고용·수출금액(전년동월비) 개선이 상충하며, 11월 한국 CPI(전년동월비 +2.73%)는 맥락 점검이 필요합니다.

## 6) 에이전트 회의록(1라운드)
- 라운드: 1
- 지표 활용 체크: 7/7명이 수치형 지표 근거를 인용했습니다.
- 진행 메모: 오늘은 7명 중 2명이 숫자 지표를 직접 언급했습니다. 분위기는 급하게 베팅하기보다, 근거를 확인하고 천천히 가자는 쪽으로 모였습니다.
- [매크로 담당자] 저는 매크로 담당자 입장에서 '고금리·변동성 급등과 한국 내수 둔화로 위험회피 우세이나, 누적 낙폭 제한·수출 호조와 상충해 보수적 경계가 필요합니다.' 의견을 유지합니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.korea_macro_context, snapshot.markets.kr.kospi_pct, snapshot.markets.us.sp500_pct, snapshot.macro.daily.us10y, snapshot.macro.daily.vix, snapshot.macro.monthly.cpi_yoy, snapshot.macro.structural.hy_oas, snapshot.phase_two_signals.liquidity_signal_score
- [수급 담당자] 저는 수급 담당자 입장에서 '고금리·강달러·AI 우려 속 KOSPI 중심 외인·기관 동반 매도를 개인이 부분 흡수하는 위험회피 수급 국면이며, 누적 흐름상 단기 과민해석은 경계할 필요가 있다.' 의견을 유지합니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.flow_summary.note, snapshot.korean_market_flow, snapshot.markets.fx.usdkrw, snapshot.macro.daily.usdkrw, snapshot.macro.daily.us10y, snapshot.macro.daily.vix, snapshot.macro.structural.hy_oas, snapshot.news_headlines
- [섹터 담당자] 저는 섹터 담당자 입장에서 '금리·강달러와 반도체/AI 우려가 겹친 위험회피 구간이며, 한국 중기 지표도 내수·생산 둔화와 수출 개선이 엇갈려 섹터 선별에 유의해야 한다.' 의견을 유지합니다. 근거 숫자는 vix=26.2입니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.news_headlines, snapshot.sector_moves, snapshot.markets.kr.kospi_pct, snapshot.markets.us.nasdaq_pct, snapshot.flow_summary.note, snapshot.markets.volatility.vix, snapshot.cumulative_context.kospi_5d_cum_pct, snapshot.cumulative_context.usdkrw_5d_change_pct
- [리스크 담당자] 저는 리스크 담당자 입장에서 'VIX 역전·5일 평균 상승과 미 금리·외국인 매도가 겹쳐 RISK_OFF가 타당하나, 20일 누적 낙폭과 한국 중기 혼재 신호도 함께 고려해야 합니다.' 의견을 유지합니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.markets.kr.kospi_pct, snapshot.markets.us.sp500_pct, snapshot.flow_summary.note, snapshot.macro.daily.vix, snapshot.macro.daily.vix3m, snapshot.cumulative_context.vix_5d_avg, snapshot.macro.daily.us10y, snapshot.phase_two_signals.liquidity_signal_score
- [이익모멘텀 담당자] 저는 이익모멘텀 담당자 입장에서 '단기 매크로·AI 우려로 변동성이 커졌으나 실적 추정치 하향과 중기 경기 신호가 엇갈려 중립 관망이 적절합니다.' 의견을 유지합니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.phase_two_signals.earnings_signal_score, snapshot.news_headlines, snapshot.markets.kr.kospi_pct, snapshot.markets.us.nasdaq_pct, snapshot.cumulative_context.kospi_5d_cum_pct, snapshot.cumulative_context.kospi_20d_cum_pct, snapshot.korea_macro_context, snapshot.macro.daily.us10y
- [브레드스 담당자] 저는 브레드스 담당자 입장에서 '한·미 동반 급락과 VIX 기간구조 역전, 반전 신호 부재로 위험회피 우위이나 20일 누적 낙폭은 제한적입니다.' 의견을 유지합니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.markets.kr.kospi_pct, snapshot.markets.kr.kosdaq_pct, snapshot.markets.us.sp500_pct, snapshot.markets.us.nasdaq_pct, snapshot.macro.daily.vix, snapshot.macro.daily.vix3m, snapshot.cumulative_context.kospi_5d_cum_pct, snapshot.cumulative_context.vix_5d_avg
- [유동성 담당자] 저는 유동성 담당자 입장에서 '고금리·강달러와 VIX 백워데이션 및 다일 변동성 확대가 맞물려 유동성 여건이 위축된 보수적 위험회피 국면입니다.' 의견을 유지합니다. 근거 숫자는 real_rate=2.80%, dxy=105.70입니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.macro.daily.us10y, snapshot.macro.structural.real_rate, snapshot.macro.monthly.cpi_yoy, snapshot.macro.daily.dxy, snapshot.macro.daily.vix, snapshot.macro.daily.vix3m, snapshot.phase_two_signals.liquidity_signal_score, snapshot.cumulative_context.vix_5d_avg
- 라운드 결론: 의장 정리: 오늘 다수 의견은 리스크 오프입니다. 근거는 KOSPI -3.24%, USD/KRW 1325.55(+0.15%), VIX 26.2, 외국인 -7966억이고, 뉴스는 방향성이 엇갈려 단정하기 어렵습니다. 따라서 비중은 방어적으로 유지하고, 변동성 완화 전까지 공격적 확대는 미룹니다.

## 7) 이견 사항
- 이번 급락이 중기 하락으로 이어질 가능성: 다수=수급·리스크 담당자는 원화 약세, 외국인 순매도, 미국 변동성 확대가 겹친 만큼 단기적으로 방어적 대응을 유지하자는 입장이다., 소수=이익모멘텀 담당자는 코스피 20일 누적 낙폭이 작고 실적 추정치의 지속적인 하향도 확인되지 않아 중립 관망을 제시했다., 에이전트=[이익모멘텀 담당자]
  - 의미: 환율과 수급은 당장의 매도 압력을 보여준다. 이를 중기 약세로 판단하려면 외국인 매도가 이어지는지, 기업 실적 전망도 낮아지는지 확인해야 한다.

## 8) AI 원문 응답 (디버깅/검토용)
### 매크로 담당자
```text
{"agent_name": "MACRO", "core_claims": ["미 10년물 금리 4.93%·VIX 26.23·고착된 미 물가(CPI 전년비 3.73%) 속 코스피(-3.24%)와 S&P500(-2.91%)이 급락했으나, 코스피 20일 누적(-0.88%)과 상충해 추세적 하락 단정은 이릅니다.", "한국은 2026년 10월 선행·동행지수(전월비 각 -0.4p)·전산업생산(전월비 -2.12%)과 11월 소비심리(전월비 -2.3p) 둔화가 일별 급락과 겹치나, 10월 수출금액지수(전년비 +107.6%)·실업률(2.5%) 개선은 일별 위험회피와 상충합니다.", "유동성 악화(-0.95)와 원/달러 5일 +0.73% 상승이 위험회피를 압박하나, 미 하이일드 스프레드(3.65) 안정과 한국 2026년 11월 CPI(전년비 +2.73%)의 양면성을 고려할 때 거시 불확실성이 커 신중한 대응이 필요합니다."], "korean_comment": "고금리·변동성 급등과 한국 내수 둔화로 위험회피 우세이나, 누적 낙폭 제한·수출 호조와 상충해 보수적 경계가 필요합니다.", "regime_tag": "RISK_OFF", "evidence_ids": ["snapshot.korea_macro_context", "snapshot.markets.kr.kospi_pct", "snapshot.markets.us.sp500_pct", "snapshot.macro.daily.us10y", "snapshot.macro.daily.vix", "snapshot.macro.monthly.cpi_yoy", "snapshot.macro.structural.hy_oas", "snapshot.phase_two_signals.liquidity_signal_score", "snapshot.cumulative_context.kospi_20d_cum_pct", "snapshot.cumulative_context.usdkrw_5d_change_pct"], "confidence": "MED"}
```
### 수급 담당자
```text
{"agent_name": "FLOW", "core_claims": ["핵심 키워드 [연준/고금리·강달러·인플레이션·AI 우려]: 환율 불일치(시장 1325.55 vs 거시 1331.98) 유의 속 전체 외인 -7,966억(KOSPI -6,631억·KOSDAQ -1,335억)·기관 -2,672억 매도는 누적상승 부재로 차익실현보다 KOSPI 중심 환율연동 이탈 성격이다.", "미 10년물 4.93%(연준 3.88%)·HY/IG OAS 3.65/0.95·VIX 26.23(5일평균 23.02)·5일 환율 +0.73%가 부담이나 5·20일 KOSPI -1.13%/-0.88%로 단기 과민해석은 경계하며, 미국 VIX 한계로 국내 변동성 직접 판단 제한적 (VKOSPI 미제공).", "개인 +9,168억(KOSPI +7,426억·KOSDAQ +1,742억)은 급락 저가매수로 고금리·강달러 속 흡수 지속성 불확실하며, 중기 배경인 한국 26년 10~11월 경기·심리(전월차↓)·생산(전월비↓) 부진과 10월 실업률(전월차↓)·수출금액지수(전년비↑) 개선이 혼재한다."], "korean_comment": "고금리·강달러·AI 우려 속 KOSPI 중심 외인·기관 동반 매도를 개인이 부분 흡수하는 위험회피 수급 국면이며, 누적 흐름상 단기 과민해석은 경계할 필요가 있다.", "regime_tag": "RISK_OFF", "evidence_ids": ["snapshot.flow_summary.note", "snapshot.korean_market_flow", "snapshot.markets.fx.usdkrw", "snapshot.macro.daily.usdkrw", "snapshot.macro.daily.us10y", "snapshot.macro.daily.vix", "snapshot.macro.structural.hy_oas", "snapshot.news_headlines", "snapshot.cumulative_context.kospi_5d_cum_pct", "snapshot.korea_macro_context"], "confidence": "MED"}
```
### 섹터 담당자
```text
{"agent_name": "SECTOR", "core_claims": ["헤드라인상 반도체/AI(AI 투자 우려·엔비디아 서버 통제)와 금리·물가·강달러 압력이 동시 부각되며 위험회피 신호가 강하나, 세부 섹터 등락 수치는 미제공 상태다.", "일별 미·한 증시 급락과 외국인(-7966억)·기관(-2672억) 순매도에 더해 5일 누적 코스피 -1.13%, 원/달러 +0.73%, VIX 5일 평균 23.02(당일 26.23)로 위험회피 흐름이 이어졌다.", "중기 배경인 한국 지표는 2026년 10월 전산업생산(-2.12%)·소매판매(-4.20%) 전월비 및 11월 소비자심리(-2.3p) 전월차가 부진한 반면 10월 수출금액지수(+107.61% 전년동월비)는 개선돼 상충한다."], "korean_comment": "금리·강달러와 반도체/AI 우려가 겹친 위험회피 구간이며, 한국 중기 지표도 내수·생산 둔화와 수출 개선이 엇갈려 섹터 선별에 유의해야 한다.", "regime_tag": "RISK_OFF", "evidence_ids": ["snapshot.news_headlines", "snapshot.sector_moves", "snapshot.markets.kr.kospi_pct", "snapshot.markets.us.nasdaq_pct", "snapshot.flow_summary.note", "snapshot.markets.volatility.vix", "snapshot.cumulative_context.kospi_5d_cum_pct", "snapshot.cumulative_context.usdkrw_5d_change_pct", "snapshot.cumulative_context.vix_5d_avg", "snapshot.korea_macro_context"], "confidence": "MED"}
```
### 리스크 담당자
```text
{"agent_name": "RISK", "core_claims": ["코스피(-3.24%)·S&P500(-2.91%) 동반 급락과 외국인(-7,966억)·기관(-2,672억) 매도에 VIX 26.23(VIX3M 25.83 상회)·5일 평균 23.02로 위험이 구체화됐습니다.", "미 10년물 금리 4.93%와 유동성 신호(-0.947)가 위험 회피를 강화하나, 코스피 20일 누적(-0.88%)은 완만한 수준이라 과도한 단정은 경계합니다.", "중기 배경인 한국 2026년 10월 전월 대비 경기·생산·소매와 11월 심리는 둔화됐으나, 10월 실업률(전월 대비 -0.1%p)·수출금액지수(전년 동월 대비 +107.6%)는 상충합니다."], "korean_comment": "VIX 역전·5일 평균 상승과 미 금리·외국인 매도가 겹쳐 RISK_OFF가 타당하나, 20일 누적 낙폭과 한국 중기 혼재 신호도 함께 고려해야 합니다.", "regime_tag": "RISK_OFF", "evidence_ids": ["snapshot.markets.kr.kospi_pct", "snapshot.markets.us.sp500_pct", "snapshot.flow_summary.note", "snapshot.macro.daily.vix", "snapshot.macro.daily.vix3m", "snapshot.cumulative_context.vix_5d_avg", "snapshot.macro.daily.us10y", "snapshot.phase_two_signals.liquidity_signal_score", "snapshot.cumulative_context.kospi_20d_cum_pct", "snapshot.korea_macro_context"], "confidence": "MED"}
```
### 이익모멘텀 담당자
```text
{"agent_name": "EARNINGS-REVISION", "core_claims": ["일별 급락(KOSPI -3.24%, 나스닥 -3.03%)은 FOMC·AI 투자 우려 등 단기 헤드라인 충격 비중이 크며, 20일 누적(-0.88%)과 이익신호(0.0) 기준 실적 추정치의 추세적 하향은 미확인 상태입니다.", "한국 월별 지표는 2026년 10월 전월 대비 전산업생산(-2.12%)·가동률(-2.87%)·소매판매(-4.20%) 둔화와 전년 동월 대비 수출금액지수(+107.61%) 급증이 상충해 이익 방향성이 엇갈립니다.", "미 10년물 금리(4.93%)·CPI(전년비 3.73%)와 한국 2026년 10월 전년 동월 대비 PPI(+7.21%, 비용·수요 맥락 확인 필요)가 마진 부담 변수여서 AI 설비투자 가이던스 확인이 필요합니다."], "korean_comment": "단기 매크로·AI 우려로 변동성이 커졌으나 실적 추정치 하향과 중기 경기 신호가 엇갈려 중립 관망이 적절합니다.", "regime_tag": "NEUTRAL", "evidence_ids": ["snapshot.phase_two_signals.earnings_signal_score", "snapshot.news_headlines", "snapshot.markets.kr.kospi_pct", "snapshot.markets.us.nasdaq_pct", "snapshot.cumulative_context.kospi_5d_cum_pct", "snapshot.cumulative_context.kospi_20d_cum_pct", "snapshot.korea_macro_context", "snapshot.macro.daily.us10y", "snapshot.macro.monthly.cpi_yoy"], "confidence": "LOW"}
```
### 브레드스 담당자
```text
{"agent_name": "BREADTH/TECHNICAL", "core_claims": ["한·미 주요 지수가 동반 급락(코스피 -3.24%, 코스닥 -2.20%, S&P500 -2.91%, 나스닥 -3.03%)하며 지수 간 하방 확산이 강하게 나타났습니다.", "VIX(26.23)가 VIX3M(25.83)을 상회하는 단기 변동성 역전이 발생했고 5일 평균 VIX도 23.02로 높아 위험회피 압력이 누적되고 있습니다.", "코스피 5일(-1.13%)·20일(-0.88%) 누적 수익률이 약세권이고 반전 신호가 부재하나, 확산 점수(0.304)와 제한적 20일 낙폭을 감안해 중간 신뢰도로 판단합니다."], "korean_comment": "한·미 동반 급락과 VIX 기간구조 역전, 반전 신호 부재로 위험회피 우위이나 20일 누적 낙폭은 제한적입니다.", "regime_tag": "RISK_OFF", "evidence_ids": ["snapshot.markets.kr.kospi_pct", "snapshot.markets.kr.kosdaq_pct", "snapshot.markets.us.sp500_pct", "snapshot.markets.us.nasdaq_pct", "snapshot.macro.daily.vix", "snapshot.macro.daily.vix3m", "snapshot.cumulative_context.kospi_5d_cum_pct", "snapshot.cumulative_context.vix_5d_avg", "snapshot.cumulative_context.note", "snapshot.phase_two_signals.breadth_signal_score"], "confidence": "MED"}
```
### 유동성 담당자
```text
{"agent_name": "LIQUIDITY/POLICY", "core_claims": ["미 10년물 금리 4.93%·실질금리 2.80%와 높은 미 물가(CPI 3.73%·PCE 3.84%)로 긴축 부담이 커지며 유동성 점수(-0.947)가 뚜렷한 위축을 보입니다.", "강달러(DXY 105.70)·원/달러 5일 +0.73% 상승과 VIX 26.23(VIX3M 25.83 상회, 5일 평균 23.02) 및 반전 신호 부재로 다일 위험회피가 지속되나 크레딧(HY OAS 3.65)은 아직 제한적입니다.", "한국 중기 배경은 2026년 10월 전월비 경기·생산·소매판매 및 11월 심리 둔화와 10월 고용·수출금액(전년동월비) 개선이 상충하며, 11월 한국 CPI(전년동월비 +2.73%)는 맥락 점검이 필요합니다."], "korean_comment": "고금리·강달러와 VIX 백워데이션 및 다일 변동성 확대가 맞물려 유동성 여건이 위축된 보수적 위험회피 국면입니다.", "regime_tag": "RISK_OFF", "evidence_ids": ["snapshot.macro.daily.us10y", "snapshot.macro.structural.real_rate", "snapshot.macro.monthly.cpi_yoy", "snapshot.macro.daily.dxy", "snapshot.macro.daily.vix", "snapshot.macro.daily.vix3m", "snapshot.phase_two_signals.liquidity_signal_score", "snapshot.cumulative_context.vix_5d_avg", "snapshot.cumulative_context.usdkrw_5d_change_pct", "snapshot.korea_macro_context"], "confidence": "HIGH"}
```