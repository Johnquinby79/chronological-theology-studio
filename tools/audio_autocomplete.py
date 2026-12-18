# Audio auto-complete (staging only, 2026-12-18; John [t545u]: "When listening to the audio and a chapter is complete, it automatically progresses to the next chapter
# but the one that was just completed does not get checked off. It does when you swipe or click the CTA at the end of the chapter but not when audio completes and progresses to the next.").
# AUDIO_AUTOCOMPLETE_LIVE = False in tools/build_preview.py: /preview/ and /preview/es/ only; a --live build is unchanged. TTS_NO_AUDIO_AUTOCOMPLETE=1: staging without it.
#
# Root cause: the reader chapter audio's 'ended' handler (tools/audio.js, the same on /es/ with the BLL audio) loads the next chapter and calls
# readerJump(next). Since chapter swipe, readerJump only peeks: "peeking never checks or unchecks anything". Only cswFwd() (swipe left, the
# "Complete & Next" button, the Right arrow) checks the chapter off. On the last chapter of a passage the handler just refreshes the player.
#
# Fix: inside the chapter swipe closure a helper ttsAudioChapterDone(ch) is exposed. It checks chapter ch of the passage on screen with the same
# steps cswFwd uses (ccSet, ccSettle, ccRefresh, ccToast) but never moves the reader, so the audio's own auto-advance stays exactly as before.
# A capture-phase 'ended' listener on document runs before the audio element's own handler, while BSB.ch is still the chapter that finished.
# Only a natural 'ended' of the reader chapter audio element counts; pause, seek, errors and manual chapter changes do not fire 'ended'.
HOOK_ANCHOR = '      function cswBack() {\n'
HOOK = '''      // Audio auto-complete (staging; tools/audio_autocomplete.py): check off chapter ch of the passage on screen, exactly as cswFwd does, without moving.
      window.ttsAudioChapterDone = function (ch) {
        try {
          if (!on() || reader.loading || !reader.cs || !reader.prog || !reader.prog.chDone) return false;
          const i = reader.idx, p = reader.passages[i]; if (!p) return false;
          ch = +ch; if (!chsShown().includes(ch) || !p.chs.includes(ch)) return false;
          if (ccIs(i, ch)) return true;  // already checked: nothing to change (no double count, no unchecking)
          ccSet(i, ch, true);
          let msg = '✓ ' + lbl(p, ch) + ' completed';
          if (ccSettle() === 'done') msg += ' · Reading complete 🎉';
          ccRefresh(); ccToast(msg, 'ok');
          return true;
        } catch (e) { return false; }
      };
'''
JS = '''<script id="ttsAudioAutoCompleteJs">
  // ---- Audio auto-complete (staging; tools/audio_autocomplete.py, added by tools/build_preview.py behind AUDIO_AUTOCOMPLETE_LIVE = False).
  // John reported on 2026-12-18 that when chapter audio finishes and moves on to the next chapter, the finished chapter is not checked off,
  // while swiping left or tapping "Complete & Next" does check it off. When the reader chapter audio reaches its natural end, the chapter that
  // finished is checked off through the chapter swipe completion steps (chip check mark, "n of m checked" count and bar, block Done when every
  // chapter is checked, streaks and badges, saved progress and Sync), then the audio moves on to the next chapter as before. The last chapter of
  // a passage or of the whole reading is checked off too. Pause, seeking, errors and manual chapter changes never check anything off.
  (function () {
    'use strict';
    if (typeof BSB === 'undefined') return;
    const A = { done: 0, log: [] };
    const note = (s) => { A.log.push(Math.round(performance.now()) + ' ' + s); if (A.log.length > 40) A.log.shift(); };
    document.addEventListener('ended', (e) => {
      try {
        if (!BSB.el || e.target !== BSB.el || !BSB.slug || BSB.ch == null) return;
        if (!reader || !reader.el) return;
        const ch = BSB.ch;
        if (typeof window.ttsAudioChapterDone === 'function' && window.ttsAudioChapterDone(ch)) { A.done++; note('checked ' + ch); } else note('not checked ' + ch);
      } catch (err) { /* never disturb playback */ }
    }, true);
    window.ttsAudioAutoComplete = { state: () => ({ done: A.done, log: A.log.slice() }) };
  })();
</script>
'''
def apply(s, lang="en"):
    assert 'id="ttsAudioAutoCompleteJs"' not in s, 'audio auto-complete already applied'
    assert s.count(HOOK_ANCHOR) == 1, ('audio_autocomplete anchor', s.count(HOOK_ANCHOR))
    assert s.count('</body>') == 1, ('audio_autocomplete', s.count('</body>'))
    s = s.replace(HOOK_ANCHOR, HOOK + HOOK_ANCHOR, 1)
    return s.replace('</body>', JS + '</body>', 1)
