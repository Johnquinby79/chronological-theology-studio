"""Translation-sensitivity scan for the Think-it-through guides and the Comprehension Check.
Cited Genesis/Job verses -> existing OSHB flags + archaic hits; NLT fetched ONLY for flagged verses and manual candidates."""
import json, re, sys
sys.path.insert(0, '/workspace/theology-v3/build_src')
import verify_refs as V
from content_think import THINK, QUIZ
from nlt_fetch import fetch, load
from translation_scan import KJV, ASV, YLT, WEB
F = json.load(open('/workspace/theology-v3/verify/translation_flags.json'))
refs = set()
for g in THINK:
    for items in g['parts'].values():
        for t, x, r, e in items: refs.update(r)
for q in QUIZ:
    refs.update(q['correct_refs']); refs.update(q['expl_refs'])
    for c, r in q['wrong'].values(): refs.update(r)
verse_keys = set()
for r in refs:
    if r.split(' ')[0] in ('Genesis', 'Job'):
        b, ks = V.verses(r)
        if len(ks) > 12: continue          # long ranges are used only for absence checks, not for claims about wording
        for k in ks: verse_keys.add(f'{k[0]} {k[1]}:{k[2]}')
flags = [f for f in F['flags'] if f['ref'] in verse_keys]
arch = [a for a in F['archaic'] if a['ref'] in verse_keys]
manual = ['Genesis 18:19', 'Job 42:6', 'Genesis 12:3', 'Genesis 12:2']
need = sorted({f['ref'] for f in flags} | set(manual))
before = len(load())
cache = load(); need = [r for r in need if r in cache or r in manual]; nlt = fetch(need)
print('cited Gen/Job verses scanned:', len(verse_keys), '| term flags on them:', len(flags), '| archaic hits:', len(arch), '| NLT verses newly fetched:', len(load()) - before, '| NLT cache total:', len(load()))
out = {'verses_scanned': len(verse_keys), 'flags': flags, 'archaic': arch, 'manual': manual, 'nlt': nlt}
json.dump(out, open('/workspace/theology-v3/verify/translation_candidates_think.json', 'w'), indent=1, ensure_ascii=False)
def show(ref):
    b, cv = ref.rsplit(' ', 1); c, v = map(int, cv.split(':')); code = 'GEN' if b == 'Genesis' else 'JOB'; k = (code, c, v)
    print(f'--- {ref}\n NLT: {nlt.get(ref, "")}\n KJV: {KJV[k]}\n ASV: {ASV[k]}\n YLT: {YLT[k]}\n WEB: {WEB[k]}\n BSB: {V.BSB[(b, c, v)]}')
for f in flags: print('FLAG', f['ref'], f['strongs'], f['term'], f['witnesses'])
for a in arch: print('ARCHAIC', a['ref'], a['word'], '|', a['kjv'][:100])
for r in need: show(r)
