# Start Here: the primary "Begin with Era 1" button on the first screen (2026-12-15, John [pt408u] "Fix all except the audio length issue").
# Staging only until START_FIRST_CTA_LIVE = True in tools/build_preview.py (TTS_NO_START_CTA=1 builds staging without it).
# (The name START_CTA_LIVE was already taken by the 2026-12-11 prominent Start Here CTAs, which are live, so this flag is START_FIRST_CTA_LIVE.)
# Why: since the welcome card moved to the top of Start Here (START_WELCOME, 2026-12-14), the hero's "Begin with Era 1" button sits below the
# first screen (desktop 1280x900: bottom 974; phones 390x844 and 360x800: 1363 and 1450), so tools/funnel_test.py failed its
# "Start Here: primary CTA reachable on the first screen" check.
# What it does, at build time, in normal document flow (the welcome card stays first, as John asked on 2026-12-14; the header is untouched):
#   1. moves the canon picker (#canonPickStartWrap) and the hero's .canon-begin block (cue, the real Begin button, and the returning-reader
#      Sync link added by sync.js to the first .canon-begin) into the welcome card, right under the welcome heading and its Listen button,
#      in that order, so the canon picker still comes before the Begin button ("Choose your canon, then begin.");
#   2. leaves a look-alike copy of the cue and the Begin button in the hero under the canon picker (class sc-hero-copy, no ids), so
#      "choose your canon, then begin" still has its button there;
#   3. a tiny script keeps the hero copy's label and cue in step with the real ones (they follow the reader's progress) and forwards a click
#      on the copy to the real button, so both do exactly the same thing.
# The real button is no longer inside #fnHero, so tools/funnel_test.py checks #startWelcome .canon-begin when this feature is on the page.
import re

CSS = '''    /* Start Here first-screen CTA (tools/start_cta.py) */
    #startWelcome > .canon-begin.sc-top-cta { margin: 0.6rem 0 1rem; max-width: 40rem; }
    #startWelcome > #canonPickStartWrap.sc-top-pick { margin-top: 0; max-width: 40rem; padding: 0.6rem 0.9rem 0.7rem 1rem; }
    #startWelcome > #canonPickStartWrap.sc-top-pick .canon-label { font-size: 0.9rem; margin: 0; }
    #startWelcome > #canonPickStartWrap.sc-top-pick .mt-2 { margin-top: 0.3rem; }
    @media (max-width: 639px) { #startWelcome > #canonPickStartWrap.sc-top-pick { padding: 0.5rem 0.8rem 0.55rem 0.9rem; } }
    #startWelcome > .canon-begin.sc-top-cta .canon-begin-cue { margin: 0; font-size: 0.8125rem; font-weight: 600; color: #064e3b; }
    #startWelcome > .canon-begin.sc-top-cta .tts-cta-btn { margin-top: 0.4rem; }
    #startWelcome > .canon-begin.sc-top-cta .cts-sync-start { margin: 0.45rem 0 0; }
    #fnHero .sc-hero-copy { max-width: 40rem; }
    #fnHero .sc-hero-copy .canon-begin-cue { margin: 0; font-size: 0.8125rem; font-weight: 600; color: #44403c; }
    #fnHero .sc-hero-copy .tts-cta-btn { margin-top: 0.5rem; }
'''

JS = '''<script id="startCtaJs">
(function () {
  function real() { return document.querySelector('#startWelcome > .canon-begin.sc-top-cta'); }
  function copy() { return document.getElementById('scHeroCopy'); }
  function sync() {
    var r = real(), c = copy(); if (!r || !c) return;
    var rb = r.querySelector('.tts-cta-btn'), cb = c.querySelector('.tts-cta-btn');
    if (rb && cb) { if (cb.textContent !== rb.textContent) cb.textContent = rb.textContent; if (rb.dataset.fnReturning) cb.dataset.fnReturning = rb.dataset.fnReturning; else delete cb.dataset.fnReturning; }
    var rq = r.querySelector('.canon-begin-cue'), cq = c.querySelector('.canon-begin-cue');
    if (rq && cq && cq.textContent !== rq.textContent) cq.textContent = rq.textContent;
  }
  function init() {
    var c = copy(), r = real(); if (!c || !r) return;
    c.addEventListener('click', function (e) { var b = e.target && e.target.closest ? e.target.closest('.tts-cta-btn') : null; if (!b) return; var rb = real().querySelector('.tts-cta-btn'); if (rb) rb.click(); });
    sync();
    if (window.MutationObserver) new MutationObserver(sync).observe(r, { childList: true, characterData: true, subtree: true, attributes: true });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init); else init();
  window.addEventListener('load', sync);
})();
</script>
'''

def _close_div(s, start):
    depth = 0
    for m in re.finditer(r'<div\b|</div>', s[start:]):
        depth += 1 if m.group(0) != '</div>' else -1
        if depth == 0:
            return start + m.end()
    raise AssertionError('unclosed div')

def apply(s):
    assert 'sc-top-cta' not in s and 'startCtaJs' not in s
    h0 = s.index('      <div class="fn-hero rounded-2xl border border-stone-200 bg-white p-6 shadow-sm" id="fnHero">')
    h1 = _close_div(s, h0)
    b0 = s.index('        <div class="canon-begin mt-3">', h0)
    assert b0 < h1
    b1 = _close_div(s, b0)
    begin = s[b0:b1]
    assert begin.count('tts-cta-btn') == 1 and 'id=' not in begin, begin
    copy = begin.replace('<div class="canon-begin mt-3">', '<div class="sc-hero-copy mt-3" id="scHeroCopy">', 1)
    copy = copy.replace('guide-jump-btn ', '').replace(' data-goto-tab="timeline"', '')
    s = s[:b0] + copy + s[b1:]
    moved = begin.replace('<div class="canon-begin mt-3">', '<div class="canon-begin sc-top-cta">', 1)
    # the canon picker moves with it and stays above the button
    pk = '        <div id="canonPickStartWrap" class="canon-pick mt-4"></div>'
    assert s.count(pk) == 1 and s.index(pk) > s.index('id="fnHero"')
    s = s.replace(pk + chr(10), '', 1)
    moved = pk.replace(' class="canon-pick mt-4"', ' class="canon-pick sc-top-pick"') + chr(10) + moved
    anchor = '        <div class="tts-au-listen-row sw-listen" id="ttsAuWelcome"></div>\n'
    assert s.count(anchor) == 1 and s.index(anchor) < s.index('id="fnHero"')
    s = s.replace(anchor, anchor + moved + '\n', 1)
    a = '  </style>\n  <script>function ttsMotion()'
    assert s.count(a) == 1
    s = s.replace(a, CSS + a, 1)
    assert s.count('</body>') == 1
    s = s.replace('</body>', JS + '</body>', 1)
    assert s.count('<div class="canon-begin') == 1 and s.index('sc-top-cta') < s.index('id="fnHero"') and s.count('<div id="canonPickStartWrap"') == 1 and s.index('<div id="canonPickStartWrap"') < s.index('<div class="canon-begin sc-top-cta"')
    return s
