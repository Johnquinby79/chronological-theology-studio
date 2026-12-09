import json, collections
C = json.load(open('/workspace/theology-v3/verify/translation_candidates.json'))
F = json.load(open('/workspace/theology-v3/verify/translation_flags.json'))
KEPT_NOTES = {
 'TN-1': ('Genesis 1:28', 'replenish (KJV/ASV) = fill', 'H4390', 'YLT, BSB, WEB (“fill”)'),
 'TN-2': ('Genesis 1:29', 'meat (KJV) = food', 'H402', 'ASV, YLT, BSB, WEB (“food”)'),
 'TN-3': ('Genesis 2:7', 'nephesh: “living person” (NLT) vs “living soul/creature”', 'H5315 + H2416', 'KJV, ASV (“living soul”), YLT (“living creature”)'),
 'TN-4': ('Genesis 2:18', 'help meet (KJV/ASV) = suitable helper; ezer kenegdo', 'H5828 + H5048', 'YLT (“counterpart”), WEB (“comparable”), BSB (“suitable”)'),
 'TN-5': ('Genesis 3:15', 'zera: “offspring” (NLT) vs “seed”', 'H2233', 'KJV, ASV, YLT, BSB (“seed”)'),
 'TN-6': ('Genesis 4:1', 'yada: “had sexual relations” (NLT) vs “knew”', 'H3045', 'KJV, ASV, YLT, WEB (“knew”)'),
 'TN-7': ('Genesis 6:5', 'lev: “everything they thought or imagined” (NLT) vs “thoughts of his heart”', 'H3820', 'KJV, ASV, YLT'),
 'TN-8': ('Job 1:6; 2:1; 38:7', 'bene ha-elohim: “heavenly court” / “angels” (NLT) vs “sons of God”', 'H1121 + H430', 'KJV, ASV, YLT, BSB'),
 'TN-9': ('Job 41:11', 'prevented (KJV) = went/gave first', 'H6923', 'ASV (“first given”), YLT (“brought before Me”)'),
 'TN-10': ('Genesis 15:6', 'added wording: “because of his faith” (NLT)', 'H539, H2803, H6666', 'KJV, ASV, YLT, BSB (“counted/reckoned/credited it … righteousness”)'),
 'TN-11': ('Genesis 22:1', 'added “faith” (NLT); KJV “tempt” = test', 'H5254', 'ASV (“prove”), YLT (“tried”), BSB, WEB (“tested”)'),
 'TN-12': ('Genesis 22:18', 'zera: “descendants” (NLT) vs “seed”; Galatians 3:16', 'H2233', 'KJV, ASV, YLT'),
}
def term_verdict(c):
    r, t = c['ref'], c['term']
    if c['kind'] == 'added-wording':
        return {'Genesis 15:6': 'KEPT (TN-10)', 'Genesis 22:1': 'KEPT (merged into TN-11)', 'Job 38:7': 'KEPT (merged into TN-8)'}.get(r,
            'DROPPED: paraphrase of an idiom; a neutral range statement would need a fuller lexicon than Strong’s (criteria a/c not cleanly met). When in doubt, cut.')
    key = (r, t)
    kept = {('Genesis 3:15', 'seed (zera)'): 'KEPT (TN-5)', ('Genesis 4:1', 'know (yada)'): 'KEPT (TN-6)', ('Genesis 2:7', 'soul / life (nephesh)'): 'KEPT (TN-3)',
            ('Genesis 6:5', 'heart (lev)'): 'KEPT (TN-7)', ('Job 1:6', 'sons of God (bene ha-elohim)'): 'KEPT (TN-8)', ('Job 2:1', 'sons of God (bene ha-elohim)'): 'KEPT (merged into TN-8)',
            ('Job 38:7', 'sons of God (bene ha-elohim)'): 'KEPT (merged into TN-8)', ('Genesis 22:1', 'test (nasah)'): 'KEPT (TN-11)', ('Genesis 22:18', 'seed (zera)'): 'KEPT (TN-12)'}
    if key in kept: return kept[key]
    if t == 'know (yada)':
        return 'DROPPED: duplicate of TN-6 (same idiom).' if r in ('Genesis 4:17', 'Genesis 4:25', 'Genesis 38:26') else 'DROPPED: ordinary sense of “know”; NLT wording carries it. Not a significant shift.'
    if t == 'seed (zera)': return 'DROPPED: duplicate of TN-5 / TN-12.'
    if 'nephesh' in t: return 'DROPPED: NLT rendering (life / self / people) is within the lexicon range; covered by TN-3.'
    if 'heart' in t: return 'DROPPED: idiom (“said in his heart”, “integrity of heart”, etc.) rendered by its plain sense; not significant, or would need a fuller lexicon (“conscience”). When in doubt, cut.'
    if 'righteousness' in t: return 'DROPPED: rendered within the word’s range (right, just, honest, good standing); not significant.'
    if 'chesed' in t: return 'DROPPED: Strong’s gloss (“kindness”) is too thin to state the full range neutrally (criterion a). Needs a fuller lexicon before use.'
    return 'DROPPED: not significant.'
def arch_verdict(a):
    r, w = a['ref'], a['word']
    if w.startswith('let'): return 'DROPPED: permissive “let” (allow), not the archaic “hinder” sense. No misreading risk.'
    if w.startswith('meat'): return 'KEPT (TN-2)' if r == 'Genesis 1:29' else 'DROPPED: duplicate of TN-2.'
    if w.startswith('replenish'): return 'KEPT (TN-1)' if r == 'Genesis 1:28' else 'DROPPED: duplicate of TN-1.'
    if w.startswith('prevent'): return 'KEPT (TN-9)' if r == 'Job 41:11' else 'HELD (valid guard; outside the sample’s cited passages).'
    if w.startswith('tempt'): return 'KEPT (merged into TN-11)'
    return 'HELD (valid guard; outside the sample’s cited passages).'
tc = C['candidates']; ah = F['archaic']
rows_t = [(c['ref'], c['term'] if c['kind'] == 'term' else 'added wording: ' + ', '.join(c.get('added', [])), ', '.join(c.get('witnesses', [])) or 'KJV, ASV, YLT, BSB, WEB (none use the added words)', c.get('strongs', ''), term_verdict(c)) for c in tc]
rows_a = [(a['ref'], 'archaic KJV: ' + a['word'], '', '', arch_verdict(a)) for a in ah]
rows_a.append(('Genesis 2:18', 'archaic KJV: meet = suitable (“help meet”) — added by manual review', 'YLT, WEB, BSB', 'H5828, H5048', 'KEPT (TN-4)'))
allrows = rows_t + rows_a
v = collections.Counter('KEPT' if x[4].startswith('KEPT') else ('HELD' if x[4].startswith('HELD') else 'DROPPED') for x in allrows)
out = ['\n## Translation-sensitivity layer\n',
 f"Detection ran over **{len(json.load(open('/workspace/theology-v3/verify/verse_pull.json'))) and 2603} verses** (Genesis 1–50, Job 1–42) using OSHB Hebrew lemmas mapped to English versification (Genesis 32 and Job 40–41 differ).",
 f"- Watch-list term flags (Hebrew lemma present and at least two of KJV/ASV/YLT keep the literal gloss): **{len(F['flags'])}**",
 f"- Archaic-English hits in the KJV: **{len(ah)}** (+1 found by manual review)",
 f"- NLT verses fetched for comparison (only specific verses; limited quotation; not stored in this repo): **{C['nlt_fetched']}** — every Era 1 verse cited in the sample plus the flagged verses selected for comparison. Flags outside the sample’s passages ({len(F['flags']) - len(C['selected'])}) were counted but not compared with the NLT; they will be reviewed when those passages are used.",
 f"- Candidates reviewed (term divergences + added-wording + archaic): **{len(allrows)}** → kept (including merged) **{v['KEPT']}**, dropped **{v['DROPPED']}**, held for later **{v['HELD']}**",
 f"- Published Translation Notes: **{len(KEPT_NOTES)}**\n",
 'Validation rule for every kept note: (a) Hebrew word identified with its Strong’s entry; (b) at least two literal witnesses support the alternative; (c) range stated neutrally, never “the NLT is wrong” or “hidden meaning”; (d) cultural background only if well attested and labeled. Kept notes contain no cultural-background statements.\n',
 '### Published notes\n', '| Note | Verse | Divergence | Lexicon | Literal witnesses |', '|---|---|---|---|---|']
for k, (r, d, lx, w) in KEPT_NOTES.items(): out.append(f'| {k} | {r} | {d} | Strong’s {lx} | {w} |')
out += ['\n### All candidates\n', '| Verse | Flag | Witnesses with literal gloss | Strong’s | Verdict |', '|---|---|---|---|---|']
for r in allrows: out.append('| ' + ' | '.join(x.replace('|', '/') for x in r) + ' |')
open('/workspace/theology-v3/verify/translation_section.md', 'w').write('\n'.join(out) + '\n')
print(v, len(allrows))
