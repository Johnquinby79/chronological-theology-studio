  /* ---------------------------------------------------------------- Engagement & Achievements, Wave 2 (tools/engagement/engagement_w2.js)
     Staging only until ENGAGEMENT_W2_LIVE in tools/build_preview.py. tools/engagement_w2.py places this block inside the Wave 1 closure (just before
     window.ttsEng), so it shares E, T, LANG, save(), refresh() and the helpers. Adds to Tab 4: the Weekly Rhythm goal ring (3, 5 or 7 days a week,
     Monday to Sunday), the 9 Era Passport stamps, the printable Completion Certificate (canvas PNG + print), and the fixed bottom button that
     returns to the lesson the reader is on. New synced fields in tts-engagement-v1: weeklyGoal, weeklyGoal_t, eraStamps, certName, certName_t, certDate. */
  (function ttsEngagementW2() {
    var W = {
      en: {
        rhythmT: 'Weekly rhythm', rhythmD: 'Pick a weekly goal that fits your life. The ring fills as you study this week, Monday to Sunday.',
        goalL: 'Weekly goal', goal: function (n) { return n + ' days'; }, ringSub: 'days this week',
        ringAria: function (c, g) { return c + ' of ' + g + ' study days this week'; },
        left: function (r) { return r + ' more day' + (r === 1 ? '' : 's') + ' to hit your weekly rhythm'; },
        doneW: 'Weekly rhythm complete! Well done.', zero: 'A fresh week. Study today to start filling your ring.',
        late: 'Every study day counts. A fresh week starts Monday.',
        passT: 'Era Passport', passD: 'Collect a stamp for each of the 9 sections of the chronological journey. Tap a stamp to open that era on the Timeline.',
        stamped: 'Stamped', completed: 'Completed', prog: 'In progress', notStarted: 'Not started', stampedOn: function (d) { return 'Stamped ' + d; },
        stampAria: function (n, st) { return n + '. ' + st + '. Open this era on 1. Timeline & Reading Plan.'; },
        certT: 'Completion Certificate',
        certD: function (t) { return 'Finish all ' + t + ' reading blocks to unlock a printable certificate.'; },
        certProg: function (d, t) { return d + ' of ' + t + ' reading blocks complete'; },
        certReady: 'Congratulations! You finished every reading block. Your certificate is ready to print or download.',
        certName: 'Name on the certificate', certPh: 'Your name',
        certPrev: 'Preview Sample Certificate', certPrint: 'Print Certificate', certDl: 'Download PNG', certView: 'View Certificate',
        sampleNote: function (t) { return 'Sample Preview: the full certificate unlocks when you finish all ' + t + ' reading blocks.'; },
        dlgT: 'Your certificate', dlgSample: 'Sample Preview', close: 'Close',
        cKick: 'THEOLOGY TIMELINE STUDIO', cTitle: 'Certificate of Completion', cThis: 'This certifies that',
        cDid: 'completed the Chronological Bible Study from Creation to Revelation',
        cSub: function (t) { return t + ' reading blocks across eight eras and the 400-Year Bridge'; },
        cDate: function (d) { return 'Completed ' + d; }, cDateL: 'Date', cSite: 'theologytimeline.com', cMark: 'SAMPLE PREVIEW', cName: 'Your Name',
        backStart: function (e) { return 'Start ' + e + ' →'; }, backCont: function (e) { return 'Continue ' + e + ' →'; },
        backTo: function (e, r) { return 'Back to ' + e + ': ' + r + ' →'; }
      },
      es: {
        rhythmT: 'Ritmo semanal', rhythmD: 'Elige una meta semanal que se ajuste a tu vida. El anillo se llena a medida que estudias esta semana, de lunes a domingo.',
        goalL: 'Meta semanal', goal: function (n) { return n + ' días'; }, ringSub: 'días esta semana',
        ringAria: function (c, g) { return c + ' de ' + g + ' días de estudio esta semana'; },
        left: function (r) { return r === 1 ? 'Te falta 1 día para cumplir tu ritmo semanal' : 'Te faltan ' + r + ' días para cumplir tu ritmo semanal'; },
        doneW: '¡Ritmo semanal cumplido! Bien hecho.', zero: 'Una semana nueva. Estudia hoy para empezar a llenar tu anillo.',
        late: 'Cada día de estudio cuenta. El lunes empieza una semana nueva.',
        passT: 'Pasaporte de eras', passD: 'Reúne un sello por cada una de las 9 secciones del recorrido cronológico. Toca un sello para abrir esa era en la línea de tiempo.',
        stamped: 'Sellado', completed: 'Completado', prog: 'En curso', notStarted: 'Sin empezar', stampedOn: function (d) { return 'Sellado el ' + d; },
        stampAria: function (n, st) { return n + '. ' + st + '. Abrir esta era en 1. Línea de tiempo y plan de lectura.'; },
        certT: 'Certificado de finalización',
        certD: function (t) { return 'Termina los ' + t + ' bloques de lectura para desbloquear un certificado imprimible.'; },
        certProg: function (d, t) { return d + ' de ' + t + ' bloques completados'; },
        certReady: '¡Felicidades! Terminaste todos los bloques de lectura. Tu certificado está listo para imprimir o descargar.',
        certName: 'Nombre en el certificado', certPh: 'Tu nombre',
        certPrev: 'Vista previa del certificado', certPrint: 'Imprimir certificado', certDl: 'Descargar PNG', certView: 'Ver certificado',
        sampleNote: function (t) { return 'Vista previa de muestra: el certificado completo se desbloquea cuando termines los ' + t + ' bloques de lectura.'; },
        dlgT: 'Tu certificado', dlgSample: 'Vista previa de muestra', close: 'Cerrar',
        cKick: 'THEOLOGY TIMELINE STUDIO', cTitle: 'Certificado de finalización', cThis: 'Se certifica que',
        cDid: 'completó el estudio cronológico de la Biblia, de la Creación al Apocalipsis',
        cSub: function (t) { return t + ' bloques de lectura a lo largo de ocho eras y el puente de 400 años'; },
        cDate: function (d) { return 'Completado el ' + d; }, cDateL: 'Fecha', cSite: 'theologytimeline.com', cMark: 'VISTA PREVIA', cName: 'Tu nombre',
        backStart: function (e) { return 'Comenzar ' + e + ' →'; }, backCont: function (e) { return 'Continuar ' + e + ' →'; },
        backTo: function (e, r) { return 'Volver a ' + e + ': ' + r + ' →'; }
      }
    }[LANG];
    var GOALS = [3, 5, 7], DATE_RE = /^\d{4}-\d{2}-\d{2}$/;
    var BOOK = 'M12 6.253v13m0-13C10.832 5.477 9.246 5 7.5 5S4.168 5.477 3 6.253v13C4.168 18.477 5.754 18 7.5 18s3.332.477 4.5 1.253m0-13C13.168 5.477 14.754 5 16.5 5c1.747 0 3.332.477 4.5 1.253v13C19.832 18.477 18.247 18 16.5 18c-1.746 0-3.332.477-4.5 1.253';
    // one emblem per section (24x24 stroke paths): tree, tablets, crown, scroll, city wall, oil lamp, fish, letter, morning star
    var STAMP = {
      'era-1': 'M12 21v-6.5M7 21h10M12 14.5c-3.3 0-6-2.4-6-5.3C6 6.2 8.7 3.5 12 3.5s6 2.7 6 5.7c0 2.9-2.7 5.3-6 5.3zM12 11l-2.2-2M12 12.2l2.4-2.4',
      'era-2': 'M4.5 20V8.5a3.25 3.25 0 016.5 0V20zM13 20V8.5a3.25 3.25 0 016.5 0V20zM6.8 11.5h2M6.8 14.5h2M15.3 11.5h2M15.3 14.5h2M3.5 20h17',
      'era-3': 'M3.5 8l4.2 4.2L12 6l4.3 6.2L20.5 8l-2 9.5h-13zM5.5 20.5h13',
      'era-4': 'M7 4.5h10.5a2 2 0 012 2v12a2 2 0 01-2 2H7M7 4.5a2 2 0 00-2 2v1.5h4V6.5a2 2 0 00-2-2zM9 8v10.5a2 2 0 01-2 2M11.5 9h5M11.5 12h5M11.5 15h3.5',
      'era-5': 'M3 21V8h2.4v2.2h2.4V8h2.4v2.2h3.6V8h2.4v2.2h2.4V8H21v13zM10 21v-4.2a2 2 0 014 0V21M2.5 21h19',
      'era-bridge': 'M3.5 14c0-1.9 2.1-3 5-3h6.5c2.1 0 3.8-.9 5-2.8 0 4-2.2 6.8-6.3 6.8H8c-2.6 0-4.5-.3-4.5-1zM8.5 18.5h7M12 15v3.5M7.2 6.2c.8 1 1.3 1.8 1.3 2.5a1.3 1.3 0 01-2.6 0c0-.7.5-1.5 1.3-2.5z',
      'era-6': 'M2.5 12c3.2-4.6 8.4-6 12.6-3.3L20.5 5v14l-5.4-3.7C10.9 18 5.7 16.6 2.5 12zM8.3 11.1h.01',
      'era-7': 'M3.5 6.5h17v11h-17zM3.5 7.5l8.5 6 8.5-6M14 15.5h3.5',
      'era-8': 'M12 2.5v4M12 17.5v4M2.5 12h4M17.5 12h4M5.3 5.3l2.4 2.4M16.3 16.3l2.4 2.4M5.3 18.7l2.4-2.4M16.3 7.7l2.4-2.4M12 8.6l1.1 2.3 2.3 1.1-2.3 1.1-1.1 2.3-1.1-2.3-2.3-1.1 2.3-1.1z'
    };
    function motion() { return typeof ttsMotion === 'function' ? ttsMotion() : 'auto'; }
    function normName(v) { return String(v == null ? '' : v).replace(/[<>\u0000-\u001f]/g, '').replace(/\s+/g, ' ').slice(0, 40); }
    function readSaved() { var r = readJSON(KEY); return r && typeof r === 'object' ? r : {}; }

    // ---- data: extend clean() and merge() so the new fields survive saving and sync
    var w1Clean = clean;
    clean = function (o) {
      var b = w1Clean(o), src = o && typeof o === 'object' ? o : {};
      var g = Math.floor(+src.weeklyGoal || 0);
      b.weeklyGoal = GOALS.indexOf(g) >= 0 ? g : 5;
      b.weeklyGoal_t = Math.max(0, +src.weeklyGoal_t || 0);
      b.eraStamps = {};
      if (src.eraStamps && typeof src.eraStamps === 'object') Object.keys(src.eraStamps).forEach(function (k) {
        var v = src.eraStamps[k]; if (/^era-[a-z0-9]{1,10}$/.test(k) && typeof v === 'string' && (v === 'done' || DATE_RE.test(v))) b.eraStamps[k] = v;
      });
      b.certName = normName(src.certName);
      b.certName_t = Math.max(0, +src.certName_t || 0);
      b.certDate = typeof src.certDate === 'string' && DATE_RE.test(src.certDate) ? src.certDate : null;
      return b;
    };
    var w1Merge = merge;
    merge = function (a, b) {
      var o = w1Merge(a, b); if (!o) return o;
      var x = clean(a), y = clean(b);
      var g = y.weeklyGoal_t > x.weeklyGoal_t ? y : x; o.weeklyGoal = g.weeklyGoal; o.weeklyGoal_t = g.weeklyGoal_t;
      var n = y.certName_t > x.certName_t ? y : x; o.certName = n.certName || x.certName || y.certName; o.certName_t = n.certName_t;
      o.certDate = x.certDate && y.certDate ? (x.certDate < y.certDate ? x.certDate : y.certDate) : (x.certDate || y.certDate);
      o.eraStamps = {};
      Object.keys(Object.assign({}, x.eraStamps, y.eraStamps)).forEach(function (k) {
        var p = x.eraStamps[k], q = y.eraStamps[k];
        if (p && q && p !== 'done' && q !== 'done') o.eraStamps[k] = p < q ? p : q;
        else o.eraStamps[k] = (p && p !== 'done') ? p : (q && q !== 'done') ? q : (p || q);
      });
      return sortKeys(o);
    };
    window.ttsEngMerge = merge;
    (function () { var c2 = clean(readSaved()); ['weeklyGoal', 'weeklyGoal_t', 'eraStamps', 'certName', 'certName_t', 'certDate'].forEach(function (k) { E[k] = c2[k]; }); })();

    // ---- progress per section (the real reading state)
    function sections() {
      var bs = (G.state() || {}).blockStatuses || {};
      return trackedEras().map(function (x) {
        var d = x.blocks.filter(function (b) { return bs[b.id] === 'completed'; }).length;
        var r = x.blocks.some(function (b) { return bs[b.id] === 'reading'; });
        return { era: x.era, done: d, total: x.blocks.length, complete: d === x.blocks.length, started: d > 0 || r };
      });
    }
    function totals(sec) { var d = 0, t = 0; sec.forEach(function (s) { d += s.done; t += s.total; }); return { done: d, total: t, all: t > 0 && d === t }; }
    var firstPass = true;
    function stampDates(sec) {  // eras already finished before Wave 2 show "Completed" (date unknown); later ones keep the day they were finished
      var t = totals(sec), changed = false;
      sec.forEach(function (s) { if (s.complete && !E.eraStamps[s.era.id]) { E.eraStamps[s.era.id] = firstPass ? 'done' : today(); changed = true; } });
      if (t.all && !E.certDate) { E.certDate = today(); changed = true; }
      firstPass = false;
      return changed;
    }

    // ---- weekly rhythm (local calendar week, Monday to Sunday)
    function week() {
      var t = dnum(today()), dow = (new Date().getDay() + 6) % 7, mon = t - dow, days = [], c = 0;
      for (var i = 0; i < 7; i++) { var n = mon + i, k = fromNum(n), on = n <= t && isActive(E.studyDays[k]); if (on) c++; days.push({ k: k, on: on, future: n > t, today: n === t }); }
      return { count: c, days: days, left: 6 - dow + (days[dow].on ? 0 : 1) };
    }
    function ringSvg(c, g) {
      var r = 48, C = 2 * Math.PI * r, p = Math.min(1, g ? c / g : 0), off = C * (1 - p);
      return '<svg class="eng-ring" viewBox="0 0 120 120" width="120" height="120" role="img" aria-label="' + esc(W.ringAria(c, g)) + '">' +
        '<circle class="eng-ring-track" cx="60" cy="60" r="' + r + '" fill="none" stroke-width="11"/>' +
        '<circle class="eng-ring-bar' + (c >= g ? ' full' : '') + '" cx="60" cy="60" r="' + r + '" fill="none" stroke-width="11" stroke-linecap="round" stroke-dasharray="' + C.toFixed(2) + '" stroke-dashoffset="' + off.toFixed(2) + '" transform="rotate(-90 60 60)"/>' +
        '<text class="eng-ring-num" x="60" y="62" text-anchor="middle" font-size="26" font-weight="800">' + c + ' / ' + g + '</text>' +
        '<text class="eng-ring-sub" x="60" y="82" text-anchor="middle" font-size="10.5" font-weight="600">' + esc(W.ringSub) + '</text></svg>';
    }
    function rhythmHtml() {
      var g = E.weeklyGoal || 5, w = week(), rem = Math.max(0, g - w.count), msg;
      if (w.count >= g) msg = W.doneW; else if (rem > w.left) msg = W.late; else if (!w.count) msg = W.zero; else msg = W.left(rem);
      var seg = GOALS.map(function (n) { return '<button type="button" role="radio" class="eng-seg-b" data-eng-goal="' + n + '" aria-checked="' + (n === g ? 'true' : 'false') + '" tabindex="' + (n === g ? '0' : '-1') + '">' + esc(W.goal(n)) + '</button>'; }).join('');
      var dots = w.days.map(function (d) {
        var lbl = fmtDate(d.k, { weekday: 'narrow' });
        return '<span class="eng-wd' + (d.on ? ' on' : '') + (d.future ? ' fut' : '') + (d.today ? ' tdy' : '') + '" title="' + esc(fmtDate(d.k, { weekday: 'long', month: 'short', day: 'numeric' })) + '"><i></i><b>' + esc(lbl) + '</b></span>';
      }).join('');
      return '<div class="eng-rhythm"><div class="eng-ring-wrap" id="engRing">' + ringSvg(w.count, g) + '</div><div class="eng-rhythm-main">' +
        '<h3 class="font-serif-display eng-h3">' + esc(W.rhythmT) + '</h3><p class="eng-sub">' + esc(W.rhythmD) + '</p>' +
        '<div class="eng-seg" role="radiogroup" aria-label="' + esc(W.goalL) + '" id="engGoalSeg">' + seg + '</div>' +
        '<p class="eng-rhythm-st" id="engRhythmSt" role="status" aria-live="polite">' + esc(msg) + '</p>' +
        '<div class="eng-week" aria-hidden="true">' + dots + '</div></div></div>';
    }

    // ---- era passport
    function stampSvg(s, state) {
      var r = 21, C = 2 * Math.PI * r, p = s.total ? s.done / s.total : 0;
      return '<svg class="eng-stsvg" viewBox="0 0 48 48" width="64" height="64" aria-hidden="true" focusable="false">' +
        '<circle class="st-bg" cx="24" cy="24" r="' + r + '"/>' +
        '<circle class="st-ring" cx="24" cy="24" r="' + r + '" fill="none" stroke-width="2.2"' + (state === 'not' ? ' stroke-dasharray="3 2.6"' : '') + '/>' +
        (state === 'prog' ? '<circle class="st-arc" cx="24" cy="24" r="' + r + '" fill="none" stroke-width="2.8" stroke-linecap="round" stroke-dasharray="' + C.toFixed(2) + '" stroke-dashoffset="' + (C * (1 - p)).toFixed(2) + '" transform="rotate(-90 24 24)"/>' : '') +
        '<circle class="st-in" cx="24" cy="24" r="16.5" fill="none" stroke-width="0.9" stroke-dasharray="1.6 2"/>' +
        '<g transform="translate(13.2 13.2) scale(0.9)"><path class="st-ic" d="' + (STAMP[s.era.id] || STAMP['era-8']) + '" fill="none" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></g></svg>';
    }
    function passportHtml(sec) {
      return '<div class="eng-pass" id="engPassGrid">' + sec.map(function (s) {
        var state = s.complete ? 'done' : s.started ? 'prog' : 'not', dt = E.eraStamps[s.era.id];
        var stTxt = state === 'done' ? (dt && dt !== 'done' ? W.stampedOn(fmtDate(dt)) : W.completed) : state === 'prog' ? W.prog + ' · ' + s.done + '/' + s.total : W.notStarted;
        var name = s.era.badge, title = s.era.shortTitle || '';
        return '<button type="button" class="eng-stamp is-' + state + '" data-eng-era="' + esc(s.era.id) + '" aria-label="' + esc(W.stampAria(name + ': ' + title, (state === 'done' ? W.stamped + ', ' : '') + stTxt)) + '">' +
          '<span class="eng-st-ic">' + stampSvg(s, state) + '</span><span class="eng-st-l">' + esc(name) + '</span><span class="eng-st-t">' + esc(title) + '</span>' +
          '<span class="eng-st-s">' + esc(stTxt) + '</span></button>';
      }).join('') + '</div>';
    }

    // ---- certificate
    function certHtml(t) {
      var pct = t.total ? Math.round(t.done / t.total * 100) : 0;
      var btns = t.all ? '<button type="button" class="eng-btn" id="engCertPrint">' + esc(W.certPrint) + '</button><button type="button" class="eng-btn2" id="engCertDl">' + esc(W.certDl) + '</button><button type="button" class="eng-btn2" id="engCertView">' + esc(W.certView) + '</button>'
        : '<button type="button" class="eng-btn2" id="engCertPreview">' + esc(W.certPrev) + '</button>';
      return '<p class="eng-cert-p" id="engCertProg">' + esc(W.certProg(t.done, t.total)) + '</p>' +
        '<div class="eng-cert-bar" role="progressbar" aria-valuemin="0" aria-valuemax="100" aria-valuenow="' + pct + '" aria-label="' + esc(W.certProg(t.done, t.total)) + '"><i style="width:' + pct + '%"></i></div>' +
        '<p class="eng-sub" id="engCertMsg">' + esc(t.all ? W.certReady : W.certD(t.total)) + '</p>' +
        '<div class="eng-row eng-cert-btns" id="engCertBtns" data-unlocked="' + (t.all ? '1' : '0') + '">' + btns + '</div>';
    }
    function certNameVal() { return normName(E.certName || E.community_display_name || '').trim(); }
    var certEl = null, certSample = false, certFrom = null;
    function openCert(sample, from) {
      certSample = !!sample; certFrom = from || null;
      if (!certEl) {
        certEl = document.createElement('div'); certEl.className = 'eng-ov'; certEl.id = 'engCertOv'; certEl.hidden = true;
        certEl.innerHTML = '<div class="eng-dlg eng-cert-dlg" role="dialog" aria-modal="true" aria-labelledby="engCertDlgT"><div class="eng-dlg-head"><h2 id="engCertDlgT"></h2><button type="button" class="eng-x" data-eng-cclose aria-label="' + esc(W.close) + '">×</button></div>' +
          '<p class="eng-cert-tag" id="engCertTag"></p><div class="eng-canvas-wrap"><canvas id="engCertCanvas" width="1650" height="1275"></canvas></div>' +
          '<div class="eng-row" id="engCertDlgBtns"></div><p class="eng-priv" id="engCertDlgNote"></p></div>';
        document.body.appendChild(certEl);
        certEl.addEventListener('click', function (e) {
          if (e.target === certEl || e.target.closest('[data-eng-cclose]')) { closeCert(); return; }
          if (e.target.closest('#engCertDlgPrint')) { printCert(); return; }
          if (e.target.closest('#engCertDlgDl')) downloadCert();
        });
        certEl.addEventListener('keydown', function (e) {
          if (e.key === 'Escape') { e.preventDefault(); closeCert(); }
          if (e.key === 'Tab') { var f = certEl.querySelectorAll('button'); if (!f.length) return; var a = f[0], z = f[f.length - 1]; if (e.shiftKey && document.activeElement === a) { e.preventDefault(); z.focus(); } else if (!e.shiftKey && document.activeElement === z) { e.preventDefault(); a.focus(); } }
        });
      }
      var tt = totals(sections());
      document.getElementById('engCertDlgT').textContent = certSample ? W.dlgSample : W.dlgT;
      var tag = document.getElementById('engCertTag'); tag.textContent = certSample ? W.sampleNote(tt.total) : ''; tag.hidden = !certSample;
      document.getElementById('engCertDlgBtns').innerHTML = certSample ? '' : '<button type="button" class="eng-btn" id="engCertDlgPrint">' + esc(W.certPrint) + '</button><button type="button" class="eng-btn2" id="engCertDlgDl">' + esc(W.certDl) + '</button>';
      document.getElementById('engCertDlgNote').textContent = certSample ? '' : T.shareNote;
      drawCert(document.getElementById('engCertCanvas'), certSample);
      certEl.hidden = false; document.documentElement.classList.add('eng-lock');
      setTimeout(function () { var x = certEl.querySelector('[data-eng-cclose]'); if (x) x.focus(); }, 0);
    }
    function closeCert() { if (!certEl) return; certEl.hidden = true; document.documentElement.classList.remove('eng-lock'); if (certFrom && certFrom.focus) certFrom.focus(); }
    function fitFont(x, text, weight, size, family, maxW) { var s = size; do { x.font = weight + ' ' + s + 'px ' + family; s -= 2; } while (x.measureText(text).width > maxW && s > 24); }
    function drawCert(c, sample) {
      if (!c) return null;
      var Wd = 1650, H = 1275, cx = Wd / 2; c.width = Wd; c.height = H;
      var x = c.getContext('2d'); if (!x) return c;
      var SERIF = 'Georgia,"Times New Roman",serif', SANS = 'system-ui,-apple-system,"Segoe UI",sans-serif';
      var tt = totals(sections());
      var g = x.createLinearGradient(0, 0, Wd, H); g.addColorStop(0, '#FBF9F5'); g.addColorStop(0.55, '#f7efdf'); g.addColorStop(1, '#f1e4c8'); x.fillStyle = g; x.fillRect(0, 0, Wd, H);
      var rg = x.createRadialGradient(cx, H / 2, 200, cx, H / 2, 1000); rg.addColorStop(0, 'rgba(255,255,255,0.35)'); rg.addColorStop(1, 'rgba(180,83,9,0.10)'); x.fillStyle = rg; x.fillRect(0, 0, Wd, H);
      x.strokeStyle = '#B45309'; x.lineWidth = 14; x.strokeRect(40, 40, Wd - 80, H - 80);
      x.strokeStyle = 'rgba(180,83,9,0.45)'; x.lineWidth = 2; x.strokeRect(66, 66, Wd - 132, H - 132);
      x.strokeStyle = 'rgba(247,147,26,0.55)'; x.lineWidth = 1.5; x.strokeRect(76, 76, Wd - 152, H - 152);
      [[76, 76], [Wd - 76, 76], [76, H - 76], [Wd - 76, H - 76]].forEach(function (p) { x.save(); x.translate(p[0], p[1]); x.rotate(Math.PI / 4); x.fillStyle = '#F7931A'; x.fillRect(-11, -11, 22, 22); x.fillStyle = '#FBF9F5'; x.fillRect(-5, -5, 10, 10); x.restore(); });
      // emblem: the site mark (open book on a dark rounded square)
      var ex = cx - 58, ey = 120, es = 116;
      x.fillStyle = '#4A4A4A'; x.beginPath(); if (x.roundRect) x.roundRect(ex, ey, es, es, 26); else x.rect(ex, ey, es, es); x.fill();
      try { var bp = new Path2D(BOOK), sc = (es * 0.7) / 24; x.save(); x.translate(ex + es * 0.15, ey + es * 0.15); x.scale(sc, sc); x.lineWidth = 1.8; x.strokeStyle = '#F7931A'; x.lineCap = 'round'; x.lineJoin = 'round'; x.stroke(bp); x.restore(); } catch (e) { /* Path2D missing: the square stays */ }
      x.textAlign = 'center'; x.textBaseline = 'alphabetic';
      x.fillStyle = '#B45309'; x.font = '700 28px ' + SANS; if ('letterSpacing' in x) x.letterSpacing = '6px'; x.fillText(W.cKick, cx, 300); if ('letterSpacing' in x) x.letterSpacing = '0px';
      x.fillStyle = '#1c1917'; fitFont(x, W.cTitle, '700', 86, SERIF, Wd - 300); x.fillText(W.cTitle, cx, 400);
      x.strokeStyle = '#B45309'; x.lineWidth = 2; x.beginPath(); x.moveTo(cx - 260, 442); x.lineTo(cx - 24, 442); x.moveTo(cx + 24, 442); x.lineTo(cx + 260, 442); x.stroke();
      x.save(); x.translate(cx, 442); x.rotate(Math.PI / 4); x.fillStyle = '#F7931A'; x.fillRect(-8, -8, 16, 16); x.restore();
      x.fillStyle = '#57534e'; x.font = 'italic 400 38px ' + SERIF; x.fillText(W.cThis, cx, 530);
      var nm = certNameVal() || W.cName;
      x.fillStyle = '#1c1917'; fitFont(x, nm, '700', 100, SERIF, Wd - 420); x.fillText(nm, cx, 650);
      x.strokeStyle = 'rgba(28,25,23,0.55)'; x.lineWidth = 2; x.beginPath(); x.moveTo(cx - 470, 685); x.lineTo(cx + 470, 685); x.stroke();
      x.fillStyle = '#292524'; x.font = '400 42px ' + SERIF;
      var nl = wrapText(x, W.cDid, cx, 770, 1150, 56, 2);
      x.fillStyle = '#57534e'; x.font = '500 28px ' + SANS; x.fillText(W.cSub(tt.total || 50), cx, 770 + nl * 56 + 28);
      // seal
      var sx = cx, sy = H - 225, R = 92;
      x.beginPath(); x.arc(sx, sy, R, 0, Math.PI * 2); x.fillStyle = '#fef3c7'; x.fill(); x.lineWidth = 8; x.strokeStyle = '#B45309'; x.stroke();
      x.beginPath(); x.arc(sx, sy, R - 18, 0, Math.PI * 2); x.setLineDash([6, 8]); x.lineWidth = 2.5; x.stroke(); x.setLineDash([]);
      for (var i = 0; i < 9; i++) { var an = -Math.PI / 2 + i * 2 * Math.PI / 9; x.beginPath(); x.arc(sx + Math.cos(an) * (R - 38), sy + Math.sin(an) * (R - 38), 5, 0, Math.PI * 2); x.fillStyle = '#F7931A'; x.fill(); }
      try { var stp = new Path2D(IC.star), s2 = 46 / 24; x.save(); x.translate(sx - 23, sy - 23); x.scale(s2, s2); x.lineWidth = 1.7; x.strokeStyle = '#B45309'; x.lineJoin = 'round'; x.stroke(stp); x.restore(); } catch (e) { /* no Path2D */ }
      // date and site
      var dIso = sample ? today() : (E.certDate || today());
      var dTxt = fmtDate(dIso, { month: 'long', day: 'numeric', year: 'numeric' });
      x.strokeStyle = 'rgba(28,25,23,0.5)'; x.lineWidth = 2; x.beginPath(); x.moveTo(230, H - 220); x.lineTo(620, H - 220); x.moveTo(Wd - 620, H - 220); x.lineTo(Wd - 230, H - 220); x.stroke();
      x.fillStyle = '#1c1917'; x.font = '600 30px ' + SANS; x.fillText(W.cDate(dTxt), 425, H - 236);
      x.fillStyle = '#78716c'; x.font = '600 22px ' + SANS; x.fillText(W.cDateL, 425, H - 188);
      x.fillStyle = '#1c1917'; x.font = '700 32px ' + SERIF; x.fillText('Theology Timeline Studio', Wd - 425, H - 236);
      x.fillStyle = '#B45309'; x.font = '700 24px ' + SANS; x.fillText(W.cSite, Wd - 425, H - 188);
      if (sample) {
        x.save(); x.translate(cx, H / 2 + 40); x.rotate(-0.38); x.fillStyle = 'rgba(180,83,9,0.13)'; x.font = '800 150px ' + SANS; x.fillText(W.cMark, 0, 50); x.restore();
        x.fillStyle = '#B45309'; x.font = '800 24px ' + SANS; x.textAlign = 'left'; x.fillText(W.cMark, 104, 124); x.textAlign = 'center';
      }
      return c;
    }
    function certCanvas() { var c = document.getElementById('engCertCanvas'); if (!c || certSample) { c = document.createElement('canvas'); drawCert(c, false); } return c; }
    function downloadCert() {
      if (!totals(sections()).all) return;
      var c = certCanvas(), name = (LANG === 'es' ? 'theology-timeline-certificado' : 'theology-timeline-certificate') + '.png';
      function go(url, revoke) { var a = document.createElement('a'); a.href = url; a.download = name; document.body.appendChild(a); a.click(); a.remove(); if (revoke) setTimeout(function () { URL.revokeObjectURL(url); }, 4000); }
      try { if (c.toBlob) c.toBlob(function (bl) { if (bl) go(URL.createObjectURL(bl), true); else go(c.toDataURL('image/png'), false); }, 'image/png'); else go(c.toDataURL('image/png'), false); } catch (e) { /* storage or canvas blocked */ }
    }
    function printCert() {
      if (!totals(sections()).all) return;
      var c = certCanvas(), url; try { url = c.toDataURL('image/png'); } catch (e) { return; }
      var box = document.getElementById('engCertPrintBox');
      if (!box) { box = document.createElement('div'); box.id = 'engCertPrintBox'; document.body.appendChild(box); }
      box.innerHTML = '<img alt="' + esc(W.cTitle) + '" src="' + url + '">';
      var pg = document.getElementById('engCertPage');
      if (!pg) { pg = document.createElement('style'); pg.id = 'engCertPage'; pg.textContent = '@page { size: landscape; margin: 0.35in; }'; document.head.appendChild(pg); }
      document.documentElement.classList.add('eng-printing');
      var done = function () { document.documentElement.classList.remove('eng-printing'); var p = document.getElementById('engCertPage'); if (p) p.remove(); window.removeEventListener('afterprint', done); };
      window.addEventListener('afterprint', done);
      setTimeout(function () { try { window.print(); } catch (e) { done(); } }, 60);
    }

    // ---- the bottom button of Tab 4: back to the lesson the reader is on
    function backTarget() {
      var n = nextInfo();
      if (n.done) return { label: T.back, era: null, block: null, kind: 'done' };
      var en = T.eraName(n.era);
      if (!n.anyDone) return { label: W.backStart(en), era: n.era.id, block: n.block.id, kind: 'new' };
      var ref = noDash(n.block.shortRef || n.block.ref || ''), lbl = W.backTo(en, ref);
      if (!ref || lbl.length > 42) lbl = W.backCont(en);
      return { label: lbl, era: n.era.id, block: n.block.id, kind: 'lesson' };
    }
    function openEra(id, blockId) {
      var st = G.state(); if (!st) return;
      st.selectedEraId = id;
      try { goToTab('timeline'); } catch (e) { return; }
      try { renderEraRail(); renderEraDetail(); } catch (e) { /* the timeline renders on its own */ }
      var card = document.querySelector('.era-card[data-era-id="' + id + '"]');
      if (card) try { card.scrollIntoView({ behavior: 'auto', block: 'nearest', inline: 'center' }); } catch (e) { /* ignore */ }
      setTimeout(function () {
        var row = blockId ? document.getElementById('block-' + blockId) : null, tgt = row || document.getElementById('eraDetailContainer');
        if (!tgt) return;
        tgt.scrollIntoView({ behavior: motion(), block: row ? 'center' : 'start' });
        if (row) { try { row.focus({ preventScroll: true }); } catch (e) { /* ignore */ } row.classList.add('ring-2', 'ring-amber-500'); setTimeout(function () { row.classList.remove('ring-2', 'ring-amber-500'); }, 2200); }
      }, 180);
    }
    function goBack() {
      var b = backTarget();
      if (b.kind === 'done') {
        try { goToTab('timeline'); } catch (e) { return; }
        setTimeout(function () { var r = document.getElementById('eraRail'); if (r) r.scrollIntoView({ behavior: motion(), block: 'center' }); }, 180);
        return;
      }
      openEra(b.era, b.block);
    }

    // ---- render into Tab 4
    function card(id, title, sub, body) {
      return '<div class="eng-card" id="' + id + '"><h3 class="font-serif-display eng-h3">' + esc(title) + '</h3>' + (sub ? '<p class="eng-sub">' + esc(sub) + '</p>' : '') + body + '</div>';
    }
    function build() {
      var root = document.getElementById('engProgress'); if (!root || root.dataset.w2) return !!(root && root.dataset.w2);
      var heat = document.getElementById('engHeat'), badges = document.getElementById('engBadges'), comm = document.getElementById('engCommunity');
      if (!heat || !badges || !comm) return false;
      root.dataset.w2 = '1';
      heat.closest('.eng-card').insertAdjacentHTML('beforebegin', '<div class="eng-card" id="engRhythm"><div id="engRhythmBody"></div></div>');
      heat.closest('.eng-card').insertAdjacentHTML('afterend', card('engPassport', W.passT, W.passD, '<div id="engPassBody"></div>'));
      badges.closest('.eng-card').insertAdjacentHTML('afterend', card('engCert', W.certT, '', '<div id="engCertBody"></div>' +
        '<label class="eng-label" for="engCertName">' + esc(W.certName) + '</label><input id="engCertName" class="eng-input" type="text" maxlength="40" autocomplete="name" spellcheck="false" placeholder="' + esc(W.certPh) + '">'));
      var nm = document.getElementById('engCertName'); nm.value = certNameVal();
      var nt = 0;
      nm.addEventListener('input', function () { clearTimeout(nt); nt = setTimeout(function () { E.certName = normName(nm.value).trim(); E.certName_t = Date.now(); save(); }, 400); });
      nm.addEventListener('change', function () { clearTimeout(nt); E.certName = normName(nm.value).trim(); E.certName_t = Date.now(); save(); });
      var bk = root.querySelector('.eng-back');
      if (bk) { bk.id = 'engBack'; bk.removeAttribute('data-goto-tab'); bk.classList.remove('guide-jump-btn'); }
      return true;
    }
    function setHtml(el, html) { if (el && el._sig !== html) { el._sig = html; el.innerHTML = html; } }
    function render() {
      if (!build()) return;
      var sec = sections(), t = totals(sec);
      if (stampDates(sec)) save();
      setHtml(document.getElementById('engRhythmBody'), rhythmHtml());
      setHtml(document.getElementById('engPassBody'), passportHtml(sec));
      setHtml(document.getElementById('engCertBody'), certHtml(t));
      var nm = document.getElementById('engCertName'); if (nm && document.activeElement !== nm && !nm.value) nm.value = certNameVal();
      var bk = document.getElementById('engBack');
      if (bk) { var b = backTarget(); if (bk.textContent !== b.label) bk.textContent = b.label; bk.dataset.engKind = b.kind; if (b.era) bk.dataset.engEra = b.era; else delete bk.dataset.engEra; }
    }
    var w1Render = renderProgress;
    renderProgress = function (s) { var r = w1Render.apply(this, arguments); try { render(); } catch (e) { /* Wave 2 is optional */ } return r; };
    stampDates(sections());  // first pass: sections already finished keep "Completed"

    document.addEventListener('click', function (e) {
      var t = e.target && e.target.closest ? e.target : null; if (!t) return;
      if (t.closest('#engBack')) { e.preventDefault(); goBack(); return; }
      var sb = t.closest('#engPassGrid [data-eng-era]'); if (sb) { openEra(sb.dataset.engEra, null); return; }
      var gb = t.closest('[data-eng-goal]');
      if (gb) { var v = +gb.dataset.engGoal; if (GOALS.indexOf(v) >= 0 && v !== E.weeklyGoal) { E.weeklyGoal = v; E.weeklyGoal_t = Date.now(); save(); } render(); var nb = document.querySelector('[data-eng-goal="' + v + '"]'); if (nb) nb.focus(); return; }
      if (t.closest('#engCertPreview')) { openCert(true, t.closest('button')); return; }
      if (t.closest('#engCertView')) { openCert(false, t.closest('button')); return; }
      if (t.closest('#engCertPrint')) { printCert(); return; }
      if (t.closest('#engCertDl')) { downloadCert(); return; }
    });
    document.addEventListener('keydown', function (e) {
      var b = e.target && e.target.closest ? e.target.closest('[data-eng-goal]') : null; if (!b) return;
      var i = GOALS.indexOf(+b.dataset.engGoal), j = -1;
      if (e.key === 'ArrowRight' || e.key === 'ArrowDown') j = Math.min(GOALS.length - 1, i + 1); else if (e.key === 'ArrowLeft' || e.key === 'ArrowUp') j = Math.max(0, i - 1); else return;
      e.preventDefault(); var nb = document.querySelector('[data-eng-goal="' + GOALS[j] + '"]'); if (nb) nb.click();
    });
    window.ttsEngW2 = { week: week, sections: sections, back: backTarget, render: render, drawCert: function (sample) { var c = document.createElement('canvas'); drawCert(c, !!sample); return c; } };
  })();
