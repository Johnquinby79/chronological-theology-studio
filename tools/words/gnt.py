"""Greek New Testament form lookup for the word-study checks (Berean Greek text with Strong's alignment; built by build_greek.py)."""
import os, json, functools
DATA = os.environ.get('CTS_DATA', '/workspace/cts-eras/data/')
@functools.lru_cache(None)
def _all(): return json.load(open(DATA + 'greek.json', encoding='utf-8'))
def words(book, c, v, sn):
    """Greek words in the verse tagged with Strong's number sn (e.g. 'G3341'). Returns [(form, lemma-number, parsing)]."""
    n = int(sn[1:])
    return [(w[0].strip('.,;·:()[]⸂⸃'), sn, w[2]) for w in _all().get(f'{book} {c}:{v}', []) if w[1] == n]
