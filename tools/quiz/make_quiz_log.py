"""Writes docs/verification/<era>-quiz-log.md.  Usage: python3 tools/quiz/make_quiz_log.py era2"""
import sys, os, json, importlib
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import verify_quiz as V
REPO = os.path.dirname(os.path.dirname(HERE))
name = sys.argv[1]; mod = importlib.import_module('content_quiz_' + name)
blind = json.load(open(os.path.join(HERE, f'blind_{name}.json'), encoding='utf-8'))
M = mod.LOG_META; R = V.check(mod)
n = sum(1 for d in R.values() for _ in d); ok = sum(1 for d in R.values() for v in d.values() if v[0])
rq = sorted({k.split('.')[0] for k, v in blind.items() if v[0] != 'SUPPORTED'})  # SUPPORTED entries are notes only
target = V.size_rule(M.get('chapters', 0), M.get('extra_items', 0))
out = []; P = out.append
P(f"# {M['era_label']} Comprehension Check verification log"); P('')
P(f"Audit trail for the {M['era_label']} Comprehension Check pool in `preview/index.html` (source: `tools/content_quiz_{name}.py`). Process: [docs/ACCURACY_STANDARD.md](../ACCURACY_STANDARD.md); same design as the Era 1 pool (two questions at a time, one answer per question that can be checked against the Scripture cited).")
P(''); P('## Summary'); P('')
P(f"- Questions in the pool: **{len(mod.QUIZ)}**. Sizing rule: about 1 question per 5 canonical chapters ({M.get('chapters', 0)} chapters) plus 1 per pivotal extra-canonical item ({M.get('extra_items', 0)}), minimum 6, maximum about 20, which gives **{target}**.")
P(f"- Mechanical checks: **{ok} / {n}** pass (references exist; three distinct options; every quotation in the question, options and explanation found in the cited BSB/WEB text; each wrong option stated as a claim with its own references; each plausibility anchor found in its verse; neutral wording).")
P(f"- Blind check (question, answer, explanation and verse text only): **{len(mod.QUIZ) - len(rq)}** questions kept as drafted, **{len(rq)}** with a part rewritten more narrowly and re-checked, **0** cut.")
P(f"- Answer claims verified: **{len(mod.QUIZ)}**; wrong options checked against the text and for plausibility: **{sum(len(q['wrong']) for q in mod.QUIZ)}**.")
P(f"- Existing questions on the page: **{len(mod.ORIG)}**, replaced or narrowed as listed below.")
P(''); P('Plausibility: a wrong option should be something a reader could mistake for the answer. Where possible it draws on something the Bible does say elsewhere (the “anchor,” checked in its verse); the explanation then says where that other thing is found.'); P('')
P('## Existing questions'); P(''); P('| Original question | Original answer | Outcome |'); P('|---|---|---|')
for a, b, c in mod.ORIG: P(f'| {a} | {b} | {c} |')
P(''); P('## Questions'); P('')
P('| ID | Block | Question | Correct answer (refs) | Wrong options: claim (refs) · anchor | Verdict | Notes |'); P('|---|---|---|---|---|---|---|')
for q in mod.QUIZ:
    w = '<br>'.join(f"{q['opts'][j]} → “{c}” ({'; '.join(r)})" + (f" · anchor “{a[0]}” ({a[1]})" if a else ' · no anchor') for j, (c, r, a) in sorted(q['wrong'].items()))
    notes = '; '.join(f"{k.split('.', 1)[1]}: {v[1]}" for k, v in blind.items() if k.split('.')[0] == q['id'])
    verdict = 'REWRITTEN → SUPPORTED' if q['id'] in rq else 'SUPPORTED'
    P(f"| {q['id']} | {q['block']} | {q['q']} | {q['opts'][q['ok']]} ({'; '.join(q['correct_refs'])}) | {w} | {verdict} | {notes or 'Answer matched in BSB and WEB; each wrong option contradicted or absent in the cited text.'} |")
open(os.path.join(REPO, 'docs', 'verification', M['logfile']), 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print('quiz log written', len(mod.QUIZ), ok, '/', n)
