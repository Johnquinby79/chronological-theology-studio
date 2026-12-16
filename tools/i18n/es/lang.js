// Language switch (Spanish Phase 1, staging): footer + Sync pop-up switcher, first-visit Spanish banner on the English page.
// The choice is saved on this device only (localStorage tts-lang); nothing is synced and nothing ever redirects.
(function () {
  var ES = document.documentElement.lang === 'es';
  var KEY = 'tts-lang', DKEY = 'tts-lang-banner-dismissed';
  function get(k) { try { return localStorage.getItem(k); } catch (e) { return null; } }
  function set(k, v) { try { localStorage.setItem(k, v); } catch (e) { /* storage blocked */ } }
  document.addEventListener('click', function (e) {
    var a = e.target && e.target.closest ? e.target.closest('[data-lang-set]') : null;
    if (a) set(KEY, a.getAttribute('data-lang-set'));
  }, true);
  function sw() {
    return ES ? '<a href="../" hreflang="en" lang="en" data-lang-set="en">English</a> · <span aria-current="true">Español</span>'
      : '<span aria-current="true">English</span> · <a href="es/" hreflang="es" lang="es" data-lang-set="es">Español</a>';
  }
  function addSync() {
    var d = document.querySelector('.cts-sync-dialog');
    if (!d || d.querySelector('.tts-lang-sync')) return;
    var p = document.createElement('p'); p.className = 'tts-lang-sync';
    p.innerHTML = '<span class="tts-lang-lbl">' + (ES ? 'Idioma:' : 'Language:') + '</span> ' + sw();
    var pr = d.querySelector('#ctsSyncPrivacy');
    if (pr && pr.parentNode) pr.parentNode.insertBefore(p, pr.nextSibling); else d.appendChild(p);
  }
  function init() {
    addSync();
    new MutationObserver(addSync).observe(document.body, { childList: true });
    if (ES) return;
    var nl = (navigator.languages && navigator.languages[0]) || navigator.language || '';
    if (!/^es(-|$)/i.test(nl) || get(DKEY) || get(KEY)) return;
    var main = document.getElementById('mainContent') || document.querySelector('main');
    if (!main) return;
    var b = document.createElement('div'); b.className = 'tts-lang-banner'; b.setAttribute('role', 'region'); b.setAttribute('aria-label', 'Español'); b.lang = 'es';
    b.innerHTML = '<p>¿Prefieres leer en español? Theology Timeline Studio también está disponible en español.</p>' +
      '<a class="tts-lang-go" href="es/" hreflang="es" data-lang-set="es">Ver en español</a>' +
      '<button type="button" class="tts-lang-x">No, gracias</button>';
    main.insertBefore(b, main.firstChild);
    b.querySelector('.tts-lang-x').addEventListener('click', function () { set(DKEY, '1'); b.remove(); });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init); else init();
})();
