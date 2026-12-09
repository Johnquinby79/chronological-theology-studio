import re, sys
sys.path.insert(0, '/workspace/theology-v3/build_src')
import verify_refs as V
V.WEB_CODES.update({'Joshua': 'JOS', 'Philemon': 'PHM', 'Titus': 'TIT'})
from content_think import THINK, QUIZ
def norm(t): return re.sub(r'[^a-z0-9 ]', '', re.sub(r'[’‘]', "'", t.lower()).replace('—', ' ').replace('-', ' ')).split()
def text(refs):
    out = []
    for r in refs:
        b, ks = V.verses(r)
        for k in ks: out += [V.BSB[k], V.WEB.get((V.WEB_CODES.get(k[0]), k[1], k[2]), '')]
    return ' '.join(out)
def check(label, s, refs):
    bad = []
    for q in re.findall(r'“([^”]+)”', s):
        qn = ' '.join(norm(q.replace('…', ' ')))
        if len(qn.split()) < 2: continue
        hay = ' '.join(norm(text(refs)))
        if qn not in hay: bad.append(q)
    return bad
n = 0
for g in THINK:
    for part, items in g['parts'].items():
        for i, (t, x, r, e) in enumerate(items, 1):
            if t in ('trad', 'tn', 'q'): continue
            n += 1
            b = check(f"{g['id']}.{part}.{i}", x, r)
            if b: print('QUOTE NOT IN BSB/WEB:', g['id'], part, i, b)
for q in QUIZ:
    for lbl, s in (('q', q['q']), ('expl', q['expl'])):
        n += 1
        b = check(q['id'], s, q['expl_refs'] + q['correct_refs'] + [r for _, rr in q['wrong'].values() for r in rr] if lbl == 'expl' else q['correct_refs'])
        if b: print('QUOTE NOT IN BSB/WEB:', q['id'], lbl, b)
    for o in q['opts']:
        b = check(q['id'], o, q['correct_refs'] + [r for _, rr in q['wrong'].values() for r in rr])
        if b: print('QUOTE NOT IN BSB/WEB (option):', q['id'], b)
print('statements quote-checked:', n)
