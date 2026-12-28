# Mobile first-screen optimization (2026-12-24, John approved staging it on /preview/ for his review).
# STAGING ONLY: MOBILE_FIRST_LIVE = False in tools/build_preview.py, so a --live build is unchanged.
# TTS_NO_MOBILE_FIRST=1 builds staging without it.
#
# 1. Phones and small tablets (max-width: 767px), Start Here tab: right under the welcome heading, the existing Listen pill and a new
#    primary "Start Era 1" button share one row (CSS grid placement only; the document order John set on 2026-12-15 stays the same:
#    heading, Listen, intro text, canon picker, Begin with Era 1). "Start Era 1" opens the first chronological reading in the reader,
#    the same way the Tab 1 "Start Era 1" button does. Returning readers see "Continue: Era N, ref". A short line under the row says
#    progress saves on this device. Desktop (768px and up) is unchanged.
# 2. Start Here "Save your progress and track your journey": the progress and badges card comes first, with a live summary of the
#    progress saved on this device (reading blocks done, streak, badges). The Sync card follows, framed as an optional cross-device backup.
#    "How to use this studio" step about Sync is reworded so it no longer says "above".
# 3. Tab 4 Progress & Badges: streaks, weekly rhythm, heatmap, Era Passport and Badges come before the Community celebrations card
#    (which asks for Sync), for readers who have not joined community celebrations.
# 4. Sync dialog on phones: a note that progress is already saved on this device and Sync is optional; 44 px close button and
#    larger tap areas for the footer links. Supabase auth and the tts_sync_open / tts_sync_complete tracking are not changed.
import json, re

T = {
  'en': {
    'start': 'Start Era 1', 'cont': 'Continue', 'done': 'Revisit the Timeline',
    'ariaStart': 'Start Era 1: read Genesis 1-11 here', 'ariaCont': 'Continue reading here',
    'saved': 'Your progress saves on this device as you read. No account needed.',
    'sumNew': 'Your journey starts with Era 1. Progress and badges save on this device as you read, with no account needed.',
    'blocks': 'reading blocks done', 'streak': 'day streak', 'streaks': 'day streak', 'badgesW': 'badges earned', 'badge1': 'badge earned',
    'sumSaved': 'Saved on this device.',
    'syncH': 'Optional: back up across devices',
    'syncP1': 'Your progress and badges already save on this device, with no account needed.',
    'syncP2': 'If you read on more than one device, Sync keeps an optional backup tied to your email, so you can pick up where you left off on your phone, tablet, or computer. You sign in with a one-tap link or with Google, with no password to remember. Your email is used only to sign you in and sync your progress, unless you choose to receive occasional updates.',
    'how': 'Your progress saves in this browser. To keep it across devices, use the optional <strong>Sync progress</strong> on Tab 1, or <strong>{sync}</strong> in the section above on this tab, or export an offline backup.',
    'howOld': r'<li>Your progress saves in this browser\. Use <strong>Save your progress across devices</strong> above on this tab.*?</li>',
    'syncLink': 'Save your progress across devices',
    'modal': 'Optional. Your progress is already saved on this device. Sync is only a backup for reading on more than one device.',
  },
  'es': {
    'start': 'Comenzar Era 1', 'cont': 'Continuar', 'done': 'Volver a la Línea de tiempo',
    'ariaStart': 'Comenzar Era 1: leer Génesis 1-11 aquí', 'ariaCont': 'Seguir leyendo aquí',
    'saved': 'Tu progreso se guarda en este dispositivo mientras lees. No necesitas una cuenta.',
    'sumNew': 'Tu recorrido comienza con la Era 1. Tu progreso y tus insignias se guardan en este dispositivo mientras lees, sin necesidad de crear una cuenta.',
    'blocks': 'bloques de lectura completados', 'streak': 'día de racha', 'streaks': 'días de racha', 'badgesW': 'insignias obtenidas', 'badge1': 'insignia obtenida',
    'sumSaved': 'Guardado en este dispositivo.',
    'syncH': 'Opcional: copia de seguridad en todos tus dispositivos',
    'syncP1': 'Tu progreso y tus insignias ya se guardan en este dispositivo, sin necesidad de crear una cuenta.',
    'syncP2': 'Si lees en más de un dispositivo, la sincronización guarda una copia de seguridad opcional vinculada a tu correo, para que continúes donde lo dejaste en tu teléfono, tableta o computadora. Inicias sesión con un enlace de un solo toque o con Google, sin contraseña que recordar. Tu correo solo se usa para iniciar tu sesión y sincronizar tu progreso, a menos que elijas recibir novedades ocasionales.',
    'how': 'Tu progreso se guarda en este navegador. Para conservarlo en todos tus dispositivos, usa la opción <strong>Sincronizar progreso</strong> de la pestaña 1, o <strong>{sync}</strong> en la sección anterior de esta pestaña, o exporta una copia de seguridad.',
    'howOld': r'<li>Tu progreso se guarda en este navegador\. Usa <strong>Guarda tu progreso en todos tus dispositivos</strong> arriba en esta pestaña.*?</li>',
    'syncLink': 'Guarda tu progreso en todos tus dispositivos',
    'modal': 'Opcional. Tu progreso ya está guardado en este dispositivo. La sincronización es solo una copia de seguridad para leer en más de un dispositivo.',
  },
  'pt': {
    'start': 'Iniciar Era 1', 'cont': 'Continuar', 'done': 'Voltar à Linha do Tempo',
    'ariaStart': 'Iniciar Era 1: ler Gênesis 1-11 aqui', 'ariaCont': 'Continuar lendo aqui',
    'saved': 'Seu progresso fica salvo neste dispositivo enquanto você lê. Não precisa de conta.',
    'sumNew': 'Sua jornada começa na Era 1. Seu progresso e suas conquistas ficam salvos neste dispositivo enquanto você lê, sem precisar de conta.',
    'blocks': 'blocos de leitura concluídos', 'streak': 'dia de sequência', 'streaks': 'dias de sequência', 'badgesW': 'conquistas obtidas', 'badge1': 'conquista obtida',
    'sumSaved': 'Salvo neste dispositivo.',
    'syncH': 'Opcional: backup em todos os seus dispositivos',
    'syncP1': 'Seu progresso e suas conquistas já ficam salvos neste dispositivo, sem precisar de conta.',
    'syncP2': 'Se você lê em mais de um dispositivo, a sincronização mantém um backup opcional vinculado ao seu e-mail, para você continuar de onde parou no celular, tablet ou computador. Você entra com um link de um toque ou com o Google, sem senha para lembrar. Seu e-mail é usado apenas para fazer login e sincronizar seu progresso, a menos que você escolha receber novidades ocasionais.',
    'how': 'Seu progresso fica salvo neste navegador. Para mantê-lo em todos os dispositivos, use a opção <strong>Sincronizar progresso</strong> na aba 1, ou <strong>{sync}</strong> na seção anterior desta aba, ou exporte um backup.',
    'howOld': r'<li>Seu progresso fica salvo neste navegador\. Use <strong>Salve seu progresso em todos os dispositivos</strong> acima nesta aba.*?</li>',
    'syncLink': 'Salve seu progresso em todos os dispositivos',
    'modal': 'Opcional. Seu progresso já está salvo neste dispositivo. A sincronização é apenas um backup para ler em mais de um dispositivo.',
  },
  'fr': {
    'start': 'Commencer la période 1', 'cont': 'Continuer', 'done': 'Revoir la Chronologie',
    'ariaStart': 'Commencer la période 1 : lire Genèse 1-11 ici', 'ariaCont': 'Continuer la lecture ici',
    'saved': 'Votre progression s’enregistre sur cet appareil pendant votre lecture. Aucun compte requis.',
    'sumNew': 'Votre parcours commence à la période 1. Votre progression et vos badges s’enregistrent sur cet appareil au fil de votre lecture, sans créer de compte.',
    'blocks': 'blocs de lecture terminés', 'streak': 'jour de série', 'streaks': 'jours de série', 'badgesW': 'badges obtenus', 'badge1': 'badge obtenu',
    'sumSaved': 'Enregistré sur cet appareil.',
    'syncH': 'Facultatif : sauvegarde sur tous vos appareils',
    'syncP1': 'Votre progression et vos badges sont déjà enregistrés sur cet appareil, sans créer de compte.',
    'syncP2': 'Si vous lisez sur plusieurs appareils, la synchronisation conserve une sauvegarde facultative liée à votre e-mail, pour reprendre là où vous vous êtes arrêté sur téléphone, tablette ou ordinateur. Vous vous connectez avec un lien en un clic ou avec Google, sans mot de passe à retenir. Votre e-mail sert uniquement à vous connecter et à synchroniser votre progression, sauf si vous choisissez de recevoir des nouvelles occasionnelles.',
    'how': 'Votre progression est enregistrée dans ce navigateur. Pour la conserver sur tous vos appareils, utilisez l’option <strong>Synchroniser le progrès</strong> dans l’onglet 1, ou <strong>{sync}</strong> dans la section précédente de cet onglet, ou exportez une sauvegarde hors ligne.',
    'howOld': r'<li>Votre progression est enregistrée dans ce navigateur\. Utilisez <strong>Enregistrez votre progression sur tous vos appareils</strong> ci-dessus dans cet onglet.*?</li>',
    'syncLink': 'Enregistrez votre progression sur tous vos appareils',
    'modal': 'Facultatif. Votre progression est déjà enregistrée sur cet appareil. La synchronisation est seulement une sauvegarde pour lire sur plusieurs appareils.',
  },
}

CSS = '''<style id="mfCss">
  /* Mobile first-screen optimization (tools/mobile_first.py, staging only) */
  #mfActions, #mfSaved { display: none; }
  @media (max-width: 767px) {
    #startWelcome.mf-on { display: grid; grid-template-columns: minmax(0, 1fr) auto; align-items: center; column-gap: 0.6rem; }
    #startWelcome.mf-on > h2, #startWelcome.mf-on > #startIntro { grid-column: 1 / -1; }
    #startWelcome.mf-on > #mfActions { display: block; grid-column: 1; grid-row: 2; min-width: 0; margin: 0.15rem 0 0.6rem; }
    #startWelcome.mf-on > #ttsAuWelcome { grid-column: 2; grid-row: 2; margin: 0.15rem 0 0.6rem; justify-self: end; }
    #startWelcome.mf-on > #mfSaved { display: block; grid-column: 1 / -1; grid-row: 3; margin: 0 0 0.8rem; font-size: 0.8rem; line-height: 1.4; color: #065f46; }
    #startWelcome.mf-on > #startIntro { grid-row: 4; }
    #mfStartBtn { display: inline-flex; align-items: center; justify-content: center; gap: 0.4rem; box-sizing: border-box; width: 100%; min-height: 50px; padding: 0.6rem 0.9rem; border-radius: 0.75rem; border: 1px solid #c26a08; background: #F7931A; color: #1c1917; font: inherit; font-size: 1rem; font-weight: 700; line-height: 1.2; text-align: center; box-shadow: 0 2px 4px rgba(28,25,23,0.18); cursor: pointer; }
    #startWelcome.mf-on #mfStartBtn, #startWelcome.mf-on #mfStartBtn:hover { color: #1c1917 !important; }
    #mfStartBtn:hover { background: #ffa940; }
    #mfStartBtn:focus-visible { outline: 3px solid #1c1917; outline-offset: 2px; }
    #mfStartBtn .mf-ref { font-weight: 600; }
    #startWelcome.mf-on > #ttsAuWelcome .tts-au-listen { min-height: 50px; padding: 0.5rem 0.95rem 0.5rem 0.8rem; font-size: 0.95rem; border-radius: 0.75rem; border-width: 1.5px; gap: 0.35rem; }
    #startWelcome.mf-on > #ttsAuWelcome .tts-au-listen svg { width: 18px; height: 18px; }
    .cts-sync-x { width: 2.75rem; height: 2.75rem; }
    .cts-sync-dialog .cts-lang-switch a, .cts-sync-dialog .cp-link { display: inline-flex; align-items: center; min-height: 44px; padding: 0 0.25rem; }
  }
  @media (max-width: 359px) {
    #startWelcome.mf-on { grid-template-columns: minmax(0, 1fr); }
    #startWelcome.mf-on > #ttsAuWelcome { grid-column: 1; grid-row: 3; justify-self: start; margin-top: 0; }
    #startWelcome.mf-on > #mfSaved { grid-row: 4; }
    #startWelcome.mf-on > #startIntro { grid-row: 5; }
  }
  .mf-sum { margin: 0.7rem 0 0; padding: 0.65rem 0.75rem; border-radius: 0.65rem; border: 1px solid #fde68a; background: #fffbeb; }
  .mf-sum-row { display: flex; flex-wrap: wrap; gap: 0.4rem 0.5rem; }
  .mf-chip { white-space: nowrap; display: inline-flex; align-items: baseline; gap: 0.3rem; padding: 0.2rem 0.6rem; border-radius: 9999px; background: #fff; border: 1px solid #fcd34d; font-size: 0.8rem; color: #44403c; }
  .mf-chip b { white-space: nowrap; font-size: 0.95rem; color: #1c1917; }
  .mf-sum-note { margin: 0.45rem 0 0 !important; font-size: 0.8rem !important; line-height: 1.4 !important; color: #57534e !important; }
  .mf-sum-new { margin: 0 !important; font-size: 0.86rem !important; line-height: 1.5 !important; color: #44403c !important; }
  #ssbSyncCard .ssb-btn-sync { font-weight: 600; }
  .mf-sync-note { margin: 0 0 0.6rem; padding: 0.5rem 0.7rem; border-radius: 0.6rem; background: #ecfdf5; border: 1px solid #a7f3d0; color: #065f46; font-size: 0.84rem; line-height: 1.45; }
  @media (prefers-color-scheme: dark) {
    #startWelcome.mf-on > #mfSaved { color: #88f3da; }
    #mfStartBtn:focus-visible { outline-color: #fbbf24; }
    .mf-sum { background: #2c2616; border-color: #8a742e; }
    .mf-chip { background: #201d1b; border-color: #8a742e; color: #c8c3bc; }
    .mf-chip b { color: #f5f5f4; }
    .mf-sum-note { color: #b8b2aa !important; }
    .mf-sum-new { color: #c8c3bc !important; }
    .mf-sync-note { background: #173d2b; border-color: #32865f; color: #88f3da; }
  }
  html.tts-dark #startWelcome.mf-on > #mfSaved { color: #88f3da; }
</style>
'''

JS = '''<script id="mfJs">
// Mobile first-screen optimization (2026-12-24, staging only): see tools/mobile_first.py.
(function mfMobileFirst() {
  'use strict';
  var T = %s;
  var SB_STORE = 'sb-ymfiguujvopxzylttafd-auth-token';
  function esc(t) { return String(t == null ? '' : t).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); }
  function state() { try { return JSON.parse(localStorage.getItem('theology_studio_state_v2') || '{}') || {}; } catch (e) { return {}; } }
  function progress() {
    var txt = (document.getElementById('progressStatsText') || {}).textContent || '';
    var m = txt.match(/(\\d+)\\s*\\/\\s*(\\d+)/);
    var done = m ? +m[1] : 0, total = m ? +m[2] : 0;
    if (!done) { var bs = state().blockStatuses || {}; for (var k in bs) if (bs[k] === 'completed') { done = 1; break; } if (done && m) done = +m[1] || 1; }
    var streak = 0, badges = 0;
    try { if (window.ttsEng) { streak = (window.ttsEng.streak() || {}).cur || 0; badges = Object.keys((window.ttsEng.data() || {}).badges || {}).length; } } catch (e) {}
    return { done: done, total: total, streak: streak, badges: badges };
  }
  function started() {
    var bs = state().blockStatuses || {};
    for (var k in bs) if (bs[k] === 'completed' || bs[k] === 'reading') return true;
    return false;
  }
  function activeInfo() {
    try { if (typeof getActiveReadingInfo === 'function' && typeof ALL_BLOCKS !== 'undefined') { var i = getActiveReadingInfo(); var h = i.blockId ? ALL_BLOCKS.find(function (x) { return x.block.id === i.blockId; }) : null; return { id: i.blockId, hit: h }; } } catch (e) {}
    return { id: null, hit: null };
  }

  // ---- 1. First action row (phones): Start button + saved note, next to the existing Listen pill
  function buildRow() {
    var w = document.getElementById('startWelcome'), l = document.getElementById('ttsAuWelcome');
    if (!w || !l || document.getElementById('mfActions')) return;
    var a = document.createElement('div'); a.id = 'mfActions';
    a.innerHTML = '<button type="button" id="mfStartBtn"><span id="mfStartLabel"></span><span aria-hidden="true">&rarr;</span></button>';
    l.insertAdjacentElement('afterend', a);
    var n = document.createElement('p'); n.id = 'mfSaved'; n.textContent = T.saved;
    a.insertAdjacentElement('afterend', n);
    w.classList.add('mf-on');
    document.getElementById('mfStartBtn').addEventListener('click', onStart);
  }
  function onStart() {
    var info = activeInfo();
    if (!info.id) { var tl = document.getElementById('tab-timeline'); if (tl) tl.click(); return; }
    var rd = document.querySelector('#fnUpNext [data-fn-read]');
    if (rd && rd.getAttribute('data-fn-read') === info.id) { rd.click(); return; }
    var j = document.getElementById('jumpCurrentBtn'); if (j) j.click();
  }
  function labelRow() {
    var lab = document.getElementById('mfStartLabel'), btn = document.getElementById('mfStartBtn'); if (!lab || !btn) return;
    var info = activeInfo(), txt, aria;
    if (!info.id) { txt = T.done; aria = T.done; }
    else if (started()) {
      // ref and era from the Tab 1 Up Next card, which already shows them in the page language
      var un = document.getElementById('fnUpNext');
      var ref = un && un.querySelector('.fn-un-title') ? un.querySelector('.fn-un-title').textContent.trim() : '';
      var kick = un && un.querySelector('.fn-un-kicker') ? un.querySelector('.fn-un-kicker').textContent : '';
      var era = kick.indexOf('\u00b7') >= 0 ? kick.split('\u00b7').pop().trim() : (info.hit && info.hit.era ? info.hit.era.badge : '');
      if (!ref && info.hit) ref = info.hit.block.shortRef || info.hit.block.ref;
      txt = T.cont + (era ? ': ' + era : '') + (ref ? ' \\u00b7 ' + ref : ''); aria = T.ariaCont + (ref ? ': ' + ref : '');
    } else { txt = T.start; aria = T.ariaStart; }
    if (lab.textContent !== txt) lab.textContent = txt;
    if (btn.getAttribute('aria-label') !== aria) btn.setAttribute('aria-label', aria);
  }

  // ---- 2. Start Here: progress and badges card first, with a live summary; Sync card second, as an optional backup
  function orderCards() {
    var grid = document.querySelector('#ssbSection .ssb-grid'), tr = document.getElementById('ssbTrackCard'), sy = document.getElementById('ssbSyncCard');
    if (grid && tr && sy && sy.compareDocumentPosition(tr) & Node.DOCUMENT_POSITION_FOLLOWING) grid.insertBefore(tr, sy);
    if (sy && !sy.dataset.mfCopy) {
      sy.dataset.mfCopy = '1';
      var h = sy.querySelector('h4'); if (h) { var ic = h.querySelector('.ssb-ic'); h.textContent = ''; if (ic) h.appendChild(ic); h.appendChild(document.createTextNode(T.syncH)); }
      var ps = sy.querySelectorAll(':scope > p');
      if (ps[0]) ps[0].textContent = T.syncP1;
      if (ps[1]) ps[1].textContent = T.syncP2;
    }
    if (tr && !document.getElementById('mfSummary')) {
      var d = document.createElement('div'); d.id = 'mfSummary'; d.className = 'mf-sum';
      var first = tr.querySelector('h4'); if (first) first.insertAdjacentElement('afterend', d); else tr.insertBefore(d, tr.firstChild);
    }
  }
  function renderSummary() {
    var d = document.getElementById('mfSummary'); if (!d) return;
    var p = progress(), html;
    if (!p.done && !p.badges && !p.streak) html = '<p class="mf-sum-new">' + esc(T.sumNew) + '</p>';
    else {
      html = '<div class="mf-sum-row">' +
        '<span class="mf-chip"><b>' + p.done + (p.total ? ' / ' + p.total : '') + '</b> ' + esc(T.blocks) + '</span>' +
        '<span class="mf-chip"><b>' + p.streak + '</b> ' + esc(p.streak === 1 ? T.streak : T.streaks) + '</span>' +
        '<span class="mf-chip"><b>' + p.badges + '</b> ' + esc(p.badges === 1 ? T.badge1 : T.badgesW) + '</span></div>' +
        '<p class="mf-sum-note">' + esc(T.sumSaved) + '</p>';
    }
    if (d.innerHTML !== html) d.innerHTML = html;
  }

  // ---- 3. Tab 4: progress and badges before the Community celebrations card (which asks for Sync)
  function orderTab4() {
    var root = document.getElementById('engProgress'), comm = document.getElementById('engCommunity');
    var badges = document.getElementById('engBadges'), bc = badges && badges.closest('.eng-card');
    if (!root || !comm || !bc || comm.parentNode !== root || bc.parentNode !== root) return;
    if (bc.nextElementSibling !== comm) root.insertBefore(comm, bc.nextElementSibling);
    comm.classList.remove('sn-comm-top');
  }

  // ---- 4. Sync dialog: optional-backup note, created with the dialog
  function signedIn() { if (window.CTS_SYNC_SIGNED_IN === true) return true; try { return !!localStorage.getItem(SB_STORE); } catch (e) { return false; } }
  function syncNote() {
    var out = document.getElementById('ctsSyncOut'), desc = document.getElementById('ctsSyncDescOut'); if (!out || !desc) return;
    var n = document.getElementById('mfSyncNote');
    if (!n) { n = document.createElement('p'); n.id = 'mfSyncNote'; n.className = 'mf-sync-note'; n.textContent = T.modal; out.insertBefore(n, desc); }
    n.hidden = signedIn();
  }

  var t = 0;
  function refresh() { try { buildRow(); labelRow(); orderCards(); renderSummary(); orderTab4(); syncNote(); } catch (e) { /* optional */ } }
  function soon() { clearTimeout(t); t = setTimeout(refresh, 80); }
  function start() {
    refresh();
    [300, 900, 2000].forEach(function (ms) { setTimeout(refresh, ms); });
    document.addEventListener('click', soon, true);
    document.addEventListener('change', soon, true);
    window.addEventListener('storage', soon);
    window.addEventListener('pageshow', soon);
    setInterval(refresh, 1500);
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', start); else start();
  window.ttsMobileFirst = { refresh: refresh };
})();
</script>
'''

def apply(s, lang='en'):
    t = T[lang]
    assert 'id="mfJs"' not in s, 'mobile first already applied'
    for need in ('id="startWelcome"', 'id="ttsAuWelcome"', 'id="ssbTrackCard"', 'id="ssbSyncCard"'):
        assert s.count(need) == 1, (lang, need, s.count(need))
    # directional wording: the How to use step that pointed "above" to the Sync link
    s, n = re.subn(t['howOld'], '<li>' + t['how'].replace('{sync}', t['syncLink']) + '</li>', s, count=1)
    assert n == 1, (lang, 'how-to step not found')
    assert s.count('</head>') == 1 and s.count('</body>') == 1
    s = s.replace('</head>', CSS + '</head>', 1)
    s = s.replace('</body>', JS % json.dumps(t, ensure_ascii=False) + '</body>', 1)
    return s
