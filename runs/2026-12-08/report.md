# 데일리 AI 투자위원회 리포트

- 시장 기준일: **2026-12-08**
- 생성 시각(UTC): `2026-12-08T02:20:29.411629+00:00`

## 1) 한눈에 보기
- **위원회 합의**: 코스피와 코스닥이 동반 상승했으나 외국인이 양 시장에서 순매도하고 미국 변동성 지표가 5일 평균을 웃돌아, FOMC 전까지 국내 매수 주체가 지탱하는 중립 장세로 판단한다.
- **국면 투표**: NEUTRAL=6, RISK_ON=0, RISK_OFF=1
- **다수 국면**: NEUTRAL

## 2) 운영 가이드
- [OpsGuidanceLevel.OK/유지] 중립 기조에서 코스피 기관 순매수와 양 시장 외국인 수급을 확인한다.
- [OpsGuidanceLevel.CAUTION/주의] FOMC·미국 CPI·브로드컴 실적 전후 원·달러와 VIX의 반응을 점검한다.
- [OpsGuidanceLevel.AVOID/회피] 하루 지수 상승이나 AI 추론 보도에 근거한 추격 매수를 피한다.

## 3) 시장/매크로 스냅샷
- **국내 지수**: KOSPI +0.94% / KOSDAQ +0.54%
- **미국 지수**: S&P500 -1.02% / NASDAQ -1.49% / DOW -0.67%
- **환율/변동성**: USD/KRW 1312.79 (+0.16%) / VIX 23.3
- **시장 요약 노트**: KOSPI 0.94%, USD/KRW 1312.79. Headlines loaded. Flows loaded.
- **수급 요약**: 외국인 -6078억 / 기관 +2070억 / 개인 +1747억
- **일간 매크로**: 미10년 5.00% / 미2년 4.23% / 2-10 0.77%p / DXY 104.68
- **월간 매크로**: 실업률 4.00% / CPI YoY 4.08% / Core CPI YoY 2.87% / PMI n/a
- **분기/구조**: GDP QoQ 연율 4.30% / 기준금리 3.88% / 실질금리 2.88%

## 4) 위원회 핵심 포인트
- 코스피는 0.94%, 코스닥은 0.54% 올랐다. 외국인은 합계 6,078억원을 순매도했고, 코스피에서는 기관이 2,490억원, 코스닥에서는 개인이 1,597억원을 순매수했다.
  ↳ 출처: `market_data, flow_data`
- 원·달러는 당일 0.16% 올랐지만 5일간 1.106% 하락했다. VIX는 23.26으로 5일 평균 21.058을 웃돌아 FOMC를 앞둔 경계감을 뒷받침한다.
  ↳ 출처: `macro_daily, cumulative_context, news`
- 한국의 10월 경기·생산·소비와 11월 심리는 전월 대비 약해졌다. 10월 실업률 하락과 수출금액지수의 전년 동월 대비 상승은 중기 경기 신호가 엇갈림을 보여준다.
  ↳ 출처: `korea_macro_context`

## 5) AI 에이전트 의견
### 매크로 담당자
- 한줄 요약: 미 금리·물가·VIX 부담과 한국 월별 내수 둔화가 코스피·수출·신용 안정과 상충해 FOMC 전 중립 관망이 적절합니다.
- 국면 태그: NEUTRAL / 신뢰도: LOW
- 핵심 주장: 미국 10년물 금리 5.00%, 미국 CPI 전년비 4.08%와 NFP -6.0이 엇갈리는 가운데 미 증시 하락과 VIX 23.26(5일 평균 21.06)이 변동성 경계를 키우나, HY OAS 3.55와 5일 원화 강세(-1.11%)로 전면 위험회피 단정은 어렵습니다.
- 핵심 주장: 한국 중기 배경은 2026년 10월 선행(-0.4p)·생산(-2.12%)·소매(-4.20%, 전월비)와 11월 소비자심리(-2.3p, 전월비)가 둔화됐으나 10월 수출금액지수(전년동월비 +107.6%)·실업률(전월비 -0.1%p)은 양호해 일별 코스피 상승(+0.94%)과 상충합니다.
- 핵심 주장: 코스피 20일 누적(+1.87%)은 양호하나 5일 누적(-0.03%)·외국인 순매도(-6,078억), 한국 2026년 11월 CPI(전년동월비 +2.73%, 맥락 확인)와 FOMC·미국 CPI 대기로 불확실성이 커 방향성·비중 확정은 보류합니다.

### 수급 담당자
- 한줄 요약: FOMC·고금리·AI 경계로 외인이 KOSPI 중심 매도했으나 기관 방어와 안정적 5일 환율·신용스프레드로 중립 수급 유지.
- 국면 태그: NEUTRAL / 신뢰도: MED
- 핵심 주장: [핵심: 연준/금리·반도체/AI·환율] 전체 외인 -6078억 중 KOSPI -4883억 집중 매도. 5일 환율 -1.11%(1312.79·매크로 1314.98원 괴리)와 안정적 HY·IG OAS(3.55·0.94) 감안 시 환율 이탈보다 FOMC·미10Y 5.00%·AI경쟁 경계 비중조절 성격.
- 핵심 주장: KOSPI는 기관(+2490억, 전체 +2070억)·개인(+150억)이 받아 +0.94%(5일 -0.03%·20일 +1.87%) 방어. KOSDAQ은 외인 -1195억·기관 -420억 속 개인 +1597억(전체 +1747억) 유입이나 5일 -2.62% 약세로 단독 흡수 지속성 제한적.
- 핵심 주장: 미 VIX 23.26(5일 21.06)은 미국 변동성으로 국내 변동성 직접 판단 제한적 (VKOSPI 미제공). 미 기준금리 3.88%와 구분되는 중기 한국 10~11월 경기·심리·생산·소비(전월비) 부진·10월 실업률(전월비)·수출금액(전년비) 호조가 상충.

### 섹터 담당자
- 한줄 요약: 반도체/AI·건설 및 FOMC·CPI 경계와 엇갈린 수급·누적 흐름을 감안해 중립 스탠스로 섹터 차별화를 주시함.
- 국면 태그: NEUTRAL / 신뢰도: MED
- 핵심 주장: 헤드라인 핵심 섹터는 반도체/AI(브로드컴·AI 추론 경쟁)와 건설(공사비 상승·경기 위축)이며, 섹터 등락 데이터(n/a) 부재 속 나스닥(-1.49%) 약세와 코스피(+0.94%, 20일 +1.87%)·외국인 순매도(-6078억)가 엇갈림.
- 핵심 주장: FOMC·미국 CPI·환율(1312.79원) 경계 속 미국 10년물 금리 5.00%와 VIX 23.26(5일 평균 21.06)이 높아, 반도체/AI 등 금리 민감 성장주와 비용 부담 업종 중심의 변동성 장세가 이어짐.
- 핵심 주장: 중기 배경인 한국 지표는 2026년 10월 전월 대비 경기·생산·소비와 11월 전월 대비 심리가 부진하나, 10월 실업률(전월 대비)·수출금액지수(전년 동월 대비)는 양호하고 11월 CPI·10월 PPI(전년 동월 대비)는 맥락 확인이 필요함.

### 리스크 담당자
- 한줄 요약: 고금리·VIX 상승과 외국인 매도로 경계감은 높으나 신용스프레드·환율·20일 추세가 견조해 중립 유지.
- 국면 태그: NEUTRAL / 신뢰도: MED
- 핵심 주장: 미국 10년물 금리(5.00%)·VIX(23.26, 5일 평균 21.06) 상승과 외국인 순매도(-6,078억)로 FOMC 전 경계감이 크나, HY OAS(3.55)·VIX 기간구조(VIX3M 23.80)와 원/달러 5일(-1.11%) 흐름은 시스템 위기와 거리가 멂.
- 핵심 주장: 미 증시 하락(나스닥 -1.49%)에도 코스피는 일별 +0.94%·20일 누적 +1.87%(5일 -0.03%, 반전신호 없음)로 추세를 유지해, 일시 변동성 확대(5일 평균 진폭 2.14%)만으로 RISK_OFF 단정은 과잉반응임.
- 핵심 주장: 중기 한국 거시는 2026년 10월 전산업생산(-2.12% 전월비)·선행지수(-0.4p 전월비)와 11월 소비심리(-2.3p 전월비)가 둔화됐으나, 10월 실업률(2.5%, -0.1%p 전월비)·수출금액지수(+107.61% 전년비)가 상충하며 11월 CPI(+2.73% 전년비)는 맥락 확인이 필요함.

### 이익모멘텀 담당자
- 한줄 요약: 실적 신호 중립 속 한국 수출·내수 지표가 상충해 브로드컴 가이던스 등 추세적 추정치 변화 확인이 우선입니다.
- 국면 태그: NEUTRAL / 신뢰도: MED
- 핵심 주장: 실적 신호(0.0)가 중립이고 AI 추론 경쟁 보도는 단기 헤드라인 성격이 커, 브로드컴 실적·가이던스 확인 전까지 추세적 추정치 상향으로 단정하기 어렵습니다.
- 핵심 주장: 중기 배경인 한국 수출금액지수(2026년 10월, 전년 동월 대비 +107.6%)와 달리 한국 전산업생산(-2.1%)·설비투자(-0.9%)·소매판매(-4.2%)(2026년 10월, 전월 대비)는 둔화했고, 생산자물가(2026년 10월, 전년 동월 대비 +7.2%)는 비용·수요 맥락 확인이 필요합니다.
- 핵심 주장: 일별 수급·시장에서는 코스피 반등(+0.94%)에도 외국인 순매도(-6078억), 나스닥 하락(-1.49%), 미 10년물 5.00%가 부담이며, 5일(-0.03%)·20일(+1.87%) 누적 흐름도 실적 주도 추세 전환 전 단계입니다.

### 브레드스 담당자
- 한줄 요약: 코스피 20일 추세는 완만하나 미 증시 약세·고변동성·외국인 매도로 확산 질이 낮아 중립 국면입니다.
- 국면 태그: NEUTRAL / 신뢰도: MED
- 핵심 주장: 코스피(+0.94%)·코스닥(+0.54%)이 당일 반등했으나 미 증시(S&P500 -1.02%, 나스닥 -1.49%)와 괴리가 크고, 코스피 20일 누적(+1.87%) 대비 5일 누적(-0.03%)·반전신호 부재로 확산 탄력은 제한적입니다.
- 핵심 주장: VIX 23.26(5일 평균 21.06)과 코스피 20일 변동성 3.51로 변동성 부담이 높고, 외국인 -6,078억원 동반 순매도 속 기관·개인 방어에 그쳐 내부 수급의 질은 취약합니다.
- 핵심 주장: 중기 한국 거시는 2026년 10월 선행·동행지수(전월비 각 -0.4p)·전산업생산(전월비 -2.12%)과 11월 소비자심리(전월비 -2.3p)가 둔화됐으나, 10월 실업률(전월비 -0.1%p)·수출금액지수(전년동월비 +107.61%) 개선이 상충합니다.

### 유동성 담당자
- 한줄 요약: 미 10년물 5%·VIX 5일 평균 21 상회와 FOMC 경계감으로 보수적 위험회피 우세이나 신용스프레드는 안정적입니다.
- 국면 태그: RISK_OFF / 신뢰도: MED
- 핵심 주장: 미국 10년물 금리 5.00%·실질금리 2.88%와 미 CPI 전년 대비 4.08%가 FOMC·CPI 발표 전 정책 불확실성을 키워 긴축적 유동성 부담이 큽니다.
- 핵심 주장: VIX 23.26(5일 평균 21.06)과 달러지수 104.68이 위험선호를 제약하나, 원/달러 5일 -1.11% 안정과 HY OAS 3.55%는 급격한 신용경색 부재를 시사합니다.
- 핵심 주장: 중기 배경인 한국 월별 지표는 2026년 10~11월 전월 대비 경기·심리 둔화와 10월 실업률(전월 대비)·수출금액지수(전년 동월 대비) 개선이 상충하며, 11월 한국 CPI(+2.73%, 전년 동월 대비)는 맥락 해석이 필요합니다.

## 6) 에이전트 회의록(1라운드)
- 라운드: 1
- 지표 활용 체크: 7/7명이 수치형 지표 근거를 인용했습니다.
- 진행 메모: 오늘은 7명 중 6명이 숫자 지표를 직접 언급했습니다. 분위기는 급하게 베팅하기보다, 근거를 확인하고 천천히 가자는 쪽으로 모였습니다.
- [매크로 담당자] 저는 매크로 담당자 입장에서 '미 금리·물가·VIX 부담과 한국 월별 내수 둔화가 코스피·수출·신용 안정과 상충해 FOMC 전 중립 관망이 적절합니다.' 의견을 유지합니다. 근거 숫자는 kospi_change_pct=+0.94%, foreign_net=-6078억입니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.korea_macro_context, snapshot.market_summary.kospi_change_pct, snapshot.flow_summary.foreign_net, snapshot.macro.daily.us10y, snapshot.macro.daily.vix, snapshot.macro.monthly.cpi_yoy, snapshot.macro.monthly.nfp_change, snapshot.macro.structural.hy_oas
- [수급 담당자] 저는 수급 담당자 입장에서 'FOMC·고금리·AI 경계로 외인이 KOSPI 중심 매도했으나 기관 방어와 안정적 5일 환율·신용스프레드로 중립 수급 유지.' 의견을 유지합니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.flow_summary.note, snapshot.korean_market_flow, snapshot.news_headlines, snapshot.markets.fx.usdkrw, snapshot.macro.daily.us10y, snapshot.macro.daily.vix, snapshot.macro.structural.hy_oas, snapshot.cumulative_context.kospi_20d_cum_pct
- [섹터 담당자] 저는 섹터 담당자 입장에서 '반도체/AI·건설 및 FOMC·CPI 경계와 엇갈린 수급·누적 흐름을 감안해 중립 스탠스로 섹터 차별화를 주시함.' 의견을 유지합니다. 근거 숫자는 foreign_net=-6078억, vix=23.3입니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.news_headlines, snapshot.sector_moves, snapshot.market_summary.note, snapshot.markets.us.nasdaq_pct, snapshot.flow_summary.foreign_net, snapshot.macro.daily.us10y, snapshot.markets.volatility.vix, snapshot.cumulative_context.kospi_20d_cum_pct
- [리스크 담당자] 저는 리스크 담당자 입장에서 '고금리·VIX 상승과 외국인 매도로 경계감은 높으나 신용스프레드·환율·20일 추세가 견조해 중립 유지.' 의견을 유지합니다. 근거 숫자는 vix=23.3, foreign_net=-6078억입니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.markets.volatility.vix, snapshot.macro.daily.us10y, snapshot.macro.daily.vix3m, snapshot.macro.structural.hy_oas, snapshot.flow_summary.foreign_net, snapshot.markets.us.nasdaq_pct, snapshot.cumulative_context.kospi_20d_cum_pct, snapshot.cumulative_context.usdkrw_5d_change_pct
- [이익모멘텀 담당자] 저는 이익모멘텀 담당자 입장에서 '실적 신호 중립 속 한국 수출·내수 지표가 상충해 브로드컴 가이던스 등 추세적 추정치 변화 확인이 우선입니다.' 의견을 유지합니다. 근거 숫자는 foreign_net=-6078억입니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.phase_two_signals.earnings_signal_score, snapshot.news_headlines, snapshot.korea_macro_context, snapshot.markets.kr.kospi_pct, snapshot.flow_summary.foreign_net, snapshot.markets.us.nasdaq_pct, snapshot.macro.daily.us10y, snapshot.cumulative_context.kospi_5d_cum_pct
- [브레드스 담당자] 저는 브레드스 담당자 입장에서 '코스피 20일 추세는 완만하나 미 증시 약세·고변동성·외국인 매도로 확산 질이 낮아 중립 국면입니다.' 의견을 유지합니다. 근거 숫자는 vix=23.3입니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.markets.kr.kospi_pct, snapshot.markets.kr.kosdaq_pct, snapshot.markets.us.sp500_pct, snapshot.markets.us.nasdaq_pct, snapshot.markets.volatility.vix, snapshot.cumulative_context.vix_5d_avg, snapshot.cumulative_context.kospi_5d_cum_pct, snapshot.cumulative_context.note
- [유동성 담당자] 저는 유동성 담당자 입장에서 '미 10년물 5%·VIX 5일 평균 21 상회와 FOMC 경계감으로 보수적 위험회피 우세이나 신용스프레드는 안정적입니다.' 의견을 유지합니다. 근거 숫자는 real_rate=2.88%, dxy=104.68입니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.macro.daily.us10y, snapshot.macro.structural.real_rate, snapshot.macro.monthly.cpi_yoy, snapshot.macro.daily.vix, snapshot.cumulative_context.vix_5d_avg, snapshot.macro.daily.dxy, snapshot.cumulative_context.usdkrw_5d_change_pct, snapshot.macro.structural.hy_oas
- 라운드 결론: 의장 정리: 오늘 다수 의견은 중립입니다. 근거는 KOSPI +0.94%, USD/KRW 1312.79(+0.16%), VIX 23.3, 외국인 -6078억이고, 뉴스는 금리·변동성·지정학 이슈 중심의 경계 톤입니다. 따라서 중립 비중을 유지하면서 확인된 시그널에서만 선별 대응합니다.

## 7) 이견 사항
- FOMC 전 중립 유지와 위험회피 판단: 다수=수급·리스크 담당자 등 6명은 기관의 코스피 순매수, 원·달러의 5일 하락, 코스피의 20일 상승을 근거로 중립을 유지했다., 소수=유동성 담당자는 미국 10년물 금리 5.00%, 실질금리 2.88%, VIX의 5일 평균 상회를 근거로 위험회피가 우세하다고 봤다., 에이전트=[유동성 담당자]
  - 의미: 미국 금리와 변동성 부담이 국내 지수 반등과 상충해 중립 판단의 확신을 낮춘다. 외국인 매도가 이어질 때 코스피 기관 매수가 유지되는지가 관건이다.

## 8) AI 원문 응답 (디버깅/검토용)
### 매크로 담당자
```text
{"agent_name": "MACRO", "core_claims": ["미국 10년물 금리 5.00%, 미국 CPI 전년비 4.08%와 NFP -6.0이 엇갈리는 가운데 미 증시 하락과 VIX 23.26(5일 평균 21.06)이 변동성 경계를 키우나, HY OAS 3.55와 5일 원화 강세(-1.11%)로 전면 위험회피 단정은 어렵습니다.", "한국 중기 배경은 2026년 10월 선행(-0.4p)·생산(-2.12%)·소매(-4.20%, 전월비)와 11월 소비자심리(-2.3p, 전월비)가 둔화됐으나 10월 수출금액지수(전년동월비 +107.6%)·실업률(전월비 -0.1%p)은 양호해 일별 코스피 상승(+0.94%)과 상충합니다.", "코스피 20일 누적(+1.87%)은 양호하나 5일 누적(-0.03%)·외국인 순매도(-6,078억), 한국 2026년 11월 CPI(전년동월비 +2.73%, 맥락 확인)와 FOMC·미국 CPI 대기로 불확실성이 커 방향성·비중 확정은 보류합니다."], "korean_comment": "미 금리·물가·VIX 부담과 한국 월별 내수 둔화가 코스피·수출·신용 안정과 상충해 FOMC 전 중립 관망이 적절합니다.", "regime_tag": "NEUTRAL", "evidence_ids": ["snapshot.korea_macro_context", "snapshot.market_summary.kospi_change_pct", "snapshot.flow_summary.foreign_net", "snapshot.macro.daily.us10y", "snapshot.macro.daily.vix", "snapshot.macro.monthly.cpi_yoy", "snapshot.macro.monthly.nfp_change", "snapshot.macro.structural.hy_oas", "snapshot.cumulative_context.kospi_20d_cum_pct", "snapshot.cumulative_context.usdkrw_5d_change_pct"], "confidence": "LOW"}
```
### 수급 담당자
```text
{"agent_name": "FLOW", "core_claims": ["[핵심: 연준/금리·반도체/AI·환율] 전체 외인 -6078억 중 KOSPI -4883억 집중 매도. 5일 환율 -1.11%(1312.79·매크로 1314.98원 괴리)와 안정적 HY·IG OAS(3.55·0.94) 감안 시 환율 이탈보다 FOMC·미10Y 5.00%·AI경쟁 경계 비중조절 성격.", "KOSPI는 기관(+2490억, 전체 +2070억)·개인(+150억)이 받아 +0.94%(5일 -0.03%·20일 +1.87%) 방어. KOSDAQ은 외인 -1195억·기관 -420억 속 개인 +1597억(전체 +1747억) 유입이나 5일 -2.62% 약세로 단독 흡수 지속성 제한적.", "미 VIX 23.26(5일 21.06)은 미국 변동성으로 국내 변동성 직접 판단 제한적 (VKOSPI 미제공). 미 기준금리 3.88%와 구분되는 중기 한국 10~11월 경기·심리·생산·소비(전월비) 부진·10월 실업률(전월비)·수출금액(전년비) 호조가 상충."], "korean_comment": "FOMC·고금리·AI 경계로 외인이 KOSPI 중심 매도했으나 기관 방어와 안정적 5일 환율·신용스프레드로 중립 수급 유지.", "regime_tag": "NEUTRAL", "evidence_ids": ["snapshot.flow_summary.note", "snapshot.korean_market_flow", "snapshot.news_headlines", "snapshot.markets.fx.usdkrw", "snapshot.macro.daily.us10y", "snapshot.macro.daily.vix", "snapshot.macro.structural.hy_oas", "snapshot.cumulative_context.kospi_20d_cum_pct", "snapshot.cumulative_context.usdkrw_5d_change_pct", "snapshot.korea_macro_context"], "confidence": "MED"}
```
### 섹터 담당자
```text
{"agent_name": "SECTOR", "core_claims": ["헤드라인 핵심 섹터는 반도체/AI(브로드컴·AI 추론 경쟁)와 건설(공사비 상승·경기 위축)이며, 섹터 등락 데이터(n/a) 부재 속 나스닥(-1.49%) 약세와 코스피(+0.94%, 20일 +1.87%)·외국인 순매도(-6078억)가 엇갈림.", "FOMC·미국 CPI·환율(1312.79원) 경계 속 미국 10년물 금리 5.00%와 VIX 23.26(5일 평균 21.06)이 높아, 반도체/AI 등 금리 민감 성장주와 비용 부담 업종 중심의 변동성 장세가 이어짐.", "중기 배경인 한국 지표는 2026년 10월 전월 대비 경기·생산·소비와 11월 전월 대비 심리가 부진하나, 10월 실업률(전월 대비)·수출금액지수(전년 동월 대비)는 양호하고 11월 CPI·10월 PPI(전년 동월 대비)는 맥락 확인이 필요함."], "korean_comment": "반도체/AI·건설 및 FOMC·CPI 경계와 엇갈린 수급·누적 흐름을 감안해 중립 스탠스로 섹터 차별화를 주시함.", "regime_tag": "NEUTRAL", "evidence_ids": ["snapshot.news_headlines", "snapshot.sector_moves", "snapshot.market_summary.note", "snapshot.markets.us.nasdaq_pct", "snapshot.flow_summary.foreign_net", "snapshot.macro.daily.us10y", "snapshot.markets.volatility.vix", "snapshot.cumulative_context.kospi_20d_cum_pct", "snapshot.cumulative_context.vix_5d_avg", "snapshot.korea_macro_context"], "confidence": "MED"}
```
### 리스크 담당자
```text
{"agent_name": "RISK", "core_claims": ["미국 10년물 금리(5.00%)·VIX(23.26, 5일 평균 21.06) 상승과 외국인 순매도(-6,078억)로 FOMC 전 경계감이 크나, HY OAS(3.55)·VIX 기간구조(VIX3M 23.80)와 원/달러 5일(-1.11%) 흐름은 시스템 위기와 거리가 멂.", "미 증시 하락(나스닥 -1.49%)에도 코스피는 일별 +0.94%·20일 누적 +1.87%(5일 -0.03%, 반전신호 없음)로 추세를 유지해, 일시 변동성 확대(5일 평균 진폭 2.14%)만으로 RISK_OFF 단정은 과잉반응임.", "중기 한국 거시는 2026년 10월 전산업생산(-2.12% 전월비)·선행지수(-0.4p 전월비)와 11월 소비심리(-2.3p 전월비)가 둔화됐으나, 10월 실업률(2.5%, -0.1%p 전월비)·수출금액지수(+107.61% 전년비)가 상충하며 11월 CPI(+2.73% 전년비)는 맥락 확인이 필요함."], "korean_comment": "고금리·VIX 상승과 외국인 매도로 경계감은 높으나 신용스프레드·환율·20일 추세가 견조해 중립 유지.", "regime_tag": "NEUTRAL", "evidence_ids": ["snapshot.markets.volatility.vix", "snapshot.macro.daily.us10y", "snapshot.macro.daily.vix3m", "snapshot.macro.structural.hy_oas", "snapshot.flow_summary.foreign_net", "snapshot.markets.us.nasdaq_pct", "snapshot.cumulative_context.kospi_20d_cum_pct", "snapshot.cumulative_context.usdkrw_5d_change_pct", "snapshot.cumulative_context.kospi_abs_move_5d_avg", "snapshot.korea_macro_context"], "confidence": "MED"}
```
### 이익모멘텀 담당자
```text
{"agent_name": "EARNINGS-REVISION", "core_claims": ["실적 신호(0.0)가 중립이고 AI 추론 경쟁 보도는 단기 헤드라인 성격이 커, 브로드컴 실적·가이던스 확인 전까지 추세적 추정치 상향으로 단정하기 어렵습니다.", "중기 배경인 한국 수출금액지수(2026년 10월, 전년 동월 대비 +107.6%)와 달리 한국 전산업생산(-2.1%)·설비투자(-0.9%)·소매판매(-4.2%)(2026년 10월, 전월 대비)는 둔화했고, 생산자물가(2026년 10월, 전년 동월 대비 +7.2%)는 비용·수요 맥락 확인이 필요합니다.", "일별 수급·시장에서는 코스피 반등(+0.94%)에도 외국인 순매도(-6078억), 나스닥 하락(-1.49%), 미 10년물 5.00%가 부담이며, 5일(-0.03%)·20일(+1.87%) 누적 흐름도 실적 주도 추세 전환 전 단계입니다."], "korean_comment": "실적 신호 중립 속 한국 수출·내수 지표가 상충해 브로드컴 가이던스 등 추세적 추정치 변화 확인이 우선입니다.", "regime_tag": "NEUTRAL", "evidence_ids": ["snapshot.phase_two_signals.earnings_signal_score", "snapshot.news_headlines", "snapshot.korea_macro_context", "snapshot.markets.kr.kospi_pct", "snapshot.flow_summary.foreign_net", "snapshot.markets.us.nasdaq_pct", "snapshot.macro.daily.us10y", "snapshot.cumulative_context.kospi_5d_cum_pct", "snapshot.cumulative_context.kospi_20d_cum_pct"], "confidence": "MED"}
```
### 브레드스 담당자
```text
{"agent_name": "BREADTH/TECHNICAL", "core_claims": ["코스피(+0.94%)·코스닥(+0.54%)이 당일 반등했으나 미 증시(S&P500 -1.02%, 나스닥 -1.49%)와 괴리가 크고, 코스피 20일 누적(+1.87%) 대비 5일 누적(-0.03%)·반전신호 부재로 확산 탄력은 제한적입니다.", "VIX 23.26(5일 평균 21.06)과 코스피 20일 변동성 3.51로 변동성 부담이 높고, 외국인 -6,078억원 동반 순매도 속 기관·개인 방어에 그쳐 내부 수급의 질은 취약합니다.", "중기 한국 거시는 2026년 10월 선행·동행지수(전월비 각 -0.4p)·전산업생산(전월비 -2.12%)과 11월 소비자심리(전월비 -2.3p)가 둔화됐으나, 10월 실업률(전월비 -0.1%p)·수출금액지수(전년동월비 +107.61%) 개선이 상충합니다."], "korean_comment": "코스피 20일 추세는 완만하나 미 증시 약세·고변동성·외국인 매도로 확산 질이 낮아 중립 국면입니다.", "regime_tag": "NEUTRAL", "evidence_ids": ["snapshot.markets.kr.kospi_pct", "snapshot.markets.kr.kosdaq_pct", "snapshot.markets.us.sp500_pct", "snapshot.markets.us.nasdaq_pct", "snapshot.markets.volatility.vix", "snapshot.cumulative_context.vix_5d_avg", "snapshot.cumulative_context.kospi_5d_cum_pct", "snapshot.cumulative_context.note", "snapshot.flow_summary.note", "snapshot.korea_macro_context"], "confidence": "MED"}
```
### 유동성 담당자
```text
{"agent_name": "LIQUIDITY/POLICY", "core_claims": ["미국 10년물 금리 5.00%·실질금리 2.88%와 미 CPI 전년 대비 4.08%가 FOMC·CPI 발표 전 정책 불확실성을 키워 긴축적 유동성 부담이 큽니다.", "VIX 23.26(5일 평균 21.06)과 달러지수 104.68이 위험선호를 제약하나, 원/달러 5일 -1.11% 안정과 HY OAS 3.55%는 급격한 신용경색 부재를 시사합니다.", "중기 배경인 한국 월별 지표는 2026년 10~11월 전월 대비 경기·심리 둔화와 10월 실업률(전월 대비)·수출금액지수(전년 동월 대비) 개선이 상충하며, 11월 한국 CPI(+2.73%, 전년 동월 대비)는 맥락 해석이 필요합니다."], "korean_comment": "미 10년물 5%·VIX 5일 평균 21 상회와 FOMC 경계감으로 보수적 위험회피 우세이나 신용스프레드는 안정적입니다.", "regime_tag": "RISK_OFF", "evidence_ids": ["snapshot.macro.daily.us10y", "snapshot.macro.structural.real_rate", "snapshot.macro.monthly.cpi_yoy", "snapshot.macro.daily.vix", "snapshot.cumulative_context.vix_5d_avg", "snapshot.macro.daily.dxy", "snapshot.cumulative_context.usdkrw_5d_change_pct", "snapshot.macro.structural.hy_oas", "snapshot.news_headlines", "snapshot.korea_macro_context"], "confidence": "MED"}
```