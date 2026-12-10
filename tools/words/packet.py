import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import verify_words as V, importlib
name = sys.argv[1]; mod, facts = V.load(name)
out = []
for w in mod.WORDS:
    out.append(f"=== {w['id']} {w['term']} ===")
    for i, (t, text, rs, ex) in enumerate(w['lines']):
        out.append(f"\n[{w['id']}-{i+1}] ({t}) CLAIM: {text}")
        for r in rs:
            tx = V.texts(r, ('BSB', 'WEB') if t != 'tn' else ('KJV', 'ASV', 'YLT', 'BSB'))
            out.append(f"  - {r}: " + ' | '.join(f"{n}: {v}" for n, v in tx.items()) + (f" | NLT: {V.nlt_text(r)}" if t == 'tn' else ''))
        if t != 'tn' or True:
            for s in w['sn']:
                e = V.T.lex(s) or {}
                if s in text or any(k in text for k in ('Strong',)):
                    out.append(f"  - Strong's {s}: {e.get('xlit')} | def: {e.get('strongs_def')} | kjv: {e.get('kjv_def')} | from: {e.get('derivation')}")
open(sys.argv[2], 'w').write('\n'.join(out))
print(len('\n'.join(out)))
