# Sync sign-in additions (2026-12-16, John approved 12:03 PM CST, [pt438u]):
#  1. "Continue with Google" in the signed-out Sync dialog (Supabase Auth Google OAuth), back to the page it started from (/ or /preview/).
#  2. "Or enter the 6-digit code from the email" next to the "Check your email" state, verified with
#     supabase.auth.verifyOtp({ email, token, type: 'email' }); the magic link keeps working.
# Build-time patch of the generated page. Gated by SYNC_GOOGLE_LIVE and SYNC_CODE_LIVE in build_preview.py; staging only.
# The Google button only appears when the project's public auth settings say the Google provider is enabled, so it stays hidden until
# Google is configured in Supabase.

def _rep(s, old, new, count=1):
    assert s.count(old) == count, ('sync_signin2', s.count(old), old[:100])
    return s.replace(old, new)

GOOGLE_HTML = r"""'<div id="ctsGoogleWrap" class="cts-g-wrap" hidden><button type="button" id="ctsGoogleBtn" class="cts-g-btn">' +
          '<svg aria-hidden="true" focusable="false" viewBox="0 0 48 48" width="18" height="18"><path fill="#EA4335" d="M24 9.5c3.5 0 6.6 1.2 9.1 3.6l6.8-6.8C35.8 2.4 30.3 0 24 0 14.6 0 6.5 5.4 2.6 13.2l7.9 6.1C12.4 13.6 17.7 9.5 24 9.5z"/><path fill="#4285F4" d="M46.5 24.5c0-1.6-.1-3.1-.4-4.5H24v9h12.7c-.6 3-2.3 5.5-4.8 7.2l7.7 6c4.5-4.2 6.9-10.3 6.9-17.7z"/><path fill="#FBBC05" d="M10.5 28.7A14.5 14.5 0 0 1 9.7 24c0-1.6.3-3.2.8-4.7l-7.9-6.1A24 24 0 0 0 0 24c0 3.9.9 7.5 2.6 10.8l7.9-6.1z"/><path fill="#34A853" d="M24 48c6.3 0 11.6-2.1 15.5-5.8l-7.7-6c-2.1 1.4-4.8 2.3-7.8 2.3-6.3 0-11.6-4.1-13.5-9.8l-7.9 6.1C6.5 42.6 14.6 48 24 48z"/></svg>' +
          '<span>Continue with Google</span></button><p class="cts-g-or"><span>or use your email</span></p></div>' +
          """

CODE_HTML = r"""'<div id="ctsCodeBox" class="cts-code-box" hidden><form id="ctsCodeForm" novalidate>' +
          '<label for="ctsCodeInput" class="cts-sync-label">Or enter the CODE_LEN_WORD code from the email</label>' +
          '<div class="cts-code-row"><input id="ctsCodeInput" class="cts-sync-input cts-code-input" type="text" name="one-time-code" inputmode="numeric" autocomplete="one-time-code" pattern="[0-9]*" maxlength="CODE_LEN" spellcheck="false" aria-describedby="ctsCodeMsg">' +
          '<button type="submit" class="cts-sync-primary" id="ctsCodeBtn">Sign in</button></div>' +
          '<p id="ctsCodeMsg" class="cts-sync-status" role="status" aria-live="polite"></p>' +
          '<p class="cts-code-note">Asked for the link on another device, like your computer? Enter the code here to sign in on this device.</p></form></div>' +
          """

JS = r'''
      // ---- Sign-in additions (staging): Continue with Google (SYNC_GOOGLE_LIVE) and the emailed code (SYNC_CODE_LIVE)
      var S2_GOOGLE = __GOOGLE__, S2_CODE = __CODE__, S2_CODE_LEN = __CODELEN__;
      var s2SentEmail = '', s2GoogleOn = false;
      function s2Msg(text, kind) { var m = document.getElementById('ctsCodeMsg'); if (!m) return; m.textContent = text || ''; m.className = 'cts-sync-status' + (kind ? ' ' + kind : ''); }
      function s2Render() {
        if (!overlay) return;
        var gw = document.getElementById('ctsGoogleWrap');
        if (gw) gw.hidden = !(S2_GOOGLE && s2GoogleOn && !user);
        var cb = document.getElementById('ctsCodeBox');
        if (cb) cb.hidden = !(S2_CODE && !user && statusKind === 'sent' && s2SentEmail);
      }
      function s2Wire() {
        var gb = document.getElementById('ctsGoogleBtn');
        if (gb && !gb.getAttribute('data-wired')) {
          gb.setAttribute('data-wired', '1');
          gb.addEventListener('click', async function () {
            if (navigator.onLine === false) { setStatus('formerr', 'You\u2019re offline. Connect to the internet and try again.'); return; }
            gb.disabled = true; setStatus('formerr', 'Opening Google sign-in\u2026');
            try {
              await loadSb();
              promptMarkUsed();
              var r = await sb.auth.signInWithOAuth({ provider: 'google', options: { redirectTo: location.origin + location.pathname } });
              if (r.error) throw r.error;
            } catch (err) {
              gb.disabled = false;
              setStatus('formerr', 'Google sign-in couldn\u2019t start (' + ((err && err.message) || 'network error') + '). You can use the email link instead.');
            }
          });
          // Only show the button when the Google provider is enabled for this project.
          fetch(SB_URL + '/auth/v1/settings', { headers: { apikey: SB_KEY } }).then(function (r) { return r.ok ? r.json() : null; }).then(function (j) {
            s2GoogleOn = !!(j && j.external && j.external.google === true);
            s2Render();
          }).catch(function () { /* offline or blocked: the button stays hidden, email sign-in still works */ });
        }
        var cf = document.getElementById('ctsCodeForm');
        if (cf && !cf.getAttribute('data-wired')) {
          cf.setAttribute('data-wired', '1');
          var inp = document.getElementById('ctsCodeInput');
          inp.addEventListener('input', function () { var v = inp.value.replace(/\D+/g, '').slice(0, S2_CODE_LEN); if (v !== inp.value) inp.value = v; });
          cf.addEventListener('submit', async function (e) {
            e.preventDefault();
            var code = (inp.value || '').replace(/\D+/g, '');
            if (code.length !== S2_CODE_LEN) { inp.setAttribute('aria-invalid', 'true'); s2Msg('Please enter the ' + S2_CODE_LEN + '-digit code from the email.', 'is-warn'); inp.focus(); return; }
            inp.removeAttribute('aria-invalid');
            if (navigator.onLine === false) { s2Msg('You\u2019re offline. Connect to the internet and try again.', 'is-warn'); return; }
            var btn = document.getElementById('ctsCodeBtn'); btn.disabled = true; s2Msg('Checking the code\u2026');
            try {
              await loadSb();
              var r = await sb.auth.verifyOtp({ email: s2SentEmail, token: code, type: 'email' });
              if (r.error) throw r.error;
              s2Msg('');
              var sess = r.data && r.data.session;
              if (sess && sess.user) { onAuth('SIGNED_IN', sess); }
              setTimeout(function () { if (user && els.ctsSyncNow) els.ctsSyncNow.focus(); }, 0);
            } catch (err) {
              var m = (err && err.message) || 'network error';
              if (/expired|invalid/i.test(m)) m = 'That code didn\u2019t work. It may have expired or been mistyped. Check the newest email, or send a new link.';
              else if (/rate|limit/i.test(m)) m = 'Too many tries just now. Please wait a few minutes and try again.';
              else m = 'The code couldn\u2019t be checked (' + m + '). Please try again.';
              s2Msg(m, 'is-warn'); inp.focus();
            } finally { btn.disabled = false; }
          });
        }
      }
'''

CSS = '''    /* Sign-in additions (staging): Continue with Google + emailed code */
    .cts-g-wrap[hidden], .cts-code-box[hidden] { display: none !important; }
    .cts-g-wrap { margin: 0 0 0.2rem; }
    .cts-g-btn { display: flex; align-items: center; justify-content: center; gap: 0.6rem; width: 100%; min-height: 2.75rem; padding: 0.55rem 1rem; border: 1px solid #78716c; border-radius: 0.5rem; background: #ffffff; color: #1c1917; font: inherit; font-size: 0.92rem; font-weight: 600; cursor: pointer; }
    .cts-g-btn:hover { background: #f5f5f4; }
    .cts-g-btn:disabled { opacity: 0.7; cursor: progress; }
    .cts-g-btn svg { flex-shrink: 0; }
    .cts-g-or { display: flex; align-items: center; gap: 0.6rem; margin: 0.8rem 0 0.7rem; font-size: 0.78rem; color: #57534e; }
    .cts-g-or::before, .cts-g-or::after { content: ''; flex: 1; border-top: 1px solid #e7e5e4; }
    .cts-code-box { margin: 0.8rem 0 0; padding: 0.8rem 0.85rem; border: 1px solid #e7e5e4; border-radius: 0.6rem; background: #fafaf9; }
    .cts-code-row { display: flex; flex-wrap: wrap; gap: 0.5rem; }
    .cts-code-input { flex: 1 1 8rem; width: auto; letter-spacing: 0.3em; font-weight: 700; font-variant-numeric: tabular-nums; }
    .cts-code-row .cts-sync-primary { flex: 0 0 auto; }
    .cts-code-note { margin: 0.5rem 0 0; font-size: 0.78rem; line-height: 1.45; color: #57534e; }
'''

DARK_CSS = '''<style id="ttsSyncSignin2Dark">
    @media (prefers-color-scheme: dark) {
      .cts-g-btn { background: #262220 !important; border-color: #8a8178 !important; color: #fafaf9 !important; }
      .cts-g-btn:hover { background: #332e2a !important; }
      .cts-g-or { color: #d6d3d1 !important; }
      .cts-g-or::before, .cts-g-or::after { border-top-color: #4a423b !important; }
      .cts-code-box { background: #262220 !important; border-color: #4a423b !important; }
      .cts-code-note { color: #d6d3d1 !important; }
    }
    </style>
'''

def apply(s, google=True, code=True, code_len=6):
    assert 'ctsGoogleBtn' not in s and 'ctsCodeBox' not in s, 'sync signin2 already applied'
    words = {6: '6-digit', 7: '7-digit', 8: '8-digit', 9: '9-digit', 10: '10-digit'}
    # Google block before the signed-out description? Place it before the email form.
    if google:
        s = _rep(s, "'<form id=\"ctsSyncForm\" novalidate>" , GOOGLE_HTML + "'<form id=\"ctsSyncForm\" novalidate>")
    if code:
        anchor = "'<p id=\"ctsSyncPrivacy\" class=\"cts-sync-privacy\">"
        s = _rep(s, anchor, CODE_HTML.replace('CODE_LEN_WORD', words[code_len]).replace('CODE_LEN', str(code_len)) + anchor)
    js = JS.replace('__GOOGLE__', 'true' if google else 'false').replace('__CODE__', 'true' if code else 'false').replace('__CODELEN__', str(code_len))
    s = _rep(s, "      // ---- UI\n      var overlay = null, trigger = null, els = {};", js + "\n      // ---- UI\n      var overlay = null, trigger = null, els = {};")
    s = _rep(s, "els.dialog = overlay.firstChild;", "els.dialog = overlay.firstChild; s2Wire();", 1)
    # remember the email a link was sent to, and show the code box in the sent state
    s = _rep(s, "promptMarkUsed();\n          setStatus('sent', 'Check your inbox at ' + email + ' and tap the sign-in link on this or any device. You can close this window.');",
             "promptMarkUsed(); s2SentEmail = email;\n          setStatus('sent', 'Check your inbox at ' + email + ' and tap the sign-in link on this or any device' + (S2_CODE ? ', or enter the code from the email below' : '') + '. You can close this window.');")
    s = _rep(s, "        var t = hashError || statusText();", "        s2Render();\n        var t = hashError || statusText();")
    s = _rep(s, "    .cts-sync-dialog.is-prompt { border-top: 4px solid #F7931A; }\n",
             "    .cts-sync-dialog.is-prompt { border-top: 4px solid #F7931A; }\n" + CSS)
    s = _rep(s, "</head>", DARK_CSS + "</head>")
    return s
