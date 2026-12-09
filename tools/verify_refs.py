"""Parse every Scripture reference in the Era 1 content, confirm it exists in the
Berean Standard Bible (public domain), and pull BSB + World English Bible text."""
import re, json, sys, collections
sys.path.insert(0, '/workspace/theology-v3/build_src')
from content_era1 import BLOCKS
T = '/workspace/theology-v3/texts/'
WEB_CODES = {'Genesis':'GEN','Exodus':'EXO','Job':'JOB','Psalm':'PSA','Ezekiel':'EZE','Hosea':'HOS','Matthew':'MAT','John':'JHN','Acts':'ACT',
 'Romans':'ROM','1 Corinthians':'1CO','Galatians':'GAL','1 Thessalonians':'1TH','Titus':'TIT','Hebrews':'HEB','James':'JAS','1 Peter':'1PE',
 '2 Peter':'2PE','Jude':'JUD','Revelation':'REV','1 Chronicles':'1CH','Luke':'LUK'}
# WEB file uses JOH for John and JAM for James
WEB_CODES['John']='JOH'; WEB_CODES['James']='JAM'
def load_bsb():
    d = collections.OrderedDict()
    for line in open(T+'bsb.txt', encoding='utf-8-sig'):
        m = re.match(r'^(.+?) (\d+):(\d+)\t(.*)$', line.rstrip('\n'))
        if m:
            b = m.group(1); b = 'Psalm' if b == 'Psalms' else b
            d[(b, int(m.group(2)), int(m.group(3)))] = m.group(4).strip()
    return d
def load_web():
    d = {}
    for line in open(T+'eng-web_vpl.txt', encoding='utf-8'):
        m = re.match(r'^(\w+) (\d+):(\d+) (.*)$', line.rstrip('\n'))
        if m: d[(m.group(1), int(m.group(2)), int(m.group(3)))] = m.group(4).strip()
    return d
BSB = load_bsb(); WEB = load_web()
KEYS = list(BSB.keys())
def maxv(b, c): return max([v for (bb, cc, v) in BSB if bb == b and cc == c] or [0])
def parse(ref):
    m = re.match(r'^(.+?) (\d+)(?::(\d+))?(?:-(\d+)(?::(\d+))?)?$', ref)
    if not m: raise ValueError('unparseable ' + ref)
    book, c1, v1, x, v2 = m.group(1), int(m.group(2)), m.group(3), m.group(4), m.group(5)
    if v1 is None:   # whole chapters
        c2 = int(x) if x else c1
        return book, (c1, 1), (c2, maxv(book, c2))
    v1 = int(v1)
    if x is None: return book, (c1, v1), (c1, v1)
    if v2 is None: return book, (c1, v1), (c1, int(x))
    return book, (c1, v1), (int(x), int(v2))
def verses(ref):
    book, s, e = parse(ref)
    for k in [(book,)+s, (book,)+e]:
        if k not in BSB: raise ValueError(f'{ref}: {k} not found in BSB')
    i, j = KEYS.index((book,)+s), KEYS.index((book,)+e)
    if j < i: raise ValueError(ref + ': range reversed')
    return book, KEYS[i:j+1]
def all_claims():
    for b in BLOCKS:
        for lk, lv in b['levels'].items():
            n = 0
            for it in lv['items']:
                n += 1; yield b, lk, f"{b['id']}.{lk}.{n}", it, None
            for bi, br in enumerate(lv.get('deeper', [])):
                for ii, it in enumerate(br['items']):
                    yield b, lk, f"{b['id']}.{lk}.d{bi+1}.{ii+1}", it, br['label']
if __name__ == '__main__':
    errs = 0; out = []
    for b, lk, cid, (typ, text, refs, extra), branch in all_claims():
        rec = {'id': cid, 'type': typ, 'text': text, 'refs': refs, 'verses': []}
        for r in refs:
            try:
                book, ks = verses(r)
                wc = WEB_CODES[book]
                for k in ks[:40]:
                    rec['verses'].append({'ref': f'{k[0]} {k[1]}:{k[2]}', 'bsb': BSB[k], 'web': WEB.get((wc, k[1], k[2]), '<<missing in WEB>>')})
                rec.setdefault('refcheck', []).append(f'{r}: OK ({len(ks)} v)')
            except Exception as ex:
                errs += 1; rec.setdefault('refcheck', []).append(f'{r}: ERROR {ex}')
        out.append(rec)
    json.dump(out, open('/workspace/theology-v3/verify/verse_pull.json', 'w'), indent=1, ensure_ascii=False)
    for rec in out:
        for rc in rec.get('refcheck', []):
            if 'ERROR' in rc or 'missing' in json.dumps(rec['verses']): print(rec['id'], rc)
    print('claims+questions:', len(out), 'ref errors:', errs)
