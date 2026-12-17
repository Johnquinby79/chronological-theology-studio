#!/usr/bin/env python3
# Spanish narration builder (Spanish Phase 3, staging; SPANISH_P3_LIVE in tools/build_preview.py). John approved Phase 3 on 2026-12-16 ([pt457u] "Let's do it").
# The same tracks as the English narration (tools/audio_build.py + tools/audio_build_extra.py), spoken in Spanish from the Spanish page
# (preview/es/index.html: ERAS, WORDS_BY_ERA, THREADS, SEMINAR_MODULES, the Start Here welcome, the References & Tools intro and the
# About the creator card), so what is heard matches what readers see on /es/. Two narrators John picked ([pt459u], [pt460u]: the clean first
# version, no EQ and no pitch shift): Jorge (edge-tts es-MX-JorgeNeural) in the "brian" slot and Paloma (es-US-PalomaNeural) in the "emma" slot,
# both at rate -13% (0.95 x 0.92: 8% slower than the first samples, so the player starts at the 1x pace; John t461u), mastered only with loudnorm (I=-16, TP=-1.5, LRA=12), mono, 24 kHz, 64 kbps CBR MP3, 0.35 s gaps.
#   era-<n>-<voice>.mp3  era lesson + every reading-block guide of each era (manifest "brian" = jorge, "emma" = paloma)
#   welcome-, reference-, words[-<n>]-, threads-, lenses-, creator-<voice>.mp3   (manifest "sections")
# Output: preview/es/audio/ (loaded by the Spanish page as audio/manifest.json, relative to /preview/es/ or, after a live release, /es/).
# The displayed text is never changed; only the spoken copy is normalised (Hebrew / Greek script and Strong's numbers are shown, not spoken;
# "a.e.c." -> "antes de la era común", "1:26-27" -> "1, versículos 26 al 27", "1 Samuel" -> "Primera de Samuel", ...).
#   python3 tools/audio_build_es.py [--texts] [--work=<dir>] [--edge-tts=<path>]
import json, os, re, subprocess, sys, time, html
from concurrent.futures import ThreadPoolExecutor
TOOLS = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.dirname(TOOLS); sys.path.insert(0, TOOLS)
PAGE = os.path.join(REPO, 'preview', 'es', 'index.html')
OUTDIR = os.path.join(REPO, 'preview', 'es', 'audio')
WORK = '/workspace/site-icon/audio-es/work'
EDGE = '/workspace/site-icon/audio-samples/.venv/bin/edge-tts'
for a in sys.argv[1:]:
    if a.startswith('--work='): WORK = a[7:]
    if a.startswith('--edge-tts='): EDGE = a[11:]
GAP = 0.35; SR = 24000; MAX_BYTES = 15_000_000
AF = 'loudnorm=I=-16:TP=-1.5:LRA=12'
VOICES = {'brian': {'key': 'jorge', 'name': 'Jorge', 'voice': 'es-MX-JorgeNeural', 'rate': '-13%', 'pitch': '+0Hz', 'af': AF},
          'emma':  {'key': 'paloma', 'name': 'Paloma', 'voice': 'es-US-PalomaNeural', 'rate': '-13%', 'pitch': '+0Hz', 'af': AF}}
EXTRACT = r"""const fs=require('fs');const s=fs.readFileSync(process.argv[1],'utf8');
function grab(name){const i=s.indexOf(name);if(i<0)throw new Error(name);let j=i+name.length-1,d=0,k=j,q=null;
for(;k<s.length;k++){const c=s[k];if(q){if(c==='\\'){k++;continue}if(c===q)q=null;continue}if(c==='"'||c==="'"||c==='\x60'){q=c;continue}
if(c==='['||c==='{')d++;if(c===']'||c==='}'){d--;if(d===0){k++;break}}}
return eval('('+s.slice(j,k)+')');}
const E=grab('const ERAS = [');const S=grab('const SEMINAR_MODULES = {');
process.stdout.write(JSON.stringify({eras:E.map(e=>({id:e.id,badge:e.badge,title:e.title,dates:e.dates,overview:e.overview,empires:e.empires||'',historicalContext:e.historicalContext,theologicalAnchors:e.theologicalAnchors||[],isBridge:!!e.isBridge,blocks:e.blocks.map(b=>({id:b.id,ref:b.ref,note:b.note||'',canon:b.canon||'protestant'}))})),
words:grab('const WORDS_BY_ERA = {'),threads:grab('const THREADS = ['),ctb:grab('const CANON_THREAD_BOOK = {'),tags:grab('const GD_TAGS = {'),
sem:Object.values(S).map(m=>({id:m.id,pill:m.pill,title:m.title,traditions:m.traditions}))}));"""
def load(page=PAGE):
    return json.loads(subprocess.run(['node', '-e', EXTRACT, page], capture_output=True, text=True, check=True).stdout)
def page_text(s, pattern):
    m = re.search(pattern, s, re.S); assert m, pattern
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', m.group(1)))).strip()
def runtime_dict():
    d = {}
    for n in ('dict.json', 'dict_p2.json'):
        p = os.path.join(TOOLS, 'i18n', 'es', n)
        if os.path.exists(p): d.update(json.load(open(p, encoding='utf-8')))
    return d
# ---- spoken Spanish
HEB = r'[\u0590-\u05FF\u0370-\u03FF\u1F00-\u1FFF]+'
CODE = r'\b[HG]\d{1,5}\b'
NUMBOOKS = r'(Samuel|Reyes|Crónicas|Corintios|Tesalonicenses|Timoteo|Pedro|Juan|Macabeos|Enoc|Esdras)'
ORD = {'1': 'Primera', '2': 'Segunda', '3': 'Tercera', '4': 'Cuarta'}
ABBR = [(r'\ba\.\s?e\.\s?c\.', 'antes de la era común'), (r'\be\.\s?c\.', 'de la era común'), (r'\ba\.\s?C\.', 'antes de Cristo'), (r'\bd\.\s?C\.', 'después de Cristo'),
        (r'\bc\.\s?(?=\d)', 'hacia '), (r'\bcaps?\.\s', 'capítulos '), (r'\bvv\.\s', 'versículos '), (r'\bv\.\s(?=\d)', 'versículo '), (r'\bp\.\s?ej\.', 'por ejemplo'),
        (r'\betc\.', 'etcétera'), (r'\bvs\.\s', 'frente a '), (r'\baprox\.\s', 'aproximadamente '), (r'\bi\.\s?e\.', 'es decir'), (r'\be\.\s?g\.', 'por ejemplo')]
BOOK_ABBR = [('Gn', 'Génesis'), ('Éx', 'Éxodo'), ('Lv', 'Levítico'), ('Nm', 'Números'), ('Dt', 'Deuteronomio'), ('Sal', 'Salmo'), ('Is', 'Isaías'), ('Jer', 'Jeremías'),
             ('Ez', 'Ezequiel'), ('Dn', 'Daniel'), ('Mt', 'Mateo'), ('Mc', 'Marcos'), ('Lc', 'Lucas'), ('Jn', 'Juan'), ('Hch', 'Hechos'), ('Ro', 'Romanos'), ('Ap', 'Apocalipsis'),
             ('([12]) S', r'\1 Samuel'), ('([12]) R', r'\1 Reyes'), ('([12]) Cr', r'\1 Crónicas')]
def say(t):
    t = html.unescape(t).replace('&', ' y ')
    t = re.sub(r'<[^>]+>', '', t)
    t = re.sub(HEB, '', t); t = re.sub(r'\(\s*\)', '', t)
    t = t.replace('“', '"').replace('”', '"').replace('‘', "'").replace('’', "'").replace('«', '"').replace('»', '"').replace('*', '')
    t = t.replace('—', ', ').replace('…', '...')
    for a, b in ABBR: t = re.sub(a, b, t)
    t = re.sub(r'(era común|antes de Cristo|después de Cristo|etcétera)(?=\s+[A-ZÁÉÍÓÚÑ¿¡"]|\s*$)', r'\1.', t)  # the abbreviation's period also ended the sentence
    for a, b in BOOK_ABBR: t = re.sub(r'\b' + a + r'\.?(?= \d)', b, t)
    # numbered books: "1–2 Macabeos" -> "Primera y Segunda de Macabeos", "1 Samuel" -> "Primera de Samuel"
    t = re.sub(r'\b([1-4])\s*(?:–|-|y)\s*([1-4])\s+' + NUMBOOKS + r'\b', lambda m: ORD[m.group(1)] + ' y ' + ORD[m.group(2)] + ' de ' + m.group(3), t)
    t = re.sub(r'\b([1-4])\s+' + NUMBOOKS + r'\b', lambda m: ORD[m.group(1)] + ' de ' + m.group(2), t)
    # chapter:verse
    t = re.sub(r'(\d+):(\d+)\s*[–-]\s*(\d+):(\d+)', r'\1, versículo \2, al \3, versículo \4', t)
    t = re.sub(r'(\d+):(\d+)\s*[–-]\s*(\d+)', r'\1, versículos \2 al \3', t)
    t = re.sub(r'(\d+):(\d+)', r'\1, versículo \2', t)
    t = re.sub(r'\s*·\s*', ', ', t)
    t = re.sub(r'\s*(?:→|->)\s*', ', luego ', t)
    t = re.sub(r'\s+/\s+', ' o ', t)
    t = re.sub(r'~\s*(?=\d)', 'alrededor del ', t); t = re.sub(r'~\s*', 'alrededor de ', t)
    t = re.sub(r'(\d)\s*[–-]\s*(?=\d)', r'\1 al ', t)
    t = re.sub(r'\b([IVX]+)\s*–\s*([IVX]+)\b', r'\1 al \2', t)
    t = re.sub(r'(\w)–(\w)', r'\1 a \2', t)
    t = re.sub(r'([A-Za-zÁÉÍÓÚáéíóúñÑ])/([A-Za-zÁÉÍÓÚáéíóúñÑ])', r'\1 o \2', t)
    t = re.sub(r'(\d)\s*/\s*(\d)', r'\1 o \2', t)
    t = re.sub(r'\s+([,;:.?!])', r'\1', t)
    t = re.sub(r',(\s*,)+', ',', t)
    t = re.sub(r'^([a-záéíóúñ])|([.!?]\s+)([a-záéíóúñ])', lambda m: m.group(1).upper() if m.group(1) else m.group(2) + m.group(3).upper(), t.strip())
    return re.sub(r'\s+', ' ', t).strip()
def end(t): t = t.strip(); return t if t[-1:] in '.!?"”»)' else t + '.'
# Strong's lexicon line (Spanish counterpart of tools/audio_build_extra.py lexicon_spoken): only the definitions inside quotation marks are spoken;
# Strong's numbers, transliterations and KJV rendering lists are left out; a root introduced by "deriva(n) de" is "Significado de la raíz".
EN_PAREN = re.compile(r'\((?:[^()]*\b(?:off|down|asunder|up|out|away|forth|over|through|upon)\b[^()]*)\)')
def lexicon_es(lex):
    if not lex: return ''
    items = []; last = 0; role = 'main'
    for m in re.finditer(r'“([^”]*)”', lex):
        pre = lex[last:m.start()]; last = m.end()
        cont = bool(items) and re.fullmatch(r'\s*(?:y|,|o)?\s*', pre) is not None
        if not cont:
            if re.search(r'KJV|RVR|traducciones en', pre): role = 'drop'
            elif re.search(r'deriva|derivad|\bde\s+[HG]\d', pre): role = 'root'
            else: role = 'main'
        if role == 'drop': continue
        q = m.group(1); q = re.sub(HEB, '', q); q = re.sub(CODE, '', q); q = EN_PAREN.sub('', q)
        q = re.sub(r'\(\s*\)', '', q); q = re.sub(r'\s+', ' ', q).strip(' ,;:.')
        if q and not (items and items[-1][0] == q): items.append((q, role))
    if not items: return ''
    mains = [t for t, r in items if r == 'main']; roots = [t for t, r in items if r == 'root']
    if not mains: mains, roots = roots, []
    out = 'Léxico: ' + '; '.join(mains) + '.'
    if roots: out += ' Significado de la raíz: ' + '; '.join(roots) + '.'
    return out
CANON_SPOKEN = {'extra-canonical': 'Extracanónico.', 'deuterocanonical': 'Deuterocanónico.', 'historical-context': 'Contexto histórico.', 'protestant': ''}
LANG = {'he': 'Hebreo', 'arc': 'Arameo', 'el': 'Griego'}
LINE_LABEL = {'says': 'El texto dice', 'tn': 'Nota de traducción', 'silent': 'El texto guarda silencio', 'implies': 'El texto implica', 'bg': 'Contexto histórico'}
def era_text(e):
    title = re.sub(r'^\d+\.\s*', '', e['title'])
    head = title if e['isBridge'] else e['badge'] + '. ' + title
    parts = [end(head), end(e['dates'])]
    if e.get('empires'): parts.append(end('Poderes gobernantes y contexto: ' + e['empires']))
    parts += [end(e['overview']), 'Contexto histórico y cultural.', end(e['historicalContext'])]
    if e.get('theologicalAnchors'): parts += ['Puntos de inflexión teológicos clave.'] + [end(a) for a in e['theologicalAnchors']]
    return say(' '.join(parts))
def block_text(b):
    parts = [end(b['ref'])]
    if CANON_SPOKEN.get(b['canon']): parts.append(CANON_SPOKEN[b['canon']])
    if b['note']: parts.append(end(b['note']))
    return say(' '.join(parts))
def segments(D, s_page, en=None):
    """Every narrated track: {'eras': [(n, era_id, title, [(key, text)])], 'sections': {sec: [(sid, title, [(text, bk)])]}}"""
    eras = []
    for n, e in enumerate(D['eras'], 1):
        eras.append((n, e['id'], e['title'], [('era', era_text(e))] + [(b['id'], block_text(b)) for b in e['blocks']]))
    blockref = {b['id']: b['ref'] for e in D['eras'] for b in e['blocks']}
    eralabel = {e['id']: e['badge'] for e in D['eras']}
    secs = {}
    wh = page_text(s_page, r'<h2 class="sw-welcome-h" id="startWelcomeH">(.*?)</h2>')
    wp = page_text(s_page, r'<div id="startIntro"[^>]*>(.*?)</div>')
    secs['welcome'] = [('start', wh, [(say(end(wh) + ' ' + wp), None)])]
    rh = page_text(s_page, r'<h2 class="font-serif-display mt-1 text-2xl font-semibold text-stone-900">(Referencias y herramientas)</h2>\s*<div class="tts-au-listen-row" id="ttsAuReference">')
    rp = page_text(s_page, r'id="ttsAuReference"></div>\s*<p[^>]*>(.*?)</p>')
    secs['reference'] = [('overview', 'Resumen de Referencias y herramientas', [(say(end(rh) + ' ' + rp), None)])]
    en_nlt = {(eid, w['id']): w['nlt'] for eid, pool in (en or {}).get('words', {}).items() for w in pool}
    W = []
    for eid, pool in D['words'].items():
        for w in pool:
            head = f"{w['term']}. {LANG.get(w['lang'], 'Hebreo')}, {eralabel.get(eid, eid)}."
            nlt = w.get('nlt') or ''
            if nlt and not (en_nlt.get((eid, w['id'])) == nlt and re.fullmatch(r"[A-Za-z ,'’-]+", nlt)): head += f' En español: {nlt}.'
            if w.get('block') and blockref.get(w['block']): head += ' Lectura: ' + end(blockref[w['block']])
            parts = [(say(head), None)]; prev = None
            lx = lexicon_es(w.get('lex'))
            if lx: parts.append((say(lx), None))
            for l in w['lines']:
                lab = LINE_LABEL.get(l['t'], 'El texto dice')
                pre = (lab + ': ') if l['t'] != prev else ''
                if l.get('tag'): pre = D['tags'].get(l['tag'], {}).get('text', '') + '. ' + pre
                parts.append((say(pre + end(l['text'])), l.get('bk'))); prev = l['t']
            W.append((f'{eid}/{w["id"]}', 'Palabra clave: ' + w['term'], parts))
    secs['words'] = W
    T = []
    for th in D['threads']:
        parts = [(say(f"Hilo rojo: {end(th['name'])} {end(th['tagline'])} Pregunta teológica guía: {end(th['coreQuestion'])}"), None)]
        for nd in th['nodes']:
            lab = ''
            if 'Enoc' in nd['ref']: lab = 'Extracanónico, no está en el canon protestante. '
            elif '400' in nd['era']: lab = 'Contexto intertestamentario. '
            parts.append((say(f"{end(nd['era'])} {lab}{end(nd['ref'])} {end(nd['detail'])}"), D['ctb'].get(nd['ref'])))
        sp = th['hyperlinkSpotlight']
        parts.append((say(f"Enfoque en los vínculos intertextuales: {end(sp['title'])} {end(sp['text'])}"), None))
        T.append((th['id'], 'Hilo rojo: ' + th['name'], parts))
    secs['threads'] = T
    L = []
    for m in D['sem']:
        title = re.sub(r'^\d+\.\s*', '', m['title'])
        parts = [(say(f"Cómo leen esta era las distintas tradiciones. {m['pill']}: {end(title)}"), None)]
        for t in m['traditions']:
            parts.append((say(f"{end(t['name'])} Énfasis principal: {end(t['focus'])} {end(t['view'])}"), None))
        L.append((m['id'], 'Tradiciones: ' + m['pill'], parts))
    secs['lenses'] = L
    # About the creator: the card is rendered in English in the page source and shown in Spanish by the runtime dictionary
    # (tools/i18n/es/dict.json), so the Spanish narration reads the dictionary's Spanish of each card paragraph (read by the Spanish narrator).
    dct = runtime_dict()
    card = re.search(r'<section id="creatorNote".*?<div class="cn-text">(.*?)</div>', s_page, re.S).group(1)
    paras = [re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', p))).strip() for p in re.findall(r'<p[^>]*>(.*?)</p>', card, re.S) if '<a ' not in p]  # the card text, not the link lines
    paras = [p for p in paras if p]
    es_paras = [dct.get(p) for p in paras]
    assert all(es_paras), ('creator card paragraph without a Spanish translation', [p for p, x in zip(paras, es_paras) if not x])
    ch = dct.get('About the creator', 'Acerca del creador')
    secs['creator'] = [('about', ch, [(say(end(ch) + ' ' + ' '.join(end(x) for x in es_paras)), None)])]
    return {'eras': eras, 'sections': secs}
# ---- audio
def run(cmd): subprocess.run(cmd, check=True, capture_output=True)
def dur(p): return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p], capture_output=True, text=True, check=True).stdout.strip())
def tts(VOICE, key, text):
    d = os.path.join(WORK, VOICE['key']); os.makedirs(d, exist_ok=True)
    txt = os.path.join(d, key + '.txt'); raw = os.path.join(d, key + '.raw.mp3'); wav = os.path.join(d, key + '.wav')
    if os.path.exists(wav) and os.path.exists(txt) and open(txt, encoding='utf-8').read() == text: return wav
    for attempt in range(8):
        try:
            run([EDGE, '--voice', VOICE['voice'], '--rate=' + VOICE['rate'], '--pitch=' + VOICE['pitch'], '--text', text, '--write-media', raw])
            if os.path.getsize(raw) < 2000: raise subprocess.CalledProcessError(1, 'edge-tts empty')
            break
        except subprocess.CalledProcessError:
            if attempt == 7: raise
            time.sleep(2 + attempt * 3)
    run(['ffmpeg', '-y', '-v', 'error', '-i', raw, '-af', VOICE['af'], '-ac', '1', '-ar', str(SR), '-c:a', 'pcm_s16le', wav])
    open(txt, 'w', encoding='utf-8').write(text)
    return wav
def encode(files, name):
    lst = os.path.join(WORK, name + '.txt'); open(lst, 'w').write(''.join(f"file '{f}'\n" for f in files))
    cat = os.path.join(WORK, name + '.wav')
    run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', cat])
    out = os.path.join(OUTDIR, name + '.mp3')
    run(['ffmpeg', '-y', '-v', 'error', '-i', cat, '-ac', '1', '-ar', str(SR), '-c:a', 'libmp3lame', '-b:a', '64k', '-write_xing', '1', '-id3v2_version', '0', '-map_metadata', '-1', out])
    return out
def main():
    D = load(); s_page = open(PAGE, encoding='utf-8').read()
    en = load(os.path.join(REPO, 'preview', 'index.html'))
    assert len(D['eras']) == 9 and sum(len(e['blocks']) for e in D['eras']) == 57 and len(D['threads']) == 5 and len(D['sem']) == 9 and len(D['words']) == 9
    X = segments(D, s_page, en)
    if '--texts' in sys.argv:
        for n, eid, title, segs in X['eras']:
            for k, t in segs: print('## era', eid, k, '|', t)
        for k, segs in X['sections'].items():
            for sid, title, parts in segs: print('##', k, sid, '|', title); [print('   ', ('[' + bk + '] ') if bk else '', p) for p, bk in parts]
        return
    os.makedirs(OUTDIR, exist_ok=True); os.makedirs(WORK, exist_ok=True)
    sil = os.path.join(WORK, 'gap.wav')
    run(['ffmpeg', '-y', '-v', 'error', '-f', 'lavfi', '-i', f'anullsrc=r={SR}:cl=mono', '-t', str(GAP), '-c:a', 'pcm_s16le', sil])
    gapd = dur(sil)
    jobs = [(f'{eid}__{k}', t) for n, eid, title, segs in X['eras'] for k, t in segs]
    jobs += [('x__' + sec + '__' + sid.replace('/', '_') + '__' + str(pi), text) for sec, segs in X['sections'].items() for sid, _, parts in segs for pi, (text, _) in enumerate(parts)]
    done = [0]
    def job(j):
        w = tts(*j); done[0] += 1
        if done[0] % 100 == 0: print('spoken', done[0], '/', len(jobs), flush=True)
        return w
    jobs = [(V,) + j for V in VOICES.values() for j in jobs]
    with ThreadPoolExecutor(16) as ex: list(ex.map(job, jobs))
    print('spoken', len(jobs), 'parts', flush=True)
    man = {'version': 1, 'lang': 'es', 'gap': GAP, 'bitrate': '64k',
           'voices': {slot: {'name': V['name'], 'voice': V['voice'], 'rate': V['rate'], 'pitch': V['pitch']} for slot, V in VOICES.items()},
           'note': 'Spanish narration: the "brian" slot is Jorge (es-MX-JorgeNeural), the "emma" slot is Paloma (es-US-PalomaNeural).', 'sections': {}}
    texts = {}
    for slot, VOICE in VOICES.items():
        build_voice(man, slot, VOICE, X, sil, gapd, texts)
    for slot in VOICES:
        assert sorted(man[slot], key=int) == [str(i) for i in range(1, 10)]
        ids = [b for x in man[slot].values() for b in x['blocks']]; assert len(ids) == 57 == len(set(ids))
        for x in man[slot].values():
            for sg in [x['era']] + list(x['blocks'].values()):
                assert sg['duration'] > 2.0 and sg['end'] > sg['start'] and sg['end'] <= x['duration'] + 0.05, (x['file'], sg)
    for sec, x in man['sections'].items():
        assert set(x['brian']['segments']) == set(x['emma']['segments']), sec
        for slot in VOICES:
            for sid, sg in x[slot]['segments'].items():
                assert sg['duration'] > 2.0 and sg['end'] <= x[slot]['files'][sg['file']]['duration'] + 0.05, (sec, sid, sg)
    json.dump(man, open(os.path.join(OUTDIR, 'manifest.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    json.dump(texts, open(os.path.join(WORK, 'spoken_texts_es.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('manifest ok', {k: len(v['brian']['segments']) for k, v in man['sections'].items()})
def build_voice(man, slot, VOICE, X, sil, gapd, texts):
    vk = VOICE['key']; man[slot] = {}
    for n, eid, title, segs in X['eras']:
        files = []; t = 0.0; entry = {'file': f'audio/era-{n}-{vk}.mp3', 'id': eid, 'title': title, 'blocks': {}}
        for i, (key, text) in enumerate(segs):
            texts[f'{eid}/{key}'] = text
            wav = tts(VOICE, f'{eid}__{key}', text); d = dur(wav)
            seg = {'start': round(t, 3), 'end': round(t + d, 3), 'duration': round(d, 3)}
            if key == 'era': entry['era'] = seg
            else: entry['blocks'][key] = seg
            files.append(wav); t += d
            if i < len(segs) - 1: files.append(sil); t += gapd
        out = encode(files, f'era-{n}-{vk}')
        entry['duration'] = round(dur(out), 3); entry['bytes'] = os.path.getsize(out)
        assert abs(entry['duration'] - t) < 0.2, (out, entry['duration'], t)
        man[slot][str(n)] = entry
        print(vk, 'era', n, eid, len(segs), 'segments', entry['duration'], 's', entry['bytes'], 'bytes', flush=True)
    for sec, segs in X['sections'].items():
        rendered = []
        for sid, title, parts in segs:
            ws = []
            for pi, (text, bk) in enumerate(parts):
                texts[f'{sec}/{sid}/{pi}'] = text
                wav = tts(VOICE, 'x__' + sec + '__' + sid.replace('/', '_') + '__' + str(pi), text); ws.append((wav, dur(wav), bk))
            rendered.append((sid, title, ws))
        est = lambda r: (sum(d for _, d, _ in r[2]) + gapd * len(r[2])) * 8000
        groups = [[]]; size = 0
        for r in rendered:
            if groups[-1] and size + est(r) > MAX_BYTES: groups.append([]); size = 0
            groups[-1].append(r); size += est(r)
        entry = {'files': {}, 'segments': {}}
        for gi, grp in enumerate(groups, 1):
            name = f'{sec}-{vk}' if len(groups) == 1 else f'{sec}-{gi}-{vk}'
            rel = 'audio/' + name + '.mp3'; files = []; t = 0.0
            for ri, (sid, title, ws) in enumerate(grp):
                s0 = t; skip = []
                for pi, (wav, d, bk) in enumerate(ws):
                    if pi > 0: files.append(sil); t += gapd
                    if bk: skip.append({'start': round(t - gapd, 3), 'end': round(t + d, 3), 'bk': bk})
                    files.append(wav); t += d
                seg = {'file': rel, 'title': title, 'start': round(s0, 3), 'end': round(t, 3), 'duration': round(t - s0, 3)}
                if skip: seg['skip'] = skip
                entry['segments'][sid] = seg
                if ri < len(grp) - 1: files.append(sil); t += gapd
            out = encode(files, name)
            d = dur(out); assert abs(d - t) < 0.2, (out, d, t)
            entry['files'][rel] = {'duration': round(d, 3), 'bytes': os.path.getsize(out)}
            print(vk, sec, name, len(grp), 'segments', round(d, 1), 's', os.path.getsize(out), 'bytes', flush=True)
        man['sections'].setdefault(sec, {})[slot] = entry
if __name__ == '__main__':
    main()
