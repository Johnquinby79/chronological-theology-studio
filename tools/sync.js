    // =========================================================================
    // CROSS-DEVICE PROGRESS SYNC (tools/sync.js + tools/sync.css; gated by SYNC_LIVE in build_preview.py; staging only until John approves)
    // Optional 1-click email sign-in (Supabase Auth magic link). While signed in, the reading state (STORAGE_KEY), reader progress
    // (tts-reader-progress-v1), reader font (tts-reader-font-v1), audio preferences (tts-audio-v1) and canon (cts-canon-v1) are merged
    // with the visitor's row in public.user_progress (RLS: each user can read and write only their own row). The personal Groq key
    // (tts_groq_key) is never read or sent. The key below is the project's PUBLISHABLE key (safe in a browser); no secret key is used.
    // supabase-js is pinned (2.49.4, SRI) and is only downloaded when the visitor opens Sync or already has a session.
    // =========================================================================
    (function ctsSync() {
      'use strict';
      var SB_URL = 'https://ymfiguujvopxzylttafd.supabase.co';
      var SB_KEY = 'sb_publishable_g1L9eyqvqD8I5tMAcl7veA_6oWiO_d0';
      var SB_JS = 'https://cdn.jsdelivr.net/npm/@supabase/supabase-js@2.49.4/dist/umd/supabase.min.js';
      var SB_SRI = 'sha384-2zrRDgDHSYB/GN3nFW3fsZXoxEhKIr3N2h63Tc6DEOB9JJdFIu8xMJT2Cph/gBil';
      var SB_STORE = 'sb-ymfiguujvopxzylttafd-auth-token';
      var META_KEY = 'cts-sync-meta-v1';
      var K = { state: 'theology_studio_state_v2', reader: 'tts-reader-progress-v1', readerFont: 'tts-reader-font-v1', audio: 'tts-audio-v1', canon: 'cts-canon-v1' };
      var WATCH = {}; Object.keys(K).forEach(function (f) { WATCH[K[f]] = f; });
      var sb = null, sbLoading = null, user = null, applying = false, dirty = false, timer = 0, busy = false;
      var lastJson = null, lastSynced = 0, lastPull = 0, optIn = false, pendingOptIn = null, syncedFor = null, statusKind = '', statusMsg = '', hashError = '';
      var LS = null; try { LS = window.localStorage; } catch (e) { LS = null; }

      // ---- local storage helpers (writes made while applying a merge are not re-stamped)
      var origSet = Storage.prototype.setItem;
      function rawGet(k) { try { return LS ? LS.getItem(k) : null; } catch (e) { return null; } }
      function rawSet(k, v) { try { if (LS) origSet.call(LS, k, v); } catch (e) { /* storage blocked */ } }
      function readJSON(k) { try { var r = rawGet(k); return r ? JSON.parse(r) : null; } catch (e) { return null; } }
      function meta() { var m = readJSON(META_KEY); if (!m || typeof m !== 'object') m = {}; if (!m.t || typeof m.t !== 'object') m.t = {}; return m; }
      function saveMeta(m) { rawSet(META_KEY, JSON.stringify(m)); }
      function stamp(f) { var m = meta(); m.t[f] = Date.now(); saveMeta(m); }
      try {
        Storage.prototype.setItem = function (k, v) {
          var f = !applying && this === LS ? WATCH[k] : undefined, prev = null;
          if (f) { try { prev = this.getItem(k); } catch (e) { prev = null; } }
          origSet.apply(this, arguments);
          if (f && prev !== String(v)) onLocalChange(f, prev, String(v));
        };
      } catch (e) { /* very old browser: Sync now still works */ }
      function onLocalChange(f, prev, next) {
        if (f === 'state') {
          var a = null, b = null; try { a = JSON.parse(prev || 'null'); b = JSON.parse(next); } catch (e) { /* ignore */ }
          if (!a || !b || a.selectedEraId !== b.selectedEraId || a.selectedThreadId !== b.selectedThreadId || a.selectedSeminarId !== b.selectedSeminarId) stamp('selectedEra');
          stamp('state');
        } else stamp(f);
        schedule();
      }

      // ---- payload: what syncs (never tts_groq_key)
      function pickState(st) {
        st = st || {};
        return { blockStatuses: st.blockStatuses || {}, quizAnswers: st.quizAnswers || {}, quizBatch: st.quizBatch || {}, selectedEraId: st.selectedEraId, selectedThreadId: st.selectedThreadId, selectedSeminarId: st.selectedSeminarId };
      }
      function localPayload() {
        var st = (typeof state === 'object' && state) ? state : readJSON(K.state);
        return { v: 1, state: pickState(st), reader: readJSON(K.reader) || {}, readerFont: rawGet(K.readerFont), audio: readJSON(K.audio), canon: rawGet(K.canon), t: meta().t };
      }
      function tOf(p, f, has) { var t = p && p.t && typeof p.t[f] === 'number' ? p.t[f] : 0; return has ? t : -1; }
      function remoteWins(local, remote, f, lv, rv) { if (rv === null || rv === undefined) return false; return tOf(remote, f, true) > tOf(local, f, lv !== null && lv !== undefined); }
      function mergeProg(x, y) {
        if (!x || typeof x !== 'object') return y; if (!y || typeof y !== 'object') return x;
        var done = (Array.isArray(x.done) ? x.done : []).concat(Array.isArray(y.done) ? y.done : []).filter(function (i, k, a) { return Number.isInteger(i) && a.indexOf(i) === k; }).sort(function (a, b) { return a - b; });
        var frac = {}; [x.frac || {}, y.frac || {}].forEach(function (o) { Object.keys(o).forEach(function (k) { var v = +o[k] || 0; if (!(k in frac) || v > frac[k]) frac[k] = v; }); });
        var xl = +x.last || 0, yl = +y.last || 0, further = (yl > xl || (yl === xl && (+y.pos || 0) > (+x.pos || 0))) ? y : x;
        return Object.assign({}, further, { done: done, frac: frac });
      }
      function merge(local, remote) {
        remote = remote && typeof remote === 'object' ? remote : {};
        var ls = local.state || {}, rs = pickState(remote.state), out = { v: 1, t: {} };
        var remoteNewerState = tOf(remote, 'state', true) > tOf(local, 'state', true);
        var bs = {}, ids = Object.keys(Object.assign({}, rs.blockStatuses, ls.blockStatuses)), readingL = null, readingR = null;
        ids.forEach(function (id) {
          var a = ls.blockStatuses && ls.blockStatuses[id], b = rs.blockStatuses[id];
          if (a === 'completed' || b === 'completed') bs[id] = 'completed';
          else { bs[id] = 'upcoming'; if (a === 'reading') readingL = id; if (b === 'reading') readingR = id; }
        });
        var reading = remoteNewerState ? (readingR || readingL) : (readingL || readingR);
        if (reading && bs[reading] !== 'completed') bs[reading] = 'reading';
        var older = remoteNewerState ? ls : rs, newer = remoteNewerState ? rs : ls;
        var qb = {}; [ls.quizBatch || {}, rs.quizBatch || {}].forEach(function (o) { Object.keys(o).forEach(function (k) { if (!(k in qb) || o[k] > qb[k]) qb[k] = o[k]; }); });
        var sel = remoteWins(local, remote, 'selectedEra', ls.selectedEraId, rs.selectedEraId) ? rs : ls;
        out.state = { blockStatuses: bs, quizAnswers: Object.assign({}, older.quizAnswers, newer.quizAnswers), quizBatch: qb, selectedEraId: sel.selectedEraId, selectedThreadId: sel.selectedThreadId, selectedSeminarId: sel.selectedSeminarId };
        var rd = {}, lr = local.reader || {}, rr = (remote.reader && typeof remote.reader === 'object') ? remote.reader : {};
        Object.keys(Object.assign({}, rr, lr)).forEach(function (id) { rd[id] = mergeProg(lr[id], rr[id]); });
        out.reader = rd;
        ['readerFont', 'audio', 'canon'].forEach(function (f) { out[f] = remoteWins(local, remote, f, local[f], remote[f]) ? remote[f] : (local[f] !== null && local[f] !== undefined ? local[f] : (remote[f] === undefined ? null : remote[f])); });
        [local.t || {}, remote.t || {}].forEach(function (o) { Object.keys(o).forEach(function (k) { if (typeof o[k] === 'number' && (!(k in out.t) || o[k] > out.t[k])) out.t[k] = o[k]; }); });
        return out;
      }
      function same(a, b) { var x = Object.assign({}, a, { t: null }), y = Object.assign({}, b, { t: null }); return JSON.stringify(x) === JSON.stringify(y); }
      function applyPayload(m) {
        var y = window.scrollY, changed = false;
        applying = true; window.ttsSyncApplying = true;
        try {
          var before = localPayload();
          if (JSON.stringify(m.reader) !== JSON.stringify(before.reader)) { rawSet(K.reader, JSON.stringify(m.reader)); changed = true; }
          if (m.readerFont !== null && m.readerFont !== before.readerFont) { rawSet(K.readerFont, String(m.readerFont)); changed = true; }
          if (m.audio && JSON.stringify(m.audio) !== JSON.stringify(before.audio)) { rawSet(K.audio, JSON.stringify(m.audio)); changed = true; }
          var stateChanged = JSON.stringify(m.state) !== JSON.stringify(before.state);
          if (stateChanged && typeof sanitizeState === 'function') {
            var defaults = Object.assign({}, state, { blockStatuses: buildDefaultBlockStatuses(), quizAnswers: {}, quizBatch: {} });
            state = sanitizeState(Object.assign({}, state, m.state, { activeTab: state.activeTab, lastExport: state.lastExport }), defaults);
            saveState(); changed = true;
          }
          if (m.canon && typeof CANON !== 'undefined' && m.canon !== CANON && typeof canonSet === 'function') { canonSet(m.canon); changed = true; }
          else if (stateChanged && typeof renderAll === 'function') renderAll();
          var mm = meta(); mm.t = m.t; saveMeta(mm);
        } finally { applying = false; window.ttsSyncApplying = false; }
        if (changed) { window.scrollTo(0, y); if (typeof showToast === 'function') showToast('Progress synced from your other devices.'); }
        return changed;
      }

      // ---- Supabase
      function loadSb() {
        if (sb) return Promise.resolve(sb);
        if (sbLoading) return sbLoading;
        sbLoading = new Promise(function (resolve, reject) {
          var s = document.createElement('script');
          s.src = SB_JS; s.integrity = SB_SRI; s.crossOrigin = 'anonymous'; s.async = true;
          s.onload = function () {
            try {
              sb = window.supabase.createClient(SB_URL, SB_KEY, { auth: { detectSessionInUrl: true, persistSession: true, autoRefreshToken: true, flowType: 'implicit' } });
              sb.auth.onAuthStateChange(function (event, session) { setTimeout(function () { onAuth(event, session); }, 0); });
              resolve(sb);
            } catch (e) { sbLoading = null; reject(e); }
          };
          s.onerror = function () { sbLoading = null; s.remove(); reject(new Error('The sync service could not be reached. Check your connection and try again.')); };
          document.head.appendChild(s);
        });
        return sbLoading;
      }
      function onAuth(event, session) {
        var u = session && session.user ? session.user : null;
        user = u;
        if (!u) { syncedFor = null; lastJson = null; render(); return; }
        if (syncedFor !== u.id) {
          syncedFor = u.id;
          var md = u.user_metadata || {};
          if (md.updates_opt_in === true) optIn = true;
          syncNow(true);
        }
        render();
      }
      async function pullMerge(first) {
        var r = await sb.from('user_progress').select('payload,updates_opt_in,updated_at').eq('user_id', user.id).maybeSingle();
        if (r.error) throw r.error;
        lastPull = Date.now();
        if (!r.data) { if (first && optIn) pendingOptIn = true; return; }
        optIn = !!r.data.updates_opt_in;
        var local = localPayload(), merged = merge(local, r.data.payload || {});
        if (!same(merged, local)) applyPayload(merged);
        else { var mm = meta(); mm.t = merged.t; saveMeta(mm); }
      }
      async function push() {
        var p = localPayload(), rec = { user_id: user.id, payload: p, updated_at: new Date().toISOString() };
        if (pendingOptIn !== null) rec.updates_opt_in = pendingOptIn;
        var r = await sb.from('user_progress').upsert(rec, { onConflict: 'user_id' });
        if (r.error) throw r.error;
        if (pendingOptIn !== null) { optIn = pendingOptIn; pendingOptIn = null; }
        lastJson = JSON.stringify(Object.assign({}, p, { t: null })); lastSynced = Date.now(); dirty = false;
      }
      async function syncNow(first) {
        if (!user || !sb) return;
        if (busy) { dirty = true; return; }
        if (navigator.onLine === false) { dirty = true; setStatus('offline'); return; }
        busy = true; setStatus('syncing');
        try { await pullMerge(first); await push(); setStatus('ok'); }
        catch (e) { dirty = true; setStatus('error', e && e.message); }
        finally { busy = false; }
        if (dirty && statusKind === 'ok') schedule();
      }
      function schedule() {
        if (!user) return;
        dirty = true;
        clearTimeout(timer);
        timer = setTimeout(function () {
          var j = JSON.stringify(Object.assign({}, localPayload(), { t: null }));
          if (j === lastJson && pendingOptIn === null) { dirty = false; return; }
          syncNow(false);
        }, 1500);
      }

      // ---- UI
      var overlay = null, trigger = null, els = {};
      function fmtTime(ms) { try { return new Date(ms).toLocaleTimeString([], { hour: 'numeric', minute: '2-digit' }); } catch (e) { return ''; } }
      function setStatus(kind, msg) { statusKind = kind; statusMsg = msg || ''; render(); }
      function statusText() {
        if (statusKind === 'syncing') return 'Syncing…';
        if (statusKind === 'offline') return 'You’re offline. Your progress is saved in this browser and will sync when you’re back online.';
        if (statusKind === 'error') return 'Couldn’t sync just now (' + (statusMsg || 'network error') + '). Your progress is safe in this browser; try Sync now again in a moment.';
        if (statusKind === 'ok' && lastSynced) return 'Synced · last synced at ' + fmtTime(lastSynced) + '.';
        if (statusKind === 'sent') return statusMsg;
        if (statusKind === 'formerr') return statusMsg;
        return user ? 'Signed in. Syncing turns on automatically.' : '';
      }
      function build() {
        overlay = document.createElement('div');
        overlay.className = 'cts-sync-overlay'; overlay.hidden = true;
        overlay.innerHTML = '<div class="cts-sync-dialog" role="dialog" aria-modal="true" aria-labelledby="ctsSyncTitle">' +
          '<div class="cts-sync-head"><h2 id="ctsSyncTitle">Sync across devices</h2><button type="button" class="cts-sync-x" aria-label="Close">×</button></div>' +
          '<div id="ctsSyncOut"><p id="ctsSyncDescOut" class="cts-sync-p">Sign in with a 1-click email link—no password needed—to keep your reading progress, reader position, canon, and audio preferences synced across all your devices.</p>' +
          '<form id="ctsSyncForm" novalidate><label for="ctsSyncEmail" class="cts-sync-label">Email address</label>' +
          '<input id="ctsSyncEmail" class="cts-sync-input" type="email" name="email" autocomplete="email" inputmode="email" autocapitalize="off" spellcheck="false" required aria-describedby="ctsSyncStatus">' +
          '<label class="cts-sync-check"><input type="checkbox" id="ctsSyncOptOut"> <span>Send occasional Theology Timeline Studio updates (optional)</span></label>' +
          '<div class="cts-sync-actions"><button type="submit" class="cts-sync-primary" id="ctsSyncSend">Send sign-in link</button><button type="button" class="cts-sync-secondary" id="ctsSyncNotNow" hidden>Not now</button></div></form>' +
          '<p id="ctsSyncPrivacy" class="cts-sync-privacy">Your email is used only to sign you in and sync your progress. We never sell or share it, and any personal Groq key stays only in this browser.</p></div>' +
          '<div id="ctsSyncIn" hidden><p id="ctsSyncDescIn" class="cts-sync-p">Signed in as <strong id="ctsSyncWho"></strong>. Your reading progress, reader position, canon, and audio preferences sync automatically.</p>' +
          '<label class="cts-sync-check"><input type="checkbox" id="ctsSyncOptIn"> <span>Send occasional Theology Timeline Studio updates (optional)</span></label>' +
          '<div class="cts-sync-row"><button type="button" class="cts-sync-primary" id="ctsSyncNow">Sync now</button><button type="button" class="cts-sync-secondary" id="ctsSyncSignOut">Sign out</button></div>' +
          '<p class="cts-sync-privacy">Signing out stops syncing on this device; your progress stays in this browser.</p></div>' +
          '<p id="ctsSyncStatus" class="cts-sync-status" role="status" aria-live="polite"></p></div>';
        document.body.appendChild(overlay);
        ['ctsSyncTitle', 'ctsSyncDescOut', 'ctsSyncNotNow', 'ctsSyncPrivacy', 'ctsSyncOut', 'ctsSyncIn', 'ctsSyncWho', 'ctsSyncStatus', 'ctsSyncEmail', 'ctsSyncOptOut', 'ctsSyncOptIn', 'ctsSyncSend', 'ctsSyncNow', 'ctsSyncSignOut', 'ctsSyncForm'].forEach(function (id) { els[id] = document.getElementById(id); });
        els.dialog = overlay.firstChild;
        overlay.querySelector('.cts-sync-x').addEventListener('click', close);
        overlay.addEventListener('mousedown', function (e) { if (e.target === overlay) close(); });
        overlay.addEventListener('keydown', function (e) {
          if (e.key === 'Escape') { e.preventDefault(); close(); return; }
          if (e.key !== 'Tab') return;
          var f = Array.prototype.filter.call(els.dialog.querySelectorAll('button, input, a[href]'), function (x) { return !x.disabled && x.offsetParent !== null; });
          if (!f.length) return;
          if (e.shiftKey && document.activeElement === f[0]) { e.preventDefault(); f[f.length - 1].focus(); }
          else if (!e.shiftKey && document.activeElement === f[f.length - 1]) { e.preventDefault(); f[0].focus(); }
        });
        els.ctsSyncForm.addEventListener('submit', sendLink);
        els.ctsSyncNotNow.addEventListener('click', close);
        els.dialog.setAttribute('tabindex', '-1');
        els.ctsSyncNow.addEventListener('click', function () { syncNow(false); });
        els.ctsSyncSignOut.addEventListener('click', async function () {
          try { if (sb) await sb.auth.signOut({ scope: 'local' }); } catch (e) { /* offline: the local session is cleared anyway */ }
          user = null; syncedFor = null; setStatus('', ''); if (els.ctsSyncEmail) els.ctsSyncEmail.focus();
        });
        els.ctsSyncOptIn.addEventListener('change', function () { pendingOptIn = els.ctsSyncOptIn.checked; syncNow(false); });
      }
      async function sendLink(e) {
        e.preventDefault();
        var email = (els.ctsSyncEmail.value || '').trim();
        if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) { els.ctsSyncEmail.setAttribute('aria-invalid', 'true'); setStatus('formerr', 'Please enter a valid email address.'); els.ctsSyncEmail.focus(); return; }
        els.ctsSyncEmail.removeAttribute('aria-invalid');
        if (navigator.onLine === false) { setStatus('formerr', 'You’re offline. Connect to the internet and try again.'); return; }
        els.ctsSyncSend.disabled = true; setStatus('formerr', 'Sending…');
        try {
          await loadSb();
          var r = await sb.auth.signInWithOtp({ email: email, options: { emailRedirectTo: location.origin + location.pathname, shouldCreateUser: true, data: { updates_opt_in: !!els.ctsSyncOptOut.checked } } });
          if (r.error) throw r.error;
          promptMarkUsed();
          setStatus('sent', 'Check your inbox at ' + email + ' and tap the sign-in link on this or any device. You can close this window.');
        } catch (err) {
          setStatus('formerr', 'The sign-in link couldn’t be sent (' + ((err && err.message) || 'network error') + '). Please try again in a few minutes.');
        } finally { els.ctsSyncSend.disabled = false; }
      }
      function render() {
        var on = !!user;
        // Progress Card helper text follows the sign-in state (John [pt233u]-[pt234u]).
        if (window.CTS_SYNC_SIGNED_IN !== on) {
          window.CTS_SYNC_SIGNED_IN = on;
          try { if (typeof renderStorageNotice === 'function') renderStorageNotice(); } catch (e) { /* optional */ }
        }
        document.querySelectorAll('[data-cts-sync]').forEach(function (b) {
          b.classList.toggle('is-on', on);
          if (b.id === 'ctsSyncBtn2') {
            b.setAttribute('aria-label', on ? 'Synced: sync progress across devices, signed in' : 'Sync progress across devices');
            var dot = b.querySelector('.cts-sync-dot');
            b.textContent = ''; b.appendChild(document.createTextNode(on ? 'Synced' : 'Sync progress')); if (dot) b.appendChild(dot);
          }
          if (b.id === 'ctsSyncStartLink') {
            b.textContent = '';
            if (on) { var d = document.createElement('span'); d.className = 'cts-sync-dot'; d.setAttribute('aria-hidden', 'true'); b.appendChild(d); }
            b.appendChild(document.createTextNode(on ? 'Progress synced' : 'Returning reader? Sync your progress'));
          }
        });
        if (!overlay) return;
        els.ctsSyncOut.hidden = on; els.ctsSyncIn.hidden = !on;
        var ap = autoMode && !on;
        els.dialog.classList.toggle('is-prompt', ap);
        els.ctsSyncTitle.textContent = ap ? AUTO_TITLE : 'Sync across devices';
        els.ctsSyncDescOut.textContent = ap ? AUTO_BODY : MANUAL_BODY;
        els.ctsSyncPrivacy.textContent = ap ? AUTO_PRIVACY : MANUAL_PRIVACY;
        els.ctsSyncNotNow.hidden = !ap;
        els.dialog.setAttribute('aria-describedby', on ? 'ctsSyncDescIn' : 'ctsSyncDescOut');
        if (on) { els.ctsSyncWho.textContent = user.email || 'your account'; els.ctsSyncOptIn.checked = pendingOptIn !== null ? pendingOptIn : optIn; els.ctsSyncNow.disabled = busy; }
        var t = hashError || statusText();
        els.ctsSyncStatus.textContent = t;
        els.ctsSyncStatus.className = 'cts-sync-status' + ((statusKind === 'error' || statusKind === 'offline' || hashError || (statusKind === 'formerr' && /valid|couldn|offline/.test(statusMsg))) ? ' is-warn' : (statusKind === 'ok' || statusKind === 'sent' ? ' is-ok' : ''));
      }
      function open(e) {
        autoMode = false; pendingShow = false; promptMarkUsed();
        trigger = (e && e.currentTarget) || document.activeElement;
        if (!overlay) build();
        overlay.hidden = false; document.documentElement.classList.add('cts-sync-lock');
        render();
        var first = user ? els.ctsSyncNow : els.ctsSyncEmail;
        setTimeout(function () { (first || els.dialog).focus(); }, 0);
        loadSb().catch(function (err) { if (!user) setStatus('formerr', err.message); });
      }
      function close() {
        if (!overlay || overlay.hidden) return;
        if (autoMode) { autoMode = false; if (!user) promptDismiss(); }
        overlay.hidden = true; document.documentElement.classList.remove('cts-sync-lock'); hashError = '';
        if (trigger && typeof trigger.focus === 'function') trigger.focus();
      }

      // ---- Sync prompt (automatic nudge; John [t223u]-[t224u]): benefit-first dialog once the visitor has engaged with reading on Tab 1.
      // Visit cadence in localStorage tts_sync_prompt_state { visits, dismissals, lastPromptVisit, used }: visit 1 eligible, visit 2 skipped,
      // visit 3 (visits >= 3) eligible once more if dismissed once; after a 2nd dismissal it never auto-prompts again on this browser.
      // Never auto-prompts when signed in or after the visitor opened / submitted Sync manually. Triggers: a reading block status button,
      // closing the Read here reader, or 20 s after the first lesson/era/block interaction on Tab 1; deferred while the reader is open,
      // while any <audio> plays, or while another tab is showing.
      var PROMPT_KEY = 'tts_sync_prompt_state', VISIT_FLAG = 'tts_sync_visit_counted', SHOWN_FLAG = 'tts_sync_prompt_shown', ENGAGE_MS = 20000;
      var AUTO_TITLE = 'Save your reading progress across devices';
      var AUTO_BODY = 'You\u2019re making real progress\u2014want to keep your place across your phone, tablet, and computer? Sign in with a free 1-click email link (no password needed) so your completed readings, reader position, canon, and audio preferences stay synced automatically.';
      var AUTO_PRIVACY = 'Your email is used only to send your sign-in link and sync your progress\u2014never sold or shared. Any personal Groq key stays strictly in this browser.';
      var MANUAL_BODY = 'Sign in with a 1-click email link\u2014no password needed\u2014to keep your reading progress, reader position, canon, and audio preferences synced across all your devices.';
      var MANUAL_PRIVACY = 'Your email is used only to sign you in and sync your progress. We never sell or share it, and any personal Groq key stays only in this browser.';
      var autoMode = false, pendingShow = false, engageTimer = 0, engageArmed = false, readerWasOpen = false, promptReady = false, playing = [];
      function pstate() { var s = readJSON(PROMPT_KEY); if (!s || typeof s !== 'object') s = {}; return { visits: +s.visits || 0, dismissals: +s.dismissals || 0, lastPromptVisit: +s.lastPromptVisit || 0, used: !!s.used }; }
      function psave(s) { rawSet(PROMPT_KEY, JSON.stringify(s)); }
      function ssGet(k) { try { return sessionStorage.getItem(k); } catch (e) { return null; } }
      function ssSet(k, v) { try { sessionStorage.setItem(k, v); } catch (e) { /* ignore */ } }
      function promptMarkUsed() { if (!promptReady) return; var s = pstate(); if (!s.used) { s.used = true; psave(s); } }
      function promptDismiss() { var s = pstate(); s.dismissals += 1; s.lastPromptVisit = s.visits; psave(s); }
      function promptSignedIn() { return !!user || !!rawGet(SB_STORE); }
      function promptEligible() {
        var s = pstate();
        if (promptSignedIn() || s.used || s.dismissals >= 2) return false;
        if (ssGet(SHOWN_FLAG) === '1') return false;
        if (s.visits === 1) return s.dismissals === 0;
        if (s.visits === 2) return false;
        return s.visits >= 3 && (s.dismissals === 1 || (s.dismissals === 0 && s.lastPromptVisit === 0));
      }
      function onTimeline() { var v = document.getElementById('view-timeline'); return !!(v && !v.classList.contains('hidden')); }
      function readerOpen() { return !!document.querySelector('.rdr-overlay') || document.documentElement.classList.contains('rdr-lock'); }
      function audioBusy() {
        playing = playing.filter(function (a) { return !a.paused && !a.ended; });
        if (playing.length) return true;
        var all = document.querySelectorAll('audio');
        for (var i = 0; i < all.length; i++) if (!all[i].paused && !all[i].ended) return true;
        return false;
      }
      function otherDialogOpen() { return !!document.querySelector('[aria-modal="true"]:not(.cts-sync-dialog):not(.rdr-panel)'); }
      function promptTryShow() {
        if (!pendingShow || !promptReady) return;
        if (!promptEligible()) { pendingShow = false; return; }
        if (!onTimeline() || readerOpen() || audioBusy() || otherDialogOpen()) return;
        if (overlay && !overlay.hidden) return;
        pendingShow = false;
        openPrompt();
      }
      function promptArm(why) { if (!promptEligible()) return; pendingShow = true; setTimeout(promptTryShow, why === 'reader' ? 60 : 250); }
      function promptEngage() {
        if (engageArmed || !promptEligible() || !onTimeline()) return;
        engageArmed = true;
        engageTimer = setTimeout(function () { promptArm('timer'); }, ENGAGE_MS);
      }
      function openPrompt() {
        if (!overlay) build();
        trigger = document.activeElement && document.activeElement !== document.body ? document.activeElement : document.getElementById('ctsSyncBtn');
        autoMode = true;
        ssSet(SHOWN_FLAG, '1');
        if (statusKind === 'formerr' || statusKind === 'sent') setStatus('', '');
        overlay.hidden = false; document.documentElement.classList.add('cts-sync-lock');
        render();
        setTimeout(function () { els.dialog.focus(); }, 0);
        loadSb().then(function () { if (user && autoMode) { autoMode = false; close(); } }).catch(function () { /* offline: the prompt still explains Sync */ });
      }
      function promptInit() {
        var s = pstate();
        if (ssGet(VISIT_FLAG) !== '1') { s.visits += 1; psave(s); ssSet(VISIT_FLAG, '1'); }
        promptReady = true;
        document.addEventListener('click', function (e) {
          var t = e.target; if (!t || !t.closest) return;
          if (t.closest('.cts-sync-overlay') || t.closest('[data-cts-sync]')) return;
          if (t.closest('.rdr-overlay')) return;
          if (!onTimeline()) return;
          var st = t.closest('.status-btn');
          if (st) { if (st.getAttribute('data-status') !== 'upcoming') promptArm('status'); else promptEngage(); return; }
          if (t.closest('#view-timeline')) promptEngage();
        }, true);
        document.addEventListener('play', function (e) { if (e.target && e.target.tagName === 'AUDIO' && playing.indexOf(e.target) < 0) playing.push(e.target); }, true);
        ['pause', 'ended'].forEach(function (ev) { document.addEventListener(ev, function (e) { if (e.target && e.target.tagName === 'AUDIO') { playing = playing.filter(function (a) { return a !== e.target; }); setTimeout(promptTryShow, 300); } }, true); });
        var mo = new MutationObserver(function () {
          var open = readerOpen();
          if (readerWasOpen && !open) promptArm('reader');
          readerWasOpen = open;
          if (!open) promptTryShow();
        });
        mo.observe(document.documentElement, { attributes: true, attributeFilter: ['class'] });
        mo.observe(document.body, { childList: true, subtree: false });
        var tv = document.getElementById('view-timeline');
        if (tv) new MutationObserver(function () { promptTryShow(); }).observe(tv, { attributes: true, attributeFilter: ['class'] });
        readerWasOpen = readerOpen();
      }

      // Placement (John [t225u]-[t226u]): no Sync button in the header; the prominent "Sync progress" pill lives on the Tab 1 Progress Card
      // (the former "Sync across devices" button), plus a quiet "Returning reader? Sync your progress" link under "Begin with Era 1" on Start Here.
      function placeButtons() {
        var hb = document.getElementById('ctsSyncBtn'); if (hb) hb.remove();
        var b2 = document.getElementById('ctsSyncBtn2');
        if (b2) { b2.className = 'cts-sync-btn2 cts-sync-pill'; }
        var begin = document.querySelector('#view-start .canon-begin');
        if (begin && !document.getElementById('ctsSyncStartLink')) {
          var p = document.createElement('p'); p.className = 'cts-sync-start';
          var a = document.createElement('button'); a.type = 'button'; a.id = 'ctsSyncStartLink'; a.className = 'cts-sync-link';
          a.setAttribute('data-cts-sync', ''); a.setAttribute('aria-haspopup', 'dialog');
          p.appendChild(a); begin.appendChild(p);
        }
      }
      function init() {
        placeButtons();
        document.querySelectorAll('[data-cts-sync]').forEach(function (b) { b.addEventListener('click', open); });
        var h = location.hash || '';
        if (/error_description=/.test(h)) {
          var p = new URLSearchParams(h.slice(1));
          hashError = 'That sign-in link didn’t work (' + (p.get('error_description') || 'it may have expired').replace(/\+/g, ' ') + '). Enter your email to get a new one.';
          try { history.replaceState(null, '', location.pathname + location.search); } catch (e) { /* ignore */ }
          open();
        }
        if (/access_token=/.test(h) || rawGet(SB_STORE)) loadSb().catch(function () { /* offline: stays local */ });
        window.addEventListener('online', function () { if (user && dirty) syncNow(false); });
        window.addEventListener('offline', function () { if (user) setStatus('offline'); });
        document.addEventListener('visibilitychange', function () { if (document.visibilityState === 'visible' && user && Date.now() - lastPull > 30000) syncNow(false); });
        render();
        try { promptInit(); } catch (e) { /* the prompt is optional */ }
      }
      try { init(); } catch (e) { /* sync is optional: never break the page */ }
    })();
