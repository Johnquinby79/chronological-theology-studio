"""Append the 'Think it through' and 'Comprehension Check' sections to verify/era-1-log.md (idempotent)."""
import json, re, sys
sys.path.insert(0, '/workspace/theology-v3/build_src')
from content_think import THINK, QUIZ
LOG = '/workspace/theology-v3/verify/era-1-log.md'
pull = {r['id']: r for r in json.load(open('/workspace/theology-v3/verify/think_quiz_pull.json'))}
cand = json.load(open('/workspace/theology-v3/verify/translation_candidates_think.json'))
nlt_n = len(json.load(open('/workspace/theology-v3/nlt_cache/nlt_verses.json')))

REWRITTEN = {
 'era-1-t0.says.4': 'First pass PARTIAL: Genesis 26:4 and 28:14 alone do not show who is addressed. Refs widened to 26:2–4 and 28:13–14; wording unchanged.',
 'era-1-t0.says.5': 'First pass PARTIAL: BSB reads “chosen” but WEB reads “known” in 18:19. Narrowed to what both say (the purpose clause) and the “chosen/known” difference moved to a translation note.',
 'era-1-t0.traditions.3': 'First pass PARTIAL: the quoted phrase was longer than the words Rashi comments on. Narrowed to “and in you shall be blessed.”',
 'era-1-t1.says.2': 'First pass PARTIAL: Behemoth (40:15) is a description, not a question. “Questions” changed to “speeches turn to.”',
 'era-1-t1.tension.3': 'First pass PARTIAL: speaker ambiguity in 2:3. Now states that the LORD tells Satan that he (Satan) incited the LORD against Job.',
 'era-1-t1.traditions.1': 'First pass PARTIAL: wording went beyond what the Talmud text records. Narrowed to what it records.',
 'era-1-t1.open.4': 'NLT wording corrected after the per-verse NLT check (“I take back everything I said”).',
 'qz13.wrong2': 'First pass: the original third option (“while Elihu is still speaking”) was weakly contradicted. Replaced with an option contradicted by Job 42:7 and 42:10.',
}
out = []
w = out.append
w('\n## Think it through (Era 1 guides)\n')
w('Two guides, one under each Era 1 reflection question. Source of truth: `tools/content_think.py`. Each guide has five parts: what the text says; the tension; how traditions have approached it; what the text leaves open; a next step. The card opens with the one-line framing: “These questions are for reflection. Many have no single agreed answer; the guides show what Scripture says, where it’s silent, and how traditions have read it, so you can think it through yourself.”\n')
claims = [pull[k] for k in pull if pull[k]['src'] == 'think' and pull[k]['type'] != 'q']
nq = sum(1 for k in pull if pull[k]['src'] == 'think' and pull[k]['type'] == 'q')
rw = [c for c in claims if c['id'] in REWRITTEN]
w('### Summary\n')
w(f'- Questions guided: **2** (the only Era 1 reflection questions). Other eras unchanged; they show “Think-it-through guides for this era are coming later.”')
w(f'- Factual statements checked: **{len(claims)}** (19 scripture statements, 6 “silent” statements, 7 tradition statements, 3 translation notes). Plus {nq} next-step questions (questions, not claims).')
w(f'- Supported/confirmed as first drafted: **{len(claims)-len(rw)}**')
w(f'- Rewritten more narrowly after the blind check, then rechecked: **{len(rw)}**')
w('- Cut entirely: **0** statements in the final guides. Candidate content dropped before inclusion: the Protestant tradition entries (no official source could be fetched and confirmed; see “Thin coverage”), a Genesis 12:3 reflexive/passive translation note (fails criterion (b): needs Hebrew grammar beyond lexicon data), and a Job 27:6 conscience/innocence note (no fuller lexicon).')
w('- Remaining with a non-supported verdict: **0**\n')
w('Process: (1) every reference validated against the BSB (no ref errors); (2) BSB and WEB text pulled for every cited verse; (3) a blind pass reading each statement against only the pulled text (this is a separate blind read by the same agent, not a different model or a human scholar); (4) programmatic absence/presence checks for every “the text does not say” statement; (5) a programmatic check that every phrase in quotation marks appears in the BSB or WEB text of the cited verses (65 statements checked; 4 quiz explanations were corrected, see below); (6) tradition statements checked against the fetched official source page.\n')
w('### Audit of the existing questions (embedded claims)\n')
w('| # | Original | Reworded | Why |\n|---|---|---|---|')
for i, g in enumerate(THINK, 1):
    w(f"| {i} | {g['orig']} | {g['q']} | {g['audit']} |")
w('\n### Statements\n')
w('| ID | Type | Statement | Scripture | Verdict | Note |\n|---|---|---|---|---|---|')
for c in claims:
    v = 'REWRITTEN (rechecked)' if c['id'] in REWRITTEN else ('CONFIRMED' if c['type'] in ('trad', 'tn') else 'SUPPORTED')
    w(f"| {c['id']} | {c['type']} | {c['text']} | {', '.join(c['refs'])} | {v} | {REWRITTEN.get(c['id'], '')} |")
w('\n### Tradition sources\n')
srcs = {}
for g in THINK:
    for it in g['parts'].get('traditions', []):
        e = it[3]; srcs.setdefault((e['tradition'], e['src']['label'], e['src']['url']), 0); srcs[(e['tradition'], e['src']['label'], e['src']['url'])] += 1
w('| Tradition | Source | URL | Statements |\n|---|---|---|---|')
for (t, l, u), n in srcs.items(): w(f'| {t} | {l} | {u} | {n} |')
w('\n**Thin coverage.** No Protestant source could be fetched and confirmed for either guide (umc.org, goarch.org and Sefaria Chinuch pages returned errors or blocks during the check, and unconfirmed claims were dropped, not paraphrased from memory). The Orthodox entry on Job is a reading record (which passages are read on Holy Thursday), not a doctrinal statement, and is labeled that way. Evangelical/Reformed and Wesleyan/Arminian voices should be added from their official materials in a later pass.\n')
w('### Translation-sensitivity check for the new passages\n')
w(f"Scanned {cand['verses_scanned']} cited Genesis and Job verses against KJV, ASV, YLT, BSB, WEB and OSHB Hebrew with Strong’s numbers: {len(cand['flags'])} term flags, {len(cand['archaic'])} archaic-word hits, and {len(cand['manual'])} manual review items ({', '.join(cand['manual'])}). NLT text was fetched only for flagged verses and manual items.\n")
w('- **KEPT (3 notes):** Genesis 12:2 (NLT adds “to others”; no such word in the Hebrew or in KJV, ASV, YLT, WEB, BSB); Genesis 18:19 (Hebrew yada, “know”: KJV “know,” ASV/YLT/WEB “have known,” BSB “chosen,” NLT “singled out”); Job 42:6 (the verb has no stated object: bracketed “myself” in KJV/ASV, “it” in YLT, “myself” in BSB/WEB, NLT “I take back everything I said”). Each criterion check is scripted in `tools/verify_think.py` (`tn_checks`).')
w('- **DROPPED:** every other flag. Terms such as seed/offspring (zera), life (nephesh), meat, let, and prevent are already covered by published notes TN-1 to TN-12 in the Go Deeper layer, or are idioms where NLT and the literal versions agree in sense (for example Genesis 12:2 “name great” / “famous”, within the range of Strong’s H8034). Genesis 12:3 reflexive/passive reading: dropped (needs grammar beyond lexicon data).')
w(f'- **Disclosure:** the first candidate scan over-fetched NLT text (81 extra verses from absence-check ranges before the scan was restricted to cited verses). The local NLT cache now holds {nlt_n} verses (Genesis 205, Job 161). It is a working cache used only to compare wording; it is not committed to the repository, and the site never reproduces NLT text beyond short quoted phrases in notes.\n')

w('\n## Comprehension Check (Era 1 question pool)\n')
w('Replaces the two original Era 1 questions with a pool of **20**, shown two at a time. Source of truth: `tools/content_think.py` (`QUIZ`). Every question has one answer that can be checked against the cited Scripture. No question asks which interpretation is correct. Progress is stored in the existing state (`quizAnswers` keys `era-1-q100`–`era-1-q119`, plus `quizBatch`), so it survives reload, export and import.\n')
w('### Sizing rule\n')
w('Pool size = about one question per 5 canonical chapters in the era, plus one question for each pivotal extra-canonical or cross-referenced item, minimum 6 and maximum about 20. Era 1 has 92 canonical chapters (Genesis 50 + Job 42), giving 18, plus 2 on the Enoch material (qz07: Jude’s citation of 1 Enoch; qz08: Enoch in Genesis 5) = **20**, at the cap. Allocation by reading block (6 / 1 / 1 / 6 / 6) weights Genesis 1–11 for its pivotal events and Job for its single narrative arc; this allocation is a judgment, not a formula.\n')
w('### Audit of the two original questions\n')
w('| # | Original question | Decision | Why |\n|---|---|---|---|')
w('| 1 | How does Genesis 1–2 differ most sharply from Ancient Near Eastern myths like the Babylonian Enuma Elish? | CUT | Its correct answer relied on unsourced claims about another culture’s myths and an interpretive “democratizes” claim. A question about a different text cannot be checked against the cited verses. |')
w('| 2 | The 1 Enoch dating/vocabulary question | REPLACED by qz07 | The date range and the vocabulary links to 2 Peter and Daniel are contested or unsourced, so they were cut. qz07 keeps only the checkable part: Jude 14–15 quotes Enoch (and neither Philemon nor Titus does). |\n')
w('### Questions\n')
qrew = 0
w('| ID | Block | Question | Correct answer | Scripture (answer) | Wrong options and refuting Scripture | Verdict |\n|---|---|---|---|---|---|---|')
for q in QUIZ:
    wr = '; '.join(f"“{claim}” ← {', '.join(refs)}" for claim, refs in q['wrong'].values())
    v = 'REWRITTEN (rechecked)' if f"{q['id']}.wrong2" in REWRITTEN and q['id'] == 'qz13' else 'SUPPORTED'
    w(f"| {q['id']} | {q['block']} | {q['q']} | {q['opts'][q['ok']]} | {', '.join(q['correct_refs'])} | {wr} | {v} |")
w('')
w('### Summary\n')
w('- Questions in the pool: **20** (shown 2 at a time; 10 batches).')
w('- Claims checked: **60** (20 correct answers + 40 wrong options, each a stated claim checked against BSB and WEB), plus 20 explanations.')
w('- Supported as first drafted: **59**. Rewritten and rechecked: **1** (qz13 option C). Cut: **0** of the 20 pool questions; 2 original questions were removed (see audit).')
w('- Explanations: all 20 phrase-checked against the BSB/WEB text. 4 quoted phrases were corrected to match the text exactly (qz04, qz16, qz17, qz20).')
w('- Tradition-view questions: **0** (none included, so no tradition sourcing was needed).')
w('- Weakest wrong options (judged acceptable because the text names a different answer explicitly): qz05 “pillar of stones,” qz17 “rainbow” and “seventh day.”')
w('- Extra-canonical: qz07 is labeled as a question about a New Testament citation of 1 Enoch; the Enoch quotation is attributed to the R. H. Charles (1917) translation, https://sacred-texts.com/bib/boe/boe004.htm.\n')
txt = open(LOG, encoding='utf-8').read()
i = txt.find('\n## Think it through (Era 1 guides)')
if i >= 0: txt = txt[:i]
open(LOG, 'w', encoding='utf-8').write(txt.rstrip('\n') + '\n' + '\n'.join(out))
print('log written', len('\n'.join(out)))
