# Google Analytics 4 (staging only, 2026-12-18; John [t543u] "lets go with the Google recommendation and start that build").
# Adds the GA4 tag for the "Theology Timeline Studio" property (web stream G-57PV7EMGG4) plus lightweight custom events, and updates the
# Privacy notice in Credits & Privacy so it mentions Google Analytics. GA4_ANALYTICS_LIVE = False in tools/build_preview.py:
# /preview/ and /preview/es/ only; a --live build is unchanged. TTS_NO_GA4_ANALYTICS=1: staging without it (tools/seo_geo_test.py compares staging against live).
# Sync and achievement events (tts_sync_complete, tts_community_opt_in, tts_badge_earned, tts_badge_share; John [t562u]) are added only when apply(..., engagement=True):
# staging only while GA4_ENGAGEMENT_EVENTS_LIVE = False in tools/build_preview.py.
# Staging-safe guard: on /preview*, localhost or 127.0.0.1 the tag is NOT loaded and nothing is sent to Google, unless the URL has ?ga_debug=1
# (then gtag loads with debug_mode: true, for checking events in GA4 DebugView). window.ttsTrack(eventName, params) always records the event
# in window.__ttsGaEvents (last 200) and forwards it to gtag only when GA4 is active.
# Meta Pixel and device-only internal filter (TB-127, 2026-12-24; John 2026-12-23 11:46 PM CST). META_PIXEL_ID is the ONE place for the Pixel ID.
# While it is the placeholder PIXEL_ID_PENDING the pixel is a no-op: fbevents.js is never loaded and nothing is sent to Meta. With a real numeric ID the pixel
# loads PageView where GA4 is active (not on /preview*, localhost or 127.0.0.1 unless ?ga_debug=1), and tts_chapter_open, tts_audio_play and tts_sync_complete
# are mirrored to Meta custom events TTSChapterOpen, TTSAudioPlay and TTSSyncComplete.
# Internal filter: localStorage tts_internal=1 marks ONE device as internal. ?internal=1 sets it, ?internal=0 clears it. It is set automatically when this
# browser holds a Supabase sync session (sb-ymfiguujvopxzylttafd-auth-token, or the #access_token returning from a sign-in link) whose email is one of
# INTERNAL_EMAILS. On an internal device neither GA4 nor the Meta Pixel is loaded or sent. No city, region or IP is ever used, so San Antonio visitors stay tracked.
# Book link (TB-106, 2026-12-21): tts_book_click with tts_lang when the Sound Money, Living Water Amazon link (.cn-book a) is clicked, on every language edition.

MEASUREMENT_ID = 'G-57PV7EMGG4'

JS = r'''<script id="ttsGa4">
(function () {
  'use strict';
  var MID = '__MID__';
  var LANG = __LANG_EXPR__;
  var loc = window.location;
  var debug = /[?&]ga_debug=1(&|$)/.test(loc.search);
  var stagingLike = loc.pathname.indexOf('/preview') === 0 || loc.hostname === 'localhost' || loc.hostname === '127.0.0.1';
  // ---- Device-only internal filter (TB-127, 2026-12-24)
  var INTERNAL_KEY = 'tts_internal';
  var INTERNAL_EMAILS = ['johnquinby79@gmail.com', 'rebeccaquinby83@gmail.com', 'ourteam@jrkrholdingsllc.com'];
  var SB_AUTH_KEY = 'sb-ymfiguujvopxzylttafd-auth-token';
  function lsGetI(k) { try { return window.localStorage.getItem(k); } catch (x) { return null; } }
  function lsSetI(k, v) { try { window.localStorage.setItem(k, v); } catch (x) { /* storage blocked */ } }
  function lsDelI(k) { try { window.localStorage.removeItem(k); } catch (x) { /* storage blocked */ } }
  function b64urlJson(part) {
    try {
      var b = String(part).replace(/-/g, '+').replace(/_/g, '/');
      while (b.length % 4) b += '=';
      var bin = window.atob(b), pct = '';
      for (var i = 0; i < bin.length; i++) pct += '%' + ('0' + bin.charCodeAt(i).toString(16)).slice(-2);
      return JSON.parse(decodeURIComponent(pct));
    } catch (x) { return null; }
  }
  function signedInEmail() {
    // 1) saved Supabase sync session in this browser
    try {
      var raw = lsGetI(SB_AUTH_KEY);
      if (raw) {
        if (raw.indexOf('base64-') === 0) { var d = b64urlJson(raw.slice(7)); raw = d ? JSON.stringify(d) : ''; }
        var o = raw ? JSON.parse(raw) : null;
        if (o && o.currentSession) o = o.currentSession;
        var em = o && ((o.user && o.user.email) || '');
        if (em) return String(em).toLowerCase();
      }
    } catch (x) { /* unreadable session */ }
    // 2) returning from an email link or Google sign-in: #access_token=... (read before supabase-js clears it)
    var m = /(?:^|[#&])access_token=([^&]+)/.exec(loc.hash || '');
    if (m) {
      var p = b64urlJson(decodeURIComponent(m[1]).split('.')[1]);
      if (p && p.email) return String(p.email).toLowerCase();
    }
    return '';
  }
  var iq = /[?&]internal=([01])(?:&|$)/.exec(loc.search);
  if (iq) { if (iq[1] === '1') lsSetI(INTERNAL_KEY, '1'); else lsDelI(INTERNAL_KEY); }
  function internalByEmail() { var em = signedInEmail(); return !!em && INTERNAL_EMAILS.indexOf(em) >= 0; }
  if (internalByEmail()) lsSetI(INTERNAL_KEY, '1');
  var internal = lsGetI(INTERNAL_KEY) === '1';
  window.__ttsInternal = internal;

  var active = (!stagingLike || debug) && !internal;
  window.__ttsGaEvents = window.__ttsGaEvents || [];
  window.__ttsGaActive = active;
  window.__ttsGaId = MID;

  // ---- Meta Pixel (TB-127, 2026-12-24). META_PIXEL_ID is the only place the Pixel ID is set.
  var META_PIXEL_ID = '1707567577408535';
  var pixelConfigured = /^\d{5,20}$/.test(META_PIXEL_ID);
  var pixelActive = pixelConfigured && active;
  window.__ttsPixelId = META_PIXEL_ID;
  window.__ttsPixelActive = pixelActive;
  window.__ttsPixelEvents = window.__ttsPixelEvents || [];
  var PIXEL_EVENTS = { tts_chapter_open: 'TTSChapterOpen', tts_audio_play: 'TTSAudioPlay', tts_sync_complete: 'TTSSyncComplete' };
  if (pixelActive) {
    if (!window.fbq) {
      var n = window.fbq = function () { n.callMethod ? n.callMethod.apply(n, arguments) : n.queue.push(arguments); };
      if (!window._fbq) window._fbq = n;
      n.push = n; n.loaded = true; n.version = '2.0'; n.queue = [];
      var f = document.createElement('script');
      f.async = true;
      f.src = 'https://connect.facebook.net/en_US/fbevents.js';
      (document.head || document.documentElement).appendChild(f);
    }
    window.fbq('init', META_PIXEL_ID);
    window.fbq('track', 'PageView');
  }
  function pixelMirror(eventName, params) {
    var name = PIXEL_EVENTS[eventName];
    if (!name || !pixelConfigured || internal) return;
    window.__ttsPixelEvents.push({ event: name, from: eventName, sent: pixelActive, ts: Date.now() });
    if (pixelActive && typeof window.fbq === 'function') {
      var d = { tts_lang: LANG };
      if (params && params.tts_chapter) d.tts_chapter = params.tts_chapter;
      window.fbq('trackCustom', name, d);
    }
  }
  // A sign-in that finishes on this page (6-digit code, or the session saved after the link back): mark the device from the next load on.
  setInterval(function () {
    try {
      if (!internal && internalByEmail()) {
        lsSetI(INTERNAL_KEY, '1'); internal = true; window.__ttsInternal = true;
        active = false; window.__ttsGaActive = false; pixelActive = false; window.__ttsPixelActive = false;  // stop sending for the rest of this page view
      }
    } catch (x) { /* ignore */ }
  }, 1000);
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
    try { pixelMirror(eventName, params); } catch (x) { /* analytics never breaks the page */ }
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

  // Book link (TB-106, 2026-12-21): tts_book_click when the "Sound Money, Living Water" Amazon link (.cn-book a, tools/creator_book.py) on the
  // Meet the creator card is activated, on every language edition. Delegated click listener on the document (capture phase), so it also covers
  // keyboard activation (Enter) and editions built later. Middle clicks are counted through auxclick. The link opens in a new tab
  // (target="_blank"), so the page stays open and the event is sent without delaying or blocking the navigation. Only tts_lang is sent.
  function bookClick(e) {
    if (e.type === 'auxclick' && e.button !== 1) return;
    var t = e.target;
    if (t && t.nodeType === 3) t = t.parentElement;  // text node
    if (!t || !t.closest) return;
    var a = t.closest('.cn-book a[href]');
    if (!a || (a.getAttribute('href') || '').indexOf('0cT299ma') < 0) return;
    window.ttsTrack('tts_book_click', { tts_lang: LANG });
  }
  document.addEventListener('click', safe(bookClick), true);
  document.addEventListener('auxclick', safe(bookClick), true);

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
/*__ENG_BEGIN__*/
  // ---- Sync and achievement events (staging only, 2026-12-18, John [t562u] "Yes"): tts_sync_complete, tts_community_opt_in, tts_badge_earned, tts_badge_share.
  // Counts and tts_lang only, plus a fixed badge id / share method from the lists below. No email, display name, user id, sign-in token or code is read or sent.
  var BADGE_IDS = ['first-chapter', 'book-complete', 'first-era', 'halfway', 'creation-revelation', 'streak-3', 'streak-7', 'streak-30', 'chapters-100', 'early-bird', 'audio-listener', 'quiz-scholar', 'word-seeker', 'bilingual'];
  var ENG_KEY = 'tts-engagement-v1', SB_STORE = 'sb-ymfiguujvopxzylttafd-auth-token', SEEN_KEY = 'tts-ga4-badges-seen-v1', SYNC_PENDING = 'tts-ga4-sync-pending';
  function lsGet(k) { try { return window.localStorage.getItem(k); } catch (x) { return null; } }
  function lsSet(k, v) { try { window.localStorage.setItem(k, v); } catch (x) { /* storage blocked */ } }
  function ssGet(k) { try { return window.sessionStorage.getItem(k); } catch (x) { return null; } }
  function ssSet(k, v) { try { window.sessionStorage.setItem(k, v); } catch (x) { /* storage blocked */ } }
  function ssDel(k) { try { window.sessionStorage.removeItem(k); } catch (x) { /* storage blocked */ } }
  function engData() { try { var o = JSON.parse(lsGet(ENG_KEY) || 'null'); return o && typeof o === 'object' ? o : {}; } catch (x) { return {}; } }

  // tts_sync_complete: only when a sign-in actually finishes in this browser.
  //  - email link or Google sign-in: the visitor comes back with #access_token=... in the URL (checked now, before supabase-js reads and clears it).
  //    A pending marker in sessionStorage covers the case where the page reloads while that sign-in is still being processed.
  //  - emailed 6-digit code: the code form (#ctsCodeForm) is submitted on this page.
  //  A visitor who was already signed in on an earlier visit only restores the saved session, which never counts.
  var syncState = { linkBack: /(^|[#&])access_token=/.test(loc.hash), hadSession: !!lsGet(SB_STORE), codePending: false, done: false, wasOn: false };
  var syncPending = syncState.linkBack || ssGet(SYNC_PENDING) === '1';
  if (syncState.linkBack) ssSet(SYNC_PENDING, '1');
  function syncSignedIn() {
    if (window.CTS_SYNC_SIGNED_IN === true) return true;
    var b = document.getElementById('ctsSyncBtn2');
    return !!(b && b.classList.contains('is-on'));
  }
  function syncCheck() {
    var on = syncSignedIn();
    if (on && !syncState.wasOn) {
      var fresh = syncPending || syncState.codePending || !syncState.hadSession;
      if (fresh && !syncState.done) { syncState.done = true; window.ttsTrack('tts_sync_complete', { tts_lang: LANG }); }
      syncPending = false; syncState.codePending = false; ssDel(SYNC_PENDING);
    }
    if (!on && syncState.wasOn) { syncState.done = false; syncState.hadSession = false; }  // signed out: a later sign-in on this page can count again
    syncState.wasOn = on;
  }
  document.addEventListener('submit', safe(function (e) {
    if (e.target && e.target.id === 'ctsCodeForm' && !syncSignedIn()) syncState.codePending = true;
  }), true);
  setInterval(safe(syncCheck), 400);

  // tts_badge_earned: a badge id newly present in tts-engagement-v1 that this browser has not counted before (seen list in localStorage).
  // Badges already earned when the page loads are added to the seen list without an event, so reloads and badges merged in by Sync never fire.
  function earnedBadges() { var b = engData().badges, out = []; if (b && typeof b === 'object') BADGE_IDS.forEach(function (id) { if (typeof b[id] === 'string') out.push(id); }); return out; }
  var badgeSeen = null;
  function badgeCheck(initial) {
    var seen = badgeSeen, cur = earnedBadges(), i;
    if (!seen) {
      try { seen = JSON.parse(lsGet(SEEN_KEY) || 'null'); } catch (x) { seen = null; }
      if (!Array.isArray(seen)) { seen = cur.slice(); lsSet(SEEN_KEY, JSON.stringify(seen)); badgeSeen = seen; return; }
      badgeSeen = seen;
      if (initial) { var grew = false; for (i = 0; i < cur.length; i++) if (seen.indexOf(cur[i]) < 0) { seen.push(cur[i]); grew = true; } if (grew) lsSet(SEEN_KEY, JSON.stringify(seen)); return; }
    }
    var changed = false;
    for (i = 0; i < cur.length; i++) if (seen.indexOf(cur[i]) < 0) { seen.push(cur[i]); changed = true; window.ttsTrack('tts_badge_earned', { tts_badge: cur[i], tts_lang: LANG }); }
    if (changed) lsSet(SEEN_KEY, JSON.stringify(seen));
  }
  function badgeStart() { badgeCheck(true); setInterval(safe(function () { badgeCheck(false); }), 1000); }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', safe(badgeStart)); else badgeStart();

  // tts_community_opt_in: Save (#engCommSave) on the Community celebrations card turns sharing on (it was off before this save). Saving again while on,
  // a rejected display name, or turning sharing off does not count. The display name is never read.
  // tts_badge_share: Download PNG (#engShareDl) or Open image (#engShareOpen) in the badge share card; tts_share_method is download or open_image.
  var commBefore = null, shareBadge = '';
  document.addEventListener('click', safe(function (e) {
    var t = e.target && e.target.closest ? e.target : null; if (!t) return;
    var bd = t.closest('.eng-badge.on[data-eng-badge]'); if (bd) { shareBadge = bd.getAttribute('data-eng-badge') || ''; return; }
    if (t.closest('#engCommSave')) {
      commBefore = engData().community_opt_in === true;
      setTimeout(safe(function () {
        var opt = document.getElementById('engCommOpt');
        if (commBefore === false && opt && opt.checked && engData().community_opt_in === true) window.ttsTrack('tts_community_opt_in', { tts_lang: LANG });
        commBefore = null;
      }), 0);
      return;
    }
    var dl = t.closest('#engShareDl'), oi = !dl && t.closest('#engShareOpen');
    if (dl || oi) {
      var p = { tts_share_method: dl ? 'download' : 'open_image', tts_lang: LANG };
      if (BADGE_IDS.indexOf(shareBadge) >= 0) p.tts_badge = shareBadge;
      window.ttsTrack('tts_badge_share', p);
    }
  }), true);
/*__ENG_END__*/
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', start); else start();
})();
</script>
'''.replace('__MID__', MEASUREMENT_ID)

PRIVACY_OLD = {
  'en': '<p class="cp-small">Last updated December 14, 2026. This study is free to use. The site sets no cookies of its own and runs no analytics or advertising scripts. Your reading progress and settings stay in your browser unless you turn on sync.</p>',
  'es': '<p class="cp-small">Última actualización: 14 de diciembre de 2026. Este estudio es de uso gratuito. El sitio no instala cookies propias ni usa scripts de analítica o publicidad. Tu progreso de lectura y tus ajustes se quedan en tu navegador, a menos que actives la sincronización.</p>',
  'pt': '<p class="cp-small">Última atualização: 14 de dezembro de 2026. Este estudo é gratuito. O site não define cookies próprios nem executa scripts de análise ou publicidade. Seu progresso de leitura e suas configurações ficam no seu navegador, a menos que você ative a sincronização.</p>',
  'fr': '<p class="cp-small">Dernière mise à jour : 14 décembre 2026. Cette étude est gratuite. Le site ne dépose aucun cookie propre et n’exécute aucun script d’analyse ni de publicité. Votre progression de lecture et vos réglages restent dans votre navigateur, sauf si vous activez la synchronisation.</p>',
}
PRIVACY_NEW = {
  'en': '<p class="cp-small">Last updated December 24, 2026. This study is free to use. The site uses Google Analytics (including Google Signals), which sets analytics cookies, to understand overall readership and aggregated demographics. The site also uses Meta Pixel for measurement. The site sets no cookies of its own. Your reading progress and settings stay in your browser unless you turn on sync.</p>',
  'es': '<p class="cp-small">Última actualización: 24 de diciembre de 2026. Este estudio es de uso gratuito. El sitio usa Google Analytics (incluido Google Signals), que instala cookies de analítica, para conocer de forma general cuántas personas lo visitan y datos demográficos agregados. El sitio también usa el Meta Pixel para medición. El sitio no instala cookies propias. Tu progreso de lectura y tus ajustes se quedan en tu navegador, a menos que actives la sincronización.</p>',
  'pt': '<p class="cp-small">Última atualização: 24 de dezembro de 2026. Este estudo é gratuito. O site usa o Google Analytics (incluindo o Google Signals), que define cookies de análise, para compreender o número geral de leitores e dados demográficos agregados. O site também usa o Meta Pixel para medição. O site não define cookies próprios. Seu progresso de leitura e suas configurações ficam no seu navegador, a menos que você ative a sincronização.</p>',
  'fr': '<p class="cp-small">Dernière mise à jour : 24 décembre 2026. Cette étude est gratuite. Le site utilise Google Analytics (y compris Google Signals), qui dépose des cookies d’analyse, pour comprendre la fréquentation globale et des données démographiques agrégées. Le site utilise également Meta Pixel pour la mesure. Le site ne dépose aucun cookie propre. Votre progression de lecture et vos réglages restent dans votre navigateur, sauf si vous activez la synchronisation.</p>',
}

def apply(s, lang='en', engagement=False):
    assert 'id="ttsGa4"' not in s, 'GA4 already applied'
    if lang in ('pt', 'fr') and PRIVACY_OLD[lang] not in s:
        import re as _re
        s, _n = _re.subn(r'<p class="cp-small">[^<]*(?:cookies|publicidade|sincronização|publicité|synchronisation)[^<]*</p>', PRIVACY_NEW[lang], s, count=1)
        assert _n == 1, (lang + ' privacy notice', _n)
    else:
        assert s.count(PRIVACY_OLD[lang]) == 1, ('privacy notice', s.count(PRIVACY_OLD[lang]))
        s = s.replace(PRIVACY_OLD[lang], PRIVACY_NEW[lang], 1)
    assert s.count('</body>') == 1
    if engagement:  # dynamic language code (John [t563u]/[t565u]): pt, fr, zh, ... report their own tts_lang
        js = JS.replace('/*__ENG_BEGIN__*/', '').replace('/*__ENG_END__*/', '')
        js = js.replace('__LANG_EXPR__', "(document.documentElement.lang || 'en').toLowerCase().split('-')[0] || 'en'")
    else:
        a, b = JS.index('/*__ENG_BEGIN__*/'), JS.index('/*__ENG_END__*/') + len('/*__ENG_END__*/') + 1
        js = JS[:a] + JS[b:]
        js = js.replace('__LANG_EXPR__', "document.documentElement.lang === 'es' ? 'es' : 'en'")
    return s.replace('</body>', js + '</body>', 1)
