#!/usr/bin/env python3
# Audio narration builder, part 2 (staging): Brian & Emma narration of four more sections, with the same voice recipe and
# mastering as tools/audio_build.py (imported from it; the 18 era MP3s are not touched):
#   welcome  - a short spoken welcome for Start Here, drawn from the Start Here text (WELCOME below)
#   reference - a short overview of the 5. Reference tab (REFERENCE_PARAS in tools/reference_hub.py)
#   words    - every Key Word Study card (WORDS_BY_ERA, all 9 eras): term, language, NLT word, reading, and each line in order
#   threads  - every Red Thread (THREADS): name, tagline, guiding question, each era stop (era, ref, detail) and the spotlight
#   lenses   - every era's Tradition Perspectives (SEMINAR_MODULES[...].traditions): name, primary emphasis and view
# Output: preview/audio/<section>[-<n>]-<voice>.mp3 sprites and a "sections" key added to preview/audio/manifest.json
# (the existing "brian" / "emma" era entries are kept as they are). Parts that the canon filter can hide (thread stops whose
# ref is in CANON_THREAD_BOOK, word-study lines with a "bk") are listed per segment in "skip" with their canon book, so the
# player skips them when the reader's canon does not include that book.
#   python3 tools/audio_build_extra.py [--texts] [--only=<section>] [--work=<dir>] [--edge-tts=<path>]
import json, os, re, subprocess, sys
TOOLS = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, TOOLS)
import audio_build as AB
REPO = AB.REPO; OUTDIR = AB.OUTDIR
MAX_BYTES = 15_000_000  # one sprite per section and voice unless it would pass ~15 MB
# Start Here welcome (revised 2026-12-11, John approved [pt178u]). Single source of truth: the two paragraphs are shown as the
# first text in Start Here (tools/build_preview.py imports WELCOME_PARAS, see WELCOME_INTRO_LIVE) and spoken word for word by Brian and Emma.
WELCOME_PARAS = (
    'Welcome to Theology Timeline Studio, an interactive companion for reading and understanding the Word in chronological order. '
    'Because printed Bibles group books by type rather than by date, it is easy to lose track of how history, prophecy, poetry, and letters fit together. '
    'This studio arranges Scripture in story order across nine historical eras, so you can follow the unfolding narrative from Genesis to Revelation without losing the thread.',
    'Inside, you will find a chronological Timeline and Reading Plan with historical backdrop, in-site Scripture reading, and audio narration; '
    'Red Threads that trace five major biblical themes from beginning to end; and a Seminar Tutor featuring Key Word Studies in Hebrew, Aramaic, and Greek, '
    'balanced tradition perspectives, practice checks, and a Scripture-grounded Study Guide AI. Choose your canon and pace below to get started.')
# Staging narration (audit polish, 2026-12-12; AUDIT_POLISH_LIVE in tools/build_preview.py): the revised script is in tools/audit_polish.py. WELCOME_PARAS above stays the live text.
from audit_polish import WELCOME_PARAS_V2
WELCOME = ' '.join(WELCOME_PARAS_V2)
# Start Here welcome on staging (2026-12-14, John [pt305u]; START_WELCOME_LIVE = False in tools/build_preview.py): the spoken welcome is the new always-open
# "Welcome to Theology Timeline Studio" section at the top of Start Here, heading first, then both paragraphs. WELCOME_PARAS_V2 stays the live narration.
from start_welcome import WELCOME_SPOKEN
WELCOME = WELCOME_SPOKEN
EXTRACT = r"""const fs=require('fs');const s=fs.readFileSync(process.argv[1],'utf8');
function grab(name){const i=s.indexOf(name);if(i<0)throw new Error(name);let j=i+name.length-1,d=0,k=j,q=null;
for(;k<s.length;k++){const c=s[k];if(q){if(c==='\\'){k++;continue}if(c===q)q=null;continue}if(c==='"'||c==="'"||c==='\x60'){q=c;continue}
if(c==='['||c==='{')d++;if(c===']'||c==='}'){d--;if(d===0){k++;break}}}
return eval('('+s.slice(j,k)+')');}
const E=grab('const ERAS = [');const S=grab('const SEMINAR_MODULES = {');
process.stdout.write(JSON.stringify({words:grab('const WORDS_BY_ERA = {'),threads:grab('const THREADS = ['),ctb:grab('const CANON_THREAD_BOOK = {'),
tags:grab('const GD_TAGS = {'),eras:E.map(e=>({id:e.id,blocks:e.blocks.map(b=>({id:b.id,ref:b.ref}))})),
sem:Object.values(S).map(m=>({id:m.id,pill:m.pill,title:m.title,traditions:m.traditions}))}));"""
def load():
    return json.loads(subprocess.run(['node', '-e', EXTRACT, os.path.join(REPO, 'preview', 'index.html')], capture_output=True, text=True, check=True).stdout)
BOOKS = [('Gen', 'Genesis'), ('Exod', 'Exodus'), ('Exo', 'Exodus'), ('Lev', 'Leviticus'), ('Num', 'Numbers'), ('Deut', 'Deuteronomy'), ('Josh', 'Joshua'),
    ('Judg', 'Judges'), ('Sam', 'Samuel'), ('Kgs', 'Kings'), ('Chr', 'Chronicles'), ('Neh', 'Nehemiah'), ('Pss', 'Psalms'), ('Ps', 'Psalm'), ('Prov', 'Proverbs'),
    ('Eccl', 'Ecclesiastes'), ('Isa', 'Isaiah'), ('Jer', 'Jeremiah'), ('Lam', 'Lamentations'), ('Ezek', 'Ezekiel'), ('Dan', 'Daniel'), ('Hos', 'Hosea'),
    ('Zech', 'Zechariah'), ('Mal', 'Malachi'), ('Matt', 'Matthew'), ('Mk', 'Mark'), ('Lk', 'Luke'), ('Jn', 'John'), ('Rom', 'Romans'), ('Cor', 'Corinthians'),
    ('Gal', 'Galatians'), ('Eph', 'Ephesians'), ('Phil', 'Philippians'), ('Col', 'Colossians'), ('Thess', 'Thessalonians'), ('Tim', 'Timothy'),
    ('Heb', 'Hebrews'), ('Jas', 'James'), ('Pet', 'Peter'), ('Rev', 'Revelation'), ('Macc', 'Maccabees'), ('Mac', 'Maccabees')]
def say(t):
    t = t.replace('&amp;', '&')
    t = re.sub(r'[\u0590-\u05FF\u0370-\u03FF\u1F00-\u1FFF]+', '', t)  # Hebrew / Greek script is shown, not spoken
    t = re.sub(r'\(\s*\)', '', t)
    for a, b in BOOKS: t = re.sub(r'\b' + a + r'\.?(?= \d)', b, t)
    t = re.sub(r'(\d+):(\d+)\s*[–-]\s*(\d+):(\d+)', r'\1, verse \2, to \3, verse \4', t)
    t = re.sub(r'(\d+):(\d+)\s*[–-]\s*(\d+)', r'\1, verses \2 to \3', t)
    t = re.sub(r'(\d+):(\d+)', r'\1, verse \2', t)
    t = re.sub(r'\b(\d+)-Yr\b', r'\1-Year', t).replace('2nd Temple', 'Second Temple')
    t = t.replace('“', '"').replace('”', '"').replace('‘', "'").replace('’', "'")
    t = re.sub(r'\*', '', t)
    return AB.speak(t)
E_ = AB.end
LANG = {'he': 'Hebrew', 'arc': 'Aramaic', 'el': 'Greek'}
LINE_LABEL = {'says': 'The text says', 'tn': 'Translation note', 'silent': 'The text is silent', 'implies': 'The text implies', 'bg': 'Historical background'}
def tagtxt(tags, tag):
    t = tags.get(tag, {}).get('text', '')
    return re.sub(r'\s*·\s*', ', ', t.replace('&amp;', 'and'))
# Lexicon line of each Key Word Study (John, 2026-12-11): only the definitions inside the quotation marks of the card's
# lexicon field are spoken, without Strong's codes, transliterations or derivation notes; quoted KJV rendering lists are left out.
# One definition: "Lexicon: <def>."; a compound / several words: "Lexicon: <def1>; <def2>."; a root introduced by "from ...":
# "Lexicon: <def1>. Root meaning: <def2>."  Abbreviations inside the quotes: i.e. -> that is, e.g. -> for example, etc. -> and so on.
import re
ROOT_PRE = re.compile(r"\bfrom\b|\bderived from\b|\bderives\b", re.I)
DROP_PRE = re.compile(r"KJV", re.I)
HEB = r"[\u0590-\u05FF\u0370-\u03FF\u1F00-\u1FFF]+"
CODE = r"\b[HG]\d{1,5}\b"
BOILER = re.compile(r"\b(?:from|of|origin|derivation|derived|compound|derivative|reduplicated|form|present|participle|imperative|feminine|contraction|corresponding|same|neuter|plural|presumed|and|or|a|the|middle|voice|with|pronominal|suffix|as|Hebrew|Chaldee|Chaldean|Greek|Aramaic)\b", re.I)
def quotes(lex):
    out = []; depth = 0; start = None
    for i, c in enumerate(lex):
        if c == "“":
            if depth == 0: start = i
            depth += 1
        elif c == "”" and depth:
            depth -= 1
            if depth == 0: out.append((start, i + 1, lex[start + 1:i].replace("“", "").replace("”", "")))
    if depth and start is not None:
        out.append((start, len(lex), lex[start + 1:].replace("“", "").replace("”", "")))
    return out
def _clean_def(q):
    q = re.sub(r";?\s*\bwhile\s+[HG]\d{1,5}\b.*$", "", q)
    q = re.sub(HEB, "", q)
    q = re.sub(r"\(([^()]*\b[HG]\d{1,5}[^()]*)\)", lambda m: "" if re.search(r"origin|suffix|pronominal", m.group(1)) else m.group(0), q)
    q = re.sub(r"\(\s*\)", "", q)
    m = re.match(r"^\s*(?:from|of)\b[^;]*;\s*(.+)$", q)
    if m and re.search(CODE, q.split(";", 1)[0]): q = m.group(1)
    q = re.sub(CODE, "", q)
    q = re.sub(r"\bmiddle voice from\b.*$", "", q)
    q = q.replace("…", ", ").replace("!", "")
    q = re.sub(r"\bi\.e\b\.?", "that is", q)
    q = re.sub(r"\be\.g\b\.?", "for example", q)
    q = re.sub(r"\betc\b\.?", "and so on", q)
    q = re.sub(r"\s+([,;:.?])", r"\1", q)
    q = re.sub(r",(\s*,)+", ",", q)
    q = re.sub(r",\s*\)", ")", q)
    q = re.sub(r"\(\s*[,;]?\s*\)", "", q)
    q = re.sub(r"\s+", " ", q).strip(" ,;:.")
    if q.count("(") > q.count(")"): q += ")" * (q.count("(") - q.count(")"))
    return q
def _ref_only(q):
    s = q.strip()
    if re.search(CODE, s):
        rest = re.sub(HEB, "", s)
        rest = re.sub(CODE, "", rest)
        rest = BOILER.sub("", rest)
        if not re.search(r"[A-Za-z]", rest): return True
    if re.match(r"^(?:feminine of|contraction|corresponding to|the same as|neuter plural|with a play upon)\b", s): return True
    if re.fullmatch(r"of uncertain derivation|of \w+ derivation", s): return True
    if re.match(r"^of \w+ origin", s) and not re.search(r"\((?:meaning\s+)?[a-z]", s): return True
    return False
def lexicon_spoken(lex):
    if not lex: return ""
    items = []; role = "main"; last = 0; pending_root = False
    for (a, b, q) in quotes(lex):
        pre = lex[last:a]; last = b
        cont = re.fullmatch(r"\s*(?:and|,)?\s*", pre) is not None and bool(items)
        if not cont:
            if DROP_PRE.search(pre): role = "drop"
            elif ROOT_PRE.search(pre): role = "root"
            else: role = "root" if pending_root else "main"
        r = role
        if r != "drop":
            if _ref_only(q):
                mm = re.search(r"\((?:meaning\s+)?([^)]*)\)", q)
                after = q[mm.end():].strip() if mm else ""
                if mm and after and re.search(r"[a-z]", after): q = after
                elif mm and re.search(r"origin", q) and not re.search(r"suffix", mm.group(1)) and re.search(r"[a-z]", BOILER.sub("", re.sub(CODE, "", mm.group(1)))) and not re.match(r"\s*(?:imperative|from|of)\b", mm.group(1)): q = mm.group(1)
                else:
                    if re.search(r"\b(?:from|of|feminine)\b", q): pending_root = True
                    r = "drop"
            elif re.match(r"^\s*(?:from|of)\b", q) and ";" in q and re.search(CODE, q): pending_root = True
        if r != "drop":
            c = _clean_def(q)
            if c and not (items and items[-1][0] == c): items.append((c, r))
        if not cont and r != "drop": pending_root = False
    if not items: return ""
    mains = [t for t, r in items if r == "main"]; roots = [t for t, r in items if r == "root"]
    if not mains: mains, roots = roots, []
    out = "Lexicon: " + "; ".join(mains) + "."
    if roots: out += " Root meaning: " + "; ".join(roots) + "."
    return out

def build_segments(D):
    blockref = {b['id']: b['ref'] for e in D['eras'] for b in e['blocks']}
    eralabel = lambda eid: '400-Year Bridge' if eid == 'era-bridge' else 'Era ' + eid.replace('era-', '')
    secs = {}
    secs['welcome'] = [('start', 'Welcome to Theology Timeline Studio', [(say(WELCOME), None)])]
    # 5. Reference overview (2026-12-12, John [pt200u]): single source of truth REFERENCE_PARAS in tools/reference_hub.py
    from audit_polish import REFERENCE_PARAS_V2  # revised 2026-12-12 (audit polish); reference_hub.REFERENCE_PARAS stays the live text
    secs['reference'] = [('overview', 'References & Tools overview', [(say(' '.join(REFERENCE_PARAS_V2)), None)])]
    W = []
    for eid, pool in D['words'].items():
        for w in pool:
            head = f"{w['term']}. {LANG.get(w['lang'], 'Hebrew')}, {eralabel(eid)}. In the NLT: {w['nlt']}."
            if w.get('block') and blockref.get(w['block']): head += ' Reading: ' + E_(blockref[w['block']])
            parts = [(say(head), None)]; prev = None
            lx = lexicon_spoken(w.get('lex'))
            if lx: parts.append((say(lx), None))
            for l in w['lines']:
                lab = LINE_LABEL.get(l['t'], 'The text says')
                pre = (lab + ': ') if l['t'] != prev else ''
                if l.get('tag'): pre = tagtxt(D['tags'], l['tag']) + '. ' + pre
                parts.append((say(pre + E_(l['text'])), l.get('bk'))); prev = l['t']
            W.append((f'{eid}/{w["id"]}', 'Key word: ' + w['term'], parts))
    secs['words'] = W
    T = []
    for th in D['threads']:
        parts = [(say(f"Red Thread: {E_(th['name'])} {E_(th['tagline'])} Guiding theological question: {E_(th['coreQuestion'])}"), None)]
        for n in th['nodes']:
            lab = ''
            if 'Enoch' in n['ref']: lab = 'Extra-canonical, not in the Protestant canon. '
            elif '400' in n['era']: lab = 'Intertestamental context. '
            parts.append((say(f"{E_(n['era'])} {lab}{E_(n['ref'])} {E_(n['detail'])}"), D['ctb'].get(n['ref'])))
        sp = th['hyperlinkSpotlight']
        parts.append((say(f"Intertextual hyperlink spotlight: {E_(sp['title'])} {E_(sp['text'])}"), None))
        T.append((th['id'], 'Red Thread: ' + th['name'], parts))
    secs['threads'] = T
    L = []
    for m in D['sem']:
        title = re.sub(r'^\d+\.\s*', '', m['title'])
        parts = [(say(f"How different traditions read this era. {m['pill']}: {E_(title)}"), None)]
        for t in m['traditions']:
            parts.append((say(f"{E_(t['name'])} Primary emphasis: {E_(t['focus'])} {E_(t['view'])}"), None))
        L.append((m['id'], 'Traditions: ' + m['pill'], parts))
    secs['lenses'] = L
    return secs
def main():
    D = load()
    assert len(D['threads']) == 5 and len(D['sem']) == 9 and len(D['words']) == 9
    secs = build_segments(D)
    if '--texts' in sys.argv:
        for k, segs in secs.items():
            for sid, title, parts in segs: print('##', k, sid, '|', title); [print('   ', ('[' + bk + '] ') if bk else '', p) for p, bk in parts]
        print({k: (len(v), sum(len(p) for _, _, ps in v for p, _ in ps)) for k, v in secs.items()}); return
    os.makedirs(AB.WORK, exist_ok=True)
    sil = os.path.join(AB.WORK, 'gap.wav')
    AB.run(['ffmpeg', '-y', '-v', 'error', '-f', 'lavfi', '-i', f'anullsrc=r={AB.SR}:cl=mono', '-t', str(AB.GAP), '-c:a', 'pcm_s16le', sil])
    gapd = AB.dur(sil)
    man = json.load(open(os.path.join(OUTDIR, 'manifest.json'), encoding='utf-8'))
    OLD_SECTIONS = json.loads(json.dumps(man.get('sections', {})))
    man['sections'] = {}; texts = {}
    ONLY = next((a[7:] for a in sys.argv[1:] if a.startswith('--only=')), None)  # --only=words: rebuild one section
    # speak every part first, 20 at a time (edge-tts is network bound); AB.tts caches each part's WAV by its text
    from concurrent.futures import ThreadPoolExecutor
    jobs = [(vk, 'x__' + sec + '__' + sid.replace('/', '_') + '__' + str(pi), text) for sec, segs in secs.items() if not ONLY or sec == ONLY for vk in AB.VOICES for sid, _, parts in segs for pi, (text, _) in enumerate(parts)]
    with ThreadPoolExecutor(20) as ex: list(ex.map(lambda j: AB.tts(*j), jobs))
    print('spoken', len(jobs), 'parts', flush=True)
    for sec, segs in secs.items():
        if ONLY and sec != ONLY:
            man['sections'][sec] = OLD_SECTIONS[sec]; continue
        man['sections'][sec] = {}
        for vk in AB.VOICES:
            # speak every part, then pack segments in order into sprites of at most MAX_BYTES
            rendered = []
            for sid, title, parts in segs:
                ws = []
                for pi, (text, bk) in enumerate(parts):
                    key = 'x__' + sec + '__' + sid.replace('/', '_') + '__' + str(pi)
                    texts[f'{sec}/{sid}/{pi}'] = text
                    wav = AB.tts(vk, key, text); ws.append((wav, AB.dur(wav), bk))
                rendered.append((sid, title, ws))
            est = lambda r: (sum(d for _, d, _ in r[2]) + gapd * len(r[2])) * 8000
            groups = [[]]; size = 0
            for r in rendered:
                if groups[-1] and size + est(r) > MAX_BYTES: groups.append([]); size = 0
                groups[-1].append(r); size += est(r)
            entry = {'files': {}, 'segments': {}}
            for gi, grp in enumerate(groups, 1):
                name = f'{sec}-{vk}.mp3' if len(groups) == 1 else f'{sec}-{gi}-{vk}.mp3'
                rel = 'audio/' + name; files = []; t = 0.0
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
                lst = os.path.join(AB.WORK, f'x-{sec}-{gi}-{vk}.txt'); open(lst, 'w').write(''.join(f"file '{f}'\n" for f in files))
                cat = os.path.join(AB.WORK, f'x-{sec}-{gi}-{vk}.wav')
                AB.run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', cat])
                out = os.path.join(OUTDIR, name)
                AB.run(['ffmpeg', '-y', '-v', 'error', '-i', cat, '-ac', '1', '-ar', str(AB.SR), '-c:a', 'libmp3lame', '-b:a', '64k', '-write_xing', '1', '-id3v2_version', '0', '-map_metadata', '-1', out])
                d = AB.dur(out); assert abs(d - t) < 0.2, (out, d, t)
                entry['files'][rel] = {'duration': round(d, 3), 'bytes': os.path.getsize(out)}
                print(vk, sec, name, len(grp), 'segments', round(d, 1), 's', os.path.getsize(out), 'bytes', flush=True)
            man['sections'][sec][vk] = entry
    for sec, x in man['sections'].items():
        assert set(x['brian']['segments']) == set(x['emma']['segments']), sec
        for vk in AB.VOICES:
            for sid, sg in x[vk]['segments'].items():
                assert sg['duration'] > 3.0 and sg['end'] > sg['start'] and sg['end'] <= x[vk]['files'][sg['file']]['duration'] + 0.05, (sec, sid, sg)
    json.dump(man, open(os.path.join(OUTDIR, 'manifest.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    json.dump(texts, open(os.path.join(AB.WORK, 'spoken_texts_extra' + ('_' + ONLY if ONLY else '') + '.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('manifest ok', {k: len(v['brian']['segments']) for k, v in man['sections'].items()})
if __name__ == '__main__':
    main()
