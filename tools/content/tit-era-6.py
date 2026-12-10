# Era 6 (Life of Jesus: The Gospels) "Think it through" guides. Verification log: docs/verification/tit-era-6-log.md
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tit_common import *
ERA_ID = 'era-6'; ERA_TITLE = 'Era 6 (Life of Jesus: The Gospels): Think it through'; WITNESS_NOTE = NT_WITNESSES
OCA_G = OCA + 'new-testament/gospels'
SHIR118 = SEF('Shir_HaShirim_Rabbah.1.1.8')
EUSEB = 'https://www.newadvent.org/fathers/250103.htm'
THINK = [
 {
  'id': 'era-6-t0',
  'orig': 'Why does Jesus so often teach in parables that puzzle even his closest disciples rather than giving plain bullet-point theology?',
  'q': 'The Gospels say Jesus taught the crowds in parables and explained them privately to his disciples, who still sometimes did not understand. What reasons do Mark and Matthew give for the parables, and where does Jesus speak plainly?',
  'audit': 'Original presupposed that parables stand in place of “plain bullet-point theology,” a modern category; the Gospels also record Jesus speaking plainly (Mark 8:32; John 16:25, 29). The disciples’ puzzlement is supported (Mark 4:13; 7:17–18; Matthew 15:15–16). Reworded to the reasons the texts give and to where they record plain speech.',
  'scope': ['Mark 4:10-13', 'Mark 4:33-34', 'Matthew 13:10-17', 'Matthew 13:34-35', 'Mark 7:17-18', 'Matthew 15:15-16', 'Mark 8:31-32', 'John 16:25', 'John 16:29', 'Ecclesiastes 12:9'],
  'parts': {
   'says': [
    ('says', 'When the disciples ask why he speaks to the people in parables, Jesus answers that knowledge of the mysteries of the kingdom of heaven has been given to them, but not to the others.', ['Matthew 13:10-11'], {'v': ('PARTIAL', 'Matthew 13:10 says “the people” (BSB) / “them” (WEB), not “the crowds”; matched.')}),
    ('says', 'Mark says Jesus spoke the word to them with many parables, as they were able to hear it, and privately explained everything to his own disciples.', ['Mark 4:33-34'], {'v': ('PARTIAL', 'Mark 4:33 says “to them”; “the crowds” is not in the cited verses; matched.')}),
    ('says', 'Matthew says Jesus spoke to the crowds only in parables, fulfilling the prophet’s words, “I will open my mouth in parables; I will utter things hidden from the foundation of the world.”', ['Matthew 13:34-35'], {}),
    ('says', 'When those around him with the Twelve ask about the parables, Jesus asks, “Don’t you understand this parable? How will you understand all of the parables?” (WEB)', ["Mark 4:10", "Mark 4:13"], {'v': ('PARTIAL', 'The sower is not named in 4:10–13; narrowed to the cited verses and 4:10 added.')}),
    ('says', 'When Peter asks him to explain a parable, Jesus asks, “Do you also still not understand?” (WEB)', ['Matthew 15:15-16'], {}),
   ],
   'tension': [
    ('says', 'In Mark, Jesus says that to those outside everything is in parables, so that seeing they may see and not perceive, “lest perhaps they should turn again” and be forgiven (WEB).', ['Mark 4:11-12'], {}),
    ('says', 'In Matthew, Jesus says he speaks in parables “because seeing they don’t see” (WEB), and he calls the disciples’ eyes and ears blessed because they see and hear.', ['Matthew 13:13', 'Matthew 13:16'], {}),
    ('says', 'When Jesus teaches that the Son of Man must suffer, be killed, and rise after three days, Mark says he spoke this openly, and Peter began to rebuke him.', ['Mark 8:31-32'], {}),
    ('says', 'In John, Jesus says he has spoken in figures of speech, but the time is coming when he will tell them plainly about the Father; later the disciples say, “now you are speaking plainly.”', ['John 16:25', 'John 16:29'], {}),
   ],
   'traditions': [
    ('trad', 'The Catechism teaches that one must become a disciple of Christ to “know the secrets of the kingdom of heaven,” and that for those who stay “outside,” everything remains enigmatic.', ['Mark 4:11', 'Matthew 13:11'], trad('Catholic', 'Catechism of the Catholic Church §546', CCC('1L'), 'One must enter the kingdom, that is, become a disciple of Christ, in order to "know the secrets of the kingdom of heaven".…For those who stay "outside", everything remains enigmatic')),
    ('trad', 'A rabbinic midrash on Solomon’s proverbs says: “Do not let this analogy be insignificant in your eyes, as by means of the analogy a person can comprehend matters of Torah.”', ['Ecclesiastes 12:9'], trad('Jewish', 'Midrash, Shir HaShirim Rabbah 1:1:8 (Sefaria)', SHIR118, 'The Rabbis say: Do not let this analogy be insignificant in your eyes, as by means of the analogy a person can comprehend matters of Torah')),
   ],
   'open': [
    ('tn', 'In Mark 4:12 the NLT reads “so that the Scriptures might be fulfilled: ‘When they see what I do, they will learn nothing.’” The Greek has the conjunction hina, “that” in KJV, ASV, YLT, and WEB and “so that” in BSB, with no word for “Scriptures”; KJV, ASV, YLT, and WEB continue “seeing they may see.” In Matthew 13:13 the conjunction is hoti, “because” in KJV, ASV, YLT, and WEB.', ['Mark 4:12', 'Matthew 13:13'], tn('Mark 4:12', 'Strong’s G2443 (hina): “in order that (denoting the purpose or the result)”; G3754 (hoti): “demonstrative, that (sometimes redundant); causative, because”', r'seeing they may see', witnesses=['KJV', 'ASV', 'YLT', 'WEB'])),
    ('silent', 'Mark 4:10–13 does not say why those asking did not understand the parable.', ['Mark 4:10-13'], {'v': ('PARTIAL', 'The sower is not named in 4:10–13, and the askers are “those around him with the Twelve” (4:10); narrowed.')}),
   ],
   'next': [
    ('q', 'Set Mark 4:11–12 beside Matthew 13:13–16. How does each Gospel connect the parables with Isaiah’s words about seeing and hearing?', ['Mark 4:11-12', 'Matthew 13:13-16'], {}),
    ('q', 'Read Mark 4:33–34 and John 16:25–29. What do these passages suggest about who heard plain explanation, and when?', ['Mark 4:33-34', 'John 16:25-29'], {}),
   ],
  },
 },
 {
  'id': 'era-6-t1',
  'orig': 'How does reading all four Gospels chronologically help you see the big arc—and what unique nuance of each author do you want to make sure you do not lose?',
  'q': 'The four Gospels tell one story, but they do not always place events in the same order, and each includes material the others do not. What do the Gospel writers say about how and why they wrote, and what is lost if they are blended into one account?',
  'audit': 'Original presupposed that the four Gospels can be read in a single agreed chronological order; the Gospels themselves sometimes place similar events at different points (e.g. the temple cleansing, John 2:13–16 and Mark 11:15–17), and an early witness quoted by Eusebius says Mark wrote “not in order.” Reworded to what the writers say about their own purposes and to each Gospel’s distinct material.',
  'scope': ['Luke 1:1-4', 'John 20:30-31', 'John 21:25', 'Mark 1:1', 'John 2:13-16', 'Mark 11:1-17', 'Luke 1:57', 'Luke 15:11-32'],
  'parts': {
   'says': [
    ('says', 'Luke says many have undertaken an account of these things as eyewitnesses handed them down, and that, having traced everything from the beginning, he writes an orderly account so Theophilus may know the certainty of what he was taught.', ['Luke 1:1-4'], {}),
    ('says', 'John says Jesus did many other signs not written in his book, and that these are written so that readers may believe that Jesus is the Christ, the Son of God, and have life in his name.', ['John 20:30-31'], {}),
    ('says', 'John’s Gospel ends by saying that if all Jesus did were written down, the world itself could not hold the books.', ['John 21:25'], {}),
    ('says', 'Mark opens, “The beginning of the Good News of Jesus Christ, the Son of God” (WEB).', ['Mark 1:1'], {}),
   ],
   'tension': [
    ('says', 'John places Jesus driving the sellers and money changers out of the temple when a Passover was near, in his second chapter; Mark places Jesus driving out buyers and sellers after his entry into Jerusalem on a colt, in his eleventh chapter.', ['John 2:13-16', 'Mark 11:1-17'], {'v': ('PARTIAL', '“The final week” is not stated in Mark 11:1–17; replaced with what the text narrates (the entry on a colt, 11:7–11) and chapter locators.')}),
    ('says', 'Luke tells of Elizabeth giving birth to John, and his Gospel includes the parable of the man with two sons.', ["Luke 1:57-60", "Luke 15:11-32"], {'v': ('PARTIAL', '“Alone among the four” is a claim about the other Gospels that the cited verses cannot support; dropped from the scripture statement and carried by the sourced Orthodox statement instead. The name John is in 1:60, added.')}),
   ],
   'traditions': [
    ('trad', 'The Catechism describes three stages in the formation of the Gospels and says the sacred authors “selected certain of the many elements which had been handed on,” synthesized or explained others “with an eye to the situation of the churches,” and told “the honest truth about Jesus.”', ['Luke 1:1-4'], trad('Catholic', 'Catechism of the Catholic Church §126 (quoting Dei Verbum 19)', CCC('R'), 'We can distinguish three stages in the formation of the Gospels…The sacred authors, in writing the four Gospels, selected certain of the many elements which had been handed on, either orally or already in written form; others they synthesized or explained with an eye to the situation of the churches…the honest truth about Jesus')),
    ('trad', 'An Orthodox catechetical text says the Gospels tell of Jesus’ life and teaching but “none of them is a biography in the classical sense of the word,” and that how the first three are interrelated is “an ongoing debate among scriptural scholars.”', ['Luke 1:1-4'], trad('Eastern Orthodox', 'OCA, The Orthodox Faith, Vol. I: “Gospels”', OCA_G, 'The gospels tell of the life and teaching of Jesus, but none of them is a biography in the classical sense of the word.…are most probably interrelated textually in some way, exactly how being an ongoing debate among scriptural scholars')),
    ('trad', 'The Westminster Confession says the infallible rule of interpretation of Scripture is Scripture itself, so a question about the sense of any Scripture “must be searched and known by other places that speak more clearly.”', ['John 20:30-31'], trad('Reformed', 'Westminster Confession of Faith 1.9 (OPC)', WCF, 'The infallible rule of interpretation of Scripture is the Scripture itself: and therefore, when there is a question about the true and full sense of any Scripture (which is not manifold, but one), it must be searched and known by other places that speak more clearly')),
    ('trad', 'The same Orthodox text says that some parables, among them the prodigal son and Lazarus and the rich man, are found only in the Gospel of Luke, which alone among the four has a complete account of the births of both Jesus and John the Baptist.', ['Luke 1:57-60', 'Luke 15:11-32', 'Luke 16:19-31'], trad('Eastern Orthodox', 'OCA, The Orthodox Faith, Vol. I: “Gospels”', OCA_G, 'The gospel of Saint Luke, alone among the four canonical gospels, has a complete account of the birth of both Jesus and John the Baptist.…are found only in the gospel of Saint Luke, for example, those of the publican and the pharisee, the prodigal son, and Lazarus and the rich man')),
    ('bg', 'Historical background (not Scripture): Eusebius’s Church History (4th century) quotes Papias reporting that “the presbyter” said Mark, having become Peter’s interpreter, wrote down accurately, “though not in order,” what he remembered of the things said or done by Christ.', ['Mark 1:1'], bg('Eusebius, Church History 3.39.15 (New Advent, trans. A. C. McGiffert)', EUSEB, 'Mark, having become the interpreter of Peter, wrote down accurately, though not in order, whatsoever he remembered of the things said or done by Christ')),
   ],
   'open': [
    ('silent', 'Luke 1:1–4 does not name the “many” earlier accounts.', ['Luke 1:1-4'], {}),
    ('silent', 'Neither John 2:13–16 nor Mark 11:15–17 says whether the other Gospel’s temple scene is the same event.', ['John 2:13-16', 'Mark 11:15-17'], {}),
   ],
   'next': [
    ('q', 'Compare Luke 1:1–4 with John 20:30–31. What does each writer say he is doing, and for whom?', ['Luke 1:1-4', 'John 20:30-31'], {}),
    ('q', 'Read John 2:13–17 and Mark 11:15–17. What does Jesus say in each scene, and what Scripture does each Gospel connect with it?', ['John 2:13-17', 'Mark 11:15-17'], {}),
   ],
  },
 },
]
BLOCKS = think_blocks(THINK)
CUT = []
ABSENCE = [
 ('era-6-t0.open.2', 'Mark 4:10–13 gives no reason for the disciples’ lack of understanding', ['Mark 4:10-13'], r'because|\bfor\b|hardened|heart', []),
 ('era-6-t1.open.1', 'Luke 1:1–4 names no earlier account or author', ['Luke 1:1-4'], r'Matthew|Mark|John|Peter|book', []),
 ('era-6-t1.open.2', 'Neither temple passage refers to another cleansing', ['John 2:13-16', 'Mark 11:15-17'], r'again|before|other time|second|first time', []),
]
TN_REVIEW = [
  ('Mark 4:12 / Matthew 13:13', 'hina (“that”) / hoti (“because”) — NLT Mark 4:12 “so that the Scriptures might be fulfilled”', 'kept', 'Bears directly on the question of why Jesus used parables; interlinear shows G2443 in Mark 4:12 and G3754 in Matthew 13:13.'),
  ('Watch-list words (basileia, theos, logos, kosmos, christos, adelphoi, aion, ethne)', 'standard renderings', 'dropped', 'No statement in the guide turns on a difference between NLT and the formal witnesses for these words.'),
  ('Mark 8:31 “suffer”', 'archaic “suffer = allow” check', 'dropped', 'Here “suffer” means to undergo suffering in every witness; not the archaic sense.'),
]
COVERAGE_NOTE = ('Coverage note. No Protestant confessional statement specific to why Jesus taught in parables was found in WCF, the Thirty-Nine Articles, or the Book of Concord pages fetched; the parables question has Catholic and Jewish statements only. '
  'No Jewish statement on the order of the Gospels is included, since the question is internal to Christian Scripture. The Papias report is early church history, not Scripture, and is labeled as background.')
