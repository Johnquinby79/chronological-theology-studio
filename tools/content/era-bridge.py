# The 400-Year Intertestamental Bridge (Second Temple Period) Go Deeper content. Verification log: docs/verification/bridge-log.md
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
ERA_ID = 'era-bridge'; ERA_TITLE = 'The 400-Year Intertestamental Bridge (Second Temple Period)'
WITNESS_NOTE = NT_WITNESSES + (' Deuterocanonical books (1–2 Maccabees, Wisdom) are quoted and checked in the World English Bible (public domain), with the KJV Apocrypha as the second witness;'
  ' no Strong’s alignment exists for them, so no translation notes are attempted there.')
JOS = 'https://sacred-texts.com/jud/josephus/'
JOS_NOTE = {'snote': 'Flavius Josephus (1st century AD), Antiquities of the Jews, William Whiston translation (1737, public domain), sacred-texts.com. An ancient primary source; claims are worded as what Josephus reports.'}
LOC_INTRO = 'https://www.loc.gov/exhibits/scrolls/intr.html'; LOC_LIB = 'https://www.loc.gov/exhibits/scrolls/libr.html'
IAA = 'https://www.deadseascrolls.org.il/learn-about-the-scrolls/introduction'
ENOCH = 'https://sacred-texts.com/bib/boe/'
ENOCH_NOTE = {'snote': 'R. H. Charles, The Book of Enoch (1917, public domain), sacred-texts.com.'}
EOTC = 'https://www.ethiopianorthodox.org/english/canonical/books.html'
OCA_HIST = OCA + 'old-testament/history'; OCA_WIS = OCA + 'old-testament/wisdom'
APOL21 = BOC + 'defense/of-the-invocation-of-saints/'; APOL24 = BOC + 'defense/of-the-mass/'
UMC = 'https://www.umc.org/en/content/articles-of-religion'
UMC_NOTE = {'snote': 'Fetched with WebFetch on 2026-12-09; direct curl requests to umc.org return HTTP 403, so the excerpt was matched against that fetched copy.'}
DC = {'tag': 'deuterocanonical'}
BLOCKS = [
# ---------------------------------------------------------------- eb-1
{ 'id': 'eb-1', 'ref': 'Late Persian & Hellenistic Shift (430–167 BCE)', 'scope': [], 'levels': {
  'observe': {
    'items': [
      ('says', 'Eliakim, Shebnah and Joah ask the Rabshakeh, “Please speak to your servants in Aramaic, since we understand it. Do not speak with us in Hebrew in the hearing of the people on the wall.”', ['2 Kings 18:26'], {'v': ('PARTIAL', '“Assyrian” and the setting come from verses not cited; matched to 18:26.')}),
      ('says', 'In the days of Artaxerxes king of Persia a letter was written to him; “it was written in Aramaic and then translated.”', ['Ezra 4:7'], {}),
      ('bg', 'Josephus reports that when Alexander went up into the temple and offered sacrifice “according to the high priest’s direction,” and that when he was shown the Book of Daniel, where “one of the Greeks should destroy the empire of the Persians,” he took himself to be the one meant.', ['Daniel 8:21'], bg('Josephus, Antiquities 11.8.5', JOS + 'ant-11.htm', 'And when he went up into the temple, he offered sacrifice to God, according to the high priest\'s direction … And when the Book of Daniel was showed him (23) wherein Daniel declared that one of the Greeks should destroy the empire of the Persians, he supposed that himself was the person intended', **JOS_NOTE, v=('PARTIAL', 'Narrowed to the excerpt’s wording.'))),
    ],
    'deeper': []},
  'understand': {
    'items': [
      ('says', 'Daniel is told that the shaggy goat “represents the king of Greece, and the large horn between his eyes is the first king.”', ['Daniel 8:21'], {'v': ('PARTIAL', '“In his vision” is not in the cited verse; removed.')}),
      ('bg', 'Josephus reports that Ptolemy Philadelphus, king of Egypt, “procured the law to be interpreted,” asking for elders “six in number out of every tribe” so that the law could be “translated out of Hebrew into Greek,” and that the work was finished “in seventy-two days.”', [], bg('Josephus, Antiquities 12.2', JOS + 'ant-12.htm', 'Philadelphus then took the kingdom of Egypt, and held it forty years within one. He procured the law to be interpreted … to have it translated out of Hebrew into Greek … elders in age, and six in number out of every tribe … which came to its conclusion in seventy-two days', **JOS_NOTE, v=('PARTIAL', '“The high priest” is not in the excerpt; removed. Excerpt extended to show Egypt.'))),
    ],
    'deeper': []},
  'interpret': {
    'items': [
      ('trad', 'The Talmud tells that “King Ptolemy of Egypt … assembled seventy-two Elders from the Sages of Israel, and put them into seventy-two separate rooms,” without telling them why, so that they could not coordinate their work.', [], trad('Jewish', 'Babylonian Talmud, Megillah 9a (Sefaria)', SEF('Megillah.9a'), 'King Ptolemy of Egypt, who assembled seventy-two Elders from the Sages of Israel, and put them into seventy-two separate rooms, and did not reveal to them for what purpose he assembled them, so that they would not coordinate their responses')),
      ('trad', 'The Orthodox Church in America’s catechetical text says the Orthodox biblical listing “is generally that of the Septuagint, the Greek translation of the Hebrew Bible.”', [], trad('Eastern Orthodox', 'OCA, The Orthodox Faith, Vol. I: “Old Testament: History”', OCA_HIST, 'In the biblical listing of the Orthodox Church, which is generally that of the Septuagint, the Greek translation of the Hebrew Bible')),
      ('trad', 'The Catechism of the Catholic Church (213) says “the Greek Septuagint translation of the Hebrew Scriptures, and following it the Church’s Tradition,” understood the divine name I AM to mean that “God is the fullness of Being.”', ['Exodus 3:14'], trad('Catholic', 'Catechism of the Catholic Church 213', CCC('16'), 'The revelation of the ineffable name "I AM WHO AM" contains then the truth that God alone IS. the Greek Septuagint translation of the Hebrew Scriptures, and following it the Church\'s Tradition, understood the divine name in this sense: God is the fullness of Being', v=('PARTIAL', 'Excerpt extended to include “I AM WHO AM.”'))),
    ],
    'deeper': []},
  'connect': {
    'threads': ['kingdom'],
    'items': [
      ('says', 'Daniel speaks of forces that will “desecrate the temple fortress,” “abolish the daily sacrifice and set up the abomination of desolation”; Jesus later refers to “the abomination of desolation, spoken of by the prophet Daniel.”', ['Daniel 11:31', 'Matthew 24:15'], {}),
    ],
    'deeper': []},
  'reflect': {
    'items': [
      ('q', 'The Hebrew Scriptures were being read in Aramaic and Greek by this period. What is gained, and what might be lost, when Scripture is read in translation (including the one you read)?', ['Ezra 4:7'], {}),
    ],
    'deeper': []},
}},
# ---------------------------------------------------------------- eb-2
{ 'id': 'eb-2', 'ref': 'Maccabean Revolt & Hasmoneans (167–63 BCE)', 'scope': [], 'levels': {
  'observe': {
    'items': [
      ('bg', 'Josephus names Mattathias of Modin, “a priest of the order of Joarib,” whose five sons included “Judas, who was called Maccabeus,” as the man who resisted Antiochus’s ban on the Jewish laws.', ['1 Maccabees 2:1'], bg('Josephus, Antiquities 12.6.1', JOS + 'ant-12.htm', 'UPON ANTIOCHUS\'S PROHIBITION TO THE JEWS TO MAKE USE OF THE LAWS OF THEIR COUNTRY MATTATHIAS, THE SON OF ASAMONEUS, ALONE DESPISED THE KING … one whose name was Mattathias, who dwelt at Modin, the son of John, the son of Simeon, the son of Asamoneus, a priest of the order of Joarib … He had five sons … and Judas, who was called Maccabeus', **JOS_NOTE, v=('PARTIAL', 'Excerpt extended to the chapter heading that names Antiochus’s prohibition.'))),
      ('bg', 'Josephus reports that Judas “celebrated the festival of the restoration of the sacrifices of the temple for eight days,” that it became a law for later generations, and that “from that time to this we celebrate this festival, and call it Lights.”', ['1 Maccabees 4:59'], bg('Josephus, Antiquities 12.7.7', JOS + 'ant-12.htm', 'Now Judas celebrated the festival of the restoration of the sacrifices of the temple for eight days … And from that time to this we celebrate this festival, and call it Lights', **JOS_NOTE)),
      ('bg', 'Josephus says that by this time “there were three sects among the Jews”: the Pharisees, the Sadducees, and the Essenes.', ['Acts 23:8'], bg('Josephus, Antiquities 13.5.9', JOS + 'ant-13.htm', 'At this time there were three sects among the Jews, who had different opinions concerning human actions; the one was called the sect of the Pharisees, another the sect of the Sadducees, and the other the sect of the Essens', **JOS_NOTE, v=('PARTIAL', 'Jonathan is not named in the excerpt; removed.'))),
    ],
    'deeper': []},
  'understand': {
    'items': [
      ('bg', 'Josephus says the desolation of the temple under Antiochus “came to pass according to the prophecy of Daniel.”', ['Daniel 11:31'], bg('Josephus, Antiquities 12.7.6', JOS + 'ant-12.htm', 'And this desolation came to pass according to the prophecy of Daniel', **JOS_NOTE)),
      ('bg', 'Josephus summarizes the Sadducees’ teaching as “That souls die with the bodies.”', ['Acts 23:8'], bg('Josephus, Antiquities 18.1.4', JOS + 'ant-18.htm', 'But the doctrine of the Sadducees is this: That souls die with the bodies', **JOS_NOTE)),
      ('says', 'Acts says, “the Sadducees say that there is neither a resurrection nor angels nor spirits, but the Pharisees acknowledge them all.”', ['Acts 23:8'], {}),
    ],
    'deeper': []},
  'interpret': {
    'items': [
      ('trad', 'The Talmud explains Hanukkah this way: “When the Greeks entered the Sanctuary they defiled all the oils,” and when the Hasmoneans prevailed they found “only one cruse of oil” with the High Priest’s seal, enough for one day; “A miracle occurred and they lit the candelabrum from it eight days.”', ['1 Maccabees 4:50'], trad('Jewish', 'Babylonian Talmud, Shabbat 21b (Sefaria)', SEF('Shabbat.21b'), 'When the Greeks entered the Sanctuary they defiled all the oils that were in the Sanctuary by touching them. And when the Hasmonean monarchy overcame them and emerged victorious over them, they searched and found only one cruse of oil that was placed with the seal of the High Priest … A miracle occurred and they lit the candelabrum from it eight days')),
    ],
    'deeper': []},
  'connect': {
    'threads': ['sacred-space'],
    'items': [
      ('says', 'John records that Jesus was in Jerusalem at “the Feast of Dedication”; “It was winter.”', ['John 10:22-23'], {}),
    ],
    'deeper': []},
  'reflect': {
    'items': [
      ('q', 'Pharisees and Sadducees disagreed about resurrection (Acts 23:8). Why might a question like that divide a community, and how do the Gospels show Jesus engaging it (Matthew 22:23-33)?', ['Acts 23:8', 'Matthew 22:23-33'], {}),
    ],
    'deeper': []},
}},
# ---------------------------------------------------------------- eb-3
{ 'id': 'eb-3', 'ref': 'Second Temple Literature (1 Enoch, Dead Sea Scrolls)', 'scope': ['Genesis 5:21-24'], 'levels': {
  'observe': {
    'items': [
      ('bg', 'In 1947 Bedouin shepherds searching for a stray goat in the Judean Desert found jars of ancient scrolls in a cave; the search that followed produced “thousands of scroll fragments from eleven caves.”', [], bg('Library of Congress, “Scrolls from the Dead Sea” exhibition: Introduction', LOC_INTRO, 'In 1947, young Bedouin shepherds, searching for a stray goat in the Judean Desert, entered a long-untouched cave and found jars filled with ancient scrolls … eventually produced thousands of scroll fragments from eleven caves')),
      ('bg', 'The Israel Antiquities Authority dates the Qumran scrolls from “the third century bce” to the first century, “before the destruction of the Second Temple in 70 ce”; most are in Hebrew, “about 15 % were written in Aramaic and several in Greek.”', [], bg('Israel Antiquities Authority, Leon Levy Dead Sea Scrolls Digital Library: Introduction', IAA, 'Scroll dates range from the third century bce (mid–Second Temple period) to the first century of the Common Era, before the destruction of the Second Temple in 70 ce . While Hebrew is the most frequently used language in the Scrolls, about 15 % were written in Aramaic and several in Greek')),
      ('bg', 'Among the scrolls are “partial or complete copies of every book in the Hebrew Bible (except the book of Esther).”', [], bg('Israel Antiquities Authority, Leon Levy Dead Sea Scrolls Digital Library: Introduction', IAA, 'Among the Scrolls are partial or complete copies of every book in the Hebrew Bible (except the book of Esther)')),
      ('bg', 'Extra-canonical: The Library of Congress calls Enoch “one of the most important apocryphic works of the Second Temple Period”; most of it was probably first written in Aramaic, and Qumran Cave 4 “has finally provided parts of the Aramaic original.”', ['Genesis 5:21-24'], bg('Library of Congress, “Scrolls from the Dead Sea”: The Qumran Library (The Enoch Scroll)', LOC_LIB, 'One of the most important apocryphic works of the Second Temple Period is Enoch … The original language of most of this work was, in all likelihood, Aramaic … The discovery of the texts from Qumran Cave 4 has finally provided parts of the Aramaic original', tag='extra-canonical')),
    ],
    'deeper': []},
  'understand': {
    'items': [
      ('bg', 'Extra-canonical: In 1 Enoch 46 the seer sees “One who had a head of days” and with him “another being whose countenance had the appearance of a man,” and asks about “that Son of Man.”', ['Daniel 7:13'], bg('1 Enoch 46:1-2 (R. H. Charles, 1917)', ENOCH + 'boe049.htm', 'And there I saw One who had a head of days … And with Him was another being whose countenance had the appearance of a man … concerning that Son of Man', tag='extra-canonical', **ENOCH_NOTE)),
      ('bg', 'Extra-canonical: 1 Enoch 51 says that “in those days shall the earth also give back that which has been entrusted to it, And Sheol also shall give back that which it has received.”', ['Daniel 12:2'], bg('1 Enoch 51:1 (R. H. Charles, 1917)', ENOCH + 'boe054.htm', 'And in those days shall the earth also give back that which has been entrusted to it, And Sheol also shall give back that which it has received', tag='extra-canonical', **ENOCH_NOTE)),
      ('says', 'Daniel sees “One like the Son of Man coming with the clouds of heaven,” and Daniel 12 says that “many who sleep in the dust of the earth will awake, some to everlasting life, but others to shame and everlasting contempt.”', ['Daniel 7:13', 'Daniel 12:2'], {'v': ('PARTIAL', 'The speaker in 12:2 is not in the cited verse.')}),
      ('bg', 'Historical background (views differ): The group behind the “sectarian” scrolls “is believed by many to be the Essenes,” while “other scholars … state that there is too little evidence” that one sect produced all of them.', [], bg('Library of Congress, “Scrolls from the Dead Sea”: The Qumran Library', LOC_LIB, 'While the group producing the sectarian scrolls is believed by many to be the Essenes, there are other scholars who state that there is too little evidence to support the view that one sect produced all of the sectarian material')),
    ],
    'deeper': []},
  'interpret': {
    'items': [
      ('trad', 'The Ethiopian Orthodox Tewahedo Church’s list of Old Testament books includes Enoch (and Jubilees).', ['Jude 1:14'], trad('Ethiopian Orthodox', 'Ethiopian Orthodox Tewahedo Church, “The Canonical Books”', EOTC, '13. Jublee 14. Enoch')),
      ('trad', 'The Catechism of the Catholic Church (120) gives the list of Old Testament books; 1 Enoch is not among them.', ['Jude 1:14'], trad('Catholic', 'Catechism of the Catholic Church 120', CCC('R'), 'The Old Testament: Genesis, Exodus, Leviticus, Numbers, Deuteronomy', snote='Absence of Enoch from the list checked by script (text search of the fetched page finds no “Enoch”).')),
    ],
    'deeper': []},
  'connect': {
    'threads': ['apocalyptic'],
    'items': [
      ('says', 'Jude quotes “Enoch, the seventh from Adam”: “Behold, the Lord is coming with myriads of His holy ones.”', ['Jude 1:14-15'], {}),
    ],
    'deeper': []},
  'reflect': {
    'items': [
      ('q', 'Jude quotes Enoch (Jude 1:14-15), yet most churches do not include 1 Enoch in their Bibles. What is the difference between quoting a book and treating it as Scripture?', ['Jude 1:14-15'], {}),
    ],
    'deeper': []},
}},
# ---------------------------------------------------------------- eb-4
{ 'id': 'eb-4', 'ref': 'Roman Rule & Herod the Great (63–4 BCE)', 'scope': [], 'levels': {
  'observe': {
    'items': [
      ('bg', 'Josephus reports that “Pompey went into” the temple and saw “that which it was unlawful for any other men to see but only for the high priests,” yet “did Pompey touch nothing” of its treasures.', [], bg('Josephus, Antiquities 14.4.4', JOS + 'ant-14.htm', 'for Pompey went into it, and not a few of those that were with him also, and saw all that which it was unlawful for any other men to see but only for the high priests … yet did Pompey touch nothing of all this', **JOS_NOTE, v=('PARTIAL', 'The capture is not in the excerpt; narrowed.'))),
      ('bg', 'Josephus says Herod went to Rome and “obtained of the senate and of Caesar to be made king of the Jews.”', ['Matthew 2:1'], bg('Josephus, Antiquities 14.14 (chapter heading)', JOS + 'ant-14.htm', 'OBTAINED OF THE SENATE AND OF CAESAR TO BE MADE KING OF THE JEWS', **JOS_NOTE)),
      ('bg', 'Josephus reports that “in the eighteenth year of his reign” Herod undertook “to build of himself the temple of God,” and to “make it larger in compass.”', ['John 2:20'], bg('Josephus, Antiquities 15.11.1', JOS + 'ant-15.htm', 'AND now Herod, in the eighteenth year of his reign, and after the acts already mentioned, undertook a very great work, that is, to build of himself the temple of God, (22) and make it larger in compass', **JOS_NOTE, v=('PARTIAL', 'Narrowed to the excerpt; excerpt extended.'))),
    ],
    'deeper': []},
  'understand': {
    'items': [
      ('says', 'Jesus was born in Bethlehem “during the time of King Herod.”', ['Matthew 2:1'], {}),
      ('says', 'In John, the Jews reply to Jesus, “This temple took forty-six years to build.”', ['John 2:20'], {}),
      ('bg', 'Josephus reports that “Judea was full of robberies,” and whoever headed a band “was created a king immediately.”', [], bg('Josephus, Antiquities 17.10.8', JOS + 'ant-17.htm', 'And now Judea was full of robberies; and as the several companies of the seditious lighted upon any one to head them, he was created a king immediately', **JOS_NOTE, v=('PARTIAL', '“After Herod’s death” is not in the excerpt; removed.'))),
      ('bg', 'Josephus says Judas the Galilean (“a Gaulonite”) and a Pharisee named Sadduc urged revolt, saying “this taxation was no better than an introduction to slavery,” and that Judas founded a “fourth sect” who say “God is to be their only Ruler and Lord.”', ['Acts 5:37'], bg('Josephus, Antiquities 18.1.1, 18.1.6', JOS + 'ant-18.htm', 'Yet was there one Judas, a Gaulonite … taking with him Sadduc, (2) a Pharisee, became zealous to draw them to a revolt, who both said that this taxation was no better than an introduction to slavery … But of the fourth sect of Jewish philosophy, Judas the Galilean was the author … and say that God is to be their only Ruler and Lord', **JOS_NOTE, v=('PARTIAL', '“Roman” is not in the excerpt; removed.'))),
      ('says', 'Gamaliel recalls that “Judas the Galilean appeared in the days of the census and drew away people after him. He too perished.”', ['Acts 5:34', 'Acts 5:37'], {}),
    ],
    'deeper': []},
  'interpret': {
    'items': [
      ('trad', 'The Talmud says of Herod’s temple: “One who has not seen Herod’s building has never seen a beautiful building in his life.”', ['John 2:20'], trad('Jewish', 'Babylonian Talmud, Bava Batra 4a (Sefaria)', SEF('Bava_Batra.4a'), 'The Sages say: One who has not seen Herod’s building has never seen a beautiful building in his life')),
    ],
    'deeper': []},
  'connect': {
    'threads': ['kingdom', 'sacred-space'],
    'items': [
      ('says', 'Luke 2 opens: “In those days a decree went out from Caesar Augustus that a census should be taken of the whole empire.”', ['Luke 2:1'], {'v': ('PARTIAL', '“Dates Jesus’s birth” is not in the cited verse.')}),
    ],
    'deeper': []},
  'reflect': {
    'items': [
      ('q', 'Josephus describes would-be kings and tax revolts before Jesus’s ministry (Acts 5:37). How might that background shape how crowds heard the words “kingdom of God”?', ['Acts 5:37', 'Mark 1:15'], {}),
    ],
    'deeper': []},
}},
# ---------------------------------------------------------------- eb-5
{ 'id': 'eb-5', 'ref': '1 Maccabees 1–16', 'scope': ['1 Maccabees 1-16'], 'levels': {
  'observe': {
    'items': [
      ('says', 'Deuterocanonical: 1 Maccabees introduces “Antiochus Epiphanes, son of Antiochus the king, who had been a hostage at Rome.”', ['1 Maccabees 1:10'], {'tag': 'deuterocanonical'}),
      ('says', 'Deuterocanonical: “On the fifteenth day of Chislev, in the one hundred forty fifth year, they built an abomination of desolation upon the altar.”', ['1 Maccabees 1:54'], {'tag': 'deuterocanonical'}),
      ('says', 'Deuterocanonical: Mattathias, a priest who lived at Modin, answers with a loud voice, “I and my sons and my kindred will walk in the covenant of our fathers.”', ['1 Maccabees 2:1', '1 Maccabees 2:19-20'], {'tag': 'deuterocanonical', 'v': ('PARTIAL', '“The king’s officers” are in verses not cited.')}),
      ('says', 'Deuterocanonical: They decide, “Whoever comes against us to battle on the Sabbath day, let’s fight against him.”', ['1 Maccabees 2:41'], {'tag': 'deuterocanonical', 'v': ('PARTIAL', 'Who “they” are is in verses not cited.')}),
    ],
    'deeper': []},
  'understand': {
    'items': [
      ('says', 'Deuterocanonical: On the twenty-fifth of Chislev they offer sacrifice on the new altar, celebrate “the dedication of the altar eight days,” and ordain that these days be kept “from year to year for eight days.”', ['1 Maccabees 4:52-53', '1 Maccabees 4:56', '1 Maccabees 4:59'], {'tag': 'deuterocanonical', 'v': ('PARTIAL', 'Matched to WEB “ordained.”')}),
      ('silent', 'Deuterocanonical: 1 Maccabees says they lit the lamps on the lampstand, but it does not mention a single cruse of oil lasting eight days; that account is told in the Talmud (Shabbat 21b).', ['1 Maccabees 4:36-59'], {'tag': 'deuterocanonical', 'v': ('PARTIAL', 'Narrowed to the cited source.')}),
      ('says', 'Deuterocanonical: The book twice looks ahead to a prophet: the stones of the defiled altar are stored “until a prophet would come,” and Simon is made leader and high priest “until there should arise a faithful prophet.”', ["1 Maccabees 4:45-46", "1 Maccabees 14:41"], {'tag': 'deuterocanonical', 'v': ('PARTIAL', '“Defiled” is in 4:45 (added); interpretive framing narrowed.')}),
      ('says', 'Deuterocanonical: Judas sends envoys to Rome “to establish friendship and alliance with them.”', ['1 Maccabees 8:17'], {'tag': 'deuterocanonical'}),
    ],
    'deeper': []},
  'interpret': {
    'items': [
      ('trad', 'The Catechism of the Catholic Church (120) lists “1 and 2 Maccabees” among the books of the Old Testament.', ['1 Maccabees 1:1'], trad('Catholic', 'Catechism of the Catholic Church 120', CCC('R'), 'Ezra and Nehemiah, Tobit, Judith, Esther, 1 and 2 Maccabees')),
      ('trad', 'The Orthodox Church in America’s catechetical text says these books, including 1 and 2 Maccabees, “are considered by the Orthodox as genuine parts of the Bible.”', ['1 Maccabees 1:1'], trad('Eastern Orthodox', 'OCA, The Orthodox Faith, Vol. I: “Old Testament: History”', OCA_HIST, 'Also, the so-called apocryphal books, listed above after Esther, are considered by the Orthodox as genuine parts of the Bible')),
      ('trad', 'The Thirty-Nine Articles (Anglican, Article VI) list “The First Book of Maccabees” among books the Church reads “for example of life and instruction of manners; but yet doth it not apply them to establish any doctrine.”', ['1 Maccabees 1:1'], trad('Anglican', 'Thirty-Nine Articles, Article VI', ART39, 'the Church doth read for example of life and instruction of manners; but yet doth it not apply them to establish any doctrine … The First Book of Maccabees')),
      ('trad', 'The Westminster Confession (Reformed, 1.3) says “The books commonly called Apocrypha, not being of divine inspiration, are no part of the canon of the Scripture.”', ['1 Maccabees 1:1'], trad('Reformed', 'Westminster Confession of Faith 1.3', WCF, 'The books commonly called Apocrypha, not being of divine inspiration, are no part of the canon of the Scripture')),
      ('trad', 'The United Methodist Articles of Religion (Article V) define Holy Scripture as “those canonical books of the Old and New Testament of whose authority was never any doubt in the church”; the list that follows does not include the Maccabees.', ['1 Maccabees 1:1'], trad('Methodist', 'United Methodist Articles of Religion, Article V', UMC, 'In the name of the Holy Scripture we do understand those canonical books of the Old and New Testament of whose authority was never any doubt in the church', snote=UMC_NOTE['snote'] + ' A text search of the fetched page finds no “Maccabees.”')),
    ],
    'deeper': []},
  'connect': {
    'threads': ['sacred-space', 'covenants'],
    'items': [
      ('says', 'Daniel speaks of “the abomination of desolation”; 1 Maccabees uses the same phrase for what was built on the altar; Jesus refers to “the abomination of desolation, spoken of by the prophet Daniel.”', ['Daniel 11:31', '1 Maccabees 1:54', 'Matthew 24:15'], {'tag': 'deuterocanonical'}),
      ('says', 'John records that Jesus was in Jerusalem at “the Feast of Dedication.”', ['John 10:22'], {}),
    ],
    'deeper': []},
  'reflect': {
    'items': [
      ('q', 'Mattathias says, “I and my sons and my kindred will walk in the covenant of our fathers” (1 Maccabees 2:20). What pressures today push people to give up what they believe, and what helps them hold on?', ['1 Maccabees 2:19-22'], {'tag': 'deuterocanonical'}),
    ],
    'deeper': []},
}},
# ---------------------------------------------------------------- eb-6
{ 'id': 'eb-6', 'ref': '2 Maccabees 1–15', 'scope': ['2 Maccabees 1-15'], 'levels': {
  'observe': {
    'items': [
      ('says', 'Deuterocanonical: The author says he is abridging into one book what “Jason of Cyrene” set out “in five books.”', ['2 Maccabees 2:23'], {'tag': 'deuterocanonical'}),
      ('says', 'Deuterocanonical: Eleazar, “one of the principal scribes,” well advanced in years, is compelled to eat swine’s flesh.', ['2 Maccabees 6:18'], {'tag': 'deuterocanonical'}),
      ('says', 'Deuterocanonical: Seven brothers and their mother are taken at the king’s command and tortured to compel them to eat swine’s flesh.', ['2 Maccabees 7:1'], {'tag': 'deuterocanonical'}),
      ('says', 'Deuterocanonical: The sanctuary is cleansed on the twenty-fifth of Chislev, and they observe “eight days with gladness in the manner of the feast of tabernacles.”', ['2 Maccabees 10:5-6'], {'tag': 'deuterocanonical'}),
    ],
    'deeper': []},
  'understand': {
    'items': [
      ('says', 'Deuterocanonical: One of the brothers says “at the last gasp,” “the King of the world will raise us who have died for his laws up to an everlasting renewal of life.”', ['2 Maccabees 7:9'], {'tag': 'deuterocanonical', 'v': ('PARTIAL', '“The second” is in 7:7, not cited; matched to WEB.')}),
      ('says', 'Deuterocanonical: The mother urges her child to recognize “that God made them not of things that were.”', ['2 Maccabees 7:28'], {'tag': 'deuterocanonical', 'v': ('PARTIAL', 'WEB “my child.”')}),
      ('says', 'Deuterocanonical: Judas sends money to Jerusalem “to offer a sacrifice for sin,” and the text says, “if he wasn’t expecting that those who had fallen would rise again, it would be superfluous and idle to pray for the dead.”', ["2 Maccabees 12:42-44"], {'tag': 'deuterocanonical', 'v': ('PARTIAL', 'Judas is named in 12:42 (added).')}),
      ('says', 'Deuterocanonical: In a dream, Onias the former high priest says of a man who appears, “This is … he who prays much for the people and the holy city.”', ["2 Maccabees 15:12-14"], {'tag': 'deuterocanonical', 'v': ('PARTIAL', 'The man appears in 15:13 (added).')}),
      ('says', 'Deuterocanonical: Near the end the author writes, “If I have written well and to the point in my story, this is what I myself desired; but if it’s poorly done and mediocre, this is the best I could do.”', ['2 Maccabees 15:38'], {'tag': 'deuterocanonical', 'v': ('PARTIAL', '15:38 is not the last verse.')}),
    ],
    'deeper': []},
  'interpret': {
    'items': [
      ('trad', 'The Catechism of the Catholic Church (992) cites the Maccabean martyrs as an expression of faith in the resurrection: “The King of the universe will raise us up to an everlasting renewal of life.”', ['2 Maccabees 7:9'], trad('Catholic', 'Catechism of the Catholic Church 992', CCC('2H'), 'In their trials, the Maccabean martyrs confessed: The King of the universe will raise us up to an everlasting renewal of life')),
      ('trad', 'The Catechism (297) quotes the mother of seven sons as Scripture’s witness to “creation ‘out of nothing.’”', ['2 Maccabees 7:28'], trad('Catholic', 'Catechism of the Catholic Church 297', CCC('19'), 'Scripture bears witness to faith in creation "out of nothing" as a truth full of promise and hope. Thus the mother of seven sons encourages them for martyrdom')),
      ('trad', 'The Catechism (1032) says, “This teaching is also based on the practice of prayer for the dead, already mentioned in Sacred Scripture,” quoting 2 Maccabees 12.', ['2 Maccabees 12:45'], trad('Catholic', 'Catechism of the Catholic Church 1032', CCC('2N'), 'This teaching is also based on the practice of prayer for the dead, already mentioned in Sacred Scripture: "Therefore Judas Maccabeus] made atonement for the dead, that they might be delivered from their sin."', v=('PARTIAL', 'The subject of “this teaching” is in 1031, not in the excerpt; quoted as written. Excerpt extended to the 2 Maccabees quotation.'))),
      ('trad', 'The Apology of the Augsburg Confession (Lutheran) says no testimony about the dead praying is in the Scriptures “except the dream taken from the Second Book of Maccabees, 15:14,” and that even so it does not follow that saints “are to be invoked.”', ['2 Maccabees 15:14'], trad('Lutheran', 'Apology of the Augsburg Confession, Article XXI', APOL21, 'no testimony concerning the praying of the dead is extant in the Scriptures, except the dream taken from the Second Book of Maccabees, 15:14 … yet it does not follow that they are to be invoked')),
      ('trad', 'The Apology (Article XXIV) adds that the ancients “speak of prayer for the dead, which we do not prohibit,” while rejecting the Mass applied on behalf of the dead.',['2 Maccabees 12:44'], trad('Lutheran', 'Apology of the Augsburg Confession, Article XXIV', APOL24, 'we know that the ancients speak of prayer for the dead, which we do not prohibit; but we disapprove of the application ex opere operato of the Lord’s Supper on behalf of the dead')),
      ('trad', 'The Thirty-Nine Articles (Anglican, Article VI) place “The Second Book of Maccabees” among books read “for example of life” but not used “to establish any doctrine”; the Westminster Confession (1.3) says the Apocrypha are “no part of the canon.”', ['2 Maccabees 1:1'], trad('Anglican / Reformed', 'Thirty-Nine Articles, Article VI; Westminster Confession 1.3', ART39, 'but yet doth it not apply them to establish any doctrine … The Second Book of Maccabees', snote='The Westminster phrase is matched in the eb-5 entry for WCF 1.3.')),
      ('trad', 'The Mishnah lists among those with no share in the World-to-Come “One who says: There is no resurrection of the dead derived from the Torah.”', ['Daniel 12:2'], trad('Jewish', 'Mishnah Sanhedrin 10:1 (Sefaria)', SEF('Mishnah_Sanhedrin.10.1'), 'One who says: There is no resurrection of the dead derived from the Torah')),
    ],
    'deeper': []},
  'connect': {
    'threads': ['apocalyptic', 'sacred-space'],
    'items': [
      ('says', 'Hebrews says that “others were tortured and refused their release, so that they might gain a better resurrection,” and Daniel says many who sleep in the dust “will awake.”', ['Hebrews 11:35', 'Daniel 12:2'], {'v': ('PARTIAL', 'Matched to text.')}),
    ],
    'deeper': []},
  'reflect': {
    'items': [
      ('q', 'The brothers in 2 Maccabees 7 face death with hope in resurrection. How does hope about the future change the way a person faces suffering now?', ['2 Maccabees 7:9'], {'tag': 'deuterocanonical'}),
    ],
    'deeper': []},
}},
# ---------------------------------------------------------------- eb-7
{ 'id': 'eb-7', 'ref': 'Wisdom of Solomon 1–19', 'scope': ['Wisdom 1-19'], 'levels': {
  'observe': {
    'items': [
      ('says', 'Deuterocanonical: The speaker prays, “You chose me to be king of your people,” and “You gave a command to build a sanctuary on your holy mountain.”', ['Wisdom 9:7-8'], {'tag': 'deuterocanonical'}),
      ('silent', 'Deuterocanonical: The book never names Solomon; the speaker presents himself as the king chosen to build the sanctuary.', ['Wisdom 1-19'], {'tag': 'deuterocanonical'}),
      ('says', 'Deuterocanonical: “I prayed, and understanding was given to me. I asked, and a spirit of wisdom came to me.”', ['Wisdom 7:7'], {'tag': 'deuterocanonical'}),
    ],
    'deeper': []},
  'understand': {
    'items': [
      ('says', 'Deuterocanonical: “God created man for incorruption, and made him an image of his own everlastingness; but death entered into the world by the envy of the devil.”', ['Wisdom 2:23-24'], {'tag': 'deuterocanonical'}),
      ('says', 'Deuterocanonical: “The souls of the righteous are in the hand of God, and no torment will touch them”; “their hope is full of immortality.”', ['Wisdom 3:1', 'Wisdom 3:4'], {'tag': 'deuterocanonical'}),
      ('says', 'Deuterocanonical: Wisdom is “a breath of the power of God” and “a reflection of everlasting light, an unspotted mirror of the working of God, and an image of his goodness.”', ["Wisdom 7:24-26"], {'tag': 'deuterocanonical', 'v': ('PARTIAL', 'Wisdom is named as the subject in 7:24 (added).')}),
      ('says', 'Deuterocanonical: “From the greatness of the beauty of created things, mankind forms the corresponding perception of their Maker,” and “the devising of idols was the beginning of fornication.”', ['Wisdom 13:5', 'Wisdom 14:12'], {'tag': 'deuterocanonical'}),
    ],
    'deeper': []},
  'interpret': {
    'items': [
      ('trad', 'The Catechism of the Catholic Church (32), on coming to know God from “the world’s order and beauty,” cites Romans 1:19-20 and Wisdom 13:1-9.', ['Romans 1:20', 'Wisdom 13:1-9'], trad('Catholic', 'Catechism of the Catholic Church 32 and note', CCC('A'), 'starting from movement, becoming, contingency, and the world\'s order and beauty, one can come to a knowledge of God … Rom 1:19-20; cf., Acts 14:15, 17; 17:27-28; Wis 13:1-9')),
      ('trad', 'The Orthodox Church in America’s catechetical text says that of the later wisdom books, “only the Wisdom of Solomon … is read liturgically in the Orthodox Church.”', ['Wisdom 1:1'], trad('Eastern Orthodox', 'OCA, The Orthodox Faith, Vol. I: “Old Testament: Wisdom”', OCA_WIS, 'only the Wisdom of Solomon, which is considered to be the last of them written, is read liturgically in the Orthodox Church')),
      ('trad', 'The Thirty-Nine Articles (Anglican, Article VI) list “The Book of Wisdom” among books read “for example of life and instruction of manners” but not used “to establish any doctrine.”', ['Wisdom 1:1'], trad('Anglican', 'Thirty-Nine Articles, Article VI', ART39, 'the Church doth read for example of life and instruction of manners; but yet doth it not apply them to establish any doctrine … The Book of Wisdom')),
      ('trad', 'The Westminster Confession (Reformed, 1.3) says the Apocrypha are “no part of the canon of the Scripture” and are not to be used “otherwise … than other human writings.”', ['Wisdom 1:1'], trad('Reformed', 'Westminster Confession of Faith 1.3', WCF, 'are no part of the canon of the Scripture, and therefore are of no authority in the church of God, nor to be any otherwise approved, or made use of, than other human writings')),
    ],
    'deeper': []},
  'connect': {
    'threads': ['sacred-space'],
    'items': [
      ('says', 'Wisdom calls wisdom “a reflection of everlasting light”; Hebrews calls the Son “the radiance of God’s glory and the exact representation of His nature.”', ["Wisdom 7:24", "Wisdom 7:26", "Hebrews 1:3"], {'tag': 'deuterocanonical', 'v': ('PARTIAL', 'Subject named in 7:24 (added).')}),
      ('says', 'Wisdom says the Maker is perceived “from the greatness of the beauty of created things”; Romans says God’s invisible qualities “have been clearly seen, being understood from His workmanship.”', ['Wisdom 13:5', 'Romans 1:20'], {'tag': 'deuterocanonical', 'v': ('PARTIAL', 'Paul is named in Romans 1:1, not cited.')}),
      ('says', 'Wisdom says God “made him an image of his own everlastingness”; Genesis says God created man “in His own image.”', ['Wisdom 2:23', 'Genesis 1:27'], {'tag': 'deuterocanonical'}),
    ],
    'deeper': []},
  'reflect': {
    'items': [
      ('q', 'Wisdom 13 and Romans 1 both say creation points to its Maker. What in the natural world has made you think about God?', ['Wisdom 13:1-5', 'Romans 1:20'], {'tag': 'deuterocanonical'}),
    ],
    'deeper': []},
}},
]

# ---------------------------------------------------------------- verification records (log only; not shown on the page)
CUT = [
  ('eb-1', 'Aramaic as the common administrative language of the Persian Empire; dates and extent of Alexander’s conquests; Hellenization of Judea', 'Not drafted: no reference work (Britannica, Jewish Encyclopedia article pages, Anchor Yale) could be fetched for verbatim matching; only Scripture, Josephus and the Talmud were used.'),
  ('eb-2', 'BCE dates for the revolt (167) and the rededication (164)', 'Not drafted: the fetched sources give Seleucid-era years or none; no fetchable reference gives the BCE conversion verbatim.'),
  ('eb-3', 'Dating of the sections of 1 Enoch; which parts of 1 Enoch were found at Qumran', 'Not drafted: no fetchable reference states this verbatim (the Library of Congress page gives only one fragment’s copy date).'),
  ('eb-4', 'BCE dates for Pompey’s entry (63) and Herod’s death (4)', 'Not drafted: Josephus dates by consuls and Olympiads; no fetchable reference gives the BCE dates verbatim.'),
  ('eb-7', 'Date and place of composition of Wisdom', 'Not drafted: no fetchable reference states it verbatim. (The block’s existing page note, “commonly dated 1st c. BCE,” was not touched.)'),
]
ABSENCE = [
  ('eb-5.understand.2', '1 Maccabees 4:36-59 never mentions oil or a cruse', ['1 Maccabees 4:36-59'], r'\boil\b|cruse', []),
  ('eb-7.observe.2', 'Wisdom never names Solomon', ['Wisdom 1-19'], r'Solomon', []),
]
TN_REVIEW = []
COVERAGE_NOTE = ('No translation notes: eb-1, eb-2 and eb-4 are historical background, eb-3 quotes 1 Enoch in English only, and the deuterocanonical books have no Strong’s alignment. '
  'Coverage by block: eb-1 Jewish, Orthodox, Catholic; eb-2 Jewish only; eb-3 Ethiopian Orthodox, Catholic; eb-4 Jewish only; '
  'eb-5 Catholic, Orthodox, Anglican, Reformed, Methodist; eb-6 Catholic, Lutheran, Anglican/Reformed, Jewish; eb-7 Catholic, Orthodox, Anglican, Reformed. '
  'Gaps: no Christian confessional text treats the events of eb-2 or eb-4; no Jewish statement on 1 Enoch, 1 Maccabees as a book, or Wisdom; '
  'no Protestant statement on 1 Enoch; no Lutheran statement for eb-5 or eb-7; no Methodist statement for eb-6 or eb-7 beyond Article V (eb-5).')
