import json, re, sys
sys.path.insert(0, '/workspace/theology-v3/build_src')
from content_era1 import BLOCKS
from content_think import THINK, QUIZ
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

# ---- Era 1: Think it through + Comprehension Check
def _conv(items):
    return [dict({'t': t, 'text': x, 'refs': r}, **{kk: vv for kk, vv in e.items() if kk in ('tradition', 'src', 'tag', 'compare', 'lex')}) for (t, x, r, e) in items]
think_json = [{'id': g['id'], 'q': g['q'], 'parts': {k: _conv(v) for k, v in g['parts'].items()}} for g in THINK]
quiz_json = [{'id': q['id'], 'q': q['q'], 'opts': q['opts'], 'ok': q['ok'], 'expl': q['expl'], 'refs': q['expl_refs'], **({'src': q['expl_src']} if q.get('expl_src') else {})} for q in QUIZ]
tq_js = ('    // Era 1 guides and comprehension pool: generated from build_src/content_think.py; every statement is logged in docs/verification/era-1-log.md\n'
         '    const THINK_IT = ' + json.dumps(think_json, ensure_ascii=False) + ';\n    const QUIZ_ERA1 = ' + json.dumps(quiz_json, ensure_ascii=False) + ';\n') + open('/workspace/theology-v3/build_src/think_quiz_ui.js').read()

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
s = s[:a] + open('/workspace/theology-v3/build_src/prompt_ui.js').read() + '\n' + gd_js + open('/workspace/theology-v3/build_src/gd_ui.js').read() + '\n' + tq_js + '\n' + s[b:]
rep('    renderAll();\n    initPromptBuilder();\n  </script>', '    renderAll();\n    initPromptBuilder();\n    initGoDeeper();\n  </script>')

# ---- Seminar view: guides + pooled quiz (Era 1 only; other eras unchanged)
a1 = s.index('            <ol class="mt-3.5 space-y-3">\n              ${mod.socraticQuestions.map')
a2 = s.index('            </ol>\n', a1) + len('            </ol>\n')
s = s[:a1] + '            ${socraticHtml(mod)}\n' + s[a2:]
rep('            <div class="mt-4 space-y-5">\n              ${mod.quiz.map((item, qIdx) => {',
    '            <div class="mt-4 space-y-5">\n              ${mod.id === \'era-1\' ? quizPoolHtml() : mod.quiz.map((item, qIdx) => {')
rep("      container.querySelectorAll('.quiz-opt').forEach((btn) => {", "      bindEra1Interactions(container);\n      container.querySelectorAll('.quiz-opt').forEach((btn) => {")
# state: quizBatch
rep("        quizAnswers: {},\n        lastExport: null", "        quizAnswers: {},\n        quizBatch: {},\n        lastExport: null")
rep("      clean.lastExport = typeof obj.lastExport", "      clean.quizBatch = {};\n      if (obj.quizBatch && Number.isInteger(obj.quizBatch['era-1']) && obj.quizBatch['era-1'] >= 0 && obj.quizBatch['era-1'] < 10) clean.quizBatch['era-1'] = obj.quizBatch['era-1'];\n      clean.lastExport = typeof obj.lastExport")
rep("        quizAnswers: state.quizAnswers,\n        selectedEraId", "        quizAnswers: state.quizAnswers,\n        quizBatch: state.quizBatch,\n        selectedEraId")
rep("blockStatuses: buildDefaultBlockStatuses(), quizAnswers: {} };", "blockStatuses: buildDefaultBlockStatuses(), quizAnswers: {}, quizBatch: {} };")
rep("      state.quizAnswers = {};\n      saveState();\n      resetConfirm", "      state.quizAnswers = {};\n      state.quizBatch = {};\n      saveState();\n      resetConfirm")
import os; os.makedirs(os.path.dirname(OUT), exist_ok=True)
open(OUT, 'w', encoding='utf-8').write(s)
print('wrote', OUT, len(s))
