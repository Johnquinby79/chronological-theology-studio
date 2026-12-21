# Portuguese Phase 4 (staging): Bíblia Portuguesa Mundial (BPM) Bible chapter audio in the Brazilian Portuguese Scripture reader.
# John approved adding Portuguese scripture audio on 2026-12-21 if licensing permits for free ([t636u]: "Yes, add scripture audio if licensing
# permits for free in Portuguese"). Gated by PORTUGUESE_P4_LIVE in tools/build_preview.py (False: staging /preview/pt/ only; no live /pt/ exists).
# apply() runs on the finished Portuguese page, just before preview/pt/index.html is written. Modeled on tools/spanish_p4.py.
#   - Primary: PublicDomainAudioBibles.com, BPM audio in Brazilian Portuguese, public domain
#     ("As gravações em áudio também estão em domínio público e podem ser usadas e distribuídas sem restrições"),
#     https://publicdomainaudiobibles.com/content/mp3/PORBSL/<file>.mp3
#   - Backup: the identical copy on Internet Archive, item biblia-portugues-do-brazilonline-mp3 (creator publicdomainaudiobibles.com), inside
#     three ZIP files. Each book's exact file names and ZIP come from tools/i18n/pt/p4/bpm_audio_map.json, built by build_map.py from the real
#     chapters.json and the real ZIP listings (accents kept, the odd "porbrbsl_079_EFÉ _01.mp3" with a space, Psalms numbered with 3 digits).
#   - If the primary file fails (error event, or no data within 15 s), that chapter switches once to its Internet Archive file and keeps playing
#     (same position). If that fails too, a short Portuguese message is shown; no retry loop. A new chapter or a new tap on play starts again at
#     PublicDomainAudioBibles.com.
#   - The Phase 3 early "return;" in audioReaderShow() and the CSS that hid .rs-listen-btn, .rs-au and .rdr-audio are undone; the reader player is
#     the existing one (play, seek, speed, next-chapter auto-advance, chapter-pill switching), with Portuguese labels, no narrator menu (one voice).
#   - Coverage: the 66 canonical books (BLIVRE text in the reader; the audio reads the BPM, so the credit says the wording can differ) and the
#     14 deuterocanonical books (BPM text in the reader, same translation as the audio). Extra-canonical books (1-2 Enoch, loaded from the English
#     bundle): no Listen pill, no player; a Portuguese note is shown in the player's place.
#   - bsbLoad() is the only place that set the reader's chapter source, so every chapter load (play, pills, auto-advance) uses the Portuguese sources (no request to openbible.com).
#   - The Portuguese Credits / Privacy lines that said chapter audio is English only now name the BPM audio and its hosts.
import json, os
TOOLS = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.dirname(TOOLS)
MAP = os.path.join(TOOLS, 'i18n', 'pt', 'p4', 'bpm_audio_map.json')
CSS_P3 = ('.rs-listen-btn, .rs-au, .rdr-audio, #ttsAuMini .cn-readby { display: none !important; }'
          '  /* Portuguese page: Portuguese narration on the Listen buttons; English BSB chapter audio stays hidden */')
CSS_P4 = ('/* Portuguese page (Phase 4, staging): BPM chapter audio in the reader (tools/portuguese_p4.py). The "Narração em português" creator label stays hidden.\n'
          '   Books without Portuguese chapter audio (extra-canonical 1-2 Enoch): no Listen pill, the Portuguese note shows in the player\'s place. */\n'
          '#ttsAuMini .cn-readby { display: none !important; }\n'
          '.rdr-panel.pt4-noau .rs-listen-btn, .rdr-panel.pt4-noau .rs-au-hide { display: none !important; }\n'
          '.rdr-panel.rs-on.pt4-noau .rs-au { display: block !important; }\n'
          '.rdr-au-credit a { color: inherit; text-decoration: underline; text-underline-offset: 2px; }\n'
          '.rdr-au-err { margin-top: 0.3rem; font-size: 0.72rem; color: #b45309; }\n'
          '.rdr-au-err[hidden] { display: none; }\n'
          'html.dark .rdr-au-err { color: #fbbf24 !important; }\n')
EARLY_RETURN = "function audioReaderShow(p, chs, book) {\n      return;  // Portuguese page: the Bible chapter audio is English (BSB), so it is not offered here (tools/portuguese_p3.py)\n"
NOTE = 'O áudio dos capítulos em português cobre os 66 livros canônicos e os livros deuterocanônicos. Ainda não está disponível para este livro.'
ERR = 'Não foi possível carregar o áudio deste capítulo. Tente novamente mais tarde.'
PDAB_A = '<a href="https://publicdomainaudiobibles.com/PORBSL.html" target="_blank" rel="noopener">PublicDomainAudioBibles.com</a>'
IA_A = '<a href="https://archive.org/details/biblia-portugues-do-brazilonline-mp3" target="_blank" rel="noopener">Internet Archive</a>'
CREDIT = 'Áudio: Bíblia Portuguesa Mundial (BPM), português do Brasil · ' + PDAB_A + ' / ' + IA_A + ' · Domínio público'
CREDIT_CANON = ' Nos 66 livros, o leitor mostra a Bíblia Livre, então algumas palavras podem soar diferentes.'

def _map_js():
    m = json.load(open(MAP, encoding='utf-8'))['books']
    assert len(m) == 80 and sum(len(b['files']) for b in m.values()) == 1386
    assert sum(1 for b in m.values() if b['tr'] == 'BLIVRE') == 66 and sum(1 for b in m.values() if b['tr'] == 'BPM') == 14
    return json.dumps({s: [b['zip'], b['files'], b['tr']] for s, b in m.items()}, ensure_ascii=False, separators=(',', ':'))

def _helpers():
    return r"""    // ---- Portuguese Phase 4 (staging): BPM chapter audio (tools/portuguese_p4.py). slug -> [Internet Archive ZIP, file names by chapter, reader translation]
    const PT4_MAP = __MAP__;
    const PT4_PD = 'https://publicdomainaudiobibles.com/content/mp3/PORBSL/';
    const PT4_IA = 'https://archive.org/download/biblia-portugues-do-brazilonline-mp3/A%20B%C3%ADblia%20Sagrada%20em%20portugu%C3%AAs%20do%20Brasil/';
    const PT4 = { fb: false, failed: false, want: false, pos: 0, timer: null, gen: 0, blob: null };
    function pt4PdUrl(slug, ch) { const b = PT4_MAP[slug]; return b && b[1][ch - 1] ? PT4_PD + encodeURIComponent(b[1][ch - 1]) : null; }
    function pt4IaUrl(slug, ch) { const b = PT4_MAP[slug]; return b && b[1][ch - 1] ? PT4_IA + encodeURIComponent(b[0]) + '/' + encodeURIComponent(b[1][ch - 1]) : null; }
    function pt4ClearTimer() { if (PT4.timer) { clearTimeout(PT4.timer); PT4.timer = null; } }
    function pt4ArmTimer(a) {  // a stalled primary (no error, no data) also falls back after 15 s
      pt4ClearTimer(); if (PT4.fb) return;
      PT4.timer = setTimeout(() => { PT4.timer = null; if (!PT4.fb && BSB.el === a && a.readyState < 2 && (PT4.want || !a.paused)) pt4Fallback(a); }, 15000);
    }
    function pt4Set(a, url, play, pos) {
      const gen = ++PT4.gen;
      if (url && url.indexOf(PT4_IA) === 0) {  // Internet Archive serves ZIP members without byte ranges (no seeking, unknown length): load the whole file, then play it from memory
        a.removeAttribute('src');
        fetch(url).then((r) => { if (!r.ok) throw new Error('HTTP ' + r.status); return r.blob(); }).then((b) => {
          if (gen !== PT4.gen) return; if (PT4.blob) URL.revokeObjectURL(PT4.blob); PT4.blob = URL.createObjectURL(b); pt4Play(a, PT4.blob, play, pos, gen);
        }).catch(() => { if (gen === PT4.gen) pt4Fail(a); });
        return;
      }
      pt4Play(a, url, play, pos, gen);
    }
    function pt4Play(a, url, play, pos, gen) {
      a.src = url; a.playbackRate = auPrefs().speed;
      if (pos > 0) a.addEventListener('loadedmetadata', function once() { a.removeEventListener('loadedmetadata', once); if (gen === PT4.gen && isFinite(a.duration)) { try { a.currentTime = Math.min(pos, Math.max(0, a.duration - 0.5)); } catch (e) {} } });
      if (play) { a.preload = 'auto'; pt4ArmTimer(a); a.play().then(() => { a.playbackRate = auPrefs().speed; }).catch(() => {}); } else { a.preload = 'none'; }
    }
    function pt4Fallback(a) {
      pt4ClearTimer(); if (PT4.fb || !BSB.slug) return;
      const u = pt4IaUrl(BSB.slug, BSB.ch); if (!u) { pt4Fail(a); return; }
      const play = PT4.want || !a.paused, pos = Math.max(isFinite(a.currentTime) ? a.currentTime : 0, PT4.pos || 0);  // a media error can reset currentTime to 0
      PT4.fb = true; a.pause(); pt4Set(a, u, play, pos); bsbRefresh();
    }
    function pt4Fail(a) {
      pt4ClearTimer(); PT4.failed = true; PT4.want = false; try { a.pause(); } catch (e) {}
      const box = reader.el && reader.el.querySelector('.rdr-audio'); if (box) { let m = box.querySelector('.rdr-au-err'); if (!m) { m = document.createElement('p'); m.className = 'rdr-au-err'; m.setAttribute('role', 'status'); box.appendChild(m); } m.textContent = '__ERR__'; m.hidden = false; }
      bsbRefresh();
    }
    function pt4ClearErr() { const m = reader.el && reader.el.querySelector('.rdr-audio .rdr-au-err'); if (m) m.hidden = true; }
    function pt4Panel(noau) { const p = reader.el && reader.el.querySelector('.rdr-panel'); if (p) p.classList.toggle('pt4-noau', !!noau); }
""".replace('__MAP__', _map_js()).replace('__ERR__', ERR)

BSB_EL_OLD = """      a.addEventListener('timeupdate', bsbRefresh); a.addEventListener('play', bsbRefresh); a.addEventListener('pause', bsbRefresh); a.addEventListener('loadedmetadata', bsbRefresh);
"""
BSB_EL_NEW = BSB_EL_OLD + """      a.addEventListener('error', () => { if (!BSB.slug || PT4.failed || !a.getAttribute('src')) return; if (!PT4.fb) pt4Fallback(a); else pt4Fail(a); });
      a.addEventListener('playing', () => { PT4.want = false; pt4ClearTimer(); });
      a.addEventListener('loadeddata', pt4ClearTimer);
      a.addEventListener('timeupdate', () => { if (!PT4.fb && a.currentTime > 0) PT4.pos = a.currentTime; });  // last position heard from PublicDomainAudioBibles.com, restored if it fails mid-chapter
      a.addEventListener('pause', () => { if (!a.ended) PT4.want = false; });
"""
LOAD_OLD = """      const a = bsbEl(); BSB.ch = ch; a.pause();
      a.src = bsbUrl(BSB.slug, ch, auPrefs().narrator); a.playbackRate = auPrefs().speed;
      if (play) { a.preload = 'auto'; a.play().then(() => { a.playbackRate = auPrefs().speed; }).catch(() => {}); } else { a.preload = 'none'; }
      bsbRefresh();"""
LOAD_NEW = """      const a = bsbEl(); BSB.ch = ch; a.pause();
      pt4ClearTimer(); PT4.fb = false; PT4.failed = false; PT4.want = !!play; PT4.pos = 0; pt4ClearErr();
      if (PT4.blob) { URL.revokeObjectURL(PT4.blob); PT4.blob = null; }
      pt4Set(a, pt4PdUrl(BSB.slug, ch), play, 0);  // Portuguese Phase 4: PublicDomainAudioBibles.com first
      bsbRefresh();"""
SHOW_OLD_START = """      if (!BSB_BOOKS[p.slug] || book.tr !== 'BSB' || !chs.length) {
        BSB.slug = null; BSB.chs = []; BSB.ch = null;
        box.innerHTML = '<p class="rdr-au-note">Human BSB audio covers the 66 canonical books.</p>'; box.hidden = false; return;
      }"""
SHOW_NEW_START = """      if (!PT4_MAP[p.slug] || (book.tr !== 'BLIVRE' && book.tr !== 'BPM') || !chs.length) {
        BSB.slug = null; BSB.chs = []; BSB.ch = null; pt4Panel(true);
        box.innerHTML = '<p class="rdr-au-note pt4-note">""" + NOTE + """</p>'; box.hidden = false; return;
      }
      pt4Panel(false);"""
CREDIT_OLD = "'<p class=\"rdr-au-credit\">Human audio: Berean Standard Bible, Public Domain · Occasional phrasing may vary slightly from the updated text.</p>'"
CREDIT_NEW = "'<p class=\"rdr-au-credit\">" + CREDIT + "' + (PT4_MAP[p.slug] && PT4_MAP[p.slug][2] === 'BLIVRE' ? '" + CREDIT_CANON + "' : '') + '</p>'"

CREDITS_OLD_START = '<li><strong>Áudio dos capítulos da Bíblia</strong> (somente na versão em inglês): '
PRIVACY_OLD = 'e o áudio dos capítulos do openbible.com, então esses serviços'
PRIVACY_NEW = 'e, no leitor desta página em português, o áudio dos capítulos da publicdomainaudiobibles.com (cópia de reserva no Internet Archive), então esses serviços'

REPL = [
    (EARLY_RETURN, "function audioReaderShow(p, chs, book) {\n", 1),
    ("    function bsbEl() {\n", None, 1),  # helpers inserted before bsbEl
    (BSB_EL_OLD, BSB_EL_NEW, 1),
    (LOAD_OLD, LOAD_NEW, 1),
    (SHOW_OLD_START, SHOW_NEW_START, 1),
    ("aria-label=\"Play chapter audio\"", "aria-label=\"Reproduzir o áudio do capítulo\"", 1),
    ("aria-label=\"Seek in chapter audio\"", "aria-label=\"Posição no áudio do capítulo\"", 1),
    ("(BSB_NARRATORS.length > 1 ? '<select class=\"rdr-au-nar\"", "(false ? '<select class=\"rdr-au-nar\"", 1),  # one Portuguese voice: no narrator menu
    (CREDIT_OLD, CREDIT_NEW, 1),
    ("function audioReaderClose() { if (BSB.el) {", "function audioReaderClose() { pt4ClearTimer(); PT4.want = false; if (BSB.el) {", 1),
    ("(BSB.slug === 'psalms' ? 'Psalm ' : BSB.name + ' ') + BSB.ch;", "(BSB.slug === 'psalms' ? 'Salmo ' : BSB.name + ' ') + BSB.ch;", 1),
    ("btn.setAttribute('aria-label', (playing ? 'Pause' : 'Play') + ' chapter audio');", "btn.setAttribute('aria-label', (playing ? 'Pausar' : 'Reproduzir') + ' o áudio do capítulo');", 1),
    ("s.setAttribute('aria-valuetext', auFmt(a.currentTime) + ' of ' + (d ? auFmt(d) : 'unknown length')); s.style.setProperty('--p', (d ? a.currentTime / d * 100 : 0) + '%');\n      { const sp2 = box.querySelector('.tts-au-speed');",
     "s.setAttribute('aria-valuetext', auFmt(a.currentTime) + ' de ' + (d ? auFmt(d) : 'duração desconhecida')); s.style.setProperty('--p', (d ? a.currentTime / d * 100 : 0) + '%');\n      { const sp2 = box.querySelector('.tts-au-speed');", 1),
    ("if (t.closest('[data-bsb-act=\"play\"]')) { const a = bsbEl();", "if (t.closest('[data-bsb-act=\"play\"]')) { if (PT4.failed) { bsbLoad(BSB.ch, true); return; } PT4.want = !!(BSB.el && BSB.el.paused); const a = bsbEl();", 1),
    ("b.setAttribute('aria-label', on ? 'Listen: chapter audio is playing' : 'Listen: chapter audio');", "b.setAttribute('aria-label', on ? 'Ouvir: o áudio do capítulo está tocando' : 'Ouvir o áudio do capítulo');", 1),
    ("aria-expanded=\"false\" aria-label=\"Listen: chapter audio\">", "aria-expanded=\"false\" aria-label=\"Ouvir o áudio do capítulo\">", 1),
    ("<button type=\"button\" class=\"rs-au-hide\">Hide player ▴</button>", "<button type=\"button\" class=\"rs-au-hide\">Ocultar o reprodutor ▴</button>", 1),
    (PRIVACY_OLD, PRIVACY_NEW, 1),
]
def _rep(s, old, new, count):
    n = s.count(old)
    assert (n == count) if count else n >= 1, ('portuguese_p4', n, count, old[:110])
    return s.replace(old, new)
def _credits(s):
    i = s.find(CREDITS_OLD_START); assert i >= 0 and s.count(CREDITS_OLD_START) == 1, 'portuguese_p4 credits line'
    j = s.find('</li>', i)
    new = ('<li><strong>Áudio dos capítulos da Bíblia</strong>: no leitor desta página em português, os 66 livros canônicos e os 14 livros deuterocanônicos na '
           'Bíblia Portuguesa Mundial (BPM), em português do Brasil, transmitidos da ' + PDAB_A + ' (cópia de reserva no ' + IA_A + '). Domínio público. '
           'Nos 66 livros, o texto do leitor é a Bíblia Livre, então a narração pode ter algumas palavras diferentes. Os livros extracanônicos (1–2 Enoque) não têm áudio de capítulos em português.</li>')
    return s[:i] + new + s[j + 5:]
def apply(s, live=False):
    s = _rep(s, CSS_P3, CSS_P4, 1)
    for old, new, n in REPL:
        if new is None:
            assert s.count(old) == 1, ('portuguese_p4', old)
            s = s.replace(old, _helpers() + old); continue
        s = _rep(s, old, new, n)
    s = _credits(s)
    return s
