import json, re, sys
sys.path.insert(0, '/workspace/theology-v3/build_src')
from content_era1 import BLOCKS
BASE = '/workspace/theology-v3/v2_base.html'
OUT = '/workspace/theology-v3/preview_site/preview/index.html'
s = open(BASE, encoding='utf-8').read()
def rep(old, new, count=1):
    global s
    assert s.count(old) == count, (old[:80], s.count(old))
    s = s.replace(old, new)

# ---- data
gd = {}
for b in BLOCKS:
    lv = {}
    for k, L in b['levels'].items():
        conv = lambda items: [dict({'t': t, 'text': x, 'refs': r}, **{kk: vv for kk, vv in e.items() if kk in ('tradition', 'src', 'tag', 'compare', 'lex')}) for (t, x, r, e) in items]
        lv[k] = {'items': conv(L['items']), 'deeper': [{'label': d['label'], 'items': conv(d['items'])} for d in L.get('deeper', [])], 'threads': L.get('threads', [])}
    gd[b['id']] = {'ref': b['ref'], 'notice': b.get('notice'), 'levels': lv}
gd_js = '    // Go Deeper content: generated from build_src/content_era1.py; every statement is logged in docs/verification/era-1-log.md\n    const GO_DEEPER = ' + json.dumps(gd, ensure_ascii=False, indent=1) + ';\n'

# ---- CSS
CSS = open('/workspace/theology-v3/build_src/gd.css').read()
rep('  </style>\n</head>', CSS + '  </style>\n</head>')

# ---- title / preview banner
rep('<title>Chronological Theology Studio — Complete Beginning-to-End Study Companion</title>',
    '<title>PREVIEW · Chronological Theology Studio — Complete Beginning-to-End Study Companion</title>\n  <meta name="robots" content="noindex" />')
rep('  <!-- Top Navigation Header -->', '''  <div class="gd-preview-banner" role="note">Preview build: new Go Deeper guided seminars (Era 1 sample) and Live Seminar Prompt. The live site is unchanged. <a href="https://github.com/Johnquinby79/chronological-theology-studio/issues/new?title=Possible%20error%20(preview)&labels=content-error" target="_blank" rel="noopener">Report a possible error</a></div>
  <!-- Top Navigation Header -->''')

# ---- replace Live Chat Companion block (HTML)
start = s.index('      <!-- Ask Gemini Live Prompt Builder -->')
end = s.index('    </section>', start)
NEW_HTML = open('/workspace/theology-v3/build_src/sections.html').read()
s = s[:start] + NEW_HTML + s[end:]

# ---- guide text
rep('or copy a <strong>Live Seminar Prompt</strong> into chat for a real-time discussion.',
    'walk a reading through the built-in <strong>Go Deeper</strong> guided seminar, or copy a <strong>Live Seminar Prompt</strong> into any AI chat assistant you already use.')

# ---- JS: replace prompt builder
a = s.index('    // =========================================================================\n    // LIVE PROMPT GENERATOR')
b = s.index('    function fallbackCopy(text) {')
s = s[:a] + open('/workspace/theology-v3/build_src/prompt_ui.js').read() + '\n' + gd_js + open('/workspace/theology-v3/build_src/gd_ui.js').read() + '\n' + s[b:]
rep('    renderAll();\n    initPromptBuilder();\n  </script>', '    renderAll();\n    initPromptBuilder();\n    initGoDeeper();\n  </script>')
import os; os.makedirs(os.path.dirname(OUT), exist_ok=True)
open(OUT, 'w', encoding='utf-8').write(s)
print('wrote', OUT, len(s))
