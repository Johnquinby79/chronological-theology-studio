# Badge share invitation (2027-01-01, John [pt755u] "Yes").
# COMMUNITY_INVITE_LIVE = False in tools/build_preview.py: staging only (/preview/), in English, Spanish, Portuguese and French.
# After a reader earns a badge, and only if they have not opted in to Community celebrations, a small non-modal card offers
# to open the Community celebrations sharing setting. It never turns sharing on by itself.
import json, os

LABELS = {
 'en': {
  'title': 'Nice work on your {badge} badge!', 'titleNoName': 'Nice work on your new badge!',
  'body': 'Want your milestones to show in Community celebrations? Only the name you choose and the milestone are shared.',
  'sync': 'Sharing also needs Sync progress, so your milestones start showing once you sign in.',
  'open': 'Share my milestones', 'no': 'No thanks', 'close': 'Close'},
 'es': {
  'title': '¡Buen trabajo con tu insignia {badge}!', 'titleNoName': '¡Buen trabajo con tu nueva insignia!',
  'body': '¿Quieres que tus logros aparezcan en Celebraciones de la comunidad? Solo se comparten el nombre que elijas y el logro.',
  'sync': 'Para compartir también necesitas Sincronizar progreso, así que tus logros empiezan a aparecer cuando inicias sesión.',
  'open': 'Compartir mis logros', 'no': 'No, gracias', 'close': 'Cerrar'},
 'pt': {
  'title': 'Bom trabalho com sua conquista {badge}!', 'titleNoName': 'Bom trabalho com sua nova conquista!',
  'body': 'Quer que seus marcos apareçam em Celebrações da comunidade? Apenas o nome que você escolher e o marco são compartilhados.',
  'sync': 'Compartilhar também exige Sincronizar progresso, então seus marcos começam a aparecer quando você entra.',
  'open': 'Compartilhar meus marcos', 'no': 'Não, obrigado', 'close': 'Fechar'},
 'fr': {
  'title': 'Bravo pour votre badge {badge} !', 'titleNoName': 'Bravo pour votre nouveau badge !',
  'body': 'Voulez-vous que vos étapes apparaissent dans les Célébrations de la communauté ? Seuls le nom que vous choisissez et l’étape sont partagés.',
  'sync': 'Le partage nécessite aussi Synchroniser le progrès : vos étapes commencent à apparaître après votre connexion.',
  'open': 'Partager mes étapes', 'no': 'Non merci', 'close': 'Fermer'},
}

CSS = """<style id="ttsCommunityInviteCss">
.tts-cinv { position: fixed; z-index: 1210; left: 12px; right: 12px; bottom: 16px; max-width: 26rem; margin: 0 auto; box-sizing: border-box; display: flex; flex-direction: column; gap: 0.6rem; padding: 0.8rem 0.9rem; border-radius: 0.9rem; border: 1px solid #fcd34d; background: #fffbeb; color: #1c1917; font-size: 0.86rem; line-height: 1.45; box-shadow: 0 8px 24px rgba(0,0,0,0.15); }
.tts-cinv[hidden] { display: none !important; }
.tts-cinv-top { display: flex; align-items: flex-start; gap: 0.5rem; }
.tts-cinv-top > div { flex: 1 1 auto; min-width: 0; }
.tts-cinv-title { margin: 0 0 0.2rem; font-weight: 800; }
.tts-cinv-body { margin: 0; }
.tts-cinv-sync { margin: 0.3rem 0 0; font-size: 0.8rem; color: #57534e; }
html.tts-dark .tts-cinv-sync { color: #c8c3bc; }
.tts-cinv { animation: ttsCinvIn 0.28s ease-out; }
@keyframes ttsCinvIn { from { opacity: 0; transform: translateY(14px); } to { opacity: 1; transform: none; } }
@media (prefers-reduced-motion: reduce) { .tts-cinv { animation: none; } }
.tts-cinv-x { flex: 0 0 auto; border: 0; background: transparent; color: #78716c; font-size: 1.25rem; line-height: 1; min-width: 36px; min-height: 36px; margin: -0.35rem -0.4rem 0 0; border-radius: 0.4rem; cursor: pointer; display: inline-flex; align-items: center; justify-content: center; }
.tts-cinv-x:hover { background: rgba(0, 0, 0, 0.06); color: #1c1917; }
.tts-cinv-acts { display: flex; flex-wrap: wrap; gap: 0.5rem; }
.tts-cinv-open { min-height: 44px; padding: 0.5rem 1rem; border-radius: 0.65rem; border: 1.5px solid #b45309; background: #b45309; color: #fff; font: inherit; font-size: 0.85rem; font-weight: 700; cursor: pointer; }
.tts-cinv-open:hover { background: #92400e; }
.tts-cinv-no { min-height: 44px; padding: 0.5rem 0.9rem; border-radius: 0.65rem; border: 1px solid #d6d3d1; background: #fff; color: #44403c; font: inherit; font-size: 0.85rem; font-weight: 600; cursor: pointer; }
.tts-cinv-no:hover { background: #f5f5f4; }
.tts-cinv button:focus-visible { outline: 3px solid #F7931A; outline-offset: 2px; }
#engCommunity.tts-cinv-target { outline: 3px solid #F7931A; outline-offset: 3px; }
@media (min-width: 641px) { .tts-cinv { left: 16px; right: auto; margin: 0; } }
html.tts-dark .tts-cinv { background: #332c19; border-color: #8a742e; color: #dbd8d4; }
html.tts-dark .tts-cinv-x { color: #a8a29e; }
html.tts-dark .tts-cinv-no { background: #201d1b; border-color: #57534e; color: #dbd8d4; }
</style>
"""

JS = r"""<script id="ttsCommunityInviteJs">
// Badge share invitation (tools/community_invite.py, staging only).
(function ttsCommunityInvite() {
  'use strict';
  var L = __LABELS__;
  var LANG = (document.documentElement.getAttribute('lang') || 'en').toLowerCase().slice(0, 2);
  if (['en', 'es', 'pt', 'fr'].indexOf(LANG) < 0) LANG = 'en';
  var KEY = 'tts-community-invite-v1', ENG_KEY = 'tts-engagement-v1';
  var BADGES = ['first-chapter', 'book-complete', 'first-era', 'halfway', 'creation-revelation', 'streak-3', 'streak-7', 'streak-30', 'chapters-100', 'early-bird', 'audio-listener', 'quiz-scholar', 'word-seeker', 'bilingual'];
  var known = null, card = null, current = null, returnFocus = null, posTimer = 0;

  function readJson(k) { try { var r = localStorage.getItem(k); return r ? JSON.parse(r) : null; } catch (e) { return null; } }
  function state() {
    var s = readJson(KEY);
    if (!s || typeof s !== 'object') s = {};
    return { shown: (s.shown && typeof s.shown === 'object') ? s.shown : {}, dismissals: (+s.dismissals || 0) + (s.noThanks === true ? 1 : 0) };  // an earlier "No thanks" counts as one decline
  }
  function saveState(s) { try { localStorage.setItem(KEY, JSON.stringify(s)); } catch (e) { /* storage blocked */ } }
  function eng() { var e = readJson(ENG_KEY); return e && typeof e === 'object' ? e : {}; }
  function optedIn() { return eng().community_opt_in === true; }
  function earned() { var b = eng().badges || {}, out = []; BADGES.forEach(function (id) { if (typeof b[id] === 'string') out.push(id); }); return out; }
  function stopped(s) { return s.dismissals >= 2; }
  function track(name, badge) { try { if (typeof window.ttsTrack === 'function') window.ttsTrack(name, { tts_badge: badge, tts_lang: LANG }); } catch (e) { /* analytics never breaks the page */ } }
  function badgeName(id) { try { var n = window.ttsEng && window.ttsEng.badgeName && window.ttsEng.badgeName(id); return n && n !== id ? n : ''; } catch (e) { return ''; } }
  function visible() { return !!card && !card.hidden; }
  function signedIn() {
    if (window.CTS_SYNC_SIGNED_IN === true) return true;
    try { return !!localStorage.getItem('sb-ymfiguujvopxzylttafd-auth-token'); } catch (e) { return false; }
  }

  function build() {
    if (card) return card;
    card = document.createElement('div');
    card.className = 'tts-cinv'; card.id = 'ttsCommunityInvite'; card.hidden = true;
    card.setAttribute('role', 'region'); card.setAttribute('aria-labelledby', 'ttsCommunityInviteTitle'); card.setAttribute('aria-describedby', 'ttsCommunityInviteText');
    card.innerHTML = '<div class="tts-cinv-top"><div><p class="tts-cinv-title" id="ttsCommunityInviteTitle"></p><p class="tts-cinv-body" id="ttsCommunityInviteText"></p><p class="tts-cinv-sync" id="ttsCommunityInviteSync" hidden></p></div><button type="button" class="tts-cinv-x" data-cinv="close" aria-label="' + L.close + '"><span aria-hidden="true">\u00d7</span></button></div>' +
      '<div class="tts-cinv-acts"><button type="button" class="tts-cinv-open" data-cinv="open">' + L.open + '</button><button type="button" class="tts-cinv-no" data-cinv="no">' + L.no + '</button></div>';
    document.body.appendChild(card);
    card.addEventListener('click', function (e) {
      var b = e.target.closest('[data-cinv]'); if (!b) return;
      var a = b.getAttribute('data-cinv');
      if (a === 'open') openSetting(); else if (a === 'no') dismiss('no'); else dismiss('close');
    });
    return card;
  }

  // Keep the card above the reader's bottom bar, the badge toast and the mini audio player.
  function place() {
    if (!visible()) return;
    var bottom = 16;
    var foot = document.querySelector('.rdr-overlay .rdr-foot');
    if (foot) { var fr = foot.getBoundingClientRect(); if (fr.height > 0) bottom = Math.max(bottom, window.innerHeight - fr.top + 10); }
    ['.eng-toast.on', '.tts-au-mini'].forEach(function (sel) {
      var el = document.querySelector(sel); if (!el || el.hidden) return;
      var r = el.getBoundingClientRect(); if (r.height > 0 && r.bottom > window.innerHeight - bottom - 400 && r.top < window.innerHeight) bottom = Math.max(bottom, window.innerHeight - r.top + 10);
    });
    card.style.bottom = Math.round(bottom) + 'px';
  }

  function show(id) {
    build();
    current = id;
    var name = badgeName(id);
    card.querySelector('#ttsCommunityInviteTitle').textContent = name ? L.title.replace('{badge}', name) : L.titleNoName;
    card.querySelector('#ttsCommunityInviteText').textContent = L.body;
    var sy = card.querySelector('#ttsCommunityInviteSync');
    sy.textContent = L.sync; sy.hidden = signedIn();
    returnFocus = document.activeElement;
    card.hidden = false;
    try { localStorage.setItem('tts-community-invite-shown-at', String(Date.now())); } catch (e) { /* storage blocked */ }
    place();
    clearInterval(posTimer); posTimer = setInterval(place, 400);
    track('tts_community_invite_shown', id);
  }
  function hide() {
    if (!card) return;
    var hadFocus = card.contains(document.activeElement);
    card.hidden = true;
    clearInterval(posTimer);
    if (hadFocus && returnFocus && document.contains(returnFocus) && typeof returnFocus.focus === 'function') { try { returnFocus.focus({ preventScroll: true }); } catch (e) { /* ignore */ } }
  }

  function dismiss(kind) {
    if (!visible()) return;
    var s = state(), id = current;
    s.dismissals += 1;  // "No thanks", close and Escape each count as one decline; stop after two
    saveState(s);
    hide();
    track('tts_community_invite_dismiss', id);
  }

  function openSetting() {
    if (!visible()) return;
    var id = current;
    track('tts_community_invite_click', id);
    hide();
    var closeBtn = document.querySelector('.rdr-overlay [data-rdr-close]');
    if (closeBtn) closeBtn.click();
    var tab = document.getElementById('tab-progress'); if (tab) tab.click();
    var tries = 0;
    (function focusName() {
      var c = document.getElementById('engCommunity'), nm = document.getElementById('engCommName');
      if (c && nm) {
        c.scrollIntoView({ block: 'start', behavior: 'auto' });
        try { nm.focus({ preventScroll: true }); } catch (e) { nm.focus(); }
        c.classList.add('tts-cinv-target'); setTimeout(function () { c.classList.remove('tts-cinv-target'); }, 2400);
        return;
      }
      if (++tries < 20) setTimeout(focusName, 100);
    })();
  }

  function check() {
    var now = earned();
    if (known === null) { known = now; return; }
    var fresh = now.filter(function (id) { return known.indexOf(id) < 0; });
    if (!fresh.length) { if (visible() && optedIn()) hide(); return; }
    known = known.concat(fresh);
    var s = state();
    if (optedIn() || stopped(s)) return;
    var unshown = fresh.filter(function (id) { return !s.shown[id]; });
    if (!unshown.length) return;
    fresh.forEach(function (id) { s.shown[id] = 1; });
    saveState(s);
    if (visible()) return;
    show(unshown[unshown.length - 1]);
  }

  document.addEventListener('keydown', function (e) {
    if (e.key !== 'Escape' || !visible()) return;
    e.preventDefault(); e.stopPropagation();
    dismiss('close');
  }, true);

  function start() { known = earned(); setInterval(check, 700); }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', start); else start();
  window.ttsCommunityInvite = { state: state, check: check };
})();
</script>
"""

def apply(s, lang):
    assert 'ttsCommunityInviteJs' not in s, ('community_invite', lang, 'already applied')
    assert s.count('</head>') == 1 and s.count('</body>') == 1, ('community_invite', lang, 'markers')
    # Skip the older Tab 1 Sync rhythm card for 7 days after the badge invitation was shown.
    old = """    var eligible = !signedIn() && !busy() && canShow('tab1Inline') && (c.done >= 2"""
    assert s.count(old) == 1, ('community_invite', lang, 'Tab 1 Sync card', s.count(old))
    new = """    var inviteShownAt = 0;
    try { inviteShownAt = +localStorage.getItem('tts-community-invite-shown-at') || 0; } catch (e) { /* storage blocked */ }
    var recentInvite = inviteShownAt > 0 && Date.now() - inviteShownAt < 7 * 86400000;
    var eligible = !recentInvite && !signedIn() && !busy() && canShow('tab1Inline') && (c.done >= 2"""
    s = s.replace(old, new)

    s = s.replace('</head>', CSS + '</head>')
    s = s.replace('</body>', JS.replace('__LABELS__', json.dumps(LABELS[lang], ensure_ascii=False)) + '</body>')
    return s

def apply_build(out, languages):
    for lang, path in [('en', out)] + [(lang, os.path.join(os.path.dirname(out), lang, 'index.html')) for lang in languages]:
        with open(path, encoding='utf-8') as f:
            s = f.read()
        s = apply(s, lang)
        with open(path, 'w', encoding='utf-8') as f:
            f.write(s)
