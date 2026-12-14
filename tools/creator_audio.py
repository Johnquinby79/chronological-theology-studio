# "Listen to John" pill on the About the creator card (2026-12-14): John's own recording of the card text, preview/audio/creator-john.mp3 (denoised version B, DeepFilterNet, John picked it [pt352u]).
# While John's clip is the current audio, the mini player shows a "Read by John" label instead of the Brian/Emma voice buttons; other audio is unchanged.
# Staging only until CREATOR_AUDIO_LIVE = True in tools/build_preview.py (TTS_NO_CREATOR_AUDIO=1 builds staging without it).
# The pill uses the welcome Listen pill's markup and classes (tools/audio.js audioSecListenHtml: button.tts-au-listen.tts-au-listen-sec in a
# .tts-au-listen-row) and plays through the same shared player (mini player, seek, speed, one clip at a time). preview/audio/manifest.json is NOT changed,
# so the baked audio cache-buster AU_VER stays the same on staging and live: the "creator" section (both narrator slots point to John's one recording)
# is added to the loaded manifest in the browser. Runs after tools/creator_note.py, which places the card. The header is untouched.
CSS = r'''
    /* Listen to John pill on the About the creator card (tools/creator_audio.py) */
    #creatorNote .cn-listen { margin: -0.35rem 0 0.9rem; }
    #creatorNote .cn-enjoy { margin-top: 0.5rem !important; }
    @media (max-width: 480px) { #creatorNote .cn-listen { justify-content: center; margin-top: -0.4rem; } }
    /* While John's clip plays, the mini player shows "Read by John" instead of the Brian/Emma buttons (other audio keeps them) */
    #ttsAuMini .cn-readby { display: inline-flex; align-items: center; font-size: 0.72rem; font-weight: 600; line-height: 1; border-radius: 9999px; border: 1px solid #57534e; color: #f5f5f4; padding: 0.35rem 0.65rem; min-height: 1.75rem; white-space: nowrap; }
    #ttsAuMini .cn-readby[hidden], #ttsAuMini .tts-au-voice[hidden] { display: none; }
'''
JS = r'''
    // ---- Listen to John: About the creator card audio (tools/creator_audio.py, staging only)
    (function () {
      const FILE = 'audio/creator-john.mp3', DUR = __DUR__, BYTES = __BYTES__;
      function addSection() {
        try {
          if (typeof AU === 'undefined' || !AU.man || !AU.man.sections || AU.man.sections.creator) return;
          const one = () => ({ files: { [FILE]: { duration: DUR, bytes: BYTES } }, segments: { about: { file: FILE, title: 'About the creator (read by John)', start: 0.0, end: DUR, duration: DUR } } });
          AU.man.sections.creator = { brian: one(), emma: one() };
        } catch (e) { /* the pill simply does nothing if the player is unavailable */ }
      }
      if (typeof auLoadManifest === 'function') {
        const _load = auLoadManifest;
        auLoadManifest = function () { return _load.apply(this, arguments).then((m) => { addSection(); return m; }); };
      }
      function addPill() {
        const card = document.getElementById('creatorNote'), h = document.getElementById('creatorNoteH');
        if (!card || !h || document.getElementById('ttsAuCreator')) return;
        const spk = (typeof AU_SPK_SVG === 'string') ? AU_SPK_SVG : '';
        const row = document.createElement('div'); row.className = 'tts-au-listen-row cn-listen'; row.id = 'ttsAuCreator';
        row.innerHTML = '<button type="button" class="tts-au-listen tts-au-listen-sec" data-au-sec="creator" data-au-seg="about" aria-label="Listen to John reading About the creator">' + spk + '<span>Listen to John</span></button>';
        h.insertAdjacentElement('afterend', row);
      }
      addPill();
      if (!document.getElementById('ttsAuCreator')) document.addEventListener('DOMContentLoaded', addPill);
      // mini player: "Read by John" label in place of the Brian/Emma voice buttons while the creator clip is the current audio
      function paintVoiceSlot() {
        try {
          const m = document.getElementById('ttsAuMini'); const slot = m && m.querySelector('.tts-au-vslot'); if (!slot) return;
          const john = typeof AU !== 'undefined' && AU.mode === 'sec' && AU.eraKey === 'creator' && !!AU.seg;
          let lab = slot.querySelector('.cn-readby');
          if (john && !lab) { lab = document.createElement('span'); lab.className = 'cn-readby'; lab.textContent = 'Read by John'; slot.appendChild(lab); }
          if (lab) lab.hidden = !john;
          slot.querySelectorAll('.tts-au-voice').forEach((v) => { v.hidden = john; });
        } catch (e) { /* leave the player as it is */ }
      }
      if (typeof auRefresh === 'function') {
        const _refresh = auRefresh;
        auRefresh = function () { const out = _refresh.apply(this, arguments); paintVoiceSlot(); return out; };
      }
      paintVoiceSlot();
    })();
'''
ENJOY_AFTER = 'my way of giving back some time, talent, and treasure.</p>\n'
def add_enjoy(s):
    # John [pt354u]: "Enjoy." as its own short closing line after the card text, tied to CREATOR_AUDIO_LIVE so it goes live with his recording.
    assert s.count(ENJOY_AFTER) == 1 and 'id="creatorNote"' in s, ('creator_audio enjoy anchor', s.count(ENJOY_AFTER))
    return s.replace(ENJOY_AFTER, ENJOY_AFTER + '              <p class="cn-enjoy">Enjoy.</p>\n')
def apply(s, duration, size):
    s = add_enjoy(s)
    anchor = '  </style>\n  <script>function ttsMotion()'
    assert s.count(anchor) == 1, ('creator_audio css anchor', s.count(anchor))
    s = s.replace(anchor, CSS + anchor)
    end = '  </' + 'script>\n</body>'
    assert s.count(end) == 1, ('creator_audio js anchor', s.count(end))
    js = JS.replace('__DUR__', repr(round(duration, 3))).replace('__BYTES__', str(size))
    s = s.replace(end, js + end)
    assert 'id="creatorNoteH"' in s, 'creator card missing'
    return s
