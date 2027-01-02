# Coordinate the badge invitation and the older community badge card (2027-01-01, John [pt762u]).
# COMMUNITY_ASK_LIMITS_LIVE = False in tools/build_preview.py: staging only.
import os

HELPER = r"""
  // Community sharing asks stop for good after 3 declines across the new invitation and the older community badge card.
  function communityAskCapped() {
    try {
      var a = JSON.parse(localStorage.getItem('tts-community-invite-v1') || 'null') || {};
      var d = JSON.parse(localStorage.getItem('tts-nudge-dismiss-v1') || 'null') || {};
      var invite = (+a.dismissals || 0) + (a.noThanks === true ? 1 : 0);
      var older = d.badgeComm && typeof d.badgeComm === 'object' ? (+d.badgeComm.count || 0) : 0;
      return invite + older >= 3;
    } catch (e) { return false; }
  }
"""

def _one(s, old, new, lang):
    n = s.count(old)
    assert n == 1, ('community_ask_limits', lang, old[:100], n)
    return s.replace(old, new)

def apply(s, lang):
    assert 'function communityAskCapped' not in s
    # New invitation: keep its own two-decline limit and also respect the combined cap.
    s = _one(s, "  function stopped(s) { return s.dismissals >= 2; }",
        HELPER.strip('\n') + "\n  function stopped(s) { return s.dismissals >= 2 || communityAskCapped(); }", lang)
    old_check = "    if (!fresh.length) { if (visible() && optedIn()) hide(); return; }"
    # Scope the new invitation's check: find the community invite script.
    s = _one(s, old_check, "    if (!fresh.length) { if (visible() && (optedIn() || communityAskCapped())) hide(); return; }", lang)

    s = _one(s, "  function renderBadgeCard() {",
        HELPER.strip('\n') + """
  function recentCommunityInvite() {
    try {
      var at = +localStorage.getItem('tts-community-invite-shown-at') || 0;
      return at > 0 && Date.now() - at < 3 * 86400000;
    } catch (e) { return false; }
  }
  function renderBadgeCard() {""", lang)
    s = _one(s, "var show = !!pendingBadgeName && !optIn && !busy() && canShow('badgeComm');",
        "var show = !!pendingBadgeName && !optIn && !busy() && canShow('badgeComm') && !recentCommunityInvite() && !communityAskCapped();", lang)
    s = _one(s, "var show = signedIn() && e.community_opt_in !== true && canShow('postSyncSkip');",
        "var show = signedIn() && e.community_opt_in !== true && canShow('postSyncSkip') && !communityAskCapped();", lang)

    strip_old = "    if (!E.community_opt_in) out.push({ t: (window.CTS_SYNC_SIGNED_IN === true ?"
    strip_new = """    var communityStripCapped = false;
    try {
      var ciState = JSON.parse(localStorage.getItem('tts-community-invite-v1') || 'null') || {};
      var ciOld = JSON.parse(localStorage.getItem('tts-nudge-dismiss-v1') || 'null') || {};
      communityStripCapped = (+ciState.dismissals || 0) + (ciState.noThanks === true ? 1 : 0) + (ciOld.badgeComm ? (+ciOld.badgeComm.count || 0) : 0) >= 3;
    } catch (e) { /* storage blocked */ }
    if (!E.community_opt_in && !communityStripCapped) out.push({ t: (window.CTS_SYNC_SIGNED_IN === true ?"""
    s = _one(s, strip_old, strip_new, lang)

    # Refresh the community strip as soon as a third decline happens.
    s = _one(s, "  function rebuildStrip() {\n", "  window.ttsCommunityRefreshStrip = function () { rebuildStrip(); };\n  function rebuildStrip() {\n", lang)
    refresh = r"""<script id="ttsCommunityAskLimitsJs">
(function () {
  'use strict';
  function refresh() {
    setTimeout(function () {
      try {
        if (typeof window.ttsCommunityRefreshStrip === 'function') window.ttsCommunityRefreshStrip();
        if (window.ttsSyncNudges && typeof window.ttsSyncNudges.render === 'function') window.ttsSyncNudges.render();
        if (window.ttsCommunityInvite && typeof window.ttsCommunityInvite.check === 'function') window.ttsCommunityInvite.check();
      } catch (e) { /* ignore */ }
    }, 0);
  }
  window.addEventListener('click', function (e) {
    var t = e.target && e.target.closest ? e.target : null;
    if (t && t.closest('#ttsCommunityInvite [data-cinv="no"], #ttsCommunityInvite [data-cinv="close"], [data-sn-dismiss="badgeComm"]')) refresh();
  });
  window.addEventListener('keydown', function (e) {
    var c = document.getElementById('ttsCommunityInvite');
    if (e.key === 'Escape' && c && !c.hidden) refresh();
  }, true);
})();
</script>
"""
    s = _one(s, "</body>", refresh + "</body>", lang)
    return s

def apply_build(out, languages):
    for lang, path in [('en', out)] + [(lang, os.path.join(os.path.dirname(out), lang, 'index.html')) for lang in languages]:
        with open(path, encoding='utf-8') as f:
            s = f.read()
        s = apply(s, lang)
        with open(path, 'w', encoding='utf-8') as f:
            f.write(s)
