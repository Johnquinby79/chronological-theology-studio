# Intertestamental Bridge Comprehension Check pool (shown two at a time). Verification log: docs/verification/bridge-quiz-log.md
# Format: see content_quiz_era2.py, plus an optional 'tag' ('deuterocanonical' or 'extra-canonical') shown as a badge.
# The Bridge has no canonical chapters of its own. Deuterocanonical questions are checked against the KJV with Apocrypha
# and the WEB (1–2 Maccabees, Wisdom); 1 Enoch cannot be checked with the open texts here, so its question is answered from Jude 14 and Genesis 5.
def Q(id, block, q, opts, ok, correct_refs, wrong, expl, expl_refs, **kw):
    return dict({'id': id, 'block': block, 'q': q, 'opts': opts, 'ok': ok, 'correct_refs': correct_refs, 'wrong': wrong, 'expl': expl, 'expl_refs': expl_refs}, **kw)
DC = {'tag': 'deuterocanonical'}
EC = {'tag': 'extra-canonical'}
QUIZ = [
 Q('ebq01', 'eb-5', 'Deuterocanonical: according to 1 Maccabees 1:54, what was set up on the altar?',
   ['The abomination of desolation', 'A golden statue', 'A molten calf'], 0, ['1 Maccabees 1:54'],
   {1: ('1 Maccabees 1:54 says a golden statue was set up on the altar.', ['1 Maccabees 1:54'], ('golden statue', 'Daniel 3:1')),
    2: ('1 Maccabees 1:54 says a molten calf was set up on the altar.', ['1 Maccabees 1:54'], ('molten calf', 'Exodus 32:4'))},
   '“They built an abomination of desolation upon the altar, and in the cities of Judah on every side they built idol altars” (1 Maccabees 1:54). The BSB uses the same phrase, “the abomination of desolation,” in Daniel 11:31 (KJV: “the abomination that maketh desolate”), and Jesus uses it in Matthew 24:15. Nebuchadnezzar’s golden statue is in Daniel 3:1; the molten calf is in Exodus 32:4.',
   ['1 Maccabees 1:54', 'Daniel 11:31', 'Matthew 24:15', 'Daniel 3:1', 'Exodus 32:4'], **DC),
 Q('ebq02', 'eb-5', 'Deuterocanonical: in 1 Maccabees 4:59, how many days each year were “the days of the dedication of the altar” to be kept?',
   ['Seven days', 'Eight days', 'Forty days'], 1, ['1 Maccabees 4:59'],
   {0: ('1 Maccabees 4:59 says seven days.', ['1 Maccabees 4:59'], ('seven days', 'Leviticus 23:34')),
    2: ('1 Maccabees 4:59 says forty days.', ['1 Maccabees 4:59'], ('forty days', 'Matthew 4:2'))},
   'Judas and the congregation of Israel ordained “that the days of the dedication of the altar should be kept in their seasons from year to year for eight days, from the twenty-fifth day of the month Chislev” (1 Maccabees 4:59). The Feast of Tabernacles lasts seven days (Leviticus 23:34). John 10:22 mentions “the Feast of Dedication” in Jerusalem in winter; the Gospel does not describe how that feast began.',
   ['1 Maccabees 4:59', 'Leviticus 23:34', 'John 10:22'], **DC),
 Q('ebq03', 'eb-6', 'Deuterocanonical: in 2 Maccabees 7, seven brothers and their mother are pressed to eat swine’s flesh. What hope does the second brother state as he dies (2 Maccabees 7:9)?',
   ['That he will go up into heaven by a whirlwind', 'That the King of the world will raise them up to everlasting life', 'That he will sleep with his fathers'], 1, ['2 Maccabees 7:9'],
   {0: ('2 Maccabees 7:9 says he hopes to go up by a whirlwind.', ['2 Maccabees 7:9'], ('by a whirlwind into heaven', '2 Kings 2:11')),
    2: ('2 Maccabees 7:9 says he hopes to sleep with his fathers.', ['2 Maccabees 7:9'], ('slept with his fathers', '1 Kings 2:10'))},
   'After the first brother dies, “they brought the second” (2 Maccabees 7:7). As he dies he says (KJV with Apocrypha), “the King of the world shall raise us up, who have died for his laws, unto everlasting life” (2 Maccabees 7:9); the WEB reads “up to an everlasting renewal of life.” Elijah “went up by a whirlwind into heaven” (2 Kings 2:11); “David slept with his fathers” (1 Kings 2:10).',
   ['2 Maccabees 7:1', '2 Maccabees 7:7', '2 Maccabees 7:9', '2 Kings 2:11', '1 Kings 2:10'], **DC),
 Q('ebq04', 'eb-7', 'Deuterocanonical: where does Wisdom 3:1 say the souls of the righteous are?',
   ['In the hand of God', 'Under the altar', 'Asleep in the dust of the earth'], 0, ['Wisdom 3:1'],
   {1: ('Wisdom 3:1 says the souls of the righteous are under the altar.', ['Wisdom 3:1'], ('under the altar', 'Revelation 6:9')),
    2: ('Wisdom 3:1 says the souls of the righteous are asleep in the dust.', ['Wisdom 3:1'], ('sleep in the dust of the earth', 'Daniel 12:2'))},
   '“But the souls of the righteous are in the hand of God, and no torment will touch them” (Wisdom 3:1). In Revelation 6:9 John sees “under the altar the souls of those who had been slain for the word of God,” and Daniel 12:2 speaks of those “who sleep in the dust of the earth.”',
   ['Wisdom 3:1', 'Revelation 6:9', 'Daniel 12:2'], **DC),
 Q('ebq05', 'eb-3', 'Extra-canonical (1 Enoch): Jude 14–15 quotes a prophecy of Enoch. In it, who is the Lord coming with?',
   ['More than twelve legions of angels', 'Horses and chariots of fire', 'Myriads of His holy ones'], 2, ['Jude 1:14'],
   {0: ('Jude 14 says the Lord comes with twelve legions of angels.', ['Jude 1:14', 'Matthew 26:53'], ('twelve legions of angels', 'Matthew 26:53')),
    1: ('Jude 14 says the Lord comes with horses and chariots of fire.', ['Jude 1:14', '2 Kings 6:17'], ('horses and chariots of fire', '2 Kings 6:17'))},
   'Jude writes that “Enoch, the seventh from Adam, also prophesied about them,” and the prophecy begins, “Behold, the Lord is coming with myriads of His holy ones” (Jude 14); the WEB reads “ten thousands of his holy ones.” It goes on, “to execute judgment on everyone” (Jude 15). Jude does not name the book the prophecy comes from; this site checks the words only as they appear in Jude. Jesus speaks of “more than twelve legions of angels” in Matthew 26:53, and Elisha’s servant sees “horses and chariots of fire” in 2 Kings 6:17.',
   ['Jude 1:14', 'Jude 1:15', 'Matthew 26:53', '2 Kings 6:17'], **EC),
 Q('ebq06', 'eb-4', 'In Luke 2:1, from whom does the decree for a census of the whole empire go out?',
   ['Cyrus king of Persia', 'Caesar Augustus', 'Tiberius Caesar'], 1, ['Luke 2:1'],
   {0: ('Luke 2:1 says the decree came from Cyrus king of Persia.', ['Luke 2:1'], ('Cyrus king of Persia', 'Ezra 1:1')),
    2: ('Luke 2:1 says the decree came from Tiberius Caesar.', ['Luke 2:1'], ('Tiberius Caesar', 'Luke 3:1'))},
   '“Now in those days a decree went out from Caesar Augustus that a census should be taken of the whole empire” (Luke 2:1); Joseph goes up to Bethlehem, where Mary gives birth (Luke 2:4–7). Luke dates the word of God coming to John to “the fifteenth year of the reign of Tiberius Caesar” (Luke 3:1–2). Cyrus king of Persia makes his proclamation in Ezra 1:1.',
   ['Luke 2:1', 'Luke 2:4-7', 'Luke 3:1-2', 'Ezra 1:1']),
]
ORIG = [
 ('Which empire conquered Jerusalem in 63 BCE and ruled Judea throughout the Gospels (Era 6)?', 'The Roman Empire (Pompey entered Jerusalem in 63 BCE, ending Hasmonean independence and installing client rulers like Herod the Great).',
  'REPLACED → ebq06. Pompey, the year 63 BCE, the end of Hasmonean rule and Herod’s installation are historical background that no cited Scripture states and that could not be checked against a primary source in the verification set. The question is replaced with what Luke 2:1 says about Roman rule when Jesus is born.'),
]
LOG_META = {'era_label': 'Intertestamental Bridge', 'logfile': 'bridge-quiz-log.md', 'chapters': 0, 'extra_items': 5}
