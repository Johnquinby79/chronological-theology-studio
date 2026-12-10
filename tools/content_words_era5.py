# Era 5 Key Word Studies pool. Verification log: docs/verification/era-5-wordstudies-log.md
# Of the two cards already on the page, Bar Enash is kept and re-verified; Apokalypsis (a Greek word not used in Era 5's books)
# is replaced here by the Aramaic words for "mystery" and "reveal" in Daniel 2, and moved to the Era 8 pool (Revelation 1:1).
def S(text, refs, **kw): return ('says', text, refs, kw)
def Z(text, refs, **kw): return ('silent', text, refs, kw)
def TN(text, refs, w=None, nlt=None, **kw):
    d = dict(kw); d['w'] = w or {}; d['nlt'] = nlt or []; return ('tn', text, refs, d)
WORDS = [
{ 'id': 'w01', 'block': 'e5-3', 'term': 'Bar Enash (Aramaic)', 'lemma': 'בַּר אֱנָשׁ', 'sn': ['H1247', 'H606'], 'hebref': 'Daniel 7:13', 'compare': 'Daniel 7:13', 'nlt': 'someone like a son of man',
  'alt_rx': r'son of man', 'witnesses': ['KJV', 'ASV', 'YLT', 'BSB'],
  'lex': 'Strong’s H1247 (bar, Aramaic): “a son, grandson, etc.”; H606 (ʼĕnâsh, Aramaic): “a man”',
  'lines': [
    S('In Daniel 7:13–14 one like a son of man comes with the clouds of heaven to the Ancient of Days and is given dominion, glory and kingship, an everlasting dominion.', ['Daniel 7:13-14']),
    S('In Hebrew, Ezekiel is addressed as “Son of man” (ben adam), as in Ezekiel 2:1; Strong’s lists the Aramaic bar as corresponding to the Hebrew ben.', ['Ezekiel 2:1']),
    S('In Mark 14:62 Jesus tells the high priest, “you will see the Son of Man sitting at the right hand of Power and coming with the clouds of heaven.”', ['Mark 14:61-62']),
    TN('In Daniel 7:13 KJV and BSB read “like the Son of Man” (capitalized), ASV “like unto a son of man,” and YLT “as a son of man.” The NLT reads “someone like a son of man.”', ['Daniel 7:13'],
       w={'KJV': ('Daniel 7:13', 'like the Son of man'), 'BSB': ('Daniel 7:13', 'like the Son of Man'), 'YLT': ('Daniel 7:13', 'as a son of man')}, nlt=[('Daniel 7:13', 'someone like a son of man')]),
  ]},
{ 'id': 'w02', 'block': 'e5-3', 'term': 'Raz and Gelah (“mystery,” “reveal”)', 'lemma': 'רָז · גְּלָה', 'sn': ['H7328', 'H1541'], 'hebref': 'Daniel 2:28', 'compare': 'Daniel 2:28', 'nlt': 'who reveals secrets',
  'alt_rx': r'reveal', 'witnesses': ['KJV', 'ASV', 'YLT', 'BSB'],
  'lex': 'Strong’s H7328 (râz, Aramaic): “a mystery”; H1541 (gᵉlâh, Aramaic): “to denude… by implication, to exile (captives being usually stripped); figuratively, to reveal”',
  'lines': [
    S('Daniel tells Nebuchadnezzar, “there is a God in heaven who reveals mysteries.”', ['Daniel 2:27-28']),
    S('The same Aramaic verb also means to carry into exile: Ezra 4:10 uses it of the peoples Ashurbanipal deported.', ['Ezra 4:10']),
    TN('In Daniel 2:28 KJV reads “revealeth secrets,” YLT “a revealer of secrets,” and BSB “reveals mysteries.” The NLT reads “who reveals secrets.”', ['Daniel 2:28'],
       w={'KJV': ('Daniel 2:28', 'revealeth secrets'), 'YLT': ('Daniel 2:28', 'a revealer of secrets'), 'BSB': ('Daniel 2:28', 'reveals mysteries')}, nlt=[('Daniel 2:28', 'who reveals secrets')]),
  ]},
{ 'id': 'w03', 'block': 'e5-3', 'term': 'Mene, Tekel, Peres', 'lemma': 'מְנֵא · תְּקַל · פְּרַס', 'sn': ['H4484', 'H8625', 'H6537', 'H6540'], 'show': ['H4484', 'H8625'], 'hebref': 'Daniel 5:25', 'compare': 'Daniel 5:25', 'nlt': 'Mene, mene, tekel',
  'alt_rx': r'MENE|Numbered', 'witnesses': ['KJV', 'ASV', 'YLT', 'BSB'],
  'lex': 'Strong’s H4484 (mᵉnêʼ): “numbered”; H8625 (tᵉqal): “to balance”; H6537 (pᵉraç): “to split up”; H6540 (Pâraç): “Paras (i.e. Persia)”',
  'lines': [
    S('The inscription reads MENE, MENE, TEKEL, PARSIN, and the interpretation follows: God has numbered the days of the kingdom, the king has been weighed and found deficient, and the kingdom is divided.', ['Daniel 5:25-28']),
    S('PERES means the kingdom is divided and given to the Medes and Persians; in the Aramaic text peres (“divided”) and Paras (“Persians”) are written with the same three consonants.', ['Daniel 5:28']),
    TN('KJV, ASV, and BSB keep the words (KJV “MENE, MENE, TEKEL, UPHARSIN”); YLT translates them, “Numbered, Numbered, Weighed, and Divided.” The NLT keeps “Mene, mene, tekel” and “Parsin.”', ['Daniel 5:25'],
       w={'KJV': ('Daniel 5:25', 'MENE, MENE, TEKEL, UPHARSIN'), 'BSB': ('Daniel 5:25', 'MENE, MENE, TEKEL, PARSIN'), 'YLT': ('Daniel 5:25', 'Numbered, Numbered, Weighed, and Divided')}, nlt=[('Daniel 5:25', 'Mene, mene, tekel'), ('Daniel 5:25', 'Parsin')]),
  ]},
{ 'id': 'w04', 'block': 'e5-1', 'term': 'Eikhah (“how”)', 'lemma': 'אֵיכָה', 'sn': ['H349'], 'hebref': 'Lamentations 1:1', 'compare': 'Lamentations 1:1', 'nlt': 'once so full of people',
  'alt_rx': r'\bHow\b', 'witnesses': ['KJV', 'ASV', 'YLT', 'BSB'],
  'lex': 'Strong’s H349 (ʼêyk): “how? or how!; also where”',
  'lines': [
    S('Lamentations 1:1 opens, “How lonely lies the city, once so full of people!”', ['Lamentations 1:1']),
    S('Chapters 2 and 4 open with the same word.', ['Lamentations 2:1', 'Lamentations 4:1']),
    TN('KJV, ASV, YLT, and BSB begin Lamentations 1:1 with “How.” The NLT begins “Jerusalem, once so full of people.”', ['Lamentations 1:1'],
       w={'KJV': ('Lamentations 1:1', 'How doth the city sit solitary'), 'YLT': ('Lamentations 1:1', 'How hath she sat alone'), 'BSB': ('Lamentations 1:1', 'How lonely lies the city')}, nlt=[('Lamentations 1:1', 'Jerusalem, once so full of people')]),
  ]},
{ 'id': 'w05', 'block': 'e5-4', 'term': 'Hadassah and Esther', 'lemma': 'הֲדַסָּה · אֶסְתֵּר', 'sn': ['H1919', 'H635', 'H1918'], 'show': ['H1919', 'H635'], 'hebref': 'Esther 2:7', 'compare': 'Esther 2:7', 'nlt': 'who was also called Esther',
  'alt_rx': r'Hadassah', 'witnesses': ['KJV', 'ASV', 'YLT', 'BSB'],
  'lex': 'Strong’s H1919 (Hădaççâh): “Hadassah (or Esther)”; “feminine of H1918”; H1918 (hădaç): “the myrtle”; H635 (ʼEçtêr): “of Persian derivation”',
  'lines': [
    S('Esther 2:7 introduces her with two names: Mordecai had brought up Hadassah, that is, Esther, his uncle’s daughter.', ['Esther 2:7']),
    S('Strong’s connects Hadassah with the word for myrtle, the tree among which the rider stands in Zechariah 1:8, and calls Esther a name of Persian origin.', ['Zechariah 1:8']),
  ]},
{ 'id': 'w06', 'block': 'e5-4', 'term': 'Pur (“lot”)', 'lemma': 'פּוּר', 'sn': ['H6332'], 'hebref': 'Esther 3:7', 'compare': 'Esther 3:7', 'nlt': 'the month of April',
  'alt_rx': r'Nisan', 'witnesses': ['KJV', 'ASV', 'YLT', 'BSB'],
  'lex': 'Strong’s H6332 (Pûwr): “a lot (as by means of a broken piece)”',
  'lines': [
    S('Esther 3:7 explains the word itself: the Pur, that is, the lot, was cast before Haman to choose a day and month.', ['Esther 3:7']),
    S('Esther 9:26 says the festival is called Purim after the word Pur.', ['Esther 9:26']),
    Z('The book of Esther does not use the word God or the name LORD.', ['Esther 1:1-22', 'Esther 10:1-3']),
    TN('In Esther 3:7 KJV, YLT, and BSB keep the Hebrew month names, “Nisan” and “Adar.” The NLT gives modern months, “the month of April” and “March 7.”', ['Esther 3:7'],
       w={'KJV': ('Esther 3:7', 'Nisan'), 'YLT': ('Esther 3:7', 'Adar'), 'BSB': ('Esther 3:7', 'the month of Nisan')}, nlt=[('Esther 3:7', 'the month of April'), ('Esther 3:7', 'March 7')]),
  ]},
{ 'id': 'w07', 'block': 'e5-4', 'term': 'Tsemach (“Branch”)', 'lemma': 'צֶמַח', 'sn': ['H6780'], 'hebref': 'Zechariah 6:12', 'compare': 'Zechariah 6:12', 'nlt': 'the man called the Branch',
  'alt_rx': r'BRANCH|Branch|Shoot', 'witnesses': ['KJV', 'ASV', 'YLT', 'BSB'],
  'lex': 'Strong’s H6780 (tsemach): “a sprout (usually concrete), literal or figurative”',
  'lines': [
    S('Zechariah 3:8 says to Joshua the high priest, “I am going to bring My servant, the Branch.”', ['Zechariah 3:8']),
    S('Zechariah 6:12 speaks of “a man whose name is the Branch,” who will branch out from his place and build the temple of the LORD; the noun and the verb are from the same root.', ['Zechariah 6:12']),
    S('Jeremiah 23:5 uses the word for a righteous Branch raised up for David.', ['Jeremiah 23:5']),
    TN('In Zechariah 6:12 KJV reads “The BRANCH,” BSB “the Branch,” and YLT “A Shoot.” The NLT reads “the man called the Branch.”', ['Zechariah 6:12'],
       w={'KJV': ('Zechariah 6:12', 'The BRANCH'), 'BSB': ('Zechariah 6:12', 'the Branch'), 'YLT': ('Zechariah 6:12', 'A Shoot')}, nlt=[('Zechariah 6:12', 'the man called the Branch')]),
  ]},
{ 'id': 'w08', 'block': 'e5-5', 'term': 'Malachi (“my messenger”)', 'lemma': 'מַלְאָכִי', 'sn': ['H4401', 'H4397'], 'show': ['H4401'], 'hebref': 'Malachi 1:1', 'compare': 'Malachi 3:1', 'nlt': 'I am sending my messenger',
  'alt_rx': r'my messenger', 'witnesses': ['KJV', 'ASV', 'YLT', 'BSB'],
  'lex': 'Strong’s H4401 (Malʼâkîy): “Malaki, a prophet”; “from the same as H4397”; “ministrative”; H4397 (mălʼâk): “a messenger; specifically, of God, i.e. an angel (also a prophet, priest or teacher)”',
  'lines': [
    S('The book opens with the word of the LORD to Israel through Malachi.', ['Malachi 1:1']),
    S('In Malachi 3:1 the LORD says, “I will send My messenger, who will prepare the way before Me”; in the Hebrew text “My messenger” is spelled exactly like the name Malachi.', ['Malachi 3:1']),
    S('The same word for messenger also means angel, as in “the angel of the LORD” in Zechariah 1:11.', ['Zechariah 1:11']),
  ]},
{ 'id': 'w09', 'block': 'e5-5', 'term': 'Hallelu-Yah', 'lemma': 'הַלְלוּ יָהּ', 'sn': ['H1984', 'H3050'], 'hebref': 'Psalm 150:1', 'compare': 'Psalm 150:1', 'nlt': 'Praise the Lord',
  'alt_rx': r'Praise ye', 'witnesses': ['KJV', 'ASV', 'YLT', 'BSB'],
  'lex': 'Strong’s H1984 (hâlal): “to shine… causatively, to celebrate”; H3050 (Yâhh): “Jah, the sacred name”; “contraction for H3068”',
  'lines': [
    S('Psalm 150 begins and ends with the two-word call “Praise the LORD,” which BSB keeps as “Hallelujah!”', ['Psalm 150:1', 'Psalm 150:6']),
    S('The New Testament keeps the word untranslated in Revelation 19:1: “Hallelujah! Salvation and glory and power belong to our God!”', ['Revelation 19:1']),
    TN('In Psalm 150:1 KJV reads “Praise ye the LORD,” YLT “Praise ye Jah!” and BSB “Hallelujah!” The NLT reads “Praise the Lord.”', ['Psalm 150:1'],
       w={'KJV': ('Psalm 150:1', 'Praise ye the LORD'), 'YLT': ('Psalm 150:1', 'Praise ye Jah'), 'BSB': ('Psalm 150:1', 'Hallelujah')}, nlt=[('Psalm 150:1', 'Praise the Lord')]),
  ]},
{ 'id': 'w10', 'block': 'e5-2', 'term': 'Chashmal (“amber”)', 'lemma': 'חַשְׁמַל', 'sn': ['H2830'], 'hebref': 'Ezekiel 1:4', 'compare': 'Ezekiel 1:4', 'nlt': 'gleaming amber',
  'alt_rx': r'amber', 'witnesses': ['KJV', 'ASV', 'YLT', 'BSB'],
  'lex': 'Strong’s H2830 (chashmal): “probably bronze or polished spectrum metal”; “of uncertain derivation”',
  'lines': [
    S('In Ezekiel’s opening vision, at the center of the fire is a gleam like amber.', ['Ezekiel 1:4']),
    S('The word is used only in Ezekiel’s visions (Ezekiel 1:4, 1:27 and 8:2).', ['Ezekiel 1:4', 'Ezekiel 1:27', 'Ezekiel 8:2']),
    TN('KJV, ASV, and BSB read “amber” in Ezekiel 1:4, and YLT “copper.” The NLT reads “gleaming amber.” Strong’s calls the meaning uncertain (“probably bronze”).', ['Ezekiel 1:4'],
       w={'KJV': ('Ezekiel 1:4', 'amber'), 'BSB': ('Ezekiel 1:4', 'amber'), 'YLT': ('Ezekiel 1:4', 'copper')}, nlt=[('Ezekiel 1:4', 'gleaming amber')]),
  ]},
]
LOG_META = {
 'era_label': 'Era 5', 'logfile': 'era-5-wordstudies-log.md', 'trlog': 'era-5-log.md',
 'blocks': [('e5-1', 'Lamentations; Jeremiah 41–52'), ('e5-2', 'Ezekiel'), ('e5-3', 'Daniel'), ('e5-4', 'Ezra 1–6; Zechariah; Esther'), ('e5-5', 'Nehemiah; Malachi; Psalms 146–150')],
 'mech_rewrites': [],
 'orig_cut': [
  ('Bar Enash (original card)', 'The figure rides the clouds, “a divine prerogative,” and the phrase is “Jesus’ favorite self-designation in the Gospels.”', 'NARROWED: “a divine prerogative” is an interpretation, and “favorite self-designation” is an unsourced comparison. Kept: what Daniel 7:13–14 says, Ezekiel’s “Son of man,” and Jesus’ words in Mark 14:62, which quote the clouds of heaven.'),
  ('Apokalypsis (original card)', '“Literally an ‘unveiling’—pulling back the curtain on heaven’s perspective of earthly empires.”', 'MOVED: apokalypsis is a Greek word that does not occur in Era 5’s books (the Hebrew and Aramaic Old Testament). It is studied in the Era 8 pool at Revelation 1:1, where it occurs. This era studies the Aramaic words Daniel uses for “mystery” and “reveal” (Daniel 2:28). “Heaven’s perspective of earthly empires” is an interpretation and is not carried over.'),
 ],
 'not_drafted': [
  ('ruach (“spirit / breath”) in Ezekiel 37', 'H7307 is already a translation-note word in this era.'),
  ('mashiach in Daniel 9', 'H4899 is already a translation-note word in this era.'),
  ('emunah (“faithfulness”) in Habakkuk 2:4', 'H530 is already a translation-note word in this era.'),
  ('chesed', 'Held back in this era’s translation notes for lack of a fuller lexicon, and studied in the Era 1 and Era 4 pools.'),
 ]}
