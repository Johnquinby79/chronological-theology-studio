# Shared helpers for the "Think it through" guide files (tools/content/tit-*.py), Eras 2-8 and the Bridge.
# Each tit file defines THINK: a list of guides in the same shape as tools/content_think.py (Era 1):
#   {'id': 'era-N-tK', 'orig': original question, 'q': published question, 'audit': why reworded (or why kept),
#    'parts': {'says': [...], 'tension': [...], 'traditions': [...], 'open': [...], 'next': [...]}}
# Items use the Go Deeper tuple format (type, text, [refs], extra); see tools/content/common.py.
# think_blocks() exposes the guides as BLOCKS so the existing pipeline (verify_era.py, tscan.py, make_era_log.py)
# checks them unchanged: one block per guide, one "level" per part. Claim ids come out as era-N-tK.<part>.<n>.
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
PARTS = ('says', 'tension', 'traditions', 'open', 'next')
TI_FRAMING = ('These questions are for reflection. Many have no single agreed answer; the guides show what Scripture says, '
              'where it’s silent, and how traditions have read it, so you can think it through yourself.')
def think_blocks(think):
    return [{'id': g['id'], 'ref': g['q'], 'scope': g['scope'],
             'levels': {p: {'items': g['parts'][p]} for p in PARTS if g['parts'].get(p)}} for g in think]
PAGE_KEYS = ('tradition', 'src', 'tag', 'compare', 'lex')
def page_json(think):
    """The exact data the page needs (same shape as THINK_IT for Era 1): verification-only keys stripped."""
    return [{'id': g['id'], 'q': g['q'], 'parts': {p: [dict({'t': t, 'text': x, 'refs': r}, **{k: v for k, v in e.items() if k in PAGE_KEYS})
             for (t, x, r, e) in g['parts'][p]] for p in PARTS if g['parts'].get(p)}} for g in think]
