import json, re, collections, sys
sys.path.insert(0,'/workspace/theology-v3/build_src')
from nlt_fetch import fetch
from translation_scan import KJV, ASV, YLT, WEB
from verify_refs import BSB
F=json.load(open('/workspace/theology-v3/verify/translation_flags.json'))
cited={v['ref'] for r in json.load(open('/workspace/theology-v3/verify/verse_pull.json')) for v in r['verses']}
sel=[]; per=collections.Counter()
for f in F['flags']:
    if f['ref'] in cited: sel.append(f)
for f in F['flags']:
    if f['ref'] not in cited and per[f['term']]<3 and f['term']!='know (yada)':
        per[f['term']]+=1; sel.append(f)
for f in F['flags']:
    if f['term']=='know (yada)' and f['ref'] not in cited:
        b,cv=f['ref'].rsplit(' ',1); c,v=map(int,cv.split(':'))
        if re.search(r'knew (his wife|Eve|her)\b', KJV[('GEN' if b=='Genesis' else 'JOB',c,v)]) and per['know-sex']<3:
            per['know-sex']+=1; sel.append(f)
# NLT comparison for every cited Era-1 verse too (additions/omissions heuristic), capped well under limits
cited_era1=sorted(r for r in cited if r.split(' ')[0] in ('Genesis','Job'))
refs=sorted({f['ref'] for f in sel} | set(cited_era1))
nlt=fetch(refs)
cands=[]
for f in sel:
    t=nlt.get(f['ref'],'')
    if not re.search(f['rx'], t, re.I):
        f['nlt']=t; f['kind']='term'; cands.append(f)
STOP=set('a an the and or but of to in on at for with by from as is are was were be been it its he she they them his her their you your i me my we our us that this these those so then not no all will would shall can could did do does has have had who whom what which when where there here up out into over under about because said says say lord god'.split())
def words(t): return {w for w in re.findall(r"[a-z]+", t.lower()) if w not in STOP and len(w)>3}
for r in cited_era1:
    b,cv=r.rsplit(' ',1); c,v=map(int,cv.split(':')); code='GEN' if b=='Genesis' else 'JOB'
    wit=words(' '.join([KJV[(code,c,v)],ASV[(code,c,v)],YLT[(code,c,v)],WEB[(code,c,v)],BSB[(b,c,v)]]))
    extra=sorted(w for w in words(nlt[r]) if w not in wit and w.rstrip('s') not in wit and (w+'s') not in wit)
    if len(extra)>=1 and any(w in ('faith','believe','trust','sin','righteous','angels','court','heavenly','conscience','innocence') for w in extra):
        cands.append({'ref':r,'kind':'added-wording','term':'possible added interpretive wording','added':extra,'nlt':nlt[r]})
json.dump({'selected':sel,'candidates':cands,'nlt_fetched':len(refs)}, open('/workspace/theology-v3/verify/translation_candidates.json','w'), indent=1, ensure_ascii=False)
print('NLT verses fetched (total, cached):', len(refs), '| term flags compared:', len(sel), '| candidates:', len(cands))
for c in cands: print(c['kind'], c['ref'], '|', c['term'], '|', c.get('added',''), '|', c['nlt'][:110])
