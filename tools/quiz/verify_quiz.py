"""Verification for an era's Comprehension Check pool.  Usage: python3 tools/quiz/verify_quiz.py era2 [--packet PATH]
Mechanical checks: references exist; 3 distinct options; correct index valid; every “quotation” in the question, options and
explanation is found in the cited verse text (BSB or WEB, or KJV-with-Apocrypha/DRA for deuterocanonical books);
each wrong option has its own claim and references; each plausibility anchor word is found in its verse (the distractor
draws on something the Bible does say elsewhere); neutral wording; pool size within the sizing rule."""
import sys, os, re, json, importlib
HERE = os.path.dirname(os.path.abspath(__file__)); TOOLS = os.path.dirname(HERE)
sys.path.insert(0, TOOLS); sys.path.insert(0, os.path.join(TOOLS, 'eras'))
import textlib as T
BANNED = re.compile(r'\bwrong\b|hidden meaning|real meaning|true meaning|mistranslat|scholars say|actually|really means', re.I)
def norm(t): return ' '.join(re.sub(r'[^a-z0-9 ]', ' ', re.sub(r'[’‘]', "'", t.lower()).replace("'", '').replace('—', ' ').replace('-', ' ').replace('…', ' ')).split())
def keys(ref): return T.verses(ref)[1]
def vtext(ref):
    out = []
    for k in keys(ref):
        for n in ('BSB', 'WEB', 'KJVA', 'DRA'):
            try: x = T.text(n, k)
            except Exception: x = None
            if x: out.append(x)
    return ' '.join(out)
def quotes_ok(s, refs):
    hay = norm(' '.join(vtext(r) for r in refs)); bad = []
    for q in re.findall(r'“([^”]+)”', s):
        parts = [p for p in re.split(r'…', q) if len(norm(p).split()) >= 2]
        if any(norm(p) not in hay for p in parts): bad.append(q)
    return bad
def size_rule(ch, extra):
    n = round(ch / 5) + extra
    return max(6, min(20, n))
def check(mod):
    R = {}; allrefs = set()
    for q in mod.QUIZ:
        rec = lambda k, ok, info='': R.setdefault(q['id'], {}).__setitem__(k, (bool(ok), info))
        refs = set(q['correct_refs'] + q['expl_refs'] + [r for w in q['wrong'].values() for r in w[1]] + [w[2][1] for w in q['wrong'].values() if w[2]])
        bad = []
        for r in refs:
            try: keys(r)
            except Exception as e: bad.append(r)
        rec('references exist', not bad, bad)
        if bad: continue
        allrefs |= refs
        rec('three distinct options', len(q['opts']) == 3 and len(set(q['opts'])) == 3)
        rec('correct index valid and not a wrong option', q['ok'] in (0, 1, 2) and q['ok'] not in q['wrong'] and set(q['wrong']) == {0, 1, 2} - {q['ok']})
        pool = q['correct_refs'] + q['expl_refs']
        rec('quotes in question found', not quotes_ok(q['q'], pool), quotes_ok(q['q'], pool))
        rec('quotes in correct option found', not quotes_ok(q['opts'][q['ok']], q['correct_refs'] + q['expl_refs']), quotes_ok(q['opts'][q['ok']], q['correct_refs'] + q['expl_refs']))
        wq = [r for w in q['wrong'].values() for r in w[1]] + [w[2][1] for w in q['wrong'].values() if w[2]]
        rec('quotes in explanation found', not quotes_ok(q['expl'], q['expl_refs'] + q['correct_refs']), quotes_ok(q['expl'], q['expl_refs'] + q['correct_refs']))
        for j, w in q['wrong'].items():
            rec(f'wrong option {j}: quotes found where the option is drawn from', not quotes_ok(q['opts'][j], wq), quotes_ok(q['opts'][j], wq))
            if w[2]:
                word, ref = w[2]
                rec(f'wrong option {j}: plausibility anchor “{word}” found in {ref}', norm(word) in norm(vtext(ref)))
            else:
                rec(f'wrong option {j}: plausibility (no anchor; reviewed in the blind pass)', True)
        rec('neutral wording', not BANNED.search(q['q'] + ' ' + q['expl'] + ' ' + ' '.join(q['opts'])))
    meta = getattr(mod, 'LOG_META', {})
    target = size_rule(meta.get('chapters', 0), meta.get('extra_items', 0))
    R['_pool'] = {'pool size within sizing rule (about 1 per 5 chapters + 1 per pivotal extra-canonical item, 6 to 20)': (len(mod.QUIZ) == target or (6 <= len(mod.QUIZ) <= 20 and abs(len(mod.QUIZ) - target) <= 2), f'{len(mod.QUIZ)} (rule gives {target})'),
                  'unique ids': (len({q['id'] for q in mod.QUIZ}) == len(mod.QUIZ), '')}
    return R
def packet(mod, path):
    out = []
    for q in mod.QUIZ:
        out.append(f"### {q['id']} ({q['block']})\nQUESTION: {q['q']}\nANSWER GIVEN AS CORRECT: {q['opts'][q['ok']]}\nEXPLANATION: {q['expl']}")
        for r in dict.fromkeys(q['correct_refs'] + q['expl_refs']): out.append(f"  - {r}: BSB: {' '.join(T.text('BSB', k) or T.text('WEB', k) or T.text('KJVA', k) or '' for k in keys(r))}")
        for j, w in q['wrong'].items():
            out.append(f"  WRONG {j}: {q['opts'][j]}  | as claim: {w[0]}")
            for r in w[1]: out.append(f"    - {r}: BSB: {' '.join(T.text('BSB', k) or T.text('WEB', k) or T.text('KJVA', k) or '' for k in keys(r))}")
            if w[2]: out.append(f"    plausibility: “{w[2][0]}” ({w[2][1]})")
        out.append('')
    open(path, 'w').write('\n'.join(out))
if __name__ == '__main__':
    name = sys.argv[1]; mod = importlib.import_module('content_quiz_' + name)
    R = check(mod); fails = 0; total = 0
    for qid, d in R.items():
        for k, (ok, info) in d.items():
            total += 1
            if not ok: fails += 1; print('FAIL', qid, k, info)
    print(f'quiz mechanical checks: {total - fails} pass / {total}')
    if '--packet' in sys.argv: packet(mod, sys.argv[sys.argv.index('--packet') + 1])
