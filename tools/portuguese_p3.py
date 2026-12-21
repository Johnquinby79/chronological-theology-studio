# Brazilian Portuguese narration (staging, Week 1 language rollout 2026-12-21): Portuguese narration for the Listen buttons on /preview/pt/.
# Gated by PORTUGUESE_LIVE in tools/build_preview.py; apply() runs on the finished Portuguese page (tools/portuguese.py build_pt). Modeled on tools/spanish_p3.py.
#   - The Portuguese page loads its own manifest, audio/manifest.json next to the page (preview/pt/audio/ on staging), built by
#     tools/audio_build_pt.py: the same tracks as English (era lessons and reading-block guides, Start Here welcome, References & Tools intro,
#     Key Word Studies, Red Threads, Tradition Perspectives, About the creator), read by two Brazilian Portuguese narrators:
#     Antônio (pt-BR-AntonioNeural, the "brian" slot) and Francisca (pt-BR-FranciscaNeural, the "emma" slot).
#     The voice switcher shows Antônio / Francisca in place of Brian / Emma.
#   - AU_VER (the ?v= cache-buster) is the hash of the Portuguese manifest.
#   - Listen buttons, the era lesson bar and the mini player are shown, with Portuguese labels, aria labels and status text.
#   - The Bible chapter audio in the reader stays hidden and is never loaded on /pt/: it is the English Berean Standard Bible
#     (openbible.com), while the Portuguese reader shows the Portuguese text (BLIVRE / BPM).
#   - About the creator: English plays John's own recording; Portuguese plays the Portuguese narrator reading the Portuguese card text
#     (section "creator" in the Portuguese manifest, Antônio or Francisca), so the voice switcher stays and the clip uses the normal narrator speed.
import hashlib, os
TOOLS = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.dirname(TOOLS)
CSS_P1 = '[class^="tts-au"], [class*=" tts-au"], .rs-listen-btn, .rs-au, .rdr-audio, audio { display: none !important; }'
CSS_P3 = ('.rs-listen-btn, .rs-au, .rdr-audio, #ttsAuMini .cn-readby { display: none !important; }'
          '  /* Portuguese page: Portuguese narration on the Listen buttons; English BSB chapter audio stays hidden */')
# (English in the page code, Portuguese, expected count; 0 = at least once)
REPL = [
    ("fetch(auUrl('../audio/manifest.json')", "fetch(auUrl('audio/manifest.json')", 1),
    ('<span>Listen</span>', '<span>Ouvir</span>', 0),
    ('aria-label="Narrator voice"', 'aria-label="Voz do narrador"', 1),
    ("aria-label=\"Listen to the ' + readerEsc(era.badge) + ' lesson\"", "aria-label=\"Ouvir a lição: ' + readerEsc(era.badge) + '\"", 1),
    ('aria-label="Play era lesson"', 'aria-label="Reproduzir a lição da era"', 1),
    ('<span class="tts-au-label">Listen to Era Lesson</span>', '<span class="tts-au-label">Ouvir a lição da era</span>', 1),
    ('aria-label="Seek in era lesson"', 'aria-label="Posição na lição da era"', 1),
    (' playback speed', ' (velocidade de reprodução)', 0),
    ("aria-label=\"Listen to the guide for ' + readerEsc(b.ref)", "aria-label=\"Ouvir o guia de ' + readerEsc(b.ref)", 1),
    ("'Reading guide audio'", "'Áudio do guia de leitura'", 1),
    ('data-au-act="mini" aria-label="Play"', 'data-au-act="mini" aria-label="Reproduzir"', 1),
    ('aria-label="Seek in reading guide"', 'aria-label="Posição no guia de leitura"', 1),
    ('aria-label="Close audio player"', 'aria-label="Fechar o reprodutor de áudio"', 1),
    ("(playing ? 'Pause' : 'Play') + (root.classList.contains('tts-au-bar') ? ' era lesson' : '')",
     "(playing ? 'Pausar' : 'Reproduzir') + (root.classList.contains('tts-au-bar') ? ' a lição da era' : '')", 1),
    ("'Listen to the Start Here welcome'", "'Ouvir as boas-vindas de Comece aqui'", 1),
    ("'Listen to the word study '", "'Ouvir o estudo da palavra '", 1),
    ("'Listen to the Red Thread '", "'Ouvir o Fio Vermelho '", 1),
    ("'Listen to how different traditions read '", "'Ouvir como as diferentes tradições leem '", 1),
    ("'Listen to the Reference overview'", "'Ouvir o resumo de Referências e ferramentas'", 1),
    ('<span>Listen to John</span>', '<span>Ouvir</span>', 1),
    ('aria-label="Listen to John reading About the creator"', 'aria-label="Ouvir Sobre o criador (narração em português)"', 1),
    ("lab.textContent = 'Read by John'", "lab.textContent = 'Narração em português'", 1),
    ("(k === 'brian' ? 'Brian' : 'Emma')", "(k === 'brian' ? 'Antônio' : 'Francisca')", 1),
    ("const john = typeof AU !== 'undefined' && AU.mode === 'sec' && AU.eraKey === 'creator' && !!AU.seg;", "const john = false;  // Portuguese: the creator clip is narrated by Antônio / Francisca", 1),
    ("title: 'About the creator (read by John)'", "title: 'Sobre o criador'", 1),
    ("(AU.mode === 'sec' && AU.eraKey === 'creator') ? sp :", "false ? sp :", 1),  # the Portuguese creator clip is narrated: normal narrator speed
    # the English BSB chapter audio is never set up on the Portuguese reader (no English audio on /pt/)
    ("function audioReaderShow(p, chs, book) {\n", "function audioReaderShow(p, chs, book) {\n      return;  // Portuguese page: the Bible chapter audio is English (BSB), so it is not offered here (tools/portuguese_p3.py)\n", 1),
]
def _rep(s, old, new, count):
    n = s.count(old)
    assert (n == count) if count else n >= 1, ('portuguese_p3', n, count, old[:100])
    return s.replace(old, new)
def manifest_path(live):
    return os.path.join(REPO, 'pt' if live else os.path.join('preview', 'pt'), 'audio', 'manifest.json')
def apply(s, live=False):
    mp = manifest_path(live)
    assert os.path.exists(mp), ('portuguese_p3: Portuguese audio manifest missing (run tools/audio_build_pt.py)', mp)
    s = _rep(s, CSS_P1, CSS_P3, 1)
    for old, new, n in REPL: s = _rep(s, old, new, n)
    i = s.index("const AU_VER = '") + len("const AU_VER = '"); j = s.index("'", i)
    s = s[:i] + hashlib.sha256(open(mp, 'rb').read()).hexdigest()[:8] + s[j:]
    return s
