# Era 8 Key Word Studies pool (Greek, Berean GNT). Verification log: docs/verification/era-8-wordstudies-log.md
# Of the two cards already on the page, Martys and Kainos are kept and re-verified, and their unsourced claims are cut;
# Apokalypsis is moved here from the Era 5 pool, since the word occurs in Revelation 1:1.
def S(text, refs, **kw): return ('says', text, refs, kw)
def Z(text, refs, **kw): return ('silent', text, refs, kw)
def TN(text, refs, w=None, nlt=None, **kw):
    d = dict(kw); d['w'] = w or {}; d['nlt'] = nlt or []; return ('tn', text, refs, d)
WORDS = [
{ 'id': 'w01', 'block': 'e8-1', 'term': 'Apokalypsis (“revelation”)', 'lemma': 'ἀποκάλυψις', 'sn': ['G602'], 'hebref': 'Revelation 1:1', 'compare': 'Revelation 1:1', 'nlt': 'This is a revelation from Jesus Christ',
  'alt_rx': r'revelation', 'witnesses': ['KJV', 'ASV', 'YLT', 'BSB'],
  'lex': 'Strong’s G602 (apokálypsis): “disclosure”; “from G601 (ἀποκαλύπτω)”',
  'lines': [
    S('It is the first word of the book in Greek: “This is the revelation of Jesus Christ, which God gave Him to show His servants what must soon come to pass.”', ['Revelation 1:1']),
    S('Paul uses the same noun for how he received the gospel: “I received it by revelation from Jesus Christ.”', ['Galatians 1:12']),
    TN('In Revelation 1:1 KJV and ASV read “The Revelation of Jesus Christ,” BSB “the revelation of Jesus Christ,” and YLT “A revelation of Jesus Christ.” The NLT reads “a revelation from Jesus Christ.”', ['Revelation 1:1'],
       w={'KJV': ('Revelation 1:1', 'The Revelation of Jesus Christ'), 'BSB': ('Revelation 1:1', 'the revelation of Jesus Christ'), 'YLT': ('Revelation 1:1', 'A revelation of Jesus Christ')}, nlt=[('Revelation 1:1', 'a revelation from Jesus Christ')]),
  ]},
{ 'id': 'w02', 'block': 'e8-1', 'term': 'Martys (“witness”)', 'lemma': 'μάρτυς', 'sn': ['G3144'], 'hebref': 'Revelation 2:13', 'compare': 'Revelation 2:13', 'nlt': 'my faithful witness',
  'alt_rx': r'witness|martyr', 'witnesses': ['KJV', 'ASV', 'YLT', 'BSB'],
  'lex': 'Strong’s G3144 (mártys): “a witness (literally (judicially) or figuratively (genitive case)); by analogy, a “martyr””',
  'lines': [
    S('The word is a courtroom term in Matthew 18:16: “every matter may be established by the testimony of two or three witnesses.”', ['Matthew 18:16']),
    S('Revelation calls Jesus “the faithful witness” (1:5) and “the faithful and true Witness” (3:14).', ['Revelation 1:5', 'Revelation 3:14']),
    S('In Revelation 2:13 the same title is given to Antipas, “My faithful witness Antipas, who was killed among you.”', ['Revelation 2:13']),
    TN('In Revelation 2:13 KJV reads “my faithful martyr,” and YLT and BSB read “my faithful witness.” The NLT reads “my faithful witness, was martyred.”', ['Revelation 2:13'],
       w={'KJV': ('Revelation 2:13', 'my faithful martyr'), 'YLT': ('Revelation 2:13', 'my faithful witness'), 'BSB': ('Revelation 2:13', 'My faithful witness')}, nlt=[('Revelation 2:13', 'my faithful witness, was martyred')]),
  ]},
{ 'id': 'w03', 'block': 'e8-1', 'term': 'Alpha and Omega', 'lemma': 'Ἄλφα · Ὦ', 'sn': ['G1', 'G5598'], 'hebref': 'Revelation 1:8', 'compare': 'Revelation 1:8', 'nlt': 'I am the Alpha and the Omega',
  'alt_rx': r'Alpha and (the )?Omega', 'witnesses': ['KJV', 'ASV', 'YLT', 'BSB'],
  'lex': 'Strong’s G1 (A): “the first letter of the alphabet; figuratively, only (from its use as a numeral) the first”; G5598 (Ō): “the last letter of the Greek alphabet, i.e. (figuratively) the finality”',
  'lines': [
    S('“I am the Alpha and the Omega,” says the Lord God, “who is and was and is to come—the Almighty.”', ['Revelation 1:8']),
    S('Alpha and omega are the first and last letters of the Greek alphabet; in Revelation 22:13 the title is paired with “the First and the Last.”', ['Revelation 22:13']),
  ]},
{ 'id': 'w04', 'block': 'e8-3', 'term': 'Hallēlouia (“Hallelujah”)', 'lemma': 'ἀλληλουϊά', 'sn': ['G239'], 'hebref': 'Revelation 19:1', 'compare': 'Revelation 19:1', 'nlt': 'Praise the Lord',
  'alt_rx': r'Hallelujah|Alleluia', 'witnesses': ['KJV', 'ASV', 'YLT', 'BSB'],
  'lex': 'Strong’s G239 (allēlouïa): “praise ye Jah!, an adoring exclamation”; “of Hebrew origin (imperative of H01984 and H03050)”',
  'lines': [
    S('The Hebrew praise word of the Psalms appears in the New Testament only in Revelation 19, four times (19:1, 3, 4, 6); Psalm 150:1 opens with the Hebrew “Hallelujah!”', ['Psalm 150:1', 'Revelation 19:1', 'Revelation 19:3', 'Revelation 19:4', 'Revelation 19:6']),
    S('In Revelation 19:6 the multitude cries out, “Hallelujah! For the Lord our God the Almighty reigns.”', ['Revelation 19:6']),
    TN('In Revelation 19:1 KJV and YLT read “Alleluia,” and ASV and BSB read “Hallelujah.” The NLT reads “Praise the Lord.”', ['Revelation 19:1'],
       w={'KJV': ('Revelation 19:1', 'Alleluia'), 'YLT': ('Revelation 19:1', 'Alleluia'), 'BSB': ('Revelation 19:1', 'Hallelujah')}, nlt=[('Revelation 19:1', 'Praise the Lord')]),
  ]},
{ 'id': 'w05', 'block': 'e8-3', 'term': 'Kainos (“new”)', 'lemma': 'καινός', 'sn': ['G2537'], 'hebref': 'Revelation 21:1', 'compare': 'Revelation 21:5', 'nlt': 'I am making everything new',
  'alt_rx': r'\bnew\b', 'witnesses': ['KJV', 'ASV', 'YLT', 'BSB'],
  'lex': 'Strong’s G2537 (kainós): “new (especially in freshness; while G3501 (νέος) is properly so with respect to age”',
  'lines': [
    S('John sees “a new heaven and a new earth, for the first heaven and earth had passed away.”', ['Revelation 21:1']),
    S('He sees “the new Jerusalem, coming down out of heaven from God.”', ['Revelation 21:2']),
    S('The One on the throne says, “Behold, I make all things new.”', ['Revelation 21:5']),
    S('Jesus uses the same adjective for wineskins: “new wine is poured into new wineskins.”', ['Mark 2:22']),
  ]},
]
LOG_META = {
 'era_label': 'Era 8', 'logfile': 'era-8-wordstudies-log.md', 'trlog': 'era-8-log.md',
 'blocks': [('e8-1', 'Revelation 1–3'), ('e8-2', 'Revelation 4–16'), ('e8-3', 'Revelation 17–22')],
 'mech_rewrites': [],
 'orig_cut': [
  ('Martys (original card)', '“Originally a courtroom ‘witness’ who tells the truth—because faithful testimony under Rome often cost lives, it gave us the English word ‘martyr.’”', 'NARROWED: the courtroom sense (Matthew 18:16) and the “martyr” sense (Strong’s “by analogy, a “martyr””; Antipas in Revelation 2:13) are kept. “Under Rome often cost lives” is a historical generalization not stated in the text and is not carried over.'),
  ('Kainos (original card)', '“Means ‘renewed / transformed in quality’ rather than ‘brand-new replacement from scratch’—God heals creation rather than trashing it.”', 'NARROWED: Strong’s “new (especially in freshness…)” and the verses (Revelation 21:1, 2, 5; Mark 2:22) are kept. “Renewed rather than replaced” and “heals creation rather than trashing it” are interpretations that the verses do not settle (21:1 also says “the first heaven and earth had passed away”), and are not carried over.'),
 ],
 'not_drafted': [
  ('zōon (“living creature”)', 'G2226 is already a translation-note word in this era.'),
  ('skēnē (“tabernacle,” “dwelling”) in Revelation 21:3', 'G4633 is already a translation-note word in this era.'),
  ('hadēs', 'G86 is already a translation-note word in this era.'),
  ('archē (“beginning”) in Revelation 21:6 / 22:13', 'G746 is already a translation-note word in this era.'),
 ]}
