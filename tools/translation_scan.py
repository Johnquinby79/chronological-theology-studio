"""Translation-sensitivity scan for Era 1 (Genesis 1-50, Job 1-42).
Step 1: every verse -> Hebrew lemmas (OSHB/WLC, Strong's numbers).
Step 2: watch-list lemma present AND >=2 of KJV/ASV/YLT use the literal gloss -> flag.
Step 3: (limited) fetch NLT only for flagged verses cited in the sample (+ first 3 per term otherwise); candidate if NLT lacks the gloss.
Step 4: archaic-English scan of KJV for words whose meaning changed."""
import re, json, sys, collections
sys.path.insert(0, '/workspace/theology-v3/build_src')
T = '/workspace/theology-v3/texts/'
def vpl(fn):
    d = {}
    for line in open(T + fn, encoding='utf-8'):
        m = re.match(r'^(\w+) (\d+):(\d+) (.*)$', line.rstrip('\n'))
        if m: d[(m.group(1), int(m.group(2)), int(m.group(3)))] = m.group(4)
    return d
KJV, ASV, YLT, WEB = vpl('eng-kjv2006_vpl.txt'), vpl('eng-asv_vpl.txt'), vpl('engylt_vpl.txt'), vpl('eng-web_vpl.txt')
from verify_refs import BSB
CODE = {'Gen': 'GEN', 'Job': 'JOB'}; NAME = {'GEN': 'Genesis', 'JOB': 'Job'}
def oshb(book):
    s = open(T + f'oshb/{book}.xml', encoding='utf-8').read()
    out = {}
    for vm in re.finditer(r'<verse osisID="\w+\.(\d+)\.(\d+)">(.*?)</verse>', s, re.S):
        lem = []
        for w in re.finditer(r'<w lemma="([^"]+)"[^>]*>([^<]*)</w>', vm.group(3)):
            for part in w.group(1).split('/'):
                n = re.match(r'(\d+)', part.strip())
                if n: lem.append((int(n.group(1)), w.group(2)))
        c, v = int(vm.group(1)), int(vm.group(2))
        # Hebrew (WLC) -> English versification
        if book == 'Gen' and c == 32: c, v = (31, 55) if v == 1 else (32, v - 1)
        if book == 'Job' and c == 40 and v >= 25: c, v = 41, v - 24
        elif book == 'Job' and c == 41: c, v = 41, v + 8
        out[(CODE[book], c, v)] = lem
    return out
HEB = {**oshb('Gen'), **oshb('Job')}
WATCH = {
  2233: ('seed (zera)', r'\bseed'),
  3045: ('know (yada)', r'\bkn[eo]w'),
  3820: ('heart (lev)', r'\bheart'),
  3824: ('heart (levav)', r'\bheart'),
  5315: ('soul / life (nephesh)', r'\bsoul'),
  7307: ('spirit / wind / breath (ruach)', r'\bspirit|\bwind|\bbreath'),
  2617: ('steadfast love (chesed)', r'kindness|mercy'),
  5828: ('helper (ezer)', r'\bhelp'),
  6666: ('righteousness (tsedaqah)', r'righteous'),
  7854: ('the accuser / adversary (satan)', r'Satan|adversary'),
  5254: ('test (nasah)', r'tempt|prove|tried|try'),
  8549: ('blameless / whole (tamim)', r'perfect|blameless|upright'),
}
flags = []
for k, lem in HEB.items():
    nums = {n for n, _ in lem}
    for n, (label, rx) in WATCH.items():
        if n not in nums: continue
        wit = [nm for nm, src in (('KJV', KJV), ('ASV', ASV), ('YLT', YLT)) if re.search(rx, src.get(k, ''), re.I)]
        if len(wit) >= 2:
            flags.append({'ref': f'{NAME[k[0]]} {k[1]}:{k[2]}', 'strongs': f'H{n}', 'term': label, 'rx': rx, 'witnesses': wit})
# sons of God idiom
for k, lem in HEB.items():
    nums = [n for n, _ in lem]
    if 1121 in nums and 430 in nums:
        wit = [nm for nm, src in (('KJV', KJV), ('ASV', ASV), ('YLT', YLT)) if re.search(r'sons of God', src.get(k, ''), re.I)]
        if len(wit) >= 2:
            flags.append({'ref': f'{NAME[k[0]]} {k[1]}:{k[2]}', 'strongs': 'H1121+H430', 'term': 'sons of God (bene ha-elohim)', 'rx': r'sons of God', 'witnesses': wit})
ARCHAIC = {r'\breplenish': 'replenish = fill (not refill)', r'\bmeat\b': 'meat = food in general', r'\bsuffered?\b': 'suffer = allow',
  r'\bprevent': 'prevent = go before / meet', r'\blet\b(?! us| me| him| them| it| the| my| your| her| there| no)': 'let = hinder (check case by case)',
  r'\bconversation': 'conversation = conduct', r'\btempt': 'tempt = test', r'\bcunning\b': 'cunning = skilful', r'\bwot\b|\bwist\b': 'wot/wist = know/knew',
  r'\bpeculiar': 'peculiar = one’s own possession', r'\bquick\b': 'quick = alive', r'\bcharger\b': 'charger = platter', r'\bcarriage': 'carriage = baggage'}
arch = []
for k, t in KJV.items():
    if k[0] not in ('GEN', 'JOB'): continue
    for rx, note in ARCHAIC.items():
        if re.search(rx, t, re.I): arch.append({'ref': f'{NAME[k[0]]} {k[1]}:{k[2]}', 'word': note, 'kjv': t})
if __name__ == '__main__':
  json.dump({'flags': flags, 'archaic': arch}, open('/workspace/theology-v3/verify/translation_flags.json', 'w'), indent=1, ensure_ascii=False)
  print('verses scanned:', len(HEB))
  print('flags:', len(flags), collections.Counter(f['term'] for f in flags))
  print('archaic hits:', len(arch), collections.Counter(a['word'] for a in arch))
