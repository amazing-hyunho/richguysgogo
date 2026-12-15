# 데일리 AI 투자위원회 리포트

- 시장 기준일: **2026-12-13**
- 생성 시각(UTC): `2026-12-13T00:58:06.998968+00:00`

## 1) 한눈에 보기
- **위원회 합의**: 12월 11일 국내 증시는 원화 강세에도 외국인과 기관의 코스피 중심 순매도로 위험회피가 우세했으며, 미국 기술주 강세와 한국 수출 호조를 감안해 이 흐름이 지속될 것이라는 판단의 신뢰도는 중간으로 둔다.
- **국면 투표**: NEUTRAL=0, RISK_ON=0, RISK_OFF=7
- **다수 국면**: RISK_OFF

## 2) 운영 가이드
- [OpsGuidanceLevel.OK/유지] 다음 거래에서 코스피 외국인·기관 순매매와 지수의 5일 누적 수익률을 함께 점검한다.
- [OpsGuidanceLevel.CAUTION/주의] 원/달러의 하루 하락을 해석할 때는 5일 누적 상승과 외국인 주식 순매도를 함께 본다.
- [OpsGuidanceLevel.AVOID/회피] 개인 순매수나 미국 기술주 반등만으로 국내 반도체주의 추세 전환을 단정해 추격 매수하는 대응은 피한다.

## 3) 시장/매크로 스냅샷
- **국내 지수**: KOSPI -5.36% / KOSDAQ -3.53%
- **미국 지수**: S&P500 +0.28% / NASDAQ +1.09% / DOW -0.31%
- **환율/변동성**: USD/KRW 1325.55 (-0.49%) / VIX 23.2
- **시장 요약 노트**: KOSPI -5.36%, USD/KRW 1325.55. Headlines loaded. Flows loaded.
- **수급 요약**: 외국인 -28966억 / 기관 -6512억 / 개인 +26885억
- **일간 매크로**: 미10년 4.88% / 미2년 4.24% / 2-10 0.64%p / DXY 105.51
- **월간 매크로**: 실업률 4.00% / CPI YoY 3.73% / Core CPI YoY 2.93% / PMI n/a
- **분기/구조**: GDP QoQ 연율 4.30% / 기준금리 3.88% / 실질금리 2.79%

## 4) 위원회 핵심 포인트
- 외국인 순매도 28,966억원 중 26,647억원이 코스피에 집중됐다. 개인이 양 시장에서 26,885억원을 순매수했지만 코스피는 하루 5.36%, 5일 누적 8.27% 하락했다.
  ↳ 출처: `CORE_SIGNALS, korean_market_flow_breakdown`
- 원/달러는 하루 0.49% 하락했지만 5일간 1.055% 상승했다. 반도체 수출이 원화를 지지했다는 보도와 외국인의 국내 주식 순매도는 양립한다.
  ↳ 출처: `CORE_SIGNALS, news_digest`
- 한국의 10월 생산·소매판매와 11월 소비심리는 전월보다 약해졌다. 반면 10월 수출금액지수는 전년 동월 대비 107.61% 올랐고 실업률도 전월보다 낮아져 경기 전반을 한 방향으로 단정하기 어렵다.
  ↳ 출처: `korea_macro_context`

## 5) AI 에이전트 의견
### 매크로 담당자
- 한줄 요약: 미 고금리·고물가와 국내 누적 약세·월별 경기 둔화로 위험회피 우세이나, 미 증시·한국 수출 강세와 상충해 보수적 해석이 필요합니다.
- 국면 태그: RISK_OFF / 신뢰도: MED
- 핵심 주장: 코스피 5일 누적 -8.27%·20일 -4.76% 하락과 VIX 5일 평균 23.14, 미 10년물 4.88%·미 CPI 3.73%는 위험회피 압력을 시사하나, 나스닥 +1.09% 강세와 상충해 불확실성이 큽니다.
- 핵심 주장: 한국 월별 중기 지표는 2026년 10월 선행(-0.4p)·전산업생산(-2.12%)·소매판매(-4.20%)와 11월 소비자심리(-2.3p, 이상 전월 대비)가 둔화됐으나, 10월 수출금액지수(전년 동월 대비 +107.61%)·당일 원/달러 하락(-0.49%)과 상충합니다.
- 핵심 주장: 당일 원/달러 하락에도 5일 누적은 +1.05%이고 외국인 순매도(-28,966억원)가 동반됐으며, 한국 2026년 11월 CPI(전년 동월 대비 +2.73%)는 방향만으로 단정 어려워 추세 확정은 유보합니다.

### 수급 담당자
- 한줄 요약: 고금리·반도체 경계 속 KOSPI 중심 외국인 대규모 매도와 개인 저가매수가 맞서는 전형적 위험회피 수급 국면입니다.
- 국면 태그: RISK_OFF / 신뢰도: MED
- 핵심 주장: [금리/연준·환율/달러·반도체/AI] 전체(외-28966·기관-6512·개인+26885억) 중 KOSPI(외-26647·기관-5203·개인+23093억)가 KOSDAQ(외-2319·기관-1309·개인+3792억)을 압도한 외국인 매도세. 단 us2y(4.245/4.78)·원/달러(1325.55/1323.70) 불일치.
- 핵심 주장: 외국인 매도는 당일 원/달러(-0.49%)보다 5일(+1.05%)·미10년물 4.883%(연준 3.88%, HY 3.76·IG 0.97)와 금리/연준·반도체/AI 경계에 따른 리밸런싱·차익실현 성격. 중기 국내(2026-10 경기·생산 전월비·11월 심리 전월비 부진 vs 10월 수출 전년비·고용 전월비 개선)도 상충.
- 핵심 주장: 개인 순매수는 KOSPI 5일 -8.27%·20일 -4.76%(반전없음) 급락 속 펀더멘털보다 저가·추격매수 성격이 커 지속성 제한적(섹터·미PMI 미제공). VIX 23.25(5일평균 23.14)는 미국 지표로 국내 변동성 직접 판단 제한적 (VKOSPI 미제공).

### 섹터 담당자
- 한줄 요약: 반도체 수출·미 기술주 강세에도 국내 섹터 데이터 부재와 5·20일 누적 급락, 외국인 대량 매도로 위험회피 우세.
- 국면 태그: RISK_OFF / 신뢰도: MED
- 핵심 주장: 헤드라인은 반도체/AI·원전 포화 이슈와 미 기술주(NASDAQ +1.09%, XLK)·금리·관세 테마에 집중되나 개별 섹터 등락(n/a)이 부재해 국내 광범위 하락(KOSPI 5일 -8.27%, 브레드스 -4.795) 속 위험회피 우세.
- 핵심 주장: 일별·누적 신호로 외국인(-28,966억)·기관(-6,512억) 동반 매도와 VIX 23.25(5일 평균 23.14), KOSPI 20일 -4.76%(반전 신호 없음)가 압박하는 반면 미 기술주 반등 기대와 관세 인하·반도체 수출 뉴스가 상충.
- 핵심 주장: 중기 한국 거시 배경은 2026년 10월 제조업 가동률(-2.87% 전월비)·전산업생산(-2.12% 전월비) 및 11월 소비자심리(-2.3p 전월비) 둔화가 부담이나, 10월 수출금액지수(+107.61% 전년동월비) 강세가 상충.

### 리스크 담당자
- 한줄 요약: KOSPI 5일 -8.27% 급락과 외국인·기관 동반 투매, VIX 23대 지속으로 RISK_OFF 구간이나 대외 증시·신용지표는 혼재돼 있습니다.
- 국면 태그: RISK_OFF / 신뢰도: MED
- 핵심 주장: 일별·누적 시장 리스크가 뚜렷합니다: KOSPI가 일간 -5.36%, 5일 누적 -8.27%(반전 신호 없음) 급락했고 외국인 -28,966억·기관 -6,512억 동반 순매도와 VIX 5일 평균 23.14가 이어졌습니다.
- 핵심 주장: 중기 한국 거시(2026년 10~11월)는 전월 대비 경기(선행·동행)·생산·소비 및 심리 지표가 동반 둔화됐으나, 10월 실업률(전월비 -0.1%p)과 수출금액지수(전년동월비 +107.61%)는 개선돼 신호가 상충합니다.
- 핵심 주장: 대외적으로는 미 10년물 금리 4.88%와 미 CPI 전년비 3.73%·NFP -6.0이 부담이나, S&P500(+0.28%)·나스닥(+1.09%) 강세와 HY OAS 3.76·원/달러 일간 -0.49%가 시스템 위기 확산은 제한합니다.

### 이익모멘텀 담당자
- 한줄 요약: 단기 헤드라인 혼조 속 누적 주가 약세·내수 생산 둔화와 미 고금리 부담이 커져 실적 추정치 방어 확인 전까지 보수적 접근이 필요함.
- 국면 태그: RISK_OFF / 신뢰도: MED
- 핵심 주장: 실적 신호 점수(0.0)와 상반된 헤드라인은 단기 소음 성격이 크나, 코스피 5일(-8.27%)·20일(-4.76%) 누적 약세와 외국인 순매도(-28,966억)는 이익 추정치 하향 경계를 반영함.
- 핵심 주장: 중기 한국 배경은 2026년 10월 전월비 생산(-2.12%)·가동률(-2.87%)·소매판매(-4.20%)와 11월 전월차 심리 악화가 부담이나, 10월 전년동월비 수출금액지수(+107.61%)가 상충하고 동월 PPI(+7.21%)는 마진 맥락 확인이 필요함.
- 핵심 주장: 미국은 나스닥(+1.09%)이 반등했으나 미 10년물 금리(4.88%)와 미 CPI(3.73%)·비농업고용(-6.0) 둔화가 겹쳐 전반적 가이던스 상향보다 업종별 차별화·마진 방어 확인이 우선임.

### 브레드스 담당자
- 한줄 요약: 코스피·코스닥 다일 동반 급락과 고변동성·수급 이탈이 겹치며 반전 신호 없는 뚜렷한 리스크오프 국면입니다.
- 국면 태그: RISK_OFF / 신뢰도: HIGH
- 핵심 주장: 코스피 5일 -8.27%·20일 -4.76% 및 코스닥 5일 -3.32% 동반 약세와 5일 평균 변동폭 3.14% 확대 속에 반전 신호가 부재하고 브레드스 점수(-4.795)도 크게 악화했습니다.
- 핵심 주장: 미국은 나스닥(+1.09%)·S&P500(+0.28%) 상승에도 다우(-0.31%)가 하락해 지수 확산성이 좁으며, 국내는 외국인(-2조8966억)·기관(-6512억) 동반 매도가 양시장 약세를 주도했습니다.
- 핵심 주장: VIX(23.25, 5일 평균 23.14)의 고변동성이 지속되는 가운데, 중기 한국 경제지표도 2026년 10월 경기·생산 및 11월 심리(전월비) 둔화와 10월 수출금액지수(전년비 +107.6%)·실업률(전월비 -0.1%p) 개선이 상충합니다.

### 유동성 담당자
- 한줄 요약: 고금리·강달러와 VIX 23대 고착이 유동성 여건을 압박해, 신용스프레드 안정에도 보수적 위험회피 대응이 타당합니다.
- 국면 태그: RISK_OFF / 신뢰도: MED
- 핵심 주장: 미 10년물 금리 4.88%, 실질금리 2.79%와 미 PCE 3.84%(전년동월비) 등 높은 물가 압력이 연준 완화 여력을 제약해 긴축적 유동성 환경을 유지합니다.
- 핵심 주장: 달러지수 105.51·원/달러 5일 +1.05%와 VIX 23.25(5일 평균 23.14) 고착, 외국인 -28,966억원 매도는 HY OAS 3.76% 안정에도 보수적 위험회피를 지지합니다.
- 핵심 주장: 중기 배경인 한국 월별 지표는 2026년 10월 선행(-0.4p·전월비) 등 내수 둔화와 수출금액지수(+107.61%·전년동월비) 개선이 상충하며, 11월 한국 CPI(+2.73%·전년동월비)는 맥락 확인이 필요합니다.

## 6) 에이전트 회의록(1라운드)
- 라운드: 1
- 지표 활용 체크: 7/7명이 수치형 지표 근거를 인용했습니다.
- 진행 메모: 오늘은 7명 중 5명이 숫자 지표를 직접 언급했습니다. 분위기는 급하게 베팅하기보다, 근거를 확인하고 천천히 가자는 쪽으로 모였습니다.
- [매크로 담당자] 저는 매크로 담당자 입장에서 '미 고금리·고물가와 국내 누적 약세·월별 경기 둔화로 위험회피 우세이나, 미 증시·한국 수출 강세와 상충해 보수적 해석이 필요합니다.' 의견을 유지합니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.korea_macro_context, snapshot.cumulative_context.kospi_5d_cum_pct, snapshot.cumulative_context.note, snapshot.cumulative_context.vix_5d_avg, snapshot.cumulative_context.usdkrw_5d_change_pct, snapshot.markets.fx.usdkrw_pct, snapshot.markets.us.nasdaq_pct, snapshot.macro.daily.us10y
- [수급 담당자] 저는 수급 담당자 입장에서 '고금리·반도체 경계 속 KOSPI 중심 외국인 대규모 매도와 개인 저가매수가 맞서는 전형적 위험회피 수급 국면입니다.' 의견을 유지합니다. 근거 숫자는 foreign_net=-28966억, retail_net=+26885억입니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.korean_market_flow, snapshot.flow_summary.foreign_net, snapshot.flow_summary.retail_net, snapshot.cumulative_context.kospi_5d_cum_pct, snapshot.cumulative_context.kospi_20d_cum_pct, snapshot.markets.fx.usdkrw_pct, snapshot.macro.daily.us10y, snapshot.markets.volatility.vix
- [섹터 담당자] 저는 섹터 담당자 입장에서 '반도체 수출·미 기술주 강세에도 국내 섹터 데이터 부재와 5·20일 누적 급락, 외국인 대량 매도로 위험회피 우세.' 의견을 유지합니다. 근거 숫자는 foreign_net=-28966억입니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.news_headlines, snapshot.sector_moves, snapshot.watchlist, snapshot.markets.us.nasdaq_pct, snapshot.phase_two_signals.breadth_signal_score, snapshot.cumulative_context.kospi_5d_cum_pct, snapshot.cumulative_context.kospi_20d_cum_pct, snapshot.flow_summary.foreign_net
- [리스크 담당자] 저는 리스크 담당자 입장에서 'KOSPI 5일 -8.27% 급락과 외국인·기관 동반 투매, VIX 23대 지속으로 RISK_OFF 구간이나 대외 증시·신용지표는 혼재돼 있습니다.' 의견을 유지합니다. 근거 숫자는 foreign_net=-28966억, institution_net=-6512억입니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.markets.kr.kospi_pct, snapshot.cumulative_context.kospi_5d_cum_pct, snapshot.cumulative_context.reversal_signal, snapshot.flow_summary.foreign_net, snapshot.flow_summary.institution_net, snapshot.cumulative_context.vix_5d_avg, snapshot.macro.daily.us10y, snapshot.macro.structural.hy_oas
- [이익모멘텀 담당자] 저는 이익모멘텀 담당자 입장에서 '단기 헤드라인 혼조 속 누적 주가 약세·내수 생산 둔화와 미 고금리 부담이 커져 실적 추정치 방어 확인 전까지 보수적 접근이 필요함.' 의견을 유지합니다. 근거 숫자는 foreign_net=-28966억입니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.phase_two_signals.earnings_signal_score, snapshot.cumulative_context.kospi_5d_cum_pct, snapshot.cumulative_context.kospi_20d_cum_pct, snapshot.flow_summary.foreign_net, snapshot.korea_macro_context, snapshot.news_headlines, snapshot.markets.us.nasdaq_pct, snapshot.macro.daily.us10y
- [브레드스 담당자] 저는 브레드스 담당자 입장에서 '코스피·코스닥 다일 동반 급락과 고변동성·수급 이탈이 겹치며 반전 신호 없는 뚜렷한 리스크오프 국면입니다.' 의견을 유지합니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.phase_two_signals.breadth_signal_score, snapshot.cumulative_context.kospi_5d_cum_pct, snapshot.cumulative_context.kospi_20d_cum_pct, snapshot.cumulative_context.kospi_abs_move_5d_avg, snapshot.cumulative_context.reversal_signal, snapshot.cumulative_context.vix_5d_avg, snapshot.markets.us.nasdaq_pct, snapshot.markets.us.dow_pct
- [유동성 담당자] 저는 유동성 담당자 입장에서 '고금리·강달러와 VIX 23대 고착이 유동성 여건을 압박해, 신용스프레드 안정에도 보수적 위험회피 대응이 타당합니다.' 의견을 유지합니다. 근거 숫자는 real_rate=2.79%, dxy=105.51입니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.macro.daily.us10y, snapshot.macro.structural.real_rate, snapshot.macro.monthly.pce_yoy, snapshot.macro.daily.dxy, snapshot.cumulative_context.usdkrw_5d_change_pct, snapshot.macro.daily.vix, snapshot.cumulative_context.vix_5d_avg, snapshot.macro.structural.hy_oas
- 라운드 결론: 의장 정리: 오늘 다수 의견은 리스크 오프입니다. 근거는 KOSPI -5.36%, USD/KRW 1325.55(-0.49%), VIX 23.2, 외국인 -28966억이고, 뉴스는 방향성이 엇갈려 단정하기 어렵습니다. 따라서 비중은 방어적으로 유지하고, 변동성 완화 전까지 공격적 확대는 미룹니다.

## 7) 이견 사항
- 국내 위험회피가 이어질 것이라는 판단의 강도: 다수=매크로·수급·리스크 등 여섯 담당자는 미국 기술주 상승, 원화 강세 등 엇갈린 신호를 고려해 위험회피 판단의 신뢰도를 중간으로 뒀다., 소수=브레드스 담당자는 양 시장의 동반 약세와 코스피 5일 누적 급락, 반전 신호 부재에 더 큰 무게를 두고 같은 판단에 높은 신뢰도를 부여했다., 에이전트=[브레드스 담당자]
  - 의미: 의견 차이는 하락의 지속성에 있다. 다음 거래에서 원화 강세가 외국인 주식 순매수로 이어지는지가 두 해석을 가를 단서다.

## 8) AI 원문 응답 (디버깅/검토용)
### 매크로 담당자
```text
{"agent_name": "MACRO", "core_claims": ["코스피 5일 누적 -8.27%·20일 -4.76% 하락과 VIX 5일 평균 23.14, 미 10년물 4.88%·미 CPI 3.73%는 위험회피 압력을 시사하나, 나스닥 +1.09% 강세와 상충해 불확실성이 큽니다.", "한국 월별 중기 지표는 2026년 10월 선행(-0.4p)·전산업생산(-2.12%)·소매판매(-4.20%)와 11월 소비자심리(-2.3p, 이상 전월 대비)가 둔화됐으나, 10월 수출금액지수(전년 동월 대비 +107.61%)·당일 원/달러 하락(-0.49%)과 상충합니다.", "당일 원/달러 하락에도 5일 누적은 +1.05%이고 외국인 순매도(-28,966억원)가 동반됐으며, 한국 2026년 11월 CPI(전년 동월 대비 +2.73%)는 방향만으로 단정 어려워 추세 확정은 유보합니다."], "korean_comment": "미 고금리·고물가와 국내 누적 약세·월별 경기 둔화로 위험회피 우세이나, 미 증시·한국 수출 강세와 상충해 보수적 해석이 필요합니다.", "regime_tag": "RISK_OFF", "evidence_ids": ["snapshot.korea_macro_context", "snapshot.cumulative_context.kospi_5d_cum_pct", "snapshot.cumulative_context.note", "snapshot.cumulative_context.vix_5d_avg", "snapshot.cumulative_context.usdkrw_5d_change_pct", "snapshot.markets.fx.usdkrw_pct", "snapshot.markets.us.nasdaq_pct", "snapshot.macro.daily.us10y", "snapshot.macro.monthly.cpi_yoy", "snapshot.flow_summary.foreign_net"], "confidence": "MED"}
```
### 수급 담당자
```text
{"agent_name": "FLOW", "core_claims": ["[금리/연준·환율/달러·반도체/AI] 전체(외-28966·기관-6512·개인+26885억) 중 KOSPI(외-26647·기관-5203·개인+23093억)가 KOSDAQ(외-2319·기관-1309·개인+3792억)을 압도한 외국인 매도세. 단 us2y(4.245/4.78)·원/달러(1325.55/1323.70) 불일치.", "외국인 매도는 당일 원/달러(-0.49%)보다 5일(+1.05%)·미10년물 4.883%(연준 3.88%, HY 3.76·IG 0.97)와 금리/연준·반도체/AI 경계에 따른 리밸런싱·차익실현 성격. 중기 국내(2026-10 경기·생산 전월비·11월 심리 전월비 부진 vs 10월 수출 전년비·고용 전월비 개선)도 상충.", "개인 순매수는 KOSPI 5일 -8.27%·20일 -4.76%(반전없음) 급락 속 펀더멘털보다 저가·추격매수 성격이 커 지속성 제한적(섹터·미PMI 미제공). VIX 23.25(5일평균 23.14)는 미국 지표로 국내 변동성 직접 판단 제한적 (VKOSPI 미제공)."], "korean_comment": "고금리·반도체 경계 속 KOSPI 중심 외국인 대규모 매도와 개인 저가매수가 맞서는 전형적 위험회피 수급 국면입니다.", "regime_tag": "RISK_OFF", "evidence_ids": ["snapshot.korean_market_flow", "snapshot.flow_summary.foreign_net", "snapshot.flow_summary.retail_net", "snapshot.cumulative_context.kospi_5d_cum_pct", "snapshot.cumulative_context.kospi_20d_cum_pct", "snapshot.markets.fx.usdkrw_pct", "snapshot.macro.daily.us10y", "snapshot.markets.volatility.vix", "snapshot.news_headlines", "snapshot.korea_macro_context"], "confidence": "MED"}
```
### 섹터 담당자
```text
{"agent_name": "SECTOR", "core_claims": ["헤드라인은 반도체/AI·원전 포화 이슈와 미 기술주(NASDAQ +1.09%, XLK)·금리·관세 테마에 집중되나 개별 섹터 등락(n/a)이 부재해 국내 광범위 하락(KOSPI 5일 -8.27%, 브레드스 -4.795) 속 위험회피 우세.", "일별·누적 신호로 외국인(-28,966억)·기관(-6,512억) 동반 매도와 VIX 23.25(5일 평균 23.14), KOSPI 20일 -4.76%(반전 신호 없음)가 압박하는 반면 미 기술주 반등 기대와 관세 인하·반도체 수출 뉴스가 상충.", "중기 한국 거시 배경은 2026년 10월 제조업 가동률(-2.87% 전월비)·전산업생산(-2.12% 전월비) 및 11월 소비자심리(-2.3p 전월비) 둔화가 부담이나, 10월 수출금액지수(+107.61% 전년동월비) 강세가 상충."], "korean_comment": "반도체 수출·미 기술주 강세에도 국내 섹터 데이터 부재와 5·20일 누적 급락, 외국인 대량 매도로 위험회피 우세.", "regime_tag": "RISK_OFF", "evidence_ids": ["snapshot.news_headlines", "snapshot.sector_moves", "snapshot.watchlist", "snapshot.markets.us.nasdaq_pct", "snapshot.phase_two_signals.breadth_signal_score", "snapshot.cumulative_context.kospi_5d_cum_pct", "snapshot.cumulative_context.kospi_20d_cum_pct", "snapshot.flow_summary.foreign_net", "snapshot.cumulative_context.vix_5d_avg", "snapshot.korea_macro_context"], "confidence": "MED"}
```
### 리스크 담당자
```text
{"agent_name": "RISK", "core_claims": ["일별·누적 시장 리스크가 뚜렷합니다: KOSPI가 일간 -5.36%, 5일 누적 -8.27%(반전 신호 없음) 급락했고 외국인 -28,966억·기관 -6,512억 동반 순매도와 VIX 5일 평균 23.14가 이어졌습니다.", "중기 한국 거시(2026년 10~11월)는 전월 대비 경기(선행·동행)·생산·소비 및 심리 지표가 동반 둔화됐으나, 10월 실업률(전월비 -0.1%p)과 수출금액지수(전년동월비 +107.61%)는 개선돼 신호가 상충합니다.", "대외적으로는 미 10년물 금리 4.88%와 미 CPI 전년비 3.73%·NFP -6.0이 부담이나, S&P500(+0.28%)·나스닥(+1.09%) 강세와 HY OAS 3.76·원/달러 일간 -0.49%가 시스템 위기 확산은 제한합니다."], "korean_comment": "KOSPI 5일 -8.27% 급락과 외국인·기관 동반 투매, VIX 23대 지속으로 RISK_OFF 구간이나 대외 증시·신용지표는 혼재돼 있습니다.", "regime_tag": "RISK_OFF", "evidence_ids": ["snapshot.markets.kr.kospi_pct", "snapshot.cumulative_context.kospi_5d_cum_pct", "snapshot.cumulative_context.reversal_signal", "snapshot.flow_summary.foreign_net", "snapshot.flow_summary.institution_net", "snapshot.cumulative_context.vix_5d_avg", "snapshot.macro.daily.us10y", "snapshot.macro.structural.hy_oas", "snapshot.markets.us.nasdaq_pct", "snapshot.korea_macro_context"], "confidence": "MED"}
```
### 이익모멘텀 담당자
```text
{"agent_name": "EARNINGS-REVISION", "core_claims": ["실적 신호 점수(0.0)와 상반된 헤드라인은 단기 소음 성격이 크나, 코스피 5일(-8.27%)·20일(-4.76%) 누적 약세와 외국인 순매도(-28,966억)는 이익 추정치 하향 경계를 반영함.", "중기 한국 배경은 2026년 10월 전월비 생산(-2.12%)·가동률(-2.87%)·소매판매(-4.20%)와 11월 전월차 심리 악화가 부담이나, 10월 전년동월비 수출금액지수(+107.61%)가 상충하고 동월 PPI(+7.21%)는 마진 맥락 확인이 필요함.", "미국은 나스닥(+1.09%)이 반등했으나 미 10년물 금리(4.88%)와 미 CPI(3.73%)·비농업고용(-6.0) 둔화가 겹쳐 전반적 가이던스 상향보다 업종별 차별화·마진 방어 확인이 우선임."], "korean_comment": "단기 헤드라인 혼조 속 누적 주가 약세·내수 생산 둔화와 미 고금리 부담이 커져 실적 추정치 방어 확인 전까지 보수적 접근이 필요함.", "regime_tag": "RISK_OFF", "evidence_ids": ["snapshot.phase_two_signals.earnings_signal_score", "snapshot.cumulative_context.kospi_5d_cum_pct", "snapshot.cumulative_context.kospi_20d_cum_pct", "snapshot.flow_summary.foreign_net", "snapshot.korea_macro_context", "snapshot.news_headlines", "snapshot.markets.us.nasdaq_pct", "snapshot.macro.daily.us10y", "snapshot.macro.monthly.cpi_yoy", "snapshot.macro.monthly.nfp_change"], "confidence": "MED"}
```
### 브레드스 담당자
```text
{"agent_name": "BREADTH/TECHNICAL", "core_claims": ["코스피 5일 -8.27%·20일 -4.76% 및 코스닥 5일 -3.32% 동반 약세와 5일 평균 변동폭 3.14% 확대 속에 반전 신호가 부재하고 브레드스 점수(-4.795)도 크게 악화했습니다.", "미국은 나스닥(+1.09%)·S&P500(+0.28%) 상승에도 다우(-0.31%)가 하락해 지수 확산성이 좁으며, 국내는 외국인(-2조8966억)·기관(-6512억) 동반 매도가 양시장 약세를 주도했습니다.", "VIX(23.25, 5일 평균 23.14)의 고변동성이 지속되는 가운데, 중기 한국 경제지표도 2026년 10월 경기·생산 및 11월 심리(전월비) 둔화와 10월 수출금액지수(전년비 +107.6%)·실업률(전월비 -0.1%p) 개선이 상충합니다."], "korean_comment": "코스피·코스닥 다일 동반 급락과 고변동성·수급 이탈이 겹치며 반전 신호 없는 뚜렷한 리스크오프 국면입니다.", "regime_tag": "RISK_OFF", "evidence_ids": ["snapshot.phase_two_signals.breadth_signal_score", "snapshot.cumulative_context.kospi_5d_cum_pct", "snapshot.cumulative_context.kospi_20d_cum_pct", "snapshot.cumulative_context.kospi_abs_move_5d_avg", "snapshot.cumulative_context.reversal_signal", "snapshot.cumulative_context.vix_5d_avg", "snapshot.markets.us.nasdaq_pct", "snapshot.markets.us.dow_pct", "snapshot.flow_summary.note", "snapshot.korea_macro_context"], "confidence": "HIGH"}
```
### 유동성 담당자
```text
{"agent_name": "LIQUIDITY/POLICY", "core_claims": ["미 10년물 금리 4.88%, 실질금리 2.79%와 미 PCE 3.84%(전년동월비) 등 높은 물가 압력이 연준 완화 여력을 제약해 긴축적 유동성 환경을 유지합니다.", "달러지수 105.51·원/달러 5일 +1.05%와 VIX 23.25(5일 평균 23.14) 고착, 외국인 -28,966억원 매도는 HY OAS 3.76% 안정에도 보수적 위험회피를 지지합니다.", "중기 배경인 한국 월별 지표는 2026년 10월 선행(-0.4p·전월비) 등 내수 둔화와 수출금액지수(+107.61%·전년동월비) 개선이 상충하며, 11월 한국 CPI(+2.73%·전년동월비)는 맥락 확인이 필요합니다."], "korean_comment": "고금리·강달러와 VIX 23대 고착이 유동성 여건을 압박해, 신용스프레드 안정에도 보수적 위험회피 대응이 타당합니다.", "regime_tag": "RISK_OFF", "evidence_ids": ["snapshot.macro.daily.us10y", "snapshot.macro.structural.real_rate", "snapshot.macro.monthly.pce_yoy", "snapshot.macro.daily.dxy", "snapshot.cumulative_context.usdkrw_5d_change_pct", "snapshot.macro.daily.vix", "snapshot.cumulative_context.vix_5d_avg", "snapshot.macro.structural.hy_oas", "snapshot.flow_summary.foreign_net", "snapshot.korea_macro_context"], "confidence": "MED"}
```