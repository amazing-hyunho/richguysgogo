# 데일리 AI 투자위원회 리포트

- 시장 기준일: **2026-12-16**
- 생성 시각(UTC): `2026-12-16T00:58:45.205670+00:00`

## 1) 한눈에 보기
- **위원회 합의**: 위원회는 방어적 입장을 채택하고 위험 노출을 줄입니다.
- **국면 투표**: NEUTRAL=0, RISK_ON=0, RISK_OFF=7
- **다수 국면**: RISK_OFF

## 2) 운영 가이드
- [OpsGuidanceLevel.OK/유지] Keep exposure focused on resilience.
- [OpsGuidanceLevel.CAUTION/주의] Favor defensive positioning.
- [OpsGuidanceLevel.AVOID/회피] Avoid high-beta risk assets.

## 3) 시장/매크로 스냅샷
- **국내 지수**: KOSPI -1.87% / KOSDAQ -1.63%
- **미국 지수**: S&P500 -1.30% / NASDAQ -0.87% / DOW -1.62%
- **환율/변동성**: USD/KRW 1340.71 (+0.80%) / VIX 25.4
- **시장 요약 노트**: KOSPI -1.87%, USD/KRW 1340.71. Headlines loaded. Flows loaded.
- **수급 요약**: 외국인 -5496억 / 기관 -716억 / 개인 +4866억
- **일간 매크로**: 미10년 4.84% / 미2년 4.27% / 2-10 0.57%p / DXY 105.81
- **월간 매크로**: 실업률 4.00% / CPI YoY 3.73% / Core CPI YoY 2.93% / PMI n/a
- **분기/구조**: GDP QoQ 연율 4.30% / 기준금리 3.88% / 실질금리 2.77%

## 4) 위원회 핵심 포인트
- 다수 국면 태그: RISK_OFF.
  ↳ 출처: `regime_tuner`
- 코스피와 코스닥이 각각 1.87%, 1.63% 하락했다. 외국인이 두 시장에서 5,496억원을 순매도했고, 원·달러 환율은 1,340.71원으로 0.80% 상승했다.
  ↳ 출처: `CORE_SIGNALS, korean_market_flow_breakdown`
- 코스피 5일 누적 하락률은 6.553%로 20일 누적 하락률 1.711%보다 컸다. 원·달러는 5일간 1.793% 상승했고, VIX 25.40은 5일 평균 24.046을 웃돌았다.
  ↳ 출처: `CORE_SIGNALS, news_digest`

## 5) AI 에이전트 의견
### 매크로 담당자
- 한줄 요약: 단기 증시 하락·고금리·변동성 확대로 위험회피가 우세하나 한국 월별 수출·고용 개선 등 상충 신호로 보수적 해석이 필요하다.
- 국면 태그: RISK_OFF / 신뢰도: MED
- 핵심 주장: 코스피 일간 -1.87%·5일 -6.55%, 원/달러 5일 +1.79%, VIX 25.4(5일 평균 24.05)로 단기 위험회피가 우세하나 20일 누적(-1.71%)과 변동성 확대 국면을 감안해 단정은 보류한다.
- 핵심 주장: 미국 10년물 금리 4.84%와 높은 물가(CPI 3.73%·PCE 3.84%), NFP -6.0이 긴축·둔화 우려를 자극하나 HY OAS(3.85)는 극단적 경색 수준이 아니어서 방향성 불확실성이 남는다.
- 핵심 주장: 한국 월별(중기)은 2026년 10월 선행(-0.4p)·전산업생산(-2.12%, 전월비)과 11월 소비자심리(-2.3p, 전월비)가 약세이나, 11월 수출금액지수(+105.6%, 전년동월비)·10월 실업률(-0.1%p, 전월비) 개선이 일별 위험회피와 상충하며 11월 한국 CPI(+2.73%, 전년동월비)는 단정 어렵다.

### 수급 담당자
- 한줄 요약: 고환율·연준 금리 부담 속 외국인 KOSPI 중심 이탈과 개인 저가 매수가 맞선 위험회피 수급 국면입니다.
- 국면 태그: RISK_OFF / 신뢰도: MED
- 핵심 주장: 원/달러 수치 불일치(1340.71 vs 1350.73) 확인. 핵심 키워드(고환율·연준/금리·반도체/AI) 속 전체 외국인 -5,496억(KOSPI -4,137억·KOSDAQ -1,359억)·기관 -716억 매도가 KOSPI 중심 약세를 주도하며, 차익실현보다 환율·금리 연동 이탈 성격입니다.
- 핵심 주장: 미10년물 4.84%·미 연방금리 3.88%·HY OAS 3.85%·IG OAS 1.01%와 연준 인상 우려·AI 경쟁 속 KOSPI 5일 -6.55%·20일 -1.71%, 원/달러 5일 +1.79%, 미국 변동성 VIX 25.40(5일 평균 24.05)로 위험회피 지속이며 국내 변동성 직접 판단 제한적 (VKOSPI 미제공)입니다.
- 핵심 주장: 개인 전체 +4,866억(KOSPI +3,374억·KOSDAQ +1,492억)은 펀더멘털보다 단기 저가 매수 성격이며, 중기 한국 2026년10월 선행지수(-0.4p 전월차)·전산업생산(-2.12% 전월비) 부진과 11월 수출금액지수(+105.62% 전년비) 호조가 상충해 단독 흡수 지속성은 제한적입니다.

### 섹터 담당자
- 한줄 요약: 금리·환율 부담과 5일 누적 약세 속 반도체·AI 및 철강 테마만 제한적으로 부각되는 위험회피 장세입니다.
- 국면 태그: RISK_OFF / 신뢰도: MED
- 핵심 주장: 미 10년물 금리(4.84%)·연준 매파 발언과 원/달러 상승(5일 +1.79%), VIX 25.40 속에 코스피 5일 누적 -6.55% 및 외인·기관 매도로 위험회피가 우세합니다.
- 핵심 주장: 개별 업종 등락 데이터는 미제공이나 헤드라인상 반도체·AI 기술 경쟁과 대캐나다 철강 관세 면제 논의가 부각되며, 시장 폭(-0.486)·유동성(-0.186) 약화로 테마 확산은 제한적입니다.
- 핵심 주장: 중기 국내 배경은 2026년 10월 생산·소비(전월비)·경기(전월차)와 11월 심리(전월차) 둔화가 10월 실업률(전월차 -0.1%p)·11월 수출금액지수(전년동월비 +105.6%) 개선과 상충하며 물가는 맥락 판단이 필요합니다.

### 리스크 담당자
- 한줄 요약: 다일 증시 하락·고변동성(VIX 25.4)·외국인 순매도로 단기 위험회피 우세하나 신용스프레드 안정·한국 고용·수출 지표가 상충해 경계 유지.
- 국면 태그: RISK_OFF / 신뢰도: MED
- 핵심 주장: 일별·다일 시장 신호상 코스피 5일 누적 -6.55%, VIX 25.40(5일 평균 24.05), 원/달러 5일 +1.79%, 외국인 -5,496억 순매도로 위험회피 압력이 누적됨.
- 핵심 주장: 미 10년물 금리 4.84%와 미 CPI 3.73% 부담이 리스크를 키우나, HY OAS 3.85 및 코스피 20일 누적 -1.71%를 감안하면 시스템 패닉 수준은 아님.
- 핵심 주장: 중기 배경인 한국 지표는 2026.10 선행(-0.4p)·전산업생산(-2.12%)·소매(-4.20%)와 2026.11 소비심리(-2.3p)가 전월비 부진하나, 10월 실업률(전월비 -0.1%p)·11월 수출금액지수(전년동월비 +105.62%)는 개선돼 상충함.

### 이익모멘텀 담당자
- 한줄 요약: 이익 추정치 상향 근거가 부족하고 고금리·수일간 약세가 겹쳐 보수적 접근이 필요하나, 한국 내수 둔화와 수출 지표 상충을 함께 점검해야 한다.
- 국면 태그: RISK_OFF / 신뢰도: MED
- 핵심 주장: 실적 모멘텀 점수(0.0)가 중립에 머문 가운데 코스피 5일 누적 -6.55%(20일 -1.71%)와 VIX 5일 평균 24.05 등 수일간 약세가 이어져 이익 추정치 상향 근거가 부족하다.
- 핵심 주장: AI 칩 경쟁·철강 관세 면제 요청은 단기 헤드라인 성격이 크나, 미국 10년물 금리 4.84%·물가(PCE 3.84%)와 연준 긴축 발언은 기업 조달비용과 마진 압박 요인이다.
- 핵심 주장: 중기 배경인 한국 지표는 2026년 10월 전월 대비 전산업생산(-2.12%)·소매판매(-4.20%) 둔화와 11월 전년 동월 대비 수출금액지수(+105.62%)가 상충하며, 10월 전년 동월 대비 PPI(+7.21%)는 맥락 확인이 필요하다.

### 브레드스 담당자
- 한줄 요약: 한·미 지수 동반 하락, 코스피 5일 -6.55% 및 시장 폭 약세(-0.486)와 고변동성(VIX 25.4)이 겹친 위험회피 구간입니다.
- 국면 태그: RISK_OFF / 신뢰도: MED
- 핵심 주장: 한·미 주요 지수가 동반 하락(코스피 -1.87%, S&P500 -1.30%, 다우 -1.62%)했고, 코스피 5일 -6.55%·20일 -1.71%에 반전 신호도 부재해 하방 확산이 이어지고 있다.
- 핵심 주장: 시장 폭 점수(-0.486)가 약세이고 양 시장 외국인(-5,496억)·기관(-716억) 동반 매도가 출회됐으며, VIX(25.40, 5일 평균 24.05)가 VIX3M(25.83)에 근접해 경계 구간이다.
- 핵심 주장: 일별 시장과 구분된 중기 한국 경기 배경은 2026년 10월 전월 대비 선행·동행지수(-0.4p)·생산·소비와 11월 심리가 둔화했으나, 11월 전년 동월 대비 수출금액지수(+105.62%)·10월 전월 대비 실업률(-0.1%p)은 개선돼 혼재한다.

### 유동성 담당자
- 한줄 요약: 미 고금리·강달러·높은 변동성(VIX 5일 평균 24.05)과 매파 연준 경계가 누적되어 유동성 측면의 보수적 위험회피 대응이 필요합니다.
- 국면 태그: RISK_OFF / 신뢰도: MED
- 핵심 주장: 미국 10년물 금리 4.84%·실질금리 2.77%의 긴축적 수준과 연준 추가 금리 인상 경계 발언이 정책 불확실성과 유동성 압박을 키우고 있습니다.
- 핵심 주장: 달러인덱스 105.81 강세 속 원/달러 환율이 5일 누적 +1.79% 상승했고, VIX도 25.40(5일 평균 24.05)으로 높은 변동성이 지속됩니다.
- 핵심 주장: 미국 하이일드 스프레드(3.85)는 급격한 신용경색 전 단계이나 유동성 점수(-0.186)가 약세이며, 한국 중기 배경도 2026년 10월 경기·생산 전월 대비 둔화와 11월 수출금액지수 전년 동월 대비 +105.6%가 상충하고 11월 소비자물가(전년 동월 대비 +2.73%)는 맥락 확인이 필요합니다.

## 6) 에이전트 회의록(1라운드)
- 라운드: 1
- 지표 활용 체크: 7/7명이 수치형 지표 근거를 인용했습니다.
- 진행 메모: 오늘은 7명 중 5명이 숫자 지표를 직접 언급했습니다. 분위기는 급하게 베팅하기보다, 근거를 확인하고 천천히 가자는 쪽으로 모였습니다.
- [매크로 담당자] 저는 매크로 담당자 입장에서 '단기 증시 하락·고금리·변동성 확대로 위험회피가 우세하나 한국 월별 수출·고용 개선 등 상충 신호로 보수적 해석이 필요하다.' 의견을 유지합니다. 근거 숫자는 kospi_change_pct=-1.87%입니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.korea_macro_context, snapshot.market_summary.kospi_change_pct, snapshot.cumulative_context.kospi_5d_cum_pct, snapshot.cumulative_context.kospi_20d_cum_pct, snapshot.cumulative_context.usdkrw_5d_change_pct, snapshot.cumulative_context.vix_5d_avg, snapshot.macro.daily.us10y, snapshot.macro.monthly.cpi_yoy
- [수급 담당자] 저는 수급 담당자 입장에서 '고환율·연준 금리 부담 속 외국인 KOSPI 중심 이탈과 개인 저가 매수가 맞선 위험회피 수급 국면입니다.' 의견을 유지합니다. 근거 숫자는 foreign_net=-5496억입니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.flow_summary.foreign_net, snapshot.korean_market_flow, snapshot.markets.fx.usdkrw, snapshot.macro.daily.usdkrw, snapshot.macro.daily.us10y, snapshot.macro.structural.fed_funds_rate, snapshot.macro.structural.hy_oas, snapshot.cumulative_context.kospi_5d_cum_pct
- [섹터 담당자] 저는 섹터 담당자 입장에서 '금리·환율 부담과 5일 누적 약세 속 반도체·AI 및 철강 테마만 제한적으로 부각되는 위험회피 장세입니다.' 의견을 유지합니다. 근거 숫자는 vix=25.4입니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.news_headlines, snapshot.sector_moves, snapshot.cumulative_context.kospi_5d_cum_pct, snapshot.cumulative_context.usdkrw_5d_change_pct, snapshot.cumulative_context.vix_5d_avg, snapshot.markets.volatility.vix, snapshot.macro.daily.us10y, snapshot.flow_summary.note
- [리스크 담당자] 저는 리스크 담당자 입장에서 '다일 증시 하락·고변동성(VIX 25.4)·외국인 순매도로 단기 위험회피 우세하나 신용스프레드 안정·한국 고용·수출 지표가 상충해 경계 유지.' 의견을 유지합니다. 근거 숫자는 vix=25.4, foreign_net=-5496억입니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.cumulative_context.kospi_5d_cum_pct, snapshot.cumulative_context.kospi_20d_cum_pct, snapshot.cumulative_context.vix_5d_avg, snapshot.cumulative_context.usdkrw_5d_change_pct, snapshot.markets.volatility.vix, snapshot.flow_summary.foreign_net, snapshot.macro.daily.us10y, snapshot.macro.monthly.cpi_yoy
- [이익모멘텀 담당자] 저는 이익모멘텀 담당자 입장에서 '이익 추정치 상향 근거가 부족하고 고금리·수일간 약세가 겹쳐 보수적 접근이 필요하나, 한국 내수 둔화와 수출 지표 상충을 함께 점검해야 한다.' 의견을 유지합니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.phase_two_signals.earnings_signal_score, snapshot.cumulative_context.kospi_5d_cum_pct, snapshot.cumulative_context.kospi_20d_cum_pct, snapshot.cumulative_context.vix_5d_avg, snapshot.news_headlines, snapshot.macro.daily.us10y, snapshot.macro.monthly.pce_yoy, snapshot.korea_macro_context
- [브레드스 담당자] 저는 브레드스 담당자 입장에서 '한·미 지수 동반 하락, 코스피 5일 -6.55% 및 시장 폭 약세(-0.486)와 고변동성(VIX 25.4)이 겹친 위험회피 구간입니다.' 의견을 유지합니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.markets.kr.kospi_pct, snapshot.markets.us.sp500_pct, snapshot.cumulative_context.kospi_5d_cum_pct, snapshot.cumulative_context.kospi_20d_cum_pct, snapshot.cumulative_context.reversal_signal, snapshot.cumulative_context.vix_5d_avg, snapshot.macro.daily.vix3m, snapshot.phase_two_signals.breadth_signal_score
- [유동성 담당자] 저는 유동성 담당자 입장에서 '미 고금리·강달러·높은 변동성(VIX 5일 평균 24.05)과 매파 연준 경계가 누적되어 유동성 측면의 보수적 위험회피 대응이 필요합니다.' 의견을 유지합니다. 근거 숫자는 real_rate=2.77%, dxy=105.81입니다. 결론은 성급하게 방향 바꾸지 말고, 근거 확인 후 대응하자는 쪽입니다.
  - 참조 근거: snapshot.macro.daily.us10y, snapshot.macro.structural.real_rate, snapshot.news_headlines, snapshot.macro.daily.dxy, snapshot.cumulative_context.usdkrw_5d_change_pct, snapshot.macro.daily.vix, snapshot.cumulative_context.vix_5d_avg, snapshot.macro.structural.hy_oas
- 라운드 결론: 의장 정리: 오늘 다수 의견은 리스크 오프입니다. 근거는 KOSPI -1.87%, USD/KRW 1340.71(+0.80%), VIX 25.4, 외국인 -5496억이고, 뉴스는 금리·변동성·지정학 이슈 중심의 경계 톤입니다. 따라서 비중은 방어적으로 유지하고, 변동성 완화 전까지 공격적 확대는 미룹니다.

## 7) 이견 사항
- 단기 위험회피와 중기 고용·수출 개선: 다수=위원 전원은 지수 하락, 환율 상승, 외국인 순매도를 근거로 단기 위험회피가 우세하다고 판단했다., 소수=10월 실업률 하락과 11월 수출금액지수 상승은 중기 완충 신호다., 에이전트=[해당 없음]
  - 의미: 매크로·리스크 담당자도 지적한 증거 간 충돌이다. 단기 판단은 유지하되 약세가 중기까지 이어질 것이라는 판단의 확신은 낮춘다.

## 8) AI 원문 응답 (디버깅/검토용)
### 매크로 담당자
```text
{"agent_name": "MACRO", "core_claims": ["코스피 일간 -1.87%·5일 -6.55%, 원/달러 5일 +1.79%, VIX 25.4(5일 평균 24.05)로 단기 위험회피가 우세하나 20일 누적(-1.71%)과 변동성 확대 국면을 감안해 단정은 보류한다.", "미국 10년물 금리 4.84%와 높은 물가(CPI 3.73%·PCE 3.84%), NFP -6.0이 긴축·둔화 우려를 자극하나 HY OAS(3.85)는 극단적 경색 수준이 아니어서 방향성 불확실성이 남는다.", "한국 월별(중기)은 2026년 10월 선행(-0.4p)·전산업생산(-2.12%, 전월비)과 11월 소비자심리(-2.3p, 전월비)가 약세이나, 11월 수출금액지수(+105.6%, 전년동월비)·10월 실업률(-0.1%p, 전월비) 개선이 일별 위험회피와 상충하며 11월 한국 CPI(+2.73%, 전년동월비)는 단정 어렵다."], "korean_comment": "단기 증시 하락·고금리·변동성 확대로 위험회피가 우세하나 한국 월별 수출·고용 개선 등 상충 신호로 보수적 해석이 필요하다.", "regime_tag": "RISK_OFF", "evidence_ids": ["snapshot.korea_macro_context", "snapshot.market_summary.kospi_change_pct", "snapshot.cumulative_context.kospi_5d_cum_pct", "snapshot.cumulative_context.kospi_20d_cum_pct", "snapshot.cumulative_context.usdkrw_5d_change_pct", "snapshot.cumulative_context.vix_5d_avg", "snapshot.macro.daily.us10y", "snapshot.macro.monthly.cpi_yoy", "snapshot.macro.monthly.nfp_change", "snapshot.macro.structural.hy_oas"], "confidence": "MED"}
```
### 수급 담당자
```text
{"agent_name": "FLOW", "core_claims": ["원/달러 수치 불일치(1340.71 vs 1350.73) 확인. 핵심 키워드(고환율·연준/금리·반도체/AI) 속 전체 외국인 -5,496억(KOSPI -4,137억·KOSDAQ -1,359억)·기관 -716억 매도가 KOSPI 중심 약세를 주도하며, 차익실현보다 환율·금리 연동 이탈 성격입니다.", "미10년물 4.84%·미 연방금리 3.88%·HY OAS 3.85%·IG OAS 1.01%와 연준 인상 우려·AI 경쟁 속 KOSPI 5일 -6.55%·20일 -1.71%, 원/달러 5일 +1.79%, 미국 변동성 VIX 25.40(5일 평균 24.05)로 위험회피 지속이며 국내 변동성 직접 판단 제한적 (VKOSPI 미제공)입니다.", "개인 전체 +4,866억(KOSPI +3,374억·KOSDAQ +1,492억)은 펀더멘털보다 단기 저가 매수 성격이며, 중기 한국 2026년10월 선행지수(-0.4p 전월차)·전산업생산(-2.12% 전월비) 부진과 11월 수출금액지수(+105.62% 전년비) 호조가 상충해 단독 흡수 지속성은 제한적입니다."], "korean_comment": "고환율·연준 금리 부담 속 외국인 KOSPI 중심 이탈과 개인 저가 매수가 맞선 위험회피 수급 국면입니다.", "regime_tag": "RISK_OFF", "evidence_ids": ["snapshot.flow_summary.foreign_net", "snapshot.korean_market_flow", "snapshot.markets.fx.usdkrw", "snapshot.macro.daily.usdkrw", "snapshot.macro.daily.us10y", "snapshot.macro.structural.fed_funds_rate", "snapshot.macro.structural.hy_oas", "snapshot.cumulative_context.kospi_5d_cum_pct", "snapshot.news_headlines", "snapshot.korea_macro_context"], "confidence": "MED"}
```
### 섹터 담당자
```text
{"agent_name": "SECTOR", "core_claims": ["미 10년물 금리(4.84%)·연준 매파 발언과 원/달러 상승(5일 +1.79%), VIX 25.40 속에 코스피 5일 누적 -6.55% 및 외인·기관 매도로 위험회피가 우세합니다.", "개별 업종 등락 데이터는 미제공이나 헤드라인상 반도체·AI 기술 경쟁과 대캐나다 철강 관세 면제 논의가 부각되며, 시장 폭(-0.486)·유동성(-0.186) 약화로 테마 확산은 제한적입니다.", "중기 국내 배경은 2026년 10월 생산·소비(전월비)·경기(전월차)와 11월 심리(전월차) 둔화가 10월 실업률(전월차 -0.1%p)·11월 수출금액지수(전년동월비 +105.6%) 개선과 상충하며 물가는 맥락 판단이 필요합니다."], "korean_comment": "금리·환율 부담과 5일 누적 약세 속 반도체·AI 및 철강 테마만 제한적으로 부각되는 위험회피 장세입니다.", "regime_tag": "RISK_OFF", "evidence_ids": ["snapshot.news_headlines", "snapshot.sector_moves", "snapshot.cumulative_context.kospi_5d_cum_pct", "snapshot.cumulative_context.usdkrw_5d_change_pct", "snapshot.cumulative_context.vix_5d_avg", "snapshot.markets.volatility.vix", "snapshot.macro.daily.us10y", "snapshot.flow_summary.note", "snapshot.phase_two_signals.breadth_signal_score", "snapshot.korea_macro_context"], "confidence": "MED"}
```
### 리스크 담당자
```text
{"agent_name": "RISK", "core_claims": ["일별·다일 시장 신호상 코스피 5일 누적 -6.55%, VIX 25.40(5일 평균 24.05), 원/달러 5일 +1.79%, 외국인 -5,496억 순매도로 위험회피 압력이 누적됨.", "미 10년물 금리 4.84%와 미 CPI 3.73% 부담이 리스크를 키우나, HY OAS 3.85 및 코스피 20일 누적 -1.71%를 감안하면 시스템 패닉 수준은 아님.", "중기 배경인 한국 지표는 2026.10 선행(-0.4p)·전산업생산(-2.12%)·소매(-4.20%)와 2026.11 소비심리(-2.3p)가 전월비 부진하나, 10월 실업률(전월비 -0.1%p)·11월 수출금액지수(전년동월비 +105.62%)는 개선돼 상충함."], "korean_comment": "다일 증시 하락·고변동성(VIX 25.4)·외국인 순매도로 단기 위험회피 우세하나 신용스프레드 안정·한국 고용·수출 지표가 상충해 경계 유지.", "regime_tag": "RISK_OFF", "evidence_ids": ["snapshot.cumulative_context.kospi_5d_cum_pct", "snapshot.cumulative_context.kospi_20d_cum_pct", "snapshot.cumulative_context.vix_5d_avg", "snapshot.cumulative_context.usdkrw_5d_change_pct", "snapshot.markets.volatility.vix", "snapshot.flow_summary.foreign_net", "snapshot.macro.daily.us10y", "snapshot.macro.monthly.cpi_yoy", "snapshot.macro.structural.hy_oas", "snapshot.korea_macro_context"], "confidence": "MED"}
```
### 이익모멘텀 담당자
```text
{"agent_name": "EARNINGS-REVISION", "core_claims": ["실적 모멘텀 점수(0.0)가 중립에 머문 가운데 코스피 5일 누적 -6.55%(20일 -1.71%)와 VIX 5일 평균 24.05 등 수일간 약세가 이어져 이익 추정치 상향 근거가 부족하다.", "AI 칩 경쟁·철강 관세 면제 요청은 단기 헤드라인 성격이 크나, 미국 10년물 금리 4.84%·물가(PCE 3.84%)와 연준 긴축 발언은 기업 조달비용과 마진 압박 요인이다.", "중기 배경인 한국 지표는 2026년 10월 전월 대비 전산업생산(-2.12%)·소매판매(-4.20%) 둔화와 11월 전년 동월 대비 수출금액지수(+105.62%)가 상충하며, 10월 전년 동월 대비 PPI(+7.21%)는 맥락 확인이 필요하다."], "korean_comment": "이익 추정치 상향 근거가 부족하고 고금리·수일간 약세가 겹쳐 보수적 접근이 필요하나, 한국 내수 둔화와 수출 지표 상충을 함께 점검해야 한다.", "regime_tag": "RISK_OFF", "evidence_ids": ["snapshot.phase_two_signals.earnings_signal_score", "snapshot.cumulative_context.kospi_5d_cum_pct", "snapshot.cumulative_context.kospi_20d_cum_pct", "snapshot.cumulative_context.vix_5d_avg", "snapshot.news_headlines", "snapshot.macro.daily.us10y", "snapshot.macro.monthly.pce_yoy", "snapshot.korea_macro_context"], "confidence": "MED"}
```
### 브레드스 담당자
```text
{"agent_name": "breadth_technical", "core_claims": ["한·미 주요 지수가 동반 하락(코스피 -1.87%, S&P500 -1.30%, 다우 -1.62%)했고, 코스피 5일 -6.55%·20일 -1.71%에 반전 신호도 부재해 하방 확산이 이어지고 있다.", "시장 폭 점수(-0.486)가 약세이고 양 시장 외국인(-5,496억)·기관(-716억) 동반 매도가 출회됐으며, VIX(25.40, 5일 평균 24.05)가 VIX3M(25.83)에 근접해 경계 구간이다.", "일별 시장과 구분된 중기 한국 경기 배경은 2026년 10월 전월 대비 선행·동행지수(-0.4p)·생산·소비와 11월 심리가 둔화했으나, 11월 전년 동월 대비 수출금액지수(+105.62%)·10월 전월 대비 실업률(-0.1%p)은 개선돼 혼재한다."], "korean_comment": "한·미 지수 동반 하락, 코스피 5일 -6.55% 및 시장 폭 약세(-0.486)와 고변동성(VIX 25.4)이 겹친 위험회피 구간입니다.", "regime_tag": "RISK_OFF", "evidence_ids": ["snapshot.markets.kr.kospi_pct", "snapshot.markets.us.sp500_pct", "snapshot.cumulative_context.kospi_5d_cum_pct", "snapshot.cumulative_context.kospi_20d_cum_pct", "snapshot.cumulative_context.reversal_signal", "snapshot.cumulative_context.vix_5d_avg", "snapshot.macro.daily.vix3m", "snapshot.phase_two_signals.breadth_signal_score", "snapshot.korean_market_flow", "snapshot.korea_macro_context"], "confidence": "MED"}
```
### 유동성 담당자
```text
{"agent_name": "LIQUIDITY/POLICY", "core_claims": ["미국 10년물 금리 4.84%·실질금리 2.77%의 긴축적 수준과 연준 추가 금리 인상 경계 발언이 정책 불확실성과 유동성 압박을 키우고 있습니다.", "달러인덱스 105.81 강세 속 원/달러 환율이 5일 누적 +1.79% 상승했고, VIX도 25.40(5일 평균 24.05)으로 높은 변동성이 지속됩니다.", "미국 하이일드 스프레드(3.85)는 급격한 신용경색 전 단계이나 유동성 점수(-0.186)가 약세이며, 한국 중기 배경도 2026년 10월 경기·생산 전월 대비 둔화와 11월 수출금액지수 전년 동월 대비 +105.6%가 상충하고 11월 소비자물가(전년 동월 대비 +2.73%)는 맥락 확인이 필요합니다."], "korean_comment": "미 고금리·강달러·높은 변동성(VIX 5일 평균 24.05)과 매파 연준 경계가 누적되어 유동성 측면의 보수적 위험회피 대응이 필요합니다.", "regime_tag": "RISK_OFF", "evidence_ids": ["snapshot.macro.daily.us10y", "snapshot.macro.structural.real_rate", "snapshot.news_headlines", "snapshot.macro.daily.dxy", "snapshot.cumulative_context.usdkrw_5d_change_pct", "snapshot.macro.daily.vix", "snapshot.cumulative_context.vix_5d_avg", "snapshot.macro.structural.hy_oas", "snapshot.phase_two_signals.liquidity_signal_score", "snapshot.korea_macro_context"], "confidence": "MED"}
```