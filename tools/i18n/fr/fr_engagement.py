# French localization patches for engagement.js, engagement_w2.js, and sync_nudges.py.
# Applied ONLY when lang == 'fr', keeping live English, Spanish, and Portuguese builds 100% byte-identical!

FR_ENG_T = """    },
    fr: {
      tab: '4. Progrès et badges', kicker: 'Votre rythme d’étude · Séries et badges', h2: 'Progrès et badges',
      intro: 'Votre série, vos jours d’étude et vos badges sont enregistrés dans ce navigateur et se synchronisent entre vos appareils lorsque vous utilisez Synchroniser le progrès. Sans pression et sans course : chaque chapitre compte.',
      sCur: 'Série en cours', sLong: 'Plus longue série', sTotal: 'Total de jours d’étude', sBuf: 'Jour de repos',
      sCurSub: 'Jours d’étude consécutifs. Vous pouvez prendre un jour de repos tous les 7 jours sans perdre votre série.', sLongSub: 'Votre meilleur record jusqu’ici', sTotalSub: 'Jours avec une session d’étude', sBufVal: '1 jour',
      sBufSub: 'Un jour de repos tous les 7 jours : manquer 1 jour ne brise pas votre série si vous n’avez pas utilisé de jour de repos au cours des 7 jours précédents. Manquer un autre jour pendant ces 7 jours, ou manquer 2 jours de suite, en commence une nouvelle.', restNow: 'Disponible maintenant', restNext: function (d) { return 'Prochain : ' + d; },
      day: 'jour', days: 'jours',
      def: 'Un jour d’étude compte lorsque vous marquez un chapitre ou un bloc de lecture comme terminé, écoutez 2 minutes d’audio ou plus, ou répondez à une question de vérification.',
      heat: '12 dernières semaines', less: 'Moins', more: 'Plus', none: 'aucune étude encore', tapHint: 'Touchez ou survolez un jour pour voir ce que vous avez étudié.',
      pB: function (n) { return n + ' bloc' + (n === 1 ? '' : 's') + ' de lecture'; },
      pC: function (n) { return n + ' chapitre' + (n === 1 ? '' : 's') + ' coché' + (n === 1 ? '' : 's'); },
      pA: function (n) { return n + ' min d’audio'; },
      pQ: function (n) { return n + ' réponse' + (n === 1 ? '' : 's') + ' au quiz'; },
      badges: 'Badges', gJourney: 'Parcours', gHabits: 'Habitudes', gTools: 'Outils d’étude', locked: 'Verrouillé',
      wsProg: function (w, e) { return w + '/10 mots · ' + e + '/3 périodes'; },
      unlockedOn: function (d) { return 'Débloqué le ' + d; }, badgeHint: 'Touchez un badge débloqué pour créer une carte à partager.',
      toast: function (n) { return '🏅 Badge débloqué : ' + n; }, toastView: 'Voir',
      shareT: 'Partager votre badge', fmtL: 'Paysage 1200x630 (X, Facebook)', fmtS: 'Carré 1080x1080', dl: 'Télécharger PNG', close: 'Fermer', openImg: 'Ouvrir l’image',
      shareNote: 'La carte est créée directement dans votre navigateur. Si le téléchargement ne démarre pas, choisissez Ouvrir l’image et enregistrez-la depuis cette page (sur mobile, faites un appui long sur l’image).',
      cardKick: 'BADGE DÉBLOQUÉ', cardSub: 'Étudier la Bible dans l’ordre chronologique', cardDate: function (d) { return 'Débloqué le ' + d; },
      cT: 'Célébrations de la communauté',
      cD: 'Partagez vos étapes dans le bandeau de célébrations sous 1. Chronologie et plan de lecture pour encourager d’autres lecteurs. Désactivé tant que vous ne choisissez pas de l’activer.',
      cOpt: 'Partager mes étapes avec la communauté', cName: 'Nom affiché (2 à 24 lettres, chiffres, espaces, _ . -)', cPrev: 'Aperçu', cSave: 'Enregistrer',
      cSaved: 'Enregistré.', cOff: 'Le partage avec la communauté est désactivé.', cRemoved: ' Les étapes que vous aviez partagées ont été retirées.',
      eLen: 'Choisissez un nom affiché de 2 à 24 caractères.', eChars: 'Utilisez uniquement des lettres, chiffres, espaces et _ . - dans votre nom affiché.', eBad: 'Veuillez choisir un autre nom affiché.',
      cPriv: 'Seuls votre nom affiché et l’étape apparaissent. Votre adresse e-mail n’est jamais partagée, et cette option est distincte des mises à jour par e-mail. Vous pouvez la désactiver à tout moment.',
      cNeed: 'Le partage nécessite Synchroniser le progrès afin que chaque étape soit liée à votre compte. Votre choix est enregistré ici et vos étapes apparaîtront dès votre connexion.',
      cSync: 'Synchroniser le progrès', cSigned: function (n) { return 'Connecté : vos nouvelles étapes seront partagées sous le nom ' + n + '.'; },
      syncLink: 'Partage communautaire : célébrez vos étapes sur la Chronologie →',
      back: 'Retour à 1. Chronologie et plan de lecture →',
      rRegion: 'Reprendre et faits marquants',
      rActive: function (n, c, era) { return (n > 0 ? 'Jour ' + n + ' · ' : '') + 'Plus que ' + c + ' chapitre' + (c === 1 ? '' : 's') + ' pour terminer ' + era; },
      rCont: function (era) { return 'Continuer ' + era; },
      rNew: 'Commencez votre parcours chronologique à la période 1', rStart: function (ref) { return 'Commencer ' + ref; },
      rDone: 'Vous avez terminé toutes les lectures suivies 🎉', rRevisit: 'Revoir la Chronologie',
      pillStreak: function (n) { return '🔥 ' + n + (n === 1 ? ' jour' : ' jours') + ' de suite'; }, pillStart: '🔥 Lancer une série', viewAll: 'Voir tout le progrès →',
      eraName: function (era) { return era.badge; },
      eraFull: function (era) { return era.badge + ' : ' + era.shortTitle; },
      nNew: 'Bienvenue ! Marquez votre premier chapitre ou bloc de lecture comme terminé pour lancer votre série.',
      nToday: function (n) { return '🔥 Jour ' + n + '. Vous avez étudié aujourd’hui. Revenez demain pour poursuivre votre série.'; },
      nYest: function (n) { return 'Continuez sur votre lancée : étudiez aujourd’hui pour atteindre ' + (n + 1) + ' jours.'; },
      nGrace: function (n) { return 'Votre jour de repos a couvert hier. Étudiez aujourd’hui pour garder votre série de ' + n + ' jours.'; },
      nGap: 'Ravi de vous revoir ! Chaque reprise compte. Reprenez là où vous vous êtes arrêté.',
      nFresh: 'Ravi de vous revoir ! Une nouvelle série commence aujourd’hui. Poursuivez demain.',
      stripLabel: 'Célébrations de la communauté', pause: 'Pause', play: 'Lire', next: 'Suivant', hide: 'Masquer',
      mStreak: function (n, v) { return '👏 ' + n + ' a atteint une série de ' + v + ' jours 🙏🥳'; },
      mBlock: function (n, ref) { return 'Bravo 🥳 ' + n + ' pour avoir terminé ' + ref; },
      mEra: function (n, era) { return '🎉 ' + n + ' a terminé ' + era + ' 🙏'; },
      mBadge: function (n, b) { return '🏅 ' + n + ' a obtenu le badge ' + b + ' 🥳'; },
      mAudio: function (n, bk) { return '🎧 ' + n + ' a écouté tout ' + bk + ' 🙏'; },
      pulse: function (m, r) {
        if (m > 0 && r > 0) return '🙏 Cette semaine : ' + m + ' étape' + (m === 1 ? '' : 's') + ' célébrée' + (m === 1 ? '' : 's') + ' et ' + r + ' lecteur' + (r === 1 ? '' : 's') + ' en étude sur Theology Timeline Studio';
        if (r > 0) return '🙏 ' + r + ' lecteur' + (r === 1 ? '' : 's') + ' ont étudié sur Theology Timeline Studio cette semaine. Chaque chapitre compte.';
        if (m > 0) return '🙏 ' + m + ' étape' + (m === 1 ? '' : 's') + ' célébrée' + (m === 1 ? '' : 's') + ' par la communauté cette semaine';
        return '';
      },
      encourage: '🙏 Chaque chapitre compte. Avancez à votre rythme et célébrez chaque étape dans les Écritures.',
      invite: '🥳 Partagez vos progrès pour montrer notre communauté qui grandit dans la Parole.', inviteBtn: 'Ajouter votre nom',
      badgeNames: {
        'first-chapter': ['Premier chapitre', 'Vous avez marqué votre premier chapitre ou bloc de lecture comme terminé.'],
        'book-complete': ['Livre terminé', 'Vous avez terminé tous les blocs de lecture d’un livre.'],
        'first-era': ['Première période terminée', 'Vous avez terminé toutes les lectures suivies d’une période.'],
        'halfway': ['Mi-parcours', 'Vous avez terminé la période 5, le retour d’exil.'],
        'creation-revelation': ['De la Création à l’Apocalypse', 'Vous avez terminé les huit périodes et le pont de 400 ans.'],
        'streak-3': ['Rythme de 3 jours', 'Vous avez étudié 3 jours de suite.'],
        'streak-7': ['Régularité de 7 jours', 'Vous avez maintenu une série de 7 jours.'],
        'streak-30': ['Fidélité de 30 jours', 'Vous avez maintenu une série de 30 jours.'],
        'chapters-100': ['100 chapitres', 'Vous avez terminé 100 chapitres des Écritures.'],
        'early-bird': ['Lève-tôt', 'Vous avez étudié avant 8 h du matin.'],
        'audio-listener': ['Auditeur attentif', 'Vous avez écouté une piste complète ou 10 minutes d’audio.'],
        'quiz-scholar': ['Érudit des quiz', 'Vous avez répondu à 10 questions de vérification.'],
        'word-seeker': ['Explorateur de mots', 'Vous avez exploré 10 études de mots clés sur 3 périodes ou plus.'],
        'bilingual': ['Explorateur bilingue', 'Vous avez étudié dans plusieurs éditions linguistiques du site.']
      }
    }
  }[LANG];"""

FR_W2_T = """        backTo: function (e, r) { return 'Volver a ' + e + ': ' + r + ' →'; }
      },
      fr: {
        rhythmT: 'Rythme hebdomadaire', rhythmD: 'Choisissez un objectif hebdomadaire adapté à votre emploi du temps. L’anneau se remplit au fil de vos jours d’étude cette semaine, du lundi au dimanche.',
        goalL: 'Objectif hebdomadaire', goal: function (n) { return n + ' jours'; }, ringSub: 'jours cette semaine',
        ringAria: function (c, g) { return c + ' sur ' + g + ' jours d’étude cette semaine'; },
        left: function (r) { return r === 1 ? 'Plus qu’un jour pour atteindre votre rythme hebdomadaire' : 'Plus que ' + r + ' jours pour atteindre votre rythme hebdomadaire'; },
        doneW: 'Rythme hebdomadaire atteint ! Bravo.', zero: 'Une nouvelle semaine commence. Étudiez aujourd’hui pour commencer à remplir votre anneau.',
        late: 'Chaque jour d’étude compte. Une nouvelle semaine commence lundi.',
        passT: 'Passeport des périodes', passD: 'Collectionnez un tampon pour chacune des 9 sections du parcours chronologique. Touchez un tampon pour ouvrir cette période dans la Chronologie.',
        stamped: 'Tamponné', completed: 'Terminé', prog: 'En cours', notStarted: 'Non commencé', stampedOn: function (d) { return 'Tamponné le ' + d; },
        stampAria: function (n, st) { return n + '. ' + st + '. Ouvrir cette période dans 1. Chronologie et plan de lecture.'; },
        certT: 'Certificat d’achèvement',
        certD: function (t) { return 'Terminez les ' + t + ' blocs de lecture pour débloquer un certificat imprimable.'; },
        certProg: function (d, t) { return d + ' sur ' + t + ' blocs terminés'; },
        certReady: 'Félicitations ! Vous avez terminé tous les blocs de lecture. Votre certificat est prêt à être imprimé ou téléchargé.',
        certName: 'Nom sur le certificat', certPh: 'Votre nom',
        certPrev: 'Voir l’aperçu du certificat', certPrint: 'Imprimer le certificat', certDl: 'Télécharger PNG', certView: 'Voir le certificat',
        sampleNote: function (t) { return 'Aperçu : le certificat complet est débloqué lorsque vous terminez les ' + t + ' blocs de lecture.'; },
        dlgT: 'Votre certificat', dlgSample: 'Aperçu', close: 'Fermer',
        cKick: 'THEOLOGY TIMELINE STUDIO', cTitle: 'Certificat d’achèvement', cThis: 'Nous certifions que',
        cDid: 'a terminé l’étude biblique chronologique de la Création à l’Apocalypse',
        cSub: function (t) { return t + ' blocs de lecture couvrant huit périodes et le pont de 400 ans'; },
        cDate: function (d) { return 'Terminé le ' + d; }, cDateL: 'Date', cSite: 'theologytimeline.com', cMark: 'APERÇU', cName: 'Votre nom',
        backStart: function (e) { return 'Commencer ' + e + ' →'; }, backCont: function (e) { return 'Continuer ' + e + ' →'; },
        backTo: function (e, r) { return 'Retour à ' + e + ' : ' + r + ' →'; }
      }
    }[LANG];"""

FR_SN_T = """      psJoined: function (n) { return 'Listo. Tus nuevos logros se compartirán como ' + n + '.'; }
    },
    fr: {
      retLine: 'Ravi de vous revoir. Votre progression est enregistrée sur cet appareil.',
      retCta: 'Synchronisez pour la sécuriser',
      dismiss: 'Fermer',
      rhythm: 'Vous prenez un bon rythme d’étude. Synchronisez votre progression pour garder vos lectures et badges en sécurité sur tous vos appareils.',
      retCard: 'Ravi de vous revoir. Votre progression et vos badges sont enregistrés sur cet appareil. Synchronisez pour les retrouver sur tous vos appareils.',
      setSync: 'Synchroniser',
      notNow: 'Pas maintenant',
      toastSync: 'Synchroniser',
      badgeUnlocked: function (n) { return '🏅 Badge ' + n + ' débloqué. Célébrez vos étapes avec d’autres lecteurs : synchronisez et ajoutez votre nom affiché.'; },
      badgeUnlockedSigned: function (n) { return '🏅 Badge ' + n + ' débloqué. Célébrez vos étapes avec d’autres lecteurs.'; },
      addName: 'Ajouter votre nom',
      psHead: 'Envie de voir vos étapes célébrées ? Choisissez un nom affiché',
      psSub: 'Facultatif. Seuls votre nom affiché et l’étape apparaissent dans le bandeau de l’onglet 1. Jamais votre e-mail.',
      psPh: 'Nom affiché (2 à 24 caractères)',
      psJoin: 'Rejoindre',
      psSkip: 'Passer',
      psJoined: function (n) { return 'C’est prêt. Vos nouvelles étapes seront partagées sous le nom ' + n + '.'; }
    }
  }[LANG];"""

def patch_eng(s):
    s = s.replace(
        "  var LANG = (document.documentElement.getAttribute('lang') || 'en').slice(0, 2) === 'es' ? 'es' : 'en';",
        "  var _l = (document.documentElement.getAttribute('lang') || 'en').slice(0, 2).toLowerCase(); var LANG = _l === 'es' ? 'es' : _l === 'pt' ? 'pt' : _l === 'fr' ? 'fr' : 'en';",
        1
    )
    s = s.replace("['en', 'es']", "['en', 'es', 'pt', 'fr']")
    s = s.replace("'bilingual': !!(E.langs.en && E.langs.es)", "'bilingual': Object.keys(E.langs).length >= 2")
    s = s.replace("LANG === 'es' ? 'es' : 'en-US'", "LANG === 'es' ? 'es' : LANG === 'pt' ? 'pt-BR' : LANG === 'fr' ? 'fr-FR' : 'en-US'")
    s = s.replace("LANG === 'es' ? 'TuNombre' : 'YourName'", "LANG === 'es' ? 'TuNombre' : LANG === 'pt' ? 'SeuNome' : LANG === 'fr' ? 'VotreNom' : 'YourName'")
    anchor = "        'bilingual': ['Explorador bilingüe', 'Estudiaste en el sitio en inglés y en el sitio en español.']\n      }\n    }\n  }[LANG];"
    assert anchor in s, 'fr_engagement eng anchor'
    return s.replace(anchor, "        'bilingual': ['Explorador bilingüe', 'Estudiaste en el sitio en inglés y en el sitio en español.']\n      }\n" + FR_ENG_T, 1)

def patch_w2(s):
    anchor = "        backTo: function (e, r) { return 'Volver a ' + e + ': ' + r + ' →'; }\n      }\n    }[LANG];"
    assert anchor in s, 'fr_engagement w2 anchor'
    s = s.replace(anchor, FR_W2_T, 1)
    s = s.replace("LANG === 'es' ? 'theology-timeline-certificado' : 'theology-timeline-certificate'",
                  "LANG === 'es' || LANG === 'pt' ? 'theology-timeline-certificado' : LANG === 'fr' ? 'theology-timeline-certificat' : 'theology-timeline-certificate'")
    return s

def patch_sn(s):
    s = s.replace(
        "  var LANG = (document.documentElement.getAttribute('lang') || 'en').slice(0, 2) === 'es' ? 'es' : 'en';",
        "  var _l = (document.documentElement.getAttribute('lang') || 'en').slice(0, 2).toLowerCase(); var LANG = _l === 'es' ? 'es' : _l === 'pt' ? 'pt' : _l === 'fr' ? 'fr' : 'en';",
        1
    )
    anchor = "      psJoined: function (n) { return 'Listo. Tus nuevos logros se compartirán como ' + n + '.'; }\n    }\n  }[LANG];"
    assert anchor in s, 'fr_engagement sn anchor'
    s = s.replace(anchor, FR_SN_T, 1)
    s = s.replace(
        "esc(LANG === 'es' ? 'Sesión iniciada. Elige un nombre visible arriba y toca Guardar para unirte a las celebraciones.' : 'Signed in. Choose a display name above and tap Save to join the celebrations.')",
        "esc(LANG === 'es' ? 'Sesión iniciada. Elige un nombre visible arriba y toca Guardar para unirte a las celebraciones.' : LANG === 'fr' ? 'Connecté. Choisissez un nom affiché ci-dessus puis touchez Enregistrer pour rejoindre les célébrations.' : 'Signed in. Choose a display name above and tap Save to join the celebrations.')"
    )
    s = s.replace(
        "(LANG === 'es' ? '🥳 Elige un nombre visible para unirte a las celebraciones.' : '🥳 Choose a display name to join the celebrations.')",
        "(LANG === 'es' ? '🥳 Elige un nombre visible para unirte a las celebraciones.' : LANG === 'fr' ? '🥳 Choisissez un nom affiché pour rejoindre les célébrations.' : '🥳 Choose a display name to join the celebrations.')"
    )
    s = s.replace("(LANG === 'es' ? 'Sincronizar' : 'Sync')", "(LANG === 'es' ? 'Sincronizar' : LANG === 'fr' ? 'Synchroniser' : 'Sync')")
    old_lang = "  var LANG = (document.documentElement.getAttribute('lang') || 'en').slice(0, 2) === 'es' ? 'es' : 'en';\n  var SUB = LANG === 'es' ? 'Rachas, insignias y tu ritmo de estudio' : 'Streaks, badges, and your study rhythm';"
    assert s.count(old_lang) == 1, 'fr_engagement compact subtitle'
    s = s.replace(old_lang, "  var _lc = (document.documentElement.getAttribute('lang') || 'en').slice(0, 2).toLowerCase(); var LANG = _lc === 'es' ? 'es' : _lc === 'pt' ? 'pt' : _lc === 'fr' ? 'fr' : 'en';\n  var SUB = LANG === 'es' ? 'Rachas, insignias y tu ritmo de estudio' : LANG === 'pt' ? 'Sequências, conquistas e seu ritmo de estudo' : LANG === 'fr' ? 'Séries, badges et votre rythme d’étude' : 'Streaks, badges, and your study rhythm';", 1)
    return s
