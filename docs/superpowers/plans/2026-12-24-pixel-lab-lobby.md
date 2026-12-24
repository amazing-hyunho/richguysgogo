# 방구석 경제연구소 도트 NPC 로비 Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build a self-contained pixel-art "방구석 경제연구소" lobby view with a fixed top HUD (KOSPI/KOSDAQ daily changes, Chair AI Report modal, Dashboard shortcut) and 8 animated working/walking NPCs whose click popups show live committee stances, while preserving the existing 10-tab dashboard 100% untouched inside the single `docs/dashboard.html` artifact.

**Architecture:** Extract the Pixel Lab HTML/CSS into `docs/pixel_lab_panel.html` and its vanilla JS logic + Canvas 2D renderer into `docs/pixel_lab.js`, injected into `docs/dashboard_template.html` by `scripts/build_dashboard.py` alongside the existing `__SUPPLY_CHAIN_PANEL__` / `/* KOREA_MACRO_SCRIPT */` hooks. The existing `.container` is wrapped in `#dashboard-app-shell` and toggled cleanly against `#pixel-lab-root` via URL hash (`#lab` default vs `#dashboard` / existing tab hashes), with strict CSS scoping and zero external runtime assets.

**Tech Stack:** Vanilla HTML5 / CSS3 (pixel-art borders, `image-rendering: pixelated`), HTML5 Canvas 2D, Vanilla ES6 JavaScript, Python 3.13 (`scripts/build_dashboard.py`, `unittest`), Node.js (for JS unit verification in tests).

**Spec:** `docs/superpowers/specs/2026-12-24-pixel-lab-lobby-design.md`

## Global Constraints

- Single static HTML artifact (`docs/dashboard.html`) built by `scripts/build_dashboard.py` and re-rendered by `scripts/render_dashboard_for_pages.py` without modifying `.github/workflows/deploy-dashboard.yml`.
- Preserve `<title>방구석 경제연구소</title>`, `<h1>방구석 경제연구소</h1>`, `const _dash = ` JSON embedding anchor, all 10 existing `data-tab` / `id="tab-*"` tabs, `v2-chair-analysis`, `v2-agent-grid`, `v2-minutes`, `renderStrategyV2Tab()`, and all existing `tests/test_build_dashboard_*.py` tests.
- Zero external runtime assets (no external image sprite files, no external audio, no required webfont for legibility).
- All Pixel Lab styles strictly scoped under `#pixel-lab-root`, `#pixel-hud`, `#pixel-return-bar`, `#pixel-modal`, or `.px-*` classes; zero CSS leakage into `#dashboard-app-shell`.
- Escape all untrusted `_dash` text via `escapeHtml()` or `textContent`; render Chair Markdown (`sugeup_narrative`) via existing `markdownToHtml()`.
- Korean body copy inside popups uses readable sans-serif (`>= 14px`, `line-height: 1.65`); pixel aesthetic applies to frames, headers, icons, badges, buttons, and the canvas office.
- Color convention matches existing dashboard: rise = `#34d399` (green) with `+`/`▲`, fall = `#f87171` (red) with `-`/`▼`, flat = `#cbd5e1`.
- Mobile (`360px`) through desktop (`1280px+`), keyboard accessible (`role="dialog"`, `aria-modal="true"`, Tab trap, `ESC` close, opener focus restore), `>= 44×44px` touch targets in roster strip, and `prefers-reduced-motion: reduce` support.
- Python runner on this Windows machine: `& "C:\Users\oh390\AppData\Local\Programs\Python\Python313\python.exe"` (Node.js: `node`).

## Review Focus

1. **Existing & legacy tab hashes on initial load**: Opening `#market`, `#strategy-v2`, `#greed-pot`, or `#research-radar` must land in Dashboard mode with that tab active rather than hijacking into Pixel Lab -> pinned in Task 1.
2. **Partial/null `market_daily` rows**: Rows with `kospi: null` but finite `kospi_pct`, trailing weekend duplicates, or empty `market_daily` arrays must render clean Korean fallbacks without `NaN` or throwing -> pinned in Task 2.
3. **Responsive & Retina DPR canvas pointer hit-testing**: Clicking/tapping an NPC on a scaled `360px` mobile viewport or `2x` DPR screen must map accurately to the `480×288` logical coordinate grid -> pinned in Task 3.
4. **XSS strings & fallback/missing Chair analysis**: HTML tags inside `korean_comment`/`core_claims` must be escaped, and empty `sugeup_narrative` or `analysis_status: "fallback"` must display clear status/fallback copy -> pinned in Task 2 & Task 4.
5. **Hidden-to-visible Dashboard chart resize & Pages re-render round-trip**: Switching from `#lab` to `#dashboard` must trigger a resize event so hidden charts render properly, and `render_dashboard_for_pages.py` must cleanly re-extract `const _dash = ` from the built HTML -> pinned in Task 1 & Task 4.

---

### Task 1: Build Pipeline Hook, Isolated View Shell & Hash Routing

**Files:**
- Create: `docs/pixel_lab_panel.html`
- Create: `docs/pixel_lab.js`
- Modify: `docs/dashboard_template.html:600-605`, `docs/dashboard_template.html:1395-1405`, `docs/dashboard_template.html:5370-5380`
- Modify: `scripts/build_dashboard.py:570-585`
- Create: `tests/test_build_dashboard_pixel_lab.py`

**Interfaces:**
- Consumes: `scripts/build_dashboard.py:build_dashboard_html(data)`, existing `const _dash` / `window` globals in `docs/dashboard_template.html`.
- Produces:
  - Placeholder hooks in `docs/dashboard_template.html`: `__PIXEL_LAB_PANEL__`, `/* PIXEL_LAB_SCRIPT */`, wrapper `<div id="dashboard-app-shell">...</div>`.
  - DOM containers in `docs/pixel_lab_panel.html`: `#pixel-lab-root`, `#pixel-hud`, `#pixel-return-bar`, `#pixel-lab-canvas`, `#pixel-roster`, `#pixel-modal`.
  - JS exports in `docs/pixel_lab.js` (attached to `window.PixelLabCore` and `module.exports` when in Node):
    - `DASHBOARD_TAB_HASHES: string[]` (`market`, `korea-macro`, `economic-cycle`, `strategy-v2`, `stocks`, `future-economy`, `news`, `industry-cycle`, `supply-chain`, `retire`, `greed-pot`, `research-radar`)
    - `isDashboardHash(rawHash: string) -> boolean`
    - `resolveInitialView(rawHash: string) -> "lab" | "dashboard"`
    - `setViewMode(mode: "lab" | "dashboard", options?: { tab?: string, updateHash?: boolean }) -> void`
    - `initPixelLab(dashData: object) -> void`

- [ ] **Step 1: Write failing build-hook & routing tests in `tests/test_build_dashboard_pixel_lab.py`**

Create `tests/test_build_dashboard_pixel_lab.py` with tests covering:
- `test_build_dashboard_injects_pixel_lab_and_preserves_dash_anchor`: calls `build_dashboard.build_dashboard_html({...})` and asserts `__PIXEL_LAB_PANEL__` and `/* PIXEL_LAB_SCRIPT */` are replaced, `#pixel-lab-root`, `#pixel-hud`, `#pixel-return-bar`, `#pixel-lab-canvas`, `#pixel-roster`, `#pixel-modal`, `#dashboard-app-shell` exist in output, `const _dash = ` is still parseable by `render_dashboard_for_pages.load_embedded_dashboard_data`, and existing `<title>방구석 경제연구소</title>` + `<h1>방구석 경제연구소</h1>` remain intact.
- `test_hash_routing_logic_via_node`: runs `node -e` importing `docs/pixel_lab.js` and asserts:
  - `resolveInitialView("") === "lab"`
  - `resolveInitialView("#lab") === "lab"`
  - `resolveInitialView("#dashboard") === "dashboard"`
  - `resolveInitialView("#market") === "dashboard"`
  - `resolveInitialView("#strategy-v2") === "dashboard"`
  - `resolveInitialView("#greed-pot") === "dashboard"`
  - `resolveInitialView("#research-radar") === "dashboard"`
  - `resolveInitialView("#unknown-foo") === "lab"`

- [ ] **Step 2: Run test to verify it fails**

Run: `& "C:\Users\oh390\AppData\Local\Programs\Python\Python313\python.exe" -m unittest tests/test_build_dashboard_pixel_lab.py -v`
Expected: FAIL (missing `docs/pixel_lab_panel.html`, `docs/pixel_lab.js`, or unreplaced placeholders).

- [ ] **Step 3: Create `docs/pixel_lab_panel.html` skeleton with scoped pixel CSS and semantic markup**

Create `docs/pixel_lab_panel.html` containing:
- `<style>` scoped exclusively to `body.px-mode-lab`, `body.px-mode-dashboard`, `#pixel-lab-root`, `#pixel-hud`, `#pixel-return-bar`, `#pixel-modal`, and `.px-*` classes (stepped pixel box-shadow borders, dark retro indigo/slate palette `#0b1020`/`#151d36`/`#27355c`, high-contrast `#f1f5f9` text, `image-rendering: pixelated`, visible `:focus-visible` 2px `#38bdf8` pixel outlines, `@media (prefers-reduced-motion: reduce)` CSS rule, responsive 360px layout).
- `#pixel-lab-root`:
  - `<header id="pixel-hud">` with brand badge (`방구석 경제연구소` + `#px-hud-date`), Korean stock ticker container (`#px-hud-kr`), Chair report button (`#px-btn-chair-report`), and Dashboard shortcut pixel button (`#px-btn-goto-dashboard`).
  - `<main class="px-stage-wrap">` holding `#pixel-lab-canvas` (`width="480" height="288"`), hover tooltip pill (`#px-hover-hint`), motion toggle button (`#px-btn-motion`), and accessible `#pixel-roster` strip (`role="toolbar"`).
- `#pixel-return-bar` (shown only in `px-mode-dashboard`): compact sticky top pixel bar with `#px-btn-return-lab` (`🏠 연구소로 돌아가기`), mini KOSPI/KOSDAQ ticker (`#px-return-kr`), and quick `#px-return-chair` button.
- `#pixel-modal` (`role="dialog" aria-modal="true" hidden`) with backdrop, pixel frame, portrait canvas `#px-modal-portrait`, title `#px-modal-title`, meta badges `#px-modal-badges`, body `#px-modal-body`, footer actions `#px-modal-actions`, and close button `#px-modal-close`.

- [ ] **Step 4: Create `docs/pixel_lab.js` routing & view-mode controller skeleton**

Implement `DASHBOARD_TAB_HASHES`, `isDashboardHash(rawHash)`, `resolveInitialView(rawHash)`, `activateDashboardTab(tabName)`, `setViewMode(mode, options)` (toggling `body.px-mode-lab` vs `body.px-mode-dashboard`, updating `hidden` attributes on `#pixel-lab-root`, `#pixel-return-bar`, `#dashboard-app-shell`, dispatching `window.dispatchEvent(new Event('resize'))` via `requestAnimationFrame` when entering dashboard mode, syncing `location.hash`), and `initPixelLab(dashData)` (attaching hashchange listener and `#px-btn-goto-dashboard` / `#px-btn-return-lab` handlers). Export `PixelLabCore` to both `window` and `module.exports`.

- [ ] **Step 5: Wire `__PIXEL_LAB_PANEL__` and `/* PIXEL_LAB_SCRIPT */` in `docs/dashboard_template.html` and `scripts/build_dashboard.py`**

- In `docs/dashboard_template.html`:
  - Right after `<body>`: insert `__PIXEL_LAB_PANEL__` and open `<div id="dashboard-app-shell">` around the existing `<div class="container">...</div>` (closing `</div><!-- /dashboard-app-shell -->` before `<script>`).
  - Right after `renderKoreaMacro(_dash.korea_macro || {});`: add `/* PIXEL_LAB_SCRIPT */` and `if (typeof initPixelLab === 'function') { initPixelLab(_dash); }`.
- In `scripts/build_dashboard.py` (`build_dashboard_html`):
  - Read `docs/pixel_lab_panel.html` and replace `__PIXEL_LAB_PANEL__`.
  - Read `docs/pixel_lab.js` and replace `/* PIXEL_LAB_SCRIPT */`.

- [ ] **Step 6: Run new and existing dashboard tests to verify Task 1 passes**

Run: `& "C:\Users\oh390\AppData\Local\Programs\Python\Python313\python.exe" -m unittest tests/test_build_dashboard_pixel_lab.py tests/test_build_dashboard_strategy_v2.py tests/test_build_dashboard_industry_cycle.py tests/test_build_dashboard_research_radar.py -v`
Expected: ALL PASS.

- [ ] **Step 7: Commit Task 1**

```bash
git add docs/pixel_lab_panel.html docs/pixel_lab.js docs/dashboard_template.html scripts/build_dashboard.py tests/test_build_dashboard_pixel_lab.py
git commit -m "feat(dashboard): add pixel lab shell, build hooks, and hash view routing"
```

---

### Task 2: Data Adapters & Fixed Top Pixel HUD (한국 증시 등락폭 · 의장보고서 · 대시보드 바로가기)

**Files:**
- Modify: `docs/pixel_lab.js`
- Modify: `docs/pixel_lab_panel.html`
- Modify: `tests/test_build_dashboard_pixel_lab.py`

**Interfaces:**
- Consumes: `_dash` payload (`market_daily`, `latest_committee`, `latest_stances`, `latest_debate_minutes`), global `escapeHtml` (with internal fallback for Node tests).
- Produces (on `PixelLabCore`):
  - `AGENT_DEFS: Array<{ id, roleLabel, shortLabel, deskLabel, accent }>` (8 entries: `risk`, `macro`, `flow`, `earnings`, `liquidity`, `sector`, `breadth`, `chair`)
  - `extractKoreaStockTicker(dashData: object) -> { date: string, kospi: { level: number|null, pct: number|null }, kosdaq: { level: number|null, pct: number|null } }`
  - `inferPixelMarketMode(dashData: object) -> { label: "Risk-on"|"Risk-off"|"Neutral", cls: "risk-on"|"risk-off"|"neutral" }`
  - `extractChairReport(dashData: object) -> { marketDate: string, status: string, statusLabel: string, statusCls: string, mode: object, consensus: string, keyPoints: string[], opsGuidance: Array<{level,text}>, narrative: string }`
  - `extractAgentProfile(dashData: object, agentId: string) -> { id, ownerLabel, marketDate, confidence, comment, shortBubble, claims: string[], debateSummary: string, hasData: boolean }`
  - `renderPixelHud(dashData: object) -> void`

- [ ] **Step 1: Write failing data-adapter & HUD tests in `tests/test_build_dashboard_pixel_lab.py`**

Add Node-executed tests in `tests/test_build_dashboard_pixel_lab.py`:
- `test_korea_ticker_handles_normal_partial_and_empty_rows`:
  - Full row `{date: "2026-12-24", kospi: 2612.4, kospi_pct: 0.84, kosdaq: 768.1, kosdaq_pct: -0.31}` returns exact numbers + date.
  - Partial row where latest row has `kospi: null, kospi_pct: 1.4` falls back gracefully (`level: null, pct: 1.4`) without `NaN`.
  - Empty `{market_daily: []}` returns `{date: "-", kospi: {level: null, pct: null}, kosdaq: {level: null, pct: null}}`.
- `test_chair_report_and_agent_profile_fallbacks_and_escaping`:
  - Extracts all 7 agent profiles + `chair`, matches `latest_debate_minutes.minutes` by `speaker === agentId`, generates concise `shortBubble` (`<= 28` chars), handles missing stances (`hasData: false`, Korean fallback string), and maps `analysis_status: "fallback"` to warning status badge.
  - Verifies helper `pxEscapeHtml("<script>alert(1)</script>")` escapes `<` and `>`.

- [ ] **Step 2: Run test to verify it fails**

Run: `& "C:\Users\oh390\AppData\Local\Programs\Python\Python313\python.exe" -m unittest tests/test_build_dashboard_pixel_lab.py -v`
Expected: FAIL (`extractKoreaStockTicker` not defined).

- [ ] **Step 3: Implement data adapters and HUD rendering in `docs/pixel_lab.js`**

- Implement `AGENT_DEFS` (7 committee agents in `AGENT_SPEAKING_ORDER` + `chair`), `pxEscapeHtml`, `extractKoreaStockTicker` (scanning from the latest row backwards for latest finite `kospi`/`kospi_pct`/`kosdaq`/`kosdaq_pct`, ignoring rows where all Korean fields are null), `inferPixelMarketMode` (matching `dashboard_template.html`'s `inferMarketMode` rules), `extractChairReport`, `extractAgentProfile`, and `formatKrIndexBadge`.
- Implement `renderPixelHud(dashData)`: populates `#px-hud-date`, `#px-hud-kr` (KOSPI + KOSDAQ pixel ticker pills with `▲`/`▼` + `+`/`-` + green/red semantic classes), `#px-btn-chair-report` (showing market mode badge + fallback warning dot if `analysis_status !== 'complete'`), and mirrors compact KOSPI/KOSDAQ into `#px-return-kr`.
- Call `renderPixelHud(dashData)` inside `initPixelLab(dashData)`.

- [ ] **Step 4: Run tests to verify Task 2 passes**

Run: `& "C:\Users\oh390\AppData\Local\Programs\Python\Python313\python.exe" -m unittest tests/test_build_dashboard_pixel_lab.py -v`
Expected: PASS.

- [ ] **Step 5: Commit Task 2**

```bash
git add docs/pixel_lab.js docs/pixel_lab_panel.html tests/test_build_dashboard_pixel_lab.py
git commit -m "feat(pixel-lab): add Korean ticker, chair report, and agent data adapters with top HUD"
```

---

### Task 3: Interactive Pixel-Art Office Canvas, 8 Animated NPCs & Accessible Roster Bar

**Files:**
- Modify: `docs/pixel_lab.js`
- Modify: `docs/pixel_lab_panel.html`
- Modify: `tests/test_build_dashboard_pixel_lab.py`

**Interfaces:**
- Consumes: `AGENT_DEFS`, `extractKoreaStockTicker`, `inferPixelMarketMode`, `extractAgentProfile`, callback `openProfileModal(agentId, openerEl)`.
- Produces (on `PixelLabCore`):
  - `CANVAS_LOGICAL_W = 480`, `CANVAS_LOGICAL_H = 288`
  - `clientToLogical(clientX: number, clientY: number, rect: {left, top, width, height}) -> { x: number, y: number }`
  - `createNpcActors(dashData: object) -> NpcActor[]` (8 actors with home desk coords, waypoints, state `"working" | "thinking" | "walking"`, phase, facing, shortBubble)
  - `stepNpcActors(actors: NpcActor[], dtSec: number, reducedMotion: boolean) -> void`
  - `hitTestNpc(actors: NpcActor[], lx: number, ly: number) -> NpcActor | null`
  - `drawNpcPortrait(canvasEl: HTMLCanvasElement, agentId: string) -> void` (reused by Task 4 modal!)
  - `mountPixelOffice(dashData: object, onSelectNpc: (agentId: string, opener?: HTMLElement) => void) -> { highlightAgent, setReducedMotion, destroy }`

- [ ] **Step 1: Write failing geometry, hit-test & NPC state-machine tests in `tests/test_build_dashboard_pixel_lab.py`**

Add Node-executed tests in `tests/test_build_dashboard_pixel_lab.py`:
- `test_canvas_coordinate_mapping_desktop_and_mobile`:
  - Desktop rect `{left: 100, top: 60, width: 960, height: 576}` maps `(580, 348)` -> `{x: 240, y: 144}`.
  - Mobile 360px rect `{left: 0, top: 80, width: 360, height: 216}` maps `(180, 188)` -> `{x: 240, y: 144}`.
- `test_npc_actor_creation_hit_testing_and_movement`:
  - `createNpcActors({})` produces all 8 distinct NPC IDs (`risk`, `macro`, `flow`, `earnings`, `liquidity`, `sector`, `breadth`, `chair`) inside bounds `[16, 464] × [32, 272]`.
  - `hitTestNpc` returns the exact actor when clicking its body/head center (and prefers front-most higher-`y` actor on overlap) and returns `null` in empty corners.
  - `stepNpcActors(actors, 5.0, false)` advances state timers and changes position when in `walking` state; `stepNpcActors(actors, 5.0, true)` (reduced motion) keeps all actor coordinates fixed at their home desks.

- [ ] **Step 2: Run test to verify it fails**

Run: `& "C:\Users\oh390\AppData\Local\Programs\Python\Python313\python.exe" -m unittest tests/test_build_dashboard_pixel_lab.py -v`
Expected: FAIL (`clientToLogical` / `createNpcActors` not defined).

- [ ] **Step 3: Implement pixel-art office renderer, 8 NPC sprites, animations, and accessible roster bar in `docs/pixel_lab.js`**

- **Office layout (`480 × 288` logical pixels)**:
  - Back wall (`y: 0..64`) with wooden trim, window showing starry night/city skyline, **Wall Market Ticker Board** displaying live KOSPI/KOSDAQ + glowing **Market Mode Lamp** (green/red/amber based on `inferPixelMarketMode`), whiteboard, bookshelves, and **Chair's Executive Area** (top-right rug + big mahogany desk).
  - Checkered warm-dark office floor (`y: 64..288`) with 7 themed workstations arranged cleanly in two ergonomic rows (leaving wide walking aisles), each with pixel desk, glowing animated monitor (scrolling chart bars / blinking LEDs), chair, and role prop (alert beacon for risk, globe for macro, order book for flow, ledger for earnings, vault/rate chart for liquidity, factory chart for sector, radar for breadth).
  - Common zones: Coffee bar (left wall with animated steam pixels), Central round meeting table (center aisle), potted pixel plants.
- **8 Distinct Pixel Sprites (`16 × 20` logical pixels drawn via crisp pixel helpers)**:
  - Unique hair style/color, outfit color, accessory (glasses, tie, headset, hoodie, suit/crown pin for Chair), 2-frame typing arm animation, 2-frame walking leg cycle, directional flip, drop shadow, hover pixel reticle, and crisp pixel name badge underneath.
  - Periodic rotating pixel speech bubble above active NPCs showing their role's `shortBubble` summary (with clean dark-outline pixel bubble that stays clamped inside canvas bounds).
- **Interaction & Motion**:
  - `pointermove` updates hovered NPC + `#px-hover-hint` + pointer cursor; `click` calls `onSelectNpc(actor.id, canvasEl)`.
  - `requestAnimationFrame` loop pauses automatically when `#pixel-lab-root` is hidden (`px-mode-dashboard`) or `document.hidden` is true (zero CPU drain while using Dashboard!).
  - Respects `window.matchMedia('(prefers-reduced-motion: reduce)')` and wires `#px-btn-motion` toggle (`애니메이션 일시정지 / 재생`).
- **Accessible Roster Bar (`#pixel-roster`)**:
  - Renders 8 pixel-styled `<button class="px-roster-btn">` chips (mini inline pixel canvas avatar + short role label + confidence/status dot), min height `44px`, hover/focus highlights that NPC on the canvas, click opens its modal.

- [ ] **Step 4: Run tests to verify Task 3 passes**

Run: `& "C:\Users\oh390\AppData\Local\Programs\Python\Python313\python.exe" -m unittest tests/test_build_dashboard_pixel_lab.py -v`
Expected: PASS.

- [ ] **Step 5: Commit Task 3**

```bash
git add docs/pixel_lab.js docs/pixel_lab_panel.html tests/test_build_dashboard_pixel_lab.py
git commit -m "feat(pixel-lab): build 480x288 pixel office canvas, 8 animated NPCs, and roster bar"
```

---

### Task 4: Retro Pixel Popup Modals (담당자 의견 & 의장보고서) & Full Build Verification

**Files:**
- Modify: `docs/pixel_lab.js`
- Modify: `docs/pixel_lab_panel.html`
- Modify: `tests/test_build_dashboard_pixel_lab.py`
- Regenerate: `docs/dashboard.html` (via `scripts/render_dashboard_for_pages.py`)

**Interfaces:**
- Consumes: `extractChairReport`, `extractAgentProfile`, `drawNpcPortrait`, `setViewMode`, `activateDashboardTab`, global `markdownToHtml`.
- Produces (on `PixelLabCore`):
  - `buildAgentModalHtml(profile: object) -> string`
  - `buildChairModalHtml(report: object, mdRenderer?: (s: string) => string) -> string`
  - `openAgentModal(agentId: string, openerEl?: HTMLElement) -> void`
  - `openChairModal(openerEl?: HTMLElement) -> void`
  - `closePixelModal() -> void`

- [ ] **Step 1: Write failing modal rendering & XSS tests in `tests/test_build_dashboard_pixel_lab.py`**

Add Node-executed tests in `tests/test_build_dashboard_pixel_lab.py`:
- `test_agent_modal_html_escapes_xss_and_renders_claims_and_debate`:
  - Passes a profile with `<img src=x onerror=alert(1)>` in `comment` and `claims`, plus a `debateSummary`.
  - Asserts output contains escaped `&lt;img`, renders `core_claims` bullets and debate section, and never contains raw `<img` or `onerror=`.
- `test_chair_modal_html_handles_markdown_and_missing_narrative`:
  - With `narrative: "## 핵심 결론\n- 비중 유지"` and a test renderer, renders consensus, keyPoints, opsGuidance, and Markdown body.
  - With empty `narrative: ""` and `status: "fallback"`, renders clear Korean fallback message (`표시할 의장 심층 분석이 없습니다`) without throwing.

- [ ] **Step 2: Run test to verify it fails**

Run: `& "C:\Users\oh390\AppData\Local\Programs\Python\Python313\python.exe" -m unittest tests/test_build_dashboard_pixel_lab.py -v`
Expected: FAIL (`buildAgentModalHtml` / `buildChairModalHtml` not defined).

- [ ] **Step 3: Implement accessible modal controller & content builders in `docs/pixel_lab.js`**

- Implement `buildAgentModalHtml(profile)` and `buildChairModalHtml(report, mdRenderer)` with readable Korean typography (`14px`, `line-height: 1.65`) inside retro pixel-bordered cards.
- Implement `openAgentModal(agentId, openerEl)`:
  - If `agentId === "chair"`, delegates to `openChairModal(openerEl)`.
  - Draws upscaled crisp pixel portrait on `#px-modal-portrait` via `drawNpcPortrait`.
  - Renders header title, date & confidence badges, body HTML, and footer buttons (`◀ 이전 담당자`, `다음 담당자 ▶`, `의장보고서 보기`, `대시보드 위원회 탭 열기`).
- Implement `openChairModal(openerEl)`:
  - Draws Chair pixel portrait, renders `의장보고서 (AI 분석)`, date, freshness/status badge, market mode badge, consensus, key points, ops guidance, and Markdown `sugeup_narrative` via existing `markdownToHtml`.
  - Footer buttons: `대시보드 시장 분석 탭`, `대시보드 위원회 탭`.
- Implement keyboard accessibility on `#pixel-modal`:
  - Save `openerEl` (or `document.activeElement`), unhide modal, move focus to `#px-modal-close`.
  - Trap `Tab` / `Shift+Tab` inside focusable modal elements while open.
  - Close on `Escape`, backdrop click, or `#px-modal-close` click, and restore focus to `openerEl`.
- Wire `#px-btn-chair-report` and `#px-return-chair` to `openChairModal`.

- [ ] **Step 4: Rebuild `docs/dashboard.html` and run full verification suite**

Run:
1. `& "C:\Users\oh390\AppData\Local\Programs\Python\Python313\python.exe" scripts/render_dashboard_for_pages.py`
   Expected: prints `Pages dashboard rendered: ...\docs\dashboard.html` with exit code 0.
2. `& "C:\Users\oh390\AppData\Local\Programs\Python\Python313\python.exe" -m unittest tests/test_build_dashboard_pixel_lab.py tests/test_build_dashboard_strategy_v2.py tests/test_build_dashboard_industry_cycle.py tests/test_build_dashboard_research_radar.py tests/test_dashboard_weekly.py -v`
   Expected: ALL PASS.
3. Verify JS syntax of the built `docs/dashboard.html` inline script blocks via Node (`new Function` / syntax check) in `tests/test_build_dashboard_pixel_lab.py`.

- [ ] **Step 5: Commit Task 4**

```bash
git add docs/pixel_lab.js docs/pixel_lab_panel.html docs/dashboard.html tests/test_build_dashboard_pixel_lab.py
git commit -m "feat(pixel-lab): add accessible NPC and chair report modals and rebuild dashboard"
```
