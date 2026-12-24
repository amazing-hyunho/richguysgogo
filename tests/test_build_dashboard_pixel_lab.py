from __future__ import annotations

import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.append(str(ROOT))

_BUILD_SPEC = importlib.util.spec_from_file_location("build_dashboard", ROOT / "scripts" / "build_dashboard.py")
build_dashboard = importlib.util.module_from_spec(_BUILD_SPEC)
_BUILD_SPEC.loader.exec_module(build_dashboard)  # type: ignore[union-attr]

_PAGES_SPEC = importlib.util.spec_from_file_location(
    "render_dashboard_for_pages", ROOT / "scripts" / "render_dashboard_for_pages.py"
)
render_pages = importlib.util.module_from_spec(_PAGES_SPEC)
_PAGES_SPEC.loader.exec_module(render_pages)  # type: ignore[union-attr]

PIXEL_LAB_JS = ROOT / "docs" / "pixel_lab.js"
PIXEL_LAB_HTML = ROOT / "docs" / "pixel_lab_panel.html"


def run_node_json(js_snippet: str) -> object:
    proc = subprocess.run(
        ["node"],
        input=js_snippet,
        cwd=str(ROOT),
        capture_output=True,
        text=True,
        encoding="utf-8",
        check=False,
    )
    if proc.returncode != 0:
        raise AssertionError(f"Node script failed (rc={proc.returncode}):\nSTDOUT:\n{proc.stdout}\nSTDERR:\n{proc.stderr}")
    return json.loads(proc.stdout.strip())


class PixelLabBuildAndRoutingTests(unittest.TestCase):
    def test_build_dashboard_injects_pixel_lab_and_preserves_dash_anchor(self) -> None:
        sample_payload = {
            "market_daily": [
                {"date": "2026-12-24", "kospi": 2612.4, "kospi_pct": 0.84, "kosdaq": 768.1, "kosdaq_pct": -0.31}
            ],
            "latest_committee": {
                "market_date": "2026-12-24",
                "consensus": "Neutral 중립 유지",
                "key_points": ["포인트 1"],
                "ops_guidance": [{"level": "기본", "text": "분할 대응"}],
                "sugeup_narrative": "## 의장 요약\n- 테스트",
                "analysis_status": "complete",
            },
            "latest_stances": {"market_date": "2026-12-24", "stances": []},
            "latest_debate_minutes": {"market_date": "2026-12-24", "minutes": []},
            "korea_macro": {},
        }
        html = build_dashboard.build_dashboard_html(sample_payload)

        self.assertNotIn("__PIXEL_LAB_PANEL__", html)
        self.assertNotIn("/* PIXEL_LAB_SCRIPT */", html)

        for marker in (
            'id="pixel-lab-root"',
            'id="pixel-hud"',
            'id="pixel-return-bar"',
            'id="pixel-lab-canvas"',
            'id="pixel-roster"',
            'id="pixel-modal"',
            'id="dashboard-app-shell"',
            "<title>방구석 경제연구소</title>",
            "<h1>방구석 경제연구소</h1>",
        ):
            self.assertIn(marker, html)

        with tempfile.TemporaryDirectory() as tmpdir:
            out_path = Path(tmpdir) / "dashboard.html"
            out_path.write_text(html, encoding="utf-8")
            extracted = render_pages.load_embedded_dashboard_data(out_path)
            self.assertEqual(extracted["latest_committee"]["market_date"], "2026-12-24")

    def test_hash_routing_logic_via_node(self) -> None:
        js = f"""
        const core = require({json.dumps(str(PIXEL_LAB_JS))});
        const cases = ["", "#lab", "#dashboard", "#market", "#strategy-v2", "#greed-pot", "#research-radar", "#unknown-foo"];
        const out = {{}};
        for (const c of cases) {{
            out[c] = core.resolveInitialView(c);
        }}
        console.log(JSON.stringify(out));
        """
        result = run_node_json(js)
        self.assertEqual(
            result,
            {
                "": "lab",
                "#lab": "lab",
                "#dashboard": "dashboard",
                "#market": "dashboard",
                "#strategy-v2": "dashboard",
                "#greed-pot": "dashboard",
                "#research-radar": "dashboard",
                "#unknown-foo": "lab",
            },
        )

    def test_korea_ticker_handles_normal_partial_and_empty_rows(self) -> None:
        js = f"""
        const core = require({json.dumps(str(PIXEL_LAB_JS))});
        const normal = core.extractKoreaStockTicker({{
            market_daily: [
                {{ date: "2026-12-23", kospi: 2590.1, kospi_pct: -0.4, kosdaq: 770.5, kosdaq_pct: 0.2 }},
                {{ date: "2026-12-24", kospi: 2612.4, kospi_pct: 0.84, kosdaq: 768.1, kosdaq_pct: -0.31 }},
            ]
        }});
        const partial = core.extractKoreaStockTicker({{
            market_daily: [
                {{ date: "2026-12-22", kospi: null, kospi_pct: 1.4, kosdaq: null, kosdaq_pct: -0.8 }},
                {{ date: "2026-12-23", kospi: null, kospi_pct: null, kosdaq: null, kosdaq_pct: null }},
            ]
        }});
        const empty = core.extractKoreaStockTicker({{ market_daily: [] }});
        console.log(JSON.stringify({{ normal, partial, empty }}));
        """
        result = run_node_json(js)
        self.assertEqual(result["normal"]["date"], "2026-12-24")
        self.assertAlmostEqual(result["normal"]["kospi"]["level"], 2612.4)
        self.assertAlmostEqual(result["normal"]["kospi"]["pct"], 0.84)
        self.assertAlmostEqual(result["normal"]["kosdaq"]["level"], 768.1)
        self.assertAlmostEqual(result["normal"]["kosdaq"]["pct"], -0.31)

        self.assertEqual(result["partial"]["date"], "2026-12-22")
        self.assertIsNone(result["partial"]["kospi"]["level"])
        self.assertAlmostEqual(result["partial"]["kospi"]["pct"], 1.4)
        self.assertIsNone(result["partial"]["kosdaq"]["level"])
        self.assertAlmostEqual(result["partial"]["kosdaq"]["pct"], -0.8)

        self.assertEqual(result["empty"]["date"], "-")
        self.assertIsNone(result["empty"]["kospi"]["level"])
        self.assertIsNone(result["empty"]["kospi"]["pct"])

    def test_chair_report_and_agent_profile_fallbacks_and_escaping(self) -> None:
        js = f"""
        const core = require({json.dumps(str(PIXEL_LAB_JS))});
        const sample = {{
            latest_committee: {{
                market_date: "2026-12-24",
                consensus: "RISK_OFF 방어적 대응 권고",
                key_points: ["변동성 확대", "외국인 순매도"],
                ops_guidance: [{{ level: "주의", text: "현금 비중 확대" }}],
                sugeup_narrative: "## 핵심\\n- 수급 방어",
                analysis_status: "fallback",
                analysis_note: "타임아웃 대체"
            }},
            latest_stances: {{
                market_date: "2026-12-24",
                stances: [
                    {{
                        agent_name: "macro",
                        agent_owner: "매크로 담당자",
                        confidence: "HIGH",
                        korean_comment: "미 국채 금리 반등으로 성장주 부담이 커졌습니다. 달러 강세 점검 필요.",
                        core_claims: ["US10Y 상승", "달러 강세"]
                    }}
                ]
            }},
            latest_debate_minutes: {{
                market_date: "2026-12-24",
                minutes: [
                    {{ speaker: "macro", speaker_label: "매크로 담당자", summary: "금리 상단 확인 전까지 신중 접근." }}
                ]
            }}
        }};
        const chair = core.extractChairReport(sample);
        const macro = core.extractAgentProfile(sample, "macro");
        const missingRisk = core.extractAgentProfile(sample, "risk");
        const escaped = core.pxEscapeHtml('<script>alert("x")</script>');
        console.log(JSON.stringify({{
            agentCount: core.AGENT_DEFS.length,
            chair,
            macro,
            missingRisk,
            escaped
        }}));
        """
        result = run_node_json(js)
        self.assertEqual(result["agentCount"], 8)
        self.assertEqual(result["chair"]["mode"]["cls"], "risk-off")
        self.assertEqual(result["chair"]["statusCls"], "danger")
        self.assertEqual(result["macro"]["ownerLabel"], "매크로 담당자")
        self.assertTrue(result["macro"]["hasData"])
        self.assertEqual(result["macro"]["debateSummary"], "금리 상단 확인 전까지 신중 접근.")
        self.assertLessEqual(len(result["macro"]["shortBubble"]), 28)
        self.assertFalse(result["missingRisk"]["hasData"])
        self.assertIn("의견", result["missingRisk"]["comment"])
        self.assertNotIn("<script>", result["escaped"])
        self.assertIn("&lt;script&gt;", result["escaped"])

    def test_canvas_coordinate_mapping_desktop_and_mobile(self) -> None:
        js = f"""
        const core = require({json.dumps(str(PIXEL_LAB_JS))});
        const desk = core.clientToLogical(580, 348, {{ left: 100, top: 60, width: 960, height: 576 }});
        const mobile = core.clientToLogical(180, 188, {{ left: 0, top: 80, width: 360, height: 216 }});
        console.log(JSON.stringify({{ desk, mobile, w: core.CANVAS_LOGICAL_W, h: core.CANVAS_LOGICAL_H }}));
        """
        result = run_node_json(js)
        self.assertEqual(result["w"], 480)
        self.assertEqual(result["h"], 288)
        self.assertAlmostEqual(result["desk"]["x"], 240.0, places=2)
        self.assertAlmostEqual(result["desk"]["y"], 144.0, places=2)
        self.assertAlmostEqual(result["mobile"]["x"], 240.0, places=2)
        self.assertAlmostEqual(result["mobile"]["y"], 144.0, places=2)

    def test_npc_actor_creation_hit_testing_and_movement(self) -> None:
        js = f"""
        const core = require({json.dumps(str(PIXEL_LAB_JS))});
        const actors = core.createNpcActors({{}});
        const ids = actors.map(a => a.id);
        const inBounds = actors.every(a => a.x >= 16 && a.x <= 464 && a.y >= 32 && a.y <= 272);
        const target = actors[1];
        const hitSelf = core.hitTestNpc(actors, target.x, target.y - 6);
        const hitMiss = core.hitTestNpc(actors, 4, 4);

        const reducedActors = core.createNpcActors({{}});
        const startPos = reducedActors.map(a => [a.x, a.y]);
        core.stepNpcActors(reducedActors, 5.0, true);
        const reducedMoved = reducedActors.some((a, i) => a.x !== startPos[i][0] || a.y !== startPos[i][1]);

        const movingActors = core.createNpcActors({{}});
        movingActors[0].state = 'walking';
        movingActors[0].targetX = movingActors[0].x + 30;
        movingActors[0].targetY = movingActors[0].y;
        const xBefore = movingActors[0].x;
        core.stepNpcActors(movingActors, 0.5, false);
        const xAfter = movingActors[0].x;

        console.log(JSON.stringify({{
            ids,
            inBounds,
            hitSelfId: hitSelf ? hitSelf.id : null,
            targetId: target.id,
            hitMiss,
            reducedMoved,
            walkedForward: xAfter > xBefore
        }}));
        """
        result = run_node_json(js)
        self.assertEqual(
            result["ids"],
            ["risk", "macro", "flow", "earnings", "liquidity", "sector", "breadth", "chair"],
        )
        self.assertTrue(result["inBounds"])
        self.assertEqual(result["hitSelfId"], result["targetId"])
        self.assertIsNone(result["hitMiss"])
        self.assertFalse(result["reducedMoved"])
        self.assertTrue(result["walkedForward"])

    def test_agent_modal_html_escapes_xss_and_renders_claims_and_debate(self) -> None:
        js = f"""
        const core = require({json.dumps(str(PIXEL_LAB_JS))});
        const html = core.buildAgentModalHtml({{
            id: "macro",
            ownerLabel: "매크로 담당자",
            marketDate: "2026-12-24",
            confidence: "HIGH",
            comment: '금리 점검 <img src=x onerror=alert(1)> 필요',
            claims: ['<script>evil()</script> 달러 강세', '미국채 금리 상승'],
            debateSummary: '회의에서 <b>보수적</b> 접근 제안',
            hasData: true
        }});
        console.log(JSON.stringify({{ html }}));
        """
        result = run_node_json(js)
        html = result["html"]
        self.assertIn("&lt;img src=x onerror=alert(1)&gt;", html)
        self.assertIn("&lt;script&gt;evil()&lt;/script&gt;", html)
        self.assertIn("미국채 금리 상승", html)
        self.assertIn("최근 위원회 발언", html)
        self.assertNotIn("<img ", html)
        self.assertNotIn("<script>", html)

    def test_chair_modal_html_handles_markdown_and_missing_narrative(self) -> None:
        js = f"""
        const core = require({json.dumps(str(PIXEL_LAB_JS))});
        const withMd = core.buildChairModalHtml({{
            marketDate: "2026-12-24",
            status: "complete",
            statusLabel: "AI 분석 완료",
            statusCls: "ok",
            mode: {{ label: "Risk-on", cls: "risk-on" }},
            consensus: "RISK_ON 비중 확대",
            keyPoints: ["외국인 순매수", "반도체 강세"],
            opsGuidance: [{{ level: "전략", text: "주도주 분할 매수" }}],
            narrative: "## 핵심 결론\\n- 비중 유지"
        }}, md => '<div class="rendered-md">' + md.replace(/</g, '&lt;') + '</div>');

        const missing = core.buildChairModalHtml({{
            marketDate: "2026-12-24",
            status: "fallback",
            statusLabel: "AI 분석 실패 · 대체 결과",
            statusCls: "danger",
            mode: {{ label: "Neutral", cls: "neutral" }},
            consensus: "중립 대기",
            keyPoints: [],
            opsGuidance: [],
            narrative: ""
        }});
        console.log(JSON.stringify({{ withMd, missing }}));
        """
        result = run_node_json(js)
        self.assertIn("RISK_ON 비중 확대", result["withMd"])
        self.assertIn("외국인 순매수", result["withMd"])
        self.assertIn("주도주 분할 매수", result["withMd"])
        self.assertIn("rendered-md", result["withMd"])
        self.assertIn("표시할 의장 심층 분석이 없습니다", result["missing"])

    def test_built_dashboard_inline_scripts_have_valid_js_syntax(self) -> None:
        html = build_dashboard.build_dashboard_html({"korea_macro": {}})
        import re

        scripts = re.findall(r"<script[^>]*>(.*?)</script>", html, flags=re.S)
        self.assertGreaterEqual(len(scripts), 2)
        pixel_script = scripts[-1]
        self.assertIn("initPixelLab", pixel_script)
        js = f"""
        const vm = require('vm');
        new vm.Script({json.dumps(pixel_script)});
        console.log(JSON.stringify({{ valid: true }}));
        """
        result = run_node_json(js)
        self.assertTrue(result["valid"])

    def test_korea_ticker_skips_trailing_weekend_duplicate_rows(self) -> None:
        js = f"""
        const core = require({json.dumps(str(PIXEL_LAB_JS))});
        const out = core.extractKoreaStockTicker({{
            market_daily: [
                {{ date: "2026-12-18", kospi: 2600.5, kospi_pct: 0.72, kosdaq: 765.2, kosdaq_pct: -0.15 }},
                {{ date: "2026-12-19", kospi: 2600.5, kospi_pct: 0.72, kosdaq: 765.2, kosdaq_pct: -0.15 }},
                {{ date: "2026-12-20", kospi: 2600.5, kospi_pct: 0.72, kosdaq: 765.2, kosdaq_pct: -0.15 }},
            ]
        }});
        console.log(JSON.stringify(out));
        """
        result = run_node_json(js)
        self.assertEqual(result["date"], "2026-12-18")

    def test_motion_toggle_unpauses_on_first_click_when_system_reduced_motion(self) -> None:
        js = f"""
        const core = require({json.dumps(str(PIXEL_LAB_JS))});
        const firstClick = core.nextMotionToggleState(true, false);
        const secondClick = core.nextMotionToggleState(firstClick.systemReduced, firstClick.manualPaused);
        console.log(JSON.stringify({{ firstClick, secondClick }}));
        """
        result = run_node_json(js)
        self.assertFalse(result["firstClick"]["systemReduced"])
        self.assertFalse(result["firstClick"]["manualPaused"])
        self.assertTrue(result["secondClick"]["manualPaused"])

    def test_early_fouc_guard_script_precedes_dashboard_app_shell(self) -> None:
        html = build_dashboard.build_dashboard_html({"korea_macro": {}})
        guard_pos = html.find('id="pixel-lab-early-mode"')
        shell_pos = html.find('id="dashboard-app-shell"')
        self.assertGreater(guard_pos, -1)
        self.assertLess(guard_pos, shell_pos)
        self.assertIn("px-mode-dashboard", html[guard_pos:shell_pos])
        self.assertIn("px-mode-lab", html[guard_pos:shell_pos])

    def test_canvas_uses_2x_backing_buffer_for_crisp_korean_labels(self) -> None:
        html = build_dashboard.build_dashboard_html({"korea_macro": {}})
        self.assertIn('id="pixel-lab-canvas" width="960" height="576"', html)
        js = f"""
        const core = require({json.dumps(str(PIXEL_LAB_JS))});
        console.log(JSON.stringify({{
            w: core.CANVAS_LOGICAL_W,
            h: core.CANVAS_LOGICAL_H,
            scale: core.CANVAS_RENDER_SCALE
        }}));
        """
        result = run_node_json(js)
        self.assertEqual(result["w"], 480)
        self.assertEqual(result["h"], 288)
        self.assertEqual(result["scale"], 2)


if __name__ == "__main__":
    unittest.main()
