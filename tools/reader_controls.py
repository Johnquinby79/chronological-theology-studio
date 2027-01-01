# Collapsible translation note and 15-second rewind (2027-01-01, John [t748u]).
# READER_CONTROLS_LIVE = False in tools/build_preview.py: staging only, in all four editions.
import json, os, re

LABELS = {
 'en': {'show': 'Show note', 'hide': 'Hide note', 'back': 'Back 15 seconds'},
 'es': {'show': 'Ver nota', 'hide': 'Ocultar nota', 'back': 'Retroceder 15 segundos'},
 'pt': {'show': 'Ver nota', 'hide': 'Ocultar nota', 'back': 'Voltar 15 segundos'},
 'fr': {'show': 'Voir la note', 'hide': 'Masquer la note', 'back': 'Reculer de 15 secondes'},
}

CSS = """<style id="ttsReaderControlsCss">
.rdr-panel button.rdr-note-toggle { display: inline-flex; flex-wrap: wrap; align-items: center; gap: 0.2rem 0.4rem; max-width: 100%; margin: 0; padding: 0.2rem 0.5rem; border: 1px solid #8a8178; font-family: inherit; font-size: 0.72rem; font-weight: 700; line-height: 1.3; text-align: left; cursor: pointer; }
.rdr-panel button.rdr-note-toggle:hover { border-color: #F7931A; }
.rdr-note-action { display: inline-flex; align-items: center; gap: 0.2rem; color: #ffc879; white-space: nowrap; }
.rdr-note-action svg { width: 0.85rem; height: 0.85rem; flex: none; transition: transform 0.15s ease; }
.rdr-note-toggle[aria-expanded="true"] .rdr-note-action svg { transform: rotate(180deg); }
.rdr-panel .rdr-expect[hidden] { display: none !important; }
.rdr-panel button.rdr-note-toggle:focus-visible, .tts-au-rewind:focus-visible { outline: 3px solid #F7931A; outline-offset: 2px; }
.tts-au-rewind { flex: none; display: inline-flex; align-items: center; justify-content: center; width: 2.25rem; height: 1.75rem; min-height: 1.75rem; box-sizing: border-box; padding: 0; border-radius: 9999px; border: 1px solid #57534e; color: #f5f5f4; background: transparent; cursor: pointer; }
.tts-au-rewind:hover { border-color: #F7931A; }
.tts-au-rewind svg { width: 1.45rem; height: 1.45rem; }
@media (prefers-reduced-motion: reduce) { .rdr-note-action svg { transition: none; } }
</style>
"""

JS = r"""
    // ---- Collapsible translation note and 15-second rewind (tools/reader_controls.py)
    (function () {
      const L = __LABELS__;
      const KEY = 'tts-reader-translation-note-v1';
      let expanded = false, memoryOnly = false;
      try { expanded = localStorage.getItem(KEY) === 'expanded'; } catch (e) { memoryOnly = true; }

      function load() {
        if (!memoryOnly) {
          try { expanded = localStorage.getItem(KEY) === 'expanded'; } catch (e) { memoryOnly = true; }
        }
      }
      function paint(wrap) {
        if (!wrap) return;
        const tr = wrap.querySelector('.rdr-badge-tr'), note = wrap.querySelector('.rdr-expect');
        if (!tr || !note) return;
        if (!tr.querySelector('.rdr-note-label')) {
          const label = document.createElement('span'); label.className = 'rdr-note-label';
          while (tr.firstChild) label.appendChild(tr.firstChild);
          tr.appendChild(label);
          const action = document.createElement('span'); action.className = 'rdr-note-action';
          const text = document.createElement('span'); text.className = 'rdr-note-action-text';
          action.appendChild(text);
          action.insertAdjacentHTML('beforeend', '<svg aria-hidden="true" focusable="false" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M6 9l6 6 6-6"/></svg>');
          tr.appendChild(action);
        }
        note.hidden = !expanded;
        tr.setAttribute('aria-expanded', String(expanded));
        tr.setAttribute('aria-controls', note.id);
        tr.querySelector('.rdr-note-action-text').textContent = expanded ? L.hide : L.show;
      }
      window.__readerControlsPaint = function (wrap, opening) {
        if (opening) load();
        paint(wrap);
      };
      document.addEventListener('click', (e) => {
        const t = e.target && e.target.closest ? e.target : null;
        if (!t) return;
        const toggle = t.closest('.rdr-overlay button.rdr-note-toggle');
        if (toggle) {
          expanded = toggle.getAttribute('aria-expanded') !== 'true';
          try { localStorage.setItem(KEY, expanded ? 'expanded' : 'collapsed'); memoryOnly = false; }
          catch (err) { memoryOnly = true; }
          paint(toggle.closest('.rdr-overlay'));
          return;
        }
        const back = t.closest('[data-au-rewind]');
        if (!back) return;
        const chapter = back.closest('.rdr-audio');
        if (chapter) {
          const a = BSB.el;
          if (!a || !BSB.slug || a.readyState < 1) return;
          const now = Number.isFinite(a.currentTime) ? a.currentTime : 0;
          const target = Math.max(0, now - 15);
          a.currentTime = target;
          if (typeof ES4 !== 'undefined' && !ES4.fb) ES4.pos = target;
          if (typeof PT4 !== 'undefined' && !PT4.fb) PT4.pos = target;
          bsbRefresh();
          return;
        }
        const scope = back.closest('.tts-au-bar, .tts-au-mini');
        if (!scope || !AU.seg || !AU.el || AU.el.readyState < 1) return;
        if (scope.classList.contains('tts-au-bar')) {
          const k = auEraKey(scope.dataset.auEra);
          if (!(AU.mode === 'era' && AU.eraKey === k)) return;
        }
        const now = auPos();
        const target = Math.max(0, (Number.isFinite(now) ? now : 0) - 15);
        AU.atEnd = false;
        AU.el.currentTime = Math.max(0, auToRaw(target), AU.seg.start);
        auRefresh();
      });
      window.addEventListener('storage', (e) => {
        if (e.key === KEY || e.key === null) {
          expanded = e.newValue === 'expanded';
          if (reader.el) paint(reader.el);
        }
      });
    })();

"""

def _one(s, old, new, count=1):
    n = s.count(old)
    assert n == count, ('reader_controls', old[:100], n, count)
    return s.replace(old, new)

def apply(s, lang):
    labels = LABELS[lang]
    # Turn the translation chip itself into a native button.
    pattern = r'<div class="rdr-meta"><span class="rdr-badge rdr-badge-tr">([^<]*)</span>'
    s, n = re.subn(pattern, r'<div class="rdr-meta"><button type="button" class="rdr-badge rdr-badge-tr rdr-note-toggle" aria-expanded="false" aria-controls="rdr-translation-note">\1</button>', s)
    assert n == 1, ('reader_controls', lang, 'translation chip', n)
    s = _one(s, '<p class="rdr-expect"></p>', '<p class="rdr-expect" id="rdr-translation-note" hidden></p>')
    opening = '      document.body.appendChild(wrap);\n      reader.el = wrap;'
    s = _one(s, opening, opening + '\n      window.__readerControlsPaint(wrap, true);')
    loaded = "wrap.querySelector('.rdr-expect').innerHTML = readerTranslationLine(book, b, p);"
    s = _one(s, loaded, loaded + '\n        window.__readerControlsPaint(wrap, false);')
    button = ('<button type="button" class="tts-au-rewind" data-au-rewind aria-label="' + labels['back'] +
              '" title="' + labels['back'] + '"><svg aria-hidden="true" focusable="false" viewBox="0 0 32 32" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">'
              '<path d="M5.5 12.5A11 11 0 1 1 5 20"/><path d="M5.5 5.5v7h7"/>'
              '<text x="16.5" y="20.5" text-anchor="middle" fill="currentColor" stroke="none" font-size="12" font-weight="700" font-family="Arial, sans-serif">15</text></svg></button>')
    opening_ctrl = """'<div class="tts-au-ctrls"><button type="button" class="tts-au-speed"""
    s = _one(s, opening_ctrl, """'<div class="tts-au-ctrls">""" + button + """<button type="button" class="tts-au-speed""", 3)
    s = _one(s, '    function renderEraDetail() {', JS.replace('__LABELS__', json.dumps(labels, ensure_ascii=False)) + '    function renderEraDetail() {')
    s = _one(s, '</head>', CSS + '</head>')
    return s

def apply_build(out, languages):
    for lang, path in [('en', out)] + [(lang, os.path.join(os.path.dirname(out), lang, 'index.html')) for lang in languages]:
        with open(path, encoding='utf-8') as f:
            s = f.read()
        s = apply(s, lang)
        with open(path, 'w', encoding='utf-8') as f:
            f.write(s)
