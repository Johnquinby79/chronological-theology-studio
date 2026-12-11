    // =========================================================================
    // Previous / Next era buttons at the bottom of each era's reading list (tools/era_nav.js; gated by ERA_NAV_LIVE in build_preview.py)
    // They use the same ERAS list as the Chronological Rail, skip any era with no readings in the chosen canon, and select the era
    // exactly as a click on the rail does (state.selectedEraId, saveState, renderEraRail, renderEraDetail). Reading progress is untouched.
    // =========================================================================
    function eraNavList() { return ERAS.filter((e) => e.blocks.length > 0); }
    function eraNavNeighbours(era) {
      const all = ERAS;
      const i = all.indexOf(era);
      let prev = null, next = null;
      for (let k = i - 1; k >= 0; k--) { if (all[k].blocks.length) { prev = all[k]; break; } }
      for (let k = i + 1; k < all.length; k++) { if (all[k].blocks.length) { next = all[k]; break; } }
      return { prev, next };
    }
    function eraNavLabel(e) { return `${e.badge} · ${e.shortTitle}`; }
    function eraNavPlain(e) { return eraNavLabel(e).replace(/&amp;/g, '&').replace(/"/g, '&quot;'); }
    function eraNavHtml(era) {
      const { prev, next } = eraNavNeighbours(era);
      const cls = 'era-nav-inner' + (prev ? '' : ' era-nav-first') + (next ? '' : ' era-nav-last');
      const prevHtml = prev ? `
          <button type="button" class="era-nav-btn era-nav-prev" data-era-nav="${prev.id}" aria-label="Previous era: ${eraNavPlain(prev)}">
            <span class="era-nav-arrow" aria-hidden="true">←</span>
            <span class="era-nav-text"><span class="era-nav-kicker">Previous era</span><span class="era-nav-name">${eraNavLabel(prev)}</span></span>
          </button>` : '';
      const nextHtml = next ? `
          <button type="button" class="era-nav-btn era-nav-next" data-era-nav="${next.id}" aria-label="Next era: ${eraNavPlain(next)}">
            <span class="era-nav-text"><span class="era-nav-kicker">Next era</span><span class="era-nav-name">${eraNavLabel(next)}</span></span>
            <span class="era-nav-arrow" aria-hidden="true">→</span>
          </button>` : '<p class="era-nav-end">You\'ve reached the end of the reading plan.</p>';
      return `
              <nav class="era-nav" aria-label="Move between eras">
                <div class="${cls}">${prevHtml}${nextHtml}
                </div>
              </nav>`;
    }
    function eraNavGo(id) {
      if (!ERAS.some((e) => e.id === id)) return;
      state.selectedEraId = id;
      saveState();
      renderEraRail();
      renderEraDetail();
      // Keep the selected card in view inside the rail (sideways only, so the page does not jump to the rail).
      const rail = document.getElementById('eraRail');
      const card = rail && rail.querySelector('.era-card[data-era-id="' + id + '"]');
      if (rail && card) rail.scrollLeft = Math.max(0, card.offsetLeft - (rail.clientWidth - card.offsetWidth) / 2);
      // Scroll so the top of the new era (its header and reading list) sits just below the sticky tab bar.
      const target = document.getElementById('eraDetailContainer');
      const bar = document.querySelector('.tts-tabbar') || document.querySelector('header.sticky');
      const barPos = bar ? getComputedStyle(bar).position : '';
      const barH = (barPos === 'sticky' || barPos === 'fixed') ? bar.offsetHeight : 0;
      const reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
      if (target) window.scrollTo({ top: Math.max(0, target.getBoundingClientRect().top + window.pageYOffset - barH - 12), behavior: reduce ? 'auto' : 'smooth' });
      // Move keyboard / screen reader focus to the new era's title without scrolling again.
      const h = target && target.querySelector('h3');
      if (h) { h.setAttribute('tabindex', '-1'); h.focus({ preventScroll: true }); }
    }
    function bindEraNav(container) {
      container.querySelectorAll('[data-era-nav]').forEach((btn) => {
        btn.addEventListener('click', () => eraNavGo(btn.dataset.eraNav));
      });
    }

