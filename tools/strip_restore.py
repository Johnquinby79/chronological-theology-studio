# Community ticker Hide / Show restore control (2026-12-21, staging only until STRIP_RESTORE_LIVE = True).
# When a reader clicks Hide on the Tab 1 community ticker (#engStrip), collapse it into a slim bar with a clear
# Show button instead of hiding #engStrip completely with no way back without closing the tab. Works across reloads
# in the same tab and restores the full rotating ticker immediately when Show is clicked.

CSS = """<style id="ttsStripRestoreCss">
.eng-strip.eng-strip-collapsed { padding: 0.3rem 0.6rem 0.3rem 0.85rem; background: #fafaf9; border-color: #e7e5e4; }
.eng-strip-hidden-msg { font-size: 0.8rem; color: #78716c; }
.eng-sshow { border-color: #d6d3d1; color: #B45309; }
.eng-sshow:hover, .eng-sshow:focus-visible { border-color: #B45309; background: #fffbeb; }
@media (max-width: 640px) {
  .eng-strip.eng-strip-collapsed { flex-direction: row; align-items: center; justify-content: space-between; padding: 0.3rem 0.6rem 0.3rem 0.8rem; }
  .eng-strip.eng-strip-collapsed .eng-strip-msg { text-align: left; }
  .eng-strip.eng-strip-collapsed .eng-strip-ctl { width: auto; justify-content: flex-end; }
}
html.dark .eng-strip.eng-strip-collapsed { background: #1e1c1a !important; border-color: #44403c !important; }
html.dark .eng-strip-hidden-msg { color: #a8a29e !important; }
html.dark .eng-sshow { background: #292524 !important; border-color: #57534e !important; color: #fbbf24 !important; }
html.dark .eng-sshow:hover, html.dark .eng-sshow:focus-visible { border-color: #fbbf24 !important; background: #302a24 !important; }
</style>
"""

OLD_INIT = """  function stripHidden() { try { return sessionStorage.getItem(HIDE_KEY) === '1'; } catch (e) { return false; } }
  function initStrip() {
    var el = document.getElementById('engStrip'); if (!el) return;
    if (stripHidden()) { el.hidden = true; return; }
    el.innerHTML = '<p class="eng-strip-msg" id="engStripMsg" aria-live="off"></p><div class="eng-strip-ctl">' +
      '<button type="button" class="eng-sbtn" id="engStripPause" aria-label="' + esc(T.pause) + '" aria-pressed="false"><svg viewBox="0 0 16 16" width="14" height="14" aria-hidden="true"><path d="M5 3v10M11 3v10" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"/></svg></button>' +
      '<button type="button" class="eng-sbtn" id="engStripNext" aria-label="' + esc(T.next) + '"><svg viewBox="0 0 16 16" width="14" height="14" aria-hidden="true"><path d="M5 3l6 5-6 5z" fill="currentColor"/></svg></button>' +
      '<span class="eng-strip-n" id="engStripN" aria-hidden="true">1/1</span>' +
      '<button type="button" class="eng-shide" id="engStripHide">' + esc(T.hide) + '</button></div>';
    el.hidden = false;
    el.addEventListener('click', function (e) {
      if (e.target.closest('#engStripPause')) { paused = !paused; setPause(); return; }
      if (e.target.closest('#engStripNext')) { show(idx + 1); restart(); return; }
      if (e.target.closest('#engStripHide')) { try { sessionStorage.setItem(HIDE_KEY, '1'); } catch (x) { /* ignore */ } el.hidden = true; clearInterval(rotTimer); return; }
      if (e.target.closest('[data-eng-invite]')) { go4('engCommunity'); }
    });
    items = [{ t: T.encourage }]; show(0);
    loadCommunity().then(function (d) { commData = d; items = buildItems(d); stripReady = true; show(0); restart(); }).catch(function () { items = buildItems({}); show(0); restart(); });
  }"""

NEW_INIT = """  function stripHidden() { try { return sessionStorage.getItem(HIDE_KEY) === '1'; } catch (e) { return false; } }
  function renderStripCollapsed(el) {
    clearInterval(rotTimer);
    var hiddenLabel = LANG === 'es' ? 'Celebraciones de la comunidad ocultas' : LANG === 'pt' ? 'Destaques da comunidade ocultos' : LANG === 'fr' ? 'Célébrations de la communauté masquées' : 'Community highlights hidden';
    var showLabel = LANG === 'es' ? 'Mostrar' : LANG === 'pt' ? 'Mostrar' : LANG === 'fr' ? 'Afficher' : 'Show';
    el.classList.add('eng-strip-collapsed');
    el.innerHTML = '<p class="eng-strip-msg eng-strip-hidden-msg">' + esc(hiddenLabel) + '</p><div class="eng-strip-ctl">' +
      '<button type="button" class="eng-shide eng-sshow" id="engStripShow">' + esc(showLabel) + '</button></div>';
    el.hidden = false;
  }
  function renderStripOpen(el) {
    el.classList.remove('eng-strip-collapsed');
    el.innerHTML = '<p class="eng-strip-msg" id="engStripMsg" aria-live="off"></p><div class="eng-strip-ctl">' +
      '<button type="button" class="eng-sbtn" id="engStripPause" aria-label="' + esc(T.pause) + '" aria-pressed="false"><svg viewBox="0 0 16 16" width="14" height="14" aria-hidden="true"><path d="M5 3v10M11 3v10" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"/></svg></button>' +
      '<button type="button" class="eng-sbtn" id="engStripNext" aria-label="' + esc(T.next) + '"><svg viewBox="0 0 16 16" width="14" height="14" aria-hidden="true"><path d="M5 3l6 5-6 5z" fill="currentColor"/></svg></button>' +
      '<span class="eng-strip-n" id="engStripN" aria-hidden="true">1/1</span>' +
      '<button type="button" class="eng-shide" id="engStripHide">' + esc(T.hide) + '</button></div>';
    el.hidden = false;
    if (stripReady && items.length) { show(idx); restart(); return; }
    items = [{ t: T.encourage }]; show(0);
    loadCommunity().then(function (d) { commData = d; items = buildItems(d); stripReady = true; if (!stripHidden()) { show(0); restart(); } }).catch(function () { items = buildItems({}); stripReady = true; if (!stripHidden()) { show(0); restart(); } });
  }
  function initStrip() {
    var el = document.getElementById('engStrip'); if (!el) return;
    if (!el.dataset.engStripBound) {
      el.dataset.engStripBound = '1';
      el.addEventListener('click', function (e) {
        if (e.target.closest('#engStripPause')) { paused = !paused; setPause(); return; }
        if (e.target.closest('#engStripNext')) { show(idx + 1); restart(); return; }
        if (e.target.closest('#engStripHide')) {
          try { sessionStorage.setItem(HIDE_KEY, '1'); } catch (x) { /* ignore */ }
          renderStripCollapsed(el);
          var sb = document.getElementById('engStripShow'); if (sb) sb.focus();
          return;
        }
        if (e.target.closest('#engStripShow')) {
          try { sessionStorage.removeItem(HIDE_KEY); } catch (x) { /* ignore */ }
          paused = false;
          renderStripOpen(el);
          var hb = document.getElementById('engStripHide'); if (hb) hb.focus();
          return;
        }
        if (e.target.closest('[data-eng-invite]')) { go4('engCommunity'); }
      });
    }
    if (stripHidden()) { renderStripCollapsed(el); return; }
    renderStripOpen(el);
  }"""

def _one(s, old, new, what):
    n = s.count(old)
    assert n == 1, f'strip_restore: expected 1 {what}, found {n}'
    return s.replace(old, new, 1)

def apply(s, lang):
    assert lang in ('en', 'es', 'pt', 'fr')
    assert 'id="ttsEngagementJs"' in s, 'strip_restore: Engagement Wave 1 must be applied first'
    s = _one(s, OLD_INIT, NEW_INIT, 'initStrip block in ttsEngagementJs')
    s = _one(s, '</head>', CSS + '</head>', '</head> for ttsStripRestoreCss')
    return s
