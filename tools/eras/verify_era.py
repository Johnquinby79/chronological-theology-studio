"""Reference validation + blind-check packet for one era content file.
Usage: python3 verify_era.py tools/content/era-2.py [--packet out.md]
- Every reference must parse and exist (BSB for canonical books; WEB for deuterocanonical books).
- Every cited verse is pulled in two open witnesses (BSB+WEB, or WEB+KJV-Apocrypha).
- A heuristic flags 'says'/'implies'/'silent' claims whose key words are absent from the pulled text (for manual attention).
- The packet shows ONLY the claim text and the pulled verse text (no drafting notes), for the independent pass."""
import sys, re, json, importlib.util, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import textlib as T
def load(path):
    spec = importlib.util.spec_from_file_location('era', path); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
def all_items(blocks):
    for b in blocks:
        for lk, lv in b['levels'].items():
            for n, it in enumerate(lv['items']):
                yield b, lk, f"{b['id']}.{lk}.{n+1}", it, None
            for bi, br in enumerate(lv.get('deeper', [])):
                for ii, it in enumerate(br['items']):
                    yield b, lk, f"{b['id']}.{lk}.d{bi+1}.{ii+1}", it, br['label']
STOP = set('''a an the and or but of to in on at for with by from as is are was were be been being it its he she they them his her their you your i me my we
our us that this these those so then not no all will would shall can could did do does has have had who whom what which when where there here up out into
over under about because said says say also both after before again only even than more most other others another each every own same such through
text texts book chapter tells told calls called named name says gives given makes made later earlier first second third one two three four
lord god god’s lord’s israel’s people himself itself themselves whose while until upon among against toward towards within without
speaks speak asks ask answers answer quotes quote cites cite names lists list applies apply recalls recall sets opens closes ends end ending begins
sends tells refers describes description calls account passage verse verses chapters phrase later earlier again repeatedly still instead
rather together comes come takes take gives give makes make says saying spoke spoken uses used explains explained explain mention mentions
including include includes those whom'''.split()) | {b.lower() for b in T.CODES} | {w.lower() for b in T.CODES for w in b.split()} | {'jesus', 'paul', 'peter', 'israel', 'moses', 'psalm', 'psalms', 'hebrews', 'genesis', 'exodus', 'numbers', 'judges', 'kings', 'deuteronomy', 'leviticus'}
def words(t): return [w for w in re.findall(r"[a-z]+", t.lower().replace('’', "'")) if w not in STOP and len(w) > 3]
IRREG = {'dies':'die','died':'die','took':'take','gave':'give','fell':'fall','falls':'fall','made':'make','brought':'bring','sold':'sell','built':'build','struck':'strike','strikes':'strike','spoke':'speak','saw':'see','sees':'see','ate':'eat','eating':'eat','fled':'flee','led':'lead','kept':'keep','wept':'weep','told':'tell','sent':'send','became':'become','born':'bear','bore':'bear','bears':'bear','children':'child','men':'man','women':'woman','people':'people','killed':'kill','kills':'kill','slew':'kill','stood':'stand','went':'go','came':'come','rose':'rise','rises':'rise','hid':'hide','hides':'hide','chose':'choose','wrote':'write','written':'write','fought':'fight','threw':'throw','thrown':'throw','sought':'seek','taught':'teach','caught':'catch','lay':'lie','found':'find','heard':'hear','held':'hold','left':'leave','lost':'lose','paid':'pay','said':'say','began':'begin','drew':'draw','grew':'grow','knew':'know','known':'know','shown':'show','risen':'rise','given':'give','taken':'take','fallen':'fall','eaten':'eat','seen':'see','driven':'drive','forgave':'forgive','forgiven':'forgive','swore':'swear','sworn':'swear'}
def stem(w):
    if w in IRREG: return IRREG[w]
    for suf in ('ings','ing','ied','ies','ed','es','s',"'s"):
        if w.endswith(suf) and len(w) - len(suf) >= 3: return w[:-len(suf)]
    return w
def pull(refs):
    vs = []; errs = []
    for r in refs:
        try:
            book, ks = T.verses(r)
            p, s = T.primary_pair(book)
            for k in ks[:60]:
                a, b = T.text(p, k), T.text(s, k)
                if a is None or b is None: errs.append(f'{r}: {T.label(k)} missing in {p if a is None else s}')
                vs.append((T.label(k), p, a or '', s, b or ''))
        except Exception as ex:
            errs.append(f'{r}: {ex}')
    return vs, errs
if __name__ == '__main__':
    era = load(sys.argv[1]); out = sys.argv[sys.argv.index('--packet')+1] if '--packet' in sys.argv else None
    n = errs = 0; flags = []; w2flags = []; pk = []
    for b, lk, cid, (typ, text, refs, extra), branch in all_items(era.BLOCKS):
        n += 1
        if typ not in ('q',) and not refs: errs += 1; print('NO REFS', cid)
        vs, e = pull(refs)
        for x in e: errs += 1; print('REF ERROR', cid, x)
        if typ in ('says', 'implies', 'silent'):
            pool = ' '.join(v[2] + ' ' + v[4] for v in vs).lower()
            pw = {stem(w) for w in words(pool)}; pw |= {p[:5] for p in pw}
            miss = sorted({w for w in words(text) if stem(w) not in pw and w not in pool and stem(w)[:5] not in pw})
            if miss: flags.append((cid, miss))
            # second-witness check: words supported by the primary witness but absent from the second
            p1 = {stem(w) for w in words(' '.join(v[2] for v in vs))}; p2 = {stem(w) for w in words(' '.join(v[4] for v in vs))}
            p2 |= {p[:5] for p in p2}
            only1 = sorted({w for w in words(text) if stem(w) in p1 and stem(w) not in p2 and stem(w)[:5] not in p2})
            if only1: w2flags.append((cid, only1))
            cw = {stem(w) for w in words(text)}
            ranked = sorted(vs, key=lambda v: -len(cw & {stem(w) for w in words(v[2])}))[:4]
            ranked = sorted(ranked, key=lambda v: vs.index(v))
            pk.append(f"{cid} [{typ}] {text}\n" + '\n'.join(f"   {v[0]}: {v[2]}" for v in ranked) + (f"\n   (+{len(vs)-4} more verses cited)" if len(vs) > 4 else ''))
    print(f'items: {n}  reference errors: {errs}')
    print('word-support flags (key words not found in pulled text; review manually):')
    for cid, miss in flags: print(' ', cid, miss)
    print('second-witness flags (word found in primary witness only):')
    for cid, miss in w2flags: print(' ', cid, miss)
    if out: open(out, 'w').write('\n'.join(pk))
def recheck(path):
    """Print packet entries only for rewritten claims (those carrying a first-pass verdict 'v')."""
    era = load(path)
    for b, lk, cid, (typ, text, refs, extra), br in all_items(era.BLOCKS):
        if 'v' in extra and typ in ('says', 'implies', 'silent'):
            vs, e = pull(refs)
            print(f'{cid} {text}' + ''.join(f'\n   {v[0]}: {v[2][:260]}' for v in vs[:6]) + (f'  ERR {e}' if e else ''))
