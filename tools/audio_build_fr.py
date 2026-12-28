#!/usr/bin/env python3
# French narration builder (staging; FRENCH_LIVE in tools/build_preview.py).
# Generates site narration MP3s + manifest.json in preview/fr/audio/ from preview/fr/index.html.
# Dual voices: Henri (fr-FR-HenriNeural) in the "brian" slot, Denise (fr-FR-DeniseNeural) in the "emma" slot,
# mastered with loudnorm (I=-16, TP=-1.5, LRA=12), mono, 24 kHz, 64 kbps CBR MP3, -13% rate, 0.35 s gaps.
#   python3 tools/audio_build_fr.py [--texts] [--auditions] [--work=<dir>] [--edge-tts=<path>]
import html, json, os, re, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor

TOOLS = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(TOOLS)
sys.path.insert(0, TOOLS)

PAGE = os.path.join(REPO, 'preview', 'fr', 'index.html')
OUTDIR = os.path.join(REPO, 'preview', 'fr', 'audio')
WORK = '/workspace/site-icon/audio-fr/work'
AUDITION_DIR = '/workspace/site-icon/voice-auditions/fr'
EDGE = 'edge-tts'
for a in sys.argv[1:]:
    if a.startswith('--work='): WORK = a[7:]
    if a.startswith('--edge-tts='): EDGE = a[11:]

GAP = 0.35; SR = 24000; MAX_BYTES = 15_000_000
AF = 'loudnorm=I=-16:TP=-1.5:LRA=12'
VOICES = {
    'brian': {'key': 'henri',  'name': 'Henri',  'voice': 'fr-FR-HenriNeural',  'rate': '-13%', 'pitch': '+0Hz', 'af': AF},
    'emma':  {'key': 'denise', 'name': 'Denise', 'voice': 'fr-FR-DeniseNeural', 'rate': '-13%', 'pitch': '+0Hz', 'af': AF},
}

EXTRACT = r"""const fs=require('fs');const s=fs.readFileSync(process.argv[1],'utf8');
function grab(name){const i=s.indexOf(name);if(i<0)throw new Error(name);let j=i+name.length-1,d=0,k=j,q=null;
const op=s[j],cl=op==='['?']':'}';for(;k<s.length;k++){const c=s[k];if(q){if(c==='\\')k++;else if(c===q)q=null;}
else if(c==='"'||c==="'"||c==='`')q=c;else if(c===op)d++;else if(c===cl&&!--d)return (new Function('return '+s.slice(j,k+1)))();}
throw new Error(name);}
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
    d = json.load(open(os.path.join(TOOLS, 'i18n', 'fr', 'dict.json'), encoding='utf-8'))
    p2 = os.path.join(TOOLS, 'i18n', 'fr', 'dict_p2.json')
    if os.path.exists(p2): d.update(json.load(open(p2, encoding='utf-8')))
    return d

HEB = re.compile(r'[\u0590-\u05FF\u0370-\u03FF\u1F00-\u1FFF]+')
CODE = re.compile(r'\b[HG]\d{1,5}[a-z]?\b')
EN_PAREN = re.compile(r'\((?:[^()]*\b(?:off|down|asunder|up|out|away|forth|over|through|upon)\b[^()]*)\)')

def end(t):
    t = (t or '').strip()
    return t if not t or t[-1] in '.!?:;' else t + '.'

def say(t):
    t = HEB.sub('', t)
    t = CODE.sub('', t)
    t = re.sub(r'\(\s*[,;:.\s]*\)', '', t)
    t = t.replace('av. n. è.', 'avant notre ère').replace('n. è.', 'de notre ère')
    t = t.replace('av. J.-C.', 'avant Jésus-Christ').replace('apr. J.-C.', 'après Jésus-Christ')
    t = re.sub(r'\benv\.\s*(?=\d)', 'environ ', t)
    t = re.sub(r'\bc\.\s*(?=\d)', 'vers ', t)
    t = re.sub(r'~\s*(?=\d)', 'environ ', t)
    t = re.sub(r'(\d+):(\d+)\s*[–-]\s*(\d+)', r'\1, versets \2 à \3', t)
    t = re.sub(r'(\d+):(\d+)', r'\1, verset \2', t)
    t = re.sub(r'(\d+)\s*[–-]\s*(\d+)', r'\1 à \2', t)
    t = t.replace('·', ', ').replace('→', ' ').replace('↗', ' ').replace('§', 'section ')
    t = re.sub(r'\b1\s+(Samuel|Rois|Chroniques|Corinthiens|Thessaloniciens|Timothée|Pierre|Jean|Maccabées|Esdras|Hénoch)', r'Premier livre de \1', t)
    t = re.sub(r'\b2\s+(Samuel|Rois|Chroniques|Corinthiens|Thessaloniciens|Timothée|Pierre|Jean|Maccabées|Hénoch)', r'Deuxième livre de \1', t)
    t = re.sub(r'\b3\s+(Jean|Maccabées)', r'Troisième livre de \1', t)
    t = re.sub(r'\b4\s+(Maccabées)', r'Quatrième livre de \1', t)
    t = re.sub(r'\s+', ' ', t).strip()
    return t

def lexicon_fr(lex):
    if not lex: return ''
    items = []; last = 0; role = 'main'
    for m in re.finditer(r'[“«]([^”»]*)[”»]', lex):
        pre = lex[last:m.start()]; last = m.end()
        cont = bool(items) and re.fullmatch(r'\s*(?:et|,|ou)?\s*', pre) is not None
        if not cont:
            if re.search(r'KJV|LSG|traductions en', pre): role = 'drop'
            elif re.search(r'dérive|racine|\bde\s+[HG]\d', pre): role = 'root'
            else: role = 'main'
        if role == 'drop': continue
        q = m.group(1); q = HEB.sub('', q); q = CODE.sub('', q); q = EN_PAREN.sub('', q)
        q = re.sub(r'\(\s*\)', '', q); q = re.sub(r'\s+', ' ', q).strip(' ,;:.')
        if q and not (items and items[-1][0] == q): items.append((q, role))
    if not items: return ''
    mains = [t for t, r in items if r == 'main']; roots = [t for t, r in items if r == 'root']
    if not mains: mains, roots = roots, []
    out = 'Lexique : ' + ' ; '.join(mains) + '.'
    if roots: out += ' Sens de la racine : ' + ' ; '.join(roots) + '.'
    return out

CANON_SPOKEN = {'extra-canonical': 'Extra-canonique.', 'deuterocanonical': 'Deutérocanonique.', 'historical-context': 'Contexte historique.', 'protestant': ''}
LANG = {'he': 'Hébreu', 'arc': 'Araméen', 'el': 'Grec'}
LINE_LABEL = {'says': 'Le texte dit', 'tn': 'Note de traduction', 'silent': 'Le texte garde le silence', 'implies': 'Le texte implique', 'bg': 'Contexte historique'}

def era_text(e):
    title = re.sub(r'^\d+\.\s*', '', e['title'])
    head = title if e['isBridge'] else e['badge'] + '. ' + title
    parts = [end(head), end(e['dates'])]
    if e.get('empires'): parts.append(end('Puissances dominantes et contexte : ' + e['empires']))
    parts += [end(e['overview']), 'Contexte historique et culturel.', end(e['historicalContext'])]
    if e.get('theologicalAnchors'): parts += ['Repères théologiques essentiels.'] + [end(a) for a in e['theologicalAnchors']]
    return say(' '.join(parts))

def block_text(b):
    parts = [end(b['ref'])]
    if CANON_SPOKEN.get(b['canon']): parts.append(CANON_SPOKEN[b['canon']])
    if b['note']: parts.append(end(b['note']))
    return say(' '.join(parts))

def segments(D, s_page, en=None):
    eras = []
    for n, e in enumerate(D['eras'], 1):
        eras.append((n, e['id'], e['title'], [('era', era_text(e))] + [(b['id'], block_text(b)) for b in e['blocks']]))
    blockref = {b['id']: b['ref'] for e in D['eras'] for b in e['blocks']}
    eralabel = {e['id']: e['badge'] for e in D['eras']}
    secs = {}
    wh = page_text(s_page, r'<h2 class="sw-welcome-h" id="startWelcomeH">(.*?)</h2>')
    wp = page_text(s_page, r'<div id="startIntro"[^>]*>(.*?)</div>')
    secs['welcome'] = [('start', wh, [(say(end(wh) + ' ' + wp), None)])]
    rh = page_text(s_page, r'<h2 class="font-serif-display mt-1 text-2xl font-semibold text-stone-900">([^<]+)</h2>\s*<div class="tts-au-listen-row" id="ttsAuReference">')
    rp = page_text(s_page, r'id="ttsAuReference"></div>\s*<p[^>]*>(.*?)</p>')
    secs['reference'] = [('overview', 'Présentation de Références et outils', [(say(end(rh) + ' ' + rp), None)])]
    en_nlt = {(eid, w['id']): w['nlt'] for eid, pool in (en or {}).get('words', {}).items() for w in pool}
    W = []
    for eid, pool in D['words'].items():
        for w in pool:
            head = f"{w['term']}. {LANG.get(w['lang'], 'Hébreu')}, {eralabel.get(eid, eid)}."
            nlt = w.get('nlt') or ''
            if nlt and not (en_nlt.get((eid, w['id'])) == nlt and re.fullmatch(r"[A-Za-z ,'’-]+", nlt)):
                head += f' En français : {nlt}.'
            if w.get('block') and blockref.get(w['block']): head += ' Lecture : ' + end(blockref[w['block']])
            parts = [(say(head), None)]; prev = None
            lx = lexicon_fr(w.get('lex'))
            if lx: parts.append((say(lx), None))
            for l in w['lines']:
                lab = LINE_LABEL.get(l['t'], 'Le texte dit')
                pre = (lab + ' : ') if l['t'] != prev else ''
                if l.get('tag'): pre = D['tags'].get(l['tag'], {}).get('text', '') + '. ' + pre
                parts.append((say(pre + end(l['text'])), l.get('bk'))); prev = l['t']
            W.append((f'{eid}/{w["id"]}', 'Mot clé : ' + w['term'], parts))
    secs['words'] = W
    T = []
    for th in D['threads']:
        parts = [(say(f"Fil rouge : {end(th['name'])} {end(th['tagline'])} Question théologique centrale : {end(th['coreQuestion'])}"), None)]
        for nd in th['nodes']:
            lab = ''
            if 'Hénoch' in nd['ref'] or 'Enoch' in nd['ref']: lab = 'Extra-canonique, hors du canon protestant. '
            elif '400' in nd['era']: lab = 'Contexte intertestamentaire. '
            parts.append((say(f"{end(nd['era'])} {lab}{end(nd['ref'])} {end(nd['detail'])}"), D['ctb'].get(nd['ref'])))
        sp = th['hyperlinkSpotlight']
        parts.append((say(f"Éclairage sur les liens intertextuels : {end(sp['title'])} {end(sp['text'])}"), None))
        T.append((th['id'], 'Fil rouge : ' + th['name'], parts))
    secs['threads'] = T
    L = []
    for m in D['sem']:
        title = re.sub(r'^\d+\.\s*', '', m['title'])
        parts = [(say(f"Comment différentes traditions lisent cette période. {m['pill']} : {end(title)}"), None)]
        for t in m['traditions']:
            parts.append((say(f"{end(t['name'])} Accent principal : {end(t['focus'])} {end(t['view'])}"), None))
        L.append((m['id'], 'Traditions : ' + m['pill'], parts))
    secs['lenses'] = L
    dct = runtime_dict()
    card = re.search(r'<section id="creatorNote".*?<div class="cn-text">(.*?)</div>', s_page, re.S).group(1)
    paras = [re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', '', p))).strip() for p in re.findall(r'<p[^>]*>(.*?)</p>', card, re.S) if '<a ' not in p]
    paras = [p for p in paras if p]
    fr_paras = [dct.get(p, p) for p in paras]
    ch = dct.get('About the creator', 'À propos du créateur')
    secs['creator'] = [('about', ch, [(say(end(ch) + ' ' + ' '.join(end(x) for x in fr_paras)), None)])]
    return {'eras': eras, 'sections': secs}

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

def build_auditions():
    os.makedirs(AUDITION_DIR, exist_ok=True); os.makedirs(WORK, exist_ok=True)
    sample = (
        "Bienvenue sur Theology Timeline Studio, une étude biblique chronologique, gratuite et non confessionnelle, "
        "de la Création à l’Apocalypse. Chaque lecteur choisit son canon, protestant, catholique, orthodoxe ou éthiopien, "
        "et parcourt les neuf grandes périodes de l’histoire biblique à son propre rythme, avec lecture intégrée et guides d’étude."
    )
    for slot, VOICE in VOICES.items():
        wav = tts(VOICE, 'audition', sample)
        out = os.path.join(AUDITION_DIR, f"{VOICE['key']}-audition.mp3")
        run(['ffmpeg', '-y', '-v', 'error', '-i', wav, '-ac', '1', '-ar', str(SR), '-c:a', 'libmp3lame', '-b:a', '64k', '-write_xing', '1', '-id3v2_version', '0', '-map_metadata', '-1', out])
        print(f"audition {VOICE['name']} ({VOICE['voice']}): {out} ({dur(out):.2f}s, {os.path.getsize(out):,} bytes)", flush=True)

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
        assert abs(entry['duration'] - t) < 0.25, (out, entry['duration'], t)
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
            d = dur(out); assert abs(d - t) < 0.25, (out, d, t)
            entry['files'][rel] = {'duration': round(d, 3), 'bytes': os.path.getsize(out)}
            print(vk, sec, name, len(grp), 'segments', round(d, 1), 's', os.path.getsize(out), 'bytes', flush=True)
        man['sections'].setdefault(sec, {})[slot] = entry

def main():
    if '--auditions' in sys.argv:
        build_auditions()
        return
    D = load(); s_page = open(PAGE, encoding='utf-8').read()
    en = load(os.path.join(REPO, 'preview', 'index.html'))
    assert len(D['eras']) == 9 and sum(len(e['blocks']) for e in D['eras']) == 57 and len(D['threads']) == 5 and len(D['sem']) == 9 and len(D['words']) == 9
    X = segments(D, s_page, en)
    if '--texts' in sys.argv:
        for n, eid, title, segs in X['eras']:
            for k, t in segs: print('## era', eid, k, '|', t)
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
    man = {
        'version': 1, 'lang': 'fr', 'gap': GAP, 'bitrate': '64k',
        'voices': {slot: {'name': V['name'], 'voice': V['voice'], 'rate': V['rate'], 'pitch': V['pitch']} for slot, V in VOICES.items()},
        'note': 'French narration: "brian" slot is Henri (fr-FR-HenriNeural), "emma" slot is Denise (fr-FR-DeniseNeural).',
        'sections': {}
    }
    texts = {}
    for slot, VOICE in VOICES.items():
        build_voice(man, slot, VOICE, X, sil, gapd, texts)
    json.dump(man, open(os.path.join(OUTDIR, 'manifest.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    json.dump(texts, open(os.path.join(WORK, 'spoken_texts_fr.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('manifest ok', {k: len(v['brian']['segments']) for k, v in man['sections'].items()})

if __name__ == '__main__':
    main()
