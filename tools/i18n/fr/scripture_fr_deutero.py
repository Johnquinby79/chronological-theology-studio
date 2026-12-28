#!/usr/bin/env python3
# French staging: builds preview/fr/scripture/deuterocanon.json from
# La Sainte Bible Libre pour le monde (SBL / frasbl, Public Domain, eBible.org).
# Covers all 14 Catholic and Eastern Orthodox deuterocanonical books matching /es/ and /pt/.
#   python3 tools/i18n/fr/scripture_fr_deutero.py [--cache=/path]
import gzip, hashlib, io, json, os, re, sys, urllib.request, zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
OUT = os.path.join(REPO, 'preview', 'fr', 'scripture')
CACHE = os.path.join(os.path.dirname(REPO), 'reader', 'src')
for a in sys.argv[1:]:
    if a.startswith('--cache='): CACHE = a[8:]
os.makedirs(CACHE, exist_ok=True); os.makedirs(OUT, exist_ok=True)

SRC = 'https://ebible.org/Scriptures/frasbl_vpl.zip'

def get(name):
    p = os.path.join(CACHE, name)
    if not os.path.exists(p):
        req = urllib.request.Request(SRC, headers={'User-Agent': 'Mozilla/5.0'})
        open(p, 'wb').write(urllib.request.urlopen(req, timeout=300).read())
    return open(p, 'rb').read()

CAT = "Présent dans les Anciens Testaments catholique et orthodoxe oriental; ne fait pas partie du canon protestant de 66 livres (de nombreuses Bibles protestantes l'impriment en apocryphes)."
ORT = "Présent dans l'Ancien Testament orthodoxe oriental; ne fait pas partie du canon catholique ni du canon protestant de 66 livres."
ORT4 = "Présent dans les Bibles orthodoxes orientales en appendice; ne fait pas partie du canon catholique ni du canon protestant de 66 livres."

BOOKS = [
    ('TOB', 'tobit', 'Tobie', 'tob', CAT),
    ('JDT', 'judith', 'Judith', 'jdt', CAT),
    ('ESG', 'esther-greek', 'Esther (grec)', 'addesth', CAT),
    ('1MA', '1-maccabees', '1 Maccabées', '1mac', CAT),
    ('2MA', '2-maccabees', '2 Maccabées', '2mac', CAT),
    ('WIS', 'wisdom-of-solomon', 'Sagesse', 'wis', CAT),
    ('SIR', 'sirach', 'Siracide (Ecclésiastique)', 'sir', CAT),
    ('BAR', 'baruch', 'Baruch', 'bar', CAT),
    ('DNG', 'daniel-greek', 'Daniel (grec)', 'adddan', CAT),
    ('1ES', '1-esdras', '1 Esdras', '1esd', ORT),
    ('PRM', 'prayer-of-manasseh', 'Prière de Manassé', 'prman', ORT),
    ('PSX', 'psalm-151', 'Psaume 151', 'ps151', ORT),
    ('3MA', '3-maccabees', '3 Maccabées', '3mac', ORT),
    ('4MA', '4-maccabees', '4 Maccabées', '4mac', ORT4),
]

def main():
    z = zipfile.ZipFile(io.BytesIO(get('frasbl_vpl.zip')))
    vpl_name = [n for n in z.namelist() if n.endswith('_vpl.txt')][0]
    raw = z.read(vpl_name); sha = hashlib.sha256(raw).hexdigest()
    vpl = {}
    for line in raw.decode('utf-8-sig').split('\n'):
        m = re.match(r'^([1-4A-Z]{3}) (\d+):(\d+) ?(.*?)\s*$', line)
        if m: vpl.setdefault(m[1], {}).setdefault(m[2], []).append((int(m[3]), m[4]))

    books, total_ch, total_v, omitted = {}, 0, 0, {}
    for code, slug, show, cid, note in BOOKS:
        assert code in vpl, code
        ch = vpl[code]
        out = {}
        for c, vs in sorted(ch.items(), key=lambda kv: int(kv[0])):
            if not vs: continue
            byn = {}
            for v, t in vs:
                byn[v] = (byn[v] + ' ' + t).strip() if v in byn else t
            maxv = max(byn)
            arr = []
            for n in range(1, maxv + 1):
                t = byn.get(n, '').strip()
                if not t: omitted.setdefault(slug, []).append(f'{c}:{n}')
                arr.append(t)
            out[c] = arr
        books[slug] = dict(book=show, canonTag='Deutérocanonique', canonNote=note, canon=cid, chapters=out, tr='SBL')
        if slug in omitted:
            books[slug]['omitted'] = omitted[slug]
            books[slug]['omittedNote'] = 'Ce numéro de verset ne figure pas dans La Sainte Bible Libre pour le monde.'
        total_ch += len(out); total_v += sum(len(x) for x in out.values())
        print(f'{code} {slug:20} {show:26} {len(out):3} chapters {sum(len(x) for x in out.values()):5} verses')
    META = dict(
        translation='SBL',
        translationName='La Sainte Bible Libre pour le monde (livres deutérocanoniques)',
        license='Domaine public',
        licenseNote='La Sainte Bible Libre pour le monde (frasbl) est dans le domaine public (eBible.org).',
        source=SRC,
        sourceSha256=sha,
    )
    d = {'bundle': 'deuterocanon', 'translations': {'SBL': META}, 'books': books}
    p = os.path.join(OUT, 'deuterocanon.json')
    data = json.dumps(d, ensure_ascii=False, separators=(',', ':'))
    open(p, 'w', encoding='utf-8', newline='\n').write(data)
    print(f'deuterocanon.json: {len(books)} books, {total_ch} chapters, {total_v} verses, {os.path.getsize(p):,} bytes (gzip ~{len(gzip.compress(data.encode(), 9)):,})')

if __name__ == '__main__':
    main()
