# Spanish Phase 3 (staging): Spanish narration for the Listen buttons on the Spanish page. John approved Phase 3 on 2026-12-16
# ([pt457u] "Let's do it"). Gated by SPANISH_P3_LIVE in tools/build_preview.py; apply() runs on the finished Spanish page (tools/spanish.py build_es).
#   - The Spanish page loads its own manifest, audio/manifest.json next to the page (preview/es/audio/ on staging, es/audio/ after a live
#     release), built by tools/audio_build_es.py: the same tracks as English (era lessons and reading-block guides, Start Here welcome,
#     References & Tools intro, Key Word Studies, Red Threads, Tradition Perspectives, About the creator), read by two Spanish narrators
#     John picked ([pt459u], [pt460u]): Jorge (es-MX-JorgeNeural, the "brian" slot) and Paloma (es-US-PalomaNeural, the "emma" slot).
#     The voice switcher shows Jorge / Paloma in place of Brian / Emma.
#   - AU_VER (the ?v= cache-buster) is the hash of the Spanish manifest.
#   - Listen buttons, the era lesson bar and the mini player are shown, with Spanish labels, aria labels and status text.
#   - The Bible chapter audio in the reader stays hidden and is never loaded on /es/: it is the English Berean Standard Bible
#     (openbible.com), while the Spanish reader shows the Spanish text.
#   - About the creator: English plays John's own recording; Spanish plays the Spanish narrator reading the Spanish card text
#     (section "creator" in the Spanish manifest, Jorge or Paloma), so the voice switcher stays and the clip uses the normal narrator speed.
#   - Era 1 Key Word Study fixes (staging until SPANISH_P3_LIVE): six cards still showed the English NLT word after "En español:" and one
#     term read "Tohu and bohu"; DATA_FIXES puts the Spanish (NTV wording) in the Spanish page data.
import hashlib, os
TOOLS = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.dirname(TOOLS)
CSS_P1 = '/* Spanish page (Phase 1): narration and Bible audio are English, so audio controls are hidden until Phase 3. */\n[class^="tts-au"], [class*=" tts-au"], .rs-listen-btn, .rs-au, .rdr-audio, audio { display: none !important; }\n'
CSS_P3 = ('/* Spanish page (Phase 3): Spanish narration on the Listen buttons. The reader\'s Bible chapter audio is English (BSB), so it stays hidden;\n'
          '   the Spanish creator clip is narrated (Jorge / Paloma), so John\'s "Read by John" label is hidden. */\n'
          '.rs-listen-btn, .rs-au, .rdr-audio, #ttsAuMini .cn-readby { display: none !important; }\n')
DATA_FIXES = [
    ('"term": "Tselem", "nlt": "image"', '"term": "Tselem", "nlt": "imagen"'),
    ('"term": "Berit", "nlt": "covenant"', '"term": "Berit", "nlt": "pacto"'),
    ('"term": "Tohu and bohu", "nlt": "formless and empty"', '"term": "Tohu y bohu", "nlt": "no tenía forma y estaba vacía"'),
    ('"term": "Ruach", "nlt": "a wind"', '"term": "Ruach", "nlt": "un viento"'),
    ('"term": "Raqia", "nlt": "a space"', '"term": "Raqia", "nlt": "un espacio"'),
    ('"term": "Shabat", "nlt": "rested"', '"term": "Shabat", "nlt": "descansó"'),
]
# (English in the page code, Spanish, expected count; 0 = at least once)
REPL = [
    ("fetch(auUrl('../audio/manifest.json')", "fetch(auUrl('audio/manifest.json')", 1),
    ('<span>Listen</span>', '<span>Escuchar</span>', 0),
    ('aria-label="Narrator voice"', 'aria-label="Voz del narrador"', 1),
    ("aria-label=\"Listen to the ' + readerEsc(era.badge) + ' lesson\"", "aria-label=\"Escuchar la lección: ' + readerEsc(era.badge) + '\"", 1),
    ('aria-label="Play era lesson"', 'aria-label="Reproducir la lección de la era"', 1),
    ('<span class="tts-au-label">Listen to Era Lesson</span>', '<span class="tts-au-label">Escuchar la lección de la era</span>', 1),
    ('aria-label="Seek in era lesson"', 'aria-label="Posición en la lección de la era"', 1),
    (' playback speed', ' (velocidad de reproducción)', 0),
    ("aria-label=\"Listen to the guide for ' + readerEsc(b.ref)", "aria-label=\"Escuchar la guía de ' + readerEsc(b.ref)", 1),
    ("'Reading guide audio'", "'Audio de la guía de lectura'", 1),
    ('data-au-act="mini" aria-label="Play"', 'data-au-act="mini" aria-label="Reproducir"', 1),
    ('aria-label="Seek in reading guide"', 'aria-label="Posición en la guía de lectura"', 1),
    ('aria-label="Close audio player"', 'aria-label="Cerrar el reproductor de audio"', 1),
    ("(playing ? 'Pause' : 'Play') + (root.classList.contains('tts-au-bar') ? ' era lesson' : '')",
     "(playing ? 'Pausar' : 'Reproducir') + (root.classList.contains('tts-au-bar') ? ' la lección de la era' : '')", 1),
    ("'Listen to the Start Here welcome'", "'Escuchar la bienvenida de Empieza aquí'", 1),
    ("'Listen to the word study '", "'Escuchar el estudio de la palabra '", 1),
    ("'Listen to the Red Thread '", "'Escuchar el Hilo rojo '", 1),
    ("'Listen to how different traditions read '", "'Escuchar cómo leen las distintas tradiciones: '", 1),
    ("'Listen to the Reference overview'", "'Escuchar el resumen de Referencias y herramientas'", 1),
    ('<span>Listen to John</span>', '<span>Escuchar</span>', 1),
    ('aria-label="Listen to John reading About the creator"', 'aria-label="Escuchar Acerca del creador (narración en español)"', 1),
    ("lab.textContent = 'Read by John'", "lab.textContent = 'Narración en español'", 1),
    ("(k === 'brian' ? 'Brian' : 'Emma')", "(k === 'brian' ? 'Jorge' : 'Paloma')", 1),
    ("const john = typeof AU !== 'undefined' && AU.mode === 'sec' && AU.eraKey === 'creator' && !!AU.seg;", "const john = false;  // Spanish: the creator clip is narrated by Jorge / Paloma", 1),
    ("title: 'About the creator (read by John)'", "title: 'Acerca del creador'", 1),
    ("(AU.mode === 'sec' && AU.eraKey === 'creator') ? sp :", "false ? sp :", 1),  # the Spanish creator clip is narrated: normal narrator speed
    # the English BSB chapter audio is never set up on the Spanish reader (no English audio on /es/)
    ("function audioReaderShow(p, chs, book) {\n", "function audioReaderShow(p, chs, book) {\n      return;  // Spanish page: the Bible chapter audio is English (BSB), so it is not offered here (tools/spanish_p3.py)\n", 1),
]
def _rep(s, old, new, count):
    n = s.count(old)
    assert (n == count) if count else n >= 1, ('spanish_p3', n, count, old[:100])
    return s.replace(old, new)
def manifest_path(live):
    return os.path.join(REPO, 'es' if live else os.path.join('preview', 'es'), 'audio', 'manifest.json')
def apply(s, live):
    mp = manifest_path(live)
    assert os.path.exists(mp), ('spanish_p3: Spanish audio manifest missing (run tools/audio_build_es.py; a live release copies preview/es/audio/ to es/audio/)', mp)
    s = _rep(s, CSS_P1, CSS_P3, 1)
    for old, new in DATA_FIXES: s = _rep(s, old, new, 1)
    for old, new, n in REPL: s = _rep(s, old, new, n)
    i = s.index("const AU_VER = '") + len("const AU_VER = '"); j = s.index("'", i)
    s = s[:i] + hashlib.sha256(open(mp, 'rb').read()).hexdigest()[:8] + s[j:]
    return s
