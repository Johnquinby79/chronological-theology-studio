# Intertestamental Bridge Key Word Studies pool (Greek, Berean GNT). Verification log: docs/verification/bridge-wordstudies-log.md
# The Bridge has no canonical books of its own, so the pool is small: two Greek words that the New Testament uses for
# institutions the Bridge reading blocks describe. The two cards already on the page are handled in LOG_META['orig_cut'].
def S(text, refs, **kw): return ('says', text, refs, kw)
def Z(text, refs, **kw): return ('silent', text, refs, kw)
def TN(text, refs, w=None, nlt=None, **kw):
    d = dict(kw); d['w'] = w or {}; d['nlt'] = nlt or []; return ('tn', text, refs, d)
DC = {'tag': 'deuterocanonical'}
WORDS = [
{ 'id': 'w01', 'block': None, 'term': 'Synagōgē (“synagogue,” “gathering”)', 'lemma': 'συναγωγή', 'sn': ['G4864'], 'hebref': 'Luke 4:16', 'compare': 'Luke 4:16', 'nlt': 'to the synagogue on the Sabbath',
  'alt_rx': r'synagogue', 'witnesses': ['KJV', 'ASV', 'YLT', 'BSB'],
  'lex': 'Strong’s G4864 (synagōgḗ): “an assemblage of persons; specially, a Jewish ‘synagogue’ (the meeting or the place); by analogy, a Christian church”; “from (the reduplicated form of) G4863 (συνάγω)”; G4863 (synágō): “to lead together, i.e. collect or convene”',
  'lines': [
    S('In Nazareth, “As was His custom, He entered the synagogue on the Sabbath.” There He stood up to read.', ['Luke 4:16']),
    S('At the meeting in Jerusalem in Acts 15, James says that Moses “is read in the synagogues on every Sabbath.”', ['Acts 15:13', 'Acts 15:21']),
    S('James 2:2 uses the same word for the gathering of the “brothers” he addresses in 2:1: the WEB reads “comes into your synagogue,” the BSB “your meeting,” and the KJV “your assembly.”', ['James 2:1', 'James 2:2']),
    S('Strong’s defines the word as “an assemblage of persons” and, specially, a Jewish synagogue, “the meeting or the place.”', ['Luke 4:16']),
  ]},
{ 'id': 'w02', 'block': 'eb-2', 'term': 'Enkainia (“Dedication”)', 'lemma': 'ἐγκαίνια', 'sn': ['G1456'], 'hebref': 'John 10:22', 'compare': 'John 10:22', 'nlt': 'the Festival of Dedication',
  'alt_rx': r'dedication', 'witnesses': ['KJV', 'ASV', 'YLT', 'BSB'],
  'lex': 'Strong’s G1456 (enkaínia): “innovatives, i.e. (specially) renewal (of religious services after the Antiochian interruption)”; KJV usage “dedication”; “neuter plural of a presumed compound from G1722 (ἐν) and G2537 (καινός)”',
  'lines': [
    S('John 10:22 names a feast in Jerusalem: “At that time the Feast of Dedication took place in Jerusalem. It was winter.”', ['John 10:22']),
    S('Jesus was then “walking in the temple courts in Solomon’s Colonnade.”', ['John 10:23']),
    S('This is the only verse in the New Testament where the word occurs.', ['John 10:22']),
    S('Strong’s describes the word as “renewal (of religious services after the Antiochian interruption).”', ['John 10:22']),
    Z('John 10:22–23 does not explain how the feast began.', ['John 10:22-23']),
    S('1 Maccabees 4:59 records that Judas and the congregation of Israel ordained “that the days of the dedication of the altar should be kept in their seasons from year to year for eight days.”', ['1 Maccabees 4:59'], **DC),
    TN('In John 10:22 KJV and ASV read “the feast of the dedication,” YLT “the dedication,” and BSB “the Feast of Dedication.” The NLT reads “at the time of Hanukkah, the Festival of Dedication.”', ['John 10:22'],
       w={'KJV': ('John 10:22', 'the feast of the dedication'), 'ASV': ('John 10:22', 'the feast of the dedication'), 'YLT': ('John 10:22', 'the dedication'), 'BSB': ('John 10:22', 'the Feast of Dedication')}, nlt=[('John 10:22', 'at the time of Hanukkah, the Festival of Dedication')]),
  ]},
]
LOG_META = {
 'era_label': 'Intertestamental Bridge', 'logfile': 'bridge-wordstudies-log.md', 'trlog': 'bridge-log.md',
 'blocks': [(None, 'New Testament usage'), ('eb-2', 'Maccabean Revolt & Hasmoneans')],
 'mech_rewrites': [],
 'orig_cut': [
  ('Synagoge (original card)', '“Greek for ‘gathering together.’ Absent in the Old Testament, synagogues grew during exile and the 400-year gap as local hubs for Torah reading and prayer.”', 'NARROWED: the word and its sense are kept from Strong’s G4864 and G4863 and from Luke 4:16, Acts 15:21 and James 2:2. “Absent in the Old Testament” is not carried over: the KJV and ASV of Psalm 74:8 read “synagogues of God” (BSB “every place where God met us”), so the statement is at least translation-dependent. “Grew during exile and the 400-year gap” is a historical reconstruction that no cited text states, and it is not carried over.'),
  ('Septuagint (LXX) (original card)', '“Named for the traditional ‘70’ translators in Alexandria. Roughly two-thirds of Old Testament quotations in the New Testament follow the Septuagint wording.”', 'CUT: “Septuagint” is the name of a translation, not a word in the biblical text, so it cannot be checked as a word study against a verse and a Strong’s entry. The “70 translators” tradition and the “two-thirds” figure have no source in the verification set. Not carried over.'),
 ],
 'not_drafted': [
  ('Words from 1–2 Maccabees and Wisdom', 'Strong’s numbers and the open Greek text used here cover only the 66-book canon, so words in the deuterocanonical books cannot be checked against a lexicon entry and a Greek form. Their verses are used only as tagged supporting lines.'),
  ('Words from 1 Enoch and the Dead Sea Scrolls', 'No open, verifiable text with a lexicon is available in the verification set.'),
  ('Hosanna, Pharisee, Sadducee', 'These belong to the Gospel readings (Era 6), where the words occur.'),
 ]}
