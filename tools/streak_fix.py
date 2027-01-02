# Streak tracking fixes and one rest day every 7 days (2027-01-01).
# John approved staging and live release after checks, then asked:
# "Allow a rest day only once every 7 days and ensure this is communicated."
# STREAK_FIX_LIVE = False in tools/build_preview.py: staging only (/preview/).
# Fixes: Sync must not record imported quiz answers as a new study day; a stale tab
# must not erase another tab's study days; audio heard before midnight stays on that day;
# a streak milestone reached by Sync is announced once.
# Rest day: one missed day keeps the streak only if no other rest day was used in the
# previous 7 days (at most one rest day in any rolling 7-day window). Two missed days
# in a row still break it. longestStreak and earned badges are not reduced.
import os

MARKER = 'function reconcileTabs()'

def _one(s, old, new, lang):
    n = s.count(old)
    assert n == 1, ('streak_fix', lang, old[:120], n)
    return s.replace(old, new, 1)

RECONCILE = r"""  function storedRaw() { try { return localStorage.getItem(KEY); } catch (e) { return null; } }
  var lastSeenRaw = storedRaw();
  function reconcileTabs() {
    var raw = storedRaw();
    if (raw === lastSeenRaw) return;
    lastSeenRaw = raw;
    if (!raw) return;
    var stored; try { stored = JSON.parse(raw); } catch (e) { return; }
    if (!stored || typeof stored !== 'object') return;
    var base = clean(JSON.parse(lastSaved));
    stored = clean(stored);
    var merged = merge(stored, E);
    // Keep this tab's unsaved increments and everything saved by other tabs.
    var days = {};
    Object.keys(Object.assign({}, base.studyDays, E.studyDays, stored.studyDays)).forEach(function (k) {
      var x = base.studyDays[k] || {}, y = E.studyDays[k] || {}, z = stored.studyDays[k] || {}, r = {};
      ['b', 'c', 'a', 'q'].forEach(function (f) {
        var v = Math.min(100000, (+z[f] || 0) + Math.max(0, (+y[f] || 0) - (+x[f] || 0)));
        if (v) r[f] = v;
      });
      days[k] = r;
    });
    merged.studyDays = days;
    ['audioSec', 'audioDone'].forEach(function (f) { merged[f] = (stored[f] || 0) + Math.max(0, (E[f] || 0) - (base[f] || 0)); });
    E = merged;
    lastSaved = JSON.stringify(sortKeys(stored));
  }
  window.addEventListener('storage', function (e) {
    if (e.key === KEY && e.newValue !== null) { reconcileTabs(); refresh(false); }
  });
"""

STREAK = r"""  function streakInfo() {
    var nums = activeNums(), t = dnum(today()), longest = 0, run = 0, prev = null, cur = 0;
    var rests = [], runRests = [];
    nums.forEach(function (n) {
      if (prev === null) { run = 1; runRests = []; }
      else if (n - prev === 1) { run += 1; }
      else if (n - prev === 2) {
        var rest = prev + 1, ok = true;
        for (var i = 0; i < runRests.length; i++) if (rest - runRests[i] < 7) ok = false;
        if (ok) { run += 1; runRests.push(rest); }
        else { run = 1; runRests = []; }
      } else { run = 1; runRests = []; }
      prev = n;
      if (run > longest) longest = run;
    });
    rests = runRests;
    var last = nums.length ? nums[nums.length - 1] : null;
    var graceUsed = false;
    if (last !== null && t - last <= 1) cur = run;
    else if (last !== null && t - last === 2) {
      var missed = last + 1, allowed = true;
      for (var j = 0; j < rests.length; j++) if (missed - rests[j] < 7) allowed = false;
      if (allowed) { cur = run; graceUsed = true; }
    }
    var before = null; for (var k = nums.length - 1; k >= 0; k--) { if (nums[k] < t) { before = nums[k]; break; } }
    var todayOn = last === t;
    var gapBack = before !== null && t - before >= 3;
    if (cur === 0 && last !== null && t - last === 2) gapBack = true;
    var used = rests.slice();
    if (graceUsed && last !== null) used.push(last + 1);
    var nextRest = t;
    if (cur > 0 && used.length) nextRest = used[used.length - 1] + 7;
    var restReady = nextRest <= t;
    return { cur: cur, longest: Math.max(longest, E.longestStreak), total: nums.length, todayOn: todayOn, last: last, t: t, gapBack: gapBack, graceUsed: graceUsed, nextRest: nextRest, restReady: restReady };
  }"""

OLD_STREAK = """  function streakInfo() {
    var nums = activeNums(), t = dnum(today()), longest = 0, run = 0, prev = null, cur = 0;
    nums.forEach(function (n) { run = (prev !== null && n - prev <= 2) ? run + 1 : 1; prev = n; if (run > longest) longest = run; });
    var last = nums.length ? nums[nums.length - 1] : null;
    if (last !== null && t - last <= 2) cur = run;
    var before = null; for (var i = nums.length - 1; i >= 0; i--) { if (nums[i] < t) { before = nums[i]; break; } }
    var todayOn = last === t;
    var gapBack = before !== null && t - before >= 3;  // missed 2+ days before today
    return { cur: cur, longest: Math.max(longest, E.longestStreak), total: nums.length, todayOn: todayOn, last: last, t: t, gapBack: gapBack, graceUsed: !todayOn && last !== null && t - last === 2 };
  }"""

WORDING = {
    'en': [
        ("sCurSub: 'Study days in a row'",
         "sCurSub: 'Study days in a row. You can take one rest day every 7 days without losing your streak.'"),
        ("sBufSub: '1-day grace window: missing 1 day won\\'t break your streak. Missing 2 days in a row starts a fresh one.'",
         "sBufSub: 'One rest day every 7 days: missing 1 day won\\'t break your streak if you have not used a rest day in the previous 7 days. A second missed day within those 7 days, or missing 2 days in a row, starts a fresh streak.', restNow: 'Available now', restNext: function (d) { return 'Next available ' + d; }"),
    ],
    'es': [
        ("sCurSub: 'Días de estudio seguidos'",
         "sCurSub: 'Días de estudio seguidos. Puedes tomar un día de descanso cada 7 días sin perder tu racha.'"),
        ("sBufSub: 'Margen de 1 día: si faltas un día, tu racha no se rompe. Si faltas 2 días seguidos, empieza una nueva.'",
         "sBufSub: 'Un día de descanso cada 7 días: si faltas un día, tu racha no se rompe si no has usado un día de descanso en los 7 días anteriores. Si faltas otro día dentro de esos 7 días, o faltas 2 días seguidos, empieza una nueva.', restNow: 'Disponible ahora', restNext: function (d) { return 'Próximo: ' + d; }"),
    ],
    'pt': [
        ("sCurSub: 'Dias de estudo seguidos'",
         "sCurSub: 'Dias de estudo seguidos. Você pode tirar um dia de descanso a cada 7 dias sem perder sua sequência.'"),
        ("sBufSub: 'Margem de 1 dia: faltar 1 dia não quebra sua sequência. Faltar 2 dias seguidos inicia uma nova.'",
         "sBufSub: 'Um dia de descanso a cada 7 dias: faltar 1 dia não quebra sua sequência se você não usou um dia de descanso nos 7 dias anteriores. Faltar outro dia dentro desses 7 dias, ou faltar 2 dias seguidos, inicia uma nova.', restNow: 'Disponível agora', restNext: function (d) { return 'Próximo: ' + d; }"),
    ],
    'fr': [
        ("sCurSub: 'Jours d’étude consécutifs'",
         "sCurSub: 'Jours d’étude consécutifs. Vous pouvez prendre un jour de repos tous les 7 jours sans perdre votre série.'"),
        ("sBufSub: 'Marge d’un jour : manquer 1 jour ne brise pas votre série. Manquer 2 jours de suite en commence une nouvelle.'",
         "sBufSub: 'Un jour de repos tous les 7 jours : manquer 1 jour ne brise pas votre série si vous n’avez pas utilisé de jour de repos au cours des 7 jours précédents. Manquer un autre jour pendant ces 7 jours, ou manquer 2 jours de suite, en commence une nouvelle.', restNow: 'Disponible maintenant', restNext: function (d) { return 'Prochain : ' + d; }"),
    ],
}

FR_HELP_OLD = "(avec 1 jour de repos pour qu’une journée manquée ne brise pas votre série)"
FR_HELP_NEW = "(avec 1 jour de repos tous les 7 jours, pour qu’une journée manquée ne brise pas votre série)"

def apply(s, lang):
    if MARKER in s:
        return s
    s = _one(s, "        applying = true;\n", "        applying = true; window.ttsSyncApplying = true;\n", lang)
    s = _one(s, "        } finally { applying = false; }\n", "        } finally { applying = false; window.ttsSyncApplying = false; }\n", lang)

    s = _one(s, "  var lastSaved = JSON.stringify(sortKeys(E));\n  function save() {\n",
             "  var lastSaved = JSON.stringify(sortKeys(E));\n" + RECONCILE + "  function save() {\n    reconcileTabs();\n", lang)
    s = _one(s, "    try { localStorage.setItem(KEY, j); } catch (e) { /* storage blocked: this visit only */ }",
             "    try { localStorage.setItem(KEY, j); lastSeenRaw = j; } catch (e) { /* storage blocked: this visit only */ }", lang)
    s = _one(s, "window.ttsEngRefresh = function () { E = load(); lastSaved = JSON.stringify(sortKeys(E)); refresh(true); rebuildStrip(); };",
             "window.ttsEngRefresh = function () { E = load(); lastSaved = JSON.stringify(sortKeys(E)); lastSeenRaw = storedRaw(); refresh(true); rebuildStrip(); };", lang)

    s = _one(s, OLD_STREAK, STREAK, lang)

    s = _one(s, "  function record(field, n) {\n    var d = today(), r = E.studyDays[d] || {};",
             "  function record(field, n, day) {\n    reconcileTabs();\n    var d = day || today(), r = E.studyDays[d] || {};", lang)
    s = _one(s, "if (watch && prev !== String(v)) { try { onStore(k, prev, String(v)); }",
             "if (watch && prev !== String(v) && !window.ttsSyncApplying) { try { onStore(k, prev, String(v)); }", lang)

    s = _one(s, "var auLast = new WeakMap(), auPend = 0, auTimer = 0;",
             "var auLast = new WeakMap(), auDays = {}, auTimer = 0;", lang)
    s = _one(s, "if (dt > 0 && dt <= 1.6) { auPend += dt / (el.playbackRate || 1); if (!auTimer)",
             "if (dt > 0 && dt <= 1.6) { var ad = today(); auDays[ad] = (auDays[ad] || 0) + dt / (el.playbackRate || 1); if (!auTimer)", lang)
    s = _one(s, "document.addEventListener('ended', function (e) { var el = e.target; auFlush(); if",
             "document.addEventListener('ended', function (e) { var el = e.target; auFlush(); reconcileTabs(); if", lang)
    s = _one(s, "function auFlush() { clearTimeout(auTimer); auTimer = 0; var s = Math.round(auPend); if (s < 1) return; auPend -= s; E.audioSec += s; record('a', s); }",
             """function auFlush() {
    clearTimeout(auTimer); auTimer = 0;
    Object.keys(auDays).forEach(function (day) {
      var s = Math.round(auDays[day]); if (s < 1) return;
      auDays[day] -= s; if (Math.abs(auDays[day]) < 0.000001) delete auDays[day];
      reconcileTabs(); E.audioSec += s; record('a', s, day);
    });
  }""", lang)

    s = _one(s, "    if (s.todayOn && STREAK_MARKS.indexOf(s.cur) >= 0) q.push(['streak', 'streak', s.cur]);",
             """    if (s.todayOn && STREAK_MARKS.indexOf(s.cur) >= 0) q.push(['streak', 'streak', s.cur]);
    else if (fresh.some(function (id) { return /^streak-/.test(id); })) {
      var crossed = STREAK_MARKS.filter(function (m) { return m <= s.cur; }).pop();
      if (crossed) q.push(['streak', 'streak', crossed]);
    }""", lang)
    s = _one(s, "  function post(type, key, value) {\n", "  function post(type, key, value) {\n    reconcileTabs();\n", lang)
    s = _one(s, "  function commSave() {\n", "  function commSave() {\n    reconcileTabs();\n", lang)
    sc = "setCommunity: function (raw) { var v = validName(raw); if (!v.ok) return v;"
    if sc in s:
        s = _one(s, sc, sc + " reconcileTabs();", lang)

    s = _one(s, "    var r = updateBadges();\n    save();\n    renderResume(r.s);",
             "    reconcileTabs();\n    var r = updateBadges();\n    save();\n    renderResume(r.s);", lang)

    init = "  function init() {\n    var r = updateBadges();  // silent first pass"
    s = _one(s, init, "  function init() {\n    reconcileTabs();\n    var r = updateBadges();  // silent first pass", lang)

    s = _one(s, "statCard(T.sBuf, T.sBufVal, T.sBufSub, 'engStatBuf')",
             "statCard(T.sBuf, s.restReady ? (T.restNow || T.sBufVal) : (T.restNext ? T.restNext(fmtDate(fromNum(s.nextRest), { month: 'short', day: 'numeric' })) : T.sBufVal), T.sBufSub, 'engStatBuf')", lang)

    langs = ['en', 'es'] if lang in ('en', 'es') else [lang]
    # Each page carries its own language strings, and English/Spanish pages also carry the other of those two.
    if lang == 'en':
        langs = ['en', 'es']
    elif lang == 'es':
        langs = ['en', 'es']
    elif lang == 'pt':
        langs = ['en', 'es', 'pt']
    elif lang == 'fr':
        langs = ['en', 'es', 'fr']
    for L in langs:
        for old, new in WORDING[L]:
            if old in s:
                s = _one(s, old, new, lang)
    if lang == 'fr' and FR_HELP_OLD in s:
        s = _one(s, FR_HELP_OLD, FR_HELP_NEW, lang)
    assert MARKER in s
    assert 'one rest day every 7 days' in s or 'cada 7 días' in s or 'a cada 7 dias' in s or 'tous les 7 jours' in s
    return s

def apply_build(out, languages):
    for lang, path in [('en', out)] + [(lang, os.path.join(os.path.dirname(out), lang, 'index.html')) for lang in languages]:
        with open(path, encoding='utf-8') as f:
            s = f.read()
        s = apply(s, lang)
        with open(path, 'w', encoding='utf-8') as f:
            f.write(s)
