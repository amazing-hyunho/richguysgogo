from __future__ import annotations

import json
import sqlite3
from datetime import date
from pathlib import Path


def _fetch_fear_greed() -> dict:
    """빌드 시 CNN Fear & Greed Index를 가져옵니다. 실패 시 None 반환.

    CNN API가 봇 차단(418)을 반환할 경우 Alternative.me의 크립토 F&G 지수로 폴백.
    """
    import urllib.request

    def _try_cnn() -> dict | None:
        try:
            urls = [
                "https://production.dataviz.cnn.io/index/fearandgreed/graphdata",
                "https://production.dataviz.cnn.io/index/fearandgreed/graphdata/",
            ]
            headers = {
                "User-Agent": (
                    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                    "AppleWebKit/537.36 (KHTML, like Gecko) "
                    "Chrome/124.0.0.0 Safari/537.36"
                ),
                "Accept": "application/json, text/plain, */*",
                "Referer": "https://edition.cnn.com/markets/fear-and-greed",
                "Origin": "https://edition.cnn.com",
            }
            for url in urls:
                req = urllib.request.Request(url, headers=headers)
                with urllib.request.urlopen(req, timeout=8) as resp:
                    raw = json.loads(resp.read().decode())
                fg = raw.get("fear_and_greed", {})
                score = fg.get("score")
                rating = fg.get("rating", "")
                if score is None:
                    continue
                prev = raw.get("fear_and_greed_historical", {})
                prev_close = None
                if isinstance(prev.get("data"), list) and len(prev["data"]) >= 2:
                    prev_close = prev["data"][-2].get("y")
                return {
                    "score": round(float(score), 1),
                    "rating": rating,
                    "prev_close": round(float(prev_close), 1) if prev_close is not None else None,
                    "source": "cnn",
                }
        except Exception as exc:
            print(f"fear_greed_cnn_failed: {exc}")
        return None

    def _try_alternative_me() -> dict | None:
        """Alternative.me Crypto Fear & Greed (폴백 — 암호화폐 시장 기반)."""
        try:
            url = "https://api.alternative.me/fng/?limit=2&format=json"
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=8) as resp:
                raw = json.loads(resp.read().decode())
            items = raw.get("data", [])
            if not items:
                return None
            score = float(items[0]["value"])
            rating = items[0].get("value_classification", "")
            prev_close = float(items[1]["value"]) if len(items) >= 2 else None
            return {
                "score": round(score, 1),
                "rating": rating.lower(),
                "prev_close": round(prev_close, 1) if prev_close is not None else None,
                "source": "alternative.me (crypto)",
            }
        except Exception as exc:
            print(f"fear_greed_altme_failed: {exc}")
        return None

    result = _try_cnn() or _try_alternative_me()
    if result:
        src = result.get("source", "")
        print(f"fear_greed_ok: score={result['score']} rating={result['rating']} source={src}")
        return result
    print("fear_greed_fetch_failed: all sources exhausted")
    return {"score": None, "rating": None, "prev_close": None, "source": None}

ROOT_DIR = Path(__file__).resolve().parents[1]

try:
    from committee.core.database import init_db
except ModuleNotFoundError:
    import sys
    sys.path.insert(0, str(ROOT_DIR))
    from committee.core.database import init_db
DB_PATH = ROOT_DIR / "data" / "investment.db"
RUNS_DIR = ROOT_DIR / "runs"
OUTPUT_PATH = ROOT_DIR / "docs" / "dashboard.html"
TEMPLATE_PATH = ROOT_DIR / "docs" / "dashboard_template.html"

AGENT_OWNER_LABELS = {
    "macro": "매크로 담당자",
    "flow": "수급 담당자",
    "sector": "섹터 담당자",
    "risk": "리스크 담당자",
    "earnings": "이익모멘텀 담당자",
    "breadth": "브레드스 담당자",
    "liquidity": "유동성 담당자",
}

AGENT_SPEAKING_ORDER = ["risk", "macro", "flow", "earnings", "liquidity", "sector", "breadth"]
AGENT_SPEAKING_ORDER_INDEX = {name: idx for idx, name in enumerate(AGENT_SPEAKING_ORDER)}


def map_agent_owner(agent_name: str) -> str:
    return AGENT_OWNER_LABELS.get(agent_name, f"{agent_name} 담당자")


def fetch_rows(conn: sqlite3.Connection, query: str) -> list[dict[str, object]]:
    conn.row_factory = sqlite3.Row
    return [dict(row) for row in conn.execute(query).fetchall()]


def list_run_paths() -> list[Path]:
    return sorted(
        path for path in RUNS_DIR.glob("*.json")
        if path.is_file() and path.stem[:4].isdigit()
    )


def load_run_payload(path: Path) -> dict[str, object] | None:
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except Exception:
        return None


def normalize_minute(minute: dict[str, object]) -> dict[str, object]:
    speaker = str(minute.get("speaker", ""))
    return {
        "speaker": speaker,
        "speaker_label": minute.get("speaker_label") or map_agent_owner(speaker),
        "summary": minute.get("summary", ""),
        "references": minute.get("references", []),
        "internal_regime_tag": minute.get("internal_regime_tag"),
    }


def sort_minutes(minutes: list[dict[str, object]]) -> list[dict[str, object]]:
    return sorted(
        minutes,
        key=lambda item: (
            AGENT_SPEAKING_ORDER_INDEX.get(str(item.get("speaker", "")), len(AGENT_SPEAKING_ORDER)),
            str(item.get("speaker_label", "")),
        ),
    )


def load_committee_history() -> list[dict[str, object]]:
    history: list[dict[str, object]] = []
    for path in list_run_paths():
        payload = load_run_payload(path)
        if not payload:
            continue

        committee = payload.get("committee_result", {})
        guidance = committee.get("ops_guidance", [])
        ok_text = next((item.get("text", "") for item in guidance if item.get("level") == "OK"), "")
        caution_text = next((item.get("text", "") for item in guidance if item.get("level") == "CAUTION"), "")
        avoid_text = next((item.get("text", "") for item in guidance if item.get("level") == "AVOID"), "")
        history.append(
            {
                "market_date": payload.get("market_date", path.stem),
                "consensus": committee.get("consensus", ""),
                "ok_count": sum(1 for item in guidance if item.get("level") == "OK"),
                "caution_count": sum(1 for item in guidance if item.get("level") == "CAUTION"),
                "avoid_count": sum(1 for item in guidance if item.get("level") == "AVOID"),
                "ok_text": ok_text,
                "caution_text": caution_text,
                "avoid_text": avoid_text,
            }
        )
    return history



def load_latest_stances() -> dict[str, object]:
    latest_path = max(list_run_paths(), default=None)
    if latest_path is None:
        return {"market_date": "-", "stances": []}

    payload = load_run_payload(latest_path)
    if not payload:
        return {"market_date": latest_path.stem, "stances": []}

    stances = []
    for stance in payload.get("stances", []):
        stances.append(
            {
                "agent_name": stance.get("agent_name", "-"),
                "agent_owner": map_agent_owner(stance.get("agent_name", "")),
                "confidence": stance.get("confidence", "-"),
                "korean_comment": stance.get("korean_comment", ""),
                "core_claims": stance.get("core_claims", []),
            }
        )

    stances.sort(key=lambda item: AGENT_SPEAKING_ORDER_INDEX.get(item["agent_name"], len(AGENT_SPEAKING_ORDER)))
    return {
        "market_date": payload.get("market_date", latest_path.stem),
        "stances": stances,
    }



def _meeting_dates() -> list[str]:
    candidates = {p.stem for p in list_run_paths()}
    if RUNS_DIR.exists():
        candidates.update(p.name for p in RUNS_DIR.iterdir() if p.is_dir())
    valid = []
    for value in candidates:
        try:
            parsed = date.fromisoformat(value)
        except ValueError:
            continue
        if value == parsed.isoformat() and parsed <= date.today():
            valid.append(value)
    return sorted(valid, reverse=True)


def _load_meeting(day: str) -> dict[str, object] | None:
    payload = load_run_payload(RUNS_DIR / f"{day}.json")
    payload = payload if isinstance(payload, dict) else {}
    if payload.get("market_date") not in (None, day):
        payload = {}
    debate = payload.get("debate_round")
    source = "run"
    def valid_minutes(value):
        if not isinstance(value, dict) or not isinstance(value.get("minutes"), list):
            return []
        return [m for m in value["minutes"] if isinstance(m, dict) and m.get("speaker") and m.get("summary")]
    minutes = valid_minutes(debate)
    if not minutes:
        debate = load_run_payload(RUNS_DIR / day / "debate_round.json")
        minutes = valid_minutes(debate)
        source = "saved_artifact"
    if not minutes:
        return None
    stances = payload.get("stances") or load_run_payload(RUNS_DIR / day / "stances.json") or []
    by_agent = {x.get("agent_name"): x for x in stances if isinstance(x, dict)} if isinstance(stances, list) else {}
    normalized = []
    for minute in minutes:
        item = normalize_minute(minute)
        stance = by_agent.get(item["speaker"], {})
        item["internal_regime_tag"] = item["internal_regime_tag"] or stance.get("regime_tag")
        item["headline"] = stance.get("korean_comment") or item["summary"]
        item["core_claims"] = stance.get("core_claims", [])
        normalized.append(item)
    committee = payload.get("committee_result") or load_run_payload(RUNS_DIR / day / "committee_result.json") or {}
    committee = committee if isinstance(committee, dict) else {}
    return {"market_date": day, "generated_at": payload.get("generated_at"),
            "enabled": True, "source": source, "stale": day < date.today().isoformat(),
            "round_index": debate.get("round_index"), "facilitator_note": debate.get("facilitator_note", ""),
            "round_conclusion": debate.get("round_conclusion", ""),
            "consensus": committee.get("consensus", ""),
            "key_points": [x["point"] for x in committee.get("key_points", []) if isinstance(x, dict) and x.get("point")][:3],
            "ops_guidance": [x for x in committee.get("ops_guidance", []) if isinstance(x, dict)][:3],
            "minutes": sort_minutes(normalized)}


def load_latest_debate_minutes() -> dict[str, object]:
    for day in _meeting_dates():
        meeting = _load_meeting(day)
        if meeting:
            return meeting
    return {"market_date": "-", "enabled": False, "stale": True,
            "facilitator_note": "", "round_conclusion": "", "minutes": []}


def load_recent_meeting_timeline(limit: int = 7) -> list[dict[str, object]]:
    timeline = []
    if limit <= 0:
        return timeline
    for day in _meeting_dates():
        meeting = _load_meeting(day)
        if meeting:
            timeline.append(meeting)
            if len(timeline) >= limit:
                break
    return timeline


def load_handoff_context() -> dict[str, object]:
    timeline = load_recent_meeting_timeline(limit=2)
    current_session = timeline[0] if timeline else None
    previous_session = timeline[1] if len(timeline) > 1 else None
    return {
        "current_session": current_session,
        "previous_session": previous_session,
        "agent_speaking_order": AGENT_SPEAKING_ORDER,
        "handoff_message": (
            "전일 결론과 오늘 근거를 같은 화면에서 비교해 다음 회의가 전일 판단을 이어서 업데이트할 수 있게 구성했습니다."
        ),
    }



def load_latest_committee() -> dict[str, object]:
    latest_path = max(list_run_paths(), default=None)
    if latest_path is None:
        return {"market_date": "-", "consensus": "-", "key_points": [], "ops_guidance": []}

    payload = load_run_payload(latest_path)
    if not payload:
        return {"market_date": latest_path.stem, "consensus": "-", "key_points": [], "ops_guidance": []}

    committee = payload.get("committee_result", {}) or {}
    key_points = [item.get("point", "") for item in committee.get("key_points", []) if item.get("point")]
    ops_guidance = [
        {
            "level": item.get("level", ""),
            "text": item.get("text", ""),
        }
        for item in committee.get("ops_guidance", [])
        if isinstance(item, dict)
    ]
    return {
        "market_date": payload.get("market_date", latest_path.stem),
        "consensus": committee.get("consensus", ""),
        "key_points": key_points[:3],
        "ops_guidance": ops_guidance[:3],
        "sugeup_narrative": committee.get("sugeup_narrative") or "",
        "generated_at": payload.get("generated_at"),
        "flow_date": ((payload.get("snapshot") or {}).get("korean_market_flow") or {}).get("date"),
        "analysis_status": committee.get("analysis_status") or "complete",
        "analysis_note": committee.get("analysis_note") or "",
    }



def load_news_history(max_entries: int = 40) -> list[dict]:
    """history.jsonl에서 최근 N개 뉴스 스냅샷을 로드 (최신순)."""
    history_path = RUNS_DIR / "news" / "history.jsonl"
    if not history_path.exists():
        latest = load_latest_news_digest()
        return [latest] if latest.get("top_articles") else []
    try:
        lines = history_path.read_text(encoding="utf-8").strip().splitlines()
        recent = lines[-max_entries:] if len(lines) > max_entries else lines
        entries = []
        for line in reversed(recent):
            try:
                obj = json.loads(line)
                if obj.get("top_articles"):
                    entries.append(obj)
            except Exception:
                pass
        # 최신 데이터도 latest_news_digest에서 추가 (중복 방지)
        latest_path = RUNS_DIR / "news" / "latest_news_digest.json"
        if latest_path.exists():
            try:
                latest = json.loads(latest_path.read_text(encoding="utf-8"))
                if latest.get("top_articles") and (not entries or entries[0].get("crawled_at") != latest.get("crawled_at")):
                    entries.insert(0, latest)
            except Exception:
                pass
        return entries[:max_entries]
    except Exception:
        return []


def load_latest_news_digest() -> dict[str, object]:
    digest_path = RUNS_DIR / "news" / "latest_news_digest.json"
    if not digest_path.exists():
        return {
            "crawled_at": "-",
            "news_date": "-",
            "total_collected": 0,
            "topic_counts": [],
            "top_articles": [],
            "sector_hot_topics": [],
        }
    try:
        return json.loads(digest_path.read_text(encoding="utf-8"))
    except Exception:
        return {
            "crawled_at": "-",
            "news_date": "-",
            "total_collected": 0,
            "topic_counts": [],
            "top_articles": [],
            "sector_hot_topics": [],
        }


def _latest_db_flow_snapshots() -> list[tuple[str, dict]]:
    """Prefer repaired DB observations to stale analysis run snapshots."""
    from contextlib import closing
    if not DB_PATH.exists():
        return []
    with closing(sqlite3.connect(DB_PATH.resolve().as_uri() + "?mode=ro", uri=True)) as conn:
        rows = conn.execute("""SELECT date,foreign_net,institution_net,retail_net,
            kospi_foreign_net,kospi_institution_net,kospi_retail_net
            FROM market_flow_daily WHERE foreign_net IS NOT NULL
            AND institution_net IS NOT NULL AND retail_net IS NOT NULL
            AND kospi_foreign_net IS NOT NULL AND kospi_institution_net IS NOT NULL
            AND kospi_retail_net IS NOT NULL AND date <= ?
            AND strftime('%w',date) NOT IN ('0','6') ORDER BY date DESC LIMIT 2""",
            (date.today().isoformat(),)).fetchall()
    return [(r[0], {"KOSPI": {"foreign":r[4],"institution":r[5],"individual":r[6]},
                     "KOSDAQ": {"foreign":r[1]-r[4],"institution":r[2]-r[5],"individual":r[3]-r[6]}})
            for r in rows]


def load_latest_korean_market_flow_breakdown() -> dict[str, object]:
    """Load latest KOSPI/KOSDAQ investor flow breakdown from run snapshot."""
    rows = _latest_db_flow_snapshots()
    if rows:
        return {"market_date": rows[0][0], "market": rows[0][1]}
    latest_path = max(list_run_paths(), default=None)
    if latest_path is None:
        return {"market_date": "-", "market": {}}
    payload = load_run_payload(latest_path) or {}
    snapshot = payload.get("snapshot") or {}
    flow = snapshot.get("korean_market_flow") or {}
    market = flow.get("market") if isinstance(flow, dict) else {}
    return {
        "market_date": payload.get("market_date", latest_path.stem),
        "market": market if isinstance(market, dict) else {},
    }


def load_latest_greed_pot() -> dict[str, object]:
    """Load latest 탐욕의 항아리 LLM output from date-based run artifacts."""
    latest_path = max(list_run_paths(), default=None)
    if latest_path is None:
        return {"market_date": "-", "available": False}
    payload = load_run_payload(latest_path) or {}
    market_date = str(payload.get("market_date", latest_path.stem))
    pot_path = RUNS_DIR / market_date / "greed_pot.json"
    if not pot_path.exists():
        return {"market_date": market_date, "available": False}
    try:
        pot = json.loads(pot_path.read_text(encoding="utf-8"))
        if isinstance(pot, dict):
            pot["market_date"] = market_date
            pot["available"] = True
            return pot
    except Exception as exc:
        return {"market_date": market_date, "available": False, "error": str(exc)}
    return {"market_date": market_date, "available": False}


def load_korean_market_flow_compare() -> dict[str, object]:
    """Load current/previous Korean market flow snapshots for day-over-day comparison."""
    rows = _latest_db_flow_snapshots()
    if rows:
        return {"current_date": rows[0][0], "current": rows[0][1],
                "previous_date": rows[1][0] if len(rows) > 1 else "-",
                "previous": rows[1][1] if len(rows) > 1 else {}}
    run_paths = list_run_paths()
    if not run_paths:
        return {"current_date": "-", "previous_date": "-", "current": {}, "previous": {}}

    snapshots: list[tuple[str, dict[str, object]]] = []
    for path in reversed(run_paths):
        payload = load_run_payload(path) or {}
        snapshot = payload.get("snapshot") or {}
        flow = snapshot.get("korean_market_flow") or {}
        market = flow.get("market") if isinstance(flow, dict) else {}
        if isinstance(market, dict) and market:
            snapshots.append((str(flow.get("date") or payload.get("market_date", path.stem)), market))
        if len(snapshots) >= 2:
            break

    if not snapshots:
        return {"current_date": "-", "previous_date": "-", "current": {}, "previous": {}}
    if len(snapshots) == 1:
        return {
            "current_date": snapshots[0][0],
            "previous_date": "-",
            "current": snapshots[0][1],
            "previous": {},
        }
    return {
        "current_date": snapshots[0][0],
        "previous_date": snapshots[1][0],
        "current": snapshots[0][1],
        "previous": snapshots[1][1],
    }


def load_latest_policy_rates() -> dict[str, object]:
    """Load overseas/domestic policy rates for dashboard summary."""
    latest_path = max(list_run_paths(), default=None)
    if latest_path is None:
        return {"market_date": "-", "domestic_base_rate": None, "overseas_base_rate": None}

    payload = load_run_payload(latest_path) or {}
    snapshot = payload.get("snapshot") or {}
    macro = snapshot.get("macro") or {}
    structural = macro.get("structural") if isinstance(macro, dict) else {}
    overseas_base_rate = None
    if isinstance(structural, dict):
        fed = structural.get("fed_funds_rate")
        if isinstance(fed, (int, float)):
            overseas_base_rate = float(fed)

    domestic_base_rate = None
    try:
        conn = sqlite3.connect(DB_PATH)
        conn.row_factory = sqlite3.Row
        try:
            row = conn.execute(
                """
                SELECT base_rate
                FROM domestic_policy_rate_daily
                ORDER BY date DESC
                LIMIT 1
                """
            ).fetchone()
            if row and row["base_rate"] is not None:
                domestic_base_rate = float(row["base_rate"])
        finally:
            conn.close()
    except Exception:
        domestic_base_rate = None

    return {
        "market_date": payload.get("market_date", latest_path.stem),
        "domestic_base_rate": domestic_base_rate,
        "overseas_base_rate": overseas_base_rate,
    }


def _inject_dashboard_json(template: str, data_json: str) -> str:
    """Replace __DASHBOARD_DATA__ or a baked-in ``const _dash = {...};`` assignment."""
    placeholder = "__DASHBOARD_DATA__"
    if placeholder in template:
        return template.replace(placeholder, data_json, 1)
    marker = "const _dash = "
    start = template.find(marker)
    if start == -1:
        raise ValueError("dashboard_template_missing_data: no __DASHBOARD_DATA__ and no const _dash anchor")
    i = start + len(marker)
    while i < len(template) and template[i] in " \t":
        i += 1
    if i >= len(template) or template[i] != "{":
        raise ValueError("dashboard_template_missing_data: const _dash is not a JSON object")
    depth = 0
    j = i
    while j < len(template):
        c = template[j]
        if c == "{":
            depth += 1
        elif c == "}":
            depth -= 1
            if depth == 0:
                j += 1
                break
        j += 1
    else:
        raise ValueError("dashboard_template_missing_data: unclosed JSON object for const _dash")
    if j >= len(template) or template[j] != ";":
        raise ValueError("dashboard_template_missing_data: expected ';' after const _dash object")
    rest = template[j + 1 :]
    if not rest.startswith("\nconst data = _dash"):
        raise ValueError("dashboard_template_missing_data: unexpected structure after const _dash")
    return template[: start + len(marker)] + data_json + template[j:]


def build_dashboard_html(data: dict[str, object]) -> str:
    # Dashboard payloads include external headlines and user-authored research
    # claims. Escape a closing tag so JSON embedded in the inline script can
    # never terminate that script early.
    data_json = json.dumps(data, ensure_ascii=False).replace("<", "\\u003c")
    template = TEMPLATE_PATH.read_text(encoding="utf-8")
    panel_path = Path(__file__).resolve().parents[1] / "docs" / "supply_chain_panel.html"
    template = template.replace("__SUPPLY_CHAIN_PANEL__", panel_path.read_text(encoding="utf-8"))
    cycle_panel = Path(__file__).resolve().parents[1] / "docs/economic_cycle_panel.html"
    template = template.replace("__ECONOMIC_CYCLE_PANEL__", cycle_panel.read_text(encoding="utf-8"))
    macro_script = Path(__file__).resolve().parents[1] / "docs/korea_macro.js"
    template = template.replace("/* KOREA_MACRO_SCRIPT */", macro_script.read_text(encoding="utf-8"))
    pixel_lab_panel = Path(__file__).resolve().parents[1] / "docs" / "pixel_lab_panel.html"
    template = template.replace("__PIXEL_LAB_PANEL__", pixel_lab_panel.read_text(encoding="utf-8"))
    pixel_lab_script = Path(__file__).resolve().parents[1] / "docs" / "pixel_lab.js"
    template = template.replace("/* PIXEL_LAB_SCRIPT */", pixel_lab_script.read_text(encoding="utf-8"))
    return _inject_dashboard_json(template, data_json)


def load_korea_macro_data() -> dict:
    path = Path(__file__).resolve().parents[1] / "runs/korea_macro/latest.json"
    try:
        payload = json.loads(path.read_text(encoding="utf-8"))
        if isinstance(payload, dict) and isinstance(payload.get("indicators"), list):
            from committee.core.korea_macro_context import build_context
            payload["analysis"] = build_context(payload)
            return payload
    except (OSError, ValueError):
        pass
    return {"indicators": [], "error": "한국 경제지표 수집 결과가 없습니다."}


def load_supply_chain_dashboard_data() -> dict[str, object]:
    from committee.industry_cycle.supply_chain import load_supply_chain_dashboard_data as load
    from committee.industry_cycle.supply_chain_monitor import load_monitor
    payload = load()
    payload["monitor"] = load_monitor()
    return payload



def load_financial_metrics_summary() -> list[dict[str, object]]:
    """Load all financial metric rows per ticker (all periods) for popup display, with company name."""
    try:
        conn = sqlite3.connect(DB_PATH)
        conn.row_factory = sqlite3.Row
        try:
            rows = conn.execute(
                """
                SELECT fm.*, COALESCE(tm.company_name, '') AS name
                FROM financial_metric fm
                LEFT JOIN ticker_master tm ON tm.ticker = fm.ticker
                ORDER BY fm.ticker, fm.business_year DESC, fm.period_type
                """
            ).fetchall()
            return [dict(row) for row in rows]
        finally:
            conn.close()
    except Exception:
        return []


def load_ticker_master() -> list[dict[str, object]]:
    """Load all tickers from ticker_master for the stock search directory."""
    try:
        conn = sqlite3.connect(DB_PATH)
        conn.row_factory = sqlite3.Row
        try:
            rows = conn.execute(
                "SELECT ticker, company_name, market, dart_corp_code FROM ticker_master ORDER BY ticker"
            ).fetchall()
            return [dict(row) for row in rows]
        finally:
            conn.close()
    except Exception:
        return []


def load_stock_consensus_summary() -> list[dict[str, object]]:
    """Load most recent consensus per ticker from DB for dashboard display."""
    try:
        conn = sqlite3.connect(DB_PATH)
        conn.row_factory = sqlite3.Row
        try:
            rows = conn.execute(
                """
                SELECT s.*
                FROM stock_consensus s
                INNER JOIN (
                    SELECT ticker, MAX(date) AS max_date
                    FROM stock_consensus
                    GROUP BY ticker
                ) latest ON s.ticker = latest.ticker AND s.date = latest.max_date
                ORDER BY s.market, s.ticker
                """
            ).fetchall()
            return [dict(row) for row in rows]
        finally:
            conn.close()
    except Exception:
        return []


def load_stock_news_summary(per_ticker: int = 15) -> dict[str, object]:
    """Load per-ticker news for the AI stock-analysis tab.

    Returns a dict keyed by ticker, each with the watchlist meta and a list of
    recent articles (newest first). The watchlist file drives which tickers and
    in what display order they appear.
    """
    watchlist_path = ROOT_DIR / "config" / "ai_stock_watchlist.json"
    stocks: list[dict[str, object]] = []
    if watchlist_path.exists():
        try:
            payload = json.loads(watchlist_path.read_text(encoding="utf-8"))
            if isinstance(payload, dict):
                stocks = [s for s in payload.get("stocks", []) if isinstance(s, dict) and s.get("ticker")]
        except Exception:
            stocks = []

    result: dict[str, object] = {"stocks": []}
    try:
        conn = sqlite3.connect(DB_PATH)
        conn.row_factory = sqlite3.Row
        try:
            for stock in stocks:
                ticker = str(stock.get("ticker", "")).strip().upper()
                if not ticker:
                    continue
                rows = conn.execute(
                    """
                    SELECT ticker, link, title, published_at, source, company_name, market, summary
                    FROM stock_news
                    WHERE ticker = :ticker
                    ORDER BY COALESCE(published_at, collected_at) DESC
                    LIMIT :limit
                    """,
                    {"ticker": ticker, "limit": int(per_ticker)},
                ).fetchall()
                result["stocks"].append(
                    {
                        "ticker": ticker,
                        "name": stock.get("name", ""),
                        "market": stock.get("market", ""),
                        "sector": stock.get("sector", ""),
                        "articles": [dict(r) for r in rows],
                    }
                )
        finally:
            conn.close()
    except Exception:
        pass
    return result


def load_industry_cycle_dashboard_data() -> dict[str, object]:
    """Phase 4 industry-cycle dashboard tab payload (design doc section 11.1
    items 1-6, 8-9; item 7 is included as an empty-until-real-time-elapses
    per-industry history since MVP has only just started collecting weekly
    signals).

    Read-only; every sub-lookup is wrapped so a Phase 4 table being absent or
    empty (e.g. before the first weekly run) renders a clean empty state
    instead of raising (design doc integration test: "대시보드 데이터가
    없어도 빈 상태를 정상 렌더링").
    """
    try:
        from committee.industry_cycle import (
            candidate_repository,
            cycle_model_config,
            cycle_repository,
            cycle_v2_model_config,
            cycle_v2_repository,
            factor_repository,
            insight_repository,
            repository as industry_repository,
            stock_model_config,
            virtual_portfolio,
        )
    except Exception as exc:
        print(f"industry_cycle_dashboard_import_failed: {exc}")
        return {"model_version": None, "as_of": None, "industries": [], "virtual_portfolio": None}

    try:
        cfg = cycle_model_config.load_cycle_model_config()
        model_version = cfg["model_version"]
        v2_model_version = cycle_v2_model_config.load_cycle_v2_model_config()["model_version"]
    except Exception as exc:
        print(f"industry_cycle_dashboard_config_failed: {exc}")
        return {"model_version": None, "as_of": None, "industries": [], "virtual_portfolio": None}

    try:
        candidate_model_version = stock_model_config.load_stock_model_config()["model_version"]
    except Exception:
        candidate_model_version = None

    # Price-only factors can be reconstructed point-in-time from the daily
    # price archive, unlike fundamentals/news that were not historically
    # snapshotted.  Load them once and expose the honest back-history as
    # separate components instead of pretending they are old cycle scores.
    try:
        price_factor_rows = [
            row
            for row in factor_repository.list_factor_weekly(db_path=DB_PATH)
            if row.get("model_version") == "price_only_v1"
        ]
    except Exception:
        price_factor_rows = []
    price_rows_by_industry: dict[str, list[dict[str, object]]] = {}
    for row in price_factor_rows:
        price_rows_by_industry.setdefault(str(row.get("industry_id") or ""), []).append(row)

    try:
        industries = industry_repository.list_industries(active_only=True, db_path=DB_PATH)
    except Exception as exc:
        print(f"industry_cycle_dashboard_industries_failed: {exc}")
        industries = []

    result_industries: list[dict[str, object]] = []
    for industry in industries:
        industry_id = industry.get("industry_id")
        try:
            signals = cycle_repository.list_cycle_signals(
                industry_id=industry_id, model_version=model_version, db_path=DB_PATH
            )
        except Exception:
            signals = []
        latest = signals[-1] if signals else None
        try:
            v2_signals = cycle_v2_repository.list_cycle_v2_signals(
                industry_id=industry_id, model_version=v2_model_version, db_path=DB_PATH
            )
        except Exception:
            v2_signals = []
        latest_v2 = v2_signals[-1] if v2_signals else None
        # Keep up to five years of weekly observations for the detail chart.
        # A newly-started installation will naturally return only the weeks
        # collected so far; the UI labels the actual available period.
        history = signals[-260:]
        grouped_price_history: dict[str, list[dict[str, object]]] = {}
        for row in price_rows_by_industry.get(str(industry_id), []):
            grouped_price_history.setdefault(str(row.get("as_of") or ""), []).append(row)
        price_history: list[dict[str, object]] = []
        price_component_keys = (
            "relative_strength_score", "trend_score", "overheat_score", "price_risk_score"
        )
        for price_as_of in sorted(grouped_price_history):
            rows_for_week = grouped_price_history[price_as_of]
            point: dict[str, object] = {
                "as_of": price_as_of,
                "source_asset_count": len({row.get("asset_id") for row in rows_for_week}),
            }
            for key in price_component_keys:
                values = [
                    float(row[key]) for row in rows_for_week
                    if isinstance(row.get(key), (int, float))
                ]
                point[key] = round(sum(values) / len(values), 2) if values else None
            price_history.append(point)
        price_history = price_history[-260:]

        all_reasons: list[dict[str, object]] = []
        if latest:
            try:
                all_reasons = cycle_repository.list_signal_reasons(
                    industry_id, latest["as_of"], model_version, db_path=DB_PATH
                )
            except Exception:
                all_reasons = []

        candidates: dict[str, list[dict[str, object]]] = {"etf": [], "stock": []}
        if candidate_model_version and latest:
            try:
                rows = candidate_repository.list_industry_candidates(
                    industry_id, latest["as_of"], candidate_model_version, include_excluded=False, db_path=DB_PATH
                )
                candidates["etf"] = [r for r in rows if r.get("asset_type") == "ETF"][:2]
                candidates["stock"] = [r for r in rows if r.get("asset_type") == "STOCK"][:3]
            except Exception:
                candidates = {"etf": [], "stock": []}

        ai_opinion = None
        try:
            if latest:
                ai_opinion = insight_repository.get_industry_ai_opinion(
                    industry_id, latest["as_of"], model_version, db_path=DB_PATH
                )
        except Exception:
            ai_opinion = None
        try:
            recent_news = insight_repository.list_industry_news(
                industry_id, limit=8, db_path=DB_PATH
            )
        except Exception:
            recent_news = []
        try:
            asset_mappings = industry_repository.list_industry_assets(industry_id, db_path=DB_PATH)
        except Exception:
            asset_mappings = []
        try:
            indicator_mappings = industry_repository.list_industry_indicators(industry_id, db_path=DB_PATH)
        except Exception:
            indicator_mappings = []
        if latest:
            readiness = "ACTIVE"
        elif indicator_mappings:
            readiness = "FUNDAMENTALS_ONLY"
        elif asset_mappings:
            readiness = "PRICE_SETUP"
        else:
            readiness = "NEEDS_DATA"

        result_industries.append(
            {
                "industry_id": industry_id,
                "name_kr": industry.get("name_kr"),
                "name_en": industry.get("name_en"),
                "country_scope": industry.get("country_scope", []),
                "latest_signal": latest,
                "latest_v2": latest_v2,
                "v2_history": v2_signals[-260:],
                "history": history,
                "price_history": price_history,
                "top_reasons": all_reasons[:5],
                "all_reasons": all_reasons,
                "candidates": candidates,
                "ai_opinion": ai_opinion,
                "recent_news": recent_news,
                "coverage": {
                    "readiness": readiness,
                    "asset_count": len(asset_mappings),
                    "indicator_count": len(indicator_mappings),
                    "has_cycle_signal": bool(latest),
                    "price_history_weeks": len(price_history),
                    "price_history_from": price_history[0]["as_of"] if price_history else None,
                    "price_history_to": price_history[-1]["as_of"] if price_history else None,
                    "missing": [
                        label
                        for present, label in (
                            (bool(asset_mappings), "대표 자산"),
                            (bool(indicator_mappings), "업황 지표"),
                            (bool(latest), "사이클 신호"),
                        )
                        if not present
                    ],
                },
            }
        )

    as_of_values = [item["latest_signal"]["as_of"] for item in result_industries if item.get("latest_signal")]
    latest_as_of = max(as_of_values) if as_of_values else None
    v2_as_of_values = [item["latest_v2"]["as_of"] for item in result_industries if item.get("latest_v2")]
    latest_v2_as_of = max(v2_as_of_values) if v2_as_of_values else None

    try:
        vp_summary = virtual_portfolio.summarize_portfolio_performance(
            model_version, today=date.today().isoformat(), db_path=DB_PATH
        )
    except Exception as exc:
        print(f"industry_cycle_dashboard_virtual_portfolio_failed: {exc}")
        vp_summary = None

    return {
        "model_version": model_version,
        "v2_model_version": v2_model_version,
        "as_of": latest_as_of,
        "v2_as_of": latest_v2_as_of,
        "industries": result_industries,
        "virtual_portfolio": vp_summary,
    }


def load_research_radar_dashboard_data() -> dict[str, object]:
    """Load the latest deterministic research-radar report per theme.

    Reports are append-only date artifacts under
    ``runs/<as-of>/research_radar/<theme-id>.json``. Invalid, partial, or
    unrelated JSON files are ignored so dashboard generation remains
    best-effort even if one artifact is interrupted or hand-edited.
    """
    latest_by_theme: dict[str, tuple[tuple[str, str], dict[str, object]]] = {}
    for path in sorted(RUNS_DIR.glob("*/research_radar/*.json")):
        if not path.is_file():
            continue
        try:
            payload = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            continue
        if not isinstance(payload, dict) or payload.get("schema_version") != "research-radar-report-v1":
            continue
        theme = payload.get("theme")
        if not isinstance(theme, dict):
            continue
        theme_id = str(theme.get("theme_id") or "").strip()
        as_of = str(payload.get("as_of") or "").strip()
        if not theme_id or not as_of:
            continue
        try:
            date.fromisoformat(as_of)
        except ValueError:
            continue
        sort_key = (as_of, str(path))
        previous = latest_by_theme.get(theme_id)
        if previous is None or sort_key > previous[0]:
            latest_by_theme[theme_id] = (sort_key, payload)

    themes = [entry[1] for entry in latest_by_theme.values()]
    def score_for_sort(row: dict[str, object]) -> float:
        value = row.get("chain_score")
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            return 0.0
        return float(value)

    themes.sort(
        key=lambda row: (
            -score_for_sort(row),
            str((row.get("theme") or {}).get("name") or ""),
        )
    )
    as_of_values = [str(row.get("as_of")) for row in themes if row.get("as_of")]
    return {
        "as_of": max(as_of_values) if as_of_values else None,
        "theme_count": len(themes),
        "themes": themes,
    }


def load_future_economy_dashboard_data() -> dict[str, object]:
    """Load the latest future-economy state with research-radar compatibility.

    The weekly report is append-only. When the new weekly state does not yet
    exist, verified research-radar reports remain visible as paper signals and
    the last greed-pot output is exposed only as legacy material.
    """

    valid_reports: list[tuple[str, Path, dict[str, object]]] = []
    for path in RUNS_DIR.glob("*/future_economy/weekly_report.json"):
        try:
            payload = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            continue
        if not isinstance(payload, dict) or payload.get("schema_version") != "future-economy-weekly-report-v1":
            continue
        as_of = str(payload.get("as_of") or "").strip()
        try:
            date.fromisoformat(as_of)
        except ValueError:
            continue
        valid_reports.append((as_of, path, payload))

    radar = load_research_radar_dashboard_data()
    legacy = load_latest_greed_pot()
    if not valid_reports:
        return {
            "as_of": radar.get("as_of"),
            "stale": False,
            "age_days": None,
            "source_mode": "research_radar_fallback" if radar.get("theme_count") else "empty",
            "summary": {
                "new": 0,
                "strengthened": 0,
                "maintained": 0,
                "weakened": 0,
                "archived": 0,
                "active": 0,
                "committee_review": 0,
            },
            "research_tasks": [],
            "committee_agenda": {"as_of": None, "item_count": 0, "items": []},
            "paper_signals": radar,
            "legacy_material": legacy,
        }

    as_of, report_path, report = max(valid_reports, key=lambda row: (row[0], str(row[1])))
    try:
        age_days = (date.today() - date.fromisoformat(as_of)).days
    except ValueError:
        age_days = None
    agenda_path = report_path.with_name("committee_agenda.json")
    try:
        agenda = json.loads(agenda_path.read_text(encoding="utf-8"))
        if not isinstance(agenda, dict) or agenda.get("schema_version") != "future-economy-committee-agenda-v1":
            agenda = {"as_of": as_of, "item_count": 0, "items": []}
    except (OSError, json.JSONDecodeError):
        agenda = {"as_of": as_of, "item_count": 0, "items": []}
    tasks = report.get("research_tasks") if isinstance(report.get("research_tasks"), list) else []
    return {
        "as_of": as_of,
        "stale": age_days is not None and age_days > 14,
        "age_days": age_days,
        "source_mode": "future_economy_weekly",
        "summary": report.get("summary") if isinstance(report.get("summary"), dict) else {},
        "research_tasks": tasks,
        "committee_agenda": agenda,
        "paper_signals": radar,
        "legacy_material": legacy,
        "methodology": report.get("methodology") if isinstance(report.get("methodology"), dict) else {},
    }


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    init_db(DB_PATH)
    conn = sqlite3.connect(DB_PATH)
    try:
        dashboard_data = {
            "korea_macro": load_korea_macro_data(),
            "market_daily": fetch_rows(
                conn,
                "SELECT date, kospi, kosdaq, sp500, nasdaq, dow, kospi_pct, kosdaq_pct, sp500_pct, nasdaq_pct, dow_pct, usdkrw, usdkrw_pct FROM market_daily ORDER BY date",
            ),
            "market_flow_daily": fetch_rows(
                conn,
                # strftime('%w',...): 0=일요일, 6=토요일 → KOSPI 거래일(월~금)만 포함
                "SELECT date, foreign_net, institution_net, retail_net, foreign_20d, foreign_60d, "
                "kospi_foreign_net, kospi_institution_net, kospi_retail_net "
                "FROM market_flow_daily "
                "WHERE strftime('%w', date) NOT IN ('0', '6') "
                "ORDER BY date",
            ),
            "daily_macro": fetch_rows(
                conn,
                "SELECT date, us10y, us2y, spread_2_10, vix, dxy, usdkrw, fed_funds_rate, real_rate, "
                "us_3m_yield, us_2y_yield, us_10y_yield, spread_10y_2y, spread_10y_3m, "
                "vix3m, vix_term_spread, oil_wti, hy_oas, ig_oas, fed_balance_sheet, "
                "russell2000, oil_brent, tga_balance, boj_rate, "
                "data_date, published_at, observed_at, revised_at "
                "FROM daily_macro ORDER BY date",
            ),
            "monthly_macro": fetch_rows(
                conn,
                "SELECT date, unemployment_rate, cpi_yoy, core_cpi_yoy, pce_yoy, pmi, "
                "retail_sales_mom, nfp_change, wage_level, wage_yoy, export_yoy, "
                "data_date, published_at, observed_at, revised_at FROM monthly_macro ORDER BY date",
            ),
            "quarterly_macro": fetch_rows(
                conn,
                "SELECT date, real_gdp, gdp_qoq_annualized, data_date, published_at, observed_at, revised_at "
                "FROM quarterly_macro ORDER BY date",
            ),
            "committee_history": load_committee_history(),
            "latest_stances": load_latest_stances(),
            "latest_debate_minutes": load_latest_debate_minutes(),
            "recent_meeting_timeline": load_recent_meeting_timeline(),
            "meeting_handoff": load_handoff_context(),
            "latest_committee": load_latest_committee(),
            "latest_news_digest": load_latest_news_digest(),
            "news_history": load_news_history(),
            "latest_korean_market_flow": load_latest_korean_market_flow_breakdown(),
            "greed_pot": load_latest_greed_pot(),
            "korean_market_flow_compare": load_korean_market_flow_compare(),
            "latest_policy_rates": load_latest_policy_rates(),
            "stock_consensus": load_stock_consensus_summary(),
            "financial_metrics": load_financial_metrics_summary(),
            "ticker_master": load_ticker_master(),
            "stock_news": load_stock_news_summary(),
            "fear_greed": _fetch_fear_greed(),
            "industry_cycle": load_industry_cycle_dashboard_data(),
            "supply_chain": load_supply_chain_dashboard_data(),
            "research_radar": load_research_radar_dashboard_data(),
            "future_economy": load_future_economy_dashboard_data(),
        }
    finally:
        conn.close()

    OUTPUT_PATH.write_text(build_dashboard_html(dashboard_data), encoding="utf-8")
    print(f"Dashboard generated: {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
