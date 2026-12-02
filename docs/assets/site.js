'use strict';

(function () {
  const esc = (s) =>
    String(s ?? '')
      .replace(/&/g, '&amp;')
      .replace(/</g, '&lt;')
      .replace(/>/g, '&gt;')
      .replace(/"/g, '&quot;')
      .replace(/'/g, '&#39;');

  // 1. Scroll progress bar & active nav link
  const progBar = document.querySelector('.nav-prog');
  const navLinks = [...document.querySelectorAll('.nav-links a[href^="#"]')];
  const sections = navLinks
    .map((a) => document.querySelector(a.getAttribute('href')))
    .filter(Boolean);

  function onScroll() {
    if (progBar) {
      const doc = document.documentElement;
      const max = doc.scrollHeight - doc.clientHeight;
      const pct = max > 0 ? Math.min(100, Math.max(0, (window.scrollY / max) * 100)) : 0;
      progBar.style.width = `${pct.toFixed(1)}%`;
    }
    if (!sections.length) return;
    const y = window.scrollY + 120;
    let current = sections[0]?.id || '';
    for (const sec of sections) {
      if (!sec.hidden && sec.offsetTop <= y) current = sec.id;
    }
    for (const a of navLinks) {
      a.classList.toggle('active', a.getAttribute('href') === `#${current}`);
    }
  }
  window.addEventListener('scroll', onScroll, { passive: true });
  onScroll();

  // 2. Single-frame Figure Switcher & Lightbox (index.html)
  const figTabs = [...document.querySelectorAll('[data-fig-tab]')];
  const activeImg = document.querySelector('#active-fig-img');
  const activeWebp = document.querySelector('#active-fig-webp');
  const activeLink = document.querySelector('#active-fig-link');
  const activeCap = document.querySelector('#active-fig-cap');
  const activePdf = document.querySelector('#active-fig-pdf');
  const activeZoom = document.querySelector('#active-fig-zoom');

  const lightbox = document.querySelector('#fig-lightbox');
  const lbImg = document.querySelector('#lb-img');
  const lbTitle = document.querySelector('#lb-title');
  const lbCap = document.querySelector('#lb-cap');
  const lbPdf = document.querySelector('#lb-pdf');
  const lbClose = document.querySelector('#lb-close');
  const lbPrev = document.querySelector('#lb-prev');
  const lbNext = document.querySelector('#lb-next');

  let activeFigIndex = 0;
  let lightboxTrigger = null;
  let previousOverflow = '';
  const backgroundElements = lightbox
    ? [...document.body.children].filter((el) => el !== lightbox && el.tagName !== 'SCRIPT')
    : [];
  let previousInert = [];
  figTabs[0]?.closest('[role="tablist"]')?.setAttribute('role', 'group');

  function setActiveFigure(index) {
    if (!figTabs.length || !activeImg) return;
    activeFigIndex = (index + figTabs.length) % figTabs.length;
    const tab = figTabs[activeFigIndex];
    figTabs.forEach((t) => {
      t.classList.toggle('active', t === tab);
      t.setAttribute('aria-pressed', String(t === tab));
    });

    const { figNum, figSrc, figWebp, figPdf, figCap, figW, figH } = tab.dataset;
    activeImg.src = figSrc;
    activeImg.alt = figCap;
    if (figW && figH) {
      activeImg.width = Number(figW);
      activeImg.height = Number(figH);
    }
    if (activeWebp && figWebp) activeWebp.srcset = figWebp;
    if (activeLink) {
      activeLink.href = figSrc;
      activeLink.setAttribute('aria-label', `Inspect Figure ${figNum}`);
    }
    if (activePdf) activePdf.href = figPdf;
    if (activeCap) {
      const m = figCap.match(/^(Figure\s+\d+\s*\([^)]+\)\.)\s*(.*)$/);
      activeCap.innerHTML = m
        ? `<strong>${esc(m[1])}</strong> ${esc(m[2])}`
        : esc(figCap);
    }
  }

  function openLightbox(index) {
    if (!figTabs.length || !lightbox) return;
    const targetIdx = typeof index === 'number' ? index : activeFigIndex;
    setActiveFigure(targetIdx);
    const tab = figTabs[activeFigIndex];
    lbImg.src = tab.dataset.figSrc;
    lbImg.alt = tab.dataset.figCap;
    lbTitle.textContent = `Figure ${tab.dataset.figNum} of ${figTabs.length}`;
    lbCap.textContent = tab.dataset.figCap;
    lbPdf.href = tab.dataset.figPdf;
    if (lightbox.hidden) {
      lightboxTrigger = document.activeElement;
      previousOverflow = document.body.style.overflow;
      previousInert = backgroundElements.map((el) => el.inert);
      backgroundElements.forEach((el) => { el.inert = true; });
      lightbox.hidden = false;
      document.body.style.overflow = 'hidden';
      lbClose.focus();
    }
  }

  function closeLightbox() {
    if (!lightbox || lightbox.hidden) return;
    lightbox.hidden = true;
    document.body.style.overflow = previousOverflow;
    backgroundElements.forEach((el, i) => { el.inert = previousInert[i]; });
    lightboxTrigger?.focus();
  }

  figTabs.forEach((tab, idx) => {
    tab.addEventListener('click', () => setActiveFigure(idx));
  });
  activeLink?.addEventListener('click', (e) => {
    e.preventDefault();
    openLightbox(activeFigIndex);
  });
  activeZoom?.addEventListener('click', () => openLightbox(activeFigIndex));
  lbClose?.addEventListener('click', closeLightbox);
  lbPrev?.addEventListener('click', () => openLightbox(activeFigIndex - 1));
  lbNext?.addEventListener('click', () => openLightbox(activeFigIndex + 1));
  lightbox?.addEventListener('click', (e) => {
    if (e.target === lightbox) closeLightbox();
  });
  document.addEventListener('keydown', (e) => {
    if (!lightbox || lightbox.hidden) return;
    if (e.key === 'Escape') {
      e.preventDefault();
      closeLightbox();
    }
    if (e.key === 'Tab') {
      const controls = [...lightbox.querySelectorAll('button, a[href]')].filter((el) => !el.disabled && !el.hidden);
      const first = controls[0];
      const last = controls[controls.length - 1];
      if (e.shiftKey && document.activeElement === first) {
        e.preventDefault();
        last?.focus();
      } else if (!e.shiftKey && document.activeElement === last) {
        e.preventDefault();
        first?.focus();
      }
    }
    if (e.key === 'ArrowLeft') openLightbox(activeFigIndex - 1);
    if (e.key === 'ArrowRight') openLightbox(activeFigIndex + 1);
  });

  // 3. BibTeX copy
  const copyBtn = document.querySelector('[data-copy]');
  const copyStatus = document.querySelector('#copy-status');
  if (copyBtn) {
    const target = document.querySelector(copyBtn.dataset.copy);
    copyBtn.addEventListener('click', async () => {
      try {
        await navigator.clipboard.writeText(target.textContent);
        copyStatus.textContent = 'Copied to clipboard.';
      } catch {
        const range = document.createRange();
        range.selectNodeContents(target);
        window.getSelection().removeAllRanges();
        window.getSelection().addRange(range);
        copyStatus.textContent = 'Selected. Press Ctrl/Cmd+C.';
      }
      setTimeout(() => {
        if (copyStatus) copyStatus.textContent = '';
      }, 2800);
    });
  }

  // 4. Keep workspace panels in step with deep links and browser history.
  const portalTabs = [...document.querySelectorAll('[data-portal-tab]')];
  const portalPanels = [...document.querySelectorAll('[data-portal-panel]')];
  const benchTabs = [...document.querySelectorAll('[data-bench-tab]')];
  const benchPanels = [...document.querySelectorAll('[data-bench-panel]')];

  function setBenchmarkTab(name) {
    benchTabs.forEach((tab) => {
      const selected = tab.dataset.benchTab === name;
      tab.classList.toggle('active', selected);
      tab.setAttribute('aria-pressed', String(selected));
    });
    benchPanels.forEach((panel) => { panel.hidden = panel.dataset.benchPanel !== name; });
  }

  function setPortalTab(name) {
    if (!portalTabs.length) return;
    portalTabs.forEach((tab) => {
      const selected = tab.dataset.portalTab === name;
      tab.classList.toggle('active', selected);
      tab.setAttribute('aria-pressed', String(selected));
    });
    portalPanels.forEach((panel) => { panel.hidden = panel.dataset.portalPanel !== name; });
    navLinks.forEach((link) => link.classList.toggle('active', link.getAttribute('href') === `#${name}`));
  }

  function syncWorkspace() {
    const hash = window.location.hash.slice(1);
    const isBenchmark = ['benchmarks', 'robotwin', 'robodojo'].includes(hash);
    setPortalTab(isBenchmark ? 'benchmarks' : 'evidence');
    if (hash === 'robotwin' || hash === 'robodojo') setBenchmarkTab(hash);
  }

  portalTabs.forEach((tab) => {
    tab.addEventListener('click', () => {
      setPortalTab(tab.dataset.portalTab);
      window.location.hash = tab.dataset.portalTab;
    });
  });
  benchTabs.forEach((tab) => {
    tab.addEventListener('click', () => {
      setBenchmarkTab(tab.dataset.benchTab);
      window.location.hash = tab.dataset.benchTab;
    });
  });
  navLinks.forEach((link) => {
    if (portalTabs.length) {
      link.addEventListener('click', () => setPortalTab(link.getAttribute('href').slice(1)));
    }
  });
  window.addEventListener('hashchange', syncWorkspace);
  window.addEventListener('popstate', syncWorkspace);
  setBenchmarkTab('robotwin');
  syncWorkspace();

  // 5. A failed dataset should leave the other workspace usable.
  async function loadJson(path) {
    const response = await fetch(path);
    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    return response.json();
  }

  function showDataError(selectors, name, error) {
    document.querySelectorAll(selectors).forEach((el) => {
      el.innerHTML = `<p role="alert">${esc(name)} could not be loaded (${esc(error.message)}). <a href="${esc(window.location.pathname + window.location.search)}">Reload this page</a> or <a href="assets/Evidence-companion.zip">download the evidence archive</a>.</p>`;
    });
  }

  async function initData() {
    const jobs = [];
    if (document.querySelector('#cov-rows, #comp-list')) {
      jobs.push(loadJson('assets/data/evidence.json')
        .then(initCoverageAndExplorer)
        .catch((error) => showDataError('#cov-rows, #comp-list, #cov-total-note, #exp-count', 'Evidence data', error)));
    }
    if (document.querySelector('#rt-list')) {
      jobs.push(loadJson('assets/data/benchmarks.json')
        .then(initBenchmarks)
        .catch((error) => showDataError('#rt-list, #rd-capability-bars, #rd-policy-grid', 'Benchmark data', error)));
    }
    await Promise.all(jobs);
  }

  function initCoverageAndExplorer(evidence) {
    const covRowsEl = document.querySelector('#cov-rows');
    const covTotalEl = document.querySelector('#cov-total-note');
    const isHomeMode = Boolean(document.querySelector('[data-cov-mode-root="home"]'));
    const modeBtns = [...document.querySelectorAll('[data-cov-mode]')];
    let strictMode = new URLSearchParams(window.location.search).get('strict') === '1';

    const searchEl = document.querySelector('#exp-search');
    const dirEl = document.querySelector('#exp-direction');
    const execOnlyEl = document.querySelector('#exp-exec-only');
    const compOnlyEl = document.querySelector('#exp-comp-only');
    const strictOnlyEl = document.querySelector('#exp-strict-only');
    const useTabs = [...document.querySelectorAll('#use-tabs [data-use]')];
    const countEl = document.querySelector('#exp-count');
    const listEl = document.querySelector('#comp-list');
    const toggleAllBtn = document.querySelector('#exp-toggle-all');
    const resetBtn = document.querySelector('#exp-reset');

    const params = new URLSearchParams(window.location.search);
    const validUses = new Set(['all', 'train', 'generate', 'plan', 'representation', 'assess', 'execute']);
    const initialUse = validUses.has(params.get('use')) ? params.get('use') : 'all';
    const initialStrict = params.get('strict') === '1';

    const state = {
      use: initialUse,
      query: params.get('q') || '',
      direction: ['improves', 'mixed', 'no_change', 'worsens', 'unclear'].includes(params.get('direction')) ? params.get('direction') : 'all',
      execOnly: params.get('exec') === '1',
      compOnly: initialStrict || params.get('component') === '1',
      strictOnly: initialStrict,
      showAll: false,
      expandedId: null,
    };

    function syncFilterControls() {
      if (searchEl) searchEl.value = state.query;
      if (dirEl) dirEl.value = state.direction;
      if (execOnlyEl) execOnlyEl.checked = state.execOnly;
      if (compOnlyEl) compOnlyEl.checked = state.compOnly;
      if (strictOnlyEl) strictOnlyEl.checked = state.strictOnly;
      syncUseTabs();
    }

    function syncFilterUrl() {
      const url = new URL(window.location.href);
      for (const key of ['use', 'q', 'direction', 'exec', 'component', 'strict']) url.searchParams.delete(key);
      if (state.use !== 'all') url.searchParams.set('use', state.use);
      if (state.query) url.searchParams.set('q', state.query);
      if (state.direction !== 'all') url.searchParams.set('direction', state.direction);
      if (state.execOnly) url.searchParams.set('exec', '1');
      if (state.compOnly) url.searchParams.set('component', '1');
      if (state.strictOnly) url.searchParams.set('strict', '1');
      history.replaceState(null, '', url);
    }

    window.addEventListener('popstate', () => {
      const query = new URLSearchParams(window.location.search);
      state.use = validUses.has(query.get('use')) ? query.get('use') : 'all';
      state.query = query.get('q') || '';
      state.direction = ['improves', 'mixed', 'no_change', 'worsens', 'unclear'].includes(query.get('direction')) ? query.get('direction') : 'all';
      state.execOnly = query.get('exec') === '1';
      state.strictOnly = query.get('strict') === '1';
      state.compOnly = state.strictOnly || query.get('component') === '1';
      setCoverageMode(state.strictOnly);
      state.showAll = false;
      state.expandedId = null;
      syncFilterControls();
      renderExplorer();
    });

    function setCoverageMode(excludeBundled) {
      strictMode = excludeBundled;
      modeBtns.forEach((btn) => {
        const selected = (btn.dataset.covMode === 'strict') === strictMode;
        btn.classList.toggle('active', selected);
        btn.setAttribute('aria-pressed', String(selected));
      });
      renderCoverage();
    }

    function renderCoverage() {
      if (!covRowsEl) return;
      const maxPapers = Math.max(...evidence.summary_by_use.map((u) => u.core_papers));
      covRowsEl.innerHTML = evidence.summary_by_use
        .map((row) => {
          const compCount = strictMode ? row.sensitivity_papers : row.component_papers;
          const execPct = ((row.execution_papers / maxPapers) * 100).toFixed(1);
          const compPct = ((compCount / maxPapers) * 100).toFixed(1);
          const corePct = ((row.core_papers / maxPapers) * 100).toFixed(1);
          const bundledDiff = row.component_papers - row.sensitivity_papers;
          const query = new URLSearchParams({ use: row.use_key });
          if (strictMode) query.set('strict', '1');
          const tag = isHomeMode ? 'a' : 'button';
          const target = isHomeMode ? `href="explorer.html?${query.toString()}#explorer"` : 'type="button"';
          const label = `${row.label}: ${row.core_papers} included papers, ${row.execution_papers} with execution outcomes, ${compCount} with component tests${strictMode && bundledDiff ? `, excluding bundled comparisons` : ''}`;
          return `
            <${tag} class="cov-row" ${target} data-jump-use="${esc(row.use_key)}" aria-label="${esc(label)}">
              <div>
                <div class="cov-name">${esc(row.label)}</div>
                <div class="cov-dim">${esc(row.illus_dim)}</div>
              </div>
              <div class="cov-bar-track" aria-hidden="true">
                <div class="cov-bar-core" style="width:${corePct}%"></div>
                <div class="cov-bar-exec" style="width:${execPct}%"></div>
                <div class="cov-bar-comp" style="width:${compPct}%"></div>
              </div>
              <div class="cov-nums">
                <span title="Included papers">${row.core_papers}</span><span title="Execution outcomes">${row.execution_papers}</span><span title="Component tests">${compCount}</span>
              </div>
            </${tag}>
          `;
        })
        .join('');

      if (covTotalEl) {
        const m = evidence.meta;
        const d = m.component_directions || {};
        covTotalEl.innerHTML = isHomeMode
          ? `${strictMode ? m.sensitivity_papers : m.component_papers} of ${m.core_papers} studies include component tests${strictMode ? ' after excluding 5 bundled comparisons' : ''}. Purposive sample; uses overlap. Execution includes simulation and hardware.`
          : strictMode
          ? `Sensitivity check: <b>${m.sensitivity_papers}</b> papers with component tests (removed ${m.bundled_records_omitted} bundled records across 4 studies: NavForesee ×2, NavThinker ×1, DreamAvoid ×1, Aegis-VLA ×1). Action generation 4 → 2; Execution &amp; intervention 4 → 3.`
          : `Full set: <b>${m.core_papers}</b> core papers · <b>${m.execution_papers}</b> execution outcomes · <b>${m.component_papers}</b> component tests (${m.component_records} records: ${d.improves || 0} improve, ${d.mixed || 0} mixed, ${d.no_change || 0} unchanged, ${d.worsens || 0} worsens; ${m.shared_arm_groups || 7} shared-arm groups linked in companion).`;
      }

      covRowsEl.querySelectorAll('[data-jump-use]').forEach((el) => {
        if (isHomeMode) return;
        el.addEventListener('click', () => {
          state.use = el.dataset.jumpUse;
          state.query = '';
          state.direction = 'all';
          state.execOnly = false;
          state.compOnly = strictMode;
          state.strictOnly = strictMode;
          state.showAll = false;
          state.expandedId = null;
          syncFilterControls();
          renderExplorer();
          document.querySelector('#explorer')?.scrollIntoView({ behavior: 'smooth', block: 'start' });
        });
      });
    }

    modeBtns.forEach((btn) => {
      btn.addEventListener('click', () => setCoverageMode(btn.dataset.covMode === 'strict'));
    });

    function syncUseTabs() {
      useTabs.forEach((tab) => {
        const selected = tab.dataset.use === state.use;
        tab.classList.toggle('active', selected);
        tab.setAttribute('aria-pressed', String(selected));
      });
    }

    function renderExplorer() {
      if (!listEl) return;
      syncFilterUrl();
      const q = state.query.trim().toLowerCase().replace(/\br-(\d+)/g, 'r$1');
      const filtered = evidence.comparisons.filter((c) => {
        if (state.use !== 'all' && c.use !== state.use) return false;
        if (state.direction !== 'all' && c.direction !== state.direction) return false;
        if (state.execOnly && !c.downstream) return false;
        if (state.compOnly && !c.specific) return false;
        if (state.strictOnly && (!c.specific || c.bundled_omitted)) return false;
        if (q) {
          const hay = `${c.record_id} ${c.key} ${c.alias || ''} ${c.title} ${c.authors} ${c.use_label} ${c.comparison} ${c.result} ${c.endpoint} ${c.other_changes} ${c.locator} ${c.rationale || ''}`.toLowerCase();
          if (!hay.includes(q)) return false;
        }
        return true;
      });

      const uniquePapers = new Set(filtered.map((c) => c.key)).size;
      if (countEl) {
        countEl.innerHTML = `Showing <strong>${filtered.length}</strong> comparison${filtered.length === 1 ? '' : 's'} across <strong>${uniquePapers}</strong> unique paper${uniquePapers === 1 ? '' : 's'} (corpus: ${evidence.meta.comparisons} / ${evidence.meta.core_papers})`;
      }

      const PAGE_DEFAULT = 12;
      const limit = state.showAll ? filtered.length : PAGE_DEFAULT;
      const visible = filtered.slice(0, limit);

      if (!visible.length) {
        listEl.innerHTML = `<div style="padding:28px;text-align:center;color:var(--ink-mute);">No comparisons match the active filters.</div>`;
      } else {
        listEl.innerHTML = visible
          .map((c) => {
            const isOpen = state.expandedId === c.id;
            const dirClass = `badge-${c.direction}`;
            const dirLabel = c.direction === 'no_change' ? 'no change' : c.direction;
            const compBadge = c.bundled_omitted
              ? `<span class="badge badge-bundled">Bundled (omitted in ${evidence.meta.sensitivity_papers})</span>`
              : c.specific
                ? `<span class="badge badge-comp">Component test</span>`
                : c.downstream
                  ? `<span class="badge badge-use">Execution (coupled)</span>`
                  : `<span class="badge badge-use">Non-execution</span>`;
            const sharedNote =
              c.shared_arms && c.shared_arms.length
                ? `<div class="detail-field" style="grid-column:1/-1;"><b>Shared Experimental Arm${c.shared_arms.length > 1 ? 's' : ''}</b><p>${c.shared_arms
                    .map((s) => `${esc(s.reported_arm)} (${esc(s.relationship)}) — ${esc(s.note)}`)
                    .join(' · ')}</p></div>`
                : '';
            return `
              <div class="comp-item">
                <button type="button" class="comp-summary" data-comp-id="${c.id}" aria-expanded="${isOpen}">
                  <div class="comp-paper-col">
                    <strong>${esc(c.authors || c.key)} (${esc(c.year || '—')})</strong>
                    <span>${c.alias ? `${esc(c.alias)} · ` : ''}${esc(c.key)} · ${esc(c.record_id || `#${c.id}`)}</span>
                  </div>
                  <div><span class="badge badge-use">${esc(c.use_label)}</span></div>
                  <div class="comp-contrast-col">
                    ${esc(c.comparison)}
                    <span class="sub-title">${esc(c.title)}</span>
                  </div>
                  <div class="comp-flags-col">
                    <span class="badge ${dirClass}">${esc(dirLabel)}</span>
                    ${compBadge}
                  </div>
                  <div class="comp-chevron">${isOpen ? '−' : '+'}</div>
                </button>
                <div class="comp-detail" ${isOpen ? '' : 'hidden'}>
                  <div class="comp-detail-grid">
                    <div class="detail-field"><b>Reported Result</b><p>${esc(c.result)}</p></div>
                    <div class="detail-field"><b>Endpoint &amp; Status</b><p>${esc(c.endpoint)} (${c.downstream ? 'Execution outcome' : 'Non-execution / proxy'})</p></div>
                    <div class="detail-field"><b>Co-varying Factors</b><p>${esc(c.other_changes)}</p></div>
                    <div class="detail-field"><b>Coding Note</b><p>${esc(c.granularity || (c.specific ? 'Qualifying component test' : 'Coupled / proxy'))}${c.rationale ? ` — ${esc(c.rationale)}` : ''}</p></div>
                    ${sharedNote}
                  </div>
                  <div class="detail-footer">
                    <span class="mono" style="color:var(--ink-mute);">Source locator: ${esc(c.locator)}</span>
                    <a href="${esc(c.url)}" target="_blank" rel="noopener">Open primary source ↗</a>
                  </div>
                </div>
              </div>
            `;
          })
          .join('');

        listEl.querySelectorAll('[data-comp-id]').forEach((btn) => {
          btn.addEventListener('click', () => {
            const id = Number(btn.dataset.compId);
            state.expandedId = state.expandedId === id ? null : id;
            renderExplorer();
            listEl.querySelector(`[data-comp-id="${id}"]`)?.focus({ preventScroll: true });
          });
        });
      }

      if (toggleAllBtn) {
        if (filtered.length <= PAGE_DEFAULT) {
          toggleAllBtn.hidden = true;
        } else {
          toggleAllBtn.hidden = false;
          toggleAllBtn.textContent = state.showAll
            ? `Collapse to first ${PAGE_DEFAULT}`
            : `Show all ${filtered.length} matching comparisons`;
        }
      }
    }

    useTabs.forEach((tab) => {
      tab.addEventListener('click', () => {
        state.use = tab.dataset.use;
        state.showAll = false;
        syncUseTabs();
        renderExplorer();
      });
    });

    searchEl?.addEventListener('input', () => {
      state.query = searchEl.value;
      renderExplorer();
    });
    dirEl?.addEventListener('change', () => {
      state.direction = dirEl.value;
      renderExplorer();
    });
    execOnlyEl?.addEventListener('change', () => {
      state.execOnly = execOnlyEl.checked;
      renderExplorer();
    });
    compOnlyEl?.addEventListener('change', () => {
      state.compOnly = compOnlyEl.checked;
      if (!state.compOnly && state.strictOnly) {
        state.strictOnly = false;
        if (strictOnlyEl) strictOnlyEl.checked = false;
      }
      renderExplorer();
    });
    strictOnlyEl?.addEventListener('change', () => {
      state.strictOnly = strictOnlyEl.checked;
      if (state.strictOnly) {
        state.compOnly = true;
        if (compOnlyEl) compOnlyEl.checked = true;
      }
      renderExplorer();
    });
    toggleAllBtn?.addEventListener('click', () => {
      state.showAll = !state.showAll;
      renderExplorer();
    });
    resetBtn?.addEventListener('click', () => {
      state.use = 'all';
      state.query = '';
      state.direction = 'all';
      state.execOnly = false;
      state.compOnly = false;
      state.strictOnly = false;
      state.showAll = false;
      state.expandedId = null;
      setCoverageMode(false);
      syncFilterControls();
      renderExplorer();
    });

    setCoverageMode(initialStrict);
    syncFilterControls();
    renderExplorer();
  }

  function initBenchmarks(bm) {
    // RoboTwin controls & list (12 default + Show all 33)
    const rtFilterEl = document.querySelector('#rt-filter');
    const rtSortEl = document.querySelector('#rt-sort');
    const rtListEl = document.querySelector('#rt-list');
    const rtToggleBtn = document.querySelector('#rt-toggle-all');
    let rtShowAll = false;

    function renderRoboTwin() {
      if (!rtListEl) return;
      const mode = rtFilterEl?.value || 'all';
      const sortBy = rtSortEl?.value || 'gap_desc';
      let rows = bm.robotwin.profiles.filter((p) => {
        if (mode === 'cotrain') return p.setting === 'cotrain';
        if (mode === 'single') return p.setting !== 'cotrain';
        return true;
      });
      rows = [...rows].sort((a, b) => {
        if (sortBy === 'gap_asc') return a.mean_gap_pp - b.mean_gap_pp;
        if (sortBy === 'declines_desc') return b.decline_tasks - a.decline_tasks || b.mean_gap_pp - a.mean_gap_pp;
        return b.mean_gap_pp - a.mean_gap_pp;
      });

      const RT_DEFAULT = 12;
      const visible = rtShowAll ? rows : rows.slice(0, RT_DEFAULT);

      rtListEl.innerHTML = visible
        .map((r) => {
          const decW = (r.decline_tasks / 50) * 100;
          const tieW = (r.tie_tasks / 50) * 100;
          const incW = (r.increase_tasks / 50) * 100;
          const gapSign = r.mean_gap_pp > 0 ? `−${r.mean_gap_pp.toFixed(1)}` : `+${Math.abs(r.mean_gap_pp).toFixed(1)}`;
          const gapClass = r.mean_gap_pp <= 0 ? 'pos' : 'neg';
          const tag = r.setting === 'cotrain' ? 'co-train' : 'single-task';
          return `
            <div class="rt-row">
              <div class="rt-model">${esc(r.model)} <small>(${tag})</small></div>
              <div class="rt-gap ${gapClass}">${gapSign} pp</div>
              <div class="rt-stack" title="${r.decline_tasks} decline / ${r.tie_tasks} tie / ${r.increase_tasks} improve">
                <div class="rt-seg-dec" style="width:${decW}%"></div>
                <div class="rt-seg-tie" style="width:${tieW}%"></div>
                <div class="rt-seg-inc" style="width:${incW}%"></div>
              </div>
              <div class="rt-counts">${r.decline_tasks}↓ · ${r.tie_tasks}= · ${r.increase_tasks}↑</div>
            </div>
          `;
        })
        .join('');

      if (rtToggleBtn) {
        if (rows.length <= RT_DEFAULT) {
          rtToggleBtn.hidden = true;
        } else {
          rtToggleBtn.hidden = false;
          rtToggleBtn.textContent = rtShowAll ? `Show top ${RT_DEFAULT}` : `Show all ${rows.length} configurations`;
        }
      }
    }
    rtFilterEl?.addEventListener('change', () => {
      rtShowAll = false;
      renderRoboTwin();
    });
    rtSortEl?.addEventListener('change', renderRoboTwin);
    rtToggleBtn?.addEventListener('click', () => {
      rtShowAll = !rtShowAll;
      renderRoboTwin();
    });
    renderRoboTwin();

    // RoboDojo capability bars
    const capEl = document.querySelector('#rd-capability-bars');
    if (capEl) {
      const wall = bm.robodojo.capability_comparison.find((x) => x.method.startsWith('WALL-OSS'));
      const vpp2 = bm.robodojo.capability_comparison.find((x) => x.method === 'VPP2');
      const dims = [
        { key: 'avg_sr', label: 'Overall Avg. SR' },
        { key: 'memory_sr', label: 'Memory' },
        { key: 'precision_sr', label: 'Precision' },
        { key: 'long_sr', label: 'Long-Horizon' },
        { key: 'gen_sr', label: 'Generalization' },
        { key: 'open_sr', label: 'Open' },
      ];
      capEl.innerHTML = dims
        .map((d) => {
          const vVal = vpp2[d.key];
          const wVal = wall[d.key];
          return `
            <div class="cap-row">
              <div class="cap-label">${esc(d.label)}</div>
              <div class="cap-bars">
                <div class="cap-bar-line">
                  <span class="mono">VPP2</span>
                  <div class="cap-track"><div class="cap-fill-vpp" style="width:${vVal.toFixed(1)}%"></div></div>
                  <span class="mono tnum">${vVal.toFixed(2)}%</span>
                </div>
                <div class="cap-bar-line">
                  <span class="mono">WALL-OSS</span>
                  <div class="cap-track"><div class="cap-fill-wall" style="width:${wVal.toFixed(1)}%"></div></div>
                  <span class="mono tnum">${wVal.toFixed(2)}%</span>
                </div>
              </div>
            </div>
          `;
        })
        .join('');
    }

    // RoboDojo 66 configs (15 default + Show all 66)
    const rdGridEl = document.querySelector('#rd-policy-grid');
    const rdToggleBtn = document.querySelector('#rd-toggle-all');
    let rdShowAll = false;
    function renderRdGrid() {
      if (!rdGridEl) return;
      const RD_DEFAULT = 15;
      const maxCells = Math.max(...bm.robodojo.profiles.map((p) => p.pos_score_zero_sr), 26);
      const list = rdShowAll ? bm.robodojo.profiles : bm.robodojo.profiles.slice(0, RD_DEFAULT);
      rdGridEl.innerHTML = list
        .map((p) => {
          const pct = ((p.pos_score_zero_sr / maxCells) * 100).toFixed(1);
          return `
            <div class="rd-policy-item">
              <div class="rd-policy-top">
                <strong>${esc(p.policy_key)}</strong>
                <span>${p.pos_score_zero_sr} / ${p.observed} cells</span>
              </div>
              <div class="rd-mini-bar"><div class="rd-mini-fill" style="width:${pct}%"></div></div>
            </div>
          `;
        })
        .join('');
      if (rdToggleBtn) {
        rdToggleBtn.textContent = rdShowAll
          ? `Show top ${RD_DEFAULT} configurations`
          : `Show all ${bm.robodojo.profiles.length} configurations`;
      }
    }
    rdToggleBtn?.addEventListener('click', () => {
      rdShowAll = !rdShowAll;
      renderRdGrid();
    });
    renderRdGrid();
  }

  if (figTabs.length) setActiveFigure(0);
  initData();
})();
