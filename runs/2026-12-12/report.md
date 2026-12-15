# 데일리 AI 투자위원회 리포트

- 시장 기준일: **2026-12-12**
- 생성 시각(UTC): `2026-12-12T00:58:56.164415+00:00`

## 1) 한눈에 보기
- **위원회 합의**: 원화 강세에도 외국인 순매도가 코스피에 집중되고 기관이 동반 매도해 국내 증시는 단기 위험회피 국면에 있다.
- **국면 투표**: NEUTRAL=1, RISK_ON=0, RISK_OFF=6
- **다수 국면**: RISK_OFF

## 2) 운영 가이드
- [OpsGuidanceLevel.OK/유지] 다음 거래일에는 매도가 집중된 코스피에서 외국인 순매도 규모가 줄어드는지 먼저 확인한다.
- [OpsGuidanceLevel.CAUTION/주의] 원/달러는 당일 0.40% 하락했지만 5일간 1.05% 상승했다. 하루 원화 강세를 외국인 자금 복귀 신호로 해석하기는 이르다.
- [OpsGuidanceLevel.AVOID/회피] 개인 순매수만으로 지수 바닥을 단정하거나 AI 자금난 보도를 업종 전체의 실적 하향으로 확대 해석하는 대응은 피한다.

## 3) 시장/매크로 스냅샷
- **국내 지수**: KOSPI -5.36% / KOSDAQ -3.53%
- **미국 지수**: S&P500 +0.28% / NASDAQ +1.09% / DOW -0.31%
- **환율/변동성**: USD/KRW 1325.49 (-0.40%) / VIX 23.2
- **시장 요약 노트**: KOSPI -5.36%, USD/KRW 1325.49. Headlines loaded. Flows loaded.
- **수급 요약**: 외국인 -28966억 / 기관 -6512억 / 개인 +26885억
- **일간 매크로**: 미10년 4.88% / 미2년 4.24% / 2-10 0.64%p / DXY 105.49
- **월간 매크로**: 실업률 4.00% / CPI YoY 3.73% / Core CPI YoY 2.93% / PMI n/a
- **분기/구조**: GDP QoQ 연율 4.30% / 기준금리 3.88% / 실질금리 2.79%

## 4) 위원회 핵심 포인트
- 12월 11일 외국인 순매도 28,966억원 중 26,647억원이 코스피에 집중됐다. 개인이 양 시장에서 26,885억원을 순매수했지만 코스피는 5.36%, 코스닥은 3.53% 하락했다.
  ↳ 출처: `CORE_SIGNALS, korean_market_flow_breakdown`
- 코스피는 5일간 8.27%, 20일간 4.76% 하락했다. AI 데이터센터 자금난 우려가 부각됐지만 나스닥은 1.09% 올라 국내 약세를 세계 기술주 전반으로 확대해 해석할 근거는 약하다.
  ↳ 출처: `CORE_SIGNALS, SUPPORTING_SIGNALS, news_digest`
- 한국의 10월 생산·소비와 11월 소비심리는 전월보다 약해졌다. 반면 10월 수출금액지수는 전년 동월보다 107.61% 올랐고 계절조정 실업률은 전월보다 0.1%포인트 낮아졌다.
  ↳ 출처: `korea_macro_context`

## 5) AI 에이전트 의견
### 매크로 담당자
- 한줄 요약: 국내 증시 누적 약세·외국인 매도와 한국 월별 경기 둔화로 위험회피 우위이나, 미국 증시·수출 지표 상충으로 보수적 관찰이 필요합니다.
- 국면 태그: RISK_OFF / 신뢰도: MED
- 핵심 주장: 코스피 5일 누적 -8.27%(일간 -5.36%)·VIX 5일 평균 23.14와 미국 10년물 4.88%·CPI 전년비 3.73%·NFP -6.0은 위험회피를 시사하나, 나스닥(+1.09%) 상승과 일간 원/달러 하락(-0.40%)이 상충합니다.
- 핵심 주장: 중기 배경인 한국 월별 지표는 2026년 10월 선행(-0.4p)·동행지수(-0.4p)·전산업생산(-2.12%)과 11월 소비자심리(-2.3p)가 전월 대비 둔화했으나, 10월 수출금액지수(전년 동월 대비 +107.6%)·실업률(전월 대비 -0.1%p)은 긍정적이라 일간 급락과 엇갈립니다.
- 핵심 주장: 일간 외국인(-28966억원)·기관(-6512억원) 순매도와 원/달러 5일 누적 +1.05%가 부담이나, 한국 2026년 11월 CPI(전년 동월 대비 +2.73%) 맥락 판단과 지표 상충이 남아 추세나 비중을 단정하기 어렵습니다.

### 수급 담당자
- 한줄 요약: 반도체/AI·미 고금리 우려 속 KOSPI 중심 외국인 대규모 매도와 개인 저가매수가 대치하는 위험회피 수급 국면이다.
- 국면 태그: RISK_OFF / 신뢰도: MED
- 핵심 주장: 핵심 키워드(반도체/AI·연준/금리·환율/달러) 속 전체 외국인 -28,966억(KOSPI -26,647억 집중, KOSDAQ -2,319억)·기관 -6,512억 매도가 주도했다. 당일 원/달러 -0.40%에도 5일 +1.05%·미10년 4.88%·AI 자금난 부담에 단순 차익실현보다 비중축소 성격이 크다.
- 핵심 주장: 개인 +26,885억(KOSPI +23,093·KOSDAQ +3,792억) 흡수는 5일(-8.27%)·20일(-4.76%) 누적 하락과 반전신호 부재 속 저가매수로 지속성이 제한적이다. 중기 한국 26.10월 선행(전월비 -0.4p)·생산(MoM -2.1%) 둔화와 실업률(전월비 -0.1%p)·수출금액지수(YoY +107.6%) 개선이 상충한다.
- 핵심 주장: 미 VIX 23.25(5일 평균 23.14)는 미국 변동성 지표로 국내 변동성 직접 판단 제한적 (VKOSPI 미제공)이다. 연준금리 3.88%·HY OAS 3.76%·IG OAS 0.97% 속 스냅샷 us2y(4.245%)와 us_2y_yield(4.78%) 불일치 및 섹터·PMI 미제공에 유의해야 한다.

### 섹터 담당자
- 한줄 요약: AI 자금난·인플레 우려 속 5일 누적 급락과 외국계 대량 매도로 위험회피 우세, 섹터별 수익률 미제공으로 선별 접근 필요.
- 국면 태그: RISK_OFF / 신뢰도: MED
- 핵심 주장: 반도체·AI(데이터센터 자금난 우려·중 AI 추격)와 인플레 둔화 정체 헤드라인이 투자심리를 압박하며 코스피 -5.36%(5일 누적 -8.27%), 시장폭 -4.795로 약세 확산. 세부 섹터 등락은 n/a.
- 핵심 주장: 2차전지·전기차는 영국의 대중 관세 인상 검토, 환율·유가 하락과 미 나스닥 +1.09%가 일부 완충이나, 외국인(-28,966억)·기관(-6,512억) 동반 매도와 VIX 23.25가 위험회피 우위 시사.
- 핵심 주장: 중기 한국 거시는 2026년 10월 전산업생산(전월비 -2.12%)·소매판매(-4.20%) 및 11월 심리 부진이 부담이나, 10월 수출금액지수(전년동월비 +107.61%)·실업률(전월차 -0.1%p) 개선이 상충.

### 리스크 담당자
- 한줄 요약: 코스피 5일 -8.27% 급락과 대규모 외국인 매도·VIX 23대 고착, 한국 중기 경기 둔화 배경이 겹쳐 방어적 리스크 관리가 필요합니다.
- 국면 태그: RISK_OFF / 신뢰도: HIGH
- 핵심 주장: 코스피 일간 -5.36%·5일 누적 -8.27%(20일 -4.76%, 반전신호 없음) 급락과 외국인 -28,966억·기관 -6,512억 동반 매도, VIX 23.25(5일 평균 23.14) 고착으로 단기 리스크가 뚜렷함.
- 핵심 주장: 미국 10년물 4.88%·미 CPI 3.73%·NFP -6.0과 5일 원/달러 +1.05% 상승이 부담이나, 미 나스닥 +1.09%·HY OAS 3.76%는 전면 신용경색과 거리가 있는 상충 신호임.
- 핵심 주장: 한국 중기 배경은 2026년 10월 전월비 경기·생산·소비(선행 -0.4p·소매 -4.2%)와 11월 전월비 심리가 부진하나, 10월 실업률(전월비 -0.1%p)·수출금액지수(전년동월비 +107.6%)는 상충하며 물가는 별도 판단 필요.

### 이익모멘텀 담당자
- 한줄 요약: AI 자금난·누적 약세로 실적 하향 경계가 커졌으나 직접 하향 신호는 미확정이고 한국 중기 지표도 상충해 중립 관찰이 필요합니다.
- 국면 태그: NEUTRAL / 신뢰도: LOW
- 핵심 주장: 실적 신호 점수(0.0)와 미국 나스닥(+1.09%)상 광범위한 가이던스 하향은 미확정이나, 코스피 당일(-5.36%)과 5일(-8.27%)·20일(-4.76%) 누적 약세 및 AI 데이터센터 자금난 헤드라인이 실적 하향 경계를 키웁니다.
- 핵심 주장: 일별 수급과 구분되는 한국 중기 배경은 2026년 10월 수출금액지수(전년동월비 +107.61%)가 긍정적이나, 2026년 10월 전산업생산(전월비 -2.12%)·설비투자(전월비 -0.87%) 및 2026년 11월 소비자심리(전월비 -2.3p)는 둔화해 상충합니다.
- 핵심 주장: 미국 10년물 금리(4.88%)·미국 CPI(전년비 3.73%) 및 한국 2026년 10월 생산자물가(전년동월비 +7.21%, 비용·수요 맥락 확인 필요)는 마진 불확실성을 남겨, 단기 충격과 추세적 실적 변화의 구분 확인이 필요합니다.

### 브레드스 담당자
- 한줄 요약: 국내 양지수 5·20일 누적 약세, 브레드스 급락(-4.80), 고변동성 지속 및 반전신호 부재로 위험회피 국면이 뚜렷함.
- 국면 태그: RISK_OFF / 신뢰도: HIGH
- 핵심 주장: 코스피 5일 누적 -8.27%·20일 -4.76%, 코스닥 5일 -3.32% 하락과 브레드스 점수 -4.795, 반전신호 부재는 단기 노이즈를 넘어선 국내 추세 약화를 시사함.
- 핵심 주장: 미국 나스닥(+1.09%)·S&P500(+0.28%) 강세에도 다우(-0.31%)와 국내 양지수 급락이 엇갈리고, VIX 5일 평균 23.14와 외인(-28,966억)·기관 동반 매도가 내부 취약성을 반영함.
- 핵심 주장: 중기 배경인 한국 2026년 10월 선행·동행지수(전월비 -0.4p)·생산·소비(전월비 하락)와 11월 심리(전월비 하락)는 부진하나 10월 수출금액지수(전년동월비 +107.6%)·실업률(전월비 -0.1%p)은 양호해 상충함.

### 유동성 담당자
- 한줄 요약: 고금리·미 물가 경계와 VIX 5일 평균 23대·외국인 대규모 이탈이 겹쳐 보수적 위험회피 구간입니다.
- 국면 태그: RISK_OFF / 신뢰도: MED
- 핵심 주장: 미 10년물 금리 4.88%·실질금리 2.79%와 미 PCE 전년비 3.84%·연준 굴스비의 물가 둔화 정체 경고로 긴축적 유동성 부담이 지속되고 있으며, DXY 105.49 및 5일 누적 원/달러 +1.05% 상승이 위험선호를 제약합니다.
- 핵심 주장: VIX 5일 평균 23.14의 고변동성 지속과 외국인 -28,966억원 순매도·AI 데이터센터 자금난 우려가 보수적 위험회피를 지지하나, HY OAS 3.76%의 안정적 신용스프레드와 유가 급락발 달러 일별 약세는 혼재 신호입니다.
- 핵심 주장: 중기 배경인 한국 지표는 2026년 10월 전월비 경기·생산·소비와 11월 전월비 심리가 둔화됐으나 10월 실업률(전월비 -0.1%p)·수출금액지수(전년동월비 +107.61%)는 개선돼 상충하며, 11월 한국 CPI(전년동월비 +2.73%)는 맥락 확인이 필요합니다.

## 6) 에이전트 회의록(1라운드)
- 라운드: 1
- 지표 활용 체크: 7/7명이 수치형 지표 근거를 인용했습니다.
- 진행 메모: 오늘은 7명 중 4명이 숫자 지표를 직접 언급했습니다. 분위기는 급하게 베팅하기보다, 근거를 확인하고 천천히 가자는 쪽으로 모였습니다.
- [매크로 담당자] 저는 매크로 담당자 입장에서 '국내 증시 누적 약세·외국인 매도와 한국 월별 경기 둔화로 위험회피 우위이나, 미국 증시·수출 지표 상충으로 보수적 관찰이 필요합니다.' 의견을 유지합니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.korea_macro_context, snapshot.market_summary.note, snapshot.flow_summary.note, snapshot.cumulative_context.kospi_5d_cum_pct, snapshot.cumulative_context.vix_5d_avg, snapshot.cumulative_context.usdkrw_5d_change_pct, snapshot.markets.us.nasdaq_pct, snapshot.macro.daily.us10y
- [수급 담당자] 저는 수급 담당자 입장에서 '반도체/AI·미 고금리 우려 속 KOSPI 중심 외국인 대규모 매도와 개인 저가매수가 대치하는 위험회피 수급 국면이다.' 의견을 유지합니다. 근거 숫자는 vix=23.2입니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.flow_summary.note, snapshot.korean_market_flow, snapshot.cumulative_context.kospi_5d_cum_pct, snapshot.cumulative_context.kospi_20d_cum_pct, snapshot.cumulative_context.usdkrw_5d_change_pct, snapshot.macro.daily.us10y, snapshot.macro.structural.hy_oas, snapshot.markets.volatility.vix
- [섹터 담당자] 저는 섹터 담당자 입장에서 'AI 자금난·인플레 우려 속 5일 누적 급락과 외국계 대량 매도로 위험회피 우세, 섹터별 수익률 미제공으로 선별 접근 필요.' 의견을 유지합니다. 근거 숫자는 foreign_net=-28966억, institution_net=-6512억입니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.news_headlines, snapshot.sector_moves, snapshot.markets.kr.kospi_pct, snapshot.markets.us.nasdaq_pct, snapshot.flow_summary.foreign_net, snapshot.flow_summary.institution_net, snapshot.cumulative_context.kospi_5d_cum_pct, snapshot.phase_two_signals.breadth_signal_score
- [리스크 담당자] 저는 리스크 담당자 입장에서 '코스피 5일 -8.27% 급락과 대규모 외국인 매도·VIX 23대 고착, 한국 중기 경기 둔화 배경이 겹쳐 방어적 리스크 관리가 필요합니다.' 의견을 유지합니다. 근거 숫자는 foreign_net=-28966억, institution_net=-6512억입니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.markets.kr.kospi_pct, snapshot.cumulative_context.kospi_5d_cum_pct, snapshot.cumulative_context.reversal_signal, snapshot.flow_summary.foreign_net, snapshot.flow_summary.institution_net, snapshot.cumulative_context.vix_5d_avg, snapshot.macro.daily.us10y, snapshot.macro.monthly.cpi_yoy
- [이익모멘텀 담당자] 저는 이익모멘텀 담당자 입장에서 'AI 자금난·누적 약세로 실적 하향 경계가 커졌으나 직접 하향 신호는 미확정이고 한국 중기 지표도 상충해 중립 관찰이 필요합니다.' 의견을 유지합니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.phase_two_signals.earnings_signal_score, snapshot.markets.us.nasdaq_pct, snapshot.markets.kr.kospi_pct, snapshot.cumulative_context.kospi_5d_cum_pct, snapshot.cumulative_context.kospi_20d_cum_pct, snapshot.news_headlines, snapshot.korea_macro_context, snapshot.macro.daily.us10y
- [브레드스 담당자] 저는 브레드스 담당자 입장에서 '국내 양지수 5·20일 누적 약세, 브레드스 급락(-4.80), 고변동성 지속 및 반전신호 부재로 위험회피 국면이 뚜렷함.' 의견을 유지합니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.phase_two_signals.breadth_signal_score, snapshot.cumulative_context.kospi_5d_cum_pct, snapshot.cumulative_context.kospi_20d_cum_pct, snapshot.cumulative_context.vix_5d_avg, snapshot.cumulative_context.reversal_signal, snapshot.markets.kr.kospi_pct, snapshot.markets.kr.kosdaq_pct, snapshot.markets.us.nasdaq_pct
- [유동성 담당자] 저는 유동성 담당자 입장에서 '고금리·미 물가 경계와 VIX 5일 평균 23대·외국인 대규모 이탈이 겹쳐 보수적 위험회피 구간입니다.' 의견을 유지합니다. 근거 숫자는 real_rate=2.79%, dxy=105.49입니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.macro.daily.us10y, snapshot.macro.structural.real_rate, snapshot.macro.monthly.pce_yoy, snapshot.macro.daily.dxy, snapshot.cumulative_context.usdkrw_5d_change_pct, snapshot.cumulative_context.vix_5d_avg, snapshot.macro.structural.hy_oas, snapshot.flow_summary.foreign_net
- 라운드 결론: 의장 정리: 오늘 다수 의견은 리스크 오프입니다. 근거는 KOSPI -5.36%, USD/KRW 1325.49(-0.40%), VIX 23.2, 외국인 -28966억이고, 뉴스는 금리·변동성·지정학 이슈 중심의 경계 톤입니다. 따라서 비중은 방어적으로 유지하고, 변동성 완화 전까지 공격적 확대는 미룹니다.

## 7) 이견 사항
- 수급 충격이 실적 전망 악화로 이어질 가능성: 다수=수급·리스크 담당자 등 다수는 코스피의 누적 하락과 외국인·기관 동반 매도를 근거로 방어적 대응에 무게를 뒀다., 소수=이익모멘텀 담당자는 AI 자금조달 우려에도 기업들의 광범위한 실적 전망 하향이 확인되지 않아 중립 판단을 유지했다., 에이전트=[이익모멘텀 담당자]
  - 의미: 단기 수급 악화는 거래로 확인되지만 약세의 지속 기간을 판단하려면 데이터센터 투자계획과 기업 실적 전망의 변화가 필요하다.

## 8) AI 원문 응답 (디버깅/검토용)
### 매크로 담당자
```text
{"agent_name": "MACRO", "core_claims": ["코스피 5일 누적 -8.27%(일간 -5.36%)·VIX 5일 평균 23.14와 미국 10년물 4.88%·CPI 전년비 3.73%·NFP -6.0은 위험회피를 시사하나, 나스닥(+1.09%) 상승과 일간 원/달러 하락(-0.40%)이 상충합니다.", "중기 배경인 한국 월별 지표는 2026년 10월 선행(-0.4p)·동행지수(-0.4p)·전산업생산(-2.12%)과 11월 소비자심리(-2.3p)가 전월 대비 둔화했으나, 10월 수출금액지수(전년 동월 대비 +107.6%)·실업률(전월 대비 -0.1%p)은 긍정적이라 일간 급락과 엇갈립니다.", "일간 외국인(-28966억원)·기관(-6512억원) 순매도와 원/달러 5일 누적 +1.05%가 부담이나, 한국 2026년 11월 CPI(전년 동월 대비 +2.73%) 맥락 판단과 지표 상충이 남아 추세나 비중을 단정하기 어렵습니다."], "korean_comment": "국내 증시 누적 약세·외국인 매도와 한국 월별 경기 둔화로 위험회피 우위이나, 미국 증시·수출 지표 상충으로 보수적 관찰이 필요합니다.", "regime_tag": "RISK_OFF", "evidence_ids": ["snapshot.korea_macro_context", "snapshot.market_summary.note", "snapshot.flow_summary.note", "snapshot.cumulative_context.kospi_5d_cum_pct", "snapshot.cumulative_context.vix_5d_avg", "snapshot.cumulative_context.usdkrw_5d_change_pct", "snapshot.markets.us.nasdaq_pct", "snapshot.macro.daily.us10y", "snapshot.macro.monthly.cpi_yoy", "snapshot.macro.monthly.nfp_change"], "confidence": "MED"}
```
### 수급 담당자
```text
{"agent_name": "FLOW", "core_claims": ["핵심 키워드(반도체/AI·연준/금리·환율/달러) 속 전체 외국인 -28,966억(KOSPI -26,647억 집중, KOSDAQ -2,319억)·기관 -6,512억 매도가 주도했다. 당일 원/달러 -0.40%에도 5일 +1.05%·미10년 4.88%·AI 자금난 부담에 단순 차익실현보다 비중축소 성격이 크다.", "개인 +26,885억(KOSPI +23,093·KOSDAQ +3,792억) 흡수는 5일(-8.27%)·20일(-4.76%) 누적 하락과 반전신호 부재 속 저가매수로 지속성이 제한적이다. 중기 한국 26.10월 선행(전월비 -0.4p)·생산(MoM -2.1%) 둔화와 실업률(전월비 -0.1%p)·수출금액지수(YoY +107.6%) 개선이 상충한다.", "미 VIX 23.25(5일 평균 23.14)는 미국 변동성 지표로 국내 변동성 직접 판단 제한적 (VKOSPI 미제공)이다. 연준금리 3.88%·HY OAS 3.76%·IG OAS 0.97% 속 스냅샷 us2y(4.245%)와 us_2y_yield(4.78%) 불일치 및 섹터·PMI 미제공에 유의해야 한다."], "korean_comment": "반도체/AI·미 고금리 우려 속 KOSPI 중심 외국인 대규모 매도와 개인 저가매수가 대치하는 위험회피 수급 국면이다.", "regime_tag": "RISK_OFF", "evidence_ids": ["snapshot.flow_summary.note", "snapshot.korean_market_flow", "snapshot.cumulative_context.kospi_5d_cum_pct", "snapshot.cumulative_context.kospi_20d_cum_pct", "snapshot.cumulative_context.usdkrw_5d_change_pct", "snapshot.macro.daily.us10y", "snapshot.macro.structural.hy_oas", "snapshot.markets.volatility.vix", "snapshot.news_headlines", "snapshot.korea_macro_context"], "confidence": "MED"}
```
### 섹터 담당자
```text
{"agent_name": "SECTOR", "core_claims": ["반도체·AI(데이터센터 자금난 우려·중 AI 추격)와 인플레 둔화 정체 헤드라인이 투자심리를 압박하며 코스피 -5.36%(5일 누적 -8.27%), 시장폭 -4.795로 약세 확산. 세부 섹터 등락은 n/a.", "2차전지·전기차는 영국의 대중 관세 인상 검토, 환율·유가 하락과 미 나스닥 +1.09%가 일부 완충이나, 외국인(-28,966억)·기관(-6,512억) 동반 매도와 VIX 23.25가 위험회피 우위 시사.", "중기 한국 거시는 2026년 10월 전산업생산(전월비 -2.12%)·소매판매(-4.20%) 및 11월 심리 부진이 부담이나, 10월 수출금액지수(전년동월비 +107.61%)·실업률(전월차 -0.1%p) 개선이 상충."], "korean_comment": "AI 자금난·인플레 우려 속 5일 누적 급락과 외국계 대량 매도로 위험회피 우세, 섹터별 수익률 미제공으로 선별 접근 필요.", "regime_tag": "RISK_OFF", "evidence_ids": ["snapshot.news_headlines", "snapshot.sector_moves", "snapshot.markets.kr.kospi_pct", "snapshot.markets.us.nasdaq_pct", "snapshot.flow_summary.foreign_net", "snapshot.flow_summary.institution_net", "snapshot.cumulative_context.kospi_5d_cum_pct", "snapshot.phase_two_signals.breadth_signal_score", "snapshot.markets.volatility.vix", "snapshot.korea_macro_context"], "confidence": "MED"}
```
### 리스크 담당자
```text
{"agent_name": "RISK", "core_claims": ["코스피 일간 -5.36%·5일 누적 -8.27%(20일 -4.76%, 반전신호 없음) 급락과 외국인 -28,966억·기관 -6,512억 동반 매도, VIX 23.25(5일 평균 23.14) 고착으로 단기 리스크가 뚜렷함.", "미국 10년물 4.88%·미 CPI 3.73%·NFP -6.0과 5일 원/달러 +1.05% 상승이 부담이나, 미 나스닥 +1.09%·HY OAS 3.76%는 전면 신용경색과 거리가 있는 상충 신호임.", "한국 중기 배경은 2026년 10월 전월비 경기·생산·소비(선행 -0.4p·소매 -4.2%)와 11월 전월비 심리가 부진하나, 10월 실업률(전월비 -0.1%p)·수출금액지수(전년동월비 +107.6%)는 상충하며 물가는 별도 판단 필요."], "korean_comment": "코스피 5일 -8.27% 급락과 대규모 외국인 매도·VIX 23대 고착, 한국 중기 경기 둔화 배경이 겹쳐 방어적 리스크 관리가 필요합니다.", "regime_tag": "RISK_OFF", "evidence_ids": ["snapshot.markets.kr.kospi_pct", "snapshot.cumulative_context.kospi_5d_cum_pct", "snapshot.cumulative_context.reversal_signal", "snapshot.flow_summary.foreign_net", "snapshot.flow_summary.institution_net", "snapshot.cumulative_context.vix_5d_avg", "snapshot.macro.daily.us10y", "snapshot.macro.monthly.cpi_yoy", "snapshot.macro.structural.hy_oas", "snapshot.korea_macro_context"], "confidence": "HIGH"}
```
### 이익모멘텀 담당자
```text
{"agent_name": "EARNINGS-REVISION", "core_claims": ["실적 신호 점수(0.0)와 미국 나스닥(+1.09%)상 광범위한 가이던스 하향은 미확정이나, 코스피 당일(-5.36%)과 5일(-8.27%)·20일(-4.76%) 누적 약세 및 AI 데이터센터 자금난 헤드라인이 실적 하향 경계를 키웁니다.", "일별 수급과 구분되는 한국 중기 배경은 2026년 10월 수출금액지수(전년동월비 +107.61%)가 긍정적이나, 2026년 10월 전산업생산(전월비 -2.12%)·설비투자(전월비 -0.87%) 및 2026년 11월 소비자심리(전월비 -2.3p)는 둔화해 상충합니다.", "미국 10년물 금리(4.88%)·미국 CPI(전년비 3.73%) 및 한국 2026년 10월 생산자물가(전년동월비 +7.21%, 비용·수요 맥락 확인 필요)는 마진 불확실성을 남겨, 단기 충격과 추세적 실적 변화의 구분 확인이 필요합니다."], "korean_comment": "AI 자금난·누적 약세로 실적 하향 경계가 커졌으나 직접 하향 신호는 미확정이고 한국 중기 지표도 상충해 중립 관찰이 필요합니다.", "regime_tag": "NEUTRAL", "evidence_ids": ["snapshot.phase_two_signals.earnings_signal_score", "snapshot.markets.us.nasdaq_pct", "snapshot.markets.kr.kospi_pct", "snapshot.cumulative_context.kospi_5d_cum_pct", "snapshot.cumulative_context.kospi_20d_cum_pct", "snapshot.news_headlines", "snapshot.korea_macro_context", "snapshot.macro.daily.us10y", "snapshot.macro.monthly.cpi_yoy"], "confidence": "LOW"}
```
### 브레드스 담당자
```text
{"agent_name": "BREADTH/TECHNICAL", "core_claims": ["코스피 5일 누적 -8.27%·20일 -4.76%, 코스닥 5일 -3.32% 하락과 브레드스 점수 -4.795, 반전신호 부재는 단기 노이즈를 넘어선 국내 추세 약화를 시사함.", "미국 나스닥(+1.09%)·S&P500(+0.28%) 강세에도 다우(-0.31%)와 국내 양지수 급락이 엇갈리고, VIX 5일 평균 23.14와 외인(-28,966억)·기관 동반 매도가 내부 취약성을 반영함.", "중기 배경인 한국 2026년 10월 선행·동행지수(전월비 -0.4p)·생산·소비(전월비 하락)와 11월 심리(전월비 하락)는 부진하나 10월 수출금액지수(전년동월비 +107.6%)·실업률(전월비 -0.1%p)은 양호해 상충함."], "korean_comment": "국내 양지수 5·20일 누적 약세, 브레드스 급락(-4.80), 고변동성 지속 및 반전신호 부재로 위험회피 국면이 뚜렷함.", "regime_tag": "RISK_OFF", "evidence_ids": ["snapshot.phase_two_signals.breadth_signal_score", "snapshot.cumulative_context.kospi_5d_cum_pct", "snapshot.cumulative_context.kospi_20d_cum_pct", "snapshot.cumulative_context.vix_5d_avg", "snapshot.cumulative_context.reversal_signal", "snapshot.markets.kr.kospi_pct", "snapshot.markets.kr.kosdaq_pct", "snapshot.markets.us.nasdaq_pct", "snapshot.flow_summary.foreign_net", "snapshot.korea_macro_context"], "confidence": "HIGH"}
```
### 유동성 담당자
```text
{"agent_name": "LIQUIDITY/POLICY", "core_claims": ["미 10년물 금리 4.88%·실질금리 2.79%와 미 PCE 전년비 3.84%·연준 굴스비의 물가 둔화 정체 경고로 긴축적 유동성 부담이 지속되고 있으며, DXY 105.49 및 5일 누적 원/달러 +1.05% 상승이 위험선호를 제약합니다.", "VIX 5일 평균 23.14의 고변동성 지속과 외국인 -28,966억원 순매도·AI 데이터센터 자금난 우려가 보수적 위험회피를 지지하나, HY OAS 3.76%의 안정적 신용스프레드와 유가 급락발 달러 일별 약세는 혼재 신호입니다.", "중기 배경인 한국 지표는 2026년 10월 전월비 경기·생산·소비와 11월 전월비 심리가 둔화됐으나 10월 실업률(전월비 -0.1%p)·수출금액지수(전년동월비 +107.61%)는 개선돼 상충하며, 11월 한국 CPI(전년동월비 +2.73%)는 맥락 확인이 필요합니다."], "korean_comment": "고금리·미 물가 경계와 VIX 5일 평균 23대·외국인 대규모 이탈이 겹쳐 보수적 위험회피 구간입니다.", "regime_tag": "RISK_OFF", "evidence_ids": ["snapshot.macro.daily.us10y", "snapshot.macro.structural.real_rate", "snapshot.macro.monthly.pce_yoy", "snapshot.macro.daily.dxy", "snapshot.cumulative_context.usdkrw_5d_change_pct", "snapshot.cumulative_context.vix_5d_avg", "snapshot.macro.structural.hy_oas", "snapshot.flow_summary.foreign_net", "snapshot.news_headlines", "snapshot.korea_macro_context"], "confidence": "MED"}
```