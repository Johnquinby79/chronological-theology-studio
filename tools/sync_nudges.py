# Sync & Community accolades nudges (2026-12-19, staging only until SYNC_NUDGES_LIVE = True).
# Priority 1: B1 (otherDialogOpen visibility fix), A1-A6 (Start Here layout + welcoming copy + directional consistency),
#             B2 (strip "Add your name"), B3 (Tab 4 Community card directly below Badges), B4 (accented Latin display names).
# Priority 2: Post-Sync optional display-name step inside #ctsSyncIn wired to community_opt_in + GA4 tts_community_opt_in.
# Priority 3: Gentle in-moment nudges (badge toast Sync link, Tab 1 inline rhythm/return card, 2nd badge/Audio Listener
#             celebration nudge, signed-in Community prompt) with 7-day cooldown after 1 dismissal and stop after 2.
import re

CSS = """<style id="ttsSyncNudgesCss">
  .sn-comm-note { margin-top: 0.75rem !important; padding-top: 0.65rem; border-top: 1px dashed #e7e5e4; font-size: 0.84rem !important; }
  .sn-inline-link { border: 0; background: none; padding: 0; color: #b45309; font: inherit; font-weight: 700; text-decoration: underline; text-underline-offset: 2px; cursor: pointer; }
  .sn-inline-link:hover { color: #78350f; }
  .sn-return-line { margin-top: 0.65rem; display: flex; align-items: flex-start; justify-content: space-between; gap: 0.5rem; padding: 0.6rem 0.75rem; border-radius: 0.65rem; border: 1px solid #fde68a; background: #fffbeb; font-size: 0.82rem; line-height: 1.45; color: #44403c; }
  .sn-return-line[hidden] { display: none; }
  .sn-x { flex: 0 0 auto; border: 0; background: transparent; color: #78716c; font-size: 1.1rem; line-height: 1; min-width: 32px; min-height: 32px; border-radius: 0.4rem; cursor: pointer; display: inline-flex; align-items: center; justify-content: center; }
  .sn-x:hover { background: rgba(0, 0, 0, 0.06); color: #1c1917; }
  .sn-card { display: flex; flex-direction: column; gap: 0.65rem; padding: 0.85rem 1rem; border-radius: 0.9rem; border: 1px solid #fcd34d; background: #fffbeb; color: #1c1917; font-size: 0.86rem; line-height: 1.45; }
  .sn-card[hidden] { display: none; }
  .sn-card-top { display: flex; align-items: flex-start; justify-content: space-between; gap: 0.5rem; }
  .sn-card-top p { margin: 0; }
  .sn-card-acts { display: flex; flex-wrap: wrap; gap: 0.5rem; }
  .sn-btn-primary { min-height: 44px; padding: 0.5rem 1rem; border-radius: 0.65rem; border: 1.5px solid #b45309; background: #b45309; color: #fff; font-size: 0.85rem; font-weight: 700; cursor: pointer; }
  .sn-btn-primary:hover { background: #92400e; }
  .sn-btn-quiet { min-height: 44px; padding: 0.5rem 0.9rem; border-radius: 0.65rem; border: 1px solid #d6d3d1; background: #fff; color: #44403c; font-size: 0.85rem; font-weight: 600; cursor: pointer; }
  .sn-btn-quiet:hover { background: #f5f5f4; }
  .sn-postsync { margin: 0.9rem 0; padding: 0.85rem 0.95rem; border-radius: 0.75rem; border: 1px solid #fcd34d; background: #fffbeb; }
  .sn-postsync[hidden] { display: none; }
  .sn-postsync-h { margin: 0 0 0.35rem; font-size: 0.9rem; font-weight: 700; color: #1c1917; }
  .sn-postsync-p { margin: 0 0 0.55rem; font-size: 0.8rem; line-height: 1.45; color: #57534e; }
  .sn-postsync-row { display: flex; flex-wrap: wrap; gap: 0.5rem; margin-top: 0.55rem; }
  .sn-postsync-msg { margin: 0.4rem 0 0; font-size: 0.78rem; min-height: 1.1em; color: #57534e; }
  .sn-postsync-msg.err { color: #b91c1c; }
  .sn-postsync-msg.ok { color: #15803d; }
  .eng-toast-sync { border: 0; background: none; color: #b45309; font: inherit; font-weight: 800; text-decoration: underline; cursor: pointer; padding: 0.2rem; }
  html.tts-dark .sn-comm-note { border-top-color: #514c48; }
  html.tts-dark .sn-inline-link, html.tts-dark .eng-toast-sync { color: #f0a871 !important; }
  html.tts-dark .sn-return-line, html.tts-dark .sn-card, html.tts-dark .sn-postsync { background: #332c19; border-color: #8a742e; color: #dbd8d4; }
  html.tts-dark .sn-postsync-h { color: #f5f5f4; }
  html.tts-dark .sn-postsync-p { color: #c8c3bc; }
  html.tts-dark .sn-x { color: #a8a29e; }
  html.tts-dark .sn-x:hover { background: rgba(255, 255, 255, 0.08); color: #f5f5f4; }
  html.tts-dark .sn-btn-quiet { background: #262220; border-color: #57524d; color: #dbd8d4; }
  html.tts-dark .sn-postsync-msg.err { color: #fca5a5; }
  html.tts-dark .sn-postsync-msg.ok { color: #86efac; }
</style>
"""

JS = r"""<script id="ttsSyncNudgesJs">
(function ttsSyncNudges() {
  'use strict';
  var LANG = (document.documentElement.getAttribute('lang') || 'en').slice(0, 2) === 'es' ? 'es' : 'en';
  var DISMISS_KEY = 'tts-nudge-dismiss-v1', PROMPT_KEY = 'tts_sync_prompt_state', COOLDOWN_MS = 7 * 86400000;
  var T = {
    en: {
      retLine: 'Welcome back. Your progress is saved on this device.',
      retCta: 'Sync it to keep it safe',
      dismiss: 'Dismiss',
      rhythm: 'You are building a study rhythm. Sync your progress so your readings and badges stay safe on every device.',
      retCard: 'Welcome back. Your progress and badges are saved on this device. Sync to keep them safe on every device.',
      setSync: 'Set up Sync',
      notNow: 'Not now',
      toastSync: 'Sync',
      badgeUnlocked: function (n) { return '🏅 ' + n + ' unlocked. Celebrate your milestones with other readers: sync and add your display name.'; },
      badgeUnlockedSigned: function (n) { return '🏅 ' + n + ' unlocked. Celebrate your milestones with other readers.'; },
      addName: 'Add your name',
      psHead: 'Want your milestones celebrated? Pick a display name',
      psSub: 'Optional. Only your display name and milestone appear in the celebration strip on Tab 1. Never your email.',
      psPh: 'Display name (2 to 24 characters)',
      psJoin: 'Join',
      psSkip: 'Skip',
      psJoined: function (n) { return 'You are in. New milestones will be shared as ' + n + '.'; }
    },
    es: {
      retLine: 'Te damos la bienvenida de nuevo. Tu progreso se guarda en este dispositivo.',
      retCta: 'Sincronízalo para protegerlo',
      dismiss: 'Cerrar',
      rhythm: 'Estás creando un buen ritmo de estudio. Sincroniza tu progreso para que tus lecturas e insignias estén seguras en todos tus dispositivos.',
      retCard: 'Qué bueno verte de nuevo. Tu progreso y tus insignias se guardan en este dispositivo. Sincroniza para protegerlos en todos tus dispositivos.',
      setSync: 'Sincronizar',
      notNow: 'Ahora no',
      toastSync: 'Sincronizar',
      badgeUnlocked: function (n) { return '🏅 Insignia ' + n + ' desbloqueada. Celebra tus logros con otros lectores: sincroniza y agrega tu nombre visible.'; },
      badgeUnlockedSigned: function (n) { return '🏅 Insignia ' + n + ' desbloqueada. Celebra tus logros con otros lectores.'; },
      addName: 'Agrega tu nombre',
      psHead: '¿Quieres que tus logros se celebren? Elige un nombre visible',
      psSub: 'Opcional. Solo tu nombre visible y el logro aparecen en la franja de celebraciones de la pestaña 1. Nunca tu correo.',
      psPh: 'Nombre visible (de 2 a 24 caracteres)',
      psJoin: 'Unirme',
      psSkip: 'Omitir',
      psJoined: function (n) { return 'Listo. Tus nuevos logros se compartirán como ' + n + '.'; }
    }
  }[LANG];

  function readJson(k) { try { var r = localStorage.getItem(k); return r ? JSON.parse(r) : null; } catch (e) { return null; } }
  function writeJson(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) { /* storage blocked */ } }
  function getDismiss() { var d = readJson(DISMISS_KEY); return d && typeof d === 'object' ? d : {}; }
  function canShow(slot) {
    var s = getDismiss()[slot];
    if (!s) return true;
    if ((+s.count || 0) >= 2) return false;
    if ((+s.count || 0) === 1 && Date.now() - (+s.at || 0) < COOLDOWN_MS) return false;
    return true;
  }
  function markDismiss(slot) {
    var d = getDismiss(), s = d[slot] || { count: 0, at: 0 };
    d[slot] = { count: (+s.count || 0) + 1, at: Date.now() };
    writeJson(DISMISS_KEY, d);
  }
  function signedIn() { return window.CTS_SYNC_SIGNED_IN === true; }
  function audioPlaying() {
    var all = document.querySelectorAll('audio');
    for (var i = 0; i < all.length; i++) if (!all[i].paused && !all[i].ended) return true;
    return false;
  }
  function readerOpen() { return !!document.querySelector('.rdr-overlay') || document.documentElement.classList.contains('rdr-lock'); }
  function busy() { return readerOpen() || audioPlaying(); }
  function eng() { return window.ttsEng && typeof window.ttsEng.data === 'function' ? window.ttsEng.data() : {}; }
  function progressCounts() {
    var st = readJson('theology_studio_state_v2') || {}, bs = st.blockStatuses || {}, done = 0, reading = 0;
    Object.keys(bs).forEach(function (k) { if (bs[k] === 'completed') done++; else if (bs[k] === 'reading') reading++; });
    var days = Object.keys((eng().studyDays) || {}).length;
    var badges = Object.keys((eng().badges) || {}).length;
    var ps = readJson(PROMPT_KEY) || {};
    return { done: done, reading: reading, days: days, badges: badges, visits: +ps.visits || 1 };
  }
  function openSync() {
    if (typeof window.ttsSyncOpen === 'function') { window.ttsSyncOpen(); return; }
    var b = document.getElementById('ctsSyncBtn2') || document.getElementById('ssbSyncBtn') || document.getElementById('ctsSyncStartLink');
    if (b) b.click();
  }
  function goCommunity() {
    var tab = document.getElementById('tab-progress'); if (tab) tab.click();
    setTimeout(function () {
      var c = document.getElementById('engCommunity');
      if (c) { c.scrollIntoView({ block: 'start', behavior: typeof ttsMotion === 'function' ? ttsMotion() : 'auto' }); }
      var nm = document.getElementById('engCommName');
      if (nm) nm.focus({ preventScroll: true });
    }, 80);
  }

  function renderStartReturn() {
    var hero = document.getElementById('fnHero'); if (!hero) return;
    var el = document.getElementById('snStartReturn');
    var c = progressCounts();
    var show = !signedIn() && (c.done > 0 || c.reading > 0 || c.days > 0) && canShow('startReturn');
    if (!show) { if (el) el.hidden = true; return; }
    if (!el) {
      el = document.createElement('div'); el.id = 'snStartReturn'; el.className = 'sn-return-line'; el.setAttribute('role', 'region');
      el.innerHTML = '<span>' + T.retLine + ' <button type="button" class="sn-inline-link" data-cts-sync data-sn-open-sync>' + T.retCta + '</button></span>' +
        '<button type="button" class="sn-x" data-sn-dismiss="startReturn" aria-label="' + T.dismiss + '">×</button>';
      var begin = hero.querySelector('.canon-begin');
      if (begin) begin.appendChild(el); else hero.appendChild(el);
    }
    el.hidden = false;
  }

  function renderTab1Card() {
    var strip = document.getElementById('engStrip'); if (!strip || !strip.parentNode) return;
    var el = document.getElementById('snTab1Card');
    var c = progressCounts();
    var eligible = !signedIn() && !busy() && canShow('tab1Inline') && (c.done >= 2 || (c.visits >= 2 && (c.done >= 1 || c.reading >= 1 || c.days >= 1)));
    if (!eligible) { if (el) el.hidden = true; return; }
    var text = c.visits >= 2 ? T.retCard : T.rhythm;
    if (!el) {
      el = document.createElement('div'); el.id = 'snTab1Card'; el.className = 'sn-card'; el.setAttribute('role', 'region');
      el.innerHTML = '<div class="sn-card-top"><p id="snTab1Text"></p><button type="button" class="sn-x" data-sn-dismiss="tab1Inline" aria-label="' + T.dismiss + '">×</button></div>' +
        '<div class="sn-card-acts"><button type="button" class="sn-btn-primary" data-cts-sync data-sn-open-sync>' + T.setSync + '</button>' +
        '<button type="button" class="sn-btn-quiet" data-sn-dismiss="tab1Inline">' + T.notNow + '</button></div>';
      strip.parentNode.insertBefore(el, strip);
    }
    var p = document.getElementById('snTab1Text'); if (p) p.textContent = text;
    el.hidden = false;
  }

  var pendingBadgeName = '';
  function renderBadgeCard() {
    var strip = document.getElementById('engStrip'); if (!strip || !strip.parentNode) return;
    var el = document.getElementById('snBadgeCard');
    var e = eng();
    var optIn = e.community_opt_in === true;
    var show = !!pendingBadgeName && !optIn && !busy() && canShow('badgeComm');
    if (!show) { if (el) el.hidden = true; return; }
    var isSigned = signedIn();
    if (!el) {
      el = document.createElement('div'); el.id = 'snBadgeCard'; el.className = 'sn-card'; el.setAttribute('role', 'region');
      strip.parentNode.insertBefore(el, strip);
    }
    el.innerHTML = '<div class="sn-card-top"><p>' + (isSigned ? T.badgeUnlockedSigned(pendingBadgeName) : T.badgeUnlocked(pendingBadgeName)) + '</p>' +
      '<button type="button" class="sn-x" data-sn-dismiss="badgeComm" aria-label="' + T.dismiss + '">×</button></div>' +
      '<div class="sn-card-acts">' +
      (isSigned
        ? '<button type="button" class="sn-btn-primary" data-sn-go-comm>' + T.addName + '</button>'
        : '<button type="button" class="sn-btn-primary" data-cts-sync data-sn-open-sync>' + T.setSync + '</button>') +
      '<button type="button" class="sn-btn-quiet" data-sn-dismiss="badgeComm">' + T.notNow + '</button></div>';
    el.hidden = false;
  }

  function renderPostSync() {
    var panel = document.getElementById('ctsSyncIn'); if (!panel) return;
    var box = document.getElementById('snPostSyncBox');
    var e = eng();
    var show = signedIn() && e.community_opt_in !== true && canShow('postSyncSkip');
    if (!show) { if (box) box.hidden = true; return; }
    if (!box) {
      box = document.createElement('div'); box.id = 'snPostSyncBox'; box.className = 'sn-postsync';
      box.innerHTML = '<p class="sn-postsync-h">' + T.psHead + '</p><p class="sn-postsync-p">' + T.psSub + '</p>' +
        '<form id="snPostSyncForm" novalidate>' +
        '<input id="snPostSyncName" class="cts-sync-input" type="text" maxlength="24" autocomplete="nickname" spellcheck="false" placeholder="' + T.psPh + '">' +
        '<div class="sn-postsync-row"><button type="submit" class="cts-sync-primary" id="snPostSyncJoin">' + T.psJoin + '</button>' +
        '<button type="button" class="cts-sync-secondary" id="snPostSyncSkip">' + T.psSkip + '</button></div>' +
        '<p id="snPostSyncMsg" class="sn-postsync-msg" role="status" aria-live="polite"></p></form>';
      var foot = panel.querySelector('.cts-sp-foot');
      if (foot) panel.insertBefore(box, foot); else panel.appendChild(box);
      document.getElementById('snPostSyncForm').addEventListener('submit', function (ev) {
        ev.preventDefault();
        var inp = document.getElementById('snPostSyncName'), msg = document.getElementById('snPostSyncMsg');
        if (!window.ttsEng || typeof window.ttsEng.setCommunity !== 'function') return;
        var wasOn = eng().community_opt_in === true;
        var res = window.ttsEng.setCommunity(inp.value);
        if (!res.ok) { msg.textContent = res.msg; msg.className = 'sn-postsync-msg err'; inp.focus(); return; }
        msg.textContent = T.psJoined(res.name); msg.className = 'sn-postsync-msg ok';
        if (!wasOn && typeof window.ttsTrack === 'function') {
          try { window.ttsTrack('tts_community_opt_in', { tts_lang: LANG }); } catch (x) { /* ignore */ }
        }
        setTimeout(function () { if (box) box.hidden = true; }, 1600);
      });
      document.getElementById('snPostSyncSkip').addEventListener('click', function () {
        markDismiss('postSyncSkip');
        box.hidden = true;
      });
    }
    var inp0 = document.getElementById('snPostSyncName');
    if (inp0 && !inp0.value && e.community_display_name) inp0.value = e.community_display_name;
    box.hidden = false;
  }

  var knownBadges = null;
  function checkBadges(initial) {
    var b = (eng().badges) || {}, ids = Object.keys(b);
    if (!knownBadges) { knownBadges = ids.slice(); return; }
    var newly = ids.filter(function (id) { return knownBadges.indexOf(id) < 0; });
    if (!newly.length) return;
    newly.forEach(function (id) { knownBadges.push(id); });
    if (initial) return;
    var triggerId = newly.indexOf('audio-listener') >= 0 ? 'audio-listener' : (ids.length >= 2 ? newly[newly.length - 1] : '');
    if (triggerId && window.ttsEng && typeof window.ttsEng.badgeName === 'function') {
      pendingBadgeName = window.ttsEng.badgeName(triggerId);
      renderBadgeCard();
    }
  }

  document.addEventListener('click', function (e) {
    var t = e.target && e.target.closest ? e.target : null; if (!t) return;
    var go = t.closest('[data-sn-go-comm]');
    if (go) { e.preventDefault(); goCommunity(); return; }
    var op = t.closest('[data-sn-open-sync]');
    if (op) { e.preventDefault(); openSync(); return; }
    var dm = t.closest('[data-sn-dismiss]');
    if (dm) {
      e.preventDefault();
      var slot = dm.getAttribute('data-sn-dismiss');
      markDismiss(slot);
      if (slot === 'badgeComm') pendingBadgeName = '';
      renderAll();
    }
  });

  function renderAll() {
    renderStartReturn();
    renderTab1Card();
    renderBadgeCard();
    renderPostSync();
  }

  function start() {
    checkBadges(true);
    renderAll();
    new MutationObserver(function () { renderPostSync(); renderTab1Card(); renderBadgeCard(); }).observe(document.body, { childList: true, subtree: false });
    new MutationObserver(function () { renderTab1Card(); renderBadgeCard(); }).observe(document.documentElement, { attributes: true, attributeFilter: ['class'] });
    ['pause', 'ended'].forEach(function (ev) {
      document.addEventListener(ev, function (e) {
        if (e.target && e.target.tagName === 'AUDIO') setTimeout(function () { checkBadges(false); renderBadgeCard(); renderTab1Card(); }, 350);
      }, true);
    });
    setInterval(function () { checkBadges(false); renderAll(); }, 1000);
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', start); else start();
  window.ttsSyncNudges = { render: renderAll, canShow: canShow, dismiss: markDismiss };
})();
</script>
"""

SSB_CARD_EN = (
    '          <div class="ssb-card" id="ssbSyncCard">\n'
    '            <h4><span class="ssb-ic" aria-hidden="true"><svg aria-hidden="true" focusable="false" viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 12a9 9 0 0 1-15.5 6.2L3 16"/><path d="M3 21v-5h5"/><path d="M3 12a9 9 0 0 1 15.5-6.2L21 8"/><path d="M21 3v5h-5"/></svg></span>Keep your progress and badges safe</h4>\n'
    '            <p>Your reading progress saves in this browser with no account needed.</p>\n'
    '            <p>Add your email to keep your readings, streaks, and badges safe and pick up on any device. You sign in with a one-tap link sent to your email, with no password to remember. We never sell or share your email.</p>\n'
    '            <div class="ssb-actions"><button type="button" id="ssbSyncBtn" class="ssb-btn ssb-btn-sync" data-cts-sync aria-haspopup="dialog"><svg aria-hidden="true" focusable="false" viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 12a9 9 0 0 1-15.5 6.2L3 16"/><path d="M3 21v-5h5"/><path d="M3 12a9 9 0 0 1 15.5-6.2L21 8"/><path d="M21 3v5h-5"/></svg>Set up Sync progress</button></div>\n'
    '          </div>'
)

SSB_CARD_ES = (
    '          <div class="ssb-card" id="ssbSyncCard">\n'
    '            <h4><span class="ssb-ic" aria-hidden="true"><svg aria-hidden="true" focusable="false" viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 12a9 9 0 0 1-15.5 6.2L3 16"/><path d="M3 21v-5h5"/><path d="M3 12a9 9 0 0 1 15.5-6.2L21 8"/><path d="M21 3v5h-5"/></svg></span>Protege tu progreso y tus insignias</h4>\n'
    '            <p>Tu progreso de lectura se guarda en este navegador sin necesidad de crear una cuenta.</p>\n'
    '            <p>Agrega tu correo electrónico para proteger tus lecturas, rachas e insignias y continuar en cualquier dispositivo. Inicias sesión con un enlace de un solo toque enviado a tu correo, sin contraseña que recordar. Nunca vendemos ni compartimos tu correo.</p>\n'
    '            <div class="ssb-actions"><button type="button" id="ssbSyncBtn" class="ssb-btn ssb-btn-sync" data-cts-sync aria-haspopup="dialog"><svg aria-hidden="true" focusable="false" viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 12a9 9 0 0 1-15.5 6.2L3 16"/><path d="M3 21v-5h5"/><path d="M3 12a9 9 0 0 1 15.5-6.2L21 8"/><path d="M21 3v5h-5"/></svg>Sincronizar progreso</button></div>\n'
    '          </div>'
)

COMM_NOTE_EN = '            <p class="sn-comm-note">Want your milestones celebrated with other readers? Sync, then choose a display name in <strong>4. Progress &amp; Badges</strong>. <button type="button" class="sn-inline-link" data-sn-go-comm>See Community celebrations</button></p>\n'
COMM_NOTE_ES = '            <p class="sn-comm-note">¿Quieres que tus logros se celebren con otros lectores? Sincroniza tu progreso y elige un nombre visible en <strong>4. Progreso y logros</strong>. <button type="button" class="sn-inline-link" data-sn-go-comm>Ver Celebraciones de la comunidad</button></p>\n'


ADAPTIVE_CSS = '<style id="ttsTab4AdaptiveCss">\n  #engCommunity.sn-comm-top { border-color: #fcd34d; box-shadow: 0 0 0 1px #fde68a inset; }\n  @media (max-width: 639px) {\n    #engCommunity.sn-comm-top { padding: 0.9rem 0.95rem; }\n    #engCommunity.sn-comm-top .eng-sub { font-size: 0.82rem; margin-bottom: 0.45rem; }\n    #engCommunity.sn-comm-top .eng-prev-l, #engCommunity.sn-comm-top .eng-prev { font-size: 0.8rem; }\n  }\n  html.tts-dark #engCommunity.sn-comm-top { border-color: #8a742e; box-shadow: none; }\n</style>\n'
ADAPTIVE_JS = '<script id="ttsTab4AdaptiveJs">\n// Tab 4 adaptive Community card (2026-12-19, staging only until TAB4_ADAPTIVE_LIVE = True).\n// Not signed in, or signed in without community opt-in and a valid display name: #engCommunity moves to the top of Tab 4,\n// right after the Tab 4 intro card. Signed in and opted in with a valid display name: it sits directly below Badges.\n(function ttsTab4Adaptive() {\n  \'use strict\';\n  var SB_STORE = \'sb-ymfiguujvopxzylttafd-auth-token\';\n  function signedIn() {\n    if (window.CTS_SYNC_SIGNED_IN === true) return true;\n    try { return !!localStorage.getItem(SB_STORE); } catch (e) { return false; }\n  }\n  function enrolled() {\n    var e = window.ttsEng && typeof window.ttsEng.data === \'function\' ? window.ttsEng.data() : {};\n    var n = String(e.community_display_name || \'\').trim();\n    return signedIn() && e.community_opt_in === true && n.length >= 2 && n.length <= 24;\n  }\n  function place() {\n    var root = document.getElementById(\'engProgress\'), comm = document.getElementById(\'engCommunity\');\n    if (!root || !comm || comm.parentNode !== root) return;\n    var first = root.firstElementChild;\n    if (!first || first === comm) return;\n    // Mobile first-screen update (2026-12-24): Tab 4 keeps streaks, rhythm, heatmap, Era Passport and Badges before the Community card\n    // for readers who have not joined, so the Community card stays directly below Badges for everyone. Without this, this script moved it\n    // to the top every second while the mobile-first script moved it back below Badges, and Tab 4 flipped between the two orders.\n    if (enrolled() || document.getElementById(\'mfJs\')) {\n      var badges = document.getElementById(\'engBadges\'), bc = badges && badges.closest(\'.eng-card\');\n      if (bc && bc.parentNode === root && bc.nextElementSibling !== comm) root.insertBefore(comm, bc.nextElementSibling);\n      comm.classList.remove(\'sn-comm-top\');\n    } else {\n      if (first.nextElementSibling !== comm) root.insertBefore(comm, first.nextElementSibling);\n      comm.classList.add(\'sn-comm-top\');\n    }\n  }\n  function soon() { setTimeout(place, 60); }\n  function start() {\n    place();\n    document.addEventListener(\'click\', function (e) {\n      var t = e.target && e.target.closest ? e.target : null; if (!t) return;\n      if (t.closest(\'#engCommSave, #snPostSyncJoin, #ctsSyncSignOut, #tab-progress, [data-goto-tab="progress"], #engViewAll, [data-eng-invite], [data-sn-go-comm]\')) soon();\n    }, true);\n    document.addEventListener(\'submit\', function (e) { if (e.target && (e.target.id === \'ctsCodeForm\' || e.target.id === \'snPostSyncForm\')) setTimeout(place, 800); }, true);\n    var prev = window.ttsEngOnAuth;\n    window.ttsEngOnAuth = function () { if (typeof prev === \'function\') prev.apply(this, arguments); soon(); };\n    window.addEventListener(\'storage\', soon);\n    setInterval(place, 1000);\n  }\n  if (document.readyState === \'loading\') document.addEventListener(\'DOMContentLoaded\', start); else start();\n  window.ttsTab4Adaptive = { place: place, enrolled: enrolled };\n})();\n</script>\n'

COMPACT_CSS = '<style id="ttsTab4CompactCss">\n  #engProgress > .eng-card.sn-slim { padding: 0.35rem 1rem; }\n  #engProgress > .eng-card.sn-slim .eng-kicker, #engProgress > .eng-card.sn-slim .eng-intro { display: none; }\n  #engProgress > .eng-card.sn-slim .eng-h2 { margin: 0; font-size: 1.25rem; line-height: 1.25; }\n  .sn-slim-sub { margin: 0.1rem 0 0; font-size: 0.84rem; line-height: 1.3; color: #57534e; }\n  #snStatsCard .eng-stats { margin-top: 0; }\n  #engCommunity.sn-comm-top { padding: 0.7rem 1rem; }\n  #engCommunity.sn-comm-top .eng-h3 { margin-top: 0; }\n  #engCommunity.sn-comm-top .eng-sub { margin: 0.2rem 0 0.4rem; }\n  #engCommunity.sn-comm-top .eng-priv { margin-bottom: 0; }\n  @media (max-width: 639px) {\n    #view-progress { gap: 0.6rem; }\n    #engProgress { gap: 0.6rem; }\n    #engProgress > .eng-card.sn-slim + #engCommunity.sn-comm-top { margin-top: -0.45rem; }\n    #mainContent:has(> #view-progress:not(.hidden)) { padding-top: 0; }\n    #engProgress > .eng-card.sn-slim { display: flex; flex-wrap: wrap; align-items: baseline; column-gap: 0.5rem; }\n    #engProgress > .eng-card.sn-slim .sn-slim-sub::before { content: "\\00b7\\00a0"; }\n    #engCommunity.sn-comm-top .eng-check { margin-top: 0.3rem; }\n    #engCommunity.sn-comm-top .eng-label { margin-top: 0.35rem; }\n    #engCommunity.sn-comm-top .eng-prev-l { margin-top: 0.35rem; }\n    #engCommunity.sn-comm-top .eng-row { margin-top: 0.45rem; }\n    #engCommunity.sn-comm-top .eng-sub { font-size: 0.8rem; line-height: 1.35; }\n    #engCommunity.sn-comm-top .eng-label { font-size: 0.72rem; }\n    #engCommunity.sn-comm-top .eng-input { padding-top: 0.4rem; padding-bottom: 0.4rem; }\n    #engCommunity.sn-comm-top .eng-prev { padding-top: 0.35rem; padding-bottom: 0.35rem; }\n  }\n  html.tts-dark .sn-slim-sub { color: #c8c3bc; }\n</style>\n'
COMPACT_JS = '<script id="ttsTab4CompactJs">\n// Compact Tab 4 header (2026-12-19, staging only until TAB4_COMPACT_LIVE = True).\n// The Tab 4 intro card becomes a compact title plus one short subtitle line. Its streak stats, nudge and study-day note move into\n// their own card (#snStatsCard) placed right after it, so the Community celebrations card can sit high on a phone screen.\n(function ttsTab4Compact() {\n  \'use strict\';\n  var LANG = (document.documentElement.getAttribute(\'lang\') || \'en\').slice(0, 2) === \'es\' ? \'es\' : \'en\';\n  var SUB = LANG === \'es\' ? \'Rachas, insignias y tu ritmo de estudio\' : \'Streaks, badges, and your study rhythm\';\n  function compact() {\n    var root = document.getElementById(\'engProgress\'); if (!root) return;\n    var intro = root.firstElementChild; if (!intro || !intro.classList.contains(\'eng-card\') || intro.id) return;\n    var stats = document.getElementById(\'engStats\'); if (!stats) return;\n    if (!document.getElementById(\'snStatsCard\')) {\n      var card = document.createElement(\'div\'); card.className = \'eng-card\'; card.id = \'snStatsCard\';\n      var nudge = document.getElementById(\'engNudge\'), def = intro.querySelector(\'.eng-def\');\n      intro.insertAdjacentElement(\'afterend\', card);\n      card.appendChild(stats);\n      if (nudge) card.appendChild(nudge);\n      if (def) card.appendChild(def);\n    }\n    if (!intro.classList.contains(\'sn-slim\')) {\n      intro.classList.add(\'sn-slim\');\n      var h2 = intro.querySelector(\'.eng-h2\');\n      if (h2 && !intro.querySelector(\'.sn-slim-sub\')) { var p = document.createElement(\'p\'); p.className = \'sn-slim-sub\'; p.textContent = SUB; h2.insertAdjacentElement(\'afterend\', p); }\n    }\n  }\n  function start() { compact(); setInterval(compact, 1000); }\n  if (document.readyState === \'loading\') document.addEventListener(\'DOMContentLoaded\', start); else start();\n  window.ttsTab4Compact = { compact: compact };\n})();\n</script>\n'


SSB_CARD_FR = """          <div class="ssb-card" id="ssbSyncCard">
            <h3>Enregistrez votre progression sur tous vos appareils</h3>
            <p>Votre progression de lecture est déjà enregistrée dans ce navigateur, sans compte requis.</p>
            <p>Ajoutez votre e-mail ou connectez-vous avec Google pour retrouver vos lectures et badges sur téléphone, tablette et ordinateur. Connexion en un clic, sans mot de passe. Votre e-mail sert uniquement à la synchronisation, sauf si vous choisissez de recevoir des nouvelles occasionnelles.</p>
            <div class="ssb-actions"><button type="button" id="ssbSyncBtn" class="ssb-btn ssb-btn-sync">Synchroniser le progrès</button></div>
          </div>"""

COMM_NOTE_FR = '            <p class="ssb-comm-note">Rejoignez aussi les <strong>Célébrations de la communauté</strong> (facultatif) : choisissez un nom affiché dans l’onglet 4 pour partager vos étapes sur la Chronologie.</p>\n'

SSB_CARD_PT = (
    '          <div class="ssb-card" id="ssbSyncCard">\n'
    '            <h4><span class="ssb-ic" aria-hidden="true">&#128260;</span>Salve seu progresso em todos os dispositivos</h4>\n'
    '            <p>Suas leituras já são salvas neste navegador. Adicione seu e-mail para proteger seu progresso e continuar no celular, tablet ou computador.</p>\n'
    '            <p>Login com um toque por e-mail ou Google, sem senhas. Seu e-mail é usado apenas para sincronização, a menos que você escolha receber novidades ocasionais.</p>\n'
    '            <div class="ssb-actions"><button type="button" id="ssbSyncBtn" class="ssb-btn ssb-btn-sync" data-cts-sync aria-haspopup="dialog">Sincronizar progresso</button></div>\n'
    '          </div>'
)
COMM_NOTE_PT = (
    '            <p class="sn-comm-note"><strong>Celebrações da comunidade (opcional):</strong> compartilhe marcos como sequências e eras concluídas na Linha do Tempo com seu nome de exibição. '
    '<button type="button" class="sn-inline-link" data-sn-comm-go>Adicionar seu nome</button></p>\n'
)

def _rep(s, old, new, label, count=1):
    n = s.count(old)
    assert n == count, f'{label}: expected {count}, found {n}'
    return s.replace(old, new, count)


def apply(s, lang='en', adaptive_tab4=False, compact_tab4=False):
    assert 'id="ttsSyncNudgesJs"' not in s, 'sync_nudges already applied'

    # ---- Expose window.ttsSyncOpen so dynamic [data-cts-sync] buttons open Sync without double-firing GA4 tts_sync_open
    s = _rep(
        s,
        "document.querySelectorAll('[data-cts-sync]').forEach(function (b) { b.addEventListener('click', open); });",
        "window.ttsSyncOpen = open; document.querySelectorAll('[data-cts-sync]').forEach(function (b) { b.addEventListener('click', open); });",
        'expose ttsSyncOpen'
    )

    # ---- B1: Fix otherDialogOpen() visibility check
    s = _rep(
        s,
        "function otherDialogOpen() { return !!document.querySelector('[aria-modal=\"true\"]:not(.cts-sync-dialog):not(.rdr-panel)'); }",
        "function otherDialogOpen() { return Array.prototype.some.call(document.querySelectorAll('[aria-modal=\"true\"]:not(.cts-sync-dialog):not(.rdr-panel)'), function (d) { return d.getClientRects().length > 0; }); }",
        'B1 otherDialogOpen'
    )

    # ---- A1: Welcoming hero Sync link under Begin with Era 1
    if lang == 'es':
        s = _rep(
            s,
            "b.appendChild(document.createTextNode(on ? 'Progress synced' : 'Returning reader? Sync your progress'));",
            "b.appendChild(document.createTextNode(on ? 'Progreso sincronizado' : 'Guarda tu progreso en todos tus dispositivos'));",
            'A1 hero link ES'
        )
    elif lang == 'pt':
        s = _rep(
            s,
            "b.appendChild(document.createTextNode(on ? 'Progress synced' : 'Returning reader? Sync your progress'));",
            "b.appendChild(document.createTextNode(on ? 'Progresso sincronizado' : 'Salve seu progresso em todos os dispositivos'));",
            'A1 hero link PT'
        )
    elif lang == 'fr':
        s = _rep(
            s,
            "b.appendChild(document.createTextNode(on ? 'Progress synced' : 'Returning reader? Sync your progress'));",
            "b.appendChild(document.createTextNode(on ? 'Progrès synchronisé' : 'Enregistrez votre progression sur tous vos appareils'));",
            'A1 hero link FR'
        )
    else:
        s = _rep(
            s,
            "b.appendChild(document.createTextNode(on ? 'Progress synced' : 'Returning reader? Sync your progress'));",
            "b.appendChild(document.createTextNode(on ? 'Progress synced' : 'Save your progress across devices'));",
            'A1 hero link EN'
        )

    # ---- A2: Move #ssbSection ABOVE #fnDrawers (directly after #fnHero)
    m = re.search(r'      <section class="ssb [^"]+" id="ssbSection"[\s\S]*?</section>\n\n', s)
    assert m, 'A2 #ssbSection not found'
    ssb_block = m.group(0)
    s = s[:m.start()] + s[m.end():]
    anchor_drawers = '      <div class="fn-drawers" id="fnDrawers">'
    assert s.count(anchor_drawers) == 1, 'A2 #fnDrawers anchor'
    s = s.replace(anchor_drawers, ssb_block + anchor_drawers, 1)

    # ---- A3: Retitle & tighten #ssbSyncCard
    m_card = re.search(r'          <div class="ssb-card" id="ssbSyncCard">[\s\S]*?</div>\n          </div>', s)
    assert m_card, 'A3 #ssbSyncCard not found'
    s = s[:m_card.start()] + (SSB_CARD_ES if lang == 'es' else SSB_CARD_PT if lang == 'pt' else SSB_CARD_FR if lang == 'fr' else SSB_CARD_EN) + s[m_card.end():]

    # ---- A4: Add Community celebrations line + link on #ssbTrackCard
    track_btn = '            <div class="ssb-actions"><button type="button" id="ssbProgressBtn"'
    s = _rep(s, track_btn, (COMM_NOTE_ES if lang == 'es' else COMM_NOTE_PT if lang == 'pt' else COMM_NOTE_FR if lang == 'fr' else COMM_NOTE_EN) + track_btn, 'A4 comm note')

    # ---- A6: Update Step 5 of "How to use this studio" to match A1 & new layout above
    if lang == 'es':
        s = _rep(
            s,
            '<li>Tu progreso se guarda en este navegador. Usa <strong>Sincronizar progreso</strong> en el cuadro de progreso de la pestaña 1 para conservarlo en todos tus dispositivos, o exporta una copia de seguridad.</li>',
            '<li>Tu progreso se guarda en este navegador. Usa <strong>Guarda tu progreso en todos tus dispositivos</strong> arriba en esta pestaña, o <strong>Sincronizar progreso</strong> en la pestaña 1, para mantener tus lecturas e insignias sincronizadas en todos tus dispositivos, o exporta una copia de seguridad.</li>',
            'A6 howto step5 ES'
        )
    elif lang == 'pt':
        s, _n6 = re.subn(
            r'<li>[^<]*(?:progresso|navegador)[^<]*<strong>[^<]*</strong>[^<]*</li>',
            '<li>Seu progresso fica salvo neste navegador. Use <strong>Salve seu progresso em todos os dispositivos</strong> acima nesta aba, ou <strong>Sincronizar progresso</strong> na aba 1, para manter suas leituras e conquistas sincronizadas em todos os dispositivos, ou exporte um backup.</li>',
            s, count=1
        )
    elif lang == 'fr':
        s, _n6 = re.subn(
            r'<li>[^<]*(?:progression|navigateur)[^<]*<strong>[^<]*</strong>[^<]*</li>',
            '<li>Votre progression est enregistrée dans ce navigateur. Utilisez <strong>Enregistrez votre progression sur tous vos appareils</strong> ci-dessus dans cet onglet, ou <strong>Synchroniser le progrès</strong> dans l’onglet 1, pour garder vos lectures et badges synchronisés sur tous vos appareils, ou exportez une sauvegarde hors ligne.</li>',
            s, count=1
        )
    else:
        s = _rep(
            s,
            '<li>Your progress saves in this browser. Use <strong>Sync progress</strong> in the Tab 1 progress box to keep it across devices, or export an offline backup.</li>',
            '<li>Your progress saves in this browser. Use <strong>Save your progress across devices</strong> above on this tab, or <strong>Sync progress</strong> on Tab 1, to keep your readings and badges synced across devices, or export an offline backup.</li>',
            'A6 howto step5 EN'
        )

    # ---- B2: Celebration strip invite CTA -> "Add your name" / "Agrega tu nombre"
    # Plus Priority 3.4 signed-in non-opted-in prompt on strip & Community card
    s = _rep(s, "inviteBtn: 'Turn on sharing'", "inviteBtn: 'Add your name'", 'B2 EN inviteBtn')
    s = _rep(s, "inviteBtn: 'Activar compartir'", "inviteBtn: 'Agrega tu nombre'", 'B2 ES inviteBtn')
    s = _rep(
        s,
        "var html = signed ? (E.community_opt_in && E.community_display_name ? esc(T.cSigned(E.community_display_name)) : '') :",
        "var html = signed ? (E.community_opt_in && E.community_display_name ? esc(T.cSigned(E.community_display_name)) : esc(LANG === 'es' ? 'Sesión iniciada. Elige un nombre visible arriba y toca Guardar para unirte a las celebraciones.' : 'Signed in. Choose a display name above and tap Save to join the celebrations.')) :",
        'P3.4 commAcct signed-in prompt'
    )
    s = _rep(
        s,
        "if (!E.community_opt_in) out.push({ t: T.invite, btn: T.inviteBtn });  // sharing nudge stays until this viewer opts in",
        "if (!E.community_opt_in) out.push({ t: (window.CTS_SYNC_SIGNED_IN === true ? (LANG === 'es' ? '🥳 Elige un nombre visible para unirte a las celebraciones.' : '🥳 Choose a display name to join the celebrations.') : T.invite), btn: T.inviteBtn });  // sharing nudge stays until this viewer opts in",
        'P3.4 strip signed-in prompt'
    )

    # ---- B3: Tab 4 order -> #engCommunity directly below Badges (above Completion Certificate)
    s = _rep(
        s,
        "badges.closest('.eng-card').insertAdjacentHTML('afterend', card('engCert',",
        "comm.insertAdjacentHTML('afterend', card('engCert',",
        'B3 Tab 4 order'
    )

    # ---- B4: Allow accented Latin letters in display names + normalize diacritics before profanity check
    s = _rep(
        s,
        "if (!/^[A-Za-z0-9 _.-]+$/.test(n)) return { ok: false, msg: T.eChars };",
        "if (!/^[A-Za-z\\u00C0-\\u00D6\\u00D8-\\u00F6\\u00F8-\\u00FF0-9 _.-]+$/.test(n)) return { ok: false, msg: T.eChars };",
        'B4 validName regex'
    )
    s = _rep(
        s,
        "var flat = n.toLowerCase().replace(/[0]/g, 'o')",
        "var flat = (n.normalize ? n.normalize('NFD').replace(/[\\u0300-\\u036f]/g, '') : n).toLowerCase().replace(/[0]/g, 'o')",
        'B4 validName profanity normalize'
    )
    s = _rep(
        s,
        "var n = String(m.display_name || '').replace(/[^A-Za-z0-9 _.-]/g, '').trim(); if (!n) return '';",
        "var n = String(m.display_name || '').replace(/[^A-Za-z\\u00C0-\\u00D6\\u00D8-\\u00F6\\u00F8-\\u00FF0-9 _.-]/g, '').trim(); if (!n) return '';",
        'B4 msText sanitize'
    )
    s = _rep(
        s,
        "eChars: 'Usa solo letras sin acentos, números, espacios y _ . - en tu nombre visible.'",
        "eChars: 'Usa solo letras, números, espacios y _ . - en tu nombre visible.'",
        'B4 ES eChars hint'
    )

    # ---- Priority 3.1: Badge toast extended to 7s with subtle Sync action link when signed out
    s = _rep(
        s,
        "toastEl.addEventListener('click', function (e) { if (e.target.closest('.eng-toast-view')) { hideToast(); go4(); } });",
        "toastEl.addEventListener('click', function (e) { if (e.target.closest('.eng-toast-view')) { hideToast(); go4(); return; } if (e.target.closest('.eng-toast-sync')) { hideToast(); if (typeof window.ttsSyncOpen === 'function') window.ttsSyncOpen(); else { var sb = document.getElementById('ctsSyncBtn2') || document.getElementById('ssbSyncBtn'); if (sb) sb.click(); } } });",
        'P3.1 toast click'
    )
    s = _rep(
        s,
        "toastEl.innerHTML = '<span class=\"eng-toast-ic\">' + badgeSvg(id, true, 28) + '</span><span class=\"eng-toast-t\">' + esc(T.toast(bName(id))) + '</span><button type=\"button\" class=\"eng-toast-view\">' + esc(T.toastView) + '</button>';\n    toastEl.classList.add('on'); clearTimeout(toastTimer); toastTimer = setTimeout(hideToast, 4200);",
        "var syncAct = window.CTS_SYNC_SIGNED_IN === true ? '' : '<button type=\"button\" class=\"eng-toast-sync\" data-cts-sync>' + (LANG === 'es' ? 'Sincronizar' : 'Sync') + '</button>';\n    toastEl.innerHTML = '<span class=\"eng-toast-ic\">' + badgeSvg(id, true, 28) + '</span><span class=\"eng-toast-t\">' + esc(T.toast(bName(id))) + '</span>' + syncAct + '<button type=\"button\" class=\"eng-toast-view\">' + esc(T.toastView) + '</button>';\n    toastEl.classList.add('on'); clearTimeout(toastTimer); toastTimer = setTimeout(hideToast, window.CTS_SYNC_SIGNED_IN === true ? 4200 : 7000);",
        'P3.1 toast render'
    )

    # ---- Expose setCommunity & badgeName on window.ttsEng for Priority 2 & 3
    s = _rep(
        s,
        "window.ttsEng = { data: function () { return JSON.parse(JSON.stringify(E)); }, streak: streakInfo, facts: facts, refresh: function () { refresh(true); }, merge: merge, items: function () { return items.slice(); } };",
        "window.ttsEng = { data: function () { return JSON.parse(JSON.stringify(E)); }, streak: streakInfo, facts: facts, refresh: function () { refresh(true); }, merge: merge, items: function () { return items.slice(); }, badgeName: bName, setCommunity: function (raw) { var v = validName(raw); if (!v.ok) return v; reconcileTabs(); E.community_opt_in = true; E.community_display_name = v.name; E.community_t = Date.now(); save(); var opt = document.getElementById('engCommOpt'), nm = document.getElementById('engCommName'); if (opt) opt.checked = true; if (nm) nm.value = v.name; commPreview(); commAcct(); rebuildStrip(); return v; } };",
        'P2 ttsEng.setCommunity'
    )

    # ---- Inject CSS and JS
    s = _rep(s, '</head>', CSS + '</head>', 'inject CSS')
    s = _rep(s, '</body>', JS + '</body>', 'inject JS')
    if adaptive_tab4:
        s = _rep(s, '</head>', ADAPTIVE_CSS + '</head>', 'adaptive CSS')
        s = _rep(s, '</body>', ADAPTIVE_JS + '</body>', 'adaptive JS')
    if compact_tab4:
        s = _rep(s, '</head>', COMPACT_CSS + '</head>', 'compact CSS')
        s = _rep(s, '</body>', COMPACT_JS + '</body>', 'compact JS')
    if lang == 'pt':
        import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'i18n', 'pt'))
        import pt_engagement; s = pt_engagement.patch_sn(s)
    elif lang == 'fr':
        import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'i18n', 'fr'))
        import fr_engagement; s = fr_engagement.patch_sn(s)
    return s
