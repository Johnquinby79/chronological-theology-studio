/* Spanish page runtime (tools/i18n/es/es.js, added by tools/spanish.py on /es/ only).
   The page's scripts build much of the interface at run time in English. This swaps those strings for Spanish as they appear:
   exact text from dict.json, a few patterns for strings with a reference or number in them, and English book names in references.
   It never touches what a reader types, the reader's Bible text or anything inside a Phase 2 note. */
(function () {
  document.documentElement.classList.add('tts-es');
  var D = /*ES_DICT*/{};
  var B = /*ES_BOOKS*/{};
  var names = Object.keys(B).sort(function (a, b) { return b.length - a.length; });
  var esc = function (s) { return s.replace(/[.*+?^$\{}()|[\]\\]/g, '\\$&'); };
  var bookRx = names.length ? new RegExp('(^|[^A-Za-zÀ-ÿ])(' + names.map(esc).join('|') + ')(?![A-Za-zÀ-ÿ])', 'g') : null;
  var spanishNames = Object.keys(B).map(function (k) { return B[k]; });
  var allNames = names.concat(spanishNames).sort(function (a, b) { return b.length - a.length; }).map(esc).join('|');
  var refOnly = new RegExp('^(?:(?:' + allNames + ')|[0-9 ;,:\u2013\u2014\\-+*&.]|\\[|\\])+$');
  function conv(s) { var o = bookRx ? s.replace(bookRx, function (m, pre, name) { return pre + B[name]; }) : s; return o.replace(/\bSalmos (\d+)(?=$|[^\d,\u2013\-])/g, 'Salmo $1'); }
  var tr = function (v) { return { NLT: 'NTV', NRSVUE: 'DHH' }[v] || v; };
  var RULES = [
    [/^Read here: (.+)$/, function (m) { return 'Leer aquí: ' + conv(m[1]); }],
    [/^(.+): read here$/, function (m) { return conv(m[1]) + ': leer aquí'; }],
    [/^Status for (.+)$/, function (m) { return 'Estado de ' + conv(m[1]); }],
    [/^Next era: (.+)$/, function (m) { return 'Era siguiente: ' + m[1]; }],
    [/^Previous era: (.+)$/, function (m) { return 'Era anterior: ' + m[1]; }],
    [/^Or read (.+) on Bible Gateway \((NLT|NRSVUE)\) ↗$/, function (m) { return 'O lee ' + conv(m[1]) + ' en Bible Gateway (' + tr(m[2]) + ') ↗'; }],
    [/^Read on Bible Gateway \((NLT|NRSVUE)\)$/, function (m) { return 'Leer en Bible Gateway (' + tr(m[1]) + ')'; }],
    [/^Open Era (\d) Seminar Module →$/, function (m) { return 'Abrir el módulo de seminario de la Era ' + m[1] + ' →'; }],
    [/^(\d+)\/(\d+) done$/, function (m) { return m[1] + '/' + m[2] + ' leídos'; }],
    [/^Days (\d+)–(\d+)$/, function (m) { return 'Días ' + m[1] + '–' + m[2]; }],
    [/^Day (\d+)$/, function (m) { return 'Día ' + m[1]; }],
    [/^\(≈([\d.]+) wks?\)$/, function (m) { return '(≈' + m[1].replace('.', ',') + ' sem.)'; }],
    [/^(.+) \[Protestant Canon\]$/, function (m) { return conv(m[1]) + ' [Canon protestante]'; }],
    [/^Today at (.+)$/, function (m) { return 'Hoy a las ' + m[1]; }],
    [/^Yesterday at (.+)$/, function (m) { return 'Ayer a las ' + m[1]; }],
    [/^(\S+) · Public domain$/, function (m) { return m[1] + ' · Dominio público'; }],
    [/^Complete & Next: Ch (\d+) →$/, function (m) { return 'Completar y siguiente: cap. ' + m[1] + ' →'; }],
    [/^Ch (\d+)$/, function (m) { return 'Cap. ' + m[1]; }],
    [/^(\d+) of (\d+) checked$/, function (m) { return m[1] + ' de ' + m[2] + ' marcados'; }],
    [/^Start: (.+)$/, function (m) { return 'Inicio: ' + conv(m[1]); }],
    [/^Up next: (.+)$/, function (m) { return 'Lo siguiente: ' + conv(m[1]); }],
    [/^(.*?)\s*Last backup: (.+)\.$/, function (m) { var a = m[1] ? translate(m[1]) : ''; return ((a == null ? m[1] : a) + ' Última copia de seguridad: ' + m[2] + '.').trim(); }],
    [/^Psalms? (.+)$/, function (m) { return (/[,–-]/.test(m[1]) ? 'Salmos ' : 'Salmo ') + m[1]; }]
  ];
  function translate(t) {
    if (!t || !/[A-Za-z]/.test(t)) return null;
    if (Object.prototype.hasOwnProperty.call(D, t)) return D[t];
    for (var i = 0; i < RULES.length; i++) { var m = t.match(RULES[i][0]); if (m) return RULES[i][1](m); }
    if (refOnly.test(t)) { var c = conv(t).replace(/\bPsalms\b/g, 'Salmos').replace(/\bPsalm\b/g, 'Salmo'); if (c !== t) return c; }
    return null;
  }
  var SKIP = 'textarea, script, style, input, [contenteditable], .rdr-body, .es-p2, .tts-lang-banner, .tts-lang-sync';
  function doText(n) {
    var v = n.nodeValue; if (!v || v.length > 1500) return;
    var t = v.replace(/\s+/g, ' ').trim(); var out = translate(t); if (out == null || out === t) return;
    var p = n.parentElement; if (!p || p.closest(SKIP)) return;
    var lead = v.match(/^\s*/)[0], tail = v.match(/\s*$/)[0];
    n.nodeValue = lead + out + tail;
  }
  var ATTRS = ['aria-label', 'placeholder', 'title'];
  function doEl(el) {
    if (el.closest && el.closest('.es-p2')) return;
    for (var i = 0; i < ATTRS.length; i++) { var v = el.getAttribute(ATTRS[i]); if (v) { var o = translate(v.trim()); if (o != null && o !== v) el.setAttribute(ATTRS[i], o); } }
  }
  function walk(root) {
    if (root.nodeType === 3) return doText(root);
    if (root.nodeType !== 1) return;
    doEl(root);
    var w = document.createTreeWalker(root, NodeFilter.SHOW_TEXT | NodeFilter.SHOW_ELEMENT), n;
    while ((n = w.nextNode())) { if (n.nodeType === 3) doText(n); else if (n.hasAttribute('aria-label') || n.hasAttribute('placeholder') || n.hasAttribute('title')) doEl(n); }
  }
  function start() {
    walk(document.body);
    new MutationObserver(function (list) {
      for (var i = 0; i < list.length; i++) {
        var r = list[i];
        if (r.type === 'characterData') doText(r.target);
        else if (r.type === 'attributes') doEl(r.target);
        else for (var j = 0; j < r.addedNodes.length; j++) walk(r.addedNodes[j]);
      }
    }).observe(document.body, { childList: true, subtree: true, characterData: true, attributes: true, attributeFilter: ATTRS });
  }
  if (document.body) start(); else document.addEventListener('DOMContentLoaded', start);
})();
