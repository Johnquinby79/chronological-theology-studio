# Sync pop-up wording review (2026-12-16, John [pt439u] 12:20 PM CST: "review the verbiage within the pop up windows to ensure the
# instructions match the process"). Build-time text replacements in the generated page. Gated by SYNC_COPY_LIVE in build_preview.py;
# staging only. Code-related wording is applied only when the emailed-code field is in the build (SYNC_CODE_LIVE / staging).

def _rep(s, old, new, count=1):
    assert s.count(old) == count, ('sync_copy', s.count(old), old[:110])
    return s.replace(old, new)

SAME_EMAIL = 'Your progress is tied to your email, so use the same email, or the same Google account, on every device.'

def apply(s, code=True, google=True):
    assert 'syncCopyApplied' not in s
    # ---- signed-out form
    s = _rep(s, "var MANUAL_BODY = 'Sign in with a 1-click email link\\u2014no password needed\\u2014to keep your reading progress, reader position, canon, and audio preferences synced across all your devices.';",
             "var MANUAL_BODY = 'Sign in with your email to keep your reading progress, reader position, canon, and audio preferences synced across all your devices. " + SAME_EMAIL + "';")
    s = _rep(s, "Sign in with a free 1-click email link (no password needed) so your completed readings, reader position, canon, and audio preferences stay synced automatically.';",
             "Sign in with your email so your completed readings, reader position, canon, and audio preferences stay synced automatically. " + SAME_EMAIL + "';")
    if google:
        s = _rep(s, '<p class="cts-g-or"><span>or use your email</span></p>',
                 '<p class="cts-g-note">Google signs you in with your Google account\\u2019s email.</p><p class="cts-g-or"><span>or use your email</span></p>')
        s = _rep(s, "    .cts-g-or { display: flex;", "    .cts-g-note { margin: 0.4rem 0 0; font-size: 0.78rem; line-height: 1.4; text-align: center; color: #57534e; }\n    .cts-g-or { display: flex;")
        s = _rep(s, "      .cts-g-or { color: #d6d3d1 !important; }", "      .cts-g-or, .cts-g-note { color: #d6d3d1 !important; }")
    # ---- link sent / check your email
    if code:
        s = _rep(s, "setStatus('sent', 'Check your inbox at ' + email + ' and tap the sign-in link on this or any device' + (S2_CODE ? ', or enter the code from the email below' : '') + '. You can close this window.');",
                 "setStatus('sent', S2_CODE ? 'Check your email at ' + email + ' for \\u201cYour sign-in link\\u201d (or \\u201cConfirm your email address\\u201d if this address is new). The email has a sign-in link and a 6-digit code. Open the link on this device, or, if you open the email somewhere else (like your phone), type the code here. No email after a few minutes? Check your spam folder.' : 'Check your email at ' + email + ' and open the sign-in link on this device. If you open it on another device, that device is signed in instead. No email after a few minutes? Check your spam folder.');")
        s = _rep(s, 'Asked for the link on another device, like your computer? Enter the code here to sign in on this device.',
                 'The code signs in this device, wherever you read the email. Use the code from the newest email.')
        s = _rep(s, "m = 'That code didn\\u2019t work. It may have expired or been mistyped. Check the newest email, or send a new link.';",
                 "m = 'That code didn\\u2019t work. It may be mistyped or expired, or from an older email. Enter the 6-digit code from the newest email, or tap Send sign-in link to get a new one.';")
        s = _rep(s, "s2Msg('Please enter the ' + S2_CODE_LEN + '-digit code from the email.', 'is-warn');",
                 "s2Msg('Please enter all ' + S2_CODE_LEN + ' digits of the code from the email.', 'is-warn');")
        s = _rep(s, "else if (/rate|limit/i.test(m)) m = 'Too many tries just now. Please wait a few minutes and try again.';",
                 "else if (/rate|limit/i.test(m)) m = 'Too many tries just now. Please wait a few minutes, then enter the code from the newest email.';")
    # expired / used sign-in link returned in the URL
    if code:
        s = _rep(s, "hashError = 'That sign-in link didn\u2019t work (' + (p.get('error_description') || 'it may have expired').replace(/\\+/g, ' ') + '). Enter your email to get a new one.';",
                 "hashError = 'That sign-in link didn\u2019t work (' + (p.get('error_description') || 'it may have expired').replace(/\\+/g, ' ') + '). Enter your email to get a new sign-in link and code.';")
    # Google start failure
    if google:
        s = _rep(s, "You can use the email link instead.');",
                 "You can sign in with your email instead.');")
    # send errors: mention rate limits plainly
    s = _rep(s, "setStatus('formerr', 'The sign-in link couldn’t be sent (' + ((err && err.message) || 'network error') + '). Please try again in a few minutes.');",
             "var sxpMsg = (err && err.message) || 'network error';\n            setStatus('formerr', /rate|limit|seconds/i.test(sxpMsg) ? 'A sign-in email was sent recently. Please wait a minute, then check your inbox and spam folder, or try again.' : 'The sign-in email couldn’t be sent (' + sxpMsg + '). Please try again in a few minutes.');")
    # ---- signed-in status panel
    s = _rep(s, "Your reading progress, reader position, canon, and audio preferences sync automatically across your devices.</p>' +\n          '<dl class=\"cts-sp-facts\">",
             "Your reading progress, reader position, canon, and audio preferences sync automatically across your devices. " + SAME_EMAIL + "</p>' +\n          '<dl class=\"cts-sp-facts\">")
    # ---- change email
    s = _rep(s, "We\\u2019ll send a confirmation link to the new address. Your email changes only after that link is clicked, and until then your current email keeps working. Your progress stays on the same account.",
             "We\\u2019ll email a confirmation link to the new address. Your email changes only after it is confirmed, and until then your current email keeps working. Your progress stays on the same account and moves to the new email.")
    s = _rep(s, ". Open it to finish changing your email. If a confirmation email also arrives at your current address (",
             ". Open it to finish changing your email. If a confirmation email also arrives at your current address (")
    s = _rep(s, "'), open that link too. ' +\n            'Until the change is confirmed, your current email keeps working, and your progress stays on the same account.';",
             "'), open that link too. ' +\n            'Until the change is confirmed, your current email keeps working, and your progress stays on the same account. No email after a few minutes? Check the spam folder of the new address.';")
    s = s.replace('</body>', '<!-- syncCopyApplied --></body>', 1)
    return s
