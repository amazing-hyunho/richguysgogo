# 데일리 AI 투자위원회 리포트

- 시장 기준일: **2026-12-20**
- 생성 시각(UTC): `2026-12-20T00:59:22.724489+00:00`

## 1) 한눈에 보기
- **위원회 합의**: 위원회는 엄격한 리스크 통제를 전제로 위험자산 비중 확대를 지지합니다.
- **국면 투표**: NEUTRAL=7, RISK_ON=0, RISK_OFF=0
- **다수 국면**: NEUTRAL

## 2) 운영 가이드
- [OpsGuidanceLevel.OK/유지] 확인된 모멘텀 주도주 중심으로 대응합니다.
- [OpsGuidanceLevel.CAUTION/주의] 변동성 한도를 기준으로 포지션 규모를 조절합니다.
- [OpsGuidanceLevel.AVOID/회피] 과열된 돌파 구간 추격 매수는 피합니다.

## 3) 시장/매크로 스냅샷
- **국내 지수**: KOSPI -0.06% / KOSDAQ +0.47%
- **미국 지수**: S&P500 +1.46% / NASDAQ +1.92% / DOW +1.23%
- **환율/변동성**: USD/KRW 1342.84 (+0.53%) / VIX 17.4
- **시장 요약 노트**: KOSPI -0.06%, USD/KRW 1342.84. Headlines loaded. Flows loaded.
- **수급 요약**: 외국인 -1878억 / 기관 +5475억 / 개인 -3988억
- **일간 매크로**: 미10년 4.98% / 미2년 4.29% / 2-10 0.69%p / DXY 106.29
- **월간 매크로**: 실업률 4.00% / CPI YoY 3.73% / Core CPI YoY 2.93% / PMI n/a
- **분기/구조**: GDP QoQ 연율 4.30% / 기준금리 3.88% / 실질금리 2.84%

## 4) 위원회 핵심 포인트
- 다수 국면 태그: RISK_ON.
  ↳ 출처: `regime_tuner`
- 12월 18일 기관은 5,475억원을 순매수했다. 외국인은 코스피에서 2,675억원을 순매도하고 코스닥에서 797억원을 순매수해 시장별 방향이 갈렸다.
  ↳ 출처: `flow_data, market_data`
- 원·달러 환율은 하루 0.53%, 5일간 1.481% 상승했다. 미국 증시 강세와 VIX의 5일 평균 하회에도 코스피는 0.06% 하락해 중립 판단의 확신을 낮췄다.
  ↳ 출처: `macro_daily, market_data, cumulative_context`

## 5) AI 에이전트 의견
### 매크로 담당자
- 한줄 요약: 미 증시 반등·VIX 완화에도 고금리·고환율과 한국 내수 월별 지표 둔화가 상충해 중립 레짐과 보수적 경계가 필요합니다.
- 국면 태그: NEUTRAL / 신뢰도: MED
- 핵심 주장: 미국 증시 강세(S&P500 +1.46%)·VIX 완화(17.39, 5일 평균 21.53)·코스피 20일 누적 +10.03%에도 미국 10년물 4.98%·PCE 전년비 3.84%·원/달러 5일 +1.48% 부담이 상존해 불확실성이 큽니다.
- 핵심 주장: 한국 월별 중기 배경은 2026년 10월 선행(-0.4p)·동행(-0.4p)과 전산업생산(-2.12%)·소매판매(-4.20%), 11월 소비자심리(-2.3p)가 전월 대비 둔화돼 11월 수출금액지수(전년 동월 대비 +105.62%) 및 일별·20일 증시 강세와 상충합니다.
- 핵심 주장: 미국 고용(-6.0) 둔화와 한국 2026년 11월 소비자물가(+2.73%)·10월 생산자물가(+7.21%, 전년 동월 대비)의 맥락 해석 필요성, 외국인 순매도(-1878억)를 감안해 중립 기조와 보수적 판단을 유지합니다.

### 수급 담당자
- 한줄 요약: 고환율·고금리 부담 속 외국인 KOSPI 차익매도를 기관이 방어하는 혼조 수급 국면이며 개인 매수 흡수는 부재합니다.
- 국면 태그: NEUTRAL / 신뢰도: MED
- 핵심 주장: [키워드: 고환율·추가긴축·반도체/AI] 기관 주도 장세로 전체(외-1878·기관+5475·개인-3988억) 중 외국인 매도는 KOSPI(-2675억·기관+4440·개인-2451) 집중, KOSDAQ은 외+797·기관+1035·개인-1537억. 개인 흡수 부재로 기관 단독 지속성 불확실.
- 핵심 주장: 외국인 KOSPI 매도는 20일 +10.03%(5일 +0.37%, 반전신호 없음) 급등 후 차익실현과 반도체/AI 경고에 고환율(5일 +1.48%, DXY 106.29)·고금리·추가긴축 우려(US10Y 4.98%, 연준 3.88%, 실질 2.84%) 환율성 유출이 겹친 결과며 HY 3.71·IG 0.99는 안정적.
- 핵심 주장: USD/KRW(1342.84 vs 1347.0)·US2Y(4.29% vs 4.81%) 불일치와 PMI 미제공에 유의하며, 미 VIX(17.39, 5일평균 21.53)로 국내 변동성 직접 판단 제한적 (VKOSPI 미제공). 한국 중기 배경은 26.10 생산·소비(전월비↓)와 26.11 수출금액지수(전년동월비 +105.6%) 상충.

### 섹터 담당자
- 한줄 요약: 수출·반도체 모멘텀과 미국 긴축·내수 둔화가 상충하며 섹터 등락 부재 속 중립적 차별화 장세로 판단합니다.
- 국면 태그: NEUTRAL / 신뢰도: MED
- 핵심 주장: 반도체·AI는 미국 나스닥(+1.92%) 강세와 고환율 우호 요인에도 AI 투자 경고·미국 긴축 우려가 상충하고, 2차전지·전기차는 영국 관세 완화 기대가 부각됐으며 섹터 등락은 미집계(n/a)입니다.
- 핵심 주장: 중기 한국 경기 배경은 2026년 10월 소매판매(전월비 -4.20%)·11월 소비자심리(전월비 -2.3p) 둔화로 내수 부담이 크나, 11월 수출금액지수(전년동월비 +105.62%) 강세가 상충합니다.
- 핵심 주장: 일별·누적 신호는 코스피 20일 +10.03% 추세와 기관 순매수(+5475억)가 지지하나, 외국인 코스피 매도(-2675억)·원/달러 5일 +1.48%·시장 폭(-1.328) 부진으로 중립적 차별화가 우세합니다.

### 리스크 담당자
- 한줄 요약: 변동성·신용 스프레드 안정으로 위험회피는 과잉이나 고금리·고환율과 한국 내수 둔화가 상충해 중립 유지.
- 국면 태그: NEUTRAL / 신뢰도: MED
- 핵심 주장: VIX(17.39)가 5일 평균(21.53) 대비 진정되고 VIX3M(20.29) 콘탱고와 HY OAS(3.71) 안정, 코스피 20일 +10.03%(반전신호 없음)로 급성 위험회피 근거는 약함.
- 핵심 주장: 다만 미국 10년물 금리 4.98%와 미국 PCE 3.84%에 따른 긴축 우려, 원/달러 5일 +1.48% 상승 및 외국인 순매도(-1,878억)가 단기 하방 리스크를 유지.
- 핵심 주장: 중기 한국 배경은 2026년 10월 선행·동행지수·전산업생산·소매판매 전월 대비 둔화와 2026년 11월 소비자심리 전월 대비 하락이 부담이나, 2026년 11월 수출금액지수는 전년 동월 대비 +105.62%로 상충.

### 이익모멘텀 담당자
- 한줄 요약: 수출·환율 이익 방어와 내수 둔화·AI 투자 경고가 상충해 실적 추정치 방향은 중립이며, 헤드라인의 추세화 여부 확인이 필요합니다.
- 국면 태그: NEUTRAL / 신뢰도: MED
- 핵심 주장: 실적 시그널(0.0)은 중립이며, 코스피 20일 누적 +10.03%(5일 +0.37%) 추세 속 맥쿼리 AI 투자 경고·관세 헤드라인의 실제 이익 추정치 훼손 여부는 추가 확인이 필요합니다.
- 핵심 주장: 중기 배경인 한국 2026년 11월 수출금액지수(전년동월비 +105.62%) 강세와 2026년 10월 전산업생산(-2.12%)·소매판매(-4.20%) 전월비 둔화가 상충하며, 10월 한국 생산자물가(전년동월비 +7.21%)는 마진 영향을 단정할 수 없습니다.
- 핵심 주장: 일별·다일간 신호에서는 원/달러 5일 +1.48% 상승과 나스닥 +1.92% 반등이 수출주 이익 방어를 지지하나, 미국 10년물 금리 4.98%·PCE 전년비 3.84%와 외국인 순매도가 내수·밸류에이션 부담을 높입니다.

### 브레드스 담당자
- 한줄 요약: 코스피 20일 상승 추세와 VIX 안정은 유지되나, 브레드스 약화(-1.328)와 외국인 매도·지수 확산 제한으로 중립 국면입니다.
- 국면 태그: NEUTRAL / 신뢰도: MED
- 핵심 주장: 코스피 20일 누적 +10.03% 및 추세반전 신호 부재로 중기 상승 추세는 유효하나, 5일 누적 +0.37%로 탄력이 둔화됐고 미국 증시 강세(S&P500 +1.46%·나스닥 +1.92%) 대비 코스피(-0.06%) 확산이 제한적입니다.
- 핵심 주장: 브레드스 신호(-1.328) 약화와 원/달러 5일 +1.48% 상승 속 외국인은 코스피(-2,675억) 매도·코스닥(+797억) 매수로 엇갈렸으나, 기관 순매수(+5,475억)와 VIX 17.39(5일 평균 21.53 하회) 안정이 하단을 지지합니다.
- 핵심 주장: 일별 수급과 구분되는 한국 중기 경기 배경은 2026년 10월 선행·동행지수·전산업생산·소매판매(전월 대비)와 11월 심리지수(전월 대비)가 부진한 반면 11월 수출금액지수(전년 동월 대비 +105.62%)는 개선돼 신호가 상충합니다.

### 유동성 담당자
- 한줄 요약: 고금리·강달러와 긴축 경계가 부담이나 신용스프레드와 일간 VIX는 안정적이어서 보수적 중립 기조가 타당합니다.
- 국면 태그: NEUTRAL / 신뢰도: MED
- 핵심 주장: 미 10년물 4.98%·실질금리 2.84%와 미 PCE 3.84%·CPI 3.73% 및 추가 긴축 경계로 정책 부담이 크며, DXY 106.29와 원/달러 5일 +1.48%(1342.84원) 강세가 위험선호를 제약합니다.
- 핵심 주장: 일간 VIX 17.39(VIX3M 20.29 하회)·HY OAS 3.71·유동성 점수 3.75는 신용경색 부재를 시사하나, VIX 5일 평균 21.53이 남아 보수적 중립 대응이 적절합니다.
- 핵심 주장: 중기 배경인 한국 월별 지표는 2026년 10월 선행·동행지수(전월차 -0.4p)와 11월 소비자심리(전월차 -2.3p)가 둔화됐으나, 11월 수출금액지수(전년동월비 +105.62%)는 강하고 11월 CPI(전년동월비 +2.73%)는 맥락 확인 구간으로 상충합니다.

## 6) 에이전트 회의록(1라운드)
- 라운드: 1
- 지표 활용 체크: 7/7명이 수치형 지표 근거를 인용했습니다.
- 진행 메모: 오늘은 7명 중 3명이 숫자 지표를 직접 언급했습니다. 분위기는 급하게 베팅하기보다, 근거를 확인하고 천천히 가자는 쪽으로 모였습니다.
- [매크로 담당자] 저는 매크로 담당자 입장에서 '미 증시 반등·VIX 완화에도 고금리·고환율과 한국 내수 월별 지표 둔화가 상충해 중립 레짐과 보수적 경계가 필요합니다.' 의견을 유지합니다. 근거 숫자는 vix=17.4, foreign_net=-1878억입니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.korea_macro_context, snapshot.markets.us.sp500_pct, snapshot.markets.volatility.vix, snapshot.flow_summary.foreign_net, snapshot.macro.daily.us10y, snapshot.macro.monthly.pce_yoy, snapshot.macro.monthly.nfp_change, snapshot.cumulative_context.kospi_20d_cum_pct
- [수급 담당자] 저는 수급 담당자 입장에서 '고환율·고금리 부담 속 외국인 KOSPI 차익매도를 기관이 방어하는 혼조 수급 국면이며 개인 매수 흡수는 부재합니다.' 의견을 유지합니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.flow_summary.note, snapshot.korean_market_flow, snapshot.news_headlines, snapshot.markets.fx.usdkrw, snapshot.macro.daily.usdkrw, snapshot.macro.daily.us10y, snapshot.macro.daily.vix, snapshot.macro.structural.hy_oas
- [섹터 담당자] 저는 섹터 담당자 입장에서 '수출·반도체 모멘텀과 미국 긴축·내수 둔화가 상충하며 섹터 등락 부재 속 중립적 차별화 장세로 판단합니다.' 의견을 유지합니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.news_headlines, snapshot.sector_moves, snapshot.markets.us.nasdaq_pct, snapshot.korea_macro_context, snapshot.cumulative_context.kospi_20d_cum_pct, snapshot.cumulative_context.usdkrw_5d_change_pct, snapshot.flow_summary.note, snapshot.phase_two_signals.breadth_signal_score
- [리스크 담당자] 저는 리스크 담당자 입장에서 '변동성·신용 스프레드 안정으로 위험회피는 과잉이나 고금리·고환율과 한국 내수 둔화가 상충해 중립 유지.' 의견을 유지합니다. 근거 숫자는 vix=17.4입니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.markets.volatility.vix, snapshot.macro.daily.vix3m, snapshot.cumulative_context.vix_5d_avg, snapshot.macro.structural.hy_oas, snapshot.cumulative_context.note, snapshot.macro.daily.us10y, snapshot.macro.monthly.pce_yoy, snapshot.cumulative_context.usdkrw_5d_change_pct
- [이익모멘텀 담당자] 저는 이익모멘텀 담당자 입장에서 '수출·환율 이익 방어와 내수 둔화·AI 투자 경고가 상충해 실적 추정치 방향은 중립이며, 헤드라인의 추세화 여부 확인이 필요합니다.' 의견을 유지합니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.phase_two_signals.earnings_signal_score, snapshot.news_headlines, snapshot.korea_macro_context, snapshot.cumulative_context.kospi_20d_cum_pct, snapshot.cumulative_context.kospi_5d_cum_pct, snapshot.cumulative_context.usdkrw_5d_change_pct, snapshot.markets.us.nasdaq_pct, snapshot.macro.daily.us10y
- [브레드스 담당자] 저는 브레드스 담당자 입장에서 '코스피 20일 상승 추세와 VIX 안정은 유지되나, 브레드스 약화(-1.328)와 외국인 매도·지수 확산 제한으로 중립 국면입니다.' 의견을 유지합니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.cumulative_context.kospi_20d_cum_pct, snapshot.cumulative_context.kospi_5d_cum_pct, snapshot.cumulative_context.reversal_signal, snapshot.markets.kr.kospi_pct, snapshot.markets.us.sp500_pct, snapshot.phase_two_signals.breadth_signal_score, snapshot.cumulative_context.usdkrw_5d_change_pct, snapshot.korean_market_flow
- [유동성 담당자] 저는 유동성 담당자 입장에서 '고금리·강달러와 긴축 경계가 부담이나 신용스프레드와 일간 VIX는 안정적이어서 보수적 중립 기조가 타당합니다.' 의견을 유지합니다. 근거 숫자는 real_rate=2.84%, dxy=106.29입니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.macro.daily.us10y, snapshot.macro.structural.real_rate, snapshot.macro.monthly.pce_yoy, snapshot.macro.daily.dxy, snapshot.cumulative_context.usdkrw_5d_change_pct, snapshot.cumulative_context.vix_5d_avg, snapshot.macro.structural.hy_oas, snapshot.phase_two_signals.liquidity_signal_score
- 라운드 결론: 의장 정리: 오늘 다수 의견은 중립입니다. 근거는 KOSPI -0.06%, USD/KRW 1342.84(+0.53%), VIX 17.4, 외국인 -1878억이고, 뉴스는 금리·변동성·지정학 이슈 중심의 경계 톤입니다. 따라서 중립 비중을 유지하면서 확인된 시그널에서만 선별 대응합니다.

## 7) 이견 사항
- 미국 증시 반등과 국내 수급의 괴리: 다수=위원 7명 모두 중립 의견이다. 수급 담당자는 기관의 코스피 방어를, 매크로 담당자는 고금리·고환율과 국내 월별 내수 지표 둔화를 강조했다., 소수=별도 소수 의견은 없었다. 리스크 담당자는 VIX가 5일 평균을 밑돌아 급격한 위험회피를 뒷받침하는 근거가 약하다고 봤다., 에이전트=[해당 없음]
  - 의미: 미국 증시 반등과 낮은 VIX에도 코스피 외국인 매도가 이어질 수 있어 환율과 시장별 수급을 함께 확인해야 한다.

## 8) AI 원문 응답 (디버깅/검토용)
### 매크로 담당자
```text
{"agent_name": "MACRO", "core_claims": ["미국 증시 강세(S&P500 +1.46%)·VIX 완화(17.39, 5일 평균 21.53)·코스피 20일 누적 +10.03%에도 미국 10년물 4.98%·PCE 전년비 3.84%·원/달러 5일 +1.48% 부담이 상존해 불확실성이 큽니다.", "한국 월별 중기 배경은 2026년 10월 선행(-0.4p)·동행(-0.4p)과 전산업생산(-2.12%)·소매판매(-4.20%), 11월 소비자심리(-2.3p)가 전월 대비 둔화돼 11월 수출금액지수(전년 동월 대비 +105.62%) 및 일별·20일 증시 강세와 상충합니다.", "미국 고용(-6.0) 둔화와 한국 2026년 11월 소비자물가(+2.73%)·10월 생산자물가(+7.21%, 전년 동월 대비)의 맥락 해석 필요성, 외국인 순매도(-1878억)를 감안해 중립 기조와 보수적 판단을 유지합니다."], "korean_comment": "미 증시 반등·VIX 완화에도 고금리·고환율과 한국 내수 월별 지표 둔화가 상충해 중립 레짐과 보수적 경계가 필요합니다.", "regime_tag": "NEUTRAL", "evidence_ids": ["snapshot.korea_macro_context", "snapshot.markets.us.sp500_pct", "snapshot.markets.volatility.vix", "snapshot.flow_summary.foreign_net", "snapshot.macro.daily.us10y", "snapshot.macro.monthly.pce_yoy", "snapshot.macro.monthly.nfp_change", "snapshot.cumulative_context.kospi_20d_cum_pct", "snapshot.cumulative_context.usdkrw_5d_change_pct", "snapshot.cumulative_context.vix_5d_avg"], "confidence": "MED"}
```
### 수급 담당자
```text
{"agent_name": "FLOW", "core_claims": ["[키워드: 고환율·추가긴축·반도체/AI] 기관 주도 장세로 전체(외-1878·기관+5475·개인-3988억) 중 외국인 매도는 KOSPI(-2675억·기관+4440·개인-2451) 집중, KOSDAQ은 외+797·기관+1035·개인-1537억. 개인 흡수 부재로 기관 단독 지속성 불확실.", "외국인 KOSPI 매도는 20일 +10.03%(5일 +0.37%, 반전신호 없음) 급등 후 차익실현과 반도체/AI 경고에 고환율(5일 +1.48%, DXY 106.29)·고금리·추가긴축 우려(US10Y 4.98%, 연준 3.88%, 실질 2.84%) 환율성 유출이 겹친 결과며 HY 3.71·IG 0.99는 안정적.", "USD/KRW(1342.84 vs 1347.0)·US2Y(4.29% vs 4.81%) 불일치와 PMI 미제공에 유의하며, 미 VIX(17.39, 5일평균 21.53)로 국내 변동성 직접 판단 제한적 (VKOSPI 미제공). 한국 중기 배경은 26.10 생산·소비(전월비↓)와 26.11 수출금액지수(전년동월비 +105.6%) 상충."], "korean_comment": "고환율·고금리 부담 속 외국인 KOSPI 차익매도를 기관이 방어하는 혼조 수급 국면이며 개인 매수 흡수는 부재합니다.", "regime_tag": "NEUTRAL", "evidence_ids": ["snapshot.flow_summary.note", "snapshot.korean_market_flow", "snapshot.news_headlines", "snapshot.markets.fx.usdkrw", "snapshot.macro.daily.usdkrw", "snapshot.macro.daily.us10y", "snapshot.macro.daily.vix", "snapshot.macro.structural.hy_oas", "snapshot.cumulative_context.note", "snapshot.korea_macro_context"], "confidence": "MED"}
```
### 섹터 담당자
```text
{"agent_name": "SECTOR", "core_claims": ["반도체·AI는 미국 나스닥(+1.92%) 강세와 고환율 우호 요인에도 AI 투자 경고·미국 긴축 우려가 상충하고, 2차전지·전기차는 영국 관세 완화 기대가 부각됐으며 섹터 등락은 미집계(n/a)입니다.", "중기 한국 경기 배경은 2026년 10월 소매판매(전월비 -4.20%)·11월 소비자심리(전월비 -2.3p) 둔화로 내수 부담이 크나, 11월 수출금액지수(전년동월비 +105.62%) 강세가 상충합니다.", "일별·누적 신호는 코스피 20일 +10.03% 추세와 기관 순매수(+5475억)가 지지하나, 외국인 코스피 매도(-2675억)·원/달러 5일 +1.48%·시장 폭(-1.328) 부진으로 중립적 차별화가 우세합니다."], "korean_comment": "수출·반도체 모멘텀과 미국 긴축·내수 둔화가 상충하며 섹터 등락 부재 속 중립적 차별화 장세로 판단합니다.", "regime_tag": "NEUTRAL", "evidence_ids": ["snapshot.news_headlines", "snapshot.sector_moves", "snapshot.markets.us.nasdaq_pct", "snapshot.korea_macro_context", "snapshot.cumulative_context.kospi_20d_cum_pct", "snapshot.cumulative_context.usdkrw_5d_change_pct", "snapshot.flow_summary.note", "snapshot.phase_two_signals.breadth_signal_score", "snapshot.macro.daily.us10y", "snapshot.macro.monthly.pce_yoy"], "confidence": "MED"}
```
### 리스크 담당자
```text
{"agent_name": "RISK", "core_claims": ["VIX(17.39)가 5일 평균(21.53) 대비 진정되고 VIX3M(20.29) 콘탱고와 HY OAS(3.71) 안정, 코스피 20일 +10.03%(반전신호 없음)로 급성 위험회피 근거는 약함.", "다만 미국 10년물 금리 4.98%와 미국 PCE 3.84%에 따른 긴축 우려, 원/달러 5일 +1.48% 상승 및 외국인 순매도(-1,878억)가 단기 하방 리스크를 유지.", "중기 한국 배경은 2026년 10월 선행·동행지수·전산업생산·소매판매 전월 대비 둔화와 2026년 11월 소비자심리 전월 대비 하락이 부담이나, 2026년 11월 수출금액지수는 전년 동월 대비 +105.62%로 상충."], "korean_comment": "변동성·신용 스프레드 안정으로 위험회피는 과잉이나 고금리·고환율과 한국 내수 둔화가 상충해 중립 유지.", "regime_tag": "NEUTRAL", "evidence_ids": ["snapshot.markets.volatility.vix", "snapshot.macro.daily.vix3m", "snapshot.cumulative_context.vix_5d_avg", "snapshot.macro.structural.hy_oas", "snapshot.cumulative_context.note", "snapshot.macro.daily.us10y", "snapshot.macro.monthly.pce_yoy", "snapshot.cumulative_context.usdkrw_5d_change_pct", "snapshot.flow_summary.foreign_net", "snapshot.korea_macro_context"], "confidence": "MED"}
```
### 이익모멘텀 담당자
```text
{"agent_name": "EARNINGS-REVISION", "core_claims": ["실적 시그널(0.0)은 중립이며, 코스피 20일 누적 +10.03%(5일 +0.37%) 추세 속 맥쿼리 AI 투자 경고·관세 헤드라인의 실제 이익 추정치 훼손 여부는 추가 확인이 필요합니다.", "중기 배경인 한국 2026년 11월 수출금액지수(전년동월비 +105.62%) 강세와 2026년 10월 전산업생산(-2.12%)·소매판매(-4.20%) 전월비 둔화가 상충하며, 10월 한국 생산자물가(전년동월비 +7.21%)는 마진 영향을 단정할 수 없습니다.", "일별·다일간 신호에서는 원/달러 5일 +1.48% 상승과 나스닥 +1.92% 반등이 수출주 이익 방어를 지지하나, 미국 10년물 금리 4.98%·PCE 전년비 3.84%와 외국인 순매도가 내수·밸류에이션 부담을 높입니다."], "korean_comment": "수출·환율 이익 방어와 내수 둔화·AI 투자 경고가 상충해 실적 추정치 방향은 중립이며, 헤드라인의 추세화 여부 확인이 필요합니다.", "regime_tag": "NEUTRAL", "evidence_ids": ["snapshot.phase_two_signals.earnings_signal_score", "snapshot.news_headlines", "snapshot.korea_macro_context", "snapshot.cumulative_context.kospi_20d_cum_pct", "snapshot.cumulative_context.kospi_5d_cum_pct", "snapshot.cumulative_context.usdkrw_5d_change_pct", "snapshot.markets.us.nasdaq_pct", "snapshot.macro.daily.us10y", "snapshot.macro.monthly.pce_yoy", "snapshot.flow_summary.foreign_net"], "confidence": "MED"}
```
### 브레드스 담당자
```text
{"agent_name": "BREADTH/TECHNICAL", "core_claims": ["코스피 20일 누적 +10.03% 및 추세반전 신호 부재로 중기 상승 추세는 유효하나, 5일 누적 +0.37%로 탄력이 둔화됐고 미국 증시 강세(S&P500 +1.46%·나스닥 +1.92%) 대비 코스피(-0.06%) 확산이 제한적입니다.", "브레드스 신호(-1.328) 약화와 원/달러 5일 +1.48% 상승 속 외국인은 코스피(-2,675억) 매도·코스닥(+797억) 매수로 엇갈렸으나, 기관 순매수(+5,475억)와 VIX 17.39(5일 평균 21.53 하회) 안정이 하단을 지지합니다.", "일별 수급과 구분되는 한국 중기 경기 배경은 2026년 10월 선행·동행지수·전산업생산·소매판매(전월 대비)와 11월 심리지수(전월 대비)가 부진한 반면 11월 수출금액지수(전년 동월 대비 +105.62%)는 개선돼 신호가 상충합니다."], "korean_comment": "코스피 20일 상승 추세와 VIX 안정은 유지되나, 브레드스 약화(-1.328)와 외국인 매도·지수 확산 제한으로 중립 국면입니다.", "regime_tag": "NEUTRAL", "evidence_ids": ["snapshot.cumulative_context.kospi_20d_cum_pct", "snapshot.cumulative_context.kospi_5d_cum_pct", "snapshot.cumulative_context.reversal_signal", "snapshot.markets.kr.kospi_pct", "snapshot.markets.us.sp500_pct", "snapshot.phase_two_signals.breadth_signal_score", "snapshot.cumulative_context.usdkrw_5d_change_pct", "snapshot.korean_market_flow", "snapshot.cumulative_context.vix_5d_avg", "snapshot.korea_macro_context"], "confidence": "MED"}
```
### 유동성 담당자
```text
{"agent_name": "LIQUIDITY/POLICY", "core_claims": ["미 10년물 4.98%·실질금리 2.84%와 미 PCE 3.84%·CPI 3.73% 및 추가 긴축 경계로 정책 부담이 크며, DXY 106.29와 원/달러 5일 +1.48%(1342.84원) 강세가 위험선호를 제약합니다.", "일간 VIX 17.39(VIX3M 20.29 하회)·HY OAS 3.71·유동성 점수 3.75는 신용경색 부재를 시사하나, VIX 5일 평균 21.53이 남아 보수적 중립 대응이 적절합니다.", "중기 배경인 한국 월별 지표는 2026년 10월 선행·동행지수(전월차 -0.4p)와 11월 소비자심리(전월차 -2.3p)가 둔화됐으나, 11월 수출금액지수(전년동월비 +105.62%)는 강하고 11월 CPI(전년동월비 +2.73%)는 맥락 확인 구간으로 상충합니다."], "korean_comment": "고금리·강달러와 긴축 경계가 부담이나 신용스프레드와 일간 VIX는 안정적이어서 보수적 중립 기조가 타당합니다.", "regime_tag": "NEUTRAL", "evidence_ids": ["snapshot.macro.daily.us10y", "snapshot.macro.structural.real_rate", "snapshot.macro.monthly.pce_yoy", "snapshot.macro.daily.dxy", "snapshot.cumulative_context.usdkrw_5d_change_pct", "snapshot.cumulative_context.vix_5d_avg", "snapshot.macro.structural.hy_oas", "snapshot.phase_two_signals.liquidity_signal_score", "snapshot.news_headlines", "snapshot.korea_macro_context"], "confidence": "MED"}
```