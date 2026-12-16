# Sync status panel for signed-in readers (2026-12-16, John: clicking the Sync pill while already synced showed the sign-up form).
# Build-time patch of the generated page (tools/sync.js / tools/sync.css output inside index.html). Gated by SYNC_STATUS_PANEL_LIVE in build_preview.py; staging only.
#  - Signed in: the Sync dialog shows a status panel ("Your progress is synced", masked email, last-synced time, Sync now,
#    Change email, Sign out on this device, Credits & Privacy) instead of the old "Signed in as ..." view.
#  - Change email uses Supabase Auth's email-change flow (PUT /auth/v1/user with the new email): the change takes effect only
#    after the confirmation link is clicked; the account (user id) and its progress row stay the same.
#  - Dark mode only: the dialog gets a thin warm amber outline (~35%) and a soft shadow.
#  - Signed-out visitors keep the existing sign-up form unchanged.

def _rep(s, old, new, count=1):
    assert s.count(old) == count, ('sync_status_panel', s.count(old), old[:100])
    return s.replace(old, new)

OLD_IN = """'<div id="ctsSyncIn" hidden><p id="ctsSyncDescIn" class="cts-sync-p">Signed in as <strong id="ctsSyncWho"></strong>. Your reading progress, reader position, canon, and audio preferences sync automatically.</p>' +
          '<label class="cts-sync-check"><input type="checkbox" id="ctsSyncOptIn"> <span>Send occasional Theology Timeline Studio updates (optional)</span></label>' +
          '<div class="cts-sync-row"><button type="button" class="cts-sync-primary" id="ctsSyncNow">Sync now</button><button type="button" class="cts-sync-secondary" id="ctsSyncSignOut">Sign out</button></div>' +
          '<p class="cts-sync-privacy">Signing out stops syncing on this device; your progress stays in this browser.</p></div>' +"""

NEW_IN = """'<div id="ctsSyncIn" class="cts-sp" hidden><p id="ctsSyncDescIn" class="cts-sync-p">Your reading progress, reader position, canon, and audio preferences sync automatically across your devices.</p>' +
          '<dl class="cts-sp-facts"><div><dt>Account</dt><dd id="ctsSyncWho"></dd></div><div><dt>Last synced</dt><dd id="ctsSpLast"></dd></div></dl>' +
          '<div class="cts-sync-row cts-sp-actions"><button type="button" class="cts-sync-primary" id="ctsSyncNow">Sync now</button><button type="button" class="cts-sp-linkbtn" id="ctsSpChange" aria-expanded="false" aria-controls="ctsSpEmailBox">Change email</button></div>' +
          '<div id="ctsSpEmailBox" class="cts-sp-box" hidden><form id="ctsSpEmailForm" novalidate><label for="ctsSpNewEmail" class="cts-sync-label">New email address</label>' +
          '<input id="ctsSpNewEmail" class="cts-sync-input" type="email" name="new-email" autocomplete="email" inputmode="email" autocapitalize="off" spellcheck="false" required aria-describedby="ctsSpEmailMsg">' +
          '<p class="cts-sp-note">We\\u2019ll send a confirmation link to the new address. Your email changes only after that link is clicked, and until then your current email keeps working. Your progress stays on the same account.</p>' +
          '<div class="cts-sync-row"><button type="submit" class="cts-sync-primary" id="ctsSpEmailSend">Send confirmation link</button><button type="button" class="cts-sync-secondary" id="ctsSpEmailCancel">Cancel</button></div></form>' +
          '<div id="ctsSpEmailSent" hidden><p class="cts-sp-sent-h">Check your new inbox</p><p class="cts-sync-p" id="ctsSpEmailSentP"></p>' +
          '<div class="cts-sync-row"><button type="button" class="cts-sync-secondary" id="ctsSpEmailDone">Done</button></div></div>' +
          '<p id="ctsSpEmailMsg" class="cts-sync-status" role="status" aria-live="polite"></p></div>' +
          '<label class="cts-sync-check"><input type="checkbox" id="ctsSyncOptIn"> <span>Send occasional Theology Timeline Studio updates (optional)</span></label>' +
          '<div class="cts-sp-foot"><button type="button" class="cts-sp-quiet" id="ctsSyncSignOut">Sign out on this device</button>' +
          '<p class="cts-sync-privacy">Signing out stops syncing on this device. Your progress stays saved in this browser and on your account.</p>' +
          '<p class="cts-sync-privacy cp-sync"><button type="button" class="cp-link" data-cp-go="cpPrivacy">Credits &amp; Privacy</button></p></div></div>' +"""

HELPERS = r'''
      // ---- Sync status panel (staging; SYNC_STATUS_PANEL_LIVE)
      var spEmailMode = '';  // '' closed, 'form', 'sent'
      function spMask(e) {
        e = String(e || ''); var at = e.indexOf('@');
        if (at < 1) return e ? e : 'your account';
        return e.charAt(0) + '\u2022\u2022\u2022' + e.slice(at);
      }
      function spLastText() {
        var t = lastSynced || +(meta().lastOk || 0);
        if (!t) return statusKind === 'syncing' ? 'Syncing\u2026' : 'Not yet on this device';
        var d = new Date(t), now = new Date(), time = fmtTime(t);
        if (d.toDateString() === now.toDateString()) return 'Today at ' + time;
        var y = new Date(now.getTime() - 86400000);
        if (d.toDateString() === y.toDateString()) return 'Yesterday at ' + time;
        try { return d.toLocaleDateString([], { month: 'short', day: 'numeric' }) + ' at ' + time; } catch (e) { return time; }
      }
      function spMsg(text, kind) {
        var m = document.getElementById('ctsSpEmailMsg'); if (!m) return;
        m.textContent = text || ''; m.className = 'cts-sync-status' + (kind ? ' ' + kind : '');
      }
      function spPending() { return user && user.new_email && user.new_email !== user.email ? user.new_email : ''; }
      function spRenderEmail() {
        var box = document.getElementById('ctsSpEmailBox'); if (!box) return;
        var pend = spPending();
        if (pend && spEmailMode === '') spEmailMode = 'sent';
        box.hidden = !user || spEmailMode === '';
        document.getElementById('ctsSpEmailForm').hidden = spEmailMode !== 'form';
        document.getElementById('ctsSpEmailSent').hidden = spEmailMode !== 'sent';
        var cb = document.getElementById('ctsSpChange');
        cb.setAttribute('aria-expanded', spEmailMode === '' ? 'false' : 'true');
        cb.hidden = spEmailMode !== '';
        if (spEmailMode === 'sent') {
          var target = pend || spSentTo;
          document.getElementById('ctsSpEmailSentP').textContent = 'We sent a confirmation link to ' + (target ? spMask(target) : 'your new address') +
            '. Open it to finish changing your email. If a confirmation email also arrives at your current address (' + spMask(user && user.email) + '), open that link too. ' +
            'Until the change is confirmed, your current email keeps working, and your progress stays on the same account.';
        }
      }
      var spSentTo = '';
      function spWire() {
        var cb = document.getElementById('ctsSpChange'), form = document.getElementById('ctsSpEmailForm'), inp = document.getElementById('ctsSpNewEmail');
        if (!cb || cb.getAttribute('data-wired')) return;
        cb.setAttribute('data-wired', '1');
        cb.addEventListener('click', function () {
          spEmailMode = 'form'; spMsg(''); inp.value = ''; inp.removeAttribute('aria-invalid'); spRenderEmail();
          setTimeout(function () { inp.focus(); }, 0);
        });
        document.getElementById('ctsSpEmailCancel').addEventListener('click', function () { spEmailMode = ''; spMsg(''); spRenderEmail(); cb.focus(); });
        document.getElementById('ctsSpEmailDone').addEventListener('click', function () { spEmailMode = spPending() ? 'sent' : ''; spRenderEmail(); (cb.hidden ? els.ctsSyncNow : cb).focus(); });
        form.addEventListener('submit', async function (e) {
          e.preventDefault();
          var email = (inp.value || '').trim();
          if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) { inp.setAttribute('aria-invalid', 'true'); spMsg('Please enter a valid email address.', 'is-warn'); inp.focus(); return; }
          if (user && email.toLowerCase() === String(user.email || '').toLowerCase()) { inp.setAttribute('aria-invalid', 'true'); spMsg('That is already the email on this account.', 'is-warn'); inp.focus(); return; }
          inp.removeAttribute('aria-invalid');
          if (navigator.onLine === false) { spMsg('You\u2019re offline. Connect to the internet and try again.', 'is-warn'); return; }
          var btn = document.getElementById('ctsSpEmailSend'); btn.disabled = true; spMsg('Sending\u2026');
          try {
            await loadSb();
            var r = await sb.auth.updateUser({ email: email }, { emailRedirectTo: location.origin + location.pathname });
            if (r.error) throw r.error;
            spSentTo = email; spEmailMode = 'sent'; spMsg('');
            if (r.data && r.data.user && user) { user.new_email = r.data.user.new_email || email; }
            spRenderEmail();
            setTimeout(function () { document.getElementById('ctsSpEmailDone').focus(); }, 0);
          } catch (err) {
            var m = (err && err.message) || 'network error';
            if (/already|registered|exists/i.test(m)) m = 'That email is already used by another account.';
            else if (/rate|seconds|limit/i.test(m)) m = 'Too many requests just now. Please wait a few minutes and try again.';
            else m = 'The confirmation link couldn\u2019t be sent (' + m + '). Please try again in a few minutes.';
            spMsg(m, 'is-warn');
          } finally { btn.disabled = false; }
        });
      }
'''

CSS = '''    /* Sync status panel (staging; SYNC_STATUS_PANEL_LIVE) */
    .cts-sp-facts { margin: 0 0 0.9rem; display: grid; gap: 0.35rem; padding: 0.7rem 0.85rem; border: 1px solid #e7e5e4; border-radius: 0.6rem; background: #fafaf9; }
    .cts-sp-facts > div { display: flex; justify-content: space-between; gap: 0.75rem; font-size: 0.88rem; line-height: 1.4; }
    .cts-sp-facts dt { color: #57534e; font-weight: 600; }
    .cts-sp-facts dd { margin: 0; color: #1c1917; font-weight: 600; text-align: right; overflow-wrap: anywhere; }
    .cts-sp-actions { align-items: center; }
    .cts-sp-linkbtn { min-height: 2.75rem; padding: 0.4rem 0.3rem; border: 0; background: none; color: #92400e; font: inherit; font-size: 0.9rem; font-weight: 600; text-decoration: underline; text-underline-offset: 2px; cursor: pointer; }
    .cts-sp-linkbtn[hidden] { display: none; }
    .cts-sp-box { margin: 0.75rem 0 0.25rem; padding: 0.8rem 0.85rem; border: 1px solid #e7e5e4; border-radius: 0.6rem; }
    .cts-sp-box[hidden], #ctsSpEmailForm[hidden], #ctsSpEmailSent[hidden] { display: none !important; }
    .cts-sp-note { margin: 0.5rem 0 0.75rem; font-size: 0.8rem; line-height: 1.45; color: #57534e; }
    .cts-sp-sent-h { margin: 0 0 0.35rem; font-size: 0.98rem; font-weight: 700; color: #166534; }
    .cts-sp-foot { margin-top: 0.4rem; padding-top: 0.6rem; border-top: 1px solid #e7e5e4; }
    .cts-sp-quiet { padding: 0.35rem 0; min-height: 2.25rem; border: 0; background: none; color: #57534e; font: inherit; font-size: 0.85rem; text-decoration: underline; text-underline-offset: 2px; cursor: pointer; }
    .cts-sp-quiet:hover { color: #1c1917; }
    .cts-sp .cts-sync-status { margin-top: 0.5rem; }
'''

DARK_CSS = '''<style id="ttsSyncPanelDark">
    /* Dark mode only: slightly highlighted warm amber outline + soft shadow on the Sync dialog (light mode unchanged) */
    @media (prefers-color-scheme: dark) {
      .cts-sync-dialog, .cts-sync-dialog:focus { outline: 1px solid rgba(224, 168, 58, 0.35) !important; outline-offset: -1px; box-shadow: 0 24px 60px rgba(0, 0, 0, 0.65), 0 0 0 6px rgba(224, 168, 58, 0.06) !important; }
      .cts-sp-facts, .cts-sp-box { background: #262220 !important; border-color: #4a423b !important; }
      .cts-sp-facts dt, .cts-sp-note, .cts-sp-quiet { color: #d6d3d1 !important; }
      .cts-sp-facts dd { color: #fafaf9 !important; }
      .cts-sp-linkbtn { color: #f1c77e !important; }
      .cts-sp-sent-h { color: #86d3a6 !important; }
      .cts-sp-foot { border-top-color: #4a423b !important; }
    }
    </style>
'''

def apply(s):
    assert 'ctsSpChange' not in s, 'sync status panel already applied'
    s = _rep(s, OLD_IN, NEW_IN)
    # helpers before the UI section
    s = _rep(s, "      // ---- UI\n      var overlay = null, trigger = null, els = {};",
             HELPERS + "\n      // ---- UI\n      var overlay = null, trigger = null, els = {};")
    # record last successful sync so the panel can show it after a reload
    s = _rep(s, "lastJson = JSON.stringify(Object.assign({}, p, { t: null })); lastSynced = Date.now(); dirty = false;",
             "lastJson = JSON.stringify(Object.assign({}, p, { t: null })); lastSynced = Date.now(); dirty = false;\n        try { var lm = meta(); lm.lastOk = lastSynced; saveMeta(lm); } catch (e) { /* optional */ }")
    # ids list + wiring
    s = _rep(s, "els.dialog = overlay.firstChild;", "els.dialog = overlay.firstChild; spWire();")
    # render: title, masked email, last synced, email-change box; reset email-change view on sign-out
    s = _rep(s, "els.ctsSyncTitle.textContent = ap ? AUTO_TITLE : 'Sync across devices';",
             "els.ctsSyncTitle.textContent = on ? 'Your progress is synced' : (ap ? AUTO_TITLE : 'Sync across devices');")
    s = _rep(s, "if (on) { els.ctsSyncWho.textContent = user.email || 'your account';",
             "if (!on) { spEmailMode = ''; spSentTo = ''; }\n        if (on) { els.ctsSyncWho.textContent = spMask(user.email); var spL = document.getElementById('ctsSpLast'); if (spL) spL.textContent = spLastText(); spRenderEmail();")
    s = _rep(s, "els.ctsSyncStatus.textContent = t;",
             "if (on && statusKind === 'ok' && !hashError && document.getElementById('ctsSpLast')) t = '';\n        els.ctsSyncStatus.textContent = t;")
    # sign-out also clears the stored last-sync time
    s = _rep(s, "user = null; syncedFor = null; setStatus('', ''); if (els.ctsSyncEmail) els.ctsSyncEmail.focus();",
             "user = null; syncedFor = null; lastSynced = 0; try { var sm = meta(); delete sm.lastOk; saveMeta(sm); } catch (e) { /* optional */ } setStatus('', ''); if (els.ctsSyncEmail) els.ctsSyncEmail.focus();")
    # Escape: first close the change-email form, then the dialog
    s = _rep(s, "if (e.key === 'Escape') { e.preventDefault(); close(); return; }",
             "if (e.key === 'Escape') { e.preventDefault(); if (user && spEmailMode === 'form') { spEmailMode = ''; spMsg(''); spRenderEmail(); var c0 = document.getElementById('ctsSpChange'); if (c0) c0.focus(); return; } close(); return; }")
    # focus on open: signed-in panel focuses the dialog so screen readers announce the heading first
    s = _rep(s, "var first = user ? els.ctsSyncNow : els.ctsSyncEmail;", "var first = user ? els.dialog : els.ctsSyncEmail;")
    # CSS (light) next to the sync styles, dark rules after the dark theme block
    s = _rep(s, "    .cts-sync-dialog.is-prompt { border-top: 4px solid #F7931A; }\n",
             "    .cts-sync-dialog.is-prompt { border-top: 4px solid #F7931A; }\n" + CSS)
    s = _rep(s, "</head>", DARK_CSS + "</head>")
    return s
