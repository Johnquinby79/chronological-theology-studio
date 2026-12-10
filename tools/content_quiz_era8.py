# Era 8 Comprehension Check pool (shown two at a time). Verification log: docs/verification/era-8-quiz-log.md
# Format: see content_quiz_era2.py.
def Q(id, block, q, opts, ok, correct_refs, wrong, expl, expl_refs):
    return {'id': id, 'block': block, 'q': q, 'opts': opts, 'ok': ok, 'correct_refs': correct_refs, 'wrong': wrong, 'expl': expl, 'expl_refs': expl_refs}
QUIZ = [
 Q('e8q01', 'e8-1', 'Where is John when he receives the visions of Revelation (Revelation 1:9)?',
   ['On the island of Malta', 'On the island of Patmos', 'On the island of Cyprus'], 1, ['Revelation 1:9'],
   {0: ('John is on Malta.', ['Revelation 1:9'], ('Malta', 'Acts 28:1')),
    2: ('John is on Cyprus.', ['Revelation 1:9'], ('Cyprus', 'Acts 13:4'))},
   'John says he “was on the island of Patmos because of the word of God and my testimony about Jesus” (Revelation 1:9). Paul is shipwrecked on Malta (Acts 28:1), and Barnabas and Saul sail to Cyprus (Acts 13:4).', ['Revelation 1:9', 'Acts 28:1', 'Acts 13:4']),
 Q('e8q02', 'e8-1', 'How many churches is John told to send what he sees to (Revelation 1:11)?',
   ['Four', 'Seven', 'Twelve'], 1, ['Revelation 1:11'],
   {0: ('John writes to four churches.', ['Revelation 1:11'], ('four living creatures', 'Revelation 4:6')),
    2: ('John writes to twelve churches.', ['Revelation 1:11'], ('twelve gates', 'Revelation 21:12'))},
   '“Write on a scroll what you see and send it to the seven churches: to Ephesus, Smyrna, Pergamum, Thyatira, Sardis, Philadelphia, and Laodicea” (Revelation 1:11).', ['Revelation 1:11']),
 Q('e8q03', 'e8-1', 'Which church is told, “because you are lukewarm—neither hot nor cold—I am about to vomit you out of My mouth”?',
   ['Ephesus', 'Philadelphia', 'Laodicea'], 2, ['Revelation 3:14-16'],
   {0: ('The words are to Ephesus.', ['Revelation 3:14-16'], ('abandoned your first love', 'Revelation 2:4')),
    1: ('The words are to Philadelphia.', ['Revelation 3:14-16'], ('open door', 'Revelation 3:8'))},
   'The letter begins, “To the angel of the church in Laodicea write” (Revelation 3:14), and goes on, “because you are lukewarm—neither hot nor cold—I am about to vomit you out of My mouth!” (Revelation 3:16). Ephesus is told, “You have abandoned your first love” (Revelation 2:4); Philadelphia is given “an open door” (Revelation 3:8).', ['Revelation 3:14-16', 'Revelation 2:1-4', 'Revelation 3:7-8']),
 Q('e8q04', 'e8-2', 'After an elder announces “the Lion of the tribe of Judah,” what does John see (Revelation 5:5–6)?',
   ['A lion with the wings of an eagle', 'A rider on a white horse', 'A Lamb who appeared to have been slain'], 2, ['Revelation 5:5-6'],
   {0: ('John sees a lion with eagle’s wings.', ['Revelation 5:5-6'], ('wings of an eagle', 'Daniel 7:4')),
    1: ('John sees a rider on a white horse.', ['Revelation 5:5-6'], ('white horse', 'Revelation 6:2'))},
   'The elder says, “Behold, the Lion of the tribe of Judah, the Root of David, has triumphed” (Revelation 5:5). “Then I saw a Lamb who appeared to have been slain, standing in the center of the throne” (Revelation 5:6).', ['Revelation 5:5-6']),
 Q('e8q05', 'e8-3', 'What does Revelation 21:4 say there will be no more of?',
   ['Death, mourning, crying, or pain', 'Nations and kings', 'Rivers and trees'], 0, ['Revelation 21:4'],
   {1: ('Revelation 21:4 says there will be no more nations or kings.', ['Revelation 21:4', 'Revelation 21:24'], ('the nations will walk', 'Revelation 21:24')),
    2: ('Revelation 21:4 says there will be no more rivers or trees.', ['Revelation 21:4', 'Revelation 22:1-2'], ('river of the water of life', 'Revelation 22:1'))},
   '“‘He will wipe away every tear from their eyes,’ and there will be no more death or mourning or crying or pain, for the former things have passed away” (Revelation 21:4). Nations and kings still come to the city (Revelation 21:24), and a river and the tree of life are in it (Revelation 22:1–2).', ['Revelation 21:4', 'Revelation 21:24', 'Revelation 22:1-2']),
 Q('e8q06', 'e8-3', 'In Revelation 22:1–2, what stands on either side of the river of the water of life?',
   ['The tree of life', 'The temple', 'Seven golden lampstands'], 0, ['Revelation 22:1-2'],
   {1: ('The temple stands by the river.', ['Revelation 22:1-2', 'Revelation 21:22'], ('I saw no temple', 'Revelation 21:22')),
    2: ('Seven golden lampstands stand by the river.', ['Revelation 22:1-2'], ('seven golden lampstands', 'Revelation 1:12'))},
   '“On either side of the river stood a tree of life, bearing twelve kinds of fruit… And the leaves of the tree are for the healing of the nations” (Revelation 22:2). John says, “I saw no temple in the city” (Revelation 21:22). In Genesis the tree of life is in the garden of Eden (Genesis 2:9; 3:24).', ['Revelation 22:1-2', 'Revelation 21:22', 'Genesis 2:9', 'Genesis 3:24']),
]
ORIG = [
 ('How does Revelation 21–22 bring the entire chronological storyline of the Bible full circle back to Era 1?', 'It restores the Tree of Life, the River of Life, and God dwelling directly with humanity in a renewed creation—reversing Eden’s exile.',
  'NARROWED → e8q06. The tree of life and the river are stated in Revelation 22:1–2 and are kept; the question now asks what the text says. “Full circle,” “restores,” “renewed creation,” “reversing Eden’s exile” and the explanation’s “intentionally mirrors Genesis 1–2” are interpretations, so the explanation now notes only where Genesis mentions the tree of life (Genesis 2:9; 3:24).'),
]
LOG_META = {'era_label': 'Era 8', 'logfile': 'era-8-quiz-log.md', 'chapters': 22, 'extra_items': 0}
