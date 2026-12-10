# Era 8 (Revelation & New Creation) "Think it through" guides. Verification log: docs/verification/tit-era-8-log.md
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tit_common import *
ERA_ID = 'era-8'; ERA_TITLE = 'Era 8 (Revelation & New Creation): Think it through'; WITNESS_NOTE = NT_WITNESSES
OCA_REV = OCA + 'new-testament/book-of-revelation'
RASHI_GEN499 = SEF('Rashi_on_Genesis.49.9')
THINK = [
 {
  'id': 'era-8-t0',
  'orig': 'In Revelation 5, John hears an elder announce the conquering "Lion of Judah," turns to look, and sees a "Lamb that looked as if it had been slaughtered." What does that visual twist teach about how God actually conquers evil?',
  'q': 'In Revelation 5 an elder announces that the Lion of the tribe of Judah has overcome, and John then sees a Lamb standing as though it had been slain. What does the chapter say the Lamb is worthy for, and how does Revelation elsewhere describe the Lamb’s victory?',
  'audit': 'Original presupposed that the scene “teaches” a single lesson about “how God actually conquers evil,” which the chapter does not state as such; Revelation also pictures the Lamb’s wrath (6:16) and a rider who judges and makes war (19:11–16). The sequence of hearing and seeing is in the text (5:5–6). Reworded to what the chapter says the Lamb is worthy for and to Revelation’s other Lamb passages.',
  'scope': ['Revelation 5:5-6', 'Revelation 5:9', 'Revelation 5:12', 'Revelation 12:11', 'Revelation 17:14', 'Revelation 6:16', 'Revelation 19:11-16', 'Genesis 49:9-10', 'Isaiah 53:7', 'John 1:29'],
  'parts': {
   'says': [
    ('says', 'One of the elders tells John, “Don’t weep,” and says that the Lion of the tribe of Judah, the Root of David, has overcome, to open the scroll and its seven seals.', ['Revelation 5:5'], {'v': ('PARTIAL', '“Because” is inferred, not stated (“Don’t weep. Behold…”); narrowed to the elder’s words.')}),
    ('says', 'John then sees a Lamb standing, “as though it had been slain” (WEB), with seven horns and seven eyes.', ['Revelation 5:6'], {}),
    ('says', 'The new song says the Lamb is worthy to take the scroll and open its seals because he was slain and by his blood purchased people for God from every tribe, language, people, and nation.', ['Revelation 5:9'], {}),
    ('says', 'Later, those who overcome the accuser are said to overcome him because of the Lamb’s blood and the word of their testimony.', ['Revelation 12:10-11'], {}),
   ],
   'tension': [
    ('says', 'Genesis 49 calls Judah a lion’s cub and says the scepter will not depart from Judah.', ['Genesis 49:9-10'], {}),
    ('says', 'Isaiah 53 says of the servant introduced in 52:13 that he was led like a lamb to the slaughter and did not open his mouth, and in John 1 John, who was baptizing beyond the Jordan, calls Jesus “the Lamb of God, who takes away the sin of the world.”', ["Isaiah 52:13", "Isaiah 53:7", "John 1:28-29"], {'v': ('PARTIAL', '“Servant” is from Isaiah 52:13 and John’s baptizing from John 1:28, neither cited; added and wording matched.')}),
    ('says', 'Revelation also speaks of “the wrath of the Lamb,” says the Lamb will overcome those who make war against him because he is Lord of lords and King of kings, and pictures a rider called Faithful and True who judges and makes war, with a robe dipped in blood (BSB; WEB “sprinkled with blood”).', ['Revelation 6:16', 'Revelation 17:14', 'Revelation 19:11-13'], {'v': ('PARTIAL', 'BSB and WEB differ (“dipped” / “sprinkled”); both shown.')}),
   ],
   'traditions': [
    ('trad', 'The Catechism says Revelation, read in the Church’s liturgy, shows the Lamb “standing, as though it had been slain”: “Christ crucified and risen, the one high priest of the true sanctuary.”', ['Revelation 5:6'], trad('Catholic', 'Catechism of the Catholic Church §1137', CCC('37'), 'It then shows the Lamb, "standing, as though it had been slain": Christ crucified and risen, the one high priest of the true sanctuary')),
    ('trad', 'The Catechism also says that by calling Jesus “the Lamb of God,” John the Baptist reveals him as the suffering Servant “who silently allows himself to be led to the slaughter,” and also as the Paschal Lamb.', ['John 1:29', 'Isaiah 53:7'], trad('Catholic', 'Catechism of the Catholic Church §608', CCC('1O'), 'he reveals that Jesus is at the same time the suffering Servant who silently allows himself to be led to the slaughter and who bears the sin of the multitudes, and also the Paschal Lamb')),
    ('trad', 'An Orthodox catechetical text on Revelation says, “There are always the faithful who belong to the Lamb, being crowned and robed by Him for their victories.”', ['Revelation 17:14'], trad('Eastern Orthodox', 'OCA, The Orthodox Faith, Vol. I: “Book of Revelation”', OCA_REV, 'There are always the faithful who belong to the Lamb, being crowned and robed by Him for their victories')),
    ('trad', 'On Genesis 49:9, Rashi says Jacob “prophesied this with reference to David,” who was first like a young lion and later “became as a lion when they made him king.”', ['Genesis 49:9'], trad('Jewish', 'Rashi on Genesis 49:9 (Sefaria)', RASHI_GEN499, 'He prophesied this with reference to David who, when he began his military career, was but as a whelp…but who later on became as a lion when they made him king over themselves')),
   ],
   'open': [
    ('silent', 'After the elder speaks of the Lion in Revelation 5:5, the chapter does not mention a lion again; the figure John sees and the heavenly assembly praises is the Lamb.', ['Revelation 5:5-14'], {'v': ('PARTIAL', '“Two separate figures on the throne” framed the claim around an idea the text does not raise; narrowed to what the absence check tests.')}),
   ],
   'next': [
    ('q', 'Compare Revelation 5:5–6 with Genesis 49:9–10 and Isaiah 53:7. Which words in Revelation 5 echo each passage?', ['Revelation 5:5-6', 'Genesis 49:9-10', 'Isaiah 53:7'], {}),
    ('q', 'Read Revelation 12:11 and 17:14. According to each verse, how is the victory won, and who shares in it?', ['Revelation 12:11', 'Revelation 17:14'], {}),
   ],
  },
 },
 {
  'id': 'era-8-t1',
  'orig': 'How does knowing the four major interpretive approaches (Preterist, Futurist, Idealist, Historicist) protect you from sensationalist end-times charts?',
  'q': 'Readers have grouped interpretations of Revelation under labels such as preterist, historicist, futurist, and idealist; none of these words appears in Revelation. What does Revelation say about its own audience and timing, what do other New Testament passages say about knowing the time, and how do traditions caution readers?',
  'audit': 'Original presupposed that there are exactly “four major” approaches, that end-times charts are “sensationalist,” and that knowing the approaches “protects” a reader; none of these is stated in Scripture, and the guide does not define the four labels because no primary source defining them was fetched. Reworded to what Revelation and other passages say about audience and timing, and to tradition statements on interpretation.',
  'scope': ['Revelation 1:1', 'Revelation 1:3', 'Revelation 1:4', 'Revelation 1:11', 'Revelation 1:19', 'Revelation 22:10', 'Matthew 24:36', 'Acts 1:7', '2 Peter 3:8-9'],
  'parts': {
   'says': [
    ('says', 'Revelation opens by saying God gave it to show his servants things that must happen soon, and blesses those who read, hear, and keep its words, “for the time is near.”', ['Revelation 1:1', 'Revelation 1:3'], {}),
    ('says', 'It is addressed to seven named churches in Asia: Ephesus, Smyrna, Pergamum, Thyatira, Sardis, Philadelphia, and Laodicea.', ['Revelation 1:4', 'Revelation 1:11'], {}),
    ('says', 'John is told to write the things he has seen, the things that are, and the things that will happen hereafter.', ['Revelation 1:19'], {}),
    ('says', 'Near the end he is told not to seal up the words of the prophecy of this book, “for the time is at hand” (WEB).', ['Revelation 22:10'], {}),
   ],
   'tension': [
    ('says', 'Jesus tells his disciples that no one knows that day and hour, not even the angels of heaven, but the Father only (BSB adds “nor the Son”).', ["Matthew 24:3-4", "Matthew 24:36"], {'v': ('PARTIAL', 'The speaker and audience are identified in 24:3–4, not cited; added.')}),
    ('says', 'Before his ascension Jesus tells the apostles it is not for them to know times or seasons that the Father has set by his own authority.', ['Acts 1:2-3', 'Acts 1:7'], {}),
    ('says', '2 Peter says that with the Lord one day is as a thousand years, and that the Lord is not slow concerning his promise but is patient, not wishing that anyone should perish.', ['2 Peter 3:8-9'], {}),
   ],
   'traditions': [
    ('trad', 'An Orthodox catechetical text says the wrong method of interpreting Revelation is to give “some sort of exclusive meaning to its many visions, equating them with specific, concrete historical events and persons,” and that the seven letters have both a historical and a universal meaning.', ['Revelation 1:11'], trad('Eastern Orthodox', 'OCA, The Orthodox Faith, Vol. I: “Book of Revelation”', OCA_REV, 'The wrong method of interpreting the book of Revelation is to give some sort of exclusive meaning to its many visions, equating them with specific, concrete historical events and persons…the letters to the seven churches have both a historical and a universal meaning')),
    ('trad', 'The Catechism says that since the Ascension Christ’s coming in glory has been imminent, “even though ‘it is not for you to know times or seasons which the Father has fixed by his own authority.’”', ['Acts 1:7'], trad('Catholic', 'Catechism of the Catholic Church §673', CCC('1V'), 'Since the Ascension Christ\'s coming in glory has been imminent, 565 even though "it is not for you to know times or seasons which the Father has fixed by his own authority."')),
    ('trad', 'The Westminster Confession says Christ will have the day of judgment “unknown to men, that they may shake off all carnal security, and be always watchful.”', ['Matthew 24:36'], trad('Reformed', 'Westminster Confession of Faith 33.3 (OPC)', WCF, 'so will he have that day unknown to men, that they may shake off all carnal security, and be always watchful, because they know not at what hour the Lord will come')),
   ],
   'open': [
    ('silent', 'The labels preterist, historicist, futurist, and idealist do not appear in Revelation.', ['Revelation 1:1-22:21'], {}),
    ('silent', 'Revelation 1:1–3 does not say how “soon” or “near” is to be measured.', ['Revelation 1:1-3'], {}),
   ],
   'next': [
    ('q', 'Read Revelation 2:1–7, one of the seven letters. What in it is tied to a particular city, and what could apply to any church?', ['Revelation 2:1-7'], {}),
    ('q', 'Set Revelation 22:10 beside 2 Peter 3:8–9. How does each passage speak about time and waiting?', ['Revelation 22:10', '2 Peter 3:8-9'], {}),
   ],
  },
 },
]
BLOCKS = think_blocks(THINK)
CUT = []
ABSENCE = [
 ('era-8-t0.open.1', 'No separate Lion figure appears in Revelation 5 after 5:5', ['Revelation 5:5-14'], r'\blion\b', ['Revelation 5:5']),
 ('era-8-t1.open.1', 'No interpretive-school labels in Revelation', ['Revelation 1:1-22:21'], r'preter|historicis|futuris|idealis', []),
 ('era-8-t1.open.2', 'Revelation 1:1–3 gives no measure for “soon”/“near”', ['Revelation 1:1-3'], r'\byears?\b|\bdays?\b|generation|\bhour\b', []),
]
TN_REVIEW = [
  ('Matthew 24:36', '“nor the Son” — present in BSB, absent in WEB (a manuscript difference)', 'dropped', 'Handled inline by showing both witnesses; not a translation-choice note.'),
  ('Watch-list words (theos, logos, pneuma, ekklesia, glossa, psyche, dikaiosyne, ethne, kosmos, christos, charis, metanoia)', 'standard renderings', 'dropped', 'No statement turns on an NLT difference for these words.'),
]
COVERAGE_NOTE = ('Coverage note. No Protestant confessional statement specific to the Lion and the Lamb of Revelation 5 was found in WCF, the Thirty-Nine Articles, or the Book of Concord pages fetched. '
  'The Jewish statement concerns Genesis 49:9 only. For the interpretation question no Jewish or Lutheran statement is included; the four interpretive labels are not defined because no primary source defining them was fetched.')
