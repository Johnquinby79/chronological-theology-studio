    // ---- Audio Reader (staging; tools/audio.js, added by tools/build_preview.py behind AUDIO_LIVE = False).
    // 1) Brian & Emma neural narration of each era lesson and each reading-block guide: one MP3 per era and voice
    //    (audio/era-<n>-<voice>.mp3, built by tools/audio_build.py) with exact segment times in audio/manifest.json.
    // 2) Human-recorded Berean Standard Bible audio (public domain) in the in-site reader for the 66 canonical books,
    //    streamed from openbible.com (every one of the 1,189 chapter URLs checked for each narrator offered).
    // 3) (added later the same day) Brian & Emma narration of the Start Here welcome, every Key Word Study card, every Red Thread and
    //    every era's Tradition Perspectives: sprites audio/<section>[-<n>]-<voice>.mp3 (tools/audio_build_extra.py), manifest "sections".
    // One <audio> element per kind; starting any audio pauses every other <audio> on the page.
    const AU = { man: null, manP: null, el: null, seg: null, mode: null, eraKey: null, blockId: null, wantPlay: false, timer: null };
    const AU_SPEEDS = [0.85, 1, 1.15, 1.25];
    const AU_KEY = 'tts-audio-v1';
    // Cache-busting (2026-12-11, John [pt182u]): AU_VER is the first 8 hex chars of the SHA-256 of this build's audio/manifest.json,
    // baked in by tools/build_preview.py, so a changed manifest (and the MP3s it describes) is fetched under a new ?v= URL.
    // Only same-site studio files are versioned; external URLs (human BSB audio on openbible.com) are left unchanged.
    const AU_VER = '__AUDIO_VER__';
    const auUrl = (p) => (AU_VER && !/^https?:/i.test(p) ? `${p}?v=${AU_VER}` : p);
    function auPrefs() { try { const p = JSON.parse(localStorage.getItem(AU_KEY) || '{}'); return { voice: p.voice === 'emma' ? 'emma' : 'brian', speed: AU_SPEEDS.includes(p.speed) ? p.speed : 1, narrator: BSB_NARRATORS.some((n) => n.id === p.narrator) ? p.narrator : BSB_NARRATORS[0].id }; } catch (e) { return { voice: 'brian', speed: 1, narrator: BSB_NARRATORS[0].id }; } }
    function auSave(patch) { const p = Object.assign(auPrefs(), patch); try { localStorage.setItem(AU_KEY, JSON.stringify(p)); } catch (e) {} return p; }
    function auFmt(t) { t = Math.max(0, Math.floor(t || 0)); return Math.floor(t / 60) + ':' + String(t % 60).padStart(2, '0'); }
    function auLoadManifest() {
      if (!AU.manP) AU.manP = fetch(auUrl('audio/manifest.json')).then((r) => { if (!r.ok) throw new Error('manifest ' + r.status); return r.json(); })
        .then((m) => { AU.man = m; auRefresh(); return m; }).catch((e) => { AU.manP = null; throw e; });
      return AU.manP;
    }
    function auEraKey(eraId) { if (!AU.man) return null; for (const k of Object.keys(AU.man.brian)) if (AU.man.brian[k].id === eraId) return k; return null; }
    function auEraKeyOfBlock(bid) { if (!AU.man) return null; for (const k of Object.keys(AU.man.brian)) if (AU.man.brian[k].blocks[bid]) return k; return null; }
    function auSegOf(voice, eraKey, blockId) { const e = AU.man && AU.man[voice] && AU.man[voice][eraKey]; if (!e) return null; const s = blockId ? e.blocks[blockId] : e.era; return s ? { file: e.file, start: s.start, end: s.end, duration: s.duration, skips: [] } : null; }
    // Section sprites (manifest "sections": welcome, words, threads, lenses). Parts whose canon book the reader's canon hides are skipped:
    // seg.skips holds their absolute [start, end] ranges and seg.duration is the length actually heard.
    function auSecSeg(voice, sec, sid) {
      const x = AU.man && AU.man.sections && AU.man.sections[sec] && AU.man.sections[sec][voice]; const s = x && x.segments[sid]; if (!s) return null;
      const skips = (s.skip || []).filter((k) => typeof canonHas === 'function' && !canonHas(k.bk)).map((k) => [k.start, k.end]);
      const cut = skips.reduce((n, k) => n + (k[1] - k[0]), 0);
      return { file: s.file, start: s.start, end: s.end, duration: Math.max(0.1, s.duration - cut), skips, title: s.title };
    }
    function auCurSeg(voice) { return AU.mode === 'sec' ? auSecSeg(voice, AU.eraKey, AU.blockId) : auSegOf(voice, AU.eraKey, AU.blockId); }
    function auToRaw(eff) { let r = AU.seg.start + eff; for (const k of AU.seg.skips) if (r >= k[0]) r += k[1] - k[0]; return r; }
    function auEl() {
      if (AU.el) return AU.el;
      const a = new Audio(); a.preload = 'metadata'; a.className = 'tts-au-el';
      a.addEventListener('timeupdate', auTick); a.addEventListener('play', auRefresh); a.addEventListener('pause', auRefresh);
      a.addEventListener('ended', () => { AU.wantPlay = false; auRefresh(); });
      document.body.appendChild(a); AU.el = a; return a;
    }
    function auPos() {
      const a = AU.el; if (!a || !AU.seg) return 0; const t = a.currentTime; let p = t - AU.seg.start;
      for (const k of AU.seg.skips) p -= Math.max(0, Math.min(t, k[1]) - k[0]);
      return Math.min(AU.seg.duration, Math.max(0, p));
    }
    function auTick() {
      const a = AU.el; if (!a || !AU.seg) return;
      const k = AU.seg.skips.find((x) => a.currentTime >= x[0] && a.currentTime < x[1] - 0.02);
      if (k && !a.paused && k[1] < AU.seg.end - 0.05) a.currentTime = k[1];
      if ((a.currentTime >= AU.seg.end - 0.03 || (k && k[1] >= AU.seg.end - 0.05)) && !a.paused) { a.pause(); a.currentTime = AU.seg.end; AU.wantPlay = false; AU.atEnd = true; }
      auRefresh();
    }
    function auSeekTo(sec, play) {  // seconds from the start of the current segment
      const a = auEl(), seg = AU.seg; if (!seg) return Promise.resolve();
      const url = new URL(auUrl(seg.file), document.baseURI).href;
      const go = () => { a.currentTime = auToRaw(Math.min(Math.max(0, sec), seg.duration - 0.05)); a.playbackRate = auPrefs().speed; if (play) return a.play().catch(() => {}); };
      if (a.src !== url) {
        a.src = url;
        return new Promise((res) => { const on = () => { a.removeEventListener('loadedmetadata', on); res(go()); }; a.addEventListener('loadedmetadata', on); a.load(); });
      }
      if (a.readyState >= 1) return Promise.resolve(go());
      return new Promise((res) => { const on = () => { a.removeEventListener('loadedmetadata', on); res(go()); }; a.addEventListener('loadedmetadata', on); });
    }
    function auStart(mode, eraKey, blockId) {
      const voice = auPrefs().voice; const seg = mode === 'sec' ? auSecSeg(voice, eraKey, blockId) : auSegOf(voice, eraKey, blockId); if (!seg) return;
      const same = AU.mode === mode && AU.eraKey === eraKey && AU.blockId === blockId;
      AU.mode = mode; AU.eraKey = eraKey; AU.blockId = blockId; AU.seg = seg;
      const a = auEl();
      if (same && !a.paused) { a.pause(); AU.wantPlay = false; auRefresh(); return; }
      AU.wantPlay = true;
      const from = same && !AU.atEnd ? auPos() : 0; AU.atEnd = false;
      auSeekTo(from, true).then(auRefresh);
      auRefresh();
    }
    function auToggle() { const a = AU.el; if (!a || !AU.seg) return; if (a.paused) { if (AU.atEnd) { AU.atEnd = false; auSeekTo(0, true); } else { AU.wantPlay = true; a.play().catch(() => {}); } } else { AU.wantPlay = false; a.pause(); } }
    function auSetVoice(v) {
      const p = auSave({ voice: v });
      if (AU.seg) {
        const frac = AU.seg.duration ? auPos() / AU.seg.duration : 0; const playing = AU.el && !AU.el.paused;
        if (AU.el) AU.el.pause();
        AU.seg = auCurSeg(p.voice);
        auSeekTo(frac * AU.seg.duration, playing).then(auRefresh);
      }
      auRefresh();
    }
    function auCycleSpeed() { const p = auPrefs(); const n = AU_SPEEDS[(AU_SPEEDS.indexOf(p.speed) + 1) % AU_SPEEDS.length]; auSave({ speed: n }); if (AU.el) AU.el.playbackRate = n; if (BSB.el) BSB.el.playbackRate = n; auRefresh(); bsbRefresh(); }
    function auStop() { if (AU.el) AU.el.pause(); AU.mode = null; AU.seg = null; AU.eraKey = null; AU.blockId = null; AU.wantPlay = false; auRefresh(); }
    function auSpeedLabel(s) { return (s === 1 ? '1' : String(s)) + '×'; }
    const AU_PLAY_SVG = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8 5.5v13l10.5-6.5z" fill="currentColor"/></svg>';
    const AU_PAUSE_SVG = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 5h3.5v14H7zM13.5 5H17v14h-3.5z" fill="currentColor"/></svg>';
    const AU_SPK_SVG = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 9.5h3.5L12 5.5v13l-4.5-4H4z" fill="currentColor"/><path d="M15.5 9a4 4 0 0 1 0 6M18 6.5a7.5 7.5 0 0 1 0 11" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round"/></svg>';
    function auVoiceHtml() { const v = auPrefs().voice; return '<span class="tts-au-voice" role="group" aria-label="Narrator voice">' + ['brian', 'emma'].map((k) => '<button type="button" class="tts-au-v" data-au-voice="' + k + '" aria-pressed="' + (v === k) + '">' + (k === 'brian' ? 'Brian' : 'Emma') + '</button>').join('') + '</span>'; }
    function audioEraBarHtml(era) {
      return '<div class="tts-au-bar" data-au-era="' + era.id + '" role="region" aria-label="Listen to the ' + readerEsc(era.badge) + ' lesson">' +
        '<button type="button" class="tts-au-play" data-au-act="era" aria-label="Play era lesson">' + AU_PLAY_SVG + '</button>' +
        '<div class="tts-au-mid"><div class="tts-au-row"><span class="tts-au-label">Listen to Era Lesson</span><span class="tts-au-time">0:00 / –:––</span></div>' +
        '<input type="range" class="tts-au-seek" min="0" max="1000" value="0" step="1" aria-label="Seek in era lesson"></div>' +
        '<div class="tts-au-ctrls"><button type="button" class="tts-au-speed" aria-label="Playback speed">' + auSpeedLabel(auPrefs().speed) + '</button>' + auVoiceHtml() + '</div></div>';
    }
    function audioListenHtml(b) {
      return '<button type="button" class="tts-au-listen" data-au-block="' + b.id + '" aria-label="Listen to the guide for ' + readerEsc(b.ref) + '">' + AU_SPK_SVG + '<span>Listen</span></button>';
    }
    function audioSecListenHtml(sec, sid, label, cls) {
      return '<button type="button" class="tts-au-listen tts-au-listen-sec' + (cls ? ' ' + cls : '') + '" data-au-sec="' + sec + '" data-au-seg="' + sid + '" aria-label="' + readerEsc(label) + '">' + AU_SPK_SVG + '<span>Listen</span></button>';
    }
    function auMini() {
      let m = document.getElementById('ttsAuMini');
      if (!m) {
        m = document.createElement('div'); m.id = 'ttsAuMini'; m.className = 'tts-au-mini'; m.hidden = true; m.setAttribute('role', 'region'); m.setAttribute('aria-label', 'Reading guide audio');
        m.innerHTML = '<button type="button" class="tts-au-play" data-au-act="mini" aria-label="Play">' + AU_PLAY_SVG + '</button>' +
          '<div class="tts-au-mid"><div class="tts-au-row"><span class="tts-au-label tts-au-mini-title"></span><span class="tts-au-time">0:00 / 0:00</span></div>' +
          '<input type="range" class="tts-au-seek" min="0" max="1000" value="0" step="1" aria-label="Seek in reading guide"></div>' +
          '<div class="tts-au-ctrls"><button type="button" class="tts-au-speed" aria-label="Playback speed"></button><span class="tts-au-vslot"></span>' +
          '<button type="button" class="tts-au-close" aria-label="Close audio player">×</button></div>';
        document.body.appendChild(m);
      }
      return m;
    }
    function auPaint(root, active) {
      const a = AU.el, playing = active && a && !a.paused, p = auPrefs();
      const btn = root.querySelector('.tts-au-play'); if (btn) { btn.innerHTML = playing ? AU_PAUSE_SVG : AU_PLAY_SVG; btn.setAttribute('aria-label', (playing ? 'Pause' : 'Play') + (root.classList.contains('tts-au-bar') ? ' era lesson' : '')); btn.classList.toggle('is-playing', !!playing); }
      const dur = active ? AU.seg.duration : (root.dataset.auDur ? +root.dataset.auDur : null);
      const pos = active ? auPos() : 0;
      const t = root.querySelector('.tts-au-time'); if (t) t.textContent = auFmt(pos) + ' / ' + (dur ? auFmt(dur) : '–:––');
      const s = root.querySelector('.tts-au-seek'); if (s && document.activeElement !== s) s.value = dur ? Math.round(pos / dur * 1000) : 0;
      if (s) s.style.setProperty('--p', (dur ? pos / dur * 100 : 0) + '%');
      const sp = root.querySelector('.tts-au-speed'); if (sp) sp.textContent = auSpeedLabel(p.speed);
      root.querySelectorAll('.tts-au-v').forEach((x) => x.setAttribute('aria-pressed', String(x.dataset.auVoice === p.voice)));
    }
    function auRefresh() {
      const p = auPrefs();
      document.querySelectorAll('.tts-au-bar').forEach((bar) => {
        const k = auEraKey(bar.dataset.auEra); const seg = k && auSegOf(p.voice, k, null);
        if (seg) bar.dataset.auDur = seg.duration;
        auPaint(bar, AU.mode === 'era' && AU.eraKey === k && !!AU.seg);
      });
      document.querySelectorAll('.tts-au-listen').forEach((x) => { const on = x.dataset.auSec ? AU.mode === 'sec' && AU.eraKey === x.dataset.auSec && AU.blockId === x.dataset.auSeg : AU.mode === 'block' && AU.blockId === x.dataset.auBlock; x.classList.toggle('is-on', on); x.setAttribute('aria-pressed', String(on)); });
      const m = document.getElementById('ttsAuMini');
      if ((AU.mode === 'block' || AU.mode === 'sec') && AU.seg) {
        const mm = auMini(); mm.hidden = false;
        const b = AU.mode === 'block' ? readerBlock(AU.blockId) : null; mm.querySelector('.tts-au-mini-title').textContent = AU.mode === 'sec' ? (AU.seg.title || '') : (b ? b.ref : '');
        const slot = mm.querySelector('.tts-au-vslot'); if (!slot.firstChild) slot.innerHTML = auVoiceHtml();
        auPaint(mm, true);
      } else if (m) m.hidden = true;
    }
    function auClick(e) {
      const t = e.target && e.target.closest ? e.target : null; if (!t) return;
      const listen = t.closest('.tts-au-listen');
      if (listen && listen.dataset.auSec) { e.preventDefault(); auLoadManifest().then(() => auStart('sec', listen.dataset.auSec, listen.dataset.auSeg)).catch(() => {}); return; }
      if (listen) { e.preventDefault(); auLoadManifest().then(() => { const k = auEraKeyOfBlock(listen.dataset.auBlock); if (k) auStart('block', k, listen.dataset.auBlock); }).catch(() => {}); return; }
      const scope = t.closest('.tts-au-bar, .tts-au-mini'); if (!scope) return;
      const v = t.closest('.tts-au-v'); if (v) { auSetVoice(v.dataset.auVoice); return; }
      if (t.closest('.tts-au-speed')) { auCycleSpeed(); return; }
      if (t.closest('.tts-au-close')) { auStop(); return; }
      if (t.closest('.tts-au-play')) {
        if (scope.classList.contains('tts-au-bar')) { const eraId = scope.dataset.auEra; auLoadManifest().then(() => { const k = auEraKey(eraId); if (k) auStart('era', k, null); }).catch(() => {}); }
        else auToggle();
      }
    }
    function auSeekInput(e) {
      const s = e.target; if (!s.classList || !s.classList.contains('tts-au-seek') || s.closest('.rdr-audio')) return;
      const scope = s.closest('.tts-au-bar, .tts-au-mini');
      const frac = +s.value / 1000;
      if (scope.classList.contains('tts-au-bar')) {
        const eraId = scope.dataset.auEra;
        auLoadManifest().then(() => { const k = auEraKey(eraId); if (!k) return;
          if (!(AU.mode === 'era' && AU.eraKey === k)) { AU.mode = 'era'; AU.eraKey = k; AU.blockId = null; AU.seg = auSegOf(auPrefs().voice, k, null); }
          AU.atEnd = false; auSeekTo(frac * AU.seg.duration, AU.el && !AU.el.paused).then(auRefresh); });
      } else if (AU.seg) { AU.atEnd = false; auSeekTo(frac * AU.seg.duration, AU.el && !AU.el.paused).then(auRefresh); }
    }
    (function () { const w = document.getElementById('ttsAuWelcome'); if (w) w.innerHTML = audioSecListenHtml('welcome', 'start', 'Listen to the Start Here welcome'); })();
    document.addEventListener('click', auClick);
    document.addEventListener('input', auSeekInput);
    document.addEventListener('change', auSeekInput);
    // Only one clip at a time: starting any <audio> pauses the others.
    document.addEventListener('play', (e) => { document.querySelectorAll('audio').forEach((x) => { if (x !== e.target && !x.paused) x.pause(); }); if (AU.el && e.target !== AU.el) AU.wantPlay = false; }, true);
    // The era detail is re-rendered on status changes: repaint the bars after each render.
    // Also the Red Threads and Seminar views (Listen buttons on threads, traditions and word studies).
    (function () { ['eraDetailContainer', 'threadDetailContainer', 'seminarContentContainer'].forEach((id) => { const c = document.getElementById(id); if (c && window.MutationObserver) new MutationObserver(() => { if (!AU.man) auLoadManifest().catch(() => {}); auRefresh(); }).observe(c, { childList: true }); }); })();

    // ---- Human BSB audio in the reader (66 canonical books; openbible.com, public domain)
    const BSB_BOOKS = __BSB_BOOKS__;
    const BSB_NARRATORS = __BSB_NARRATORS__;
    const BSB = { el: null, slug: null, chs: [], ch: null, playing: false, name: '' };
    function bsbUrl(slug, ch, nid) { const b = BSB_BOOKS[slug], n = BSB_NARRATORS.find((x) => x.id === nid) || BSB_NARRATORS[0]; return b ? 'https://openbible.com/audio/' + n.dir + '/BSB_' + b + '_' + String(ch).padStart(3, '0') + n.suffix + '.mp3' : null; }
    function bsbEl() {
      if (BSB.el) return BSB.el;
      const a = new Audio(); a.preload = 'none'; a.className = 'bsb-au-el';
      a.addEventListener('timeupdate', bsbRefresh); a.addEventListener('play', bsbRefresh); a.addEventListener('pause', bsbRefresh); a.addEventListener('loadedmetadata', bsbRefresh);
      a.addEventListener('ended', () => { const i = BSB.chs.indexOf(BSB.ch); if (i >= 0 && i < BSB.chs.length - 1) { bsbLoad(BSB.chs[i + 1], true); if (typeof readerJump === 'function') readerJump(BSB.chs[i + 1]); } else bsbRefresh(); });
      document.body.appendChild(a); BSB.el = a; return a;
    }
    function bsbLoad(ch, play) {
      const a = bsbEl(); BSB.ch = ch; a.pause();
      a.src = bsbUrl(BSB.slug, ch, auPrefs().narrator); a.playbackRate = auPrefs().speed;
      if (play) { a.preload = 'auto'; a.play().then(() => { a.playbackRate = auPrefs().speed; }).catch(() => {}); } else { a.preload = 'none'; }
      bsbRefresh();
    }
    function audioReaderShow(p, chs, book) {
      const box = reader.el && reader.el.querySelector('.rdr-audio'); if (!box) return;
      if (BSB.el) BSB.el.pause();
      if (!BSB_BOOKS[p.slug] || book.tr !== 'BSB' || !chs.length) {
        BSB.slug = null; BSB.chs = []; BSB.ch = null;
        box.innerHTML = '<p class="rdr-au-note">Human BSB audio covers the 66 canonical books.</p>'; box.hidden = false; return;
      }
      BSB.slug = p.slug; BSB.chs = chs.slice(); BSB.name = book.book || p.label;
      const nar = auPrefs().narrator;
      box.innerHTML = '<div class="rdr-au-bar">' +
        '<button type="button" class="tts-au-play" data-bsb-act="play" aria-label="Play chapter audio">' + AU_PLAY_SVG + '</button>' +
        '<div class="tts-au-mid"><div class="tts-au-row"><span class="tts-au-label rdr-au-ch"></span><span class="tts-au-time">0:00 / –:––</span></div>' +
        '<input type="range" class="tts-au-seek" min="0" max="1000" value="0" step="1" aria-label="Seek in chapter audio"></div>' +
        '<div class="tts-au-ctrls"><button type="button" class="tts-au-speed" data-bsb-act="speed" aria-label="Playback speed">' + auSpeedLabel(auPrefs().speed) + '</button>' +
        (BSB_NARRATORS.length > 1 ? '<select class="rdr-au-nar" aria-label="Narrator">' + BSB_NARRATORS.map((n) => '<option value="' + n.id + '"' + (n.id === nar ? ' selected' : '') + '>' + n.name + '</option>').join('') + '</select>' : '') + '</div></div>' +
        '<p class="rdr-au-credit">Human audio: Berean Standard Bible, Public Domain · Occasional phrasing may vary slightly from the updated text.</p>';
      box.hidden = false;
      bsbLoad(chs[0], false);
    }
    function audioReaderClose() { if (BSB.el) { BSB.el.pause(); BSB.el.removeAttribute('src'); BSB.el.load(); } BSB.slug = null; BSB.chs = []; BSB.ch = null; }
    function bsbRefresh() {
      const box = reader.el && reader.el.querySelector('.rdr-audio .rdr-au-bar'); if (!box || !BSB.el) return;
      const a = BSB.el, playing = !a.paused;
      const btn = box.querySelector('.tts-au-play'); btn.innerHTML = playing ? AU_PAUSE_SVG : AU_PLAY_SVG; btn.setAttribute('aria-label', (playing ? 'Pause' : 'Play') + ' chapter audio'); btn.classList.toggle('is-playing', playing);
      box.querySelector('.rdr-au-ch').textContent = (BSB.slug === 'psalms' ? 'Psalm ' : BSB.name + ' ') + BSB.ch;
      const d = isFinite(a.duration) ? a.duration : 0;
      box.querySelector('.tts-au-time').textContent = auFmt(a.currentTime) + ' / ' + (d ? auFmt(d) : '–:––');
      const s = box.querySelector('.tts-au-seek'); if (document.activeElement !== s) s.value = d ? Math.round(a.currentTime / d * 1000) : 0; s.style.setProperty('--p', (d ? a.currentTime / d * 100 : 0) + '%');
      box.querySelector('.tts-au-speed').textContent = auSpeedLabel(auPrefs().speed);
    }
    document.addEventListener('click', (e) => {
      const t = e.target && e.target.closest ? e.target : null; if (!t) return;
      const box = t.closest('.rdr-audio');
      if (box && BSB.slug) {
        if (t.closest('[data-bsb-act="play"]')) { const a = bsbEl(); if (a.paused) { a.preload = 'auto'; a.playbackRate = auPrefs().speed; a.play().catch(() => {}); } else a.pause(); }
        else if (t.closest('[data-bsb-act="speed"]')) auCycleSpeed();
        return;
      }
      const pill = t.closest('.rdr-pill');  // a chapter pill loads that chapter's audio (keeps playing if it was playing)
      if (pill && BSB.slug && BSB.el) { const c = +pill.dataset.rdrCh; if (BSB.chs.includes(c) && c !== BSB.ch) bsbLoad(c, !BSB.el.paused); }
    });
    document.addEventListener('input', (e) => { const s = e.target; if (s.classList && s.classList.contains('tts-au-seek') && s.closest('.rdr-audio') && BSB.el && isFinite(BSB.el.duration)) { BSB.el.currentTime = +s.value / 1000 * BSB.el.duration; bsbRefresh(); } });
    document.addEventListener('change', (e) => { const s = e.target; if (s.classList && s.classList.contains('rdr-au-nar') && BSB.slug) { const playing = BSB.el && !BSB.el.paused; const pos = BSB.el ? BSB.el.currentTime : 0; auSave({ narrator: s.value }); bsbLoad(BSB.ch, playing); } });
