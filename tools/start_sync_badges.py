# Start Here: "Save and sync your progress" and "Track your journey" section (staging only, 2026-12-18; John [pt540u] "Yes, draft this up").
# Placed on the Start Here tab right above the "Ready to start?" block (#startBottomCta), in English and Spanish.
# START_SYNC_BADGES_LIVE = False in tools/build_preview.py: /preview/ and /preview/es/ only; a --live build is unchanged. TTS_NO_START_SYNC_BADGES=1: staging without it.

T = {
  'en': {
    'h': 'Save your progress and track your journey',
    'syncH': 'Why sync your progress?',
    'syncP1': 'Your reading progress already saves automatically in this browser, with no account needed.',
    'syncP2': 'Adding your email address is an optional safety net. It backs up your progress and lets you pick up where you left off on your phone, tablet, or computer. You sign in with a one-tap link sent to your email, so there is no password to remember. Your email is used only to sign you in and sync your progress, unless you choose to receive occasional updates.',
    'syncBtn': 'Set up Sync progress',
    'trackH': 'Track your journey: progress, streaks &amp; badges',
    'trackP': 'The <strong>4. Progress &amp; Badges</strong> tab keeps a record of your study as you go:',
    'items': [
      '<strong>Reading streaks</strong> that count the days you study',
      '<strong>9 Era Passport stamps</strong>, one for each section of the journey',
      '<strong>14 study badges</strong>, each with a card you can share',
      'A <strong>12-week study heatmap</strong> of your recent study days',
      'A printable <strong>Completion Certificate</strong> when you finish every reading block',
    ],
    'trackBtn': 'Open Progress &amp; Badges',
  },
  'es': {
    'h': 'Guarda tu progreso y sigue tu recorrido',
    'syncH': '¿Por qué sincronizar tu progreso?',
    'syncP1': 'Tu progreso de lectura ya se guarda automáticamente en este navegador, sin necesidad de crear una cuenta.',
    'syncP2': 'Agregar tu correo electrónico es una protección opcional. Guarda una copia de tu progreso y te permite continuar donde lo dejaste en tu teléfono, tableta o computadora. Inicias sesión con un enlace de un solo toque que llega a tu correo, así que no hay contraseña que recordar. Tu correo solo se usa para iniciar tu sesión y sincronizar tu progreso, a menos que elijas recibir novedades ocasionales.',
    'syncBtn': 'Sincronizar progreso',
    'trackH': 'Sigue tu recorrido: progreso, rachas e insignias',
    'trackP': 'La pestaña <strong>4. Progreso y logros</strong> lleva el registro de tu estudio a medida que avanzas:',
    'items': [
      '<strong>Rachas de lectura</strong> que cuentan los días que estudias',
      '<strong>9 sellos del Pasaporte de eras</strong>, uno por cada sección del recorrido',
      '<strong>14 insignias de estudio</strong>, cada una con una tarjeta para compartir',
      'Un <strong>mapa de las últimas 12 semanas</strong> con tus días de estudio recientes',
      'Un <strong>Certificado de finalización</strong> para imprimir cuando termines todos los bloques de lectura',
    ],
    'trackBtn': 'Abrir Progreso y logros',
  },
  'pt': {
    'h': 'Salve seu progresso e acompanhe sua jornada',
    'syncH': 'Por que sincronizar seu progresso?',
    'syncP1': 'Seu progresso de leitura já é salvo automaticamente neste navegador, sem precisar criar uma conta.',
    'syncP2': 'Adicionar seu e-mail é uma proteção opcional. Ele faz backup do seu progresso e permite continuar de onde você parou no celular, tablet ou computador. Você entra com um link de um toque enviado para o seu e-mail, sem senha para lembrar. Seu e-mail é usado apenas para fazer login e sincronizar seu progresso, a menos que você escolha receber novidades ocasionais.',
    'syncBtn': 'Sincronizar progresso',
    'trackH': 'Acompanhe sua jornada: progresso, sequências e conquistas',
    'trackP': 'A aba <strong>4. Progresso e conquistas</strong> registra seu estudo à medida que você avança:',
    'items': [
      '<strong>Sequências de leitura</strong> que contam os dias em que você estuda',
      '<strong>9 carimbos do Passaporte das Eras</strong>, um para cada seção da jornada',
      '<strong>14 conquistas de estudo</strong>, cada uma com um cartão para compartilhar',
      'Um <strong>mapa de calor de 12 semanas</strong> com seus dias recentes de estudo',
      'Um <strong>Certificado de Conclusão</strong> para imprimir quando terminar todos os blocos de leitura',
    ],
    'trackBtn': 'Abrir Progresso e conquistas',
  },
  'fr': {
    'h': 'Enregistrez votre progression et suivez votre parcours',
    'syncH': 'Pourquoi synchroniser votre progression ?',
    'syncP1': 'Votre progression de lecture est déjà enregistrée automatiquement dans ce navigateur, sans créer de compte.',
    'syncP2': 'Ajouter votre adresse e-mail est une sauvegarde facultative. Elle protège votre progression et vous permet de reprendre là où vous vous êtes arrêté sur téléphone, tablette ou ordinateur. Vous vous connectez avec un lien en un clic envoyé par e-mail, sans mot de passe à retenir. Votre e-mail sert uniquement à vous connecter et à synchroniser votre progression, sauf si vous choisissez de recevoir des nouvelles occasionnelles.',
    'syncBtn': 'Synchroniser le progrès',
    'trackH': 'Suivez votre parcours : progrès, séries et badges',
    'trackP': 'L’onglet <strong>4. Progrès et badges</strong> enregistre votre étude au fil de votre lecture :',
    'items': [
      '<strong>Des séries de lecture</strong> qui comptent vos jours d’étude (avec 1 jour de repos tous les 7 jours, pour qu’une journée manquée ne brise pas votre série)',
      '<strong>Un rythme hebdomadaire</strong> (3, 5 ou 7 jours par semaine) qui se remplit à mesure que vous étudiez',
      '<strong>14 badges</strong> pour vos étapes de lecture, vos études de mots clés, l’audio et les quiz, avec des cartes à partager',
      '<strong>Un passeport des périodes</strong> avec un tampon pour chacune des 9 périodes chronologiques',
      '<strong>Une carte des 12 dernières semaines</strong> montrant vos jours d’étude récents',
      '<strong>Un certificat d’achèvement</strong> imprimable lorsque vous terminez tous les blocs de lecture',
    ],
    'trackBtn': 'Ouvrir Progrès et badges',
  },
}

SYNC_ICON = ('<svg aria-hidden="true" focusable="false" viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">'
             '<path d="M21 12a9 9 0 0 1-15.5 6.2L3 16"/><path d="M3 21v-5h5"/><path d="M3 12a9 9 0 0 1 15.5-6.2L21 8"/><path d="M21 3v5h-5"/></svg>')

CSS = '''<style id="ssbCss">
    /* Start Here sync and badges section (tools/start_sync_badges.py) */
    .ssb { }
    .ssb-head { text-align: center; }
    .ssb-grid { display: grid; gap: 1rem; margin-top: 1.1rem; }
    @media (min-width: 768px) { .ssb-grid { grid-template-columns: 1fr 1fr; gap: 1.25rem; } }
    .ssb-card { display: flex; flex-direction: column; border-radius: 0.75rem; border: 1px solid #e7e5e4; background: #fafaf9; padding: 1.1rem 1.15rem; }
    .ssb-card h4 { display: flex; align-items: center; gap: 0.5rem; margin: 0; font-size: 1rem; font-weight: 600; color: #1c1917; }
    .ssb-ic { display: inline-flex; align-items: center; justify-content: center; width: 2rem; height: 2rem; border-radius: 9999px; background: #fff7ed; border: 1px solid #fed7aa; font-size: 1rem; line-height: 1; flex: none; }
    .ssb-card p { margin: 0.6rem 0 0; font-size: 0.875rem; line-height: 1.6; color: #44403c; }
    .ssb-list { list-style: none; margin: 0.6rem 0 0; padding: 0; display: grid; gap: 0.4rem; }
    .ssb-list li { position: relative; padding-left: 1.35rem; font-size: 0.875rem; line-height: 1.5; color: #44403c; }
    .ssb-list li::before { content: ""; position: absolute; left: 0.15rem; top: 0.45rem; width: 0.5rem; height: 0.5rem; border-radius: 9999px; background: #f59e0b; }
    .ssb-actions { margin-top: auto; padding-top: 1rem; }
    .ssb-btn { display: inline-flex; align-items: center; justify-content: center; gap: 0.45rem; box-sizing: border-box; min-height: 44px; padding: 0.6rem 1.1rem; border-radius: 0.75rem; font-size: 0.9rem; font-weight: 700; line-height: 1.25; cursor: pointer; text-align: center; }
    .ssb-btn-sync { border: 1.5px solid #b45309; background: #fff7ed; color: #7c2d12; }
    .ssb-btn-sync:hover { background: #ffedd5; }
    .ssb-btn-track { width: 100%; }
    @media (min-width: 480px) { .ssb-btn-track { width: auto; } .ssb-btn-sync { } }
    .ssb-btn:focus-visible { outline: 3px solid #1c1917; outline-offset: 2px; }
    @media (prefers-color-scheme: dark) {
      .ssb-card { background: #262220; border-color: #514c48; }
      .ssb-card h4 { color: #dbd8d4; }
      .ssb-card p, .ssb-list li { color: #c8c3bc; }
      .ssb-ic { background: #3a2a1a; border-color: #92400e; }
      .ssb-btn-sync { background: #3a2a1a; border-color: #d97706; color: #fdba74; }
      .ssb-btn-sync:hover { background: #4a3520; }
      .ssb-btn:focus-visible { outline-color: #fbbf24; }
    }
  </style>
'''

def section(lang):
    t = T[lang]
    items = '\n'.join('            <li>%s</li>' % i for i in t['items'])
    return ('      <section class="ssb rounded-2xl border border-stone-200 bg-white p-6 shadow-sm" id="ssbSection" aria-labelledby="ssbH">\n'
            '        <div class="ssb-head">\n'
            '          <h3 class="font-serif-display text-xl font-semibold text-stone-900" id="ssbH">%s</h3>\n'
            '        </div>\n'
            '        <div class="ssb-grid">\n'
            '          <div class="ssb-card" id="ssbSyncCard">\n'
            '            <h4><span class="ssb-ic" aria-hidden="true">%s</span>%s</h4>\n'
            '            <p>%s</p>\n'
            '            <p>%s</p>\n'
            '            <div class="ssb-actions"><button type="button" id="ssbSyncBtn" class="ssb-btn ssb-btn-sync" data-cts-sync aria-haspopup="dialog">%s%s</button></div>\n'
            '          </div>\n'
            '          <div class="ssb-card" id="ssbTrackCard">\n'
            '            <h4><span class="ssb-ic" aria-hidden="true">&#127941;</span>%s</h4>\n'
            '            <p>%s</p>\n'
            '            <ul class="ssb-list">\n%s\n            </ul>\n'
            '            <div class="ssb-actions"><button type="button" id="ssbProgressBtn" class="guide-jump-btn tts-cta-btn ssb-btn ssb-btn-track" data-goto-tab="progress">%s <span aria-hidden="true">&rarr;</span></button></div>\n'
            '          </div>\n'
            '        </div>\n'
            '      </section>\n\n') % (t['h'], SYNC_ICON, t['syncH'], t['syncP1'], t['syncP2'], SYNC_ICON, t['syncBtn'], t['trackH'], t['trackP'], items, t['trackBtn'])

def apply(s, lang="en"):
    assert 'id="ssbSection"' not in s, 'start sync badges section already applied'
    assert s.count('id="startBottomCta"') == 1, ('startBottomCta', s.count('id="startBottomCta"'))
    i = s.index('id="startBottomCta"')
    j = s.rindex('\n', 0, i) + 1  # start of the line holding the "Ready to start?" block
    s = s[:j] + section(lang) + s[j:]
    assert s.count('</head>') == 1
    return s.replace('</head>', CSS + '</head>', 1)
