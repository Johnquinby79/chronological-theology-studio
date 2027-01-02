# Portuguese localization patches for engagement.js, engagement_w2.js, and sync_nudges.py.
# Applied ONLY when lang == 'pt', keeping live English and Spanish builds 100% byte-identical!

PT_ENG_T = """    },
    pt: {
      tab: '4. Progresso e conquistas', kicker: 'Seu ritmo de estudo · Sequências e conquistas', h2: 'Progresso e conquistas',
      intro: 'Sua sequência, seus dias de estudo e suas conquistas ficam salvos neste navegador e sincronizam entre seus dispositivos quando você usa Sincronizar progresso. Sem pressão e sem corrida: cada capítulo conta.',
      sCur: 'Sequência atual', sLong: 'Maior sequência', sTotal: 'Total de dias de estudo', sBuf: 'Dia de descanso',
      sCurSub: 'Dias de estudo seguidos. Você pode tirar um dia de descanso a cada 7 dias sem perder sua sequência.', sLongSub: 'Sua melhor marca até agora', sTotalSub: 'Dias com algum estudo', sBufVal: '1 dia',
      sBufSub: 'Um dia de descanso a cada 7 dias: faltar 1 dia não quebra sua sequência se você não usou um dia de descanso nos 7 dias anteriores. Faltar outro dia dentro desses 7 dias, ou faltar 2 dias seguidos, inicia uma nova.', restNow: 'Disponível agora', restNext: function (d) { return 'Próximo: ' + d; },
      day: 'dia', days: 'dias',
      def: 'Um dia de estudo conta quando você marca um capítulo ou bloco de leitura como concluído, ouve 2 minutos ou mais de áudio ou responde a uma pergunta da Verificação de Compreensão.',
      heat: 'Últimas 12 semanas', less: 'Menos', more: 'Mais', none: 'sem estudo ainda', tapHint: 'Toque ou passe o mouse em um dia para ver o que você estudou.',
      pB: function (n) { return n + ' bloco' + (n === 1 ? '' : 's') + ' de leitura'; },
      pC: function (n) { return n + ' capítulo' + (n === 1 ? '' : 's') + ' marcado' + (n === 1 ? '' : 's'); },
      pA: function (n) { return n + ' min de áudio'; },
      pQ: function (n) { return n + ' resposta' + (n === 1 ? '' : 's') + ' no teste'; },
      badges: 'Conquistas', gJourney: 'Jornada', gHabits: 'Hábitos', gTools: 'Ferramentas de estudo', locked: 'Bloqueada',
      wsProg: function (w, e) { return w + '/10 palavras · ' + e + '/3 eras'; },
      unlockedOn: function (d) { return 'Desbloqueada em ' + d; }, badgeHint: 'Toque em uma conquista desbloqueada para gerar um cartão compartilhável.',
      toast: function (n) { return '🏅 Conquista desbloqueada: ' + n; }, toastView: 'Ver',
      shareT: 'Compartilhe sua conquista', fmtL: 'Paisagem 1200x630 (X, Facebook)', fmtS: 'Quadrado 1080x1080', dl: 'Baixar PNG', close: 'Fechar', openImg: 'Abrir imagem',
      shareNote: 'O cartão é criado diretamente no seu navegador. Se o download não iniciar, escolha Abrir imagem e salve a partir de lá (no celular, pressione e segure a imagem).',
      cardKick: 'CONQUISTA DESBLOQUEADA', cardSub: 'Estudando a Bíblia em ordem cronológica', cardDate: function (d) { return 'Desbloqueada em ' + d; },
      cT: 'Celebrações da comunidade',
      cD: 'Compartilhe seus marcos na faixa de celebrações em 1. Linha do Tempo e Plano de Leitura para encorajar outras pessoas. Fica desativado até você escolher ativar.',
      cOpt: 'Compartilhar meus marcos com a comunidade', cName: 'Nome de exibição (2 a 24 letras, números, espaços, _ . -)', cPrev: 'Prévia', cSave: 'Salvar',
      cSaved: 'Salvo.', cOff: 'O compartilhamento na comunidade está desativado.', cRemoved: ' Os marcos que você compartilhou foram removidos.',
      eLen: 'Escolha um nome de exibição de 2 a 24 caracteres.', eChars: 'Use apenas letras, números, espaços e _ . - no seu nome de exibição.', eBad: 'Por favor, escolha outro nome de exibição.',
      cPriv: 'Apenas seu nome de exibição e o marco são exibidos. Seu e-mail nunca é compartilhado, e esta opção é separada das atualizações por e-mail. Você pode desativar quando quiser.',
      cNeed: 'Compartilhar exige Sincronizar progresso, para que cada marco fique vinculado à sua conta. Sua escolha fica salva aqui e os marcos começam a aparecer assim que você entrar.',
      cSync: 'Sincronizar progresso', cSigned: function (n) { return 'Conectado: novos marcos serão compartilhados como ' + n + '.'; },
      syncLink: 'Compartilhamento na comunidade: celebre seus marcos na Linha do Tempo →',
      back: 'Voltar para 1. Linha do Tempo e Plano de Leitura →',
      rRegion: 'Retomar e destaques',
      rActive: function (n, c, era) { return (n > 0 ? 'Dia ' + n + ' · ' : '') + 'Falta' + (c === 1 ? ' ' : 'm ') + c + ' capítulo' + (c === 1 ? '' : 's') + ' para concluir ' + era; },
      rCont: function (era) { return 'Continuar ' + era; },
      rBackPick: 'Que bom ter você de volta! Continue de onde parou', rBackFresh: 'Que bom ter você de volta! Nova sequência iniciada hoje',
      rPick: function (ref) { return 'Retomar em ' + ref; },
      rNew: 'Comece sua jornada cronológica na Era 1', rStart: function (ref) { return 'Começar ' + ref; },
      rDone: 'Você concluiu todas as leituras acompanhadas 🎉', rRevisit: 'Rever a Linha do Tempo',
      pillStreak: function (n) { return '🔥 ' + n + (n === 1 ? ' dia' : ' dias') + ' seguido' + (n === 1 ? '' : 's'); }, pillStart: '🔥 Iniciar sequência', viewAll: 'Ver todo o progresso →',
      eraName: function (era) { return era.badge; },
      eraFull: function (era) { return era.badge + ': ' + era.shortTitle; },
      nNew: 'Boas-vindas! Marque seu primeiro capítulo ou bloco de leitura como concluído para iniciar sua sequência.',
      nToday: function (n) { return '🔥 Dia ' + n + '. Você estudou hoje. Volte amanhã para manter sua sequência.'; },
      nYest: function (n) { return 'Continue firme: estude hoje para chegar a ' + (n + 1) + ' dias.'; },
      nGrace: function (n) { return 'Seu dia de descanso cobriu ontem. Estude hoje para manter sua sequência de ' + n + ' dias.'; },
      nGap: 'Que bom ter você de volta! Todo recomeço vale. Continue de onde parou.',
      nFresh: 'Que bom ter você de volta! Uma nova sequência começou hoje. Continue amanhã.',
      stripLabel: 'Celebrações da comunidade', pause: 'Pausar', play: 'Reproduzir', next: 'Próximo', hide: 'Ocultar',
      mStreak: function (n, v) { return '👏 ' + n + ' alcançou uma sequência de ' + v + ' dias 🙏🥳'; },
      mBlock: function (n, ref) { return 'Parabéns 🥳 ' + n + ' por concluir ' + ref; },
      mEra: function (n, era) { return '🎉 ' + n + ' concluiu ' + era + ' 🙏'; },
      mBadge: function (n, b) { return '🏅 ' + n + ' ganhou a conquista ' + b + ' 🥳'; },
      mAudio: function (n, bk) { return '🎧 ' + n + ' ouviu ' + bk + ' por completo 🙏'; },
      pulse: function (m, r) {
        if (m > 0 && r > 0) return '🙏 Nesta semana: ' + m + ' marco' + (m === 1 ? '' : 's') + ' celebrado' + (m === 1 ? '' : 's') + ' e ' + r + ' leitor' + (r === 1 ? '' : 'es') + ' estudando no Theology Timeline Studio';
        if (r > 0) return '🙏 ' + r + ' leitor' + (r === 1 ? '' : 'es') + ' estudaram no Theology Timeline Studio nesta semana. Cada capítulo conta.';
        if (m > 0) return '🙏 ' + m + ' marco' + (m === 1 ? '' : 's') + ' celebrado' + (m === 1 ? '' : 's') + ' pela comunidade nesta semana';
        return '';
      },
      encourage: '🙏 Cada capítulo conta. Leia no seu ritmo e celebre cada passo pelas Escrituras.',
      invite: '🥳 Compartilhe seu progresso para mostrar nossa comunidade crescendo na Palavra.', inviteBtn: 'Adicionar seu nome',
      badgeNames: {
        'first-chapter': ['Primeiro capítulo', 'Marcou seu primeiro capítulo ou bloco de leitura como concluído.'],
        'book-complete': ['Livro completo', 'Concluiu todos os blocos de leitura de um livro.'],
        'first-era': ['Primeira era completa', 'Concluiu todas as leituras acompanhadas de uma era.'],
        'halfway': ['Metade da história', 'Concluiu a Era 5, o retorno do exílio.'],
        'creation-revelation': ['Da Criação ao Apocalipse', 'Concluiu todas as oito eras e a Ponte de 400 anos.'],
        'streak-3': ['Ritmo de 3 dias', 'Estudou 3 dias seguidos.'],
        'streak-7': ['Constância de 7 dias', 'Manteve uma sequência de 7 dias.'],
        'streak-30': ['Fidelidade de 30 dias', 'Manteve uma sequência de 30 dias.'],
        'chapters-100': ['100 capítulos', 'Concluiu 100 capítulos da Escritura.'],
        'early-bird': ['Madrugador', 'Estudou antes das 8h da manhã.'],
        'audio-listener': ['Ouvinte', 'Ouviu uma faixa completa ou 10 minutos de áudio.'],
        'quiz-scholar': ['Estudioso dos testes', 'Respondeu 10 perguntas da Verificação de Compreensão.'],
        'word-seeker': ['Explorador de palavras', 'Explorou 10 Estudos de Palavras-Chave em 3 ou mais eras.'],
        'bilingual': ['Explorador multilíngue', 'Estudou em mais de um idioma no Theology Timeline Studio.']
      }
    }
  }[LANG];"""

PT_W2_T = """        backTo: function (e, r) { return 'Volver a ' + e + ': ' + r + ' →'; }
      },
      pt: {
        rhythmT: 'Ritmo semanal', rhythmD: 'Escolha uma meta semanal que combine com sua rotina. O anel preenche conforme você estuda nesta semana, de segunda a domingo.',
        goalL: 'Meta semanal', goal: function (n) { return n + ' dias'; }, ringSub: 'dias nesta semana',
        ringAria: function (c, g) { return c + ' de ' + g + ' dias de estudo nesta semana'; },
        left: function (r) { return r === 1 ? 'Falta 1 dia para cumprir seu ritmo semanal' : 'Faltam ' + r + ' dias para cumprir seu ritmo semanal'; },
        doneW: 'Ritmo semanal concluído! Muito bem.', zero: 'Uma nova semana. Estude hoje para começar a preencher seu anel.',
        late: 'Cada dia de estudo conta. Uma nova semana começa na segunda-feira.',
        passT: 'Passaporte das Eras', passD: 'Colecione um carimbo para cada uma das 9 seções da jornada cronológica. Toque em um carimbo para abrir essa era na Linha do Tempo.',
        stamped: 'Carimbado', completed: 'Concluído', prog: 'Em andamento', notStarted: 'Não iniciado', stampedOn: function (d) { return 'Carimbado em ' + d; },
        stampAria: function (n, st) { return n + '. ' + st + '. Abrir esta era em 1. Linha do Tempo e Plano de Leitura.'; },
        certT: 'Certificado de Conclusão',
        certD: function (t) { return 'Conclua todos os ' + t + ' blocos de leitura para desbloquear um certificado imprimível.'; },
        certProg: function (d, t) { return d + ' de ' + t + ' blocos concluídos'; },
        certReady: 'Parabéns! Você concluiu todos os blocos de leitura. Seu certificado está pronto para imprimir ou baixar.',
        certName: 'Nome no certificado', certPh: 'Seu nome',
        certPrev: 'Ver modelo do certificado', certPrint: 'Imprimir certificado', certDl: 'Baixar PNG', certView: 'Ver certificado',
        sampleNote: function (t) { return 'Prévia de modelo: o certificado completo é desbloqueado quando você conclui todos os ' + t + ' blocos de leitura.'; },
        dlgT: 'Seu certificado', dlgSample: 'Prévia de modelo', close: 'Fechar',
        cKick: 'THEOLOGY TIMELINE STUDIO', cTitle: 'Certificado de Conclusão', cThis: 'Certificamos que',
        cDid: 'concluiu o Estudo Bíblico Cronológico da Criação ao Apocalipse',
        cSub: function (t) { return t + ' blocos de leitura ao longo de oito eras e da Ponte de 400 anos'; },
        cDate: function (d) { return 'Concluído em ' + d; }, cDateL: 'Data', cSite: 'theologytimeline.com', cMark: 'PRÉVIA', cName: 'Seu nome',
        backStart: function (e) { return 'Começar ' + e + ' →'; }, backCont: function (e) { return 'Continuar ' + e + ' →'; },
        backTo: function (e, r) { return 'Voltar para ' + e + ': ' + r + ' →'; }
      }
    }[LANG];"""

PT_SN_T = """      psJoined: function (n) { return 'Listo. Tus nuevos logros se compartirán como ' + n + '.'; }
    },
    pt: {
      retLine: 'Que bom ter você de volta. Seu progresso fica salvo neste dispositivo.',
      retCta: 'Sincronize para mantê-lo seguro',
      dismiss: 'Fechar',
      rhythm: 'Você está criando um bom ritmo de estudo. Sincronize seu progresso para que suas leituras e conquistas fiquem seguras em todos os dispositivos.',
      retCard: 'Que bom ver você de volta. Seu progresso e suas conquistas ficam salvos neste dispositivo. Sincronize para protegê-los em todos os dispositivos.',
      setSync: 'Sincronizar',
      notNow: 'Agora não',
      toastSync: 'Sincronizar',
      badgeUnlocked: function (n) { return '🏅 Conquista ' + n + ' desbloqueada. Celebre seus marcos com outros leitores: sincronize e adicione seu nome de exibição.'; },
      badgeUnlockedSigned: function (n) { return '🏅 Conquista ' + n + ' desbloqueada. Celebre seus marcos com outros leitores.'; },
      addName: 'Adicionar seu nome',
      psHead: 'Quer ver seus marcos celebrados? Escolha um nome de exibição',
      psSub: 'Opcional. Apenas seu nome de exibição e o marco aparecem na faixa de celebrações da aba 1. Nunca o seu e-mail.',
      psPh: 'Nome de exibição (2 a 24 caracteres)',
      psJoin: 'Participar',
      psSkip: 'Pular',
      psJoined: function (n) { return 'Pronto. Seus novos marcos serão compartilhados como ' + n + '.'; }
    }
  }[LANG];"""

def patch_eng(s):
    s = s.replace(
        "  var LANG = (document.documentElement.getAttribute('lang') || 'en').slice(0, 2) === 'es' ? 'es' : 'en';",
        "  var _l = (document.documentElement.getAttribute('lang') || 'en').slice(0, 2).toLowerCase(); var LANG = _l === 'es' ? 'es' : _l === 'pt' ? 'pt' : 'en';",
        1
    )
    s = s.replace("['en', 'es']", "['en', 'es', 'pt']")
    s = s.replace("'bilingual': !!(E.langs.en && E.langs.es)", "'bilingual': Object.keys(E.langs).length >= 2")
    s = s.replace("LANG === 'es' ? 'es' : 'en-US'", "LANG === 'es' ? 'es' : LANG === 'pt' ? 'pt-BR' : 'en-US'")
    s = s.replace("LANG === 'es' ? 'TuNombre' : 'YourName'", "LANG === 'es' ? 'TuNombre' : LANG === 'pt' ? 'SeuNome' : 'YourName'")
    anchor = "        'bilingual': ['Explorador bilingüe', 'Estudiaste en el sitio en inglés y en el sitio en español.']\n      }\n    }\n  }[LANG];"
    assert anchor in s, 'pt_engagement eng anchor'
    return s.replace(anchor, "        'bilingual': ['Explorador bilingüe', 'Estudiaste en el sitio en inglés y en el sitio en español.']\n      }\n" + PT_ENG_T, 1)

def patch_w2(s):
    anchor = "        backTo: function (e, r) { return 'Volver a ' + e + ': ' + r + ' →'; }\n      }\n    }[LANG];"
    assert anchor in s, 'pt_engagement w2 anchor'
    s = s.replace(anchor, PT_W2_T, 1)
    s = s.replace("LANG === 'es' ? 'theology-timeline-certificado' : 'theology-timeline-certificate'",
                  "LANG === 'es' || LANG === 'pt' ? 'theology-timeline-certificado' : 'theology-timeline-certificate'")
    return s

def patch_sn(s):
    s = s.replace(
        "  var LANG = (document.documentElement.getAttribute('lang') || 'en').slice(0, 2) === 'es' ? 'es' : 'en';",
        "  var _l = (document.documentElement.getAttribute('lang') || 'en').slice(0, 2).toLowerCase(); var LANG = _l === 'es' ? 'es' : _l === 'pt' ? 'pt' : 'en';",
        1
    )
    anchor = "      psJoined: function (n) { return 'Listo. Tus nuevos logros se compartirán como ' + n + '.'; }\n    }\n  }[LANG];"
    assert anchor in s, 'pt_engagement sn anchor'
    s = s.replace(anchor, PT_SN_T, 1)
    s = s.replace(
        "esc(LANG === 'es' ? 'Sesión iniciada. Elige un nombre visible arriba y toca Guardar para unirte a las celebraciones.' : 'Signed in. Choose a display name above and tap Save to join the celebrations.')",
        "esc(LANG === 'es' ? 'Sesión iniciada. Elige un nombre visible arriba y toca Guardar para unirte a las celebraciones.' : LANG === 'pt' ? 'Conectado. Escolha um nome de exibição acima e toque em Salvar para participar das celebrações.' : 'Signed in. Choose a display name above and tap Save to join the celebrations.')"
    )
    s = s.replace(
        "(LANG === 'es' ? '🥳 Elige un nombre visible para unirte a las celebraciones.' : '🥳 Choose a display name to join the celebrations.')",
        "(LANG === 'es' ? '🥳 Elige un nombre visible para unirte a las celebraciones.' : LANG === 'pt' ? '🥳 Escolha um nome de exibição para participar das celebrações.' : '🥳 Choose a display name to join the celebrations.')"
    )
    s = s.replace("(LANG === 'es' ? 'Sincronizar' : 'Sync')", "(LANG === 'es' || LANG === 'pt' ? 'Sincronizar' : 'Sync')")
    # Compact Tab 4 header subtitle (tools/sync_nudges.py COMPACT_JS): its own LANG only knew en/es.
    old_lang = "  var LANG = (document.documentElement.getAttribute('lang') || 'en').slice(0, 2) === 'es' ? 'es' : 'en';\n  var SUB = LANG === 'es' ? 'Rachas, insignias y tu ritmo de estudio' : 'Streaks, badges, and your study rhythm';"
    assert s.count(old_lang) == 1, 'pt_engagement compact subtitle'
    s = s.replace(old_lang, "  var _lc = (document.documentElement.getAttribute('lang') || 'en').slice(0, 2).toLowerCase(); var LANG = _lc === 'es' ? 'es' : _lc === 'pt' ? 'pt' : 'en';\n  var SUB = LANG === 'es' ? 'Rachas, insignias y tu ritmo de estudio' : LANG === 'pt' ? 'Sequências, conquistas e seu ritmo de estudo' : 'Streaks, badges, and your study rhythm';", 1)
    return s
