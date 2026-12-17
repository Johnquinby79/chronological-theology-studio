# Spanish Phase 4 (staging): BLL Bible chapter audio in the Spanish Scripture reader. John approved Phase 4 on 2026-12-16
# ([t465s2222]: "AudioBiblia.org with Internet Archive automatic backup ... build on staging"; [t465u]: player for what is available, a Spanish
# note where audio is missing). Gated by SPANISH_P4_LIVE in tools/build_preview.py (False: staging /preview/es/ only; live /es/ unchanged).
# apply() runs on the finished Spanish page after tools/spanish_p3.py.
#   - Primary: AudioBiblia.org official public-domain BLL chapter audio, https://audiobiblia.org/spabll_ab/{CODE}{NN}.m4a (Psalms 3 digits, PSA023).
#   - Backup: the identical public-domain copy on Internet Archive (item 01-genesis-audio-completo). Each chapter's exact IA file name comes from
#     tools/i18n/es/p4/bll_audio_map.json, built from the real IA metadata by build_map.py (accents, 05_ / 34_ duplicates, 62_1Juan01, 64_3_Juan_01).
#   - If the AudioBiblia.org file fails (error event, or no data within 15 s), that chapter switches once to its IA file and keeps playing (same
#     position). If the IA file fails too, a short Spanish message is shown; no retry loop. A new chapter / a new tap on play starts again at AudioBiblia.
#   - The Phase 3 early "return;" in audioReaderShow() and the CSS that hid .rs-listen-btn, .rs-au and .rdr-audio are undone; the reader player is the
#     existing one (play, seek, speed, next-chapter auto-advance, chapter-pill switching), with Spanish labels, no narrator menu (one voice),
#     default 1x, and a compact attribution line with links to audiobiblia.org and ebible.org.
#   - The 14 deuterocanonical books and 1-2 Enoch: no Listen pill, no player; the Spanish note is shown in the player's place.
import json, os
TOOLS = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.dirname(TOOLS)
MAP = os.path.join(TOOLS, 'i18n', 'es', 'p4', 'bll_audio_map.json')
CSS_P3 = ('/* Spanish page (Phase 3): Spanish narration on the Listen buttons. The reader\'s Bible chapter audio is English (BSB), so it stays hidden;\n'
          '   the Spanish creator clip is narrated (Jorge / Paloma), so John\'s "Read by John" label is hidden. */\n'
          '.rs-listen-btn, .rs-au, .rdr-audio, #ttsAuMini .cn-readby { display: none !important; }\n')
CSS_P4 = ('/* Spanish page (Phase 4, staging): BLL chapter audio in the reader (tools/spanish_p4.py). John\'s "Read by John" label stays hidden.\n'
          '   Books without Spanish chapter audio (deuterocanon, 1-2 Enoch): no Listen pill, the Spanish note shows in the player\'s place. */\n'
          '#ttsAuMini .cn-readby { display: none !important; }\n'
          '.rdr-panel.es4-noau .rs-listen-btn, .rdr-panel.es4-noau .rs-au-hide { display: none !important; }\n'
          '.rdr-panel.rs-on.es4-noau .rs-au { display: block !important; }\n'
          '.rdr-au-credit a { color: inherit; text-decoration: underline; text-underline-offset: 2px; }\n'
          '.rdr-au-err { margin-top: 0.3rem; font-size: 0.72rem; color: #b45309; }\n'
          '.rdr-au-err[hidden] { display: none; }\n'
          'html.dark .rdr-au-err { color: #fbbf24 !important; }\n')
EARLY_RETURN = "function audioReaderShow(p, chs, book) {\n      return;  // Spanish page: the Bible chapter audio is English (BSB), so it is not offered here (tools/spanish_p3.py)\n"
NOTE = 'El audio de capítulos en español cubre los 66 libros canónicos y aún no está disponible para este libro.'
ERR = 'No se pudo cargar el audio de este capítulo. Inténtalo de nuevo más tarde.'
CREDIT = ('Audio: Santa Biblia libre Latinoamericana (BLL) · <a href="https://audiobiblia.org/" target="_blank" rel="noopener">AudioBiblia.org</a> / '
          '<a href="https://ebible.org/" target="_blank" rel="noopener">eBible.org</a> · Dominio público')

def _map_js():
    m = json.load(open(MAP, encoding='utf-8'))['books']
    assert len(m) == 66 and sum(len(b['ia']) for b in m.values()) == 1189
    return json.dumps({s: [b['ab'], b['ia']] for s, b in m.items()}, ensure_ascii=False, separators=(',', ':'))

def _helpers():
    return r"""    // ---- Spanish Phase 4 (staging): BLL chapter audio (tools/spanish_p4.py). slug -> [AudioBiblia.org book code, Internet Archive file names by chapter]
    const ES4_MAP = __MAP__;
    const ES4_AB = 'https://audiobiblia.org/spabll_ab/', ES4_IA = 'https://archive.org/download/01-genesis-audio-completo/';
    const ES4 = { fb: false, failed: false, want: false, pos: 0, timer: null, gen: 0 };
    function es4AbUrl(slug, ch) { const b = ES4_MAP[slug]; if (!b) return null; return ES4_AB + b[0] + String(ch).padStart(b[0] === 'PSA' ? 3 : 2, '0') + '.m4a'; }
    function es4IaUrl(slug, ch) { const b = ES4_MAP[slug]; return b && b[1][ch - 1] ? ES4_IA + encodeURIComponent(b[1][ch - 1]) : null; }
    function es4ClearTimer() { if (ES4.timer) { clearTimeout(ES4.timer); ES4.timer = null; } }
    function es4ArmTimer(a) {  // a stalled primary (no error, no data) also falls back after 15 s
      es4ClearTimer(); if (ES4.fb) return;
      ES4.timer = setTimeout(() => { ES4.timer = null; if (!ES4.fb && BSB.el === a && a.readyState < 2 && (ES4.want || !a.paused)) es4Fallback(a); }, 15000);
    }
    function es4Set(a, url, play, pos) {
      const gen = ++ES4.gen; a.src = url; a.playbackRate = auPrefs().speed;
      if (pos > 0) a.addEventListener('loadedmetadata', function once() { a.removeEventListener('loadedmetadata', once); if (gen === ES4.gen && isFinite(a.duration)) { try { a.currentTime = Math.min(pos, Math.max(0, a.duration - 0.5)); } catch (e) {} } });
      if (play) { a.preload = 'auto'; es4ArmTimer(a); a.play().then(() => { a.playbackRate = auPrefs().speed; }).catch(() => {}); } else { a.preload = 'none'; }
    }
    function es4Fallback(a) {
      es4ClearTimer(); if (ES4.fb || !BSB.slug) return;
      const u = es4IaUrl(BSB.slug, BSB.ch); if (!u) { es4Fail(a); return; }
      const play = ES4.want || !a.paused, pos = Math.max(isFinite(a.currentTime) ? a.currentTime : 0, ES4.pos || 0);  // a media error can reset currentTime to 0
      ES4.fb = true; a.pause(); es4Set(a, u, play, pos); bsbRefresh();
    }
    function es4Fail(a) {
      es4ClearTimer(); ES4.failed = true; ES4.want = false; try { a.pause(); } catch (e) {}
      const box = reader.el && reader.el.querySelector('.rdr-audio'); if (box) { let m = box.querySelector('.rdr-au-err'); if (!m) { m = document.createElement('p'); m.className = 'rdr-au-err'; m.setAttribute('role', 'status'); box.appendChild(m); } m.textContent = '__ERR__'; m.hidden = false; }
      bsbRefresh();
    }
    function es4ClearErr() { const m = reader.el && reader.el.querySelector('.rdr-audio .rdr-au-err'); if (m) m.hidden = true; }
    function es4Panel(noau) { const p = reader.el && reader.el.querySelector('.rdr-panel'); if (p) p.classList.toggle('es4-noau', !!noau); }
""".replace('__MAP__', _map_js()).replace('__ERR__', ERR)

BSB_EL_OLD = """      a.addEventListener('timeupdate', bsbRefresh); a.addEventListener('play', bsbRefresh); a.addEventListener('pause', bsbRefresh); a.addEventListener('loadedmetadata', bsbRefresh);
"""
BSB_EL_NEW = BSB_EL_OLD + """      a.addEventListener('error', () => { if (!BSB.slug || ES4.failed || !a.getAttribute('src')) return; if (!ES4.fb) es4Fallback(a); else es4Fail(a); });
      a.addEventListener('playing', () => { ES4.want = false; es4ClearTimer(); });
      a.addEventListener('loadeddata', es4ClearTimer);
      a.addEventListener('timeupdate', () => { if (!ES4.fb && a.currentTime > 0) ES4.pos = a.currentTime; });  // last position heard from AudioBiblia.org, restored if it fails mid-chapter
      a.addEventListener('pause', () => { if (!a.ended) ES4.want = false; });
"""
LOAD_OLD = """      const a = bsbEl(); BSB.ch = ch; a.pause();
      a.src = bsbUrl(BSB.slug, ch, auPrefs().narrator); a.playbackRate = auPrefs().speed;
      if (play) { a.preload = 'auto'; a.play().then(() => { a.playbackRate = auPrefs().speed; }).catch(() => {}); } else { a.preload = 'none'; }
      bsbRefresh();"""
LOAD_NEW = """      const a = bsbEl(); BSB.ch = ch; a.pause();
      es4ClearTimer(); ES4.fb = false; ES4.failed = false; ES4.want = !!play; ES4.pos = 0; es4ClearErr();
      es4Set(a, es4AbUrl(BSB.slug, ch), play, 0);  // Spanish Phase 4: AudioBiblia.org first
      bsbRefresh();"""

SHOW_OLD_START = "      if (!BSB_BOOKS[p.slug] || book.tr !== 'BSB' || !chs.length) {\n        BSB.slug = null; BSB.chs = []; BSB.ch = null;\n        box.innerHTML = '<p class=\"rdr-au-note\">Human BSB audio covers the 66 canonical books.</p>'; box.hidden = false; return;\n      }"
SHOW_NEW_START = "      if (!ES4_MAP[p.slug] || book.tr !== 'BLL' || !chs.length) {\n        BSB.slug = null; BSB.chs = []; BSB.ch = null; es4Panel(true);\n        box.innerHTML = '<p class=\"rdr-au-note es4-note\">" + NOTE + "</p>'; box.hidden = false; return;\n      }\n      es4Panel(false);"
REPL = [
    (EARLY_RETURN, "function audioReaderShow(p, chs, book) {\n", 1),
    ("    function bsbEl() {\n", None, 1),  # helpers inserted before bsbEl
    (BSB_EL_OLD, BSB_EL_NEW, 1),
    (LOAD_OLD, LOAD_NEW, 1),
    (SHOW_OLD_START, SHOW_NEW_START, 1),
    ("aria-label=\"Play chapter audio\"", "aria-label=\"Reproducir el audio del capítulo\"", 1),
    ("aria-label=\"Seek in chapter audio\"", "aria-label=\"Posición en el audio del capítulo\"", 1),
    ("(BSB_NARRATORS.length > 1 ? '<select class=\"rdr-au-nar\"", "(false ? '<select class=\"rdr-au-nar\"", 1),  # one Spanish voice: no narrator menu
    ("'<p class=\"rdr-au-credit\">Human audio: Berean Standard Bible, Public Domain · Occasional phrasing may vary slightly from the updated text.</p>'", "'<p class=\"rdr-au-credit\">" + CREDIT + "</p>'", 1),
    ("function audioReaderClose() { if (BSB.el) {", "function audioReaderClose() { es4ClearTimer(); ES4.want = false; if (BSB.el) {", 1),
    ("(BSB.slug === 'psalms' ? 'Psalm ' : BSB.name + ' ') + BSB.ch;", "(BSB.slug === 'psalms' ? 'Salmo ' : BSB.name + ' ') + BSB.ch;", 1),
    ("btn.setAttribute('aria-label', (playing ? 'Pause' : 'Play') + ' chapter audio');", "btn.setAttribute('aria-label', (playing ? 'Pausar' : 'Reproducir') + ' el audio del capítulo');", 1),
    ("s.setAttribute('aria-valuetext', auFmt(a.currentTime) + ' of ' + (d ? auFmt(d) : 'unknown length')); s.style.setProperty('--p', (d ? a.currentTime / d * 100 : 0) + '%');\n      { const sp2 = box.querySelector('.tts-au-speed');",
     "s.setAttribute('aria-valuetext', auFmt(a.currentTime) + ' de ' + (d ? auFmt(d) : 'duración desconocida')); s.style.setProperty('--p', (d ? a.currentTime / d * 100 : 0) + '%');\n      { const sp2 = box.querySelector('.tts-au-speed');", 1),
    # play button: after both sources failed, a new tap starts again from AudioBiblia.org
    ("if (t.closest('[data-bsb-act=\"play\"]')) { const a = bsbEl();", "if (t.closest('[data-bsb-act=\"play\"]')) { if (ES4.failed) { bsbLoad(BSB.ch, true); return; } ES4.want = !!(BSB.el && BSB.el.paused); const a = bsbEl();", 1),
    # reader slim Listen pill and Hide player link: Spanish labels
    ("b.setAttribute('aria-label', on ? 'Listen: chapter audio is playing' : 'Listen: chapter audio');", "b.setAttribute('aria-label', on ? 'Escuchar: el audio del capítulo se está reproduciendo' : 'Escuchar capítulo');", 1),
    ("aria-expanded=\"false\" aria-label=\"Listen: chapter audio\">", "aria-expanded=\"false\" aria-label=\"Escuchar capítulo\">", 1),
    ("<button type=\"button\" class=\"rs-au-hide\">Hide player ▴</button>", "<button type=\"button\" class=\"rs-au-hide\">Ocultar el reproductor ▴</button>", 1),
]
def _rep(s, old, new, count):
    n = s.count(old)
    assert (n == count) if count else n >= 1, ('spanish_p4', n, count, old[:110])
    return s.replace(old, new)
def apply(s, live=False):
    s = _rep(s, CSS_P3, CSS_P4, 1)
    for old, new, n in REPL:
        if new is None:
            assert s.count(old) == 1, ('spanish_p4', old)
            s = s.replace(old, _helpers() + old); continue
        s = _rep(s, old, new, n)
    return s
