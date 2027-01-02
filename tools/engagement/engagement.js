/* Engagement & Achievements, Wave 1 (tools/engagement/engagement.js, built in by tools/engagement.py; staging only until ENGAGEMENT_LIVE).
   Streaks with a 1-day grace window, a 12-week activity heatmap, 14 badges with share cards, the Tab 1 Resume & Highlights bar,
   the opt-in community celebration strip (Supabase RPCs get_public_community_milestones / get_weekly_community_pulse, zero PII)
   and the opt-in community sharing card. Data: localStorage tts-engagement-v1, synced in public.user_progress.payload.eng. */
(function ttsEngagement() {
  'use strict';
  var LANG = (document.documentElement.getAttribute('lang') || 'en').slice(0, 2) === 'es' ? 'es' : 'en';
  var KEY = 'tts-engagement-v1', READER_KEY = 'tts-reader-progress-v1', STATE_KEY = 'theology_studio_state_v2';
  var SB_URL = 'https://ymfiguujvopxzylttafd.supabase.co', SB_KEY = 'sb_publishable_g1L9eyqvqD8I5tMAcl7veA_6oWiO_d0';
  var CACHE_KEY = 'tts-community-cache-v1', HIDE_KEY = 'tts-strip-hidden-v1';
  var STREAK_MARKS = [3, 7, 14, 21, 30, 40, 50, 60, 75, 100, 150, 200, 250, 300, 365];
  var BAD = ['fuck','fuk','shit','bitch','cunt','dickhead','cocksuck','pussy','asshole','bastard','whore','slut','faggot','nigg','retard','rapist','porn','penis','vagina','boob','tits','jizz','dildo','nazi','hitler','satan','666','goddamn','wtf','stfu','puta','puto','mierda','pendejo','cabron','chinga','verga','culero','marica','joder','zorra','pinche','carajo'];

  // ---------------------------------------------------------------- strings
  var T = {
    en: {
      tab: '4. Progress & Badges', kicker: 'Your Study Rhythm · Streaks & Badges', h2: 'Progress & Badges',
      intro: 'Your streak, study days and badges are saved in this browser and sync across your devices when you use Sync progress. There is no pressure and no race: every chapter counts.',
      sCur: 'Current streak', sLong: 'Longest streak', sTotal: 'Total study days', sBuf: 'Rest day buffer',
      sCurSub: 'Study days in a row. You can take one rest day every 7 days without losing your streak.', sLongSub: 'Your best run so far', sTotalSub: 'Days with any study', sBufVal: '1 day',
      sBufSub: 'One rest day every 7 days: missing 1 day won\'t break your streak if you have not used a rest day in the previous 7 days. A second missed day within those 7 days, or missing 2 days in a row, starts a fresh streak.', restNow: 'Available now', restNext: function (d) { return 'Next available ' + d; },
      day: 'day', days: 'days',
      def: 'A study day counts when you mark a chapter or reading block done, listen to 2 or more minutes of chapter audio, or answer a Comprehension Check question.',
      heat: 'Last 12 weeks', less: 'Less', more: 'More', none: 'no study yet', tapHint: 'Tap or hover a day to see what you studied.',
      pB: function (n) { return n + ' reading block' + (n === 1 ? '' : 's') + ' done'; },
      pC: function (n) { return n + ' chapter' + (n === 1 ? '' : 's') + ' checked'; },
      pA: function (n) { return n + ' min of audio'; },
      pQ: function (n) { return n + ' quiz answer' + (n === 1 ? '' : 's'); },
      badges: 'Badges', gJourney: 'Journey', gHabits: 'Habits', gTools: 'Study Tools', locked: 'Locked',
      wsProg: function (w, e) { return w + '/10 words · ' + e + '/3 eras'; },
      unlockedOn: function (d) { return 'Unlocked ' + d; }, badgeHint: 'Tap an unlocked badge to make a share card.',
      toast: function (n) { return '🏅 Badge unlocked: ' + n; }, toastView: 'View',
      shareT: 'Share your milestone', fmtL: 'Landscape 1200x630 (X, Facebook)', fmtS: 'Square 1080x1080', dl: 'Download PNG', close: 'Close', openImg: 'Open image',
      shareNote: 'The card is made right in your browser. If the download does not start, choose Open image, then save it from there (on a phone, press and hold the image).',
      cardKick: 'MILESTONE UNLOCKED', cardSub: 'Studying the Bible in chronological order', cardDate: function (d) { return 'Unlocked ' + d; },
      cT: 'Community celebrations',
      cD: 'Share your milestones in the celebration strip on 1. Timeline & Reading Plan to encourage others and help show the growth of spreading the Word. It stays off unless you turn it on.',
      cOpt: 'Share my milestones with the community', cName: 'Display name (2 to 24 letters, numbers, spaces, _ . -)', cPrev: 'Preview', cSave: 'Save',
      cSaved: 'Saved.', cOff: 'Community sharing is off.', cRemoved: ' Milestones you shared were removed.',
      eLen: 'Please choose a display name of 2 to 24 characters.', eChars: 'Use only letters, numbers, spaces, and _ . - in your display name.', eBad: 'Please choose a different display name.',
      cPriv: 'Only your display name and the milestone are shown. Your email is never shared, and this setting is separate from email updates. Turn it off anytime.',
      cNeed: 'Sharing needs Sync progress, so each milestone is tied to your account. Your choice is saved here, and milestones start sharing once you sign in.',
      cSync: 'Sync progress', cSigned: function (n) { return 'Signed in: new milestones will be shared as ' + n + '.'; },
      syncLink: 'Community sharing: celebrate your milestones on the Timeline →',
      back: 'Back to 1. Timeline & Reading Plan →',
      // resume bar
      rRegion: 'Resume and highlights',
      rActive: function (n, c, era) { return (n > 0 ? 'Day ' + n + ' · ' : '') + c + ' chapter' + (c === 1 ? '' : 's') + ' left to finish ' + era; },
      rCont: function (era) { return 'Continue ' + era; },
      rBackPick: 'Welcome back! Pick up right where you left off', rBackFresh: 'Welcome back! Fresh streak started today',
      rPick: function (ref) { return 'Pick up at ' + ref; },
      rNew: 'Start your chronological journey at Era 1', rStart: function (ref) { return 'Start ' + ref; },
      rDone: 'You finished every tracked reading 🎉', rRevisit: 'Revisit the Timeline',
      pillStreak: function (n) { return '🔥 ' + n + '-day streak'; }, pillStart: '🔥 Start a streak', viewAll: 'View all progress →',
      eraName: function (era) { return era.isBridge ? 'the ' + era.badge : era.badge; },
      eraFull: function (era) { return (era.isBridge ? 'the ' : '') + era.badge + ': ' + era.shortTitle; },
      // nudges
      nNew: 'Welcome! Mark your first chapter or reading block done to start your streak.',
      nToday: function (n) { return '🔥 Day ' + n + '. You studied today. Come back tomorrow to keep your streak going.'; },
      nYest: function (n) { return 'Keep it going: study today to make it ' + (n + 1) + ' days.'; },
      nGrace: function (n) { return 'Your 1-day rest buffer covered yesterday. Study today to keep your ' + n + '-day streak.'; },
      nGap: 'Welcome back! Every return is a fresh start. Pick up right where you left off.',
      nFresh: 'Welcome back! A fresh streak started today. Keep it going tomorrow.',
      // strip
      stripLabel: 'Community celebrations', pause: 'Pause', play: 'Play', next: 'Next', hide: 'Hide',
      mStreak: function (n, v) { return '👏 ' + n + ' reached a ' + v + '-day streak 🙏🥳'; },
      mBlock: function (n, ref) { return 'Congratulations 🥳 ' + n + ' for completing ' + ref; },
      mEra: function (n, era) { return '🎉 ' + n + ' completed ' + era + ' 🙏'; },
      mBadge: function (n, b) { return '🏅 ' + n + ' earned the ' + b + ' badge 🥳'; },
      mAudio: function (n, bk) { return '🎧 ' + n + ' listened through ' + bk + ' 🙏'; },
      pulse: function (m, r) {
        if (m > 0 && r > 0) return '🙏 This week: ' + m + ' milestone' + (m === 1 ? '' : 's') + ' celebrated and ' + r + ' reader' + (r === 1 ? '' : 's') + ' studying with Theology Timeline Studio';
        if (r > 0) return '🙏 ' + r + ' reader' + (r === 1 ? '' : 's') + ' studied with Theology Timeline Studio this week. Every chapter counts.';
        if (m > 0) return '🙏 ' + m + ' milestone' + (m === 1 ? '' : 's') + ' celebrated by the community this week';
        return '';
      },
      encourage: '🙏 Every chapter counts. Read at your own pace and celebrate each step through Scripture.',
      invite: '🥳 Share your progress to help show our community growing in the Word.', inviteBtn: 'Turn on sharing',
      badgeNames: {
        'first-chapter': ['First Chapter', 'Marked your first chapter or reading block done.'],
        'book-complete': ['Book Complete', 'Finished every reading block of a book.'],
        'first-era': ['First Era Complete', 'Finished every tracked reading in an era.'],
        'halfway': ['Halfway Through History', 'Finished Era 5, the return from exile.'],
        'creation-revelation': ['Creation to Revelation', 'Finished all eight eras and the 400-Year Bridge.'],
        'streak-3': ['3-Day Rhythm', 'Studied 3 days in a row.'],
        'streak-7': ['7-Day Steady', 'Kept a 7-day streak.'],
        'streak-30': ['30-Day Faithful', 'Kept a 30-day streak.'],
        'chapters-100': ['100 Chapters', 'Finished 100 chapters of Scripture.'],
        'early-bird': ['Early Bird', 'Studied before 8:00 AM.'],
        'audio-listener': ['Audio Listener', 'Listened through a full audio track or 10 minutes of audio.'],
        'quiz-scholar': ['Quiz Scholar', 'Answered 10 Comprehension Check questions.'],
        'word-seeker': ['Word Seeker', 'Explored 10 Key Word Studies across 3 or more eras.'],
        'bilingual': ['Bilingual Explorer', 'Studied on both the English and Spanish sites.']
      }
    },
    es: {
      tab: '4. Progreso y logros', kicker: 'Tu ritmo de estudio · Rachas e insignias', h2: 'Progreso y logros',
      intro: 'Tu racha, tus días de estudio y tus insignias se guardan en este navegador y se sincronizan entre tus dispositivos cuando usas Sincronizar progreso. No hay presión ni competencia: cada capítulo cuenta.',
      sCur: 'Racha actual', sLong: 'Racha más larga', sTotal: 'Días de estudio en total', sBuf: 'Día de descanso',
      sCurSub: 'Días de estudio seguidos. Puedes tomar un día de descanso cada 7 días sin perder tu racha.', sLongSub: 'Tu mejor racha hasta ahora', sTotalSub: 'Días con algo de estudio', sBufVal: '1 día',
      sBufSub: 'Un día de descanso cada 7 días: si faltas un día, tu racha no se rompe si no has usado un día de descanso en los 7 días anteriores. Si faltas otro día dentro de esos 7 días, o faltas 2 días seguidos, empieza una nueva.', restNow: 'Disponible ahora', restNext: function (d) { return 'Próximo: ' + d; },
      day: 'día', days: 'días',
      def: 'Un día cuenta como día de estudio cuando marcas como leído un capítulo o un bloque de lectura, escuchas 2 minutos o más del audio de un capítulo, o respondes una pregunta de la Prueba de comprensión.',
      heat: 'Últimas 12 semanas', less: 'Menos', more: 'Más', none: 'sin estudio todavía', tapHint: 'Toca o pasa el cursor sobre un día para ver lo que estudiaste.',
      pB: function (n) { return n === 1 ? '1 bloque de lectura terminado' : n + ' bloques de lectura terminados'; },
      pC: function (n) { return n === 1 ? '1 capítulo marcado' : n + ' capítulos marcados'; },
      pA: function (n) { return n + ' min de audio'; },
      pQ: function (n) { return n === 1 ? '1 respuesta de repaso' : n + ' respuestas de repaso'; },
      badges: 'Insignias', gJourney: 'Recorrido', gHabits: 'Hábitos', gTools: 'Herramientas de estudio', locked: 'Bloqueada',
      wsProg: function (w, e) { return w + '/10 palabras · ' + e + '/3 eras'; },
      unlockedOn: function (d) { return 'Desbloqueada el ' + d; }, badgeHint: 'Toca una insignia desbloqueada para crear una tarjeta para compartir.',
      toast: function (n) { return '🏅 Insignia desbloqueada: ' + n; }, toastView: 'Ver',
      shareT: 'Comparte tu logro', fmtL: 'Horizontal 1200x630 (X, Facebook)', fmtS: 'Cuadrada 1080x1080', dl: 'Descargar PNG', close: 'Cerrar', openImg: 'Abrir imagen',
      shareNote: 'La tarjeta se crea en tu navegador. Si la descarga no empieza, elige Abrir imagen y guárdala desde ahí (en el teléfono, mantén presionada la imagen).',
      cardKick: 'LOGRO DESBLOQUEADO', cardSub: 'Estudiando la Biblia en orden cronológico', cardDate: function (d) { return 'Desbloqueada el ' + d; },
      cT: 'Celebraciones de la comunidad',
      cD: 'Comparte tus logros en la franja de celebraciones de 1. Línea de tiempo y plan de lectura para animar a otros y mostrar cómo crece la difusión de la Palabra. Permanece desactivado a menos que lo actives.',
      cOpt: 'Compartir mis logros con la comunidad', cName: 'Nombre visible (de 2 a 24 letras, números, espacios, _ . -)', cPrev: 'Vista previa', cSave: 'Guardar',
      cSaved: 'Guardado.', cOff: 'Compartir con la comunidad está desactivado.', cRemoved: ' Se eliminaron los logros que compartiste.',
      eLen: 'Elige un nombre visible de 2 a 24 caracteres.', eChars: 'Usa solo letras sin acentos, números, espacios y _ . - en tu nombre visible.', eBad: 'Elige otro nombre visible, por favor.',
      cPriv: 'Solo se muestran tu nombre visible y el logro. Tu correo nunca se comparte, y esta opción es independiente de los correos con novedades. Puedes desactivarla cuando quieras.',
      cNeed: 'Para compartir necesitas Sincronizar progreso, así cada logro queda vinculado a tu cuenta. Tu elección queda guardada aquí, y los logros se empezarán a compartir cuando inicies sesión.',
      cSync: 'Sincronizar progreso', cSigned: function (n) { return 'Sesión iniciada: los nuevos logros se compartirán como ' + n + '.'; },
      syncLink: 'Celebraciones de la comunidad: comparte tus logros en la línea de tiempo →',
      back: 'Volver a 1. Línea de tiempo y plan de lectura →',
      rRegion: 'Retomar y destacados',
      rActive: function (n, c, era) { return (n > 0 ? 'Día ' + n + ' · ' : '') + (c === 1 ? 'Te falta 1 capítulo' : 'Te faltan ' + c + ' capítulos') + ' para terminar ' + era; },
      rCont: function (era) { return 'Continuar ' + era; },
      rBackPick: '¡Qué bueno verte de nuevo! Retoma donde lo dejaste', rBackFresh: '¡Qué bueno verte de nuevo! Hoy empezó una nueva racha',
      rPick: function (ref) { return 'Retomar en ' + ref; },
      rNew: 'Comienza tu recorrido cronológico en la Era 1', rStart: function (ref) { return 'Comenzar ' + ref; },
      rDone: 'Terminaste todas las lecturas 🎉', rRevisit: 'Volver a la línea de tiempo',
      pillStreak: function (n) { return '🔥 Racha de ' + n + (n === 1 ? ' día' : ' días'); }, pillStart: '🔥 Empieza una racha', viewAll: 'Ver todo tu progreso →',
      eraName: function (era) { return (era.isBridge ? 'el ' : 'la ') + era.badge; },
      eraFull: function (era) { return (era.isBridge ? 'el ' : 'la ') + era.badge + ': ' + era.shortTitle; },
      nNew: '¡Te damos la bienvenida! Marca como leído tu primer capítulo o bloque de lectura para empezar tu racha.',
      nToday: function (n) { return '🔥 Día ' + n + '. Hoy ya estudiaste. Vuelve mañana para mantener tu racha.'; },
      nYest: function (n) { return 'Sigue así: estudia hoy y llegarás a ' + (n + 1) + ' días.'; },
      nGrace: function (n) { return 'Tu día de descanso cubrió el día de ayer. Estudia hoy para mantener tu racha de ' + n + (n === 1 ? ' día.' : ' días.'); },
      nGap: '¡Qué bueno verte de nuevo! Cada regreso es un nuevo comienzo. Retoma donde lo dejaste.',
      nFresh: '¡Qué bueno verte de nuevo! Hoy empezó una nueva racha. Sigue mañana.',
      stripLabel: 'Celebraciones de la comunidad', pause: 'Pausar', play: 'Reanudar', next: 'Siguiente', hide: 'Ocultar',
      mStreak: function (n, v) { return '👏 ' + n + ' alcanzó una racha de ' + v + ' días 🙏🥳'; },
      mBlock: function (n, ref) { return '¡Felicidades 🥳 a ' + n + ' por completar ' + ref + '!'; },
      mEra: function (n, era) { return '🎉 ' + n + ' completó ' + era + ' 🙏'; },
      mBadge: function (n, b) { return '🏅 ' + n + ' obtuvo la insignia «' + b + '» 🥳'; },
      mAudio: function (n, bk) { return '🎧 ' + n + ' escuchó completo ' + bk + ' 🙏'; },
      pulse: function (m, r) {
        var ms = m === 1 ? '1 logro celebrado' : m + ' logros celebrados', rs = r === 1 ? '1 lector' : r + ' lectores';
        if (m > 0 && r > 0) return '🙏 Esta semana: ' + ms + ' y ' + rs + ' estudiando con Theology Timeline Studio';
        if (r > 0) return '🙏 ' + (r === 1 ? '1 lector estudió' : r + ' lectores estudiaron') + ' con Theology Timeline Studio esta semana. Cada capítulo cuenta.';
        if (m > 0) return '🙏 Esta semana la comunidad celebró ' + (m === 1 ? '1 logro' : m + ' logros');
        return '';
      },
      encourage: '🙏 Cada capítulo cuenta. Lee a tu ritmo y celebra cada paso por la Escritura.',
      invite: '🥳 Comparte tu progreso para mostrar cómo crece nuestra comunidad en la Palabra.', inviteBtn: 'Activar compartir',
      badgeNames: {
        'first-chapter': ['Primer capítulo', 'Marcaste como leído tu primer capítulo o bloque de lectura.'],
        'book-complete': ['Libro completo', 'Terminaste todos los bloques de lectura de un libro.'],
        'first-era': ['Primera era completa', 'Terminaste todas las lecturas de una era.'],
        'halfway': ['A mitad de la historia', 'Terminaste la Era 5, el regreso del exilio.'],
        'creation-revelation': ['De la Creación al Apocalipsis', 'Terminaste las ocho eras y el Puente de 400 años.'],
        'streak-3': ['Ritmo de 3 días', 'Estudiaste 3 días seguidos.'],
        'streak-7': ['Constancia de 7 días', 'Mantuviste una racha de 7 días.'],
        'streak-30': ['Fidelidad de 30 días', 'Mantuviste una racha de 30 días.'],
        'chapters-100': ['100 capítulos', 'Terminaste 100 capítulos de la Escritura.'],
        'early-bird': ['Madrugador', 'Estudiaste antes de las 8:00 a. m.'],
        'audio-listener': ['Oyente', 'Escuchaste una pista de audio completa o 10 minutos de audio.'],
        'quiz-scholar': ['Repaso a fondo', 'Respondiste 10 preguntas de la Prueba de comprensión.'],
        'word-seeker': ['Buscador de palabras', 'Exploraste 10 Estudios de palabras clave en 3 o más eras.'],
        'bilingual': ['Explorador bilingüe', 'Estudiaste en el sitio en inglés y en el sitio en español.']
      }
    }
  }[LANG];

  // ---------------------------------------------------------------- badges (icons: 24x24 stroke paths)
  var IC = {
    book: 'M12 6.042A8.967 8.967 0 006 3.75c-1.052 0-2.062.18-3 .512v14.25A8.987 8.987 0 016 18c2.305 0 4.408.867 6 2.292m0-14.25a8.966 8.966 0 016-2.292c1.052 0 2.062.18 3 .512v14.25A8.987 8.987 0 0018 18a8.967 8.967 0 00-6 2.292m0-14.25v14.25',
    check: 'M9 12.75L11.25 15 15 9.75M21 12a9 9 0 11-18 0 9 9 0 0118 0z',
    flag: 'M3 3v1.5M3 21v-6m0 0l2.77-.693a9 9 0 016.208.682l.108.054a9 9 0 006.086.71l3.114-.732a48.524 48.524 0 01-.005-10.499l-3.11.732a9 9 0 01-6.085-.711l-.108-.054a9 9 0 00-6.208-.682L3 4.5M3 15V4.5',
    map: 'M9 6.75V15m6-6v8.25m.503 3.498l4.875-2.437c.381-.19.622-.58.622-1.006V4.82c0-.836-.88-1.38-1.628-1.006l-3.869 1.934c-.317.159-.69.159-1.006 0L9.503 3.252a1.125 1.125 0 00-1.006 0L3.622 5.689C3.24 5.88 3 6.27 3 6.695V19.18c0 .836.88 1.38 1.628 1.006l3.869-1.934c.317-.159.69-.159 1.006 0l4.994 2.497c.317.158.69.158 1.006 0z',
    star: 'M11.48 3.499a.562.562 0 011.04 0l2.125 5.111a.563.563 0 00.475.345l5.518.442c.499.04.701.663.321.988l-4.204 3.602a.563.563 0 00-.182.557l1.285 5.385a.562.562 0 01-.84.61l-4.725-2.885a.563.563 0 00-.586 0L6.982 20.54a.562.562 0 01-.84-.61l1.285-5.386a.562.562 0 00-.182-.557l-4.204-3.602a.563.563 0 01.321-.988l5.518-.442a.563.563 0 00.475-.345L11.48 3.5z',
    flame: 'M12 21a6 6 0 006-6c0-3.5-2.5-5.5-3.5-8.5-1.2 1.6-1.8 3-1.8 4.6C11.4 9.6 10.4 8.2 10.6 5 7.9 7.2 6 10.6 6 15a6 6 0 006 6z',
    stack: 'M6.429 9.75L2.25 12l4.179 2.25m0-4.5l5.571 3 5.571-3m-11.142 0L2.25 7.5 12 2.25l9.75 5.25-4.179 2.25m0 0L21.75 12l-4.179 2.25m0 0l4.179 2.25L12 21.75 2.25 16.5l4.179-2.25m11.142 0l-5.571 3-5.571-3',
    sun: 'M12 3v2.25m6.364.386l-1.591 1.591M21 12h-2.25m-.386 6.364l-1.591-1.591M12 18.75V21m-4.773-4.227l-1.591 1.591M5.25 12H3m4.227-4.773L5.636 5.636M15.75 12a3.75 3.75 0 11-7.5 0 3.75 3.75 0 017.5 0z',
    phones: 'M3 14v-2a9 9 0 0118 0v2M21 14v4a2 2 0 01-2 2h-1v-6h3zM3 14v4a2 2 0 002 2h1v-6H3z',
    cap: 'M4.26 10.147a60.436 60.436 0 00-.491 6.347A48.627 48.627 0 0112 20.904a48.627 48.627 0 018.232-4.41 60.46 60.46 0 00-.491-6.347m-15.482 0a50.57 50.57 0 00-2.658-.813A59.905 59.905 0 0112 3.493a59.902 59.902 0 0110.399 5.84c-.896.248-1.783.52-2.658.814m-15.482 0A50.697 50.697 0 0112 13.489a50.702 50.702 0 017.74-3.342',
    search: 'M21 21l-5.197-5.197m0 0A7.5 7.5 0 105.196 5.196a7.5 7.5 0 0010.607 10.607z',
    globe: 'M12 21a9 9 0 100-18 9 9 0 000 18zM3.6 9h16.8M3.6 15h16.8M12 3a15 15 0 010 18M12 3a15 15 0 000 18'
  };
  var BADGES = [
    { id: 'first-chapter', g: 'j', ic: 'check' }, { id: 'book-complete', g: 'j', ic: 'book' }, { id: 'first-era', g: 'j', ic: 'flag' },
    { id: 'halfway', g: 'j', ic: 'map' }, { id: 'creation-revelation', g: 'j', ic: 'star' },
    { id: 'streak-3', g: 'h', ic: 'flame', num: '3' }, { id: 'streak-7', g: 'h', ic: 'flame', num: '7' }, { id: 'streak-30', g: 'h', ic: 'flame', num: '30' },
    { id: 'chapters-100', g: 'h', ic: 'stack', num: '100' }, { id: 'early-bird', g: 'h', ic: 'sun' },
    { id: 'audio-listener', g: 't', ic: 'phones' }, { id: 'quiz-scholar', g: 't', ic: 'cap' }, { id: 'word-seeker', g: 't', ic: 'search' }, { id: 'bilingual', g: 't', ic: 'globe' }
  ];
  var GC = { j: ['#B45309', '#fef3c7'], h: ['#b91c1c', '#fee2e2'], t: ['#0369a1', '#e0f2fe'] };
  function bName(id) { return (T.badgeNames[id] || [id])[0]; }
  function bDesc(id) { return (T.badgeNames[id] || ['', ''])[1]; }

  // ---------------------------------------------------------------- helpers
  function esc(t) { return String(t == null ? '' : t).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); }
  function pad(n) { return (n < 10 ? '0' : '') + n; }
  function dstr(d) { return d.getFullYear() + '-' + pad(d.getMonth() + 1) + '-' + pad(d.getDate()); }
  function today() { return dstr(new Date()); }
  function dnum(s) { var p = String(s).split('-'); return Math.round(Date.UTC(+p[0], +p[1] - 1, +p[2]) / 864e5); }
  function fromNum(n) { var d = new Date(n * 864e5); return d.getUTCFullYear() + '-' + pad(d.getUTCMonth() + 1) + '-' + pad(d.getUTCDate()); }
  // Badge unlock values are either a legacy local date (YYYY-MM-DD) or, since 2026-12-21, an exact ISO timestamp (UTC, ending in Z).
  function badgeTimed(v) { return /^\d{4}-\d{2}-\d{2}T/.test(String(v || '')) && !isNaN(new Date(v).getTime()); }
  function badgeDay(v) { return badgeTimed(v) ? dstr(new Date(v)) : String(v || '').slice(0, 10); }  // local calendar day of the unlock
  // newest first: later local day wins; on the same day a timestamp beats a legacy date-only value; two timestamps compare by time; 0 = tie
  function badgeCmp(a, b) {
    var da = badgeDay(a), db = badgeDay(b);
    if (da !== db) return da > db ? 1 : -1;
    var ta = badgeTimed(a), tb = badgeTimed(b);
    if (ta && tb) { var xa = new Date(a).getTime(), xb = new Date(b).getTime(); return xa === xb ? 0 : (xa > xb ? 1 : -1); }
    if (ta !== tb) return ta ? 1 : -1;
    return 0;
  }
  // sync merge: earliest unlock wins; on the same local day keep the timestamp (more precise) over a legacy date-only value
  function badgeEarlier(x, y) {
    if (!x) return y; if (!y) return x;
    var c = badgeCmp(x, y);
    if (badgeDay(x) !== badgeDay(y)) return c < 0 ? x : y;
    if (badgeTimed(x) !== badgeTimed(y)) return badgeTimed(x) ? x : y;
    return c < 0 ? x : y;
  }
  function fmtDate(s, opts) { try { var d; if (badgeTimed(s)) d = new Date(s); else { var p = String(s).split('-'); d = new Date(+p[0], +p[1] - 1, +p[2]); } return d.toLocaleDateString(LANG === 'es' ? 'es' : 'en-US', opts || { month: 'short', day: 'numeric', year: 'numeric' }); } catch (e) { return s; } }
  function noDash(t) { return String(t || '').replace(/\s*[\u2013\u2014]\s*/g, '-'); }
  function readJSON(k) { try { var r = localStorage.getItem(k); return r ? JSON.parse(r) : null; } catch (e) { return null; } }
  function sortKeys(o) { if (!o || typeof o !== 'object' || Array.isArray(o)) return o; var out = {}; Object.keys(o).sort().forEach(function (k) { out[k] = sortKeys(o[k]); }); return out; }
  var G = {
    state: function () { try { return state; } catch (e) { return null; } },
    eras: function () { try { return ERAS; } catch (e) { return []; } },
    canonHas: function (b) { try { return canonHas(CANON_BLOCK_BOOK[b.id]); } catch (e) { return true; } }
  };

  // ---------------------------------------------------------------- data
  var isNew = false;
  var WS_KEY_RE = /^era-[a-z0-9]{1,12}::[a-z0-9]{1,20}$/;
  function blank() { return { v: 1, studyDays: {}, longestStreak: 0, badges: {}, langs: {}, early: null, audioSec: 0, audioDone: 0, word: null, wordStudies: {}, community_opt_in: false, community_display_name: '', community_t: 0, posted: {} }; }
  function clean(o) {
    var b = blank(); if (!o || typeof o !== 'object') return b;
    var sd = o.studyDays && typeof o.studyDays === 'object' ? o.studyDays : {};
    Object.keys(sd).forEach(function (k) {
      if (!/^\d{4}-\d{2}-\d{2}$/.test(k) || !sd[k] || typeof sd[k] !== 'object') return;
      var r = {}; ['b', 'c', 'a', 'q'].forEach(function (f) { var v = Math.max(0, Math.floor(+sd[k][f] || 0)); if (v) r[f] = Math.min(v, 100000); });
      b.studyDays[k] = r;
    });
    b.longestStreak = Math.max(0, Math.floor(+o.longestStreak || 0));
    if (o.badges && typeof o.badges === 'object') Object.keys(o.badges).forEach(function (k) { if (T.badgeNames[k] && typeof o.badges[k] === 'string') b.badges[k] = o.badges[k].slice(0, 30); });
    if (o.langs && typeof o.langs === 'object') ['en', 'es'].forEach(function (l) { if (typeof o.langs[l] === 'string') b.langs[l] = o.langs[l].slice(0, 10); });
    b.early = typeof o.early === 'string' ? o.early.slice(0, 10) : null;
    b.audioSec = Math.max(0, Math.floor(+o.audioSec || 0)); b.audioDone = Math.max(0, Math.floor(+o.audioDone || 0));
    b.word = typeof o.word === 'string' ? o.word.slice(0, 10) : null;
    // Word Seeker: explored Key Word Studies, keys "<eraId>::<wordId>"
    var ws = o.wordStudies && typeof o.wordStudies === 'object' ? o.wordStudies : {}, wn = 0;
    (Array.isArray(ws) ? ws : Object.keys(ws)).forEach(function (k) { if (typeof k === 'string' && WS_KEY_RE.test(k) && wn < 400) { if (!b.wordStudies[k]) wn++; b.wordStudies[k] = 1; } });
    b.community_opt_in = o.community_opt_in === true;
    b.community_display_name = typeof o.community_display_name === 'string' ? o.community_display_name.slice(0, 24) : '';
    b.community_t = Math.max(0, +o.community_t || 0);
    if (o.posted && typeof o.posted === 'object') Object.keys(o.posted).forEach(function (k) { if (typeof o.posted[k] === 'string' && k.length < 80) b.posted[k] = o.posted[k].slice(0, 10); });
    return b;
  }
  function load() { var r = readJSON(KEY); if (!r) isNew = true; return clean(r); }
  var E = load();
  var lastSaved = JSON.stringify(sortKeys(E));
  function storedRaw() { try { return localStorage.getItem(KEY); } catch (e) { return null; } }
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
  function save() {
    reconcileTabs();
    var j = JSON.stringify(sortKeys(E));
    if (j === lastSaved) return;
    lastSaved = j;
    try { localStorage.setItem(KEY, j); lastSeenRaw = j; } catch (e) { /* storage blocked: this visit only */ }
  }
  // cross-device merge (called by the Sync code): union study days, max longest streak, earliest badge dates, newest community choice
  function merge(a, b) {
    if (!a && !b) return null;
    a = clean(a); b = clean(b);
    var o = blank();
    Object.keys(Object.assign({}, a.studyDays, b.studyDays)).forEach(function (k) {
      var x = a.studyDays[k] || {}, y = b.studyDays[k] || {}, r = {};
      ['b', 'c', 'a', 'q'].forEach(function (f) { var v = Math.max(+x[f] || 0, +y[f] || 0); if (v) r[f] = v; });
      o.studyDays[k] = r;
    });
    o.longestStreak = Math.max(a.longestStreak, b.longestStreak);
    Object.keys(Object.assign({}, a.badges, b.badges)).forEach(function (k) { var x = a.badges[k], y = b.badges[k]; o.badges[k] = x && y ? badgeEarlier(x, y) : (x || y); });
    ['en', 'es'].forEach(function (l) { var x = a.langs[l], y = b.langs[l]; if (x || y) o.langs[l] = x && y ? (x > y ? x : y) : (x || y); });
    o.early = a.early && b.early ? (a.early > b.early ? a.early : b.early) : (a.early || b.early);
    o.word = a.word && b.word ? (a.word < b.word ? a.word : b.word) : (a.word || b.word);
    o.wordStudies = Object.assign({}, a.wordStudies, b.wordStudies);
    o.audioSec = Math.max(a.audioSec, b.audioSec); o.audioDone = Math.max(a.audioDone, b.audioDone);
    var c = b.community_t > a.community_t ? b : a;
    o.community_opt_in = c.community_opt_in; o.community_display_name = c.community_display_name || a.community_display_name || b.community_display_name; o.community_t = c.community_t;
    o.posted = Object.assign({}, a.posted, b.posted);
    return sortKeys(o);
  }
  window.ttsEngMerge = merge;
  window.ttsEngRefresh = function () { E = load(); lastSaved = JSON.stringify(sortKeys(E)); lastSeenRaw = storedRaw(); refresh(true); rebuildStrip(); };

  // ---------------------------------------------------------------- streaks
  function isActive(r) { return !!r && ((r.b || 0) > 0 || (r.c || 0) > 0 || (r.q || 0) > 0 || (r.a || 0) >= 120); }
  function activeNums() { return Object.keys(E.studyDays).filter(function (k) { return isActive(E.studyDays[k]); }).map(dnum).sort(function (x, y) { return x - y; }); }
  function streakInfo() {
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
  }

  // ---------------------------------------------------------------- progress facts (computed from the real reading state, so badges never drift)
  function trackedEras() {
    return G.eras().map(function (era) {
      var bl = (era.blocks || []).filter(function (b) { return !b.optional && G.canonHas(b); });
      return { era: era, blocks: bl };
    }).filter(function (x) { return x.blocks.length; });
  }
  function bookOf(b) { var q = String(b.q || b.ref || '').split(/[;,]/)[0].trim(); return q.replace(/\s+\d[\d:\-\u2013 ]*$/, '').trim(); }
  function facts() {
    var st = G.state() || {}, bs = st.blockStatuses || {}, eras = trackedEras(), done = function (b) { return bs[b.id] === 'completed'; };
    var rp = readJSON(READER_KEY) || {}, chapters = 0, anyCh = false;
    var eraDone = {}, books = {};
    eras.forEach(function (x) {
      eraDone[x.era.id] = x.blocks.every(done);
      x.blocks.forEach(function (b) {
        var bk = bookOf(b); books[bk] = books[bk] || { all: 0, done: 0 }; books[bk].all++;
        if (done(b)) { books[bk].done++; chapters += (+b.ch || 0); anyCh = true; }
        else { var cd = rp[b.id] && rp[b.id].chDone; if (cd && typeof cd === 'object') Object.keys(cd).forEach(function (k) { if (Array.isArray(cd[k])) { chapters += cd[k].length; if (cd[k].length) anyCh = true; } }); }
      });
    });
    var quiz = Object.keys(st.quizAnswers || {}).length;
    return {
      anyDone: anyCh, chapters: chapters, quiz: quiz, eraDone: eraDone,
      anyEra: Object.keys(eraDone).some(function (k) { return eraDone[k]; }),
      allEras: eras.length > 0 && Object.keys(eraDone).every(function (k) { return eraDone[k]; }),
      era5: !!eraDone['era-5'],
      anyBook: Object.keys(books).some(function (k) { return books[k].all > 0 && books[k].done === books[k].all; })
    };
  }
  function earned(f, s) {
    return {
      'first-chapter': f.anyDone, 'book-complete': f.anyBook, 'first-era': f.anyEra, 'halfway': f.era5, 'creation-revelation': f.allEras,
      'streak-3': s.longest >= 3, 'streak-7': s.longest >= 7, 'streak-30': s.longest >= 30, 'chapters-100': f.chapters >= 100,
      'early-bird': !!E.early, 'audio-listener': E.audioDone > 0 || E.audioSec >= 600, 'quiz-scholar': f.quiz >= 10,
      'word-seeker': wsCounts().words >= 10 && wsCounts().eras >= 3, 'bilingual': !!(E.langs.en && E.langs.es)
    };
  }

  // ---------------------------------------------------------------- activity
  function record(field, n, day) {
    reconcileTabs();
    var d = day || today(), r = E.studyDays[d] || {};
    var was = isActive(r);
    r[field] = (r[field] || 0) + n; E.studyDays[d] = r;
    if (isActive(r)) {
      E.langs[LANG] = d;
      if (!was && new Date().getHours() < 8) E.early = d;
    }
    refresh(false);
  }
  // blocks: wrap setBlockStatus (status buttons, reader "Mark done"); bulk check-alls never flood the community strip
  var recentDone = [], bulkUntil = 0;
  try {
    var prevSet = setBlockStatus;
    setBlockStatus = function (id, next) {
      var st = G.state(), before = st && st.blockStatuses ? st.blockStatuses[id] : null;
      var r = prevSet.apply(this, arguments);
      try {
        var after = st && st.blockStatuses ? G.state().blockStatuses[id] : null;
        if (after === 'completed' && before !== 'completed') {
          var now = Date.now(); recentDone = recentDone.filter(function (t) { return now - t < 60000; }); recentDone.push(now);
          if (recentDone.length >= 3) bulkUntil = now + 10 * 60000;
          pendingBlock = id;
          record('b', 1);
        }
      } catch (e) { /* engagement is optional */ }
      return r;
    };
  } catch (e) { /* no reading plan on this page */ }
  var pendingBlock = null;
  // chapters in the reader and Comprehension Check answers: watch the two saved keys
  try {
    var origSet = Storage.prototype.setItem;
    Storage.prototype.setItem = function (k, v) {
      var watch = this === window.localStorage && (k === READER_KEY || k === STATE_KEY), prev = null;
      if (watch) { try { prev = this.getItem(k); } catch (e) { prev = null; } }
      var r = origSet.apply(this, arguments);
      if (watch && prev !== String(v) && !window.ttsSyncApplying) { try { onStore(k, prev, String(v)); } catch (e) { /* optional */ } }
      return r;
    };
  } catch (e) { /* very old browser */ }
  function chCount(o) { var n = 0; if (o && typeof o === 'object') Object.keys(o).forEach(function (id) { var cd = o[id] && o[id].chDone; if (cd && typeof cd === 'object') Object.keys(cd).forEach(function (k) { if (Array.isArray(cd[k])) n += cd[k].length; }); }); return n; }
  function onStore(k, prev, next) {
    var a = null, b = null; try { a = JSON.parse(prev || 'null'); b = JSON.parse(next); } catch (e) { return; }
    if (k === READER_KEY) { var d = chCount(b) - chCount(a); if (d > 0 && d <= 3) record('c', d); return; }
    var qa = a && a.quizAnswers ? Object.keys(a.quizAnswers).length : 0, qb = b && b.quizAnswers ? Object.keys(b.quizAnswers).length : 0;
    if (qb > qa && qb - qa <= 2) record('q', qb - qa);
  }
  // chapter audio: 2+ minutes of listening in a day counts; a finished track (1 min or longer) unlocks Audio Listener
  var auLast = new WeakMap(), auDays = {}, auTimer = 0;
  document.addEventListener('timeupdate', function (e) {
    var el = e.target; if (!el || !('currentTime' in el)) return;
    var ct = el.currentTime, l = auLast.get(el); auLast.set(el, ct);
    if (l === undefined || el.paused) return;
    var dt = ct - l; if (dt > 0 && dt <= 1.6) { var ad = today(); auDays[ad] = (auDays[ad] || 0) + dt / (el.playbackRate || 1); if (!auTimer) auTimer = setTimeout(auFlush, 10000); }
  }, true);
  document.addEventListener('seeking', function (e) { if (e.target && 'currentTime' in e.target) auLast.set(e.target, e.target.currentTime); }, true);
  document.addEventListener('pause', function () { auFlush(); }, true);
  document.addEventListener('ended', function (e) { var el = e.target; auFlush(); reconcileTabs(); if (el && el.duration >= 60) { E.audioDone++; refresh(false); } }, true);
  function auFlush() {
    clearTimeout(auTimer); auTimer = 0;
    Object.keys(auDays).forEach(function (day) {
      var s = Math.round(auDays[day]); if (s < 1) return;
      auDays[day] -= s; if (Math.abs(auDays[day]) < 0.000001) delete auDays[day];
      reconcileTabs(); E.audioSec += s; record('a', s, day);
    });
  }
  // Word Seeker: 10 distinct Key Word Studies across 3 or more eras (each era and the Bridge count as their own era).
  // A word counts when the reader explores its card: expands "The text says" or "Translation notes", presses its Listen button,
  // taps it on a Key Word Study card, or opens it from 5. References & Tools > Word Studies or site-wide search.
  // Simply opening the Glossary or Word Studies list no longer counts. Keys are "<eraId>::<wordId>", so the same word counts once.
  function wsCounts() {
    var ks = Object.keys(E.wordStudies || {}), eras = {};
    ks.forEach(function (k) { eras[k.split('::')[0]] = 1; });
    return { words: ks.length, eras: Object.keys(eras).length };
  }
  function wsValid(eid, wid) {
    try { var pool = typeof WORDS_BY_ERA !== 'undefined' ? WORDS_BY_ERA[eid] : null; return !!pool && pool.some(function (w) { return w.id === wid; }); } catch (e) { return false; }
  }
  function wsRecord(eid, wid) {
    if (!eid || !wid) return;
    var k = eid + '::' + wid;
    if (!WS_KEY_RE.test(k) || !wsValid(eid, wid)) return;
    if (!E.wordStudies) E.wordStudies = {};
    if (E.wordStudies[k]) return;
    E.wordStudies[k] = 1;
    refresh(false);
  }
  function wsCardKey(card) {
    if (!card) return null;
    var g = card.querySelector('[data-ws-group]');
    var m = g && /^ws-g-(era-[a-z0-9]+)-([a-z0-9]+)-\d+$/.exec(g.getAttribute('data-ws-group') || '');
    if (m) return [m[1], m[2]];
    var t = card.querySelector('.ws-title'), eid = null;
    try { eid = typeof wsEra === 'function' ? wsEra() : state.selectedSeminarId; } catch (e) { eid = null; }
    return t && eid ? [eid, String(t.id).replace(/^ws-t-/, '')] : null;
  }
  document.addEventListener('click', function (e) {
    try {
      var t = e.target && e.target.closest ? e.target : null; if (!t) return;
      var card = t.closest('.ws-card'); if (!card) return;
      if (t.closest('a')) return;  // scripture, compare and report links leave the card
      var k = wsCardKey(card); if (k) wsRecord(k[0], k[1]);
    } catch (err) { /* engagement is optional */ }
  }, true);
  document.addEventListener('play', function (e) {
    try {
      if (typeof AU !== 'undefined' && AU.mode === 'sec' && AU.eraKey === 'words' && typeof AU.blockId === 'string') { var p = AU.blockId.split('/'); wsRecord(p[0], p[1]); }
    } catch (err) { /* optional */ }
  }, true);
  (function () {  // jumps to a word study card: Tab 5 Word Studies index and site-wide search
    var ss = window.ttsSiteSearch;
    if (!ss || typeof ss.goWord !== 'function') return;
    var orig = ss.goWord;
    ss.goWord = function (eid, wid) { try { wsRecord(eid, wid); } catch (e) { /* optional */ } return orig.apply(this, arguments); };
  })();

  // ---------------------------------------------------------------- badges, toasts, community posts
  var silent = true;
  function updateBadges() {
    var f = facts(), s = streakInfo(), e = earned(f, s), fresh = [];
    if (s.longest > E.longestStreak) E.longestStreak = s.longest;
    BADGES.forEach(function (b) { if (e[b.id] && !E.badges[b.id]) { E.badges[b.id] = new Date(Date.now() + fresh.length).toISOString(); fresh.push(b.id); } });
    if (!silent) {
      fresh.forEach(function (id, i) { setTimeout(function () { toast(id); }, i * 2600); });
      communityEvents(fresh, f, s);
    }
    return { f: f, s: s };
  }
  var lastEraDone = null;
  function communityEvents(fresh, f, s) {
    var now = Date.now();
    var q = [];
    var user = !!pendingBlock;
    if (pendingBlock && now > bulkUntil) q.push(['block', pendingBlock, null]);
    pendingBlock = null;
    if (user && lastEraDone) Object.keys(f.eraDone).forEach(function (k) { if (f.eraDone[k] && !lastEraDone[k] && now > bulkUntil) q.push(['era', k, null]); });
    if (s.todayOn && STREAK_MARKS.indexOf(s.cur) >= 0) q.push(['streak', 'streak', s.cur]);
    else if (fresh.some(function (id) { return /^streak-/.test(id); })) {
      var crossed = STREAK_MARKS.filter(function (m) { return m <= s.cur; }).pop();
      if (crossed) q.push(['streak', 'streak', crossed]);
    }
    fresh.forEach(function (id) { if (!/^streak-|^first-chapter$|^first-era$/.test(id)) q.push(['badge', id, null]); });
    lastEraDone = f.eraDone;
    q.forEach(function (m) { post(m[0], m[1], m[2]); });
  }
  var postsThisVisit = 0;
  function post(type, key, value) {
    reconcileTabs();
    if (!E.community_opt_in || !validName(E.community_display_name).ok) return;
    var pk = type + ':' + key + (value ? ':' + value : '');
    if (E.posted[pk] && (type !== 'streak' || dnum(today()) - dnum(E.posted[pk]) < 60)) return;
    var d = today(), todayCount = Object.keys(E.posted).filter(function (k) { return E.posted[k] === d; }).length;
    if (todayCount >= 5 || postsThisVisit >= 5) return;
    var ctx = window.ttsSyncCtx; if (!ctx || !ctx.sb || !ctx.user) return;
    postsThisVisit++;
    E.posted[pk] = d; save();
    ctx.sb.from('community_milestones').insert({ user_id: ctx.user.id, display_name: E.community_display_name.trim(), milestone_type: type, milestone_key: key, milestone_value: value })
      .then(function (r) { if (!r || !r.error) { try { sessionStorage.removeItem(CACHE_KEY); } catch (e) { /* ignore */ } } })
      .catch(function () { /* offline: skipped */ });
  }
  var toastEl = null, toastTimer = 0;
  function toast(id) {
    if (!toastEl) {
      toastEl = document.createElement('div'); toastEl.className = 'eng-toast'; toastEl.setAttribute('role', 'status'); toastEl.setAttribute('aria-live', 'polite');
      document.body.appendChild(toastEl);
      toastEl.addEventListener('click', function (e) { if (e.target.closest('.eng-toast-view')) { hideToast(); go4(); } });
    }
    toastEl.innerHTML = '<span class="eng-toast-ic">' + badgeSvg(id, true, 28) + '</span><span class="eng-toast-t">' + esc(T.toast(bName(id))) + '</span><button type="button" class="eng-toast-view">' + esc(T.toastView) + '</button>';
    toastEl.classList.add('on'); clearTimeout(toastTimer); toastTimer = setTimeout(hideToast, 4200);
  }
  function hideToast() { if (toastEl) toastEl.classList.remove('on'); }

  // ---------------------------------------------------------------- rendering
  function badgeSvg(id, on, size) {
    var b = BADGES.filter(function (x) { return x.id === id; })[0]; if (!b) return '';
    var c = on ? GC[b.g] : ['#a8a29e', '#f5f5f4'];
    return '<svg class="eng-bsvg" width="' + size + '" height="' + size + '" viewBox="0 0 48 48" aria-hidden="true" focusable="false">' +
      '<circle cx="24" cy="24" r="22" fill="' + c[1] + '" stroke="' + c[0] + '" stroke-width="2.5"/>' +
      '<circle cx="24" cy="24" r="17.5" fill="none" stroke="' + c[0] + '" stroke-width="1" stroke-dasharray="2 2.5" opacity=".6"/>' +
      '<g transform="translate(' + (b.num ? '13 9.5' : '12 12') + ') scale(' + (b.num ? '0.92' : '1') + ')"><path d="' + IC[b.ic] + '" fill="none" stroke="' + c[0] + '" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></g>' +
      (b.num ? '<text x="24" y="40" text-anchor="middle" font-size="' + (b.num.length > 2 ? 8 : 9.5) + '" font-weight="800" font-family="system-ui,sans-serif" fill="' + c[0] + '">' + b.num + '</text>' : '') +
      (on ? '' : '<g transform="translate(31 31)"><circle cx="6" cy="6" r="6.5" fill="#78716c"/><path d="M3.8 5.6V4.4a2.2 2.2 0 014.4 0v1.2M3.2 5.6h5.6v3.6H3.2z" fill="none" stroke="#fff" stroke-width="1.1"/></g>') +
      '</svg>';
  }
  function nextInfo() {
    var info = null; try { info = getActiveReadingInfo(); } catch (e) { info = null; }
    var eras = trackedEras(), st = G.state() || {}, bs = st.blockStatuses || {};
    if (!info || !info.blockId) return { done: true };
    var hit = null; eras.forEach(function (x) { x.blocks.forEach(function (b) { if (b.id === info.blockId) hit = { era: x.era, block: b, blocks: x.blocks }; }); });
    if (!hit) return { done: true };
    var left = hit.blocks.filter(function (b) { return bs[b.id] !== 'completed'; }).reduce(function (n, b) { return n + (+b.ch || 0); }, 0);
    var any = eras.some(function (x) { return x.blocks.some(function (b) { return bs[b.id] === 'completed'; }); });
    return { done: false, era: hit.era, block: hit.block, left: left, anyDone: any || Object.keys(E.studyDays).length > 0 };
  }
  function renderResume(s) {
    var el = document.getElementById('engResume'); if (!el) return;
    var n = nextInfo(), recent = latestBadge(), msg, btn, kind;
    if (n.done) { msg = T.rDone; btn = T.rRevisit; kind = 'done'; }
    else if (!n.anyDone) { msg = T.rNew; btn = T.rStart(noDash(n.block.ref)); kind = 'new'; }
    else if (s.gapBack) { msg = s.todayOn ? T.rBackFresh : T.rBackPick; btn = T.rPick(noDash(n.block.ref)); kind = 'back'; }
    else { msg = T.rActive(s.cur, n.left, T.eraName(n.era)); btn = T.rCont(T.eraName(n.era)); kind = 'active'; }
    var html = '<div class="eng-res-main"><p class="eng-res-msg" id="engResMsg">' + esc(msg) + '</p>' +
      '<button type="button" class="eng-res-cta" id="engResCta" data-eng-kind="' + kind + '" aria-describedby="engResMsg">' + esc(btn) + '<span aria-hidden="true">&nbsp;→</span></button></div>' +
      '<div class="eng-res-hl"><span class="eng-pill eng-pill-streak">' + esc(s.cur > 0 ? T.pillStreak(s.cur) : T.pillStart) + '</span>' +
      (recent ? '<span class="eng-pill eng-pill-badge">' + badgeSvg(recent, true, 18) + '<span>' + esc(bName(recent)) + '</span></span>' : '') +
      '<button type="button" class="eng-res-all" id="engViewAll">' + esc(T.viewAll) + '</button></div>';
    if (el._sig !== html) { el._sig = html; el.innerHTML = html; }
  }
  function latestBadge() { var best = null; Object.keys(E.badges).forEach(function (k) { if (!best || badgeCmp(E.badges[k], E.badges[best]) >= 0) best = k; }); return best; }
  function statCard(label, val, sub, id) { return '<div class="eng-stat" id="' + id + '"><p class="eng-stat-l">' + esc(label) + '</p><p class="eng-stat-v">' + esc(val) + '</p><p class="eng-stat-s">' + esc(sub) + '</p></div>'; }
  function dayWord(n) { return n + ' ' + (n === 1 ? T.day : T.days); }
  function nudge(s) {
    if (!s.total) return T.nNew;
    if (s.gapBack) return s.todayOn ? T.nFresh : T.nGap;
    if (s.todayOn) return T.nToday(s.cur);
    if (s.graceUsed) return T.nGrace(s.cur);
    if (s.cur > 0) return T.nYest(s.cur);
    return T.nGap;
  }
  function dayDetail(k) {
    var r = E.studyDays[k]; if (!r || !(r.b || r.c || r.q || r.a)) return T.none;
    var p = []; if (r.b) p.push(T.pB(r.b)); if (r.c) p.push(T.pC(r.c)); if (r.a) p.push(T.pA(Math.max(1, Math.round(r.a / 60)))); if (r.q) p.push(T.pQ(r.q));
    return p.join(', ');
  }
  function heatmap() {
    var t = dnum(today()), td = new Date(), start = t - 77 - td.getDay(), cols = '', months = '', lastM = -1;
    for (var w = 0; w < 12; w++) {
      var col = '', first = start + w * 7, fd = fromNum(first), m = +fd.slice(5, 7);
      months += '<span class="eng-hm-m" style="grid-column:' + (w + 2) + '">' + (m !== lastM ? esc(fmtDate(fd, { month: 'short' })) : '') + '</span>'; lastM = m;
      for (var d = 0; d < 7; d++) {
        var n = first + d, k = fromNum(n);
        if (n > t) { col += '<span class="eng-hm-c eng-hm-f" aria-hidden="true"></span>'; continue; }
        var r = E.studyDays[k], lvl = 0;
        if (r && isActive(r)) { var sc = (r.b || 0) * 2 + (r.c || 0) + (r.q || 0) + Math.floor((r.a || 0) / 300); lvl = sc >= 6 ? 4 : sc >= 4 ? 3 : sc >= 2 ? 2 : 1; }
        else if (r && (r.a || 0) > 0) lvl = 0;
        var tip = fmtDate(k, { weekday: 'short', month: 'short', day: 'numeric' }) + ': ' + dayDetail(k);
        col += '<button type="button" class="eng-hm-c eng-l' + lvl + (n === t ? ' eng-hm-today' : '') + '" data-eng-day="' + k + '" data-tip="' + esc(tip) + '" aria-label="' + esc(tip) + '"></button>';
      }
      cols += '<div class="eng-hm-col">' + col + '</div>';
    }
    var wd = function (i) { var x = new Date(2026, 0, 4 + i); return esc(x.toLocaleDateString(LANG === 'es' ? 'es' : 'en-US', { weekday: 'short' })); };
    return '<div class="eng-hm-wrap"><div class="eng-hm-months">' + months + '</div><div class="eng-hm"><div class="eng-hm-days"><span></span><span>' + wd(1) + '</span><span></span><span>' + wd(3) + '</span><span></span><span>' + wd(5) + '</span><span></span></div>' + cols + '</div></div>' +
      '<div class="eng-hm-foot"><p class="eng-hm-tip" id="engHmTip" role="status" aria-live="polite">' + esc(T.tapHint) + '</p><span class="eng-hm-legend">' + esc(T.less) + ' <i class="eng-hm-c eng-l0"></i><i class="eng-hm-c eng-l1"></i><i class="eng-hm-c eng-l2"></i><i class="eng-hm-c eng-l3"></i><i class="eng-hm-c eng-l4"></i> ' + esc(T.more) + '</span></div>';
  }
  function badgesHtml() {
    var groups = [['j', T.gJourney], ['h', T.gHabits], ['t', T.gTools]], out = '';
    groups.forEach(function (g) {
      out += '<div class="eng-bgroup"><h4 class="eng-bgroup-h">' + esc(g[1]) + '</h4><div class="eng-bgrid">';
      BADGES.filter(function (b) { return b.g === g[0]; }).forEach(function (b) {
        var on = !!E.badges[b.id];
        out += '<button type="button" class="eng-badge' + (on ? ' on' : '') + '" data-eng-badge="' + b.id + '"' + (on ? ' aria-haspopup="dialog"' : ' aria-disabled="true"') + ' aria-label="' + esc(bName(b.id) + '. ' + bDesc(b.id) + ' ' + (on ? T.unlockedOn(fmtDate(E.badges[b.id])) : T.locked)) + '">' +
          badgeSvg(b.id, on, 52) + '<span class="eng-badge-n">' + esc(bName(b.id)) + '</span><span class="eng-badge-d">' + esc(bDesc(b.id)) + '</span>' +
          '<span class="eng-badge-s">' + esc(on ? T.unlockedOn(fmtDate(E.badges[b.id])) : T.locked + (b.id === 'word-seeker' ? ' · ' + T.wsProg(Math.min(10, wsCounts().words), Math.min(3, wsCounts().eras)) : '')) + '</span></button>';
      });
      out += '</div></div>';
    });
    return out;
  }
  function renderProgress(s) {
    var el = document.getElementById('engProgress'); if (!el) return;
    if (!el.dataset.built) {
      el.dataset.built = '1';
      el.innerHTML =
        '<div class="eng-card"><p class="eng-kicker">' + esc(T.kicker) + '</p><h2 class="font-serif-display eng-h2">' + esc(T.h2) + '</h2><p class="eng-intro">' + esc(T.intro) + '</p>' +
        '<div class="eng-stats" id="engStats"></div><p class="eng-nudge" id="engNudge"></p><p class="eng-def">' + esc(T.def) + '</p></div>' +
        '<div class="eng-card"><h3 class="font-serif-display eng-h3">' + esc(T.heat) + '</h3><div id="engHeat"></div></div>' +
        '<div class="eng-card"><h3 class="font-serif-display eng-h3">' + esc(T.badges) + '</h3><p class="eng-sub">' + esc(T.badgeHint) + '</p><div id="engBadges"></div></div>' +
        '<div class="eng-card" id="engCommunity" tabindex="-1"><h3 class="font-serif-display eng-h3">' + esc(T.cT) + '</h3><p class="eng-sub">' + esc(T.cD) + '</p>' +
        '<label class="eng-check"><input type="checkbox" id="engCommOpt"> <span>' + esc(T.cOpt) + '</span></label>' +
        '<label class="eng-label" for="engCommName">' + esc(T.cName) + '</label><input id="engCommName" class="eng-input" type="text" maxlength="24" autocomplete="nickname" spellcheck="false" aria-describedby="engCommMsg">' +
        '<p class="eng-prev-l">' + esc(T.cPrev) + '</p><p class="eng-prev" id="engCommPrev"></p>' +
        '<div class="eng-row"><button type="button" class="eng-btn" id="engCommSave">' + esc(T.cSave) + '</button><span class="eng-msg" id="engCommMsg" role="status" aria-live="polite"></span></div>' +
        '<p class="eng-acct" id="engCommAcct"></p><p class="eng-priv">' + esc(T.cPriv) + '</p></div>' +
        '<button type="button" data-goto-tab="timeline" class="guide-jump-btn eng-back">' + esc(T.back) + '</button>';
      var opt = document.getElementById('engCommOpt'), nm = document.getElementById('engCommName');
      opt.checked = E.community_opt_in; nm.value = E.community_display_name;
      nm.addEventListener('input', commPreview); opt.addEventListener('change', commPreview);
      document.getElementById('engCommSave').addEventListener('click', commSave);
      commPreview();
    }
    var st = document.getElementById('engStats');
    var stats = statCard(T.sCur, dayWord(s.cur), T.sCurSub, 'engStatCur') + statCard(T.sLong, dayWord(s.longest), T.sLongSub, 'engStatLong') +
      statCard(T.sTotal, String(s.total), T.sTotalSub, 'engStatTotal') + statCard(T.sBuf, s.restReady ? (T.restNow || T.sBufVal) : (T.restNext ? T.restNext(fmtDate(fromNum(s.nextRest), { month: 'short', day: 'numeric' })) : T.sBufVal), T.sBufSub, 'engStatBuf');
    if (st._sig !== stats) { st._sig = stats; st.innerHTML = stats; }
    document.getElementById('engNudge').textContent = nudge(s);
    var hm = heatmap(), h = document.getElementById('engHeat'); if (h._sig !== hm) { h._sig = hm; h.innerHTML = hm; }
    var bh = badgesHtml(), b = document.getElementById('engBadges'); if (b._sig !== bh) { b._sig = bh; b.innerHTML = bh; }
    commAcct();
  }
  function validName(n) {
    n = String(n || '').trim();
    if (n.length < 2 || n.length > 24) return { ok: false, msg: T.eLen };
    if (!/^[A-Za-z0-9 _.-]+$/.test(n)) return { ok: false, msg: T.eChars };
    var flat = n.toLowerCase().replace(/[0]/g, 'o').replace(/[1]/g, 'i').replace(/[3]/g, 'e').replace(/[4@]/g, 'a').replace(/[5$]/g, 's').replace(/[7]/g, 't').replace(/[ _.-]/g, '');
    if (BAD.some(function (w) { return flat.indexOf(w) >= 0; })) return { ok: false, msg: T.eBad };
    return { ok: true, name: n };
  }
  function commPreview() {
    var nm = document.getElementById('engCommName'), p = document.getElementById('engCommPrev'); if (!nm || !p) return;
    var v = validName(nm.value), name = v.ok ? v.name : (LANG === 'es' ? 'TuNombre' : 'YourName');
    p.textContent = T.mStreak(name, 7);
  }
  function commAcct() {
    var a = document.getElementById('engCommAcct'); if (!a) return;
    var ctx = window.ttsSyncCtx, signed = !!(ctx && ctx.user);
    var html = signed ? (E.community_opt_in && E.community_display_name ? esc(T.cSigned(E.community_display_name)) : '') :
      esc(T.cNeed) + ' <button type="button" class="eng-link" id="engCommSync">' + esc(T.cSync) + '</button>';
    if (a._sig !== html) { a._sig = html; a.innerHTML = html; }
  }
  function commSave() {
    reconcileTabs();
    var opt = document.getElementById('engCommOpt'), nm = document.getElementById('engCommName'), msg = document.getElementById('engCommMsg');
    var on = opt.checked, v = validName(nm.value);
    if (on && !v.ok) { msg.textContent = v.msg; msg.className = 'eng-msg err'; nm.setAttribute('aria-invalid', 'true'); nm.focus(); return; }
    nm.removeAttribute('aria-invalid');
    var wasOn = E.community_opt_in;
    E.community_opt_in = on; if (v.ok) E.community_display_name = v.name; E.community_t = Date.now(); save();
    msg.className = 'eng-msg ok';
    if (!on) {
      msg.textContent = T.cOff;
      var ctx = window.ttsSyncCtx;
      if (wasOn && ctx && ctx.sb && ctx.user) ctx.sb.from('community_milestones').delete().eq('user_id', ctx.user.id).then(function (r) { if (!r.error) { msg.textContent = T.cOff + T.cRemoved; try { sessionStorage.removeItem(CACHE_KEY); } catch (e) { /* ignore */ } } }).catch(function () { /* offline */ });
    } else msg.textContent = T.cSaved;
    commAcct();
    rebuildStrip();
  }

  // ---------------------------------------------------------------- share card (<canvas>, 1200x630 or 1080x1080)
  var shareEl = null, shareBadge = null, shareFmt = 'l', shareFrom = null;
  function openShare(id, from) {
    shareBadge = id; shareFrom = from || null;
    if (!shareEl) {
      shareEl = document.createElement('div'); shareEl.className = 'eng-ov'; shareEl.hidden = true;
      shareEl.innerHTML = '<div class="eng-dlg" role="dialog" aria-modal="true" aria-labelledby="engShareT"><div class="eng-dlg-head"><h2 id="engShareT">' + esc(T.shareT) + '</h2><button type="button" class="eng-x" data-eng-close aria-label="' + esc(T.close) + '">×</button></div>' +
        '<div class="eng-fmt" role="radiogroup" aria-label="' + esc(T.shareT) + '"><button type="button" role="radio" data-eng-fmt="l">' + esc(T.fmtL) + '</button><button type="button" role="radio" data-eng-fmt="s">' + esc(T.fmtS) + '</button></div>' +
        '<div class="eng-canvas-wrap"><canvas id="engShareCanvas" width="1200" height="630"></canvas><img id="engShareImg" alt="" hidden></div>' +
        '<div class="eng-row"><button type="button" class="eng-btn" id="engShareDl">' + esc(T.dl) + '</button><button type="button" class="eng-btn2" id="engShareOpen">' + esc(T.openImg) + '</button></div>' +
        '<p class="eng-priv">' + esc(T.shareNote) + '</p></div>';
      document.body.appendChild(shareEl);
      shareEl.addEventListener('click', function (e) {
        if (e.target === shareEl || e.target.closest('[data-eng-close]')) { closeShare(); return; }
        var f = e.target.closest('[data-eng-fmt]'); if (f) { shareFmt = f.dataset.engFmt; drawShare(); return; }
        if (e.target.closest('#engShareDl')) download();
        if (e.target.closest('#engShareOpen')) { var img = document.getElementById('engShareImg'), c = document.getElementById('engShareCanvas'); img.src = c.toDataURL('image/png'); img.alt = bName(shareBadge); img.hidden = false; c.hidden = true; }
      });
      shareEl.addEventListener('keydown', function (e) {
        if (e.key === 'Escape') { e.preventDefault(); closeShare(); }
        if (e.key === 'Tab') { var f = shareEl.querySelectorAll('button'); if (!f.length) return; var a = f[0], z = f[f.length - 1]; if (e.shiftKey && document.activeElement === a) { e.preventDefault(); z.focus(); } else if (!e.shiftKey && document.activeElement === z) { e.preventDefault(); a.focus(); } }
      });
    }
    shareEl.hidden = false; document.documentElement.classList.add('eng-lock');
    drawShare();
    setTimeout(function () { var x = shareEl.querySelector('[data-eng-close]'); if (x) x.focus(); }, 0);
  }
  function closeShare() { if (!shareEl) return; shareEl.hidden = true; document.documentElement.classList.remove('eng-lock'); if (shareFrom && shareFrom.focus) shareFrom.focus(); }
  function wrapText(ctx, text, x, y, maxW, lh, maxLines) {
    var words = String(text).split(' '), line = '', lines = [];
    words.forEach(function (w) { var t = line ? line + ' ' + w : w; if (ctx.measureText(t).width > maxW && line) { lines.push(line); line = w; } else line = t; });
    if (line) lines.push(line);
    lines.slice(0, maxLines).forEach(function (l, i) { ctx.fillText(l, x, y + i * lh); });
    return Math.min(lines.length, maxLines);
  }
  function drawShare() {
    var c = document.getElementById('engShareCanvas'), img = document.getElementById('engShareImg'); if (!c) return;
    img.hidden = true; c.hidden = false;
    var sq = shareFmt === 's', W = sq ? 1080 : 1200, H = sq ? 1080 : 630; c.width = W; c.height = H;
    shareEl.querySelectorAll('[data-eng-fmt]').forEach(function (b) { b.setAttribute('aria-checked', b.dataset.engFmt === shareFmt ? 'true' : 'false'); });
    var x = c.getContext('2d'); if (!x) return;
    var b = BADGES.filter(function (q) { return q.id === shareBadge; })[0], col = GC[b.g];
    var g = x.createLinearGradient(0, 0, W, H); g.addColorStop(0, '#FBF9F5'); g.addColorStop(1, '#f3e8d2'); x.fillStyle = g; x.fillRect(0, 0, W, H);
    x.strokeStyle = '#B45309'; x.lineWidth = 10; x.strokeRect(24, 24, W - 48, H - 48);
    x.strokeStyle = 'rgba(180,83,9,0.35)'; x.lineWidth = 2; x.strokeRect(44, 44, W - 88, H - 88);
    x.fillStyle = '#F7931A'; x.fillRect(44, H - 120, W - 88, 4);
    var R = sq ? 150 : 135, cx = sq ? W / 2 : 250, cy = sq ? 330 : H / 2 - 10;
    x.beginPath(); x.arc(cx, cy, R, 0, Math.PI * 2); x.fillStyle = col[1]; x.fill(); x.lineWidth = 12; x.strokeStyle = col[0]; x.stroke();
    x.beginPath(); x.arc(cx, cy, R - 24, 0, Math.PI * 2); x.setLineDash([8, 10]); x.lineWidth = 3; x.stroke(); x.setLineDash([]);
    try {
      var p = new Path2D(IC[b.ic]), sc = (R * 1.05) / 24;
      x.save(); x.translate(cx - 12 * sc, cy - 12 * sc - (b.num ? R * 0.18 : 0)); x.scale(sc, sc);
      x.lineWidth = 1.6; x.strokeStyle = col[0]; x.lineCap = 'round'; x.lineJoin = 'round'; x.stroke(p); x.restore();
    } catch (e) { x.fillStyle = col[0]; x.font = '700 ' + Math.round(R) + 'px system-ui,sans-serif'; x.textAlign = 'center'; x.fillText('★', cx, cy + R * 0.35); }
    if (b.num) { x.fillStyle = col[0]; x.font = '800 ' + Math.round(R * 0.42) + 'px system-ui,sans-serif'; x.textAlign = 'center'; x.fillText(b.num, cx, cy + R * 0.72); }
    var tx = sq ? W / 2 : 450, tw = sq ? W - 200 : W - 520, ty = sq ? 560 : 170;
    x.textAlign = sq ? 'center' : 'left'; x.fillStyle = '#B45309'; x.font = '700 30px system-ui,sans-serif'; x.fillText(T.cardKick, tx, ty);
    x.fillStyle = '#1c1917'; x.font = '700 ' + (sq ? 72 : 64) + 'px Georgia,"Times New Roman",serif';
    var nl = wrapText(x, bName(b.id), tx, ty + (sq ? 90 : 80), tw, sq ? 82 : 72, 2);
    x.fillStyle = '#44403c'; x.font = '400 ' + (sq ? 36 : 32) + 'px system-ui,sans-serif';
    var dl = wrapText(x, bDesc(b.id), tx, ty + (sq ? 90 : 80) + nl * (sq ? 82 : 72) + 10, tw, sq ? 48 : 42, 3);
    x.fillStyle = '#78716c'; x.font = '600 ' + (sq ? 30 : 28) + 'px system-ui,sans-serif';
    x.fillText(T.cardDate(fmtDate(E.badges[b.id] || today())), tx, ty + (sq ? 90 : 80) + nl * (sq ? 82 : 72) + 10 + dl * (sq ? 48 : 42) + 20);
    x.textAlign = 'left'; x.fillStyle = '#1c1917'; x.font = '700 30px Georgia,"Times New Roman",serif'; x.fillText('Theology Timeline Studio', 70, H - 66);
    x.fillStyle = '#57534e'; x.font = '400 22px system-ui,sans-serif'; x.fillText(T.cardSub, 70, H - 38);
    x.textAlign = 'right'; x.fillStyle = '#B45309'; x.font = '700 30px system-ui,sans-serif'; x.fillText('theologytimeline.com', W - 70, H - 52);
  }
  function download() {
    var c = document.getElementById('engShareCanvas'), name = 'theology-timeline-' + shareBadge + '-' + (shareFmt === 's' ? '1080x1080' : '1200x630') + '.png';
    function go(url, revoke) { var a = document.createElement('a'); a.href = url; a.download = name; document.body.appendChild(a); a.click(); a.remove(); if (revoke) setTimeout(function () { URL.revokeObjectURL(url); }, 4000); }
    try { if (c.toBlob) c.toBlob(function (bl) { if (bl) go(URL.createObjectURL(bl), true); else go(c.toDataURL('image/png'), false); }, 'image/png'); else go(c.toDataURL('image/png'), false); } catch (e) { /* the Open image fallback still works */ }
  }

  // ---------------------------------------------------------------- community celebration strip (Tab 1)
  var items = [], idx = 0, paused = false, rotTimer = 0, stripReady = false;
  function rpc(name, body) {
    return fetch(SB_URL + '/rest/v1/rpc/' + name, { method: 'POST', headers: { apikey: SB_KEY, 'Content-Type': 'application/json' }, body: JSON.stringify(body || {}) })
      .then(function (r) { if (!r.ok) throw new Error('rpc ' + r.status); return r.json(); });
  }
  function eraById(id) { return G.eras().filter(function (e) { return e.id === id; })[0]; }
  function blockById(id) { var hit = null; G.eras().forEach(function (e) { ((e._allBlocks || e.blocks) || []).forEach(function (b) { if (b.id === id) hit = b; }); }); return hit; }
  function msText(m) {
    var n = String(m.display_name || '').replace(/[^A-Za-z0-9 _.-]/g, '').trim(); if (!n) return '';
    if (m.milestone_type === 'streak' && m.milestone_value > 0) return T.mStreak(n, m.milestone_value);
    if (m.milestone_type === 'block') { var b = blockById(m.milestone_key); return b ? T.mBlock(n, noDash(b.ref)) : ''; }
    if (m.milestone_type === 'era') { var e = eraById(m.milestone_key); return e ? T.mEra(n, T.eraFull(e)) : ''; }
    if (m.milestone_type === 'badge') return T.badgeNames[m.milestone_key] ? T.mBadge(n, bName(m.milestone_key)) : '';
    if (m.milestone_type === 'audio_book') { var bk = blockById(m.milestone_key); return bk ? T.mAudio(n, noDash(bk.ref)) : ''; }
    return '';
  }
  var commData = null;  // last fetched community data, so the strip can be rebuilt when the viewer opts in or out
  function buildItems(data) {
    var real = (data.items || []).map(msText).filter(Boolean), out = [];
    var pulse = data.pulse ? T.pulse(+data.pulse.weekly_milestones || 0, +data.pulse.active_readers || 0) : '';
    out = real.map(function (t) { return { t: t }; });  // 1 or more real milestones show right away
    if (pulse) out.push({ t: pulse });
    if (real.length < 3) out.push({ t: T.encourage });  // keeps the strip warm until 3 real milestones exist
    if (!E.community_opt_in) out.push({ t: T.invite, btn: T.inviteBtn });  // sharing nudge stays until this viewer opts in
    if (!out.length) out.push({ t: T.encourage });
    return out;
  }
  function rebuildStrip() {
    if (!stripReady || !document.getElementById('engStripMsg')) return;
    items = buildItems(commData || {}); if (idx >= items.length) idx = 0; show(idx); restart();
  }
  function loadCommunity() {
    var c = null; try { c = JSON.parse(sessionStorage.getItem(CACHE_KEY) || 'null'); } catch (e) { c = null; }
    if (c && c.lang === LANG && Date.now() - c.t < 600000) return Promise.resolve(c);
    return Promise.all([rpc('get_public_community_milestones', { p_limit: 30 }).catch(function () { return []; }), rpc('get_weekly_community_pulse').catch(function () { return null; })])
      .then(function (r) { var d = { t: Date.now(), lang: LANG, items: Array.isArray(r[0]) ? r[0] : [], pulse: r[1] && typeof r[1] === 'object' ? r[1] : null }; try { sessionStorage.setItem(CACHE_KEY, JSON.stringify(d)); } catch (e) { /* ignore */ } return d; });
  }
  function stripHidden() { try { return sessionStorage.getItem(HIDE_KEY) === '1'; } catch (e) { return false; } }
  function initStrip() {
    var el = document.getElementById('engStrip'); if (!el) return;
    if (stripHidden()) { el.hidden = true; return; }
    el.innerHTML = '<p class="eng-strip-msg" id="engStripMsg" aria-live="off"></p><div class="eng-strip-ctl">' +
      '<button type="button" class="eng-sbtn" id="engStripPause" aria-label="' + esc(T.pause) + '" aria-pressed="false"><svg viewBox="0 0 16 16" width="14" height="14" aria-hidden="true"><path d="M5 3v10M11 3v10" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"/></svg></button>' +
      '<button type="button" class="eng-sbtn" id="engStripNext" aria-label="' + esc(T.next) + '"><svg viewBox="0 0 16 16" width="14" height="14" aria-hidden="true"><path d="M5 3l6 5-6 5z" fill="currentColor"/></svg></button>' +
      '<span class="eng-strip-n" id="engStripN" aria-hidden="true">1/1</span>' +
      '<button type="button" class="eng-shide" id="engStripHide">' + esc(T.hide) + '</button></div>';
    el.hidden = false;
    el.addEventListener('click', function (e) {
      if (e.target.closest('#engStripPause')) { paused = !paused; setPause(); return; }
      if (e.target.closest('#engStripNext')) { show(idx + 1); restart(); return; }
      if (e.target.closest('#engStripHide')) { try { sessionStorage.setItem(HIDE_KEY, '1'); } catch (x) { /* ignore */ } el.hidden = true; clearInterval(rotTimer); return; }
      if (e.target.closest('[data-eng-invite]')) { go4('engCommunity'); }
    });
    items = [{ t: T.encourage }]; show(0);
    loadCommunity().then(function (d) { commData = d; items = buildItems(d); stripReady = true; show(0); restart(); }).catch(function () { items = buildItems({}); show(0); restart(); });
  }
  function show(i) {
    var m = document.getElementById('engStripMsg'), n = document.getElementById('engStripN'); if (!m || !items.length) return;
    idx = ((i % items.length) + items.length) % items.length;
    var it = items[idx];
    m.innerHTML = esc(it.t) + (it.btn ? ' <button type="button" class="eng-link" data-eng-invite>' + esc(it.btn) + '</button>' : '');
    m.classList.remove('eng-fade'); void m.offsetWidth; m.classList.add('eng-fade');
    n.textContent = (idx + 1) + '/' + items.length;
  }
  function setPause() {
    var b = document.getElementById('engStripPause'); if (!b) return;
    b.setAttribute('aria-pressed', paused ? 'true' : 'false'); b.setAttribute('aria-label', paused ? T.play : T.pause);
    b.innerHTML = paused ? '<svg viewBox="0 0 16 16" width="14" height="14" aria-hidden="true"><path d="M4 2.5l9 5.5-9 5.5z" fill="currentColor"/></svg>' : '<svg viewBox="0 0 16 16" width="14" height="14" aria-hidden="true"><path d="M5 3v10M11 3v10" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"/></svg>';
    var m = document.getElementById('engStripMsg'); if (m) m.setAttribute('aria-live', paused ? 'polite' : 'off');
    restart();
  }
  function restart() { clearInterval(rotTimer); if (!paused && items.length > 1) rotTimer = setInterval(function () { if (!suppressed()) show(idx + 1); }, 8000); }
  function suppressed() {
    if (document.querySelector('.rdr-overlay') || document.documentElement.classList.contains('rdr-lock')) return true;
    var mini = document.getElementById('ttsAuMini'); if (mini && !mini.hidden && mini.offsetParent !== null) return true;
    return Array.prototype.some.call(document.querySelectorAll('[aria-modal="true"]'), function (d) { return d.getClientRects().length > 0; });
  }
  function watchSuppress() {
    var el = document.getElementById('engStrip'); if (!el) return;
    var on = suppressed(); el.classList.toggle('eng-suppressed', on);
  }

  // ---------------------------------------------------------------- navigation: Tab 4, How to Use in Tab 5, legacy links
  function go4(focusId) {
    try { goToTab('progress'); } catch (e) { return; }
    if (focusId) setTimeout(function () { var t = document.getElementById(focusId); if (t) { t.scrollIntoView({ block: 'start', behavior: typeof ttsMotion === 'function' ? ttsMotion() : 'auto' }); t.focus({ preventScroll: true }); } }, 60);
  }
  try {
    var prevRender = renderTabs;
    renderTabs = function () {
      var st = G.state();
      if (st && st.activeTab === 'guide') {  // old "4. How to Use" tab (saved state, search results, old links) -> Tab 5, How to Use
        st.activeTab = 'glossary'; try { saveState(); } catch (e) { /* ignore */ }
        var r = prevRender.apply(this, arguments);
        try { refJump('howToUseCard'); } catch (e) { /* ignore */ }
        return r;
      }
      var out = prevRender.apply(this, arguments);
      if (st && st.activeTab === 'progress') setTimeout(function () { refresh(true); }, 0);
      return out;
    };
  } catch (e) { /* ignore */ }
  document.addEventListener('click', function (e) {
    var t = e.target && e.target.closest ? e.target : null; if (!t) return;
    if (t.closest('#engViewAll')) { go4(); return; }
    var cta = t.closest('#engResCta');
    if (cta) {
      var k = cta.dataset.engKind;
      if (k === 'done') { var rail = document.getElementById('eraRail'); if (rail) rail.scrollIntoView({ behavior: typeof ttsMotion === 'function' ? ttsMotion() : 'auto', block: 'center' }); return; }
      var rd = document.querySelector('#fnUpNext [data-fn-read]');
      if (rd) { rd.click(); return; }
      var j = document.getElementById('jumpCurrentBtn'); if (j) j.click();
      return;
    }
    var bd = t.closest('.eng-badge.on'); if (bd) { openShare(bd.dataset.engBadge, bd); return; }
    var hc = t.closest('[data-eng-day]'); if (hc) { tip(hc); return; }
    if (t.closest('#engCommSync')) { var s = document.getElementById('ctsSyncBtn2') || document.getElementById('ctsSyncBtn'); if (s) s.click(); return; }
    if (t.closest('[data-eng-synclink]')) { e.preventDefault(); var x = document.querySelector('.cts-sync-x'); if (x) x.click(); go4('engCommunity'); }
  });
  function tip(c) { var t = document.getElementById('engHmTip'); if (t) t.textContent = c.dataset.tip; }
  document.addEventListener('mouseover', function (e) { var c = e.target && e.target.closest ? e.target.closest('[data-eng-day]') : null; if (c) tip(c); });
  document.addEventListener('focusin', function (e) { var c = e.target && e.target.closest ? e.target.closest('[data-eng-day]') : null; if (c) tip(c); });
  function hashRoute() {
    var h = String(location.hash || '').replace(/^#/, '').toLowerCase();
    if (h === 'progress' || h === 'progress-badges' || h === 'badges' || h === 'progreso') go4();
  }
  window.addEventListener('hashchange', hashRoute);
  // Sync dialog: a link to the community sharing card (signed-in panel)
  function syncLink() {
    var p = document.getElementById('ctsSyncIn'); if (!p || p.querySelector('[data-eng-synclink]')) return;
    var a = document.createElement('p'); a.className = 'eng-synclink';
    a.innerHTML = '<a href="#progress" data-eng-synclink>' + esc(T.syncLink) + '</a>';
    var foot = p.querySelector('.cts-sp-foot'); if (foot) p.insertBefore(a, foot); else p.appendChild(a);
  }
  window.ttsEngOnAuth = function () { refresh(true); };

  // ---------------------------------------------------------------- refresh
  var refreshQueued = false;
  function refresh(now) {
    if (!now) { if (refreshQueued) return; refreshQueued = true; setTimeout(function () { refreshQueued = false; refresh(true); }, 30); return; }
    reconcileTabs();
    var r = updateBadges();
    save();
    renderResume(r.s);
    var v = document.getElementById('view-progress');
    if (v && !v.classList.contains('hidden')) renderProgress(r.s); else if (document.getElementById('engProgress') && document.getElementById('engProgress').dataset.built) renderProgress(r.s);
  }
  try {
    var prevBadge = updateCurrentReadingBadge;
    updateCurrentReadingBadge = function () { var x = prevBadge.apply(this, arguments); refresh(false); return x; };
  } catch (e) { /* ignore */ }

  function init() {
    reconcileTabs();
    var r = updateBadges();  // silent first pass: badges already earned before this feature are recorded without toasts
    lastEraDone = r.f.eraDone; silent = false;
    if (isNew) save();
    renderResume(r.s); renderProgress(r.s);
    initStrip();
    if (window.__ttsLegacyGuide) { try { refJump('howToUseCard'); } catch (e) { /* ignore */ } }
    hashRoute();
    var mo = new MutationObserver(function () { watchSuppress(); syncLink(); });
    mo.observe(document.body, { childList: true, subtree: false, attributes: false });
    new MutationObserver(watchSuppress).observe(document.documentElement, { attributes: true, attributeFilter: ['class'] });
    setInterval(watchSuppress, 1500);
    setInterval(function () { var d = today(); if (d !== window.__ttsEngDay) { window.__ttsEngDay = d; refresh(true); } }, 60000);
    window.__ttsEngDay = today();
  }
  window.ttsEng = { data: function () { return JSON.parse(JSON.stringify(E)); }, streak: streakInfo, facts: facts, refresh: function () { refresh(true); }, merge: merge, items: function () { return items.slice(); } };
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init); else init();
})();
