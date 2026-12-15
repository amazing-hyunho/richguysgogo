#!/usr/bin/env python3
"""Render the Pages dashboard with the latest template and existing payload."""

from __future__ import annotations

import json
import sys
from pathlib import Path


ROOT_DIR = Path(__file__).resolve().parents[1]
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from scripts import build_dashboard  # noqa: E402


def load_embedded_dashboard_data(path: Path) -> dict[str, object]:
    html = path.read_text(encoding="utf-8")
    marker = "const _dash = "
    start = html.find(marker)
    if start == -1:
        raise ValueError("dashboard_missing_embedded_data")
    payload, _ = json.JSONDecoder().raw_decode(html[start + len(marker) :])
    if not isinstance(payload, dict):
        raise ValueError("dashboard_embedded_data_is_not_an_object")
    return payload


def refresh_meeting_data(data: dict) -> None:
    """A checkout can lag the already-built HTML when only news was published."""
    incoming = build_dashboard.load_latest_committee()
    current = data.get("latest_committee") or {}
    if str(incoming.get("market_date", "")) < str(current.get("market_date", "")):
        return
    # Never discard a valid report for an incomplete same-day artifact.
    if not incoming.get("sugeup_narrative") and current.get("sugeup_narrative"):
        return
    data["latest_committee"] = incoming
    data["latest_stances"] = build_dashboard.load_latest_stances()
    data["latest_debate_minutes"] = build_dashboard.load_latest_debate_minutes()
    data["recent_meeting_timeline"] = build_dashboard.load_recent_meeting_timeline()
    data["meeting_handoff"] = build_dashboard.load_handoff_context()


def refresh_published_daily_rows(data: dict) -> None:
    rows_path = ROOT_DIR / "runs" / "daily_dashboard_rows.json"
    if not rows_path.is_file():
        return

    published = json.loads(rows_path.read_text(encoding="utf-8"))
    for key in ("market_daily", "market_flow_daily", "daily_macro", "committee_history"):
        date_field = "market_date" if key == "committee_history" else "date"
        rows_by_date = {row[date_field]: row for row in published.get(key, [])}
        rows_by_date.update({row[date_field]: row for row in data.get(key, [])})
        data[key] = [rows_by_date[date] for date in sorted(rows_by_date)]


def main() -> None:
    output_path = build_dashboard.OUTPUT_PATH
    data = load_embedded_dashboard_data(output_path)
    refresh_published_daily_rows(data)
    data["korea_macro"] = build_dashboard.load_korea_macro_data()
    # Meetings are file-backed; refresh them on Pages even when the DB is absent.
    refresh_meeting_data(data)
    research_radar = build_dashboard.load_research_radar_dashboard_data()
    embedded_radar = data.get("research_radar") or {}
    if not embedded_radar or (research_radar.get("as_of") or "") > (embedded_radar.get("as_of") or ""):
        data["research_radar"] = research_radar
    future_economy = build_dashboard.load_future_economy_dashboard_data()
    embedded_future_economy = data.get("future_economy") or {}
    if not embedded_future_economy or (future_economy.get("as_of") or "") > (embedded_future_economy.get("as_of") or ""):
        data["future_economy"] = future_economy
    supply_chain = build_dashboard.load_supply_chain_dashboard_data()
    embedded_supply = data.get("supply_chain") or {}
    monitor = supply_chain.get("monitor") or {}
    embedded_monitor = embedded_supply.get("monitor") or {}
    if embedded_supply and (supply_chain.get("view_as_of") or "") <= (embedded_supply.get("view_as_of") or ""):
        supply_chain = dict(embedded_supply)
    supply_chain["monitor"] = max(
        (monitor, embedded_monitor), key=lambda value: value.get("generated_at") or ""
    )
    data["supply_chain"] = supply_chain
    output_path.write_text(build_dashboard.build_dashboard_html(data), encoding="utf-8")
    print(f"Pages dashboard rendered: {output_path}")


if __name__ == "__main__":
    main()
