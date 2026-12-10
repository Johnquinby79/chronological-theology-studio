# Intertestamental Bridge "Think it through" guide. Verification log: docs/verification/tit-bridge-log.md
# 1 Maccabees is deuterocanonical (in Catholic and Orthodox Bibles; read but not used for doctrine in Anglican Article VI; not canonical in the Westminster Confession). Every statement drawn from it is tagged.
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tit_common import *
ERA_ID = 'era-bridge'; ERA_TITLE = 'Intertestamental Bridge: Think it through'
WITNESS_NOTE = NT_WITNESSES + ' Deuterocanonical verses (1 Maccabees) are checked in the World English Bible and the KJV with Apocrypha (public domain, ebible.org).'
DC = {'tag': 'deuterocanonical'}
SHAB21B = SEF('Shabbat.21b'); OCA_H = OCA + 'old-testament/history'
THINK = [
 {
  'id': 'era-bridge-t0',
  'orig': 'Knowing that Judas Maccabeus won religious freedom from Syria through armed revolt 160 years earlier, why would many 1st-century Jews have been shocked when Jesus refused to lead a military revolt against Rome?',
  'q': '1 Maccabees (deuterocanonical) tells how Judas Maccabeus fought the Gentile rulers and rededicated the temple. In the Gospels, a crowd wants to make Jesus king by force, and Jesus tells Pilate his kingdom is not of this world. What do these texts say about the hopes around Jesus, and what do they leave unsaid?',
  'audit': 'Original presupposed (1) a specific interval (“160 years earlier”) that no cited text states, (2) that “many 1st-century Jews” were “shocked,” which no text records, and (3) a single refusal “to lead a military revolt,” whereas the Gospels record particular moments (John 6:15; Matthew 26:52; John 18:36). It also did not flag 1 Maccabees as deuterocanonical. Reworded to what the texts say, with the canon status labeled.',
  'scope': ['John 6:15', 'John 18:36', 'Luke 24:21', 'Acts 1:6-7', 'Matthew 26:51-52', 'Acts 5:36-37', 'Luke 22:36-38', 'Matthew 21:5', 'Matthew 21:9', 'Zechariah 9:9', 'John 10:22-24', 'Luke 23:2', 'Mark 15:7'],
  'parts': {
   'says': [
    ('says', 'Deuterocanonical: Mattathias calls out, “Whoever is zealous for the law and maintains the covenant, let him follow me!” and his son Judas, called Maccabaeus, then fights “the battle of Israel.”', ['1 Maccabees 2:27', '1 Maccabees 3:1-2'], DC),
    ('says', 'Deuterocanonical: After their enemies are defeated, Judas and his kindred cleanse and rededicate the sanctuary, and ordain that the dedication be kept for eight days each year from the twenty-fifth of Chislev.', ['1 Maccabees 4:36', '1 Maccabees 4:52-59'], DC),
    ('says', 'Jesus, realizing that people are about to come and make him king by force, withdraws to a mountain by himself.', ['John 6:15'], {}),
    ('says', 'When one of his companions strikes the high priest’s servant with a sword, Jesus tells him to put it back, for “all who draw the sword will die by the sword.”', ['Matthew 26:51-52'], {}),
    ('says', 'Jesus tells Pilate, “My kingdom is not of this world; if it were, My servants would fight to prevent My arrest.”', ['John 18:36'], {}),
   ],
   'tension': [
    ('says', 'Two disciples on the road to Emmaus say, “we were hoping He was the One who would redeem Israel,” and later, when the risen Jesus is with his apostles, they ask him, “will You at this time restore the kingdom to Israel?”', ["Luke 24:13", "Luke 24:21", "Acts 1:2-3", "Acts 1:6"], {'v': ('PARTIAL', 'Emmaus (24:13) and who is asking in Acts 1:6 (1:2–3) were not in the cited verses; added.')}),
    ('says', 'As Jesus approaches Jerusalem the crowds shout, “Hosanna to the Son of David!”, and Matthew quotes the prophet’s words about a king who comes “gentle and riding on a donkey” (compare Zechariah 9:9).', ["Matthew 21:1", "Matthew 21:4-5", "Matthew 21:9", "Zechariah 9:9"], {'v': ('PARTIAL', 'Matthew 21:4–5 says “the prophet” without naming Zechariah, and the setting is in 21:1; added refs and stated the comparison as the reader’s.')}),
    ('says', 'In Luke 22 Jesus tells the disciples that whoever has no sword should sell his cloak and buy one; they show him two swords, and he says, “That is enough.”', ['Luke 22:36-38'], {'v': ('PARTIAL', '“On the night of his arrest” is not shown by the cited verses; removed.')}),
    ('says', 'Gamaliel recalls Theudas and Judas the Galilean, who drew followers and perished, and whose followers were scattered.', ["Acts 5:34", "Acts 5:36-37"], {'v': ('PARTIAL', 'The speaker is named in 5:34, which was not cited; added.')}),
    ('says', 'Jesus’ accusers tell Pilate he was forbidding payment of taxes to Caesar and calling himself Christ, a king; Barabbas, whom Pilate releases, was imprisoned with rebels from an insurrection.', ["Luke 23:1-2", "Mark 15:7", "Mark 15:15"], {'v': ('PARTIAL', 'The release is in Mark 15:15 and Pilate is named in Luke 23:1; added both.')}),
   ],
   'traditions': [
    ('trad', 'The Catechism says Jesus accepted the title of Messiah “with some reserve because it was understood by some of his contemporaries in too human a sense, as essentially political.”', ['John 6:15', 'John 18:36'], trad('Catholic', 'Catechism of the Catholic Church §439', CCC('1F'), 'Jesus accepted his rightful title of Messiah, though with some reserve because it was understood by some of his contemporaries in too human a sense, as essentially political')),
    ('trad', 'The Talmud explains Hanukkah as eight days from the twenty-fifth of Kislev, instituted after the Hasmonean monarchy overcame the Greeks and a single cruse of oil lit the candelabrum for eight days.', ['John 10:22'], trad('Jewish', 'Babylonian Talmud, Shabbat 21b (Sefaria)', SHAB21B, 'On the twenty-fifth of Kislev, the days of Hanukkah are eight.…And when the Hasmonean monarchy overcame them and emerged victorious over them, they searched and found only one cruse of oil…A miracle occurred and they lit the candelabrum from it eight days')),
    ('trad', 'The Orthodox Church in America says 1 and 2 Maccabees are included in the Bible in the Orthodox Church.', ['John 10:22'], trad('Orthodox', 'Orthodox Church in America, The Orthodox Faith: Old Testament History', OCA_H, 'The Book of Esther, and those of 1 and 2 Esdras, Tobit, Judith, and 1 and 2 Maccabees which, as we have said, are included in the Bible in the Orthodox Church')),
    ('trad', 'The Church of England’s Article VI lists the First and Second Books of Maccabees among books the Church reads “for example of life and instruction of manners” but does not apply “to establish any doctrine.”', ['John 10:22'], trad('Anglican', 'Thirty-Nine Articles, Article VI (Church of England)', ART39, 'the Church doth read for example of life and instruction of manners; but yet doth it not apply them to establish any doctrine; such are these following:…The First Book of Maccabees The Second Book of Maccabees')),
    ('trad', 'The Westminster Confession says the books commonly called Apocrypha are “not being of divine inspiration” and “no part of the canon of the Scripture.”', ['John 10:22'], trad('Reformed', 'Westminster Confession of Faith 1.3 (OPC)', WCF, 'The books commonly called Apocrypha, not being of divine inspiration, are no part of the canon of the Scripture')),
   ],
   'open': [
    ('silent', 'John 10:22 names the Feast of Dedication but does not describe its origin or mention the Maccabees.', ['John 10:22-24'], {}),
    ('silent', 'The Gospels cited here do not mention Judas Maccabeus or say that anyone compared Jesus with him.', ['John 6:15', 'John 18:36', 'Luke 24:21', 'Matthew 21:9', 'Matthew 26:51-52'], {}),
   ],
   'next': [
    ('q', 'Read Luke 24:21 and Acts 1:6–7. What were the disciples hoping for, and how does Jesus answer the question in Acts?', ['Luke 24:21', 'Acts 1:6-7'], {}),
    ('q', 'Compare Matthew 26:52 with Luke 22:36–38. What does each passage say about swords, and what does each leave you wondering?', ['Matthew 26:52', 'Luke 22:36-38'], {}),
   ],
  },
 },
]
BLOCKS = think_blocks(THINK)
CUT = [
 ('era-bridge-t0', 'John 6:15 does not say who the people were or why they wanted to make Jesus king, beyond what the preceding feeding story shows.', 'Cut: John 6:14 does say the people saw the sign and called Jesus “the Prophet who is to come,” so the “silent” framing was unclear. When in doubt, cut.'),
]
ABSENCE = [
 ('era-bridge-t0.open.1', 'John 10:22–24 has no origin story or Maccabees wording', ['John 10:22-24'], r'Maccab|Judas|Hasmon|Antiochus|altar|cleans|rededicat', []),
 ('era-bridge-t0.open.2', 'No mention of Judas Maccabeus/Maccabees in the cited Gospel verses', ['John 6:15', 'John 18:36', 'Luke 24:21', 'Matthew 21:9', 'Matthew 26:51-52'], r'Maccab|Hasmon', []),
]
TN_REVIEW = [
  ('John 18:36; Luke 23:2; Acts 1:6', 'basileia, christos, kosmos — watch-list flags', 'dropped', 'Literal witnesses and BSB agree on “kingdom,” “Christ,” and “world”; no wording in the guide depends on a difference. 1 Maccabees has no Strong’s alignment, so no word notes are attempted there.'),
]
COVERAGE_NOTE = 'Coverage: Catholic, Jewish, Orthodox, Anglican, and Reformed statements confirmed. Four of the five concern canon status or the feast; only the Catechism statement addresses political expectations of the Messiah.'
