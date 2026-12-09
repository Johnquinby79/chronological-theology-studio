import json, sys, re, collections
sys.path.insert(0, '/workspace/theology-v3/build_src')
from verify_refs import all_claims, verses, BSB
# First-pass outcomes for claims that were rewritten (keyed by a fragment of the FINAL text)
REWRITES = {
 'Creation unfolds over six days': ('PARTIAL', 'Cited range showed only days 6–7; added Genesis 1:5 so the six-day count is anchored.'),
 'only Noah and those with him': ('PARTIAL', 'Draft added “and the animals,” which the cited verse does not state. Cut.'),
 'Each of the six creation days': ('PARTIAL', 'Draft said “each day” but cited only 2 of 6 refrains; now cites all six and excludes day 7.'),
 'God’s image in humankind is given as the reason for the penalty': ('PARTIAL', 'Draft said taking life is “forbidden”; the verse states a penalty with the image as its reason. Narrowed.'),
 'Comparing translations shows the same word': ('PARTIAL', 'Draft asserted a Hebrew-language fact not checkable from the two witnesses. Narrowed to what the BSB/WEB comparison shows.'),
 'measures time by people’s ages': ('UNSUPPORTED', 'Draft said “no calendar dates”; Genesis 7:11 dates the flood by Noah’s age. Rewritten.'),
 'fail to keep the image pure or to retain': ('PARTIAL', 'Wording aligned to the OCA source text.'),
 'without trust in God, and with concupiscence.': ('PARTIAL', 'Draft added a gloss “(disordered desire)” not in the source. Cut.'),
 'that we may have a good will, and working with us': ('PARTIAL', 'Draft added a gloss on “preventing” not in the source. Replaced with fuller direct quotation.'),
 'as its first commandment, the only one': ('PARTIAL', 'Draft said “first commandment in the Torah,” an inference from numbering. Narrowed to what the source states.'),
 'then he is no more, because God takes him': ('PARTIAL', 'Draft put a quotation in marks that matched neither BSB nor WEB exactly. Paraphrased.'),
 'myriads (“ten thousands”)': ('PARTIAL', 'Draft said “thousands” and “on the ungodly”; witnesses say myriads / ten thousands, judgment on all, convicting the ungodly.'),
 'and the Nephilim.': ('PARTIAL', 'Draft added “without further explanation,” a judgment. Cut.'),
 'quotes outside voices': ('PARTIAL', 'Draft said “non-biblical writers” and “a Cretan”; text says “your own poets” and “one of their own prophets.”'),
 'Beyond Genesis 5, this Enoch appears only': ('PARTIAL', 'Draft’s absence claim was untested; full-Bible search for “Enoch” done and claim restated to match every occurrence.'),
 'A different Enoch, Cain’s son': ('NEW', 'Added from the full-Bible search to prevent confusing two Enochs.'),
 'is angry with both Job and the three friends': ('PARTIAL', 'Draft said Elihu “answers both”; cited verses show anger at both, then speech.'),
 'After chapter 2 the book never mentions Satan': ('PARTIAL', 'Draft also said “the book never tells Job why he suffered,” which could not be checked mechanically. Cut; kept the searchable half.'),
 'does not say when Job lived': ('PARTIAL', 'Wording narrowed (“places him only in” was ambiguous).'),
 'Paul says the law came 430 years after': ('PARTIAL', 'Draft said “the text does not explain the difference,” but Galatians 3:17 also speaks to the 430 years. Cut that sentence; added Galatians 3:17.'),
}
TRAD_EXCERPT = {
 'figurative language': '§390: “The account of the fall in Genesis 3 uses figurative language, but affirms a primeval event, a deed that took place at the beginning of the history of man.”',
 'contracted': '§404: “…a human nature deprived of original holiness and justice… a sin ‘contracted’ and not ‘committed’ – a state and not an act.” §405 also.',
 'Protoevangelium': '§410: “This passage in Genesis is called the Protoevangelium (‘first gospel’): the first announcement of the Messiah and Redeemer…”',
 'chiefly death': '“…while everyone bears the consequences of the first sin, the foremost of which is death, only Adam and Eve are guilty of that sin.”',
 'remain the image of God': '“Man still remains the created image of God… but he fails to keep his image pure and to retain the divine likeness.”',
 'Augsburg': 'Art. II: “…all men begotten in the natural way are born with sin, that is, without the fear of God, without trust in God, and with concupiscence…”',
 'root of all humankind': 'WCF 6.3: “They being the root of all mankind, the guilt of this sin was imputed; and the same death in sin, and corrupted nature, conveyed to all their posterity…”',
 'covenant of works': 'WCF 7.2–7.3: “The first covenant made with man was a covenant of works… the Lord was pleased to make a second, commonly called the covenant of grace…”',
 'Methodist': 'Art. VIII: “…without the grace of God by Christ preventing us, that we may have a good will, and working with us, when we have that good will.” (umc.org returned 403 to a direct fetch; text confirmed from the umc.org page via search index and matching Wikisource transcription of the Book of Discipline ¶103.)',
 'Sefer HaChinuch': 'Mitzvah 1: “[Parashat] Bereshit has one positive commandment and that is the commandment of procreation, as it is stated (Genesis 1:28)…”',
 '1 Enoch is not in the Catholic': 'CCC §120 canon list (46 OT books) does not include 1 or 2 Enoch.',
 '2 Enoch is not in the Catholic': 'CCC §120 canon list (46 OT books) does not include 1 or 2 Enoch.',
 'Westminster Confession lists as Holy Scripture': 'WCF 1.2 list of the books of the Old and New Testaments does not include Enoch (no occurrence of “Enoch” in the Confession).',
 'Bava Batra': 'Bava Batra 15a: views that Job lived in the time of Moses, Isaac, Jacob, etc.; “Job never existed… his story was a parable”; Rabbi Shmuel bar Naḥmani rebuts from Job 1:1.',
 'Melchizedek’s bread and wine': '§1333: “the Church sees in the gesture of the king-priest Melchizedek, who ‘brought out bread and wine,’ a prefiguring of her own offering.”',
 'prefiguration of the priesthood': '§1544: “The Christian tradition considers Melchizedek… as a prefiguration of the priesthood of Christ…”',
 'administered through promises': 'WCF 7.5: “…under the law, it was administered by promises, prophecies, sacrifices, circumcision, the paschal lamb, and other types… all foresignifying Christ to come…”',
 'Rosh Hashanah': 'Megillah 31a: “…on the next day they read ‘And God tested Abraham’ (Genesis 22), in order to mention the merit of the binding of Isaac…”',
}
BG_EXCERPT = {'1 Enoch 1:9': 'Charles, 1 Enoch 1:9: “And behold! He cometh with ten thousands of His holy ones To execute judgement upon all… And to convict all flesh…” Compared with Jude 1:14–15 (BSB/WEB).'}
rows = []; cnt = collections.Counter()
for b, lk, cid, (typ, text, refs, extra), branch in all_claims():
    if typ in ('q', 'tn'): 
        cnt[typ] += 1; continue
    verdict, note, source = 'SUPPORTED', 'Matched against BSB and WEB verse text in a separate pass.', ''
    if typ == 'trad':
        verdict = 'CONFIRMED'; note = next((v for k, v in TRAD_EXCERPT.items() if k in text or k in extra.get('src', {}).get('label', '')), 'MISSING EXCERPT')
        source = f"{extra['src']['label']} — {extra['src']['url']}"
    if typ == 'bg':
        verdict = 'CONFIRMED'; note = BG_EXCERPT['1 Enoch 1:9']; source = f"{extra['src']['label']} — {extra['src']['url']}"
    for k, (first, why) in REWRITES.items():
        if k in text:
            verdict = ('ADDED → SUPPORTED' if first == 'NEW' else f'{first} → REWRITTEN → {"CONFIRMED" if typ == "trad" else "SUPPORTED"}'); note = why + (' | ' + note if typ == 'trad' else ' Rechecked against BSB/WEB.')
    cnt['claims'] += 1; cnt['rewritten' if 'REWRITTEN' in verdict else ('added' if 'ADDED' in verdict else 'supported')] += 1
    rows.append((cid, typ, text, '; '.join(refs), verdict, note, source))
assert not any('MISSING' in r[5] for r in rows)
TYPE = {'says': 'Text says', 'implies': 'Text implies', 'trad': 'Tradition', 'bg': 'Historical background', 'silent': 'Text is silent'}
out = []
out.append('# Era 1 verification log (Beginnings & Patriarchs)\n')
out.append('Audit trail for the Go Deeper sample in `preview/index.html`. Process: [docs/ACCURACY_STANDARD.md](../ACCURACY_STANDARD.md).\n')
out.append('Open-text witnesses: Berean Standard Bible (public domain, bereanbible.com/bsb.txt) and World English Bible (public domain, ebible.org eng-web). Formal witnesses for translation notes: KJV, ASV, YLT (public domain, ebible.org). Hebrew: OpenScriptures Hebrew Bible (WLC morphology with Strong’s numbers, github.com/openscriptures/morphhb). Lexicon: Strong’s Hebrew dictionary (1894, public domain text; JSON by Open Scriptures, CC-BY-SA). NLT: only specific verses compared via Bible Gateway (limited quotation; not stored in this repo).\n')
out.append(f"## Claim summary\n\n- Factual claims: **{cnt['claims']}** (plus {cnt['q']} discussion questions and {cnt['tn']} translation notes, logged below)\n- Supported on first independent pass: **{cnt['supported']}**\n- Partial/unsupported on first pass, then rewritten more narrowly and rechecked: **{cnt['rewritten']}**\n- Added during verification (from a full-text search): **{cnt['added']}**\n- Cut entirely: **0** whole claims. Unsupported parts of {cnt['rewritten']} claims were cut (see notes).\n- Remaining in the published sample with a non-SUPPORTED/CONFIRMED verdict: **0**\n")
out.append('Verdict key: SUPPORTED = matches the cited verse text in both BSB and WEB. CONFIRMED = tradition or background statement matched to the quoted source. REWRITTEN = first-pass PARTIAL or UNSUPPORTED; narrowed (never expanded with outside detail) and rechecked.\n')
out.append('## Claims\n\n| ID | Type | Claim | Scripture | Verdict | Notes / source excerpt | Source |\n|---|---|---|---|---|---|---|')
esc = lambda s: s.replace('|', '\\|').replace('\n', ' ')
for r in rows:
    out.append(f"| {r[0]} | {TYPE[r[1]]} | {esc(r[2])} | {esc(r[3])} | {r[4]} | {esc(r[5])} | {esc(r[6])} |")
# questions: reference validity only
out.append('\n## Discussion questions (not factual claims)\n\nEach question’s references were validated and any factual premise inside the question checked against the verse text.\n\n| ID | Question | Scripture | Check |\n|---|---|---|---|')
for b, lk, cid, (typ, text, refs, extra), branch in all_claims():
    if typ == 'q':
        chk = 'Premise corrected: draft called all three examples “the patriarchs”; Genesis 37:28 is Jacob’s sons.' if 'Jacob’s sons sell' in text else 'References valid; premise matches text.'
        out.append(f"| {cid} | {esc(text)} | {esc('; '.join(refs))} | {chk} |")
open('/workspace/theology-v3/verify/claims_section.md', 'w').write('\n'.join(out) + '\n')
print(dict(cnt))
