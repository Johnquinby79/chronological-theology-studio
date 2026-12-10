# Era 5 (Exile & Return) "Think it through" guides. Verification log: docs/verification/tit-era-5-log.md
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tit_common import *
ERA_ID = 'era-5'; ERA_TITLE = 'Era 5 (Exile & Return): Think it through'; WITNESS_NOTE = OT_WITNESSES
CHUL139B = SEF('Chullin.139b'); AVOT32 = SEF('Pirkei_Avot.3.2')
USCCB_EST = 'https://bible.usccb.org/bible/esther/0'
THINK = [
 {
  'id': 'era-5-t0',
  'orig': 'Why is God’s name never mentioned once in the entire book of Esther? What theological point does that silence make?',
  'q': 'The Hebrew book of Esther never names God, though the longer Greek version, read as Scripture in Catholic and Orthodox churches, adds prayers that do. What does the Hebrew text say about fasting, timing, and reversal, and what does it leave unsaid?',
  'audit': 'Original presupposed (1) that God is unnamed in “the entire book of Esther,” which is true of the Hebrew text but not of the Greek version with its additions (deuterocanonical for Catholics and Orthodox), and (2) that the silence makes a deliberate “theological point,” which the text does not state. Reworded to the Hebrew text’s own content and to what it leaves unsaid; the Greek additions are identified as deuterocanonical.',
  'scope': ['Esther 3:7', 'Esther 4:13-16', 'Esther 6:1-3', 'Esther 8:17', 'Esther 9:1', 'Esther 9:26-28', 'Deuteronomy 31:17-18'],
  'parts': {
   'says': [
    ('says', 'Mordecai tells Esther that if she remains silent, relief and deliverance for the Jews will arise “from another place,” and asks, “who knows if perhaps you have come to the kingdom for such a time as this?”', ['Esther 4:13-14'], {}),
    ('says', 'Esther asks all the Jews in Susa to fast for her for three days, night and day, before she goes to the king against the law: “if I perish, I perish!”', ['Esther 4:15-16'], {}),
    ('says', 'On the night sleep escapes the king, the record is read to him that Mordecai exposed a plot against the king, and nothing had been done to honor him.', ['Esther 6:1-3'], {}),
    ('says', 'On the day the enemies of the Jews had hoped to overpower them, their plan was overturned and the Jews overpowered those who hated them.', ['Esther 9:1'], {}),
    ('says', 'The days are called Purim, from Pur, the lot cast before Haman, and the Jews bind themselves and their descendants to celebrate them every year.', ['Esther 3:7', 'Esther 9:26-28'], {}),
   ],
   'tension': [
    ('silent', 'The fast in Esther 4:16 is described with no mention of prayer.', ['Esther 4:16'], {'v': ('PARTIAL', 'Statement is an absence claim; type corrected from “says” to “silent” and backed by the absence check.')}),
    ('says', 'Deuteronomy records the LORD saying that because of their evil he will “surely hide My face” from his people.', ['Deuteronomy 31:17-18'], {}),
   ],
   'traditions': [
    ('trad', 'The Talmud records Rav Mattana answering where Esther is alluded to in the Torah by citing Deuteronomy 31:17–18, “I will hide [haster astir] My face,” a play on the name Esther.', ['Deuteronomy 31:17-18'], trad('Jewish', 'Babylonian Talmud, Chullin 139b (Sefaria)', CHUL139B, 'They also asked Rav Mattana: From where in the Torah can one find an allusion to the events involving Esther? He replied to them that the verse states:…And I will hide [ haster astir ] My face on that day')),
    ('trad', 'The Catholic bishops’ introduction to Esther says that in the Hebrew version “God is not mentioned at all,” yet that the book has indirect references to divine activity, for example in 4:14. It adds that the Greek additions (deuterocanonical) “have many explicit references to God.”', ['Esther 4:14'], trad('Catholic', 'United States Conference of Catholic Bishops, New American Bible (Revised Edition), Introduction to Esther', USCCB_EST, 'One striking feature of the Hebrew version of the Book of Esther is that no divine names or titles are employed here; God is not mentioned at all.…Moreover, there are indirect references to divine activity (for example, in 4:14 ).…The Greek additions to Esther have many explicit references to God', tag='deuterocanonical')),
    ('trad', 'The Church of England’s Article VI lists “The rest of the Book of Esther” among the books the Church reads “for example of life and instruction of manners” but does not apply “to establish any doctrine.”', ['Esther 4:14'], trad('Anglican', 'Thirty-Nine Articles, Article VI (Church of England)', ART39, 'the Church doth read for example of life and instruction of manners; but yet doth it not apply them to establish any doctrine; such are these following:…The rest of the Book of Esther')),
   ],
   'open': [
    ('silent', 'The Hebrew text of Esther, as translated in BSB and WEB, never names God and never mentions prayer.', ['Esther 1:1-10:3'], {}),
    ('silent', 'Esther 4:14 does not say what “another place” is.', ['Esther 4:14'], {}),
   ],
   'next': [
    ('q', 'Read Esther 4:13–16 and 6:1–3. Where does the story leave room for a reader to see more than chance, and where does it stop short of saying so?', ['Esther 4:13-16', 'Esther 6:1-3'], {}),
    ('q', 'Compare Esther 9:1 with Esther 3:7. What is reversed, and who does the text say did the overturning?', ['Esther 9:1', 'Esther 3:7'], {}),
   ],
  },
 },
 {
  'id': 'era-5-t1',
  'orig': 'In Jeremiah 29:7, exiles are told to "work for the peace and prosperity" of Babylon—their captor city. How does that complicate how believers relate to secular societies?',
  'q': 'In Jeremiah 29:7 the exiles are told to seek the peace of Babylon, the city of their captors, and to pray for it. What else does Jeremiah’s letter tell them to do, and how does that sit alongside Psalm 137 and the stories of Daniel?',
  'audit': 'Original quoted the NLT wording (“work for the peace and prosperity”), where the Hebrew verb is “seek” (see the translation note), and presupposed a “secular society,” a modern category the text does not use (Babylon is described with its own gods, e.g. Daniel 3:18). Reworded to the letter’s own instructions and to other exile texts.',
  'scope': ['Jeremiah 29:4-14', 'Psalm 137:1-4', 'Psalm 137:8-9', 'Daniel 1:8', 'Daniel 2:48', 'Daniel 3:16-18', 'Daniel 6:10', 'Ezra 6:10', '1 Timothy 2:1-2', '1 Peter 2:11-13', 'Jeremiah 51:6'],
  'parts': {
   'says': [
    ('says', 'The letter tells the exiles to build houses and settle down, plant gardens, marry, and have children, and to multiply there and not decrease.', ["Jeremiah 29:1", "Jeremiah 29:4-6"], {'v': ('PARTIAL', 'That this is a letter is stated in 29:1, which was not cited; added.')}),
    ('says', 'It tells them to seek the peace of the city to which the LORD sent them and to pray to the LORD for it, “for in its peace you will have peace” (WEB).', ['Jeremiah 29:7'], {}),
    ('says', 'It warns them not to listen to prophets among them who prophesy falsely in the LORD’s name.', ['Jeremiah 29:8-9'], {}),
    ('says', 'It says that when Babylon’s seventy years are complete, the LORD will restore them to this place.', ['Jeremiah 29:10'], {'v': ('PARTIAL', 'Matched to the verse’s wording (“to this place”).')}),
   ],
   'tension': [
    ('says', 'Psalm 137 remembers weeping by the rivers of Babylon, asks how they can sing the LORD’s song in a foreign land, and ends by blessing whoever repays Babylon and dashes its infants against the rocks.', ['Psalm 137:1-4', 'Psalm 137:8-9'], {}),
    ('says', 'Daniel serves as ruler over the province of Babylon, yet resolves not to defile himself with the king’s food, and later keeps praying toward Jerusalem after a decree forbids petitions to anyone but the king.', ["Daniel 2:48", "Daniel 1:8", "Daniel 6:7", "Daniel 6:10"], {'v': ('PARTIAL', 'The decree’s content is in 6:7, which was not cited; added and stated.')}),
    ('says', 'Shadrach, Meshach, and Abednego tell Nebuchadnezzar they will not serve his gods or worship the golden statue.', ['Daniel 3:16-18'], {}),
    ('says', 'The LORD’s word through Jeremiah concerning Babylon says, “Flee from Babylon!” and calls it the time of the LORD’s vengeance.', ["Jeremiah 50:1", "Jeremiah 51:6"], {'v': ('PARTIAL', '51:6 does not name its addressee or show “later”; narrowed to the oracle’s heading (50:1) and its words.')}),
   ],
   'traditions': [
    ('trad', 'The Mishnah records Rabbi Hanina, the vice-high priest, saying: “pray for the welfare of the government, for were it not for the fear it inspires, every man would swallow his neighbor alive.”', ['Jeremiah 29:7'], trad('Jewish', 'Mishnah, Pirkei Avot 3:2 (Sefaria)', AVOT32, 'Rabbi Hanina, the vice-high priest said: pray for the welfare of the government, for were it not for the fear it inspires, every man would swallow his neighbor alive')),
    ('trad', 'The Westminster Confession says it is the duty of people to pray for magistrates and be subject to their authority, and that “difference in religion” does not make void the magistrates’ just and legal authority.', ['1 Timothy 2:1-2'], trad('Reformed', 'Westminster Confession of Faith 23.4 (OPC)', WCF, 'It is the duty of people to pray for magistrates, to honor their persons, to pay them tribute or other dues, to obey their lawful commands, and to be subject to their authority, for conscience’ sake. Infidelity, or difference in religion, doth not make void the magistrates’ just and legal authority')),
    ('trad', 'The Catechism quotes an early Christian description of Christians who “reside in their own nations, but as resident aliens,” participating in all things as citizens, and recalls the apostle’s call to pray for those in authority.', ['1 Peter 2:11-13', '1 Timothy 2:1-2'], trad('Catholic', 'Catechism of the Catholic Church §2240', CCC('7W'), '[Christians] reside in their own nations, but as resident aliens. They participate in all things as citizens and endure all things as foreigners.…The Apostle exhorts us to offer prayers and thanksgiving for kings and all who exercise authority')),
   ],
   'open': [
    ('tn', 'In Jeremiah 29:7 the NLT reads “work for the peace and prosperity of the city.” The Hebrew verb is “seek”: KJV, ASV, YLT, and BSB read “seek,” and KJV, ASV, YLT, and WEB read “seek the peace.” The noun shalom occurs three times in the verse; BSB renders it “prosperity,” and the NLT “peace and prosperity” and “welfare.”', ['Jeremiah 29:7'], tn('Jeremiah 29:7', 'Strong’s H1875 (darash): “to seek or ask”; H7965 (shalom): “safe, i.e. (figuratively) well, happy, friendly; also (abstractly) welfare, i.e. health, prosperity, peace”', r'\bseek\b', witnesses=['KJV', 'ASV', 'YLT', 'BSB', 'WEB'])),
    ('silent', 'Jeremiah 29:4–14 does not tell the exiles to worship Babylon’s gods or to stop praying to the LORD; it tells them to pray to the LORD for the city.', ['Jeremiah 29:4-14'], {}),
   ],
   'next': [
    ('q', 'Jeremiah 29:7 and Ezra 6:10 both speak of praying for a foreign city or king. What reason does each give?', ['Jeremiah 29:7', 'Ezra 6:10'], {}),
    ('q', 'Read Daniel 1:8 and Daniel 6:10. What does Daniel do in Babylon, and where does he draw a line?', ['Daniel 1:8', 'Daniel 6:10'], {}),
   ],
  },
 },
]
BLOCKS = think_blocks(THINK)
CUT = []
ABSENCE = [
 ('era-5-t0.tension.1', 'No prayer word in Esther 4:16', ['Esther 4:16'], r'\bpray|prayer|\bcall(ed)? (on|upon)|cry|cried', []),
 ('era-5-t0.open.1', 'Hebrew Esther (BSB/WEB) never names God or mentions prayer', ['Esther 1:1-10:3'], r'\bGod\b|\bLORD\b|Yahweh|\bpray', []),
 ('era-5-t0.open.2', 'Esther 4:14 does not identify “another place”', ['Esther 4:14'], r'\bGod\b|\bLORD\b|Yahweh|heaven', []),
 ('era-5-t1.open.2', 'Jeremiah 29:4–14 has no instruction to serve or worship other gods', ['Jeremiah 29:4-14'], r'other gods|their gods|worship|serve', []),
]
TN_REVIEW = [
  ('Jeremiah 29:7', 'darash/shalom — “seek the peace” (KJV/ASV/YLT/WEB) / BSB “Seek the prosperity” / NLT “work for the peace and prosperity”', 'kept', 'The original question quoted the NLT wording; interlinear shows H1875 once and H7965 three times in the verse.'),
  ('Jeremiah 29:11', 'shalom — KJV/ASV “thoughts of peace” / BSB “plans to prosper you”', 'dropped', 'Not cited in the guide.'),
  ('Esther 4:14', '“from another place” (maqom)', 'dropped', 'A reading of “place” as a name for God would need a sourced tradition; none was fetched, so nothing is said beyond the silence claim.'),
]
COVERAGE_NOTE = ('Coverage note. The Greek additions to Esther are not in the open witnesses used here (BSB, WEB Protestant canon); the statement about them is sourced to the USCCB introduction and tagged deuterocanonical. '
  'No Orthodox statement specific to Esther’s silence or to Jeremiah 29:7 was found on the OCA doctrine pages (the History page only lists Esther among the historical books).')
