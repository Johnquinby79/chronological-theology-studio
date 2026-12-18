# Google Analytics 4 (staging only, 2026-12-18; John [t543u] "lets go with the Google recommendation and start that build").
# Adds the GA4 tag for the "Theology Timeline Studio" property (web stream G-57PV7EMGG4) plus lightweight custom events, and updates the
# Privacy notice in Credits & Privacy so it mentions Google Analytics. GA4_ANALYTICS_LIVE = False in tools/build_preview.py:
# /preview/ and /preview/es/ only; a --live build is unchanged. TTS_NO_GA4_ANALYTICS=1: staging without it (tools/seo_geo_test.py compares staging against live).
# Staging-safe guard: on /preview*, localhost or 127.0.0.1 the tag is NOT loaded and nothing is sent to Google, unless the URL has ?ga_debug=1
# (then gtag loads with debug_mode: true, for checking events in GA4 DebugView). window.ttsTrack(eventName, params) always records the event
# in window.__ttsGaEvents (last 200) and forwards it to gtag only when GA4 is active.

MEASUREMENT_ID = 'G-57PV7EMGG4'

JS = r'''<script id="ttsGa4">
(function () {
  'use strict';
  var MID = '__MID__';
  var LANG = document.documentElement.lang === 'es' ? 'es' : 'en';
  var loc = window.location;
  var debug = /[?&]ga_debug=1(&|$)/.test(loc.search);
  var stagingLike = loc.pathname.indexOf('/preview') === 0 || loc.hostname === 'localhost' || loc.hostname === '127.0.0.1';
  var active = !stagingLike || debug;
  window.__ttsGaEvents = window.__ttsGaEvents || [];
  window.__ttsGaActive = active;
  window.__ttsGaId = MID;
  if (active) {
    window.dataLayer = window.dataLayer || [];
    window.gtag = window.gtag || function () { window.dataLayer.push(arguments); };
    window.gtag('js', new Date());
    var cfg = {};
    if (debug) cfg.debug_mode = true;
    window.gtag('config', MID, cfg);
    var g = document.createElement('script');
    g.async = true;
    g.src = 'https://www.googletagmanager.com/gtag/js?id=' + encodeURIComponent(MID);
    (document.head || document.documentElement).appendChild(g);
  }
  function clean(s) { return String(s == null ? '' : s).replace(/\s+/g, ' ').trim().slice(0, 100); }
  window.ttsTrack = function (eventName, params) {
    params = params || {};
    window.__ttsGaEvents.push({ event: eventName, params: params, ts: Date.now() });
    if (window.__ttsGaEvents.length > 200) window.__ttsGaEvents.splice(0, window.__ttsGaEvents.length - 200);
    if (active && typeof window.gtag === 'function') {
      var p = {}, k;
      for (k in params) if (Object.prototype.hasOwnProperty.call(params, k)) p[k] = params[k];
      if (debug) p.debug_mode = true;
      window.gtag('event', eventName, p);
    }
  };
  function safe(fn) { return function (e) { try { fn(e); } catch (x) { /* analytics never breaks the page */ } }; }

  // Main tabs: tts_tab_view when the selected tab changes (tab buttons, in-page "go to tab" buttons, keyboard).
  var tabState = { cur: null };
  function selectedTab() { var t = document.querySelector('.main-tab[aria-selected="true"]'); return t ? t.getAttribute('data-tab') : null; }
  function watchTabs() {
    tabState.cur = selectedTab();
    var bar = document.querySelector('.tts-tabbar') || document.body;
    new MutationObserver(safe(function () {
      var t = selectedTab();
      if (t && t !== tabState.cur) { tabState.cur = t; window.ttsTrack('tts_tab_view', { tts_tab: t, tts_lang: LANG }); }
    })).observe(bar, { attributes: true, subtree: true, attributeFilter: ['aria-selected'] });
  }

  // Canon: tts_canon_select when the canon setting changes (any canon picker on the page).
  var canonState = { cur: document.documentElement.getAttribute('data-canon') };
  document.addEventListener('change', safe(function (e) {
    var s = e.target;
    if (!s || !s.classList || !s.classList.contains('canon-select')) return;
    setTimeout(safe(function () {
      var v = document.documentElement.getAttribute('data-canon') || s.value;
      if (v !== canonState.cur) { canonState.cur = v; window.ttsTrack('tts_canon_select', { tts_canon: clean(v), tts_lang: LANG }); }
    }), 0);
  }), true);

  // Reader: tts_chapter_open when a reading opens in the reader or another passage / chapter is shown inside it.
  function readerChapter() {
    var ov = document.querySelector('.rdr-overlay'); if (!ov) return '';
    var title = clean((ov.querySelector('.rdr-title') || {}).textContent);
    var pill = ov.querySelector('.rdr-pill[aria-current="true"]');
    var book = ov.querySelector('.rdr-book[aria-current="true"]');
    var parts = [title];
    if (book) parts.push(clean(book.textContent));
    if (pill) parts.push(clean(pill.textContent));
    return clean(parts.filter(Boolean).join(' | '));
  }
  var readerState = { last: '' };
  function readerCheck() {
    var ov = document.querySelector('.rdr-overlay');
    if (!ov) { readerState.last = ''; return; }
    var c = readerChapter();
    if (c && c !== readerState.last) { readerState.last = c; window.ttsTrack('tts_chapter_open', { tts_chapter: c, tts_lang: LANG }); }
  }
  var readerTimer = 0;
  function readerSoon() { clearTimeout(readerTimer); readerTimer = setTimeout(safe(readerCheck), 150); }

  // Chapter audio: tts_audio_play when the reader chapter audio starts (the button reads "Play ..." before it is pressed).
  // Sync dialog: tts_sync_open when a Sync button is pressed.
  // Study Guide AI: tts_ai_ask when a question of 3+ characters is submitted (count only; the question text is never read out or sent).
  document.addEventListener('click', safe(function (e) {
    var t = e.target && e.target.closest ? e.target : null; if (!t) return;
    var play = t.closest('[data-bsb-act="play"]');
    if (play) {
      if (!play.classList.contains('is-playing')) {  // not playing yet, so this press starts the audio (works for the English and Spanish labels)
        var ch = clean(((play.closest('.rdr-audio') || document).querySelector('.rdr-au-ch') || {}).textContent) || readerChapter();
        window.ttsTrack('tts_audio_play', { tts_chapter: ch, tts_lang: LANG });
      }
      return;
    }
    if (t.closest('[data-cts-sync]')) { window.ttsTrack('tts_sync_open', { tts_lang: LANG }); return; }
    if (t.closest('#saiAskBtn')) {
      var q = document.getElementById('saiQuestion');
      if (q && q.value.trim().length >= 3) window.ttsTrack('tts_ai_ask', { tts_lang: LANG });
      return;
    }
    if (t.closest('.rdr-pill, .rdr-book, .rdr-next, [data-rdr-next]')) readerSoon();
  }), true);
  document.addEventListener('keydown', safe(function (e) {
    if (document.querySelector('.rdr-overlay') && (e.key === 'ArrowRight' || e.key === 'ArrowLeft' || e.key === 'PageDown' || e.key === 'PageUp')) readerSoon();
  }), true);

  function start() {
    watchTabs();
    new MutationObserver(safe(function (muts) {
      for (var i = 0; i < muts.length; i++) {
        var m = muts[i];
        if (m.type === 'childList') {
          var nodes = Array.prototype.slice.call(m.addedNodes).concat(Array.prototype.slice.call(m.removedNodes));
          if (nodes.some(function (n) { return n.nodeType === 1 && (n.classList.contains('rdr-overlay') || (n.querySelector && n.querySelector('.rdr-overlay'))); })) { readerSoon(); return; }
        }
      }
      if (document.querySelector('.rdr-overlay')) readerSoon();
    })).observe(document.body, { childList: true, subtree: true, attributes: true, attributeFilter: ['aria-current'] });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', start); else start();
})();
</script>
'''.replace('__MID__', MEASUREMENT_ID)

PRIVACY_OLD = {
  'en': '<p class="cp-small">Last updated December 14, 2026. This study is free to use. The site sets no cookies of its own and runs no analytics or advertising scripts. Your reading progress and settings stay in your browser unless you turn on sync.</p>',
  'es': '<p class="cp-small">Última actualización: 14 de diciembre de 2026. Este estudio es de uso gratuito. El sitio no instala cookies propias ni usa scripts de analítica o publicidad. Tu progreso de lectura y tus ajustes se quedan en tu navegador, a menos que actives la sincronización.</p>',
}
PRIVACY_NEW = {
  'en': '<p class="cp-small">Last updated December 18, 2026. This study is free to use. The site uses Google Analytics (including Google Signals), which sets analytics cookies, to understand overall readership and aggregated demographics. The site sets no cookies of its own and runs no advertising scripts. Your reading progress and settings stay in your browser unless you turn on sync.</p>',
  'es': '<p class="cp-small">Última actualización: 18 de diciembre de 2026. Este estudio es de uso gratuito. El sitio usa Google Analytics (incluido Google Signals), que instala cookies de analítica, para conocer de forma general cuántas personas lo visitan y datos demográficos agregados. El sitio no instala cookies propias ni usa scripts de publicidad. Tu progreso de lectura y tus ajustes se quedan en tu navegador, a menos que actives la sincronización.</p>',
}

def apply(s, lang='en'):
    assert 'id="ttsGa4"' not in s, 'GA4 already applied'
    assert s.count(PRIVACY_OLD[lang]) == 1, ('privacy notice', s.count(PRIVACY_OLD[lang]))
    s = s.replace(PRIVACY_OLD[lang], PRIVACY_NEW[lang], 1)
    assert s.count('</body>') == 1
    return s.replace('</body>', JS + '</body>', 1)
