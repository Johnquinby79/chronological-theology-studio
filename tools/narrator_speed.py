# Brian & Emma narration plays 11% faster in the browser (2026-12-14, John [pt360u]/[pt364u]; raised from 9% to 11% by John [pt370u]): effective playbackRate = speed pill value x 1.11 on the lesson / guide
# narration player (AU) only. NOT applied to John's creator clip (AU mode 'sec', era key 'creator': stays at the pill value x 1.0) and NOT to the Bible chapter
# read-alouds (BSB player, a separate element). The speed pill labels stay as they are (1x, 1.15x ... are relative to the new baseline); preservesPitch is on.
# build_preview.py patches tools/audio.js with apply() only when NARRATOR_SPEED_LIVE (or a staging build) is on, so a live build with the flag False is byte-identical.
RATE = 1.11
HELPER = '''    // Narrator speed (tools/narrator_speed.py): Brian / Emma lesson + guide narration plays 11% faster than the pill value; John's creator clip and the BSB chapter audio do not.
    const AU_NARR_RATE = 1.11;
    function auRate() { const sp = auPrefs().speed; return (AU.mode === 'sec' && AU.eraKey === 'creator') ? sp : Math.round(sp * AU_NARR_RATE * 1e6) / 1e6; }
    function auApplyRate(a) {
      try { a.preservesPitch = true; a.webkitPreservesPitch = true; a.mozPreservesPitch = true; } catch (e) { /* older browsers */ }
      const r = auRate(); if (Math.abs(a.playbackRate - r) > 1e-9) a.playbackRate = r;
      if (a.defaultPlaybackRate !== r) { try { a.defaultPlaybackRate = r; } catch (e) { /* ignore */ } }
    }
'''
def apply(js):
    def rep(old, new):
        nonlocal js
        assert js.count(old) == 1, (old[:70], js.count(old))
        js = js.replace(old, new)
    rep("    function auEl() {\n", HELPER + "    function auEl() {\n")
    # some browsers reset playbackRate on a src change or when playback starts: re-apply on every media event that can follow one
    rep("a.addEventListener('timeupdate', auTick); a.addEventListener('play', auRefresh);",
        "a.addEventListener('timeupdate', auTick); ['loadstart', 'loadedmetadata', 'play', 'playing', 'seeked'].forEach((ev) => a.addEventListener(ev, () => auApplyRate(a))); auApplyRate(a); a.addEventListener('play', auRefresh);")
    rep("a.playbackRate = auPrefs().speed; if (play) return a.play()", "auApplyRate(a); if (play) return a.play()")
    rep("if (AU.el) AU.el.playbackRate = n; if (BSB.el)", "if (AU.el) auApplyRate(AU.el); if (BSB.el)")
    return js
