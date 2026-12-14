# Study Guide AI: quote public-domain translations only (2026-12-13, John [pt248u] copyright audit). Staging only until AI_QUOTES_LIVE = True in tools/build_preview.py.
# - saiPrompt (the "Live Seminar Prompt"-style text the Study Guide builds) and buildSeminarPrompt rule 2 now say: quote the BSB (66 books) or WEB (deuterocanon); NLT / NRSVUE are links only.
# - The live-AI request sends promptV: 2, which api/study-chat.js (already on main, backward compatible) turns into the BSB/WEB system prompt. Pages that do not send it keep the old prompt.
# - A visible "AI-generated" note sits above the instant and live answers, and the caveat under each live answer is larger and higher contrast.
def apply(s):
    def rep(old, new):
        nonlocal s
        assert s.count(old) == 1, ('ai_quotes', old[:90], s.count(old))
        s = s.replace(old, new)
    rep("cite book, chapter and verse (NLT for the 66 books, NRSVUE for deuterocanonical books);",
        "cite book, chapter and verse; when you quote, quote only the Berean Standard Bible (BSB) for the 66 books and the World English Bible (WEB) for deuterocanonical books, keep quotes short, name the translation, and treat NLT and NRSVUE as links only (never quote them);")
    rep("'2. Cite chapter and verse for every claim you make, and quote the verse when exact wording matters.',",
        "'2. Cite chapter and verse for every claim you make. When exact wording matters, quote only the Berean Standard Bible (BSB) for the 66 books or the World English Bible (WEB) for deuterocanonical books, keep each quote short, and name the translation. Do not quote the NLT or NRSVUE; refer to them by chapter and verse only.',")
    rep("if (key) body.visitorKey = key;", "body.promptV = 2;\n      if (key) body.visitorKey = key;")
    rep('<p class="sai-caveat">AI-generated: check every claim against the verses it cites. The instant answers above are pre-written and verified.</p>',
        '<p class="sai-caveat"><strong>AI-generated.</strong> Check every claim against the verses it cites. Quotes should be BSB or WEB; NLT and NRSVUE appear only as links. The instant answers above are pre-written and verified.</p>')
    rep('        <div id="saiInstant" class="sai-instant" aria-live="polite"></div>',
        '        <p class="sai-ainote" id="saiAiNote" role="note"><strong>AI-generated, check against Scripture.</strong> Live answers can be wrong. Quotes are from the public-domain BSB (66 books) and WEB (deuterocanon); NLT and NRSVUE open as Bible Gateway links.</p>\n        <div id="saiInstant" class="sai-instant" aria-live="polite"></div>')
    rep('    .sai-caveat { font-size: .72rem; color: #a8a29e; }',
        '    .sai-caveat { font-size: .8rem; color: #e7e5e4; }\n    .sai-ainote { margin: .6rem 0 0; padding: .5rem .7rem; border-left: 3px solid #fbbf24; background: #292524; color: #f5f5f4; font-size: .8125rem; line-height: 1.45; }')
    return s
