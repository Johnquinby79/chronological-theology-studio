# French narration (staging, Week 2 language rollout 2026-12-28): French narration for the Listen buttons on /preview/fr/.
# Gated by FRENCH_LIVE in tools/build_preview.py; apply() runs on the finished French page (tools/french.py build_fr). Modeled on tools/portuguese_p3.py.
#   - Dual voices: Henri (fr-FR-HenriNeural, the "brian" slot) and Denise (fr-FR-DeniseNeural, the "emma" slot).
#   - English BSB chapter audio in the reader stays hidden and is never loaded on /fr/.
import hashlib, os
TOOLS = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.dirname(TOOLS)
CSS_P1 = '[class^="tts-au"], [class*=" tts-au"], .rs-listen-btn, .rs-au, .rdr-audio, audio { display: none !important; }'
CSS_P3 = ('.rs-listen-btn, .rs-au, .rdr-audio, #ttsAuMini .cn-readby { display: none !important; }'
          '  /* French page: French narration on the Listen buttons; English BSB chapter audio stays hidden */')
REPL = [
    ("fetch(auUrl('../audio/manifest.json')", "fetch(auUrl('audio/manifest.json')", 1),
    ('<span>Listen</span>', '<span>Écouter</span>', 0),
    ('aria-label="Narrator voice"', 'aria-label="Voix du narrateur"', 1),
    ("aria-label=\"Listen to the ' + readerEsc(era.badge) + ' lesson\"", "aria-label=\"Écouter la leçon : ' + readerEsc(era.badge) + '\"", 1),
    ('aria-label="Play era lesson"', 'aria-label="Lire la leçon de la période"', 1),
    ('<span class="tts-au-label">Listen to Era Lesson</span>', '<span class="tts-au-label">Écouter la leçon de la période</span>', 1),
    ('aria-label="Seek in era lesson"', 'aria-label="Position dans la leçon de la période"', 1),
    (' playback speed', ' (vitesse de lecture)', 0),
    ("aria-label=\"Listen to the guide for ' + readerEsc(b.ref)", "aria-label=\"Écouter le guide pour ' + readerEsc(b.ref)", 1),
    ("'Reading guide audio'", "'Audio du guide de lecture'", 1),
    ('data-au-act="mini" aria-label="Play"', 'data-au-act="mini" aria-label="Lire"', 1),
    ('aria-label="Seek in reading guide"', 'aria-label="Position dans le guide de lecture"', 1),
    ('aria-label="Close audio player"', 'aria-label="Fermer le lecteur audio"', 1),
    ("(playing ? 'Pause' : 'Play') + (root.classList.contains('tts-au-bar') ? ' era lesson' : '')",
     "(playing ? 'Pause' : 'Lire') + (root.classList.contains('tts-au-bar') ? ' la leçon de la période' : '')", 1),
    ("'Listen to the Start Here welcome'", "'Écouter l’accueil de Commencer ici'", 1),
    ("'Listen to the word study '", "'Écouter l’étude du mot '", 1),
    ("'Listen to the Red Thread '", "'Écouter le fil rouge '", 1),
    ("'Listen to how different traditions read '", "'Écouter comment différentes traditions lisent '", 1),
    ("'Listen to the Reference overview'", "'Écouter la présentation de Références et outils'", 1),
    ('<span>Listen to John</span>', '<span>Écouter</span>', 1),
    ('aria-label="Listen to John reading About the creator"', 'aria-label="Écouter À propos du créateur (narration en français)"', 1),
    ("lab.textContent = 'Read by John'", "lab.textContent = 'Narration en français'", 1),
    ("(k === 'brian' ? 'Brian' : 'Emma')", "(k === 'brian' ? 'Henri' : 'Denise')", 1),
    ("const john = typeof AU !== 'undefined' && AU.mode === 'sec' && AU.eraKey === 'creator' && !!AU.seg;", "const john = false;  // French: the creator clip is narrated by Henri / Denise", 1),
    ("title: 'About the creator (read by John)'", "title: 'À propos du créateur'", 1),
    ("(AU.mode === 'sec' && AU.eraKey === 'creator') ? sp :", "false ? sp :", 1),
    ("function audioReaderShow(p, chs, book) {\n", "function audioReaderShow(p, chs, book) {\n      return;  // French page: English BSB chapter audio is not offered here (tools/french_p3.py)\n", 1),
]
def _rep(s, old, new, count):
    n = s.count(old)
    assert (n == count) if count else n >= 1, ('french_p3', n, count, old[:100])
    return s.replace(old, new)
def manifest_path(live):
    return os.path.join(REPO, 'fr' if live else os.path.join('preview', 'fr'), 'audio', 'manifest.json')
def apply(s, live=False):
    mp = manifest_path(live)
    assert os.path.exists(mp), ('french_p3: French audio manifest missing (run tools/audio_build_fr.py)', mp)
    s = _rep(s, CSS_P1, CSS_P3, 1)
    for old, new, n in REPL: s = _rep(s, old, new, n)
    i = s.index("const AU_VER = '") + len("const AU_VER = '"); j = s.index("'", i)
    s = s[:i] + hashlib.sha256(open(mp, 'rb').read()).hexdigest()[:8] + s[j:]
    return s
