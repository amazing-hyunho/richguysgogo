(function (globalScope) {
  'use strict';

  const CANVAS_LOGICAL_W = 480;
  const CANVAS_LOGICAL_H = 288;
  const CANVAS_RENDER_SCALE = 2;

  const DASHBOARD_TAB_HASHES = [
    'market',
    'korea-macro',
    'economic-cycle',
    'strategy-v2',
    'stocks',
    'future-economy',
    'news',
    'industry-cycle',
    'supply-chain',
    'retire',
    'greed-pot',
    'research-radar',
  ];

  const AGENT_DEFS = [
    {
      id: 'risk',
      roleLabel: '리스크 담당자',
      shortLabel: '리스크',
      deskLabel: 'RISK',
      accent: '#f87171',
      deskX: 64,
      deskY: 94,
      homeX: 82,
      homeY: 120,
      aisleY: 152,
      look: { skin: '#f5cfa0', hair: '#2c1b18', hairStyle: 'spiky', outfit: '#b91c1c', trim: '#fca5a5', pants: '#1e293b', accessory: 'headset' },
    },
    {
      id: 'macro',
      roleLabel: '매크로 담당자',
      shortLabel: '매크로',
      deskLabel: 'MACRO',
      accent: '#38bdf8',
      deskX: 142,
      deskY: 94,
      homeX: 160,
      homeY: 120,
      aisleY: 152,
      look: { skin: '#f7d5b2', hair: '#1e293b', hairStyle: 'parted', outfit: '#0284c7', trim: '#bae6fd', pants: '#0f172a', accessory: 'glasses' },
    },
    {
      id: 'flow',
      roleLabel: '수급 담당자',
      shortLabel: '수급',
      deskLabel: 'FLOW',
      accent: '#34d399',
      deskX: 220,
      deskY: 94,
      homeX: 238,
      homeY: 120,
      aisleY: 152,
      look: { skin: '#f2c69b', hair: '#451a03', hairStyle: 'bob', outfit: '#059669', trim: '#a7f3d0', pants: '#1e293b', accessory: 'badge' },
    },
    {
      id: 'earnings',
      roleLabel: '이익모멘텀 담당자',
      shortLabel: '이익',
      deskLabel: 'EPS',
      accent: '#fbbf24',
      deskX: 296,
      deskY: 94,
      homeX: 314,
      homeY: 120,
      aisleY: 152,
      look: { skin: '#f8d9b8', hair: '#5c3317', hairStyle: 'bun', outfit: '#d97706', trim: '#fde68a', pants: '#1e293b', accessory: 'glasses' },
    },
    {
      id: 'liquidity',
      roleLabel: '유동성 담당자',
      shortLabel: '유동성',
      deskLabel: 'LIQ',
      accent: '#a78bfa',
      deskX: 74,
      deskY: 204,
      homeX: 92,
      homeY: 230,
      aisleY: 184,
      look: { skin: '#f4cba4', hair: '#312e81', hairStyle: 'swept', outfit: '#7c3aed', trim: '#ddd6fe', pants: '#0f172a', accessory: 'scarf' },
    },
    {
      id: 'sector',
      roleLabel: '섹터 담당자',
      shortLabel: '섹터',
      deskLabel: 'SECT',
      accent: '#fb923c',
      deskX: 178,
      deskY: 204,
      homeX: 196,
      homeY: 230,
      aisleY: 184,
      look: { skin: '#efc396', hair: '#1c1917', hairStyle: 'short', outfit: '#ea580c', trim: '#fed7aa', pants: '#1e293b', accessory: 'hoodie' },
    },
    {
      id: 'breadth',
      roleLabel: '브레드스 담당자',
      shortLabel: '브레드스',
      deskLabel: 'BRTH',
      accent: '#2dd4bf',
      deskX: 282,
      deskY: 204,
      homeX: 300,
      homeY: 230,
      aisleY: 184,
      look: { skin: '#f7d4ae', hair: '#0f766e', hairStyle: 'curly', outfit: '#0d9488', trim: '#99f6e4', pants: '#1e293b', accessory: 'visor' },
    },
    {
      id: 'chair',
      roleLabel: '의장 (CIO)',
      shortLabel: '의장',
      deskLabel: 'CHAIR',
      accent: '#fde047',
      deskX: 382,
      deskY: 88,
      homeX: 410,
      homeY: 118,
      aisleY: 162,
      look: { skin: '#f6d2aa', hair: '#cbd5e1', hairStyle: 'silver', outfit: '#1e3a8a', trim: '#fde047', pants: '#0f172a', accessory: 'crownPin' },
    },
  ];

  const COMMON_SPOTS = [
    { name: 'coffee', x: 46, y: 150 },
    { name: 'meeting-l', x: 188, y: 168 },
    { name: 'meeting-r', x: 286, y: 168 },
    { name: 'ticker', x: 180, y: 74 },
    { name: 'chair-front', x: 386, y: 164 },
  ];

  function pxEscapeHtml(value) {
    return String(value ?? '').replace(/[&<>"']/g, ch => ({
      '&': '&amp;',
      '<': '&lt;',
      '>': '&gt;',
      '"': '&quot;',
      "'": '&#39;',
    }[ch]));
  }

  function isFiniteNum(v) {
    return typeof v === 'number' && Number.isFinite(v);
  }

  function toShortBubble(text, maxLen) {
    const limit = maxLen || 28;
    const cleaned = String(text || '').replace(/\s+/g, ' ').trim();
    if (!cleaned) return '데이터 분석 중...';
    const first = cleaned.split(/[.。!?\n]/)[0].trim() || cleaned;
    if (first.length <= limit) return first;
    return first.slice(0, limit - 1) + '…';
  }

  function normalizeHash(rawHash) {
    return String(rawHash || '').replace(/^#/, '').trim();
  }

  function isDashboardHash(rawHash) {
    const h = normalizeHash(rawHash);
    return h === 'dashboard' || DASHBOARD_TAB_HASHES.includes(h);
  }

  function resolveInitialView(rawHash) {
    return isDashboardHash(rawHash) ? 'dashboard' : 'lab';
  }

  function isWeekdayIsoDate(dateStr) {
    if (!dateStr || typeof dateStr !== 'string') return false;
    const m = /^(\d{4})-(\d{2})-(\d{2})/.exec(dateStr.trim());
    if (!m) return false;
    const d = new Date(Date.UTC(Number(m[1]), Number(m[2]) - 1, Number(m[3])));
    const day = d.getUTCDay();
    return day >= 1 && day <= 5;
  }

  function nextMotionToggleState(systemReduced, manualPaused) {
    const currentlyPaused = Boolean(systemReduced || manualPaused);
    return {
      systemReduced: false,
      manualPaused: !currentlyPaused,
    };
  }

  function extractKoreaStockTicker(dashData) {
    const rawRows = Array.isArray((dashData || {}).market_daily) ? dashData.market_daily : [];
    const weekdayRows = rawRows.filter(r => r && typeof r === 'object' && isWeekdayIsoDate(r.date));
    const rows = weekdayRows.length ? weekdayRows : rawRows;
    let bestRow = null;
    for (let i = rows.length - 1; i >= 0; i -= 1) {
      const r = rows[i];
      if (!r || typeof r !== 'object') continue;
      if (isFiniteNum(r.kospi) || isFiniteNum(r.kospi_pct) || isFiniteNum(r.kosdaq) || isFiniteNum(r.kosdaq_pct)) {
        bestRow = r;
        break;
      }
    }
    if (!bestRow) {
      return {
        date: '-',
        kospi: { level: null, pct: null },
        kosdaq: { level: null, pct: null },
      };
    }
    return {
      date: String(bestRow.date || '-'),
      kospi: {
        level: isFiniteNum(bestRow.kospi) ? bestRow.kospi : null,
        pct: isFiniteNum(bestRow.kospi_pct) ? bestRow.kospi_pct : null,
      },
      kosdaq: {
        level: isFiniteNum(bestRow.kosdaq) ? bestRow.kosdaq : null,
        pct: isFiniteNum(bestRow.kosdaq_pct) ? bestRow.kosdaq_pct : null,
      },
    };
  }

  function inferPixelMarketMode(dashData) {
    const committee = (dashData || {}).latest_committee || {};
    const c = String(committee.consensus || '');
    const upper = c.toUpperCase();
    if (upper.includes('RISK_ON') || /risk-on|비중 확대/i.test(c)) {
      return { label: 'Risk-on', cls: 'risk-on' };
    }
    if (upper.includes('RISK_OFF') || /risk-off|비중 축소|방어/i.test(c)) {
      return { label: 'Risk-off', cls: 'risk-off' };
    }
    return { label: 'Neutral', cls: 'neutral' };
  }

  function extractChairReport(dashData) {
    const committee = (dashData || {}).latest_committee || {};
    const status = String(committee.analysis_status || 'complete').toLowerCase();
    const narrative = String(committee.sugeup_narrative || '').trim();
    const note = String(committee.analysis_note || '').trim();
    const mode = inferPixelMarketMode(dashData);

    let statusLabel = 'AI 분석 완료';
    let statusCls = 'ok';
    if (status === 'fallback') {
      statusLabel = note ? `AI 대체 결과 · ${note}` : 'AI 분석 실패 · 대체 결과';
      statusCls = 'danger';
    } else if (!narrative) {
      statusLabel = '분석 대기';
      statusCls = 'warn';
    } else if (status === 'recovered') {
      statusLabel = note ? `AI 복구 완료 · ${note}` : 'AI 분석 복구 완료';
      statusCls = 'ok';
    }

    const keyPoints = Array.isArray(committee.key_points)
      ? committee.key_points.map(x => String(x || '').trim()).filter(Boolean)
      : [];
    const opsGuidance = Array.isArray(committee.ops_guidance)
      ? committee.ops_guidance
          .filter(x => x && typeof x === 'object' && String(x.text || '').trim())
          .map(x => ({ level: String(x.level || '').trim(), text: String(x.text || '').trim() }))
      : [];

    return {
      marketDate: String(committee.market_date || '-'),
      status,
      statusLabel,
      statusCls,
      mode,
      consensus: String(committee.consensus || '').trim() || '등록된 위원회 합의가 없습니다.',
      keyPoints,
      opsGuidance,
      narrative,
    };
  }

  function extractAgentProfile(dashData, agentId) {
    const def = AGENT_DEFS.find(a => a.id === agentId) || {
      id: agentId,
      roleLabel: `${agentId} 담당자`,
      shortLabel: agentId,
      deskLabel: String(agentId || '').toUpperCase().slice(0, 5),
      accent: '#38bdf8',
    };

    if (agentId === 'chair') {
      const report = extractChairReport(dashData);
      return {
        id: 'chair',
        ownerLabel: def.roleLabel,
        shortLabel: def.shortLabel,
        accent: def.accent,
        marketDate: report.marketDate,
        confidence: report.mode.label,
        comment: report.consensus,
        shortBubble: toShortBubble(report.consensus, 26),
        claims: report.keyPoints,
        debateSummary: '',
        hasData: Boolean(report.narrative || report.keyPoints.length),
      };
    }

    const stancesWrap = (dashData || {}).latest_stances || {};
    const stances = Array.isArray(stancesWrap.stances) ? stancesWrap.stances : [];
    const found = stances.find(s => s && String(s.agent_name || '') === agentId) || null;

    const debateWrap = (dashData || {}).latest_debate_minutes || {};
    const minutes = Array.isArray(debateWrap.minutes) ? debateWrap.minutes : [];
    const minute = minutes.find(m => m && String(m.speaker || '') === agentId) || null;

    const comment = found && String(found.korean_comment || '').trim()
      ? String(found.korean_comment).trim()
      : '오늘 등록된 담당자 의견이 아직 없습니다.';
    const claims = found && Array.isArray(found.core_claims)
      ? found.core_claims.map(c => String(c || '').trim()).filter(Boolean)
      : [];
    const debateSummary = minute && String(minute.summary || '').trim() ? String(minute.summary).trim() : '';

    return {
      id: def.id,
      ownerLabel: (found && found.agent_owner) ? String(found.agent_owner) : def.roleLabel,
      shortLabel: def.shortLabel,
      accent: def.accent,
      marketDate: String(stancesWrap.market_date || '-'),
      confidence: found && found.confidence ? String(found.confidence) : '-',
      comment,
      shortBubble: found ? toShortBubble(comment, 26) : '자료 정리 중...',
      claims,
      debateSummary,
      hasData: Boolean(found),
    };
  }

  function formatKrIndexChip(label, entry) {
    const levelStr = isFiniteNum(entry.level)
      ? entry.level.toLocaleString('ko-KR', { minimumFractionDigits: 1, maximumFractionDigits: 1 })
      : '';
    let pctStr = '-';
    let cls = 'px-flat';
    if (isFiniteNum(entry.pct)) {
      const arrow = entry.pct > 0 ? '▲' : entry.pct < 0 ? '▼' : '■';
      const sign = entry.pct > 0 ? '+' : '';
      pctStr = `${arrow}${sign}${entry.pct.toFixed(2)}%`;
      cls = entry.pct > 0 ? 'px-up' : entry.pct < 0 ? 'px-down' : 'px-flat';
    }
    return `<span class="px-ticker-chip"><span class="px-ticker-name">${pxEscapeHtml(label)}</span>${
      levelStr ? `<span class="px-ticker-level">${pxEscapeHtml(levelStr)}</span>` : ''
    }<span class="px-ticker-pct ${cls}">${pxEscapeHtml(pctStr)}</span></span>`;
  }

  function renderPixelHud(dashData) {
    if (typeof document === 'undefined') return;
    const ticker = extractKoreaStockTicker(dashData);
    const report = extractChairReport(dashData);

    const dateEl = document.getElementById('px-hud-date');
    if (dateEl) {
      const displayDate = ticker.date !== '-' ? ticker.date : report.marketDate;
      dateEl.textContent = displayDate && displayDate !== '-' ? `기준일 ${displayDate}` : '최신 데이터 대기 중';
    }

    const krHtml = formatKrIndexChip('KOSPI', ticker.kospi) + formatKrIndexChip('KOSDAQ', ticker.kosdaq);
    const hudKr = document.getElementById('px-hud-kr');
    if (hudKr) hudKr.innerHTML = krHtml;
    const returnKr = document.getElementById('px-return-kr');
    if (returnKr) returnKr.innerHTML = krHtml;

    const modeBadge = document.getElementById('px-hud-mode-badge');
    if (modeBadge) {
      modeBadge.className = `px-mode-badge ${report.mode.cls}`;
      modeBadge.textContent = report.mode.label;
    }
  }

  /* ── 캔버스 좌표 변환 & NPC 상태 머신 ──────────────────────────────── */
  function clientToLogical(clientX, clientY, rect) {
    if (!rect || !rect.width || !rect.height) return { x: -1, y: -1 };
    return {
      x: ((clientX - rect.left) / rect.width) * CANVAS_LOGICAL_W,
      y: ((clientY - rect.top) / rect.height) * CANVAS_LOGICAL_H,
    };
  }

  function createNpcActors(dashData) {
    return AGENT_DEFS.map((def, idx) => {
      const profile = extractAgentProfile(dashData, def.id);
      return {
        id: def.id,
        roleLabel: profile.ownerLabel,
        shortLabel: def.shortLabel,
        deskLabel: def.deskLabel,
        accent: def.accent,
        look: def.look,
        deskX: def.deskX,
        deskY: def.deskY,
        homeX: def.homeX,
        homeY: def.homeY,
        aisleY: def.aisleY,
        x: def.homeX,
        y: def.homeY,
        targetX: def.homeX,
        targetY: def.homeY,
        waypoints: [],
        state: 'working',
        stateTimer: 2.2 + idx * 1.15,
        animPhase: idx * 0.9,
        facing: 1,
        returningHome: false,
        visitIndex: idx % COMMON_SPOTS.length,
        shortBubble: profile.shortBubble,
        confidence: profile.confidence,
        hasData: profile.hasData,
      };
    });
  }

  function stepNpcActors(actors, dtSec, reducedMotion) {
    if (!Array.isArray(actors)) return;
    const dt = Math.min(Math.max(Number(dtSec) || 0, 0), 0.5);

    if (reducedMotion) {
      for (const a of actors) {
        a.x = a.homeX;
        a.y = a.homeY;
        a.state = 'working';
        a.waypoints = [];
      }
      return;
    }

    const WALK_SPEED = 26;
    for (const a of actors) {
      a.animPhase += dt * 4.2;

      if (a.state === 'walking') {
        const dx = a.targetX - a.x;
        const dy = a.targetY - a.y;
        const dist = Math.hypot(dx, dy);
        if (dist <= WALK_SPEED * dt + 0.5) {
          a.x = a.targetX;
          a.y = a.targetY;
          if (a.waypoints && a.waypoints.length > 0) {
            const next = a.waypoints.shift();
            a.targetX = next.x;
            a.targetY = next.y;
          } else if (a.returningHome) {
            a.returningHome = false;
            a.state = 'working';
            a.stateTimer = 5.5 + (a.animPhase % 4.5);
          } else {
            a.state = 'thinking';
            a.stateTimer = 2.6 + (a.animPhase % 2.0);
          }
        } else {
          const step = WALK_SPEED * dt;
          a.x += (dx / dist) * step;
          a.y += (dy / dist) * step;
          if (Math.abs(dx) > 0.5) a.facing = dx >= 0 ? 1 : -1;
        }
        continue;
      }

      a.stateTimer -= dt;
      if (a.stateTimer <= 0) {
        if (a.state === 'working') {
          if (a.id === 'chair' && (Math.floor(a.animPhase) % 3 !== 0)) {
            a.state = 'thinking';
            a.stateTimer = 3.2;
          } else {
            const spot = COMMON_SPOTS[a.visitIndex % COMMON_SPOTS.length];
            a.visitIndex = (a.visitIndex + 1) % COMMON_SPOTS.length;
            a.waypoints = [
              { x: spot.x, y: a.aisleY },
              { x: spot.x, y: spot.y },
            ];
            a.targetX = a.homeX;
            a.targetY = a.aisleY;
            a.returningHome = false;
            a.state = 'walking';
          }
        } else {
          const atHome = Math.hypot(a.x - a.homeX, a.y - a.homeY) < 2;
          if (atHome) {
            a.state = 'working';
            a.stateTimer = 4.8 + (a.animPhase % 3.5);
          } else {
            a.waypoints = [
              { x: a.homeX, y: a.aisleY },
              { x: a.homeX, y: a.homeY },
            ];
            a.targetX = a.x;
            a.targetY = a.aisleY;
            a.returningHome = true;
            a.state = 'walking';
          }
        }
      }
    }
  }

  function hitTestNpc(actors, lx, ly) {
    if (!Array.isArray(actors)) return null;
    const sorted = actors.slice().sort((a, b) => b.y - a.y);
    for (const a of sorted) {
      if (lx >= a.x - 13 && lx <= a.x + 13 && ly >= a.y - 24 && ly <= a.y + 8) {
        return a;
      }
    }
    return null;
  }

  /* ── 픽셀 스프라이트 & 오피스 드로잉 ────────────────────────────────── */
  function drawPixelChar(ctx, x, y, look, state, phase, isChair, scale) {
    const s = scale || 1;
    const px = (ox, oy, w, h, color) => {
      ctx.fillStyle = color;
      ctx.fillRect(Math.round(x + ox * s), Math.round(y + oy * s), Math.round(w * s), Math.round(h * s));
    };

    const walkCycle = state === 'walking' ? Math.floor(phase * 1.5) % 2 : 0;
    const workBob = state === 'working' ? (Math.floor(phase * 2.2) % 2 === 0 ? 0 : -1) : 0;
    const bob = state === 'walking' ? (walkCycle === 0 ? 0 : -1) : workBob;

    // Ground shadow
    if (s === 1) {
      ctx.fillStyle = 'rgba(5, 8, 18, 0.55)';
      ctx.fillRect(Math.round(x - 6), Math.round(y - 1), 12, 3);
    }

    // Legs / shoes
    const leftLegY = state === 'walking' ? (walkCycle === 0 ? -4 : -3) : -4;
    const rightLegY = state === 'walking' ? (walkCycle === 0 ? -3 : -4) : -4;
    px(-4, leftLegY, 3, 4, look.pants);
    px(1, rightLegY, 3, 4, look.pants);
    px(-4, -1, 3, 1, '#090d16');
    px(1, -1, 3, 1, '#090d16');

    // Torso / jacket
    px(-5, -11 + bob, 10, 7, look.outfit);
    px(-2, -11 + bob, 4, 6, look.trim);
    if (isChair) {
      px(-1, -10 + bob, 2, 5, '#dc2626');
    }

    // Arms (typing wiggle or walking swing)
    const armShift = state === 'working' ? (Math.floor(phase * 3.5) % 2 === 0 ? -1 : 0) : 0;
    px(-7, -10 + bob + armShift, 2, 5, look.outfit);
    px(5, -10 + bob - armShift, 2, 5, look.outfit);
    px(-7, -6 + bob + armShift, 2, 2, look.skin);
    px(5, -6 + bob - armShift, 2, 2, look.skin);

    // Head
    px(-5, -19 + bob, 10, 8, look.skin);
    // Eyes
    px(-3, -15 + bob, 1, 2, '#0f172a');
    px(2, -15 + bob, 1, 2, '#0f172a');
    // Subtle cheek blush
    px(-4, -13 + bob, 1, 1, '#f4a28c');
    px(3, -13 + bob, 1, 1, '#f4a28c');

    // Hair styles
    px(-5, -21 + bob, 10, 3, look.hair);
    px(-6, -19 + bob, 1, 4, look.hair);
    px(5, -19 + bob, 1, 4, look.hair);
    if (look.hairStyle === 'spiky') {
      px(-4, -22 + bob, 2, 1, look.hair);
      px(0, -23 + bob, 2, 2, look.hair);
      px(3, -22 + bob, 2, 1, look.hair);
    } else if (look.hairStyle === 'bob') {
      px(-6, -16 + bob, 2, 4, look.hair);
      px(4, -16 + bob, 2, 4, look.hair);
    } else if (look.hairStyle === 'bun') {
      px(-2, -23 + bob, 4, 2, look.hair);
    } else if (look.hairStyle === 'curly') {
      px(-6, -20 + bob, 12, 2, look.hair);
    }

    // Accessories
    if (look.accessory === 'glasses') {
      px(-4, -15 + bob, 3, 2, '#38bdf8');
      px(1, -15 + bob, 3, 2, '#38bdf8');
      px(-1, -15 + bob, 2, 1, '#e2e8f0');
      px(-3, -15 + bob, 1, 1, '#0f172a');
      px(2, -15 + bob, 1, 1, '#0f172a');
    } else if (look.accessory === 'headset') {
      px(-6, -17 + bob, 1, 4, '#ef4444');
      px(5, -17 + bob, 1, 4, '#ef4444');
      px(-4, -22 + bob, 8, 1, '#94a3b8');
    } else if (look.accessory === 'visor') {
      px(-4, -16 + bob, 8, 2, '#2dd4bf');
    } else if (look.accessory === 'scarf') {
      px(-5, -11 + bob, 10, 2, '#ddd6fe');
    } else if (look.accessory === 'crownPin') {
      px(-3, -23 + bob, 6, 2, '#fde047');
      px(-3, -24 + bob, 1, 1, '#fef08a');
      px(0, -24 + bob, 1, 1, '#fef08a');
      px(2, -24 + bob, 1, 1, '#fef08a');
    }

    // Coffee mug while thinking
    if (s === 1 && state === 'thinking') {
      px(6, -8 + bob, 3, 3, '#f8fafc');
      px(7, -11 + bob - (Math.floor(phase) % 2), 1, 2, 'rgba(226,232,240,0.75)');
    }
  }

  function drawNpcPortrait(canvasEl, agentId) {
    if (!canvasEl || typeof canvasEl.getContext !== 'function') return;
    const def = AGENT_DEFS.find(a => a.id === agentId) || AGENT_DEFS[0];
    const ctx = canvasEl.getContext('2d');
    if (!ctx) return;
    const w = canvasEl.width;
    const h = canvasEl.height;
    ctx.imageSmoothingEnabled = false;
    ctx.clearRect(0, 0, w, h);

    // Subtle pixel backdrop
    ctx.fillStyle = '#0c1428';
    ctx.fillRect(0, 0, w, h);
    ctx.fillStyle = def.accent;
    ctx.globalAlpha = 0.16;
    ctx.fillRect(2, 2, w - 4, h - 4);
    ctx.globalAlpha = 1;

    const scale = Math.max(1, Math.floor(w / 20));
    drawPixelChar(ctx, Math.round(w / 2), Math.round(h - 3 * scale), def.look, 'working', 0, def.id === 'chair', scale);
  }

  function drawOfficeBackground(ctx, ticker, mode, timeSec) {
    // Wall
    ctx.fillStyle = '#151e38';
    ctx.fillRect(0, 0, CANVAS_LOGICAL_W, 64);
    ctx.fillStyle = '#1f2d52';
    ctx.fillRect(0, 50, CANVAS_LOGICAL_W, 12);
    ctx.fillStyle = '#0c1224';
    ctx.fillRect(0, 62, CANVAS_LOGICAL_W, 3);

    // Night skyline window (left wall)
    ctx.fillStyle = '#334878';
    ctx.fillRect(14, 10, 64, 36);
    ctx.fillStyle = '#091126';
    ctx.fillRect(17, 13, 58, 30);
    // Skyline buildings
    ctx.fillStyle = '#162447';
    ctx.fillRect(20, 27, 10, 16);
    ctx.fillRect(33, 21, 12, 22);
    ctx.fillRect(48, 25, 9, 18);
    ctx.fillRect(60, 19, 12, 24);
    // Tiny lit office windows
    ctx.fillStyle = '#fde68a';
    ctx.fillRect(22, 30, 2, 2);
    ctx.fillRect(36, 25, 2, 2);
    ctx.fillRect(40, 31, 2, 2);
    ctx.fillRect(63, 23, 2, 2);
    ctx.fillRect(67, 29, 2, 2);
    // Twinkling stars
    const starAlpha = 0.45 + 0.5 * Math.abs(Math.sin(timeSec * 1.4));
    ctx.fillStyle = `rgba(224,242,254,${starAlpha.toFixed(2)})`;
    ctx.fillRect(24, 17, 1, 1);
    ctx.fillRect(52, 16, 2, 1);
    ctx.fillRect(69, 15, 1, 1);
    // Window frame mullion
    ctx.fillStyle = '#334878';
    ctx.fillRect(45, 13, 2, 30);
    ctx.fillRect(17, 28, 58, 2);

    // Live Wall Market Ticker Board (center wall)
    ctx.fillStyle = '#2d4170';
    ctx.fillRect(92, 8, 178, 42);
    ctx.fillStyle = '#080e1d';
    ctx.fillRect(95, 11, 172, 36);

    // Mode Status Beacon Lamp
    const lampColor = mode.cls === 'risk-on' ? '#34d399' : mode.cls === 'risk-off' ? '#f87171' : '#fbbf24';
    const lampPulse = Math.floor(timeSec * 2) % 2 === 0 ? 1 : 0.65;
    ctx.fillStyle = lampColor;
    ctx.globalAlpha = lampPulse;
    ctx.fillRect(100, 15, 7, 7);
    ctx.globalAlpha = 1;

    // Ticker text on wall board
    ctx.font = 'bold 8px monospace';
    ctx.textBaseline = 'top';
    ctx.fillStyle = '#fde047';
    ctx.fillText('BANGGUSEOK LAB · ' + mode.label.toUpperCase(), 111, 15);

    const kPct = ticker.kospi.pct;
    const qPct = ticker.kosdaq.pct;
    const fmtWall = (name, val) => {
      if (!isFiniteNum(val)) return `${name} --`;
      return `${name} ${val >= 0 ? '+' : ''}${val.toFixed(2)}%`;
    };
    ctx.fillStyle = isFiniteNum(kPct) ? (kPct >= 0 ? '#34d399' : '#f87171') : '#94a3b8';
    ctx.fillText(fmtWall('KOSPI', kPct), 100, 27);
    ctx.fillStyle = isFiniteNum(qPct) ? (qPct >= 0 ? '#34d399' : '#f87171') : '#94a3b8';
    ctx.fillText(fmtWall('KOSDAQ', qPct), 184, 27);

    // Animated mini bar chart along bottom of ticker board
    for (let i = 0; i < 20; i += 1) {
      const h = 3 + ((i * 5 + Math.floor(timeSec * 3)) % 7);
      ctx.fillStyle = i % 3 === 0 ? '#f87171' : '#34d399';
      ctx.fillRect(100 + i * 8, 44 - h, 5, h);
    }

    // Bookshelf (wall right-center)
    ctx.fillStyle = '#4a2e1b';
    ctx.fillRect(284, 12, 54, 42);
    ctx.fillStyle = '#2e1b0f';
    ctx.fillRect(287, 15, 48, 11);
    ctx.fillRect(287, 29, 48, 11);
    ctx.fillRect(287, 43, 48, 8);
    const bookColors = ['#38bdf8', '#f87171', '#fbbf24', '#34d399', '#a78bfa', '#fb923c'];
    for (let i = 0; i < 10; i += 1) {
      ctx.fillStyle = bookColors[i % bookColors.length];
      ctx.fillRect(289 + i * 4.5, 17, 3, 9);
      ctx.fillStyle = bookColors[(i + 3) % bookColors.length];
      ctx.fillRect(289 + i * 4.5, 31, 3, 9);
    }

    // Chair room wall plaque
    ctx.fillStyle = '#784b10';
    ctx.fillRect(386, 16, 48, 16);
    ctx.fillStyle = '#1e293b';
    ctx.fillRect(388, 18, 44, 12);
    ctx.fillStyle = '#fde047';
    ctx.font = 'bold 7px monospace';
    ctx.fillText('CIO ROOM', 393, 21);

    // Floor checkered tiles
    for (let fy = 65; fy < CANVAS_LOGICAL_H; fy += 16) {
      for (let fx = 0; fx < CANVAS_LOGICAL_W; fx += 16) {
        const even = ((fx / 16) + Math.floor((fy - 65) / 16)) % 2 === 0;
        ctx.fillStyle = even ? '#141d34' : '#11192e';
        ctx.fillRect(fx, fy, 16, 16);
      }
    }

    // Center aisle subtle carpet runner
    ctx.fillStyle = 'rgba(56, 189, 248, 0.08)';
    ctx.fillRect(54, 148, 304, 34);
    ctx.fillStyle = 'rgba(56, 189, 248, 0.18)';
    ctx.fillRect(54, 148, 304, 2);
    ctx.fillRect(54, 180, 304, 2);

    // Chair Executive Rug (top-right)
    ctx.fillStyle = '#3b1c32';
    ctx.fillRect(356, 68, 108, 72);
    ctx.fillStyle = '#6b2748';
    ctx.fillRect(360, 72, 100, 64);
    ctx.fillStyle = '#fbbf24';
    ctx.fillRect(362, 74, 96, 1);
    ctx.fillRect(362, 133, 96, 1);

    // Coffee & Refreshment Counter (far left)
    ctx.fillStyle = '#5c3a21';
    ctx.fillRect(10, 120, 26, 48);
    ctx.fillStyle = '#7c4f2b';
    ctx.fillRect(12, 122, 22, 42);
    // Espresso machine
    ctx.fillStyle = '#475569';
    ctx.fillRect(15, 127, 14, 12);
    ctx.fillStyle = '#ef4444';
    ctx.fillRect(25, 129, 2, 2);
    ctx.fillStyle = '#f8fafc';
    ctx.fillRect(18, 136, 4, 3);
    // Animated coffee steam
    const steamOff = Math.floor(timeSec * 3) % 3;
    ctx.fillStyle = 'rgba(241,245,249,0.65)';
    ctx.fillRect(19, 123 - steamOff, 1, 2);
    ctx.fillRect(21, 121 - steamOff, 1, 2);
    // Water dispenser
    ctx.fillStyle = '#38bdf8';
    ctx.fillRect(16, 147, 10, 8);
    ctx.fillStyle = '#e2e8f0';
    ctx.fillRect(15, 155, 12, 8);

    // Central Meeting Table
    ctx.fillStyle = '#3b2516';
    ctx.fillRect(204, 152, 68, 24);
    ctx.fillStyle = '#6b4226';
    ctx.fillRect(206, 154, 64, 18);
    // Papers & cups on meeting table
    ctx.fillStyle = '#f8fafc';
    ctx.fillRect(214, 158, 10, 7);
    ctx.fillRect(246, 160, 12, 7);
    ctx.fillStyle = '#38bdf8';
    ctx.fillRect(231, 158, 8, 6);
    ctx.fillStyle = '#fde047';
    ctx.fillRect(226, 165, 3, 3);

    // Potted plants
    const plants = [
      [14, 72],
      [340, 72],
      [448, 246],
      [14, 246],
    ];
    for (const [px, py] of plants) {
      ctx.fillStyle = '#92400e';
      ctx.fillRect(px + 3, py + 10, 10, 8);
      ctx.fillStyle = '#b45309';
      ctx.fillRect(px + 2, py + 9, 12, 2);
      ctx.fillStyle = '#15803d';
      ctx.fillRect(px + 2, py + 2, 12, 8);
      ctx.fillStyle = '#22c55e';
      ctx.fillRect(px + 4, py, 8, 5);
      ctx.fillRect(px, py + 4, 4, 4);
      ctx.fillRect(px + 12, py + 4, 4, 4);
    }
  }

  function drawDesk(ctx, def, timeSec) {
    const isChair = def.id === 'chair';
    const w = isChair ? 56 : 38;
    const h = 18;
    const x = def.deskX;
    const y = def.deskY;

    // Desk shadow
    ctx.fillStyle = 'rgba(5, 8, 18, 0.5)';
    ctx.fillRect(x + 2, y + h, w, 4);

    // Desk body
    ctx.fillStyle = isChair ? '#5c2618' : '#334155';
    ctx.fillRect(x, y, w, h);
    ctx.fillStyle = isChair ? '#853924' : '#475569';
    ctx.fillRect(x + 2, y + 2, w - 4, h - 5);

    // Monitor
    const mx = x + (isChair ? 14 : 9);
    const my = y - 6;
    ctx.fillStyle = '#0f172a';
    ctx.fillRect(mx, my, isChair ? 28 : 20, 13);
    ctx.fillStyle = '#1e293b';
    ctx.fillRect(mx + 1, my + 1, isChair ? 26 : 18, 10);

    // Animated screen chart bars
    const tick = Math.floor(timeSec * 3);
    ctx.fillStyle = def.accent;
    const bars = isChair ? 6 : 4;
    for (let i = 0; i < bars; i += 1) {
      const bh = 2 + ((tick + i * 3 + def.deskX) % 6);
      ctx.fillRect(mx + 3 + i * 4, my + 10 - bh, 2, bh);
    }

    // Keyboard & accent desk nameplate
    ctx.fillStyle = '#94a3b8';
    ctx.fillRect(mx + 3, y + 8, isChair ? 18 : 12, 3);
    ctx.fillStyle = def.accent;
    ctx.fillRect(x + 3, y + h - 3, w - 6, 2);

    // Gold lamp on Chair desk
    if (isChair) {
      ctx.fillStyle = '#fbbf24';
      ctx.fillRect(x + 4, y + 2, 5, 4);
      ctx.fillStyle = '#fde047';
      ctx.fillRect(x + 3, y - 1, 7, 3);
    }
  }

  function drawSpeechBubble(ctx, x, y, text, accent) {
    const S = CANVAS_RENDER_SCALE;
    ctx.font = '700 13px -apple-system, BlinkMacSystemFont, "Segoe UI", "Malgun Gothic", sans-serif';
    const label = String(text || '');
    const metrics = ctx.measureText(label);
    const maxBw = 360;
    const bw = Math.min(maxBw, Math.max(108, Math.ceil(metrics.width) + 22));
    const bh = 28;
    let bx = Math.round(x * S - bw / 2);
    let by = Math.round(y * S - 82);
    bx = Math.max(10, Math.min(CANVAS_LOGICAL_W * S - bw - 10, bx));
    by = Math.max(10, by);

    ctx.fillStyle = '#050812';
    ctx.fillRect(bx + 4, by + 4, bw, bh);
    ctx.fillStyle = '#0f172a';
    ctx.fillRect(bx, by, bw, bh);
    ctx.strokeStyle = accent || '#7dd3fc';
    ctx.lineWidth = 2;
    ctx.strokeRect(bx + 1, by + 1, bw - 2, bh - 2);

    const tipX = Math.max(bx + 12, Math.min(bx + bw - 14, Math.round(x * S)));
    ctx.fillStyle = accent || '#7dd3fc';
    ctx.fillRect(tipX - 4, by + bh, 8, 4);
    ctx.fillRect(tipX - 2, by + bh + 4, 4, 2);

    ctx.fillStyle = '#f8fafc';
    ctx.textBaseline = 'middle';
    let drawText = label;
    while (ctx.measureText(drawText).width > bw - 18 && drawText.length > 4) {
      drawText = drawText.slice(0, -2) + '…';
    }
    ctx.fillText(drawText, bx + 10, by + bh / 2 + 1);
  }

  function drawNpcNamePill(ctx, actor, isHover) {
    const S = CANVAS_RENDER_SCALE;
    ctx.font = '700 12px -apple-system, BlinkMacSystemFont, "Segoe UI", "Malgun Gothic", sans-serif';
    const tw = Math.ceil(ctx.measureText(actor.shortLabel).width) + 12;
    const th = 18;
    const nx = Math.round(actor.x * S - tw / 2);
    const ny = Math.round((actor.y + 3) * S);
    ctx.fillStyle = isHover ? '#fde047' : 'rgba(9, 14, 29, 0.9)';
    ctx.fillRect(nx, ny, tw, th);
    ctx.strokeStyle = isHover ? '#fef08a' : 'rgba(71, 85, 105, 0.65)';
    ctx.lineWidth = 1;
    ctx.strokeRect(nx + 0.5, ny + 0.5, tw - 1, th - 1);
    ctx.fillStyle = isHover ? '#0f172a' : actor.accent;
    ctx.textBaseline = 'middle';
    ctx.fillText(actor.shortLabel, nx + 6, ny + th / 2 + 0.5);
  }

  function mountPixelOffice(dashData, onSelectNpc) {
    if (typeof document === 'undefined') return null;
    const canvas = document.getElementById('pixel-lab-canvas');
    if (!canvas || typeof canvas.getContext !== 'function') return null;
    const ctx = canvas.getContext('2d');
    if (!ctx) return null;

    const ticker = extractKoreaStockTicker(dashData);
    const mode = inferPixelMarketMode(dashData);
    const actors = createNpcActors(dashData);
    const hintEl = document.getElementById('px-hover-hint');
    const motionBtn = document.getElementById('px-btn-motion');

    let hoveredId = null;
    let manualPaused = false;
    const mq = typeof window !== 'undefined' && window.matchMedia
      ? window.matchMedia('(prefers-reduced-motion: reduce)')
      : null;
    let systemReduced = Boolean(mq && mq.matches);

    const isReduced = () => systemReduced || manualPaused;

    function syncMotionButton() {
      if (!motionBtn) return;
      const paused = isReduced();
      motionBtn.setAttribute('aria-pressed', paused ? 'true' : 'false');
      motionBtn.textContent = paused ? '애니메이션 재생' : '애니메이션 일시정지';
    }
    syncMotionButton();

    if (motionBtn) {
      motionBtn.addEventListener('click', () => {
        const next = nextMotionToggleState(systemReduced, manualPaused);
        systemReduced = next.systemReduced;
        manualPaused = next.manualPaused;
        syncMotionButton();
      });
    }

    // Build accessible roster bar below canvas
    const rosterEl = document.getElementById('pixel-roster');
    const rosterButtons = new Map();
    if (rosterEl) {
      rosterEl.innerHTML = '';
      for (const a of actors) {
        const btn = document.createElement('button');
        btn.type = 'button';
        btn.className = 'px-roster-btn';
        btn.dataset.agentId = a.id;
        btn.setAttribute('aria-label', `${a.roleLabel} 의견 팝업 열기`);

        const av = document.createElement('canvas');
        av.width = 24;
        av.height = 24;
        av.className = 'px-roster-avatar';
        av.setAttribute('aria-hidden', 'true');
        drawNpcPortrait(av, a.id);

        const meta = document.createElement('span');
        meta.className = 'px-roster-meta';
        meta.innerHTML = `<span class="px-roster-name">${pxEscapeHtml(a.shortLabel)}</span><span class="px-roster-sub">${pxEscapeHtml(a.confidence !== '-' ? a.confidence : a.deskLabel)}</span>`;

        btn.appendChild(av);
        btn.appendChild(meta);

        btn.addEventListener('mouseenter', () => {
          hoveredId = a.id;
          updateHoverUi(a);
        });
        btn.addEventListener('mouseleave', () => {
          if (hoveredId === a.id) {
            hoveredId = null;
            updateHoverUi(null);
          }
        });
        btn.addEventListener('focus', () => {
          hoveredId = a.id;
          updateHoverUi(a);
        });
        btn.addEventListener('blur', () => {
          if (hoveredId === a.id) {
            hoveredId = null;
            updateHoverUi(null);
          }
        });
        btn.addEventListener('click', () => {
          if (typeof onSelectNpc === 'function') onSelectNpc(a.id, btn);
        });

        rosterEl.appendChild(btn);
        rosterButtons.set(a.id, btn);
      }
    }

    function updateHoverUi(actor) {
      for (const [id, btn] of rosterButtons.entries()) {
        btn.classList.toggle('is-active', Boolean(actor && actor.id === id));
      }
      canvas.style.cursor = actor ? 'pointer' : 'default';
      if (hintEl) {
        hintEl.textContent = actor
          ? `${actor.roleLabel} · 클릭하여 의견 보기 (${actor.shortBubble})`
          : 'NPC를 클릭해 담당자 의견을 확인하세요';
      }
    }

    canvas.addEventListener('pointermove', ev => {
      const pos = clientToLogical(ev.clientX, ev.clientY, canvas.getBoundingClientRect());
      const hit = hitTestNpc(actors, pos.x, pos.y);
      const nextId = hit ? hit.id : null;
      if (nextId !== hoveredId) {
        hoveredId = nextId;
        updateHoverUi(hit);
      }
    });

    canvas.addEventListener('pointerleave', () => {
      hoveredId = null;
      updateHoverUi(null);
    });

    canvas.addEventListener('click', ev => {
      const pos = clientToLogical(ev.clientX, ev.clientY, canvas.getBoundingClientRect());
      const hit = hitTestNpc(actors, pos.x, pos.y);
      if (hit && typeof onSelectNpc === 'function') {
        onSelectNpc(hit.id, canvas);
      }
    });

    let rafId = null;
    let lastTs = 0;
    let elapsed = 0;

    function renderFrame(ts) {
      rafId = requestAnimationFrame(renderFrame);
      if (document.hidden || document.body.classList.contains('px-mode-dashboard')) {
        lastTs = ts;
        return;
      }
      const dt = lastTs ? Math.min(0.1, (ts - lastTs) / 1000) : 0.016;
      lastTs = ts;
      if (!isReduced()) elapsed += dt;

      stepNpcActors(actors, dt, isReduced());

      ctx.imageSmoothingEnabled = false;
      ctx.clearRect(0, 0, CANVAS_LOGICAL_W * CANVAS_RENDER_SCALE, CANVAS_LOGICAL_H * CANVAS_RENDER_SCALE);

      // 2x crisp pixel-art pass
      ctx.save();
      ctx.scale(CANVAS_RENDER_SCALE, CANVAS_RENDER_SCALE);
      drawOfficeBackground(ctx, ticker, mode, elapsed);

      const drawables = [];
      for (const def of AGENT_DEFS) {
        drawables.push({ sortY: def.deskY + 14, kind: 'desk', def });
      }
      for (const a of actors) {
        drawables.push({ sortY: a.y, kind: 'npc', actor: a });
      }
      drawables.sort((a, b) => a.sortY - b.sortY);

      for (const item of drawables) {
        if (item.kind === 'desk') {
          drawDesk(ctx, item.def, elapsed);
        } else {
          const a = item.actor;
          const isHover = hoveredId === a.id;
          if (isHover) {
            ctx.strokeStyle = '#fde047';
            ctx.lineWidth = 1;
            ctx.strokeRect(Math.round(a.x - 11) + 0.5, Math.round(a.y - 25) + 0.5, 22, 28);
          }
          drawPixelChar(ctx, a.x, a.y, a.look, a.state, a.animPhase, a.id === 'chair', 1);
        }
      }
      ctx.restore();

      // Native 2x (960x576) crisp Korean labels & speech bubbles
      const sortedActors = actors.slice().sort((a, b) => a.y - b.y);
      for (const a of sortedActors) {
        drawNpcNamePill(ctx, a, hoveredId === a.id);
      }

      const activeBubbleActor = hoveredId
        ? actors.find(a => a.id === hoveredId)
        : actors[Math.floor(elapsed / 4.5) % actors.length];
      if (activeBubbleActor) {
        drawSpeechBubble(ctx, activeBubbleActor.x, activeBubbleActor.y, activeBubbleActor.shortBubble, activeBubbleActor.accent);
      }
    }

    rafId = requestAnimationFrame(renderFrame);

    return {
      highlightAgent(id) {
        hoveredId = id || null;
        updateHoverUi(actors.find(a => a.id === hoveredId) || null);
      },
      setReducedMotion(flag) {
        manualPaused = Boolean(flag);
        syncMotionButton();
      },
      destroy() {
        if (rafId != null) cancelAnimationFrame(rafId);
      },
    };
  }

  function activateDashboardTab(tabName) {
    if (typeof document === 'undefined' || !tabName) return;
    const normalized = ['greed-pot', 'research-radar'].includes(tabName) ? 'future-economy' : tabName;
    const btn = document.querySelector(`.tab-btn[data-tab="${normalized}"]`);
    if (btn) {
      btn.click();
    }
  }

  function setViewMode(mode, options) {
    if (typeof document === 'undefined') return;
    const opts = options || {};
    const targetMode = mode === 'dashboard' ? 'dashboard' : 'lab';
    const isDash = targetMode === 'dashboard';

    document.body.classList.toggle('px-mode-dashboard', isDash);
    document.body.classList.toggle('px-mode-lab', !isDash);

    const labRoot = document.getElementById('pixel-lab-root');
    const dashShell = document.getElementById('dashboard-app-shell');
    const returnBar = document.getElementById('pixel-return-bar');

    if (labRoot) labRoot.hidden = isDash;
    if (dashShell) dashShell.hidden = !isDash;
    if (returnBar) returnBar.hidden = !isDash;

    if (isDash && opts.tab) {
      activateDashboardTab(opts.tab);
    }

    if (opts.updateHash !== false && typeof history !== 'undefined' && history.replaceState) {
      const nextHash = isDash ? '#' + (opts.tab || 'dashboard') : '#lab';
      if (typeof location === 'undefined' || location.hash !== nextHash) {
        history.replaceState(null, '', nextHash);
      }
    }

    if (isDash && typeof window !== 'undefined') {
      const fireResize = () => window.dispatchEvent(new Event('resize'));
      if (typeof requestAnimationFrame === 'function') {
        requestAnimationFrame(fireResize);
      } else {
        fireResize();
      }
    }
  }

  function buildAgentModalHtml(profile) {
    const p = profile || {};
    const claims = Array.isArray(p.claims) ? p.claims : [];
    const claimsHtml = claims.length
      ? `<div class="px-card"><h3 class="px-card-title">핵심 근거</h3><ul class="px-claim-list">${claims
          .map(c => `<li>${pxEscapeHtml(c)}</li>`)
          .join('')}</ul></div>`
      : '';
    const debateHtml = p.debateSummary
      ? `<div class="px-card"><h3 class="px-card-title">최근 위원회 발언</h3><p class="px-comment-text">${pxEscapeHtml(
          p.debateSummary
        )}</p></div>`
      : '';
    return `
      <div class="px-card">
        <h3 class="px-card-title">오늘의 담당자 의견</h3>
        <p class="px-comment-text">${pxEscapeHtml(p.comment || '오늘 등록된 담당자 의견이 아직 없습니다.')}</p>
      </div>
      ${claimsHtml}
      ${debateHtml}
    `;
  }

  function buildChairModalHtml(report, mdRenderer) {
    const r = report || {};
    const keyPoints = Array.isArray(r.keyPoints) ? r.keyPoints : [];
    const opsGuidance = Array.isArray(r.opsGuidance) ? r.opsGuidance : [];
    const renderer = typeof mdRenderer === 'function'
      ? mdRenderer
      : (typeof markdownToHtml === 'function' ? markdownToHtml : (s => `<p class="px-comment-text">${pxEscapeHtml(s)}</p>`));

    const kpHtml = keyPoints.length
      ? `<div class="px-card"><h3 class="px-card-title">핵심 포인트</h3><ul class="px-claim-list">${keyPoints
          .map(k => `<li>${pxEscapeHtml(k)}</li>`)
          .join('')}</ul></div>`
      : '';

    const opsHtml = opsGuidance.length
      ? `<div class="px-card"><h3 class="px-card-title">운영 가이드</h3><ul class="px-claim-list">${opsGuidance
          .map(o => `<li>${o.level ? `<strong>[${pxEscapeHtml(o.level)}]</strong> ` : ''}${pxEscapeHtml(o.text)}</li>`)
          .join('')}</ul></div>`
      : '';

    const narrativeHtml = r.narrative
      ? `<div class="px-card"><h3 class="px-card-title">의장 심층 분석 (AI)</h3><div class="md-report">${renderer(
          r.narrative
        )}</div></div>`
      : `<div class="px-card"><h3 class="px-card-title">의장 심층 분석 (AI)</h3><p class="px-comment-text">표시할 의장 심층 분석이 없습니다. 다음 Daily 실행 후 다시 확인하세요.</p></div>`;

    return `
      <div class="px-card">
        <h3 class="px-card-title">위원회 합의 (Consensus)</h3>
        <p class="px-comment-text">${pxEscapeHtml(r.consensus || '등록된 위원회 합의가 없습니다.')}</p>
      </div>
      ${kpHtml}
      ${opsHtml}
      ${narrativeHtml}
    `;
  }

  let _modalDashData = {};
  let _modalOpener = null;
  let _modalKeyHandler = null;

  function getModalFocusables(modalEl) {
    return Array.from(
      modalEl.querySelectorAll('button:not([disabled]), [href], input:not([disabled]), select:not([disabled]), textarea:not([disabled]), [tabindex]:not([tabindex="-1"])')
    ).filter(el => el.offsetParent !== null);
  }

  function closePixelModal() {
    if (typeof document === 'undefined') return;
    const modal = document.getElementById('pixel-modal');
    if (!modal || modal.hidden) return;
    modal.hidden = true;
    if (_modalKeyHandler) {
      document.removeEventListener('keydown', _modalKeyHandler);
      _modalKeyHandler = null;
    }
    const opener = _modalOpener;
    _modalOpener = null;
    if (opener && typeof opener.focus === 'function' && document.contains(opener)) {
      opener.focus();
    }
  }

  function presentModal(openerEl) {
    if (typeof document === 'undefined') return;
    const modal = document.getElementById('pixel-modal');
    if (!modal) return;
    if (!_modalOpener) {
      _modalOpener = openerEl || document.activeElement;
    }
    modal.hidden = false;

    const closeBtn = document.getElementById('px-modal-close');
    if (closeBtn) closeBtn.focus();

    if (_modalKeyHandler) document.removeEventListener('keydown', _modalKeyHandler);
    _modalKeyHandler = ev => {
      if (ev.key === 'Escape') {
        ev.preventDefault();
        closePixelModal();
        return;
      }
      if (ev.key === 'Tab') {
        const focusables = getModalFocusables(modal);
        if (!focusables.length) return;
        const first = focusables[0];
        const last = focusables[focusables.length - 1];
        if (ev.shiftKey && document.activeElement === first) {
          ev.preventDefault();
          last.focus();
        } else if (!ev.shiftKey && document.activeElement === last) {
          ev.preventDefault();
          first.focus();
        }
      }
    };
    document.addEventListener('keydown', _modalKeyHandler);
  }

  function openChairModal(openerEl) {
    if (typeof document === 'undefined') return;
    const report = extractChairReport(_modalDashData);
    const portrait = document.getElementById('px-modal-portrait');
    const titleEl = document.getElementById('px-modal-title');
    const badgesEl = document.getElementById('px-modal-badges');
    const bodyEl = document.getElementById('px-modal-body');
    const actionsEl = document.getElementById('px-modal-actions');

    if (portrait) drawNpcPortrait(portrait, 'chair');
    if (titleEl) titleEl.textContent = '의장보고서 (AI 분석)';
    if (badgesEl) {
      badgesEl.innerHTML = [
        `<span class="px-badge">기준일 ${pxEscapeHtml(report.marketDate)}</span>`,
        `<span class="px-badge ${pxEscapeHtml(report.statusCls)}">${pxEscapeHtml(report.statusLabel)}</span>`,
        `<span class="px-mode-badge ${pxEscapeHtml(report.mode.cls)}">${pxEscapeHtml(report.mode.label)}</span>`,
      ].join('');
    }
    if (bodyEl) {
      bodyEl.innerHTML = buildChairModalHtml(report);
      bodyEl.scrollTop = 0;
    }
    if (actionsEl) {
      actionsEl.innerHTML = `
        <div class="px-footer-group">
          <button type="button" class="px-btn px-btn-sm" data-px-agent="risk">담당자 의견 둘러보기</button>
        </div>
        <div class="px-footer-group">
          <button type="button" class="px-btn px-btn-sm" data-px-dash-tab="market">대시보드 시장 분석</button>
          <button type="button" class="px-btn px-btn-primary px-btn-sm" data-px-dash-tab="strategy-v2">AI 위원회 탭 열기</button>
        </div>
      `;
    }
    presentModal(openerEl);
  }

  function openAgentModal(agentId, openerEl) {
    if (typeof document === 'undefined') return;
    if (agentId === 'chair') {
      openChairModal(openerEl);
      return;
    }

    const staffIds = AGENT_DEFS.filter(a => a.id !== 'chair').map(a => a.id);
    const idx = staffIds.indexOf(agentId);
    const prevId = staffIds[(idx - 1 + staffIds.length) % staffIds.length];
    const nextId = staffIds[(idx + 1) % staffIds.length];

    const profile = extractAgentProfile(_modalDashData, agentId);
    const portrait = document.getElementById('px-modal-portrait');
    const titleEl = document.getElementById('px-modal-title');
    const badgesEl = document.getElementById('px-modal-badges');
    const bodyEl = document.getElementById('px-modal-body');
    const actionsEl = document.getElementById('px-modal-actions');

    if (portrait) drawNpcPortrait(portrait, profile.id);
    if (titleEl) titleEl.textContent = profile.ownerLabel;
    if (badgesEl) {
      badgesEl.innerHTML = [
        `<span class="px-badge">기준일 ${pxEscapeHtml(profile.marketDate)}</span>`,
        `<span class="px-badge ${profile.hasData ? 'ok' : 'warn'}">신뢰도 ${pxEscapeHtml(profile.confidence)}</span>`,
      ].join('');
    }
    if (bodyEl) {
      bodyEl.innerHTML = buildAgentModalHtml(profile);
      bodyEl.scrollTop = 0;
    }
    if (actionsEl) {
      actionsEl.innerHTML = `
        <div class="px-footer-group">
          <button type="button" class="px-btn px-btn-sm" data-px-agent="${pxEscapeHtml(prevId)}">◀ 이전 담당자</button>
          <button type="button" class="px-btn px-btn-sm" data-px-agent="${pxEscapeHtml(nextId)}">다음 담당자 ▶</button>
        </div>
        <div class="px-footer-group">
          <button type="button" class="px-btn px-btn-amber px-btn-sm" data-px-chair="1">의장보고서</button>
          <button type="button" class="px-btn px-btn-primary px-btn-sm" data-px-dash-tab="strategy-v2">위원회 탭에서 보기</button>
        </div>
      `;
    }
    presentModal(openerEl);
  }

  function initPixelLab(dashData) {
    if (typeof document === 'undefined') return;
    const data = dashData && typeof dashData === 'object' ? dashData : {};
    _modalDashData = data;
    renderPixelHud(data);

    const initialMode = resolveInitialView(typeof location !== 'undefined' ? location.hash : '');
    setViewMode(initialMode, { updateHash: false });

    mountPixelOffice(data, (agentId, opener) => {
      openAgentModal(agentId, opener);
    });

    const btnChair = document.getElementById('px-btn-chair-report');
    if (btnChair) {
      btnChair.addEventListener('click', () => openChairModal(btnChair));
    }

    const btnReturnChair = document.getElementById('px-return-chair');
    if (btnReturnChair) {
      btnReturnChair.addEventListener('click', () => openChairModal(btnReturnChair));
    }

    const modal = document.getElementById('pixel-modal');
    if (modal) {
      modal.addEventListener('click', ev => {
        if (ev.target === modal) {
          closePixelModal();
          return;
        }
        const agentBtn = ev.target.closest('[data-px-agent]');
        if (agentBtn) {
          openAgentModal(agentBtn.getAttribute('data-px-agent'));
          return;
        }
        const chairBtn = ev.target.closest('[data-px-chair]');
        if (chairBtn) {
          openChairModal();
          return;
        }
        const tabBtn = ev.target.closest('[data-px-dash-tab]');
        if (tabBtn) {
          const targetTab = tabBtn.getAttribute('data-px-dash-tab');
          closePixelModal();
          setViewMode('dashboard', { tab: targetTab, updateHash: true });
        }
      });
    }

    const btnModalClose = document.getElementById('px-modal-close');
    if (btnModalClose) {
      btnModalClose.addEventListener('click', closePixelModal);
    }

    const btnGotoDash = document.getElementById('px-btn-goto-dashboard');
    if (btnGotoDash) {
      btnGotoDash.addEventListener('click', () => {
        closePixelModal();
        setViewMode('dashboard', { updateHash: true });
      });
    }

    const btnReturnLab = document.getElementById('px-btn-return-lab');
    if (btnReturnLab) {
      btnReturnLab.addEventListener('click', () => {
        closePixelModal();
        setViewMode('lab', { updateHash: true });
      });
    }

    if (typeof window !== 'undefined') {
      window.addEventListener('hashchange', () => {
        const nextMode = resolveInitialView(location.hash);
        const h = normalizeHash(location.hash);
        setViewMode(nextMode, {
          tab: DASHBOARD_TAB_HASHES.includes(h) ? h : undefined,
          updateHash: false,
        });
      });
    }
  }

  const api = {
    CANVAS_LOGICAL_W,
    CANVAS_LOGICAL_H,
    CANVAS_RENDER_SCALE,
    DASHBOARD_TAB_HASHES,
    AGENT_DEFS,
    pxEscapeHtml,
    isDashboardHash,
    resolveInitialView,
    nextMotionToggleState,
    extractKoreaStockTicker,
    inferPixelMarketMode,
    extractChairReport,
    extractAgentProfile,
    renderPixelHud,
    clientToLogical,
    createNpcActors,
    stepNpcActors,
    hitTestNpc,
    drawNpcPortrait,
    mountPixelOffice,
    buildAgentModalHtml,
    buildChairModalHtml,
    openAgentModal,
    openChairModal,
    closePixelModal,
    activateDashboardTab,
    setViewMode,
    initPixelLab,
  };

  if (typeof module !== 'undefined' && module.exports) {
    module.exports = api;
  }
  if (globalScope) {
    globalScope.PixelLabCore = api;
    globalScope.initPixelLab = initPixelLab;
  }
})(typeof window !== 'undefined' ? window : globalThis);
