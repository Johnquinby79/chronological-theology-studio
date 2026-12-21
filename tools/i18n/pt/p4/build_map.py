#!/usr/bin/env python3
# Portuguese Phase 4 (staging): builds bpm_audio_map.json, the Bíblia Portuguesa Mundial (BPM) chapter audio file of every book in the
# Portuguese Scripture reader. Primary host: PublicDomainAudioBibles.com (https://publicdomainaudiobibles.com/content/mp3/PORBSL/<file>),
# whose own chapters.json lists every file. Backup: the identical copy on Internet Archive (item biblia-portugues-do-brazilonline-mp3,
# creator publicdomainaudiobibles.com), stored inside three ZIP files; each chapter's ZIP is taken from the real ZIP listings.
# No file name is guessed: every file must exist in both listings, and every chapter count must equal the Portuguese reader's.
#   python3 tools/i18n/pt/p4/build_map.py
import json, os, re, glob, urllib.request, urllib.parse, html, unicodedata
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(HERE))))
PDAB = 'https://publicdomainaudiobibles.com/content/mp3/PORBSL/'
ITEM = 'biblia-portugues-do-brazilonline-mp3'
IA_DIR = 'https://archive.org/download/' + ITEM + '/' + urllib.parse.quote('A Bíblia Sagrada em português do Brasil') + '/'
ZIPS = ['Antigo_Testamento_porbsl.zip', 'Novo_Testamento_porbsl.zip', 'Os_Apócrifos_porbsl.zip']
def get(u): return urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0'}), timeout=120).read().decode('utf-8')
nfc = lambda s: unicodedata.normalize('NFC', s)
man = json.loads(get(PDAB + 'chapters.json'))['books']
ia_zip = {}
for z in ZIPS:
    page = get(IA_DIR + urllib.parse.quote(z) + '/')
    for h in re.findall(r'href="([^"]+\.mp3)"', page):
        ia_zip[nfc(urllib.parse.unquote(html.unescape(h).split('/')[-1]))] = z
site = {}
for f in sorted(glob.glob(os.path.join(REPO, 'preview', 'pt', 'scripture', '*.json'))):
    d = json.load(open(f, encoding='utf-8'))
    for slug, b in d['books'].items(): site[slug] = b
ALIAS = {'Cântico dos Cânticos': 'Cantares', 'Sabedoria de Salomão': 'Sabedoria', 'Atos dos Apóstolos': 'Atos'}
by_name = {b['book']: s for s, b in site.items()}
out = {}; total = 0; canon = 0; deut = 0
for b in man:
    name = ALIAS.get(b['name'], b['name'])
    if b['name'] == '2 Esdras': continue  # not in the Portuguese reader
    slug = by_name.get(name); assert slug, b['name']
    sb = site[slug]; chs = sorted(int(c) for c in sb['chapters'])
    assert chs == list(range(1, len(chs) + 1)) and len(chs) == len(b['chapters']), (slug, len(chs), len(b['chapters']))
    files = []
    for i, c in enumerate(b['chapters']):
        fn = nfc(c['filename']); assert fn in ia_zip, fn
        m = re.search(r'_(\d+)\.mp3$', fn); assert m and int(m.group(1)) == i + 1, (fn, i)
        files.append(fn)
    out[slug] = {'name': sb['book'], 'tr': sb['tr'], 'zip': ia_zip[files[0]], 'files': files}
    assert len({ia_zip[f] for f in files}) == 1
    total += len(files); canon += len(files) if sb['tr'] == 'BLIVRE' else 0; deut += len(files) if sb['tr'] == 'BPM' else 0
assert set(out) == set(site), set(site) - set(out)
assert (len(out), total, canon, deut) == (80, 1386, 1189, 197), (len(out), total, canon, deut)
res = {'primary': PDAB, 'ia_item': ITEM, 'ia_base': IA_DIR, 'license': 'Public domain (PublicDomainAudioBibles.com: recordings are public domain and may be used and distributed without restrictions)', 'books': out}
json.dump(res, open(os.path.join(HERE, 'bpm_audio_map.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('ok', len(out), total, canon, deut)
