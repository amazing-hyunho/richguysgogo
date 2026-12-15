# 데일리 AI 투자위원회 리포트

- 시장 기준일: **2026-12-09**
- 생성 시각(UTC): `2026-12-09T00:59:38.242875+00:00`

## 1) 한눈에 보기
- **위원회 합의**: 연준 결정을 앞두고 외국인·기관 동반 매도와 원·달러 상승이 국내 양시장을 압박했으나, 코스피 20일 누적 낙폭이 제한적이어서 경계적 중립을 유지합니다.
- **국면 투표**: NEUTRAL=6, RISK_ON=0, RISK_OFF=1
- **다수 국면**: NEUTRAL

## 2) 운영 가이드
- [OpsGuidanceLevel.OK/유지] 중립 기조에서 연준 결정 이후 원·달러와 양시장 외국인 수급을 함께 점검합니다.
- [OpsGuidanceLevel.CAUTION/주의] 원·달러 상승과 외국인·기관 동반 매도가 이어지면 단기 하방 압력이 커지는지 확인합니다.
- [OpsGuidanceLevel.AVOID/회피] 미국 기술주 반등이나 한국 월간 수출 호조만으로 국내 반도체의 당일 반전을 가정하는 대응은 피합니다.

## 3) 시장/매크로 스냅샷
- **국내 지수**: KOSPI -0.58% / KOSDAQ -0.46%
- **미국 지수**: S&P500 +0.48% / NASDAQ +0.84% / DOW +0.63%
- **환율/변동성**: USD/KRW 1318.90 (+0.42%) / VIX 21.8
- **시장 요약 노트**: KOSPI -0.58%, USD/KRW 1318.90. Headlines loaded. Flows loaded.
- **수급 요약**: 외국인 -3319억 / 기관 -1665억 / 개인 +3786억
- **일간 매크로**: 미10년 5.00% / 미2년 4.25% / 2-10 0.76%p / DXY 104.75
- **월간 매크로**: 실업률 4.00% / CPI YoY 4.08% / Core CPI YoY 2.87% / PMI n/a
- **분기/구조**: GDP QoQ 연율 4.30% / 기준금리 3.88% / 실질금리 2.87%

## 4) 위원회 핵심 포인트
- 외국인과 기관이 각각 3,319억원과 1,665억원을 순매도했고 개인은 3,786억원을 순매수했습니다. 원·달러가 0.42% 오른 가운데 코스피와 코스닥이 동반 하락했습니다.
  ↳ 출처: `flow_data, market_data, macro_daily`
- 나스닥은 0.84% 반등했지만 국내 반도체 대형주는 개장 초 약세를 보였습니다. 코스피 20일 누적 수익률은 -0.243%로, 당일 약세가 추세 하락으로 이어질지는 확인이 필요합니다.
  ↳ 출처: `market_data, news_digest, cumulative_context`
- 한국 10월 경기·생산·소비와 11월 심리는 전월 대비 둔화했습니다. 반면 10월 수출금액지수는 전년 동월 대비 107.61% 상승했고 실업률은 전월 대비 0.1%포인트 하락했습니다.
  ↳ 출처: `korea_macro_context`

## 5) AI 에이전트 의견
### 매크로 담당자
- 한줄 요약: 미 고금리·변동성과 한국 내수 둔화, 미 증시 반등·한국 수출 호조가 상충해 보수적 중립 관점으로 불확실성을 주시합니다.
- 국면 태그: NEUTRAL / 신뢰도: MED
- 핵심 주장: 미 10년물 금리 5.00%·미 CPI 전년비 4.08%와 VIX 21.83(5일 평균 21.37)이 부담이나, 미 나스닥 반등(+0.84%)과 코스피 20일 누적 -0.24%가 맞서 방향성은 불확실합니다.
- 핵심 주장: 한국 중기 배경은 2026년 10월 전산업생산(-2.1%)·소매판매(-4.2%)·선행지수(-0.4p)와 11월 소비자심리(-2.3p)가 전월 대비 둔화했으나, 10월 수출금액지수(전년비 +107.6%)·실업률(전월비 -0.1%p)은 양호해 상충합니다.
- 핵심 주장: 일별로는 미 증시 반등과 달리 코스피 -0.58%·외국인(-3319억)·기관(-1665억) 매도와 원/달러 상승(+0.42%)이 나타나, 한국 10월 수출 호조·11월 CPI(전년비 +2.73%) 맥락과도 엇갈려 전망 단정은 이릅니다.

### 수급 담당자
- 한줄 요약: FOMC·고금리·환율 경계로 외인·기관 매도가 우세하나 개인 방어와 20일 횡보 흐름을 감안하면 경계적 중립 수급 국면입니다.
- 국면 태그: NEUTRAL / 신뢰도: MED
- 핵심 주장: [핵심키워드: 연준/고금리·환율·반도체/AI] 전체 외인(-3,319억)·기관(-1,665억) 매도 우위 속 개인(+3,786억)이 방어했으며, 외인은 코스피(-1,857억)·코스닥(-1,462억) 동반 이탈, 기관은 코스피(-1,589억, 코스닥 -76억)에 매도가 집중됨.
- 핵심 주장: 외인 매도는 FOMC 경계·미10년물 5.00%(기준금리 3.88%)·환율 상승(+0.42%) 연동 유출 및 반도체 비중조정 성격이나 환율 데이터 불일치(1318.90 vs 1323.79) 유의; 한국 중기지표는 10월 수출금액(전년비 +107.6%)과 10~11월 전월비 경기·심리·내수 둔화가 상충.
- 핵심 주장: 개인(코스피 +2,184·코스닥 +1,602억) 저가매수는 외인·기관 이탈 지속 시 지속성 한계가 있으나 5·20일 코스피(-0.76%/-0.24%)·환율 5일(-0.50%)·HY/IG(3.63/0.96)상 추세 붕괴는 미확인; 미국 VIX(21.83/5일 21.37)로 국내 변동성 직접 판단 제한적 (VKOSPI 미제공).

### 섹터 담당자
- 한줄 요약: 미 기술주 반등·수출 호조와 FOMC 경계·국내 반도체 약세 및 내수·심리 둔화가 엇갈려 섹터 신호는 중립입니다.
- 국면 태그: NEUTRAL / 신뢰도: MED
- 핵심 주장: 기술주·반도체 키워드는 미 나스닥(+0.84%) 반등 및 3분기 반도체 호황과 FOMC 경계·엔비디아 부담·삼전·닉스 약세가 상충하며, 개별 섹터 등락 데이터는 미제공 상태입니다.
- 핵심 주장: 단기 수급·시장은 코스피(-0.58%) 약세와 외국인(-3319억)·기관(-1665억) 순매도, 시장 폭 약화(-1.17), 5일 평균 VIX(21.37)가 부담이나 코스피 5일(-0.76%)·20일(-0.24%) 누적 낙폭은 제한적입니다.
- 핵심 주장: 중기 한국 거시 배경은 2026년 10월 수출금액지수(전년 동월 대비 +107.6%)·실업률(전월 대비 -0.1%p)이 양호하나, 10월 전산업생산(-2.1%)·소매판매(-4.2%)·선행지수(-0.4p) 및 11월 소비자심리(-2.3p)의 전월 대비 둔화가 상충합니다.

### 리스크 담당자
- 한줄 요약: 고금리·VIX 21대·외국인 매도로 경계감은 높으나 신용스프레드 안정과 다일 보합 추세로 RISK_OFF 근거는 부족해 중립 유지.
- 국면 태그: NEUTRAL / 신뢰도: MED
- 핵심 주장: VIX 21.83(5일 평균 21.37)과 미 10년물 금리 5.00%, 외국인(-3319억)·기관(-1665억) 순매도는 경계 요인이나 VIX3M(22.82) 콘탱고와 HY OAS(3.63%)·IG OAS(0.96%) 안정으로 시스템 리스크 징후는 제한적입니다.
- 핵심 주장: 일별 코스피(-0.58%) 하락과 원/달러(+0.42%) 상승에도 코스피 5일(-0.76%)·20일(-0.24%) 누적과 환율 5일(-0.50%) 흐름은 보합권이며 미 증시 반등과 유동성 신호(+1.398)가 약세 폭(-1.17)을 일부 상쇄합니다.
- 핵심 주장: 중기 배경으로 한국 2026년 10월 선행·동행지수(-0.4p)·생산(-2.1%)·소매판매(-4.2%)와 11월 소비자심리(-2.3p)가 전월비 둔화했으나, 10월 수출금액지수(전년동월비 +107.6%)·실업률(전월비 -0.1%p) 호조가 상충합니다.

### 이익모멘텀 담당자
- 한줄 요약: 수출·반도체 호조와 한국 생산·소비 둔화 및 미 고금리 경계가 상충해 실적 추정치 방향성이 확인되기 전까지 중립 관점이 적절합니다.
- 국면 태그: NEUTRAL / 신뢰도: MED
- 핵심 주장: 실적 신호 점수(0.0)가 중립이고 코스피 5일(-0.76%)·20일(-0.24%) 누적 흐름도 횡보권이라, FOMC 경계에 따른 삼성전자·SK하이닉스 일별 약세를 구조적 실적 하향으로 단정하기 어렵습니다.
- 핵심 주장: 중기 한국 지표는 2026년 10월 수출금액지수(전년 동월 대비 +107.61%) 급증이 실적 모멘텀을 지지하나, 2026년 10월 전산업생산(전월 대비 -2.12%)·소매판매(전월 대비 -4.20%)와 11월 소비자심리(전월 대비 -2.3p) 둔화가 상충합니다.
- 핵심 주장: 일별 시장에서는 미 10년물 금리(5.00%)·외국인(-3319억) 매도 압력과 나스닥(+0.84%) 기술주 반등이 엇갈리며, 한국 2026년 10월 생산자물가(전년 동월 대비 +7.21%)의 마진 영향도 맥락 확인이 필요해 중립을 유지합니다.

### 브레드스 담당자
- 한줄 요약: 국내 내부 확산과 외인·기관 수급은 부진하나 20일 누적 보합권과 VIX 콘탱고를 감안해 변동성 경계 속 중립 국면 유지.
- 국면 태그: NEUTRAL / 신뢰도: MED
- 핵심 주장: 미 증시 반등(나스닥 +0.84%)과 달리 국내 양시장(코스피 -0.58%, 코스닥 -0.46%)이 동반 약세이며, 외국인(-3,319억)·기관(-1,665억) 순매도와 시장폭 점수(-1.17)로 내부 확산이 부진함.
- 핵심 주장: 코스피 5일(-0.76%)·20일(-0.24%) 누적 수익률은 박스권 약보합이나 20일 변동성(3.49)과 VIX 5일 평균(21.37)이 높고 반전 신호(false)가 부재해 단기 추세 전환 근거가 약함.
- 핵심 주장: 다만 VIX3M(22.82)이 VIX(21.83)를 상회해 공포 확산은 제한적이며, 중기 한국지표도 2026년 10월 선행지수 전월차(-0.4p) 부진과 수출금액지수 전년비(+107.6%) 개선이 혼재해 중립 관점이 타당함.

### 유동성 담당자
- 한줄 요약: 미 10년물 5%·실질금리 2.87%와 VIX 21대 지속으로 보수적 방어 국면이나, 신용스프레드 안정이 충격을 일부 완화합니다.
- 국면 태그: RISK_OFF / 신뢰도: MED
- 핵심 주장: 미국 10년물 금리 5.00%·실질금리 2.87%·CPI 전년비 4.08%와 DXY 104.75, FOMC 경계감이 겹쳐 긴축적 유동성 부담이 큽니다.
- 핵심 주장: VIX 21.83(5일 평균 21.37)로 변동성이 높으나, 원/달러 5일 변화율(-0.50%)·HY OAS(3.63%)·VIX3M(22.82)이 신용경색 위험을 일부 완충합니다.
- 핵심 주장: 중기 배경인 한국 지표는 2026년 10월 선행·동행(전월비 -0.4p)과 11월 심리 둔화가 부담이나, 10월 실업률(전월비 -0.1%p)·수출금액지수(전년비 +107.6%) 개선과 11월 CPI(전년비 +2.73%) 맥락이 상충합니다.

## 6) 에이전트 회의록(1라운드)
- 라운드: 1
- 지표 활용 체크: 7/7명이 수치형 지표 근거를 인용했습니다.
- 진행 메모: 오늘은 7명 중 3명이 숫자 지표를 직접 언급했습니다. 분위기는 급하게 베팅하기보다, 근거를 확인하고 천천히 가자는 쪽으로 모였습니다.
- [매크로 담당자] 저는 매크로 담당자 입장에서 '미 고금리·변동성과 한국 내수 둔화, 미 증시 반등·한국 수출 호조가 상충해 보수적 중립 관점으로 불확실성을 주시합니다.' 의견을 유지합니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.korea_macro_context, snapshot.market_summary.note, snapshot.flow_summary.note, snapshot.markets.us.nasdaq_pct, snapshot.markets.fx.usdkrw_pct, snapshot.macro.daily.us10y, snapshot.macro.daily.vix, snapshot.macro.monthly.cpi_yoy
- [수급 담당자] 저는 수급 담당자 입장에서 'FOMC·고금리·환율 경계로 외인·기관 매도가 우세하나 개인 방어와 20일 횡보 흐름을 감안하면 경계적 중립 수급 국면입니다.' 의견을 유지합니다. 근거 숫자는 vix=21.8입니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.flow_summary.note, snapshot.korean_market_flow, snapshot.markets.fx.usdkrw, snapshot.macro.daily.usdkrw, snapshot.macro.daily.us10y, snapshot.markets.volatility.vix, snapshot.macro.structural.hy_oas, snapshot.news_headlines
- [섹터 담당자] 저는 섹터 담당자 입장에서 '미 기술주 반등·수출 호조와 FOMC 경계·국내 반도체 약세 및 내수·심리 둔화가 엇갈려 섹터 신호는 중립입니다.' 의견을 유지합니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.news_headlines, snapshot.sector_moves, snapshot.markets.us.nasdaq_pct, snapshot.markets.kr.kospi_pct, snapshot.flow_summary.note, snapshot.phase_two_signals.breadth_signal_score, snapshot.cumulative_context.kospi_5d_cum_pct, snapshot.cumulative_context.kospi_20d_cum_pct
- [리스크 담당자] 저는 리스크 담당자 입장에서 '고금리·VIX 21대·외국인 매도로 경계감은 높으나 신용스프레드 안정과 다일 보합 추세로 RISK_OFF 근거는 부족해 중립 유지.' 의견을 유지합니다. 근거 숫자는 vix=21.8, foreign_net=-3319억입니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.markets.volatility.vix, snapshot.macro.daily.vix3m, snapshot.macro.daily.us10y, snapshot.macro.structural.hy_oas, snapshot.macro.structural.ig_oas, snapshot.flow_summary.foreign_net, snapshot.cumulative_context.kospi_5d_cum_pct, snapshot.cumulative_context.kospi_20d_cum_pct
- [이익모멘텀 담당자] 저는 이익모멘텀 담당자 입장에서 '수출·반도체 호조와 한국 생산·소비 둔화 및 미 고금리 경계가 상충해 실적 추정치 방향성이 확인되기 전까지 중립 관점이 적절합니다.' 의견을 유지합니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.phase_two_signals.earnings_signal_score, snapshot.news_headlines, snapshot.korea_macro_context, snapshot.cumulative_context.kospi_5d_cum_pct, snapshot.cumulative_context.kospi_20d_cum_pct, snapshot.cumulative_context.vix_5d_avg, snapshot.markets.kr.kospi_pct, snapshot.markets.us.nasdaq_pct
- [브레드스 담당자] 저는 브레드스 담당자 입장에서 '국내 내부 확산과 외인·기관 수급은 부진하나 20일 누적 보합권과 VIX 콘탱고를 감안해 변동성 경계 속 중립 국면 유지.' 의견을 유지합니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.markets.kr.kospi_pct, snapshot.markets.kr.kosdaq_pct, snapshot.markets.us.nasdaq_pct, snapshot.flow_summary.note, snapshot.phase_two_signals.breadth_signal_score, snapshot.cumulative_context.kospi_5d_cum_pct, snapshot.cumulative_context.note, snapshot.cumulative_context.vix_5d_avg
- [유동성 담당자] 저는 유동성 담당자 입장에서 '미 10년물 5%·실질금리 2.87%와 VIX 21대 지속으로 보수적 방어 국면이나, 신용스프레드 안정이 충격을 일부 완화합니다.' 의견을 유지합니다. 근거 숫자는 real_rate=2.87%, dxy=104.75입니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.macro.daily.us10y, snapshot.macro.structural.real_rate, snapshot.macro.monthly.cpi_yoy, snapshot.macro.daily.dxy, snapshot.macro.daily.vix, snapshot.cumulative_context.vix_5d_avg, snapshot.macro.structural.hy_oas, snapshot.cumulative_context.usdkrw_5d_change_pct
- 라운드 결론: 의장 정리: 오늘 다수 의견은 중립입니다. 근거는 KOSPI -0.58%, USD/KRW 1318.90(+0.42%), VIX 21.8, 외국인 -3319억이고, 뉴스는 반등·회복 기대가 섞인 완화 톤입니다. 따라서 중립 비중을 유지하면서 확인된 시그널에서만 선별 대응합니다.

## 7) 이견 사항
- 당일 매도 우위와 중립 판단의 지속 여부: 다수=매크로·수급·리스크 담당자 등 6명은 양시장 약세에도 코스피 20일 누적 낙폭이 제한적이고 원·달러가 5일 기준 하락한 점을 들어 경계적 중립을 유지했습니다., 소수=유동성 담당자는 미국 10년물 금리 5.00%, 실질금리 2.87%, VIX 21.83을 근거로 방어적 판단에 무게를 뒀습니다., 에이전트=[유동성 담당자]
  - 의미: 미국 기술주 반등과 국내 매도 우위가 엇갈려 중립 판단의 확신을 낮췄습니다. 연준 결정 이후 원·달러와 외국인 수급이 같은 방향으로 움직이는지 확인할 필요가 있습니다.

## 8) AI 원문 응답 (디버깅/검토용)
### 매크로 담당자
```text
{"agent_name": "MACRO", "core_claims": ["미 10년물 금리 5.00%·미 CPI 전년비 4.08%와 VIX 21.83(5일 평균 21.37)이 부담이나, 미 나스닥 반등(+0.84%)과 코스피 20일 누적 -0.24%가 맞서 방향성은 불확실합니다.", "한국 중기 배경은 2026년 10월 전산업생산(-2.1%)·소매판매(-4.2%)·선행지수(-0.4p)와 11월 소비자심리(-2.3p)가 전월 대비 둔화했으나, 10월 수출금액지수(전년비 +107.6%)·실업률(전월비 -0.1%p)은 양호해 상충합니다.", "일별로는 미 증시 반등과 달리 코스피 -0.58%·외국인(-3319억)·기관(-1665억) 매도와 원/달러 상승(+0.42%)이 나타나, 한국 10월 수출 호조·11월 CPI(전년비 +2.73%) 맥락과도 엇갈려 전망 단정은 이릅니다."], "korean_comment": "미 고금리·변동성과 한국 내수 둔화, 미 증시 반등·한국 수출 호조가 상충해 보수적 중립 관점으로 불확실성을 주시합니다.", "regime_tag": "NEUTRAL", "evidence_ids": ["snapshot.korea_macro_context", "snapshot.market_summary.note", "snapshot.flow_summary.note", "snapshot.markets.us.nasdaq_pct", "snapshot.markets.fx.usdkrw_pct", "snapshot.macro.daily.us10y", "snapshot.macro.daily.vix", "snapshot.macro.monthly.cpi_yoy", "snapshot.cumulative_context.kospi_20d_cum_pct", "snapshot.cumulative_context.vix_5d_avg"], "confidence": "MED"}
```
### 수급 담당자
```text
{"agent_name": "FLOW", "core_claims": ["[핵심키워드: 연준/고금리·환율·반도체/AI] 전체 외인(-3,319억)·기관(-1,665억) 매도 우위 속 개인(+3,786억)이 방어했으며, 외인은 코스피(-1,857억)·코스닥(-1,462억) 동반 이탈, 기관은 코스피(-1,589억, 코스닥 -76억)에 매도가 집중됨.", "외인 매도는 FOMC 경계·미10년물 5.00%(기준금리 3.88%)·환율 상승(+0.42%) 연동 유출 및 반도체 비중조정 성격이나 환율 데이터 불일치(1318.90 vs 1323.79) 유의; 한국 중기지표는 10월 수출금액(전년비 +107.6%)과 10~11월 전월비 경기·심리·내수 둔화가 상충.", "개인(코스피 +2,184·코스닥 +1,602억) 저가매수는 외인·기관 이탈 지속 시 지속성 한계가 있으나 5·20일 코스피(-0.76%/-0.24%)·환율 5일(-0.50%)·HY/IG(3.63/0.96)상 추세 붕괴는 미확인; 미국 VIX(21.83/5일 21.37)로 국내 변동성 직접 판단 제한적 (VKOSPI 미제공)."], "korean_comment": "FOMC·고금리·환율 경계로 외인·기관 매도가 우세하나 개인 방어와 20일 횡보 흐름을 감안하면 경계적 중립 수급 국면입니다.", "regime_tag": "NEUTRAL", "evidence_ids": ["snapshot.flow_summary.note", "snapshot.korean_market_flow", "snapshot.markets.fx.usdkrw", "snapshot.macro.daily.usdkrw", "snapshot.macro.daily.us10y", "snapshot.markets.volatility.vix", "snapshot.macro.structural.hy_oas", "snapshot.news_headlines", "snapshot.cumulative_context.kospi_5d_cum_pct", "snapshot.korea_macro_context"], "confidence": "MED"}
```
### 섹터 담당자
```text
{"agent_name": "SECTOR", "core_claims": ["기술주·반도체 키워드는 미 나스닥(+0.84%) 반등 및 3분기 반도체 호황과 FOMC 경계·엔비디아 부담·삼전·닉스 약세가 상충하며, 개별 섹터 등락 데이터는 미제공 상태입니다.", "단기 수급·시장은 코스피(-0.58%) 약세와 외국인(-3319억)·기관(-1665억) 순매도, 시장 폭 약화(-1.17), 5일 평균 VIX(21.37)가 부담이나 코스피 5일(-0.76%)·20일(-0.24%) 누적 낙폭은 제한적입니다.", "중기 한국 거시 배경은 2026년 10월 수출금액지수(전년 동월 대비 +107.6%)·실업률(전월 대비 -0.1%p)이 양호하나, 10월 전산업생산(-2.1%)·소매판매(-4.2%)·선행지수(-0.4p) 및 11월 소비자심리(-2.3p)의 전월 대비 둔화가 상충합니다."], "korean_comment": "미 기술주 반등·수출 호조와 FOMC 경계·국내 반도체 약세 및 내수·심리 둔화가 엇갈려 섹터 신호는 중립입니다.", "regime_tag": "NEUTRAL", "evidence_ids": ["snapshot.news_headlines", "snapshot.sector_moves", "snapshot.markets.us.nasdaq_pct", "snapshot.markets.kr.kospi_pct", "snapshot.flow_summary.note", "snapshot.phase_two_signals.breadth_signal_score", "snapshot.cumulative_context.kospi_5d_cum_pct", "snapshot.cumulative_context.kospi_20d_cum_pct", "snapshot.cumulative_context.vix_5d_avg", "snapshot.korea_macro_context"], "confidence": "MED"}
```
### 리스크 담당자
```text
{"agent_name": "RISK", "core_claims": ["VIX 21.83(5일 평균 21.37)과 미 10년물 금리 5.00%, 외국인(-3319억)·기관(-1665억) 순매도는 경계 요인이나 VIX3M(22.82) 콘탱고와 HY OAS(3.63%)·IG OAS(0.96%) 안정으로 시스템 리스크 징후는 제한적입니다.", "일별 코스피(-0.58%) 하락과 원/달러(+0.42%) 상승에도 코스피 5일(-0.76%)·20일(-0.24%) 누적과 환율 5일(-0.50%) 흐름은 보합권이며 미 증시 반등과 유동성 신호(+1.398)가 약세 폭(-1.17)을 일부 상쇄합니다.", "중기 배경으로 한국 2026년 10월 선행·동행지수(-0.4p)·생산(-2.1%)·소매판매(-4.2%)와 11월 소비자심리(-2.3p)가 전월비 둔화했으나, 10월 수출금액지수(전년동월비 +107.6%)·실업률(전월비 -0.1%p) 호조가 상충합니다."], "korean_comment": "고금리·VIX 21대·외국인 매도로 경계감은 높으나 신용스프레드 안정과 다일 보합 추세로 RISK_OFF 근거는 부족해 중립 유지.", "regime_tag": "NEUTRAL", "evidence_ids": ["snapshot.markets.volatility.vix", "snapshot.macro.daily.vix3m", "snapshot.macro.daily.us10y", "snapshot.macro.structural.hy_oas", "snapshot.macro.structural.ig_oas", "snapshot.flow_summary.foreign_net", "snapshot.cumulative_context.kospi_5d_cum_pct", "snapshot.cumulative_context.kospi_20d_cum_pct", "snapshot.cumulative_context.vix_5d_avg", "snapshot.korea_macro_context"], "confidence": "MED"}
```
### 이익모멘텀 담당자
```text
{"agent_name": "EARNINGS-REVISION", "core_claims": ["실적 신호 점수(0.0)가 중립이고 코스피 5일(-0.76%)·20일(-0.24%) 누적 흐름도 횡보권이라, FOMC 경계에 따른 삼성전자·SK하이닉스 일별 약세를 구조적 실적 하향으로 단정하기 어렵습니다.", "중기 한국 지표는 2026년 10월 수출금액지수(전년 동월 대비 +107.61%) 급증이 실적 모멘텀을 지지하나, 2026년 10월 전산업생산(전월 대비 -2.12%)·소매판매(전월 대비 -4.20%)와 11월 소비자심리(전월 대비 -2.3p) 둔화가 상충합니다.", "일별 시장에서는 미 10년물 금리(5.00%)·외국인(-3319억) 매도 압력과 나스닥(+0.84%) 기술주 반등이 엇갈리며, 한국 2026년 10월 생산자물가(전년 동월 대비 +7.21%)의 마진 영향도 맥락 확인이 필요해 중립을 유지합니다."], "korean_comment": "수출·반도체 호조와 한국 생산·소비 둔화 및 미 고금리 경계가 상충해 실적 추정치 방향성이 확인되기 전까지 중립 관점이 적절합니다.", "regime_tag": "NEUTRAL", "evidence_ids": ["snapshot.phase_two_signals.earnings_signal_score", "snapshot.news_headlines", "snapshot.korea_macro_context", "snapshot.cumulative_context.kospi_5d_cum_pct", "snapshot.cumulative_context.kospi_20d_cum_pct", "snapshot.cumulative_context.vix_5d_avg", "snapshot.markets.kr.kospi_pct", "snapshot.markets.us.nasdaq_pct", "snapshot.macro.daily.us10y", "snapshot.flow_summary.foreign_net"], "confidence": "MED"}
```
### 브레드스 담당자
```text
{"agent_name": "BREADTH/TECHNICAL", "core_claims": ["미 증시 반등(나스닥 +0.84%)과 달리 국내 양시장(코스피 -0.58%, 코스닥 -0.46%)이 동반 약세이며, 외국인(-3,319억)·기관(-1,665억) 순매도와 시장폭 점수(-1.17)로 내부 확산이 부진함.", "코스피 5일(-0.76%)·20일(-0.24%) 누적 수익률은 박스권 약보합이나 20일 변동성(3.49)과 VIX 5일 평균(21.37)이 높고 반전 신호(false)가 부재해 단기 추세 전환 근거가 약함.", "다만 VIX3M(22.82)이 VIX(21.83)를 상회해 공포 확산은 제한적이며, 중기 한국지표도 2026년 10월 선행지수 전월차(-0.4p) 부진과 수출금액지수 전년비(+107.6%) 개선이 혼재해 중립 관점이 타당함."], "korean_comment": "국내 내부 확산과 외인·기관 수급은 부진하나 20일 누적 보합권과 VIX 콘탱고를 감안해 변동성 경계 속 중립 국면 유지.", "regime_tag": "NEUTRAL", "evidence_ids": ["snapshot.markets.kr.kospi_pct", "snapshot.markets.kr.kosdaq_pct", "snapshot.markets.us.nasdaq_pct", "snapshot.flow_summary.note", "snapshot.phase_two_signals.breadth_signal_score", "snapshot.cumulative_context.kospi_5d_cum_pct", "snapshot.cumulative_context.note", "snapshot.cumulative_context.vix_5d_avg", "snapshot.macro.daily.vix3m", "snapshot.korea_macro_context"], "confidence": "MED"}
```
### 유동성 담당자
```text
{"agent_name": "LIQUIDITY/POLICY", "core_claims": ["미국 10년물 금리 5.00%·실질금리 2.87%·CPI 전년비 4.08%와 DXY 104.75, FOMC 경계감이 겹쳐 긴축적 유동성 부담이 큽니다.", "VIX 21.83(5일 평균 21.37)로 변동성이 높으나, 원/달러 5일 변화율(-0.50%)·HY OAS(3.63%)·VIX3M(22.82)이 신용경색 위험을 일부 완충합니다.", "중기 배경인 한국 지표는 2026년 10월 선행·동행(전월비 -0.4p)과 11월 심리 둔화가 부담이나, 10월 실업률(전월비 -0.1%p)·수출금액지수(전년비 +107.6%) 개선과 11월 CPI(전년비 +2.73%) 맥락이 상충합니다."], "korean_comment": "미 10년물 5%·실질금리 2.87%와 VIX 21대 지속으로 보수적 방어 국면이나, 신용스프레드 안정이 충격을 일부 완화합니다.", "regime_tag": "RISK_OFF", "evidence_ids": ["snapshot.macro.daily.us10y", "snapshot.macro.structural.real_rate", "snapshot.macro.monthly.cpi_yoy", "snapshot.macro.daily.dxy", "snapshot.macro.daily.vix", "snapshot.cumulative_context.vix_5d_avg", "snapshot.macro.structural.hy_oas", "snapshot.cumulative_context.usdkrw_5d_change_pct", "snapshot.news_headlines", "snapshot.korea_macro_context"], "confidence": "MED"}
```