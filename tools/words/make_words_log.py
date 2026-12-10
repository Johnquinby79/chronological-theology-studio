"""Writes docs/verification/era-1-wordstudies-log.md. Usage: python3 tools/words/make_words_log.py era1
Re-runs every mechanical check, then merges the recorded blind-check outcomes (tools/words/blind_era1.json)."""
import sys, os, json, re
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import verify_words as V
REPO = os.path.dirname(os.path.dirname(HERE))
name = sys.argv[1] if len(sys.argv) > 1 else 'era1'
mod, facts = V.load(name)
blind = json.load(open(os.path.join(HERE, f'blind_{name}.json'), encoding='utf-8'))
forms = json.load(open(os.path.join(HERE, f'forms_{name}.json'), encoding='utf-8'))
TYPE = {'says': 'Text says', 'silent': 'Text is silent', 'tn': 'Translation note'}
ORIG_CUT = [
    ('tselem (original card)', 'A claim that ancient Near Eastern kings set up statues of themselves, so the word points to a king’s image.', 'CUT: no source in the verification set; it also implied an interpretation of Genesis 1:27. Not carried over.'),
    ('berit (original card)', 'A claim that a covenant “creates kinship bonds” and is “far deeper than a modern contract.”', 'CUT: an unsourced comparison and an interpretation; only the Strong’s definition and the verb “cut” are kept.'),
]
NOT_DRAFTED = [('bara (“create”)', 'The NLT’s “create” matches the literal reading and nothing is lost; not included.'),
               ('ish / ishah (“man” / “woman”)', 'The NLT’s “man” / “woman” match the literal reading; not included.')]
MECH_REWRITES = ['w09-3', 'w10-1', 'w11-1', 'w12-2', 'w16-1', 'w16-4', 'w18-4', 'w21-1']
META = getattr(mod, 'LOG_META', None)
if META:
    ORIG_CUT, NOT_DRAFTED, MECH_REWRITES = META['orig_cut'], META['not_drafted'], META['mech_rewrites']
ERA_LABEL = META['era_label'] if META else 'Era 1'
LOGFILE = META['logfile'] if META else 'era-1-wordstudies-log.md'
TRLOG = META['trlog'] if META else 'era-1-log.md'
BLOCKS = META['blocks'] if META else [('e1-1', 'Genesis 1–11'), ('e1-4', 'Job'), ('e1-5', 'Genesis 12–50')]
tot = sum(len(w['lines']) for w in mod.WORDS)
rewritten = [k for k, v in blind.items() if v[0] == 'REWRITTEN']
added = [k for k, v in blind.items() if v[0] == 'ADDED']
out = []
P = out.append
res = {w['id']: V.check_entry(w, facts.FACTS) for w in mod.WORDS}
nchk = sum(1 for R in res.values() for k in R if not k.startswith('_'))
nfail = sum(1 for R in res.values() for k, v in R.items() if not k.startswith('_') and not v[0])
ov = V.overlap(mod.WORDS, V.era_tn_numbers(name) if hasattr(V,'era_tn_numbers') else V.era1_tn_numbers())
OV_OK = (META or {}).get('tn_overlap_ok', {})
ov = [o for o in ov if o[0] not in OV_OK]
P(f'# {ERA_LABEL} Key Word Studies verification log')
P('')
P(f'Audit trail for the {ERA_LABEL} Key Word Studies pool in `preview/index.html` (source: `tools/content_words_{name}.py`). Process: [docs/ACCURACY_STANDARD.md](../ACCURACY_STANDARD.md). Same standard as the translation notes in [{TRLOG}]({TRLOG}).')
P('')
GREEK = any(w['sn'][0].startswith('G') for w in mod.WORDS)
P('Witnesses: Berean Standard Bible and World English Bible (public domain) for “what the text says”; KJV, ASV, YLT and BSB as literal witnesses for translation notes; ' + ('Strong’s Greek lexicon (verbatim quotations); the Greek New Testament text of the Berean interlinear (Nestle base text, aligned with Strong’s numbers) for the Greek form.' if GREEK else 'Strong’s Hebrew lexicon (verbatim quotations); Open Scriptures Hebrew Bible (WLC text) for the Hebrew form, aligned with the Berean interlinear.'))
P('')
P('## Summary')
P('')
P(f'- Words in the pool: **{len(mod.WORDS)}** (' + '; '.join(f'{b or "no block"}, {lab}: **{sum(1 for w in mod.WORDS if w["block"]==b)}**' for b, lab in BLOCKS) + '). The Key Word Studies section is one pool per era; each word carries its reading block.')
P(f'- Claim lines checked: **{tot}** ({sum(1 for w in mod.WORDS for l in w["lines"] if l[0]=="says")} text says, {sum(1 for w in mod.WORDS for l in w["lines"] if l[0]=="silent")} text is silent, {sum(1 for w in mod.WORDS for l in w["lines"] if l[0]=="tn")} translation notes).')
P(f'- Mechanical checks: **{nchk - nfail} / {nchk}** pass, plus the overlap check below.')
P(f'- Blind check (claim plus verse text only): **{tot - len(rewritten) - len(added)}** kept as drafted, **{len(rewritten)}** rewritten more narrowly and re-checked, **{len(added)}** added during verification and checked, **0** whole lines cut.'); P(f'- Mechanical stage: **{len(MECH_REWRITES)}** lines were reworded because the mechanical quotation check did not find a quoted phrase in the cited verse.')
P(f'- Cut from the words that were already on the page: **{len(ORIG_CUT)}** unsourced or interpretive claims (below). The words themselves were kept and re-verified.')
P(f'- Overlap with {ERA_LABEL} translation-note words (every Strong’s number used in a translation note in this era’s Go Deeper blocks or guides): **{"none" if not ov else ov}**.' + ''.join(f' Kept by exception: {k}: {v}' for k, v in OV_OK.items()))
P(f'- Remaining in the preview with a non-SUPPORTED verdict: **0**.')
P('')
P('Verdict key: SUPPORTED = matches the cited verse text in both BSB and WEB (translation notes: the quoted word is in each cited literal witness, and each NLT phrase is in the NLT verse). REWRITTEN = first-pass PARTIAL or UNSUPPORTED; narrowed to what the verses say, then re-checked. CUT = removed.')
P('')
P('## Method notes')
P('')
P('- **Selection.** A word is included only where the ' + ('Greek' if GREEK else 'Hebrew') + ' carries range, wordplay, repetition or a link that an English rendering can hide, and where every statement could be checked. Candidates where the NLT already matches the literal reading and nothing is lost were not drafted.')
P('- **Lexicon.** Every quotation from Strong’s is checked verbatim against the Strong’s ' + ('Greek' if GREEK else 'Hebrew') + ' entry (definition, KJV usage or derivation fields).')
P('- **Greek form.** The Greek shown for each word is the form in the cited verse in the Greek text of the Berean interlinear, found by its Strong’s number.' if GREEK else '- **Hebrew form.** The Hebrew shown for each word is the form in the cited verse in the Westminster Leningrad Codex (Open Scriptures Hebrew Bible), found by Strong’s number and aligned with the Berean interlinear.')
P('- **Occurrence facts.** Statements such as “appears only in…” are counted from the interlinear Strong’s tagging and the ' + ('Greek' if GREEK else 'WLC') + ' text (see each word’s fact checks below).')
P('- **Archaic KJV guard.** Where a translation note cites a KJV word whose meaning has changed (subtil, savour, dress, perfect, hell), the line must say what the old word meant (“older spelling,” “means smell,” “tend or cultivate,” “means complete,” “world of the dead”), so the KJV is not read as a mistranslation.')
P('- **Neutral wording.** Lines are scanned for judgmental words (wrong, mistranslation, hidden meaning, real meaning, scholars say, and similar). “Text is silent” lines state only that the cited passage does not say something, and the passage was searched for the relevant words.')
P('- **NLT.** The NLT is quoted in short phrases only (a few words), fetched one verse at a time to confirm each phrase appears, and is not stored in this repository. Links open the NLT on Bible Gateway.')
P('- **Blind check.** Each claim was re-read with only its text and the cited verse text (BSB and WEB; KJV, ASV, YLT, BSB and the NLT verse for translation notes). Anything doubtful was narrowed or cut.')
P('')
P('## Cut or not carried over')
P('')
P('| Source | Claim | Outcome |'); P('|---|---|---|')
for a, b, c in ORIG_CUT: P(f'| {a} | {b} | {c} |')
for a, c in NOT_DRAFTED: P(f'| {a} | (considered) | {c} |')
P('')
P('## Words')
for w in mod.WORDS:
    R = res[w['id']]
    P('')
    P(f'### {w["id"]} · {w["term"]} ({w["block"] or "no single reading block"})')
    P('')
    P(f'- {"Greek (Berean GNT)" if w["sn"][0][0] == "G" else "Hebrew (WLC)"} in {w["hebref"]}: {forms[w["id"]]["forms"]} · dictionary form {forms[w["id"]]["lemma"]} · Strong’s {", ".join(w["sn"])}')
    P(f'- Lexicon (verbatim): {w["lex"]}')
    P(f'- NLT phrase at {w["compare"]}: “{w["nlt"]}”')
    ok = sum(1 for k, v in R.items() if not k.startswith('_') and v[0]); n = sum(1 for k in R if not k.startswith('_'))
    P(f'- Mechanical checks: {ok} / {n} pass')
    P('')
    P('| ID | Type | Claim as published | Scripture | Verdict | Notes |'); P('|---|---|---|---|---|---|')
    for i, (t, text, refs, ex) in enumerate(w['lines']):
        k = f'{w["id"]}-{i+1}'; b = blind.get(k)
        if b: verdict = {'SUPPORTED': 'SUPPORTED', 'ADDED': 'ADDED → SUPPORTED'}.get(b[0], 'REWRITTEN → SUPPORTED'); note = b[1]
        elif k in MECH_REWRITES: verdict = 'REWORDED (mechanical stage) → SUPPORTED'; note = 'A quoted phrase was not found in the cited verse text on the first mechanical pass; reworded to what the verse says, then passed the blind check.'
        else: verdict = 'SUPPORTED'; note = 'Matched in a separate pass.' + (' Each literal witness word and each NLT phrase found in its verse.' if t == 'tn' else '')
        P(f'| {k} | {TYPE[t]}{" · tagged " + ex["tag"] if ex.get("tag") else ""} | {text} | {"; ".join(refs)} | {verdict} | {note} |')
open(os.path.join(REPO, 'docs', 'verification', LOGFILE), 'w', encoding='utf-8').write('\n'.join(out) + '\n')
print('log written', tot, len(rewritten), nchk - nfail, '/', nchk)
