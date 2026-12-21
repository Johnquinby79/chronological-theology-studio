#!/usr/bin/env python3
# Brazilian Portuguese staging: builds preview/pt/scripture/deuterocanon.json from the
# Bíblia Portuguesa Mundial (BPM / porbrbsl, Public Domain, eBible.org).
# Covers all 14 Catholic and Eastern Orthodox deuterocanonical books matching /es/scripture/deuterocanon.json.
#   python3 tools/i18n/pt/scripture_pt_deutero.py [--cache=/path]
import gzip, hashlib, io, json, os, re, sys, urllib.request, zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
OUT = os.path.join(REPO, 'preview', 'pt', 'scripture')
CACHE = os.path.join(os.path.dirname(REPO), 'reader', 'src')
for a in sys.argv[1:]:
    if a.startswith('--cache='): CACHE = a[8:]
os.makedirs(CACHE, exist_ok=True); os.makedirs(OUT, exist_ok=True)

SRC = 'https://ebible.org/Scriptures/porbrbsl_usfm.zip'

def get(name):
    p = os.path.join(CACHE, name)
    if not os.path.exists(p):
        req = urllib.request.Request(SRC, headers={'User-Agent': 'Mozilla/5.0'})
        open(p, 'wb').write(urllib.request.urlopen(req, timeout=300).read())
    return open(p, 'rb').read()

CAT = 'Presente nos Antigos Testamentos católico e ortodoxo oriental; não faz parte do cânon protestante de 66 livros (muitas Bíblias protestantes o imprimem como apócrifo).'
ORT = 'Presente no Antigo Testamento ortodoxo oriental; não faz parte do cânon católico nem do cânon protestante de 66 livros.'
ORT4 = 'Presente nas Bíblias ortodoxas orientais como apêndice; não faz parte do cânon católico nem do cânon protestante de 66 livros.'

BOOKS = [
    ('TOB', 'tobit', 'Tobias', 'tob', CAT),
    ('JDT', 'judith', 'Judite', 'jdt', CAT),
    ('ESG', 'esther-greek', 'Ester (grego)', 'addesth', CAT),
    ('1MA', '1-maccabees', '1 Macabeus', '1mac', CAT),
    ('2MA', '2-maccabees', '2 Macabeus', '2mac', CAT),
    ('WIS', 'wisdom-of-solomon', 'Sabedoria', 'wis', CAT),
    ('SIR', 'sirach', 'Eclesiástico (Sirácida)', 'sir', CAT),
    ('BAR', 'baruch', 'Baruque', 'bar', CAT),
    ('DAG', 'daniel-greek', 'Daniel (grego)', 'adddan', CAT),
    ('1ES', '1-esdras', '1 Esdras', '1esd', ORT),
    ('MAN', 'prayer-of-manasseh', 'Oração de Manassés', 'prman', ORT),
    ('PS2', 'psalm-151', 'Salmo 151', 'ps151', ORT),
    ('3MA', '3-maccabees', '3 Macabeus', '3mac', ORT),
    ('4MA', '4-maccabees', '4 Macabeus', '4mac', ORT4),
]

def clean(t):
    t = re.sub(r'\\f .*?\\f\*', ' ', t, flags=re.S)
    t = re.sub(r'\\x .*?\\x\*', ' ', t, flags=re.S)
    t = re.sub(r'\\\+?w ([^|\\]*)\|[^\\]*\\\+?w\*', r'\1', t)
    t = re.sub(r'\\\+?[a-z]+[0-9]*\*?', ' ', t)
    t = re.sub(r'\s+([,.;:?!])', r'\1', t)
    return re.sub(r'\s+', ' ', t).strip()

def parse(usfm):
    ch, cur, out = None, None, {}
    for line in usfm.split('\n'):
        m = re.match(r'^\\c (\d+)', line)
        if m:
            ch = m.group(1); cur = None; out.setdefault(ch, []); continue
        if ch is None: continue
        if re.match(r'^\\(s\d*|mt\d*|ms\d*|mr|r|d|cl|cp|ca|h|toc\d*|id|ide|rem)\b', line):
            continue
        m = re.match(r'^\\v (\d+)(?:-(\d+))?\s*(.*)', line)
        if m:
            v = int(m.group(1)); txt = clean(m.group(3))
            cur = [v, txt]; out[ch].append(cur); continue
        if cur is not None and re.match(r'^\\(p|q\d*|m|mi|pi\d*|pc|nb|li\d*|b)\b', line):
            txt = clean(line)
            if txt: cur[1] = (cur[1] + ' ' + txt).strip()
        elif cur is not None and not line.startswith('\\') and line.strip():
            txt = clean(line)
            if txt: cur[1] = (cur[1] + ' ' + txt).strip()
    return out

def main():
    raw = get('porbrbsl_usfm.zip'); sha = hashlib.sha256(raw).hexdigest()
    z = zipfile.ZipFile(io.BytesIO(raw))
    by_code = {}
    for n in z.namelist():
        m = re.search(r'-([1-4A-Z]{3})porbrbsl\.usfm$', n)
        if m: by_code[m.group(1)] = n
    books, omitted, total_ch, total_v = {}, {}, 0, 0
    for code, slug, show, cid, note in BOOKS:
        assert code in by_code, code
        parsed = parse(z.read(by_code[code]).decode('utf-8-sig', errors='replace'))
        out = {}
        for c, vs in parsed.items():
            if not vs: continue
            nums = [v for v, _ in vs]
            byn = {}
            for v, t in vs:
                byn[v] = (byn[v] + ' ' + t).strip() if v in byn else t
            maxv = max(nums)
            arr = []
            for n in range(1, maxv + 1):
                t = byn.get(n, '').strip()
                if not t: omitted.setdefault(slug, []).append(f'{c}:{n}')
                arr.append(t)
            out[c] = arr
        books[slug] = dict(book=show, canonTag='Deuterocanônico', canonNote=note, canon=cid, chapters=out, tr='BPM')
        if slug in omitted:
            books[slug]['omitted'] = omitted[slug]
            books[slug]['omittedNote'] = 'Este número de versículo não aparece na Bíblia Portuguesa Mundial.'
        total_ch += len(out); total_v += sum(len(x) for x in out.values())
        print(f'{code} {slug:20} {show:26} {len(out):3} chapters {sum(len(x) for x in out.values()):5} verses')
    META = dict(
        translation='BPM',
        translationName='Bíblia Portuguesa Mundial (livros deuterocanônicos)',
        license='Domínio público',
        licenseNote='A Bíblia Portuguesa Mundial (World Portuguese Bible) é de domínio público (eBible.org).',
        source=SRC,
        sourceSha256=sha,
    )
    d = {'bundle': 'deuterocanon', 'translations': {'BPM': META}, 'books': books}
    p = os.path.join(OUT, 'deuterocanon.json')
    data = json.dumps(d, ensure_ascii=False, separators=(',', ':'))
    open(p, 'w', encoding='utf-8', newline='\n').write(data)
    print(f'deuterocanon.json: {len(books)} books, {total_ch} chapters, {total_v} verses, {os.path.getsize(p):,} bytes (gzip ~{len(gzip.compress(data.encode(), 9)):,})')

if __name__ == '__main__':
    main()
