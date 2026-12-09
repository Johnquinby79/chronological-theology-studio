"""Verify the Think-it-through guides and the Comprehension Check pool:
reference validation (BSB), BSB+WEB pulls, blind-check packets, programmatic absence checks."""
import json, re, sys
sys.path.insert(0, '/workspace/theology-v3/build_src')
import verify_refs as V
V.WEB_CODES.update({'Joshua': 'JOS', 'Philemon': 'PHM', 'Titus': 'TIT'})
from content_think import THINK, QUIZ
OUT = '/workspace/theology-v3/verify/'

def pull(ref):
    b, ks = V.verses(ref)
    return [{'v': f'{k[1]}:{k[2]}', 'bsb': V.BSB[k], 'web': V.WEB.get((V.WEB_CODES.get(k[0]), k[1], k[2]), '?')} for k in ks]

def think_claims():
    for g in THINK:
        for part, items in g['parts'].items():
            for i, (t, x, r, e) in enumerate(items, 1):
                yield f"{g['id']}.{part}.{i}", t, x, r, e
def quiz_claims():
    for q in QUIZ:
        yield f"{q['id']}.correct", 'says', f"Question: {q['q']} / Correct option: {q['opts'][q['ok']]}", q['correct_refs'], None
        for j, (claim, refs) in q['wrong'].items():
            yield f"{q['id']}.wrong{j}", 'wrong', f"Option stated as a claim: {claim}  (answers: {q['q']})", refs, None
        # explanation links
        for r in q['expl_refs']: pass

def main():
    errs = 0; recs = []; refs_all = set()
    for src, gen in (('think', think_claims()), ('quiz', quiz_claims())):
        for cid, t, x, r, e in gen:
            rec = {'id': cid, 'src': src, 'type': t, 'text': x, 'refs': r, 'verses': []}
            for ref in r:
                refs_all.add(ref)
                try: rec['verses'] += [{'ref': ref, **p} for p in pull(ref)]
                except Exception as ex: errs += 1; print('REF ERROR', cid, ref, ex)
            recs.append(rec)
    for q in QUIZ:
        for ref in q['expl_refs']:
            refs_all.add(ref)
            try: pull(ref)
            except Exception as ex: errs += 1; print('REF ERROR (explanation)', q['id'], ref, ex)
    json.dump(recs, open(OUT + 'think_quiz_pull.json', 'w'), indent=1, ensure_ascii=False)
    print('claims:', len(recs), '| distinct refs:', len(refs_all), '| ref errors:', errs)
    # packets for the blind pass: claim text + BSB/WEB only (no drafting notes)
    for name in ('think', 'quiz'):
        lines = []
        for rec in recs:
            if rec['src'] != name or rec['type'] in ('trad', 'q', 'tn'): continue
            lines.append(f"### {rec['id']} [{rec['type']}]\nCLAIM: {rec['text']}\nREFS: {', '.join(rec['refs'])}")
            for v in rec['verses'][:40]:
                lines.append(f"  {v['ref']} {v['v']} BSB: {v['bsb']}\n      WEB: {v['web']}")
            lines.append('')
        open(OUT + f'packet_{name}.md', 'w').write('\n'.join(lines))
if __name__ == '__main__':
    main()
    # ---- programmatic absence checks
    def txt(ref): return ' '.join(p['bsb'] + ' ' + p['web'] for p in pull(ref))
    def has(ref, w): return bool(re.search(w, txt(ref), re.I))
    print('\nABSENCE / PRESENCE CHECKS')
    print('Genesis 12:1-3 mentions Babel:', has('Genesis 12:1-3', 'Babel'))
    print('Genesis 12:1-3 contains because/reason words:', re.findall(r'because|reason|since|for ', txt('Genesis 12:1-3'), re.I))
    print('Philemon mentions Enoch:', has('Philemon 1:1-25', 'Enoch'), '| Titus mentions Enoch:', has('Titus 1:1-3:15', 'Enoch'), '| Jude 14-15 mentions Enoch:', has('Jude 1:14-15', 'Enoch'))
    print('Satan in Job 3:1-37:24:', has('Job 3:1-37:24', 'Satan'), '| Job 4:1-25:6:', has('Job 4:1-25:6', 'Satan'), '| Job 38:1-42:17:', has('Job 38:1-42:17', 'Satan'), '| Job 1:6-12:', has('Job 1:6-12', 'Satan'), '| Job 2:1-7:', has('Job 2:1-7', 'Satan'))
    print('Job 38:1-41:34 words:', {w: len(re.findall(w, txt('Job 38:1-41:34'), re.I)) for w in ('suffer', 'afflict', 'Satan', r'\bsin\b', 'sinned', 'because of', 'why', r'your (pain|trouble|calamity)')})
    for w in ('suffer', 'afflict', r'\bwhy\b'):
        for p in pull('Job 38:1-41:34'):
            if re.search(w, p['bsb'] + p['web'], re.I): print('  ', w, '->', p['v'], p['bsb'][:140])
    print('Job 38:1-41:34 mentions sea / lion / raven / Behemoth / Leviathan:', [has('Job 38:1-41:34', w) for w in ('sea', 'lion', 'raven', 'Behemoth', 'Leviathan')])
    print('Job 38:1 speaker is the LORD answering Job; Elihu named in 38:1-4:', has('Job 38:1-4', 'Elihu'), '| dream in 38:1-4:', has('Job 38:1-4', 'dream'))
    print('Job 42:7 names Elihu:', has('Job 42:7', 'Elihu'))
    print('Job 2:11-13 contains sin/curse:', has('Job 2:11-13', r'\bsin|curse'))
    print('Genesis 15:6 contains circumcis / Isaac:', has('Genesis 15:6', 'circumcis'), has('Genesis 15:6', 'Isaac'))
    print('Genesis 12:3 contains only/household:', has('Genesis 12:3', r'\bonly\b|household'))
    print('Genesis 17:10-11 contains rainbow/seventh:', has('Genesis 17:10-11', 'rainbow|seventh'))
    print('Genesis 9:12-17 contains stone/circumcis:', has('Genesis 9:12-17', 'stone|circumcis'))
    print('Genesis 22:11-13 contains Sarah/lamb:', has('Genesis 22:11-13', 'Sarah|lamb'))
    print('Genesis 32:24-28 contains Abraham/Isaac:', has('Genesis 32:24-28', 'Abraham|Isaac'))
    print('Genesis 50:19-21 contains revenge/repay:', has('Genesis 50:19-21', 'repay|revenge|vengeance'))
    print('Genesis 4:9 contains Nod/forgive/mercy:', has('Genesis 4:9', 'Nod|forgiv|mercy'))
    print('Genesis 11:3-9 contains flood/command:', has('Genesis 11:3-9', 'flood|commanded'))
    print('Genesis 3:12-13 both contain "ate":', has('Genesis 3:12', r'\bate\b'), has('Genesis 3:13', r'\bate\b'))
    print('Genesis 2:16-17 contains "tree of life":', has('Genesis 2:16-17', 'tree of life'), '| Genesis 2:9 contains tree of life:', has('Genesis 2:9', 'tree of life'))
    print('Genesis 1:9-13 contains humankind/man:', has('Genesis 1:9-13', r'\bman\b|humankind|image'), '| 2:2-3 contains create man:', has('Genesis 2:2-3', r'\bman\b'))
    print('Job 3:1 curse day of birth:', txt('Job 3:1')[:120])

def tn_checks():
    from translation_scan import KJV, ASV, YLT, WEB, HEB
    from nlt_fetch import load
    nlt = load(); out = []
    def w(k): return {'KJV': KJV[k], 'ASV': ASV[k], 'YLT': YLT[k], 'WEB': WEB[k]}
    k = ('GEN', 12, 2); ws = w(k); ws['BSB'] = V.BSB[('Genesis', 12, 2)]
    out.append(('Gen 12:2 NLT adds "others"', 'others' in nlt['Genesis 12:2'].lower(), {n: ('others' not in t.lower()) for n, t in ws.items()}, 1293 in [n for n, _ in HEB[k]]))
    k = ('GEN', 18, 19); ws = w(k)
    out.append(('Gen 18:19 yada', 'singled him out' in nlt['Genesis 18:19'], {'KJV know him': 'I know him' in ws['KJV'], 'ASV known': 'have known him' in ws['ASV'], 'YLT known': 'have known him' in ws['YLT'], 'WEB known': 'have known him' in ws['WEB'], 'BSB chosen': 'have chosen him' in V.BSB[('Genesis', 18, 19)]}, 3045 in [n for n, _ in HEB[k]]))
    k = ('JOB', 42, 6)
    out.append(('Job 42:6 object', 'everything I said' in nlt['Job 42:6'], {'KJV [myself]': '[myself]' in KJV[k], 'ASV [myself]': '[myself]' in ASV[k], 'YLT [it]': '[it]' in YLT[k], 'WEB myself': 'myself' in WEB[k], 'BSB myself': 'myself' in V.BSB[('Job', 42, 6)]}, 3988 in [n for n, _ in HEB[k]]))
    return out
if __name__ == '__main__':
    print('\nTRANSLATION NOTE CHECKS')
    for r in tn_checks(): print(r)
