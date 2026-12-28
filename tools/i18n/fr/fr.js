/* French page runtime (tools/i18n/fr/fr.js, added by tools/french.py on /fr/ only). */
(function () {
  document.documentElement.classList.add('tts-fr');
  var D = /*FR_DICT*/{};
  var B = /*FR_BOOKS*/{};
  var names = Object.keys(B).sort(function (a, b) { return b.length - a.length; });
  var esc = function (s) { return s.replace(/[.*+?^$()|[\]\\{}]/g, '\\$&'); };
  var bookRx = names.length ? new RegExp('(^|[^A-Za-zÀ-ÿ])(' + names.map(esc).join('|') + ')(?![A-Za-zÀ-ÿ])', 'g') : null;
  var frNames = Object.keys(B).map(function (k) { return B[k]; });
  var allNames = names.concat(frNames).sort(function (a, b) { return b.length - a.length; }).map(esc).join('|');
  var refOnly = new RegExp('^(?:(?:' + allNames + ')|[0-9 ;,:\u2013\u2014\\-+*&.]|\\[|\\])+$');
  function conv(s) { var o = bookRx ? s.replace(bookRx, function (m, pre, name) { return pre + B[name]; }) : s; return o.replace(/\bPsaumes (\d+)(?=$|[^\d,\u2013\-])/g, 'Psaume $1'); }
  var tr = function (v) { return { NLT: 'LSG', NRSVUE: 'NRSVUE' }[v] || v; };
  var RULES = [
    [/^Read here: (.+)$/, function (m) { return 'Lire ici : ' + conv(m[1]); }],
    [/^(.+): read here$/, function (m) { return conv(m[1]) + ' : lire ici'; }],
    [/^Status for (.+)$/, function (m) { return 'Statut de ' + conv(m[1]); }],
    [/^Next era: (.+)$/, function (m) { return 'Période suivante : ' + m[1]; }],
    [/^Previous era: (.+)$/, function (m) { return 'Période précédente : ' + m[1]; }],
    [/^Or read (.+) on Bible Gateway \((NLT|NRSVUE)\) ↗$/, function (m) { return 'Ou lire ' + conv(m[1]) + ' sur Bible Gateway (' + tr(m[2]) + ') ↗'; }],
    [/^Read on Bible Gateway \((NLT|NRSVUE)\)$/, function (m) { return 'Lire sur Bible Gateway (' + tr(m[1]) + ')'; }],
    [/^Open Era (\d) Seminar Module →$/, function (m) { return 'Ouvrir le module de séminaire de la période ' + m[1] + ' →'; }],
    [/^(\d+)\/(\d+) done$/, function (m) { return m[1] + '/' + m[2] + ' terminés'; }],
    [/^Days (\d+)–(\d+)$/, function (m) { return 'Jours ' + m[1] + '–' + m[2]; }],
    [/^Day (\d+)$/, function (m) { return 'Jour ' + m[1]; }],
    [/^\(≈([\d.]+) wks?\)$/, function (m) { return '(≈' + m[1].replace('.', ',') + ' sem.)'; }],
    [/^(.+) \[Protestant Canon\]$/, function (m) { return conv(m[1]) + ' [Canon protestant]'; }],
    [/^Today at (.+)$/, function (m) { return 'Aujourd’hui à ' + m[1]; }],
    [/^Yesterday at (.+)$/, function (m) { return 'Hier à ' + m[1]; }],
    [/^(\S+) · Public domain$/, function (m) { return m[1] + ' · Domaine public'; }],
    [/^Complete & Next: Ch (\d+) →$/, function (m) { return 'Terminer et suivant : ch. ' + m[1] + ' →'; }],
    [/^Ch (\d+)$/, function (m) { return 'Ch. ' + m[1]; }],
    [/^(\d+) of (\d+) checked$/, function (m) { return m[1] + ' sur ' + m[2] + ' cochés'; }],
    [/^Start: (.+)$/, function (m) { return 'Début : ' + conv(m[1]); }],
    [/^Up next: (.+)$/, function (m) { return 'À suivre : ' + conv(m[1]); }],
    [/^(.*?)\s*Last backup: (.+)\.$/, function (m) { var a = m[1] ? translate(m[1]) : ''; return ((a == null ? m[1] : a) + ' Dernière sauvegarde : ' + m[2] + '.').trim(); }],
    [/^Psalms? (.+)$/, function (m) { return (/[,–-]/.test(m[1]) ? 'Psaumes ' : 'Psaume ') + m[1]; }]
  ];
  function translate(t) {
    if (!t || !/[A-Za-z]/.test(t)) return null;
    if (Object.prototype.hasOwnProperty.call(D, t)) return D[t];
    for (var i = 0; i < RULES.length; i++) { var m = t.match(RULES[i][0]); if (m) return RULES[i][1](m); }
    if (refOnly.test(t)) { var c = conv(t).replace(/\bPsalms\b/g, 'Psaumes').replace(/\bPsalm\b/g, 'Psaume'); if (c !== t) return c; }
    return null;
  }
  var SKIP = 'textarea, script, style, input, [contenteditable], .rdr-body, .fr-p2, .tts-lang-banner, .tts-lang-sync';
  function doText(n) {
    var v = n.nodeValue; if (!v || v.length > 1500) return;
    var t = v.replace(/\s+/g, ' ').trim(); var out = translate(t); if (out == null || out === t) return;
    var p = n.parentElement; if (!p || p.closest(SKIP)) return;
    var lead = v.match(/^\s*/)[0], tail = v.match(/\s*$/)[0];
    n.nodeValue = lead + out + tail;
  }
  var ATTRS = ['aria-label', 'placeholder', 'title'];
  function doEl(el) {
    if (el.closest && el.closest('.fr-p2')) return;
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
