# Shareable "digital business card" for the About the creator card (2026-12-14, John approved [pt357u]). Staging only until CREATOR_SHARE_LIVE = True in tools/build_preview.py.
# Pieces:
#  1. a standalone creator page: preview/creator/index.html on staging, creator/index.html when live (headshot, note, tap-to-play "Listen to John", Start reading, Share, QR code);
#  2. a link-preview image creator-card.png (1200x630) with og:/twitter: tags and Person JSON-LD on that page;
#  3. a Share button and a QR code button on the About the creator card in the main page (Web Share API, copy-link fallback with a "Link copied" toast; ?ref=creator-share);
#  4. a QR code (static SVG + PNG, made locally with the Python segno library, never a third-party QR service; encodes <creator page>?ref=qr).
# The build (tools/build_preview.py) only templates text; the static assets are made by:  <python with segno + Pillow> tools/creator_share.py --assets
#   staging assets  -> preview/creator/creator-card.png, qr.svg, qr.png      (QR -> https://theologytimeline.com/preview/creator/?ref=qr)
#   live-flip QR    -> tools/creator_share_live/qr.svg, qr.png               (QR -> https://theologytimeline.com/creator/?ref=qr; copied to creator/ only by a --live build with CREATOR_SHARE_LIVE = True)
# Relative paths work on both builds (page at preview/ or /): creator/qr.svg, creator/qr.png, ../john-quinby-creator.webp, ../audio/creator-john.mp3, ../ (the timeline).
import html, json, os, shutil, sys
E = html.escape
TOOLS = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.dirname(TOOLS)
sys.path.insert(0, TOOLS)
SITE = 'https://theologytimeline.com'
NAME = 'John Quinby'
SITE_NAME = 'Theology Timeline Studio'
ROLE = 'Creator of Theology Timeline Studio'
TAGLINE = 'A free-to-use, chronological Bible study'
TITLE = 'John Quinby, creator of Theology Timeline Studio'
DESC = 'Meet John Quinby, creator of Theology Timeline Studio, a free-to-use, non-denominational, chronological Bible study. Hear his note, then start reading from Creation to Revelation.'
SHARE_TITLE = 'John Quinby: creator of Theology Timeline Studio'
SHARE_TEXT = 'Meet John, the creator of Theology Timeline Studio, a free-to-use, chronological Bible study. Tap to hear his note.'
FB = 'https://www.facebook.com/theologytimelinestudio'
OG_ALT = 'John Quinby, creator of Theology Timeline Studio: his photo beside his name, the site name and the line A free-to-use, chronological Bible study'
OG_VER = '1'
def page_url(live): return SITE + ('/creator/' if live else '/preview/creator/')

CSS_CARD = r'''
    /* Share + QR on the About the creator card (tools/creator_share.py) */
    #creatorNote .cn-actions { display: flex; flex-wrap: wrap; gap: 0.5rem; margin-top: 0.9rem; }
    #creatorNote .cn-btn, #ccQrDialog .cn-btn { display: inline-flex; align-items: center; justify-content: center; gap: 0.4rem; min-height: 2.5rem; padding: 0.45rem 0.95rem; font: 600 0.875rem/1.2 Inter, system-ui, sans-serif; color: #1c1917; background: #fff; border: 1px solid #a8a29e; border-radius: 9999px; text-decoration: none; cursor: pointer; }
    #creatorNote .cn-btn:hover, #ccQrDialog .cn-btn:hover { border-color: #F7931A; background: #fff7ed; }
    #creatorNote .cn-btn:focus-visible, #ccQrDialog .cn-btn:focus-visible { outline: 3px solid #1d4ed8; outline-offset: 2px; }
    #creatorNote .cn-btn svg, #ccQrDialog .cn-btn svg { width: 1.1rem; height: 1.1rem; flex: 0 0 auto; }
    #creatorNote .cn-actions a.cn-open { align-self: center; font-size: 0.8125rem; }
    #ccQrDialog { position: fixed; inset: 0; z-index: 80; display: flex; align-items: center; justify-content: center; padding: 1rem; background: rgba(12, 10, 9, 0.6); }
    #ccQrDialog[hidden] { display: none; }
    #ccQrDialog .cc-panel { width: min(20rem, 100%); max-height: calc(100vh - 2rem); overflow-y: auto; padding: 1.1rem; border: 1px solid #d6d3d1; border-radius: 1rem; background: #fff; color: #1c1917; box-shadow: 0 20px 50px rgba(0, 0, 0, 0.35); text-align: center; }
    #ccQrDialog h3 { margin: 0 0 0.25rem; font: 600 1.15rem/1.3 Newsreader, Georgia, serif; }
    #ccQrDialog p { margin: 0.25rem 0 0; font-size: 0.8125rem; line-height: 1.45; color: #44403c; }
    #ccQrDialog .cc-qr-img { display: block; width: 13.5rem; height: 13.5rem; max-width: 100%; margin: 0.75rem auto; border: 1px solid #e7e5e4; border-radius: 0.5rem; background: #fff; }
    #ccQrDialog .cc-qr-row { display: flex; flex-wrap: wrap; gap: 0.5rem; justify-content: center; margin-top: 0.75rem; }
    #ccToast { position: fixed; left: 50%; bottom: 5.5rem; transform: translateX(-50%); z-index: 70; max-width: calc(100vw - 2rem); padding: 0.55rem 1rem; border-radius: 9999px; background: #1c1917; color: #fff; font: 600 0.875rem/1.2 Inter, system-ui, sans-serif; box-shadow: 0 6px 20px rgba(0, 0, 0, 0.3); }
    #ccToast[hidden] { display: none; }
'''
ICON_SHARE = '<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M12 15V4m0 0L8 8m4-4 4 4"/><path d="M5 12v6a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2v-6"/></svg>'
ICON_QR = '<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"><rect x="3.5" y="3.5" width="6.5" height="6.5" rx="1"/><rect x="14" y="3.5" width="6.5" height="6.5" rx="1"/><rect x="3.5" y="14" width="6.5" height="6.5" rx="1"/><path d="M14 14h2.5v2.5H14zM18 18h2.5v2.5H18zM18 14h2.5M14 18v2.5"/></svg>'
ICON_DL = '<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M12 4v11m0 0-4-4m4 4 4-4"/><path d="M5 19h14"/></svg>'

# Shared script (used inside both the main page and the creator page): Share, copy-link fallback + toast, QR dialog.
JS_SHARE = r'''
    (function () {
      const SHARE = { title: __SHARE_TITLE__, text: __SHARE_TEXT__, url: __SHARE_URL__ };
      function toast(msg) {
        let t = document.getElementById('ccToast');
        if (!t) { t = document.createElement('div'); t.id = 'ccToast'; t.setAttribute('role', 'status'); t.setAttribute('aria-live', 'polite'); t.hidden = true; document.body.appendChild(t); }
        t.textContent = msg; t.hidden = false; clearTimeout(t._h); t._h = setTimeout(() => { t.hidden = true; }, 2600);
      }
      function copyText(txt) {
        if (navigator.clipboard && window.isSecureContext) return navigator.clipboard.writeText(txt);
        return new Promise((res, rej) => {
          try { const a = document.createElement('textarea'); a.value = txt; a.setAttribute('readonly', ''); a.style.cssText = 'position:fixed;top:0;left:0;opacity:0'; document.body.appendChild(a); a.select(); a.setSelectionRange(0, txt.length); const ok = document.execCommand('copy'); a.remove(); ok ? res() : rej(new Error('copy failed')); } catch (e) { rej(e); }
        });
      }
      async function share() {
        if (navigator.share) {
          try { await navigator.share(SHARE); return; } catch (e) { if (e && e.name === 'AbortError') return; /* any other error: fall back to copying the link */ }
        }
        try { await copyText(SHARE.url); toast('Link copied'); } catch (e) { window.prompt('Copy this link:', SHARE.url); }
      }
      document.querySelectorAll('[data-cc-share]').forEach((b) => b.addEventListener('click', share));
      // QR panel: a plain role="dialog" overlay (no dialog element on the page): Escape, outside tap and Close dismiss it; focus moves in and returns to the button
      const dlg = document.getElementById('ccQrDialog'); let from = null;
      function openQr(btn) { if (!dlg) return; from = btn; dlg.hidden = false; const c = dlg.querySelector('[data-cc-qr-close]'); if (c) c.focus(); }
      function closeQr() { if (!dlg || dlg.hidden) return; dlg.hidden = true; if (from && from.focus) from.focus(); }
      document.querySelectorAll('[data-cc-qr]').forEach((b) => b.addEventListener('click', () => openQr(b)));
      if (dlg) {
        dlg.querySelectorAll('[data-cc-qr-close]').forEach((b) => b.addEventListener('click', closeQr));
        dlg.addEventListener('click', (e) => { if (e.target === dlg) closeQr(); });
        dlg.addEventListener('keydown', (e) => {
          if (e.key === 'Escape') { e.preventDefault(); closeQr(); return; }
          if (e.key !== 'Tab') return;
          const f = [...dlg.querySelectorAll('a[href], button')]; if (!f.length) return;
          const first = f[0], last = f[f.length - 1];
          if (e.shiftKey && document.activeElement === first) { e.preventDefault(); last.focus(); } else if (!e.shiftKey && document.activeElement === last) { e.preventDefault(); first.focus(); }
        });
      }
    })();
'''
def share_js(live):
    u = page_url(live) + '?ref=creator-share'
    return (JS_SHARE.replace('__SHARE_TITLE__', json.dumps(SHARE_TITLE)).replace('__SHARE_TEXT__', json.dumps(SHARE_TEXT)).replace('__SHARE_URL__', json.dumps(u)))
def qr_dialog(live, page=False):
    shown = page_url(live).replace('https://', '')
    return ('<div id="ccQrDialog" hidden>\n<div class="cc-panel" role="dialog" aria-modal="true" aria-labelledby="ccQrH">\n'
            '  <h3 id="ccQrH">QR code</h3>\n'
            '  <p>Scan with a phone camera to open the creator page.</p>\n'
            '  <img class="cc-qr-img" src="__QR_SVG__" width="216" height="216" alt="QR code that opens the Theology Timeline Studio creator page (' + E(shown) + ')" />\n'
            '  <p>' + E(shown) + '</p>\n'
            '  <div class="cc-qr-row">\n'
            '    <a class="cn-btn" href="__QR_PNG__" download="theology-timeline-studio-creator-qr.png">' + ICON_DL + 'Download QR (PNG)</a>\n'
            + ('__SAVE_CARD__' if page else '') +
            '    <button type="button" class="cn-btn" data-cc-qr-close>Close</button>\n'
            '  </div>\n'
            '</div>\n</div>\n')
def apply(s, live):
    # --- the card in the main page (preview/index.html or index.html)
    end = '</a></p>\n            </div>\n          </div>\n        </section>\n'
    assert s.count(end) >= 1 and 'id="creatorNote"' in s, ('creator_share card anchor', s.count(end))
    i = s.index('id="creatorNote"'); j = s.index(end, i)
    actions = ('</a></p>\n'
               '              <div class="cn-actions">\n'
               '                <button type="button" class="cn-btn" data-cc-share>' + ICON_SHARE + 'Share</button>\n'
               '                <button type="button" class="cn-btn" data-cc-qr aria-haspopup="dialog">' + ICON_QR + 'QR code</button>\n'
               '                <a class="cn-open" href="creator/">Open the shareable card</a>\n'
               '              </div>\n'
               '            </div>\n          </div>\n        </section>\n')
    dlg = qr_dialog(live).replace('__QR_SVG__', 'creator/qr.svg').replace('__QR_PNG__', 'creator/qr.png')
    s = s[:j] + actions + ''.join('        ' + ln + '\n' for ln in dlg.rstrip('\n').split('\n')) + s[j + len(end):]
    anchor = '  </style>\n  <script>function ttsMotion()'
    assert s.count(anchor) == 1, ('creator_share css anchor', s.count(anchor))
    s = s.replace(anchor, CSS_CARD + anchor)
    tail = '  </' + 'script>\n</body>'
    assert s.count(tail) == 1, ('creator_share js anchor', s.count(tail))
    return s.replace(tail, '    // ---- Share + QR code on the About the creator card (tools/creator_share.py)' + share_js(live) + tail)

# ---------------------------------------------------------------- the standalone creator page
PAGE_CSS = r'''
    *, *::before, *::after { box-sizing: border-box; }
    html { -webkit-text-size-adjust: 100%; }
    body { margin: 0; font-family: Inter, system-ui, -apple-system, 'Segoe UI', Roboto, sans-serif; background: #FBF9F5; color: #1c1917; line-height: 1.5; overflow-x: hidden; }
    .sr-only { position: absolute; width: 1px; height: 1px; padding: 0; margin: -1px; overflow: hidden; clip: rect(0, 0, 0, 0); white-space: nowrap; border: 0; }
    .banner { background: #fef3c7; color: #78350f; font-size: 0.8125rem; padding: 0.5rem 1rem; text-align: center; }
    .banner a { color: #78350f; }
    header { background: #4A4A4A; }
    .brand { display: flex; align-items: center; gap: 0.75rem; max-width: 40rem; margin: 0 auto; padding: 1rem; color: #fff; text-decoration: none; }
    .brand svg { width: 2.75rem; height: 2.75rem; flex: 0 0 auto; }
    .brand strong { display: block; font: 600 1.35rem/1.15 Newsreader, Georgia, serif; }
    .brand span { display: block; margin-top: 0.15rem; font-size: 0.8125rem; color: #D4D4D4; }
    main { max-width: 40rem; margin: 0 auto; padding: 1.25rem 1rem 2rem; }
    .card { background: #fff; border: 1px solid #e7e5e4; border-radius: 1.25rem; padding: 1.5rem 1.25rem; box-shadow: 0 1px 3px rgba(0, 0, 0, 0.08); text-align: center; }
    .photo { width: 9.5rem; height: 9.5rem; border-radius: 1.25rem; object-fit: cover; border: 1px solid #e7e5e4; background: #a8a8a8; margin: 0 auto; display: block; }
    .kicker { margin: 1rem 0 0; font-size: 0.75rem; font-weight: 600; letter-spacing: 0.06em; text-transform: uppercase; color: #075985; }
    h1 { margin: 0.15rem 0 0; font: 600 2rem/1.15 Newsreader, Georgia, serif; }
    .role { margin: 0.2rem 0 0; font-size: 0.9375rem; color: #57534e; }
    .note { margin-top: 1rem; text-align: left; }
    .note p { margin: 0 0 0.65rem; font-size: 1rem; line-height: 1.65; color: #292524; }
    .note p.enjoy { margin: 0; font-weight: 600; }
    .btn { display: flex; align-items: center; justify-content: center; gap: 0.5rem; width: 100%; min-height: 3.25rem; padding: 0.7rem 1rem; border-radius: 9999px; border: 2px solid transparent; font: 600 1.05rem/1.2 Inter, system-ui, sans-serif; text-decoration: none; cursor: pointer; }
    .btn svg { width: 1.35rem; height: 1.35rem; flex: 0 0 auto; }
    .btn:focus-visible { outline: 3px solid #1d4ed8; outline-offset: 2px; }
    .btn-listen { margin-top: 1.1rem; background: #1c1917; color: #fff; }
    .btn-listen svg { color: #F7931A; }
    .btn-listen:hover { background: #292524; }
    .btn-listen.is-on { background: #fff7ed; color: #9a3412; border-color: #F7931A; }
    .progress { height: 0.35rem; margin-top: 0.6rem; border-radius: 9999px; background: #e7e5e4; overflow: hidden; }
    .progress > i { display: block; height: 100%; width: 0; background: #F7931A; }
    .time { margin-top: 0.3rem; font-size: 0.75rem; color: #57534e; text-align: center; }
    .btn-start { margin-top: 0.9rem; background: #F7931A; color: #1c1917; }
    .btn-start:hover { background: #fbab45; }
    .row { display: flex; gap: 0.6rem; margin-top: 0.75rem; }
    .row .btn { min-height: 2.9rem; font-size: 0.95rem; background: #fff; color: #1c1917; border-color: #a8a29e; }
    .row .btn:hover { border-color: #F7931A; background: #fff7ed; }
    .foot { margin: 1.25rem 0 0; font-size: 0.8125rem; color: #57534e; text-align: center; }
    .foot a { color: #0c4a6e; }
    @media (max-width: 380px) { h1 { font-size: 1.75rem; } .row { flex-direction: column; } }
    /* One-tap QR mode (2026-12-14, John [pt369u]; branded portrait card, John 2:24 PM): ?qr=1 or #qr opens a full-screen branded card in the style of the link-preview image */
    #ccQrFull { position: fixed; inset: 0; z-index: 90; display: flex; flex-direction: column; align-items: center; justify-content: center; overflow: hidden; padding: max(0.9rem, env(safe-area-inset-top)) 0.75rem max(0.7rem, env(safe-area-inset-bottom)); background: #4A4A4A; color: #ffffff; text-align: center; }
    #ccQrFull[hidden] { display: none; }
    #ccQrFull::before { content: ""; position: absolute; top: 0; left: 0; right: 0; height: 0.45rem; background: #F7931A; }
    #ccQrFull .qf-photo { display: block; width: clamp(4.4rem, 13.5vh, 7.2rem); height: clamp(4.4rem, 13.5vh, 7.2rem); object-fit: cover; border-radius: 1rem; border: 4px solid #F7931A; background: #8a8580; flex: 0 0 auto; }
    #ccQrFull .qf-kicker { margin: 0.6rem 0 0; font: 700 0.72rem/1.2 Inter, system-ui, sans-serif; letter-spacing: 0.08em; text-transform: uppercase; color: #F7931A; }
    #ccQrFull .qf-name { margin: 0.1rem 0 0; font: 600 clamp(1.8rem, 4.6vh, 2.5rem)/1.15 Newsreader, Georgia, serif; color: #fff; }
    #ccQrFull .qf-role { margin: 0.1rem 0 0; font: 500 clamp(0.95rem, 2.3vh, 1.2rem)/1.3 Newsreader, Georgia, serif; color: #E5E5E5; }
    #ccQrFull .qf-rule { width: 3.2rem; height: 0.25rem; margin: 0.6rem 0 0.8rem; background: #F7931A; border-radius: 2px; }
    #ccQrFull .qf-panel { box-sizing: border-box; flex: 0 0 auto; width: min(86vw, 44vh, 24rem); padding: 0.7rem; background: #fff; border-radius: 1.1rem; }
    #ccQrFull .qf-qr { display: block; width: 100%; height: auto; aspect-ratio: 1 / 1; background: #fff; image-rendering: pixelated; }
    #ccQrFull .qf-text { margin: 0.8rem 0 0; font: 600 1.15rem/1.3 Inter, system-ui, sans-serif; color: #fff; }
    #ccQrFull .qf-site { margin: 0.15rem 0 0; font: 400 0.9rem/1.3 Inter, system-ui, sans-serif; color: #D4D4D4; }
    #ccQrFull .qf-close { position: absolute; top: max(0.85rem, env(safe-area-inset-top)); right: 0.6rem; width: 2.75rem; height: 2.75rem; display: flex; align-items: center; justify-content: center; border-radius: 9999px; border: 1px solid #8a8a8a; background: rgba(255, 255, 255, 0.12); color: #fff; font: 400 1.6rem/1 system-ui, sans-serif; cursor: pointer; z-index: 2; }
    #ccQrFull .qf-close:focus-visible { outline: 3px solid #F7931A; outline-offset: 2px; }
    @media (max-height: 760px) { #ccQrFull .qf-kicker { margin-top: 0.4rem; } #ccQrFull .qf-rule { margin: 0.45rem 0 0.6rem; } #ccQrFull .qf-text { margin-top: 0.55rem; } }
    html.qf-open, html.qf-open body { overflow: hidden; background: #4A4A4A; }
'''
BOOK = '<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false" fill="none" stroke="#F7931A" stroke-width="1.5"><path stroke-linecap="round" stroke-linejoin="round" d="M12 6.253v13m0-13C10.832 5.477 9.246 5 7.5 5S4.168 5.477 3 6.253v13C4.168 18.477 5.754 18 7.5 18s3.332.477 4.5 1.253m0-13C13.168 5.477 14.754 5 16.5 5c1.747 0 3.332.477 4.5 1.253v13C19.832 18.477 18.247 18 16.5 18c-1.746 0-3.332.477-4.5 1.253"/></svg>'
SPK = '<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M4 9.5h3.5L12 5.5v13l-4.5-4H4z" fill="currentColor"/><path d="M15.5 9a4 4 0 0 1 0 6M18 6.5a7.5 7.5 0 0 1 0 11" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round"/></svg>'
PAUSE = '<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M7 5h3.5v14H7zM13.5 5H17v14h-3.5z" fill="currentColor"/></svg>'
PAGE_JS = r'''
    (function () {
      const a = document.getElementById('ccAudio'), b = document.getElementById('ccListen'), lab = b.querySelector('.lbl'), ico = b.querySelector('.ico');
      const bar = document.querySelector('.progress > i'), tm = document.getElementById('ccTime');
      const SPK = __SPK__, PAUSE = __PAUSE__;
      const fmt = (t) => { t = Math.max(0, Math.floor(t || 0)); return Math.floor(t / 60) + ':' + String(t % 60).padStart(2, '0'); };
      function paint() {
        const on = !a.paused && !a.ended;
        b.classList.toggle('is-on', on); b.setAttribute('aria-pressed', on ? 'true' : 'false');
        lab.textContent = on ? 'Pause' : (a.currentTime > 0 && !a.ended ? 'Resume' : 'Listen to John');
        ico.innerHTML = on ? PAUSE : SPK;
        const d = a.duration || 0; bar.style.width = d ? Math.min(100, (a.currentTime / d) * 100) + '%' : '0';
        tm.textContent = d ? fmt(a.currentTime) + ' / ' + fmt(d) : '';
      }
      b.addEventListener('click', () => { if (a.paused) { const p = a.play(); if (p && p.catch) p.catch(() => { lab.textContent = 'Could not play: tap to retry'; }); } else { a.pause(); } });
      ['play', 'pause', 'ended', 'timeupdate', 'loadedmetadata', 'durationchange'].forEach((e) => a.addEventListener(e, paint));
      a.addEventListener('ended', () => { a.currentTime = 0; paint(); });
      paint();
    })();
'''
def page_html(live):
    url = page_url(live)
    og = url + 'creator-card.png?v=' + OG_VER
    head_extra = '' if live else '  <meta name="robots" content="noindex" />\n'
    title = TITLE + ' | ' + SITE_NAME if live else 'STAGING · ' + TITLE + ' | ' + SITE_NAME
    ld = {'@context': 'https://schema.org', '@type': 'Person', '@id': url + '#john-quinby', 'name': NAME,
          'jobTitle': ROLE, 'description': 'Creator of Theology Timeline Studio, a free-to-use, non-denominational, chronological Bible study.',
          'url': url, 'image': SITE + '/john-quinby-creator.webp', 'sameAs': [FB],
          'worksFor': {'@type': 'Organization', 'name': SITE_NAME, 'url': SITE + '/'},
          'subjectOf': {'@type': 'WebSite', 'name': SITE_NAME, 'url': SITE + '/'}}
    import creator_note
    paras = [creator_note.TEXT]
    banner = '' if live else '<div class="banner" role="note">Staging copy: not indexed. The live site is <a href="https://theologytimeline.com/">theologytimeline.com</a>.</div>\n'
    qr = qr_dialog(live, page=True).replace('__QR_SVG__', 'qr.svg').replace('__QR_PNG__', 'qr.png').replace('__SAVE_CARD__', '    <a class="cn-btn" href="' + STORY_PNG + '" download="' + STORY_PNG + '">' + ICON_DL + 'Save card image</a>\n')
    share_url = url + '?ref=creator-share'
    h = ('<!DOCTYPE html>\n<html lang="en">\n<head>\n'
         '  <meta charset="UTF-8" />\n  <meta name="viewport" content="width=device-width, initial-scale=1.0" />\n'
         '  <title>' + E(title) + '</title>\n' + head_extra +
         '  <meta name="description" content="' + E(DESC, True) + '" />\n'
         '  <link rel="canonical" href="' + url + '" />\n'
         '  <link rel="icon" href="/favicon.svg" type="image/svg+xml" />\n  <link rel="apple-touch-icon" sizes="180x180" href="apple-touch-icon.png" />\n'
         '  <link rel="manifest" href="manifest.webmanifest" />\n'
         '  <meta name="apple-mobile-web-app-title" content="John&#x27;s Card" />\n'
         '  <meta name="apple-mobile-web-app-capable" content="yes" />\n'
         '  <meta name="mobile-web-app-capable" content="yes" />\n'
         '  <meta name="theme-color" content="#4A4A4A" />\n'
         '  <meta property="og:type" content="profile" />\n  <meta property="og:site_name" content="' + SITE_NAME + '" />\n'
         '  <meta property="og:title" content="' + E(TITLE, True) + '" />\n  <meta property="og:description" content="' + E(DESC, True) + '" />\n'
         '  <meta property="og:url" content="' + url + '" />\n  <meta property="og:locale" content="en_US" />\n'
         '  <meta property="og:image" content="' + og + '" />\n  <meta property="og:image:width" content="1200" />\n  <meta property="og:image:height" content="630" />\n'
         '  <meta property="og:image:alt" content="' + E(OG_ALT, True) + '" />\n'
         '  <meta name="twitter:card" content="summary_large_image" />\n  <meta name="twitter:title" content="' + E(TITLE, True) + '" />\n'
         '  <meta name="twitter:description" content="' + E(DESC, True) + '" />\n  <meta name="twitter:image" content="' + og + '" />\n'
         '  <meta name="twitter:image:alt" content="' + E(OG_ALT, True) + '" />\n'
         '  <script type="application/ld+json">\n  ' + json.dumps(ld, ensure_ascii=False, indent=2).replace('\n', '\n  ') + '\n  </script>\n'
         '  <link rel="preconnect" href="https://fonts.googleapis.com" />\n  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />\n'
         '  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Newsreader:ital,opsz,wght@0,6..72,500;0,6..72,600;1,6..72,400&display=swap" rel="stylesheet" />\n'
         '  <style>' + PAGE_CSS + CSS_CARD + '  </style>\n</head>\n<body>\n' + banner +
         '<header><a class="brand" href="../" aria-label="Theology Timeline Studio home">' + BOOK + '<div><strong>' + SITE_NAME + '</strong><span>Free-to-use chronological Bible study</span></div></a></header>\n'
         '<main>\n  <section class="card" aria-labelledby="ccName">\n'
         '    <img class="photo" src="../john-quinby-creator.webp" width="320" height="320" decoding="async" alt="John Quinby, creator of Theology Timeline Studio" />\n'
         '    <p class="kicker">Meet the creator</p>\n    <h1 id="ccName">' + NAME + '</h1>\n    <p class="role">' + ROLE + '</p>\n'
         '    <div class="note">\n      <p>' + E(paras[0]) + '</p>\n      <p class="enjoy">Enjoy.</p>\n    </div>\n'
         '    <audio id="ccAudio" preload="none" src="../audio/creator-john.mp3"></audio>\n'
         '    <button type="button" id="ccListen" class="btn btn-listen" aria-pressed="false" aria-describedby="ccTime"><span class="ico">' + SPK + '</span><span class="lbl">Listen to John</span></button>\n'
         '    <div class="progress" aria-hidden="true"><i></i></div>\n    <div class="time" id="ccTime" aria-live="off"></div>\n'
         '    <a class="btn btn-start" href="../?ref=creator-page">Start reading</a>\n'
         '    <div class="row">\n      <button type="button" class="btn" data-cc-share>' + ICON_SHARE + 'Share</button>\n'
         '      <button type="button" class="btn" data-cc-qr aria-haspopup="dialog">' + ICON_QR + 'QR code</button>\n    </div>\n'
         '  </section>\n'
         '  <p class="foot">' + SITE_NAME + ' is free to use. <a href="' + FB + '" target="_blank" rel="noopener">Facebook<span class="sr-only"> (opens in a new tab)</span></a></p>\n'
         '</main>\n' + qr +
         '<script>' + PAGE_JS.replace('__SPK__', json.dumps(SPK)).replace('__PAUSE__', json.dumps(PAUSE)) + share_js(live) + '</script>\n</body>\n</html>\n')
    qf = ('<div id="ccQrFull" hidden role="dialog" aria-modal="true" aria-labelledby="ccQrFullT">\n'
          '  <button type="button" class="qf-close" data-qf-close aria-label="Close the QR code and show John&#x27;s card">&times;</button>\n'
          '  <img class="qf-photo" src="../john-quinby-creator.webp" width="320" height="320" alt="John Quinby, creator of Theology Timeline Studio" />\n'
          '  <p class="qf-kicker">Meet the creator</p>\n'
          '  <p class="qf-name">John Quinby</p>\n'
          '  <p class="qf-role">Creator of Theology Timeline Studio</p>\n'
          '  <div class="qf-rule" aria-hidden="true"></div>\n'
          '  <div class="qf-panel"><img class="qf-qr" src="qr.svg" alt="QR code that opens the Theology Timeline Studio creator page (' + E(url.replace('https://', '')) + ')" /></div>\n'
          '  <p class="qf-text" id="ccQrFullT">Scan to open John&#x27;s card</p>\n'
          '  <p class="qf-site">theologytimeline.com</p>\n'
          '</div>\n')
    h = h.replace('<body>\n', '<body>\n' + qf, 1)
    h = h.replace('</body>\n</html>\n', '<script>' + QR_FULL_JS + '</script>\n</body>\n</html>\n', 1)
    return h

QR_FULL_JS = r'''
    (function () {
      const box = document.getElementById('ccQrFull'); if (!box) return;
      const want = () => new URLSearchParams(location.search).get('qr') === '1' || location.hash.toLowerCase() === '#qr';
      let lock = null;
      async function keepAwake() { try { if ('wakeLock' in navigator && !lock) { lock = await navigator.wakeLock.request('screen'); lock.addEventListener('release', () => { lock = null; }); } } catch (e) { /* not supported or not allowed: the QR still shows */ } }
      function releaseAwake() { try { if (lock) lock.release(); } catch (e) {} lock = null; }
      function show() { box.hidden = false; document.documentElement.classList.add('qf-open'); const c = box.querySelector('[data-qf-close]'); if (c) c.focus({ preventScroll: true }); keepAwake(); }
      function hide() {
        if (box.hidden) return;
        box.hidden = true; document.documentElement.classList.remove('qf-open'); releaseAwake();
        try { const u = new URL(location.href); let ch = false; if (u.searchParams.get('qr') === '1') { u.searchParams.delete('qr'); ch = true; } if (u.hash.toLowerCase() === '#qr') { u.hash = ''; ch = true; } if (ch) history.replaceState(history.state, '', u.pathname + u.search + u.hash); } catch (e) {}
      }
      box.querySelector('[data-qf-close]').addEventListener('click', hide);
      document.addEventListener('keydown', (e) => { if (e.key === 'Escape' && !box.hidden) { e.preventDefault(); hide(); } });
      window.addEventListener('hashchange', () => { if (want() && box.hidden) show(); });
      document.addEventListener('visibilitychange', () => { if (document.visibilityState === 'visible' && !box.hidden) keepAwake(); });
      if (want()) show();
    })();
'''

def manifest_json():
    # Relative URLs, so the same file works in preview/creator/ (staging) and creator/ (live): start_url ./?qr=1&ref=homescreen, scope ./ (the creator folder only).
    return json.dumps({
        'name': "John's Card \u2013 " + SITE_NAME, 'short_name': "John's Card",
        'description': 'Open ' + NAME + "'s card for " + SITE_NAME + ' with its QR code ready to scan.',
        'id': './', 'start_url': './?qr=1&ref=homescreen', 'scope': './', 'display': 'standalone',
        'background_color': '#FBF9F5', 'theme_color': '#4A4A4A', 'lang': 'en',
        'icons': [
            {'src': 'icon-192.png', 'sizes': '192x192', 'type': 'image/png', 'purpose': 'any'},
            {'src': 'icon-512.png', 'sizes': '512x512', 'type': 'image/png', 'purpose': 'any'},
            {'src': 'icon-192.png', 'sizes': '192x192', 'type': 'image/png', 'purpose': 'maskable'},
            {'src': 'icon-512.png', 'sizes': '512x512', 'type': 'image/png', 'purpose': 'maskable'},
        ],
    }, ensure_ascii=False, indent=2) + '\n'

STORY_PNG = 'johns-card-qr-1080x1920.png'
APP_FILES = ('apple-touch-icon.png', 'icon-192.png', 'icon-512.png', 'manifest.webmanifest')

def write_page(live):
    d = os.path.join(REPO, 'creator' if live else os.path.join('preview', 'creator')); os.makedirs(d, exist_ok=True)
    open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(page_html(live))
    if live:  # live flip: assets are copied from the staging card image and the live-URL QR files
        shutil.copyfile(os.path.join(REPO, 'preview', 'creator', 'creator-card.png'), os.path.join(d, 'creator-card.png'))
        for f in ('qr.svg', 'qr.png', STORY_PNG): shutil.copyfile(os.path.join(TOOLS, 'creator_share_live', f), os.path.join(d, f))
    for f in APP_FILES:  # home-screen icons: staging copies live in preview/creator/; the live build copies them to creator/
        src = os.path.join(REPO, 'preview', 'creator', f)
        if os.path.abspath(src) != os.path.abspath(os.path.join(d, f)): shutil.copyfile(src, os.path.join(d, f))
    open(os.path.join(d, 'manifest.webmanifest'), 'w', encoding='utf-8').write(manifest_json())

# ---------------------------------------------------------------- static assets (run once, with segno + Pillow installed)
def make_qr(url, outdir):
    import segno, math
    os.makedirs(outdir, exist_ok=True)
    q = segno.make(url, error='q', micro=False)
    mods = q.symbol_size(border=4)[0]
    scale = math.ceil(1100 / mods)
    q.save(os.path.join(outdir, 'qr.png'), scale=scale, border=4, dark='#000000', light='#ffffff')
    q.save(os.path.join(outdir, 'qr.svg'), scale=8, border=4, dark='#000000', light='#ffffff', xmldecl=False, svgns=True, title='QR code: ' + url, desc='Opens ' + url)
    return q.version, mods, scale
def make_og(path):
    from PIL import Image, ImageDraw, ImageFont
    def vf(p, size, axes):
        f = ImageFont.truetype(p, size)
        try: f.set_variation_by_axes(axes)
        except Exception: pass
        return f
    W, H = 1200, 630
    img = Image.new('RGB', (W, H), '#4A4A4A'); d = ImageDraw.Draw(img)
    serif = '/usr/share/fonts/truetype/sand-box/google/Noto Serif/NotoSerif-VariableFont_wdth,wght.ttf'
    sans = '/usr/share/fonts/truetype/sand-box/google/Inter/Inter-VariableFont_opsz,wght.ttf'
    def vf(p, size, axes):
        f = ImageFont.truetype(p, size)
        try: f.set_variation_by_axes(axes)
        except Exception: pass
        return f
    d.rectangle([0, 0, W, 10], fill='#F7931A')
    ph = Image.open(os.path.join(REPO, 'preview', 'john-quinby-creator.webp')).convert('RGB').resize((400, 400), Image.LANCZOS)
    m = Image.new('L', (400, 400), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, 399, 399], radius=56, fill=255)
    d.rounded_rectangle([70 - 6, 115 - 6, 70 + 400 + 5, 115 + 400 + 5], radius=62, fill='#F7931A')
    img.paste(ph, (70, 115), m)
    x = 520
    d.text((x, 130), 'MEET THE CREATOR', font=vf(sans, 26, [28, 700]), fill='#F7931A')
    d.text((x, 170), 'John Quinby', font=vf(serif, 94, [600, 100]), fill='#FFFFFF')
    d.text((x, 300), 'Creator of', font=vf(sans, 34, [28, 400]), fill='#D4D4D4')
    d.text((x, 345), 'Theology Timeline Studio', font=vf(serif, 50, [600, 100]), fill='#FFFFFF')
    d.line([x, 440, x + 90, 440], fill='#F7931A', width=5)
    d.text((x, 462), 'A free-to-use, chronological Bible study', font=vf(sans, 30, [28, 500]), fill='#E5E5E5')
    d.text((x, 508), 'Creation to Revelation  ·  theologytimeline.com', font=vf(sans, 26, [28, 400]), fill='#BDBDBD')
    img.save(path, 'PNG', optimize=True)
HEADSHOT_SRC = '/workspace/fb-art/john_headshot_real_v8.jpg'  # 864x1152; the card photo john-quinby-creator.webp is the square crop (72, 0)-(792, 720) of it
def make_icons(outdir):
    # Home-screen icon (2026-12-14, revised the same day): a full-bleed square of John's headshot from the full-resolution source (his face is not altered).
    # The photo is 864 px wide and the cap starts close to its top edge, so the canvas is extended 60 px upward with the photo's own background: the top rows are
    # mirrored upward and blurred, fading back into the original over 24 px, which leaves no seam and no rectangle. The 864x864 square then puts the cap top at about 14%
    # and the bottom of the beard at about 87% of the height, inside the maskable safe zone (central circle, 80% diameter: 10% to 90%).
    from PIL import Image, ImageFilter
    import numpy as np
    a = np.asarray(Image.open(HEADSHOT_SRC).convert('RGB'), dtype=float)
    T = 60
    ext = np.concatenate([a[1:T + 1][::-1], a], axis=0)
    img = Image.fromarray(ext.astype('uint8'))
    bl = np.asarray(img.filter(ImageFilter.GaussianBlur(18)), dtype=float)
    m = np.clip((T + 24 - np.arange(ext.shape[0])) / 24.0, 0.0, 1.0)[:, None, None]
    full = Image.fromarray((ext * (1 - m) + bl * m).clip(0, 255).astype('uint8'))
    sq = full.crop((0, 0, 864, 864))
    for n, name in ((180, 'apple-touch-icon.png'), (192, 'icon-192.png'), (512, 'icon-512.png')):
        sq.resize((n, n), Image.LANCZOS).save(os.path.join(outdir, name), 'PNG', optimize=True)

# Story / lock-screen card image, 1080x1920 (2026-12-14, John 2:24 PM): the branded QR card in the style of the link-preview image creator-card.png.
def make_story(url, out, W=1080, H=1920):
    import segno
    from PIL import Image, ImageDraw, ImageFont
    def vf(p, size, axes):
        f = ImageFont.truetype(p, size)
        try: f.set_variation_by_axes(axes)
        except Exception: pass
        return f
    SERIF = '/usr/share/fonts/truetype/sand-box/google/Noto Serif/NotoSerif-VariableFont_wdth,wght.ttf'
    SANS = '/usr/share/fonts/truetype/sand-box/google/Inter/Inter-VariableFont_opsz,wght.ttf'
    img=Image.new('RGB',(W,H),'#4A4A4A'); d=ImageDraw.Draw(img)
    d.rectangle([0,0,W,26],fill='#F7931A')
    # headshot in rounded orange frame
    S=280
    ph=Image.open(os.path.join(REPO, 'preview', 'john-quinby-creator.webp')).convert('RGB').resize((S,S),Image.LANCZOS)
    m=Image.new('L',(S,S),0); ImageDraw.Draw(m).rounded_rectangle([0,0,S-1,S-1],radius=int(S*0.14),fill=255)
    x0=(W-S)//2; y0=96; b=12
    d.rounded_rectangle([x0-b,y0-b,x0+S+b-1,y0+S+b-1],radius=int(S*0.14)+b,fill='#F7931A')
    img.paste(ph,(x0,y0),m)
    def ctext(y, txt, font, fill):
        w=d.textlength(txt,font=font); d.text(((W-w)/2,y),txt,font=font,fill=fill)
    y=y0+S+b+36
    ctext(y,'MEET THE CREATOR',vf(SANS,38,[28,700]),'#F7931A')
    y+=56
    ctext(y,'John Quinby',vf(SERIF,124,[600,100]),'#FFFFFF')
    y+=168
    ctext(y,'Creator of Theology Timeline Studio',vf(SERIF,56,[600,100]),'#E5E5E5')
    y+=96
    d.rectangle([(W-130)//2,y,(W+130)//2,y+9],fill='#F7931A')
    # QR panel
    q=segno.make(url,error='q',micro=False)
    n=q.symbol_size(border=0)[0]; border=4
    panel_w=int(W*0.84); pad=44
    mod=(panel_w-2*pad)//(n+2*border)
    qr_px=mod*(n+2*border)
    pw=qr_px+2*pad
    top=y+9+52
    d.rounded_rectangle([(W-pw)//2, top, (W+pw)//2, top+pw], radius=56, fill='#FFFFFF')
    qx=(W-qr_px)//2 + border*mod; qy=top+pad+border*mod
    for r,row in enumerate(q.matrix):
        for c,v in enumerate(row):
            if v: d.rectangle([qx+c*mod, qy+r*mod, qx+(c+1)*mod-1, qy+(r+1)*mod-1], fill='#000000')
    yb=top+pw+56
    ctext(yb,"Scan to open John’s card",vf(SANS,62,[28,600]),'#FFFFFF')
    ctext(yb+96,'theologytimeline.com',vf(SANS,46,[28,400]),'#D4D4D4')
    img.save(out,'PNG',optimize=True)
    print(out, 'modules', n, 'mod px', mod, 'panel', pw, 'panel bottom', top+pw, 'text bottom', yb+96+60)
def assets():
    out = os.path.join(REPO, 'preview', 'creator'); os.makedirs(out, exist_ok=True)
    make_icons(out)
    make_og(os.path.join(out, 'creator-card.png'))
    print('staging QR', make_qr(page_url(False) + '?ref=qr', out))
    print('live-flip QR', make_qr(page_url(True) + '?ref=qr', os.path.join(TOOLS, 'creator_share_live')))
    make_story(page_url(False) + '?ref=qr', os.path.join(out, STORY_PNG))
    make_story(page_url(True) + '?ref=qr', os.path.join(TOOLS, 'creator_share_live', STORY_PNG))
if __name__ == '__main__':
    if '--assets' in sys.argv: assets()
    else: print('usage: python tools/creator_share.py --assets   (needs segno + Pillow)')
