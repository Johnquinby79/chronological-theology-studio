# Era 1 Go Deeper content: single source of truth.
# Claim types: says | implies | trad | bg | silent ; 'q' = discussion question (not a factual claim, still cites Scripture)
# Each item: (type, text, [refs], extra-dict)
S = {}
CCC_1C = 'https://www.vatican.va/archive/ENG0015/__P1C.HTM'
CCC_1B = 'https://www.vatican.va/archive/ENG0015/__P1B.HTM'
CCC_3Z = 'https://www.vatican.va/archive/ENG0015/__P3Z.HTM'
CCC_4T = 'https://www.vatican.va/archive/ENG0015/__P4T.HTM'
CCC_120 = 'https://www.vatican.va/content/catechism/en/part_one/section_one/chapter_two/article_3/iv_the_canon_of_scripture.html'
WCF = 'https://www.opc.org/wcf.html'
AUG2 = 'https://bookofconcord.org/augsburg-confession/original-sin/'
OCA_QA = 'https://www.oca.org/questions/teaching/original-sin'
OCA_SIN = 'https://www.oca.org/orthodoxy/the-orthodox-faith/doctrine-scripture/the-symbol-of-faith/sin'
UMC = 'https://www.umc.org/en/content/articles-of-religion'
CHINUCH1 = 'https://www.sefaria.org/Sefer_HaChinukh.1'
MEG31A = 'https://www.sefaria.org/Megillah.31a'
BB15A = 'https://www.sefaria.org/Bava_Batra.15a'
ENOCH1 = 'https://sacred-texts.com/bib/boe/boe004.htm'

def src(label, url): return {'src': {'label': label, 'url': url}}
def trad(name, label, url): d = src(label, url); d['tradition'] = name; return d

BLOCKS = [
# ---------------------------------------------------------------- e1-1
{ 'id': 'e1-1', 'ref': 'Genesis 1–11', 'levels': {
  'observe': {
    'items': [
      ('says', 'God creates the heavens and the earth “in the beginning.”', ['Genesis 1:1'], {}),
      ('says', 'Creation unfolds over six days; on the seventh day God rests and blesses that day.', ['Genesis 1:5', 'Genesis 1:31-2:3'], {}),
      ('says', 'God creates humankind in his own image, male and female.', ['Genesis 1:27'], {}),
      ('says', 'God sees what he has made as good, and at the end of the sixth day as very good.', ['Genesis 1:4', 'Genesis 1:31'], {}),
      ('says', 'God forbids eating from the tree of the knowledge of good and evil; the woman and the man eat from it, and God sends them out of the garden.', ['Genesis 2:16-17', 'Genesis 3:6', 'Genesis 3:23-24'], {}),
      ('says', 'Cain kills his brother Abel.', ['Genesis 4:8'], {}),
      ('says', 'God sends a flood; only Noah and those with him in the ark survive.', ['Genesis 7:23'], {}),
      ('says', 'After the flood God makes a covenant never again to destroy all life by a flood, and gives the rainbow as its sign.', ['Genesis 9:11-13'], {}),
      ('says', 'At Babel people build a city and a tower; God confuses their language and scatters them.', ['Genesis 11:4-9'], {}),
    ],
    'deeper': [
      { 'label': 'Patterns to notice', 'items': [
        ('says', 'Each of the six creation days closes with the same refrain: there was evening, and there was morning.', ['Genesis 1:5', 'Genesis 1:8', 'Genesis 1:13', 'Genesis 1:19', 'Genesis 1:23', 'Genesis 1:31'], {}),
        ('says', 'Genealogies tie the sections together: from Adam to Noah, and from Shem to Abram.', ['Genesis 5:1-32', 'Genesis 11:10-26'], {}),
        ('implies', 'Wrongdoing grows across the chapters: from eating the forbidden fruit, to a murder, to a world the text describes as full of violence.', ['Genesis 3:6', 'Genesis 4:8', 'Genesis 6:5', 'Genesis 6:11'], {}),
      ]},
    ]},
  'understand': {
    'items': [
      ('says', 'After the flood, God’s image in humankind is given as the reason for the penalty on whoever sheds human blood.', ['Genesis 9:6'], {}),
      ('says', 'Genesis uses likeness and image language again when Adam fathers Seth.', ['Genesis 5:3'], {}),
      ('says', 'Translation note: in Genesis 5:2 the Berean Standard Bible renders the name God gives them as “man,” while the World English Bible renders it “Adam.” Comparing translations shows the same word can be read as a name or as “humankind.”', ['Genesis 5:2'], {'note': 'translation'}),
      ('says', 'Psalm 8 reflects on humans being given rule over the works of God’s hands.', ['Psalm 8:3-8'], {}),
      ('says', 'Jesus cites the creation of male and female and the “one flesh” line when answering a question about marriage.', ['Matthew 19:4-5', 'Genesis 1:27', 'Genesis 2:24'], {}),
    ],
    'deeper': [
      { 'label': 'Translation notes: NLT compared with literal versions', 'items': [
        ('tn', 'In Genesis 1:28 the KJV and ASV say “replenish the earth.” This does not mean “refill”: the Hebrew verb means “to fill,” and YLT, BSB, WEB, and the NLT all render it “fill.”', ['Genesis 1:28'], {'compare': 'Genesis 1:28', 'lex': 'Strong’s H4390 (malé): “to fill or (intransitively) be full of”', 'witnesses': ['YLT', 'BSB', 'WEB'], 'kind': 'archaic-english'}),
        ('tn', 'In Genesis 1:29 the KJV’s “meat” means food in general. The Hebrew word means “food,” and ASV, YLT, BSB, WEB, and the NLT render it “food.”', ['Genesis 1:29'], {'compare': 'Genesis 1:29', 'lex': 'Strong’s H402 (oklah): “food”', 'witnesses': ['ASV', 'YLT', 'BSB', 'WEB'], 'kind': 'archaic-english'}),
        ('tn', 'Where the NLT says the man became a “living person,” KJV and ASV read “living soul” and YLT “living creature.” The Hebrew nephesh has a wide range of meaning, from “a breathing creature” to life, person, or self. The same two Hebrew words describe the animals in Genesis 1:20 and 1:24, where translations say “living creatures.”', ['Genesis 2:7', 'Genesis 1:20', 'Genesis 1:24'], {'compare': 'Genesis 2:7', 'lex': 'Strong’s H5315 (nephesh): “properly, a breathing creature … used very widely in a literal, accommodated or figurative sense”; with H2416 (chay), “living”', 'witnesses': ['KJV', 'ASV', 'YLT'], 'kind': 'translation'}),
        ('tn', 'The KJV’s “an help meet for him” means a helper suitable for him; “meet” is an older English word for fitting, not part of a noun “helpmeet.” The Hebrew pairs a word for help with a word for counterpart. YLT reads “an helper — as his counterpart,” WEB “a helper comparable to him,” and the NLT “a helper who is just right for him.”', ['Genesis 2:18'], {'compare': 'Genesis 2:18', 'lex': 'Strong’s H5828 (ezer): “aid”; H5048 (neged): “a front, i.e. part opposite; specifically a counterpart, or mate”', 'witnesses': ['YLT', 'WEB', 'BSB'], 'kind': 'archaic-english'}),
        ('tn', 'The NLT’s “offspring” renders the Hebrew zera, literally “seed,” which KJV, ASV, YLT, and BSB keep. The word covers both plant seed and descendants.', ['Genesis 3:15'], {'compare': 'Genesis 3:15', 'lex': 'Strong’s H2233 (zera): “seed; figuratively, fruit, plant, sowing-time, posterity”', 'witnesses': ['KJV', 'ASV', 'YLT', 'BSB'], 'kind': 'translation'}),
        ('tn', 'Where the NLT says Adam “had sexual relations” with Eve, the Hebrew verb is “to know,” and KJV, ASV, YLT, and WEB keep “knew.” The NLT states the meaning plainly; the literal versions keep the Hebrew way of saying it.', ['Genesis 4:1'], {'compare': 'Genesis 4:1', 'lex': 'Strong’s H3045 (yada): “to know … used in a great variety of senses, figuratively, literally, euphemistically and inferentially”', 'witnesses': ['KJV', 'ASV', 'YLT', 'WEB'], 'kind': 'translation'}),
        ('tn', 'The NLT’s “everything they thought or imagined” renders a phrase that KJV, ASV, and YLT give as “every imagination of the thoughts of his heart.” In Hebrew, “heart” covers the feelings, the will, and the intellect, so it includes thinking.', ['Genesis 6:5'], {'compare': 'Genesis 6:5', 'lex': 'Strong’s H3820 (lev): “the heart; also used (figuratively) very widely for the feelings, the will and even the intellect”', 'witnesses': ['KJV', 'ASV', 'YLT'], 'kind': 'translation'}),
      ]},
      { 'label': 'Where the text is silent', 'items': [
        ('silent', 'Genesis 1–11 measures time by people’s ages, for example dating the flood to the 600th year of Noah’s life. It gives no date for creation.', ['Genesis 1:1', 'Genesis 5:1-32', 'Genesis 7:11'], {}),
        ('silent', 'Genesis 3 does not name the serpent as Satan. Revelation later calls “that ancient serpent” the devil and Satan.', ['Genesis 3:1', 'Revelation 12:9'], {}),
        ('silent', 'The text does not say what kind of fruit the tree bore.', ['Genesis 3:6'], {}),
      ]},
    ]},
  'interpret': {
    'items': [
      ('trad', 'The Catechism says the account of the fall uses figurative language but affirms a real event at the beginning of human history.', ['Genesis 3:1-24'], trad('Catholic', 'Catechism of the Catholic Church §390', CCC_1C)),
      ('trad', 'Catholic teaching calls the inherited condition “original sin”: a human nature deprived of original holiness and justice, “contracted” rather than personally committed.', ['Genesis 3:1-24', 'Romans 5:12-19'], trad('Catholic', 'Catechism of the Catholic Church §§404–405', CCC_1C)),
      ('trad', 'The Catechism calls Genesis 3:15 the Protoevangelium (“first gospel”), the first announcement of the Messiah and Redeemer.', ['Genesis 3:15'], trad('Catholic', 'Catechism of the Catholic Church §410', CCC_1C)),
      ('trad', 'Orthodox teaching holds that everyone bears the consequences of the first sin, chiefly death, but only Adam and Eve are guilty of it.', ['Genesis 3:19', 'Romans 5:12'], trad('Eastern Orthodox', 'Orthodox Church in America, “Original Sin” (Q&A)', OCA_QA)),
      ('trad', 'Orthodox teaching holds that humans remain the image of God after the fall, though they fail to keep the image pure or to retain the divine likeness.', ['Genesis 1:26', 'Genesis 9:6'], trad('Eastern Orthodox', 'Orthodox Church in America, The Orthodox Faith, “Sin”', OCA_SIN)),
      ('trad', 'The Augsburg Confession teaches that since Adam’s fall all people are born with sin: without fear of God, without trust in God, and with concupiscence.', ['Genesis 3:1-24', 'Romans 5:12'], trad('Lutheran', 'Augsburg Confession, Article II', AUG2)),
      ('trad', 'The Westminster Confession teaches that Adam and Eve were the root of all humankind, so the guilt of their sin was imputed, and a corrupted nature passed on, to all their descendants.', ['Genesis 3:1-24', 'Romans 5:12-19'], trad('Reformed / Presbyterian', 'Westminster Confession of Faith 6.3', WCF)),
      ('trad', 'The Westminster Confession describes God’s first covenant with Adam as a covenant of works, followed after the fall by a covenant of grace.', ['Genesis 2:16-17'], trad('Reformed / Presbyterian', 'Westminster Confession of Faith 7.2–7.3', WCF)),
      ('trad', 'The Methodist Articles of Religion teach that after Adam’s fall people cannot turn to God by their own strength and need “the grace of God by Christ preventing us, that we may have a good will, and working with us.”', ['Genesis 3:1-24'], trad('Methodist / Wesleyan', 'Articles of Religion, Article VIII (UMC Book of Discipline)', UMC)),
      ('trad', 'Sefer HaChinuch, a classic Jewish listing of the commandments, lists the command to have children in Genesis 1:28 as its first commandment, the only one it finds in the Torah portion Bereshit.', ['Genesis 1:28'], trad('Jewish', 'Sefer HaChinuch, Mitzvah 1', CHINUCH1)),
    ],
    'deeper': []},
  'connect': {
    'threads': ['covenants', 'sacred-space'],
    'items': [
      ('says', 'John’s Gospel opens with “In the beginning” and says all things were made through the Word.', ['John 1:1-3'], {}),
      ('says', 'Paul contrasts Adam, through whom sin and death entered, with Christ, through whom comes the gift of righteousness and life.', ['Romans 5:12-19'], {}),
      ('says', 'Paul writes that as in Adam all die, so in Christ all will be made alive.', ['1 Corinthians 15:22'], {}),
      ('says', 'The tree of life reappears at the end of the Bible, and there is no longer any curse.', ['Revelation 22:2-3', 'Genesis 3:22-24'], {}),
      ('says', 'Jesus compares the coming of the Son of Man to the days of Noah.', ['Matthew 24:37-39'], {}),
      ('says', 'Hebrews commends Noah’s faith in building the ark, and 1 Peter mentions the eight people brought safely through the water.', ['Hebrews 11:7', '1 Peter 3:20'], {}),
    ],
    'deeper': []},
  'reflect': {
    'items': [
      ('q', 'Genesis 9:6 grounds the value of human life in the image of God. How would taking that seriously change the way you treat one person this week?', ['Genesis 1:27', 'Genesis 9:6'], {}),
      ('q', 'In Genesis 3:8–13 God asks questions before announcing consequences. What do the questions and the answers reveal?', ['Genesis 3:8-13'], {}),
      ('q', 'For a group: compare the scattering of languages at Babel with the many languages heard at Pentecost. What similarities and differences do you notice in the texts themselves?', ['Genesis 11:7-9', 'Acts 2:5-11'], {}),
    ],
    'deeper': []},
}},
# ---------------------------------------------------------------- e1-2
{ 'id': 'e1-2', 'ref': '1 Enoch 1–108', 'canon': 'extra-canonical',
  'notice': '1 Enoch is extra-canonical: it is not in the Protestant or Catholic Bible. This guide anchors every factual statement in the canonical passages about Enoch and labels anything drawn from 1 Enoch itself.',
  'levels': {
  'observe': {
    'items': [
      ('says', 'In Genesis, Enoch lives 365 years and walks with God; then he is no more, because God takes him.', ['Genesis 5:23-24'], {}),
      ('says', 'Jude calls Enoch “the seventh from Adam.”', ['Jude 1:14'], {}),
      ('says', 'Hebrews says that by faith Enoch was taken up so that he did not see death.', ['Hebrews 11:5'], {}),
      ('says', 'Jude quotes a prophecy of Enoch: the Lord coming with myriads (“ten thousands”) of his holy ones to judge everyone and convict the ungodly.', ['Jude 1:14-15'], {}),
    ],
    'deeper': []},
  'understand': {
    'items': [
      ('bg', 'Extra-canonical: the prophecy Jude quotes closely matches 1 Enoch 1:9 in R. H. Charles’s public-domain translation.', ['Jude 1:14-15'], dict(src('1 Enoch 1:9, R. H. Charles translation (1917)', ENOCH1), tag='extra-canonical')),
      ('silent', 'Genesis does not describe where Enoch went or what he saw. It says only that God took him.', ['Genesis 5:24'], {}),
      ('says', 'Genesis 6:1–4 briefly mentions the “sons of God,” the “daughters of men,” and the Nephilim.', ['Genesis 6:1-4'], {}),
    ],
    'deeper': []},
  'interpret': {
    'items': [
      ('trad', '1 Enoch is not in the Catholic canon of Scripture listed in the Catechism.', ['Jude 1:14-15'], trad('Catholic', 'Catechism of the Catholic Church §120', CCC_120)),
      ('trad', '1 Enoch is not among the books the Westminster Confession lists as Holy Scripture.', ['Jude 1:14-15'], trad('Reformed / Presbyterian', 'Westminster Confession of Faith 1.2', WCF)),
    ],
    'deeper': []},
  'connect': {
    'threads': ['apocalyptic'],
    'items': [
      ('says', '2 Peter and Jude both mention angels who sinned and are held for judgment.', ['2 Peter 2:4', 'Jude 1:6'], {}),
      ('says', 'Paul also quotes outside voices: “some of your own poets” in Athens, and “one of their own prophets” about Cretans.', ['Acts 17:28', 'Titus 1:12'], {}),
    ],
    'deeper': []},
  'reflect': {
    'items': [
      ('q', 'Jude says Enoch “prophesied.” What does quoting one line from a book show, and what does it not show, about the rest of that book? Compare how Paul quotes Greek poets.', ['Jude 1:14', 'Acts 17:28', 'Titus 1:12'], {}),
      ('q', 'Hebrews 11:5–6 links Enoch to faith that pleases God. What does “walking with God” look like in an ordinary week?', ['Genesis 5:24', 'Hebrews 11:5-6'], {}),
    ],
    'deeper': []},
}},
# ---------------------------------------------------------------- e1-3
{ 'id': 'e1-3', 'ref': '2 Enoch', 'canon': 'extra-canonical',
  'notice': '2 Enoch is extra-canonical: it is not in the Protestant or Catholic Bible. This sample does not summarize its contents, because we could not check them against an openly licensed text. Read a published translation, and use the canonical anchors below.',
  'levels': {
  'observe': {
    'items': [
      ('says', 'Enoch is the son of Jared and the father of Methuselah.', ['Genesis 5:18-21'], {}),
      ('says', 'Enoch walks with God, and God takes him.', ['Genesis 5:22-24'], {}),
    ],
    'deeper': []},
  'understand': {
    'items': [
      ('silent', 'Beyond Genesis 5, this Enoch appears only in two genealogies, in Hebrews 11:5, and in Jude 14–15. None of these passages describes a journey or vision.', ['1 Chronicles 1:3', 'Luke 3:37', 'Hebrews 11:5', 'Jude 1:14-15'], {}),
      ('says', 'A different Enoch, Cain’s son, appears in Genesis 4.', ['Genesis 4:17'], {}),
    ],
    'deeper': []},
  'interpret': {
    'items': [
      ('trad', '2 Enoch is not in the Catholic canon of Scripture listed in the Catechism.', ['Genesis 5:21-24'], trad('Catholic', 'Catechism of the Catholic Church §120', CCC_120)),
      ('trad', '2 Enoch is not among the books the Westminster Confession lists as Holy Scripture.', ['Genesis 5:21-24'], trad('Reformed / Presbyterian', 'Westminster Confession of Faith 1.2', WCF)),
    ],
    'deeper': []},
  'connect': {
    'threads': ['apocalyptic'],
    'items': [
      ('says', 'Hebrews follows Enoch’s example with the statement that without faith it is impossible to please God.', ['Hebrews 11:5-6'], {}),
    ],
    'deeper': []},
  'reflect': {
    'items': [
      ('q', 'The Bereans checked what they heard against the Scriptures. How could you apply that habit when you read a book outside the Bible?', ['Acts 17:11', '1 Thessalonians 5:21'], {}),
    ],
    'deeper': []},
}},
# ---------------------------------------------------------------- e1-4
{ 'id': 'e1-4', 'ref': 'Job 1–42', 'levels': {
  'observe': {
    'items': [
      ('says', 'Job is described as blameless and upright, a man who fears God and turns away from evil.', ['Job 1:1'], {}),
      ('says', 'Satan asks whether Job fears God for nothing, and God allows him to test Job.', ['Job 1:9-12'], {}),
      ('says', 'Job loses his livestock, his servants, and his children, and is then struck with painful sores.', ['Job 1:13-19', 'Job 2:7'], {}),
      ('says', 'Job responds: the LORD gave, and the LORD has taken away; blessed be the name of the LORD.', ['Job 1:21'], {}),
      ('says', 'Three friends, Eliphaz, Bildad, and Zophar, come to comfort him and sit with him in silence seven days and nights.', ['Job 2:11-13'], {}),
      ('says', 'God answers Job out of the whirlwind with questions about creation.', ['Job 38:1-4'], {}),
      ('says', 'God says the friends have not spoken rightly about him, as Job has, and later restores Job with twice as much as before.', ['Job 42:7', 'Job 42:10'], {}),
    ],
    'deeper': [
      { 'label': 'The shape of the debate', 'items': [
        ('says', 'Eliphaz argues that the innocent do not perish and that those who sow trouble reap it.', ['Job 4:7-8'], {}),
        ('says', 'Job refuses to give up his claim to integrity.', ['Job 27:5-6'], {}),
        ('says', 'A younger man, Elihu, is angry with both Job and the three friends, and then speaks.', ['Job 32:1-6'], {}),
        ('says', 'Job 28 asks where wisdom can be found and ends: the fear of the Lord is wisdom, and turning from evil is understanding.', ['Job 28:12', 'Job 28:28'], {}),
      ]},
    ]},
  'understand': {
    'items': [
      ('silent', 'After chapter 2 the book never mentions Satan again, and God’s speeches from the whirlwind do not mention him.', ['Job 2:7', 'Job 38:1-41:34'], {}),
      ('silent', 'The book does not say when Job lived. It locates him in “the land of Uz.”', ['Job 1:1'], {}),
      ('says', 'Ezekiel names Noah, Daniel, and Job together as examples of righteous men.', ['Ezekiel 14:14'], {}),
      ('says', 'Job declares that his Redeemer lives.', ['Job 19:25'], {}),
    ],
    'deeper': [
      { 'label': 'Translation notes: NLT compared with literal versions', 'items': [
        ('tn', 'Where the NLT says “members of the heavenly court” (Job 1:6; 2:1) and “angels” (Job 38:7), the Hebrew reads “sons of God,” as KJV, ASV, YLT, and BSB render it. The same Hebrew phrase appears in Genesis 6:2, where the NLT keeps “sons of God.” Strong’s lists “angels” among the renderings of the word for God.', ['Job 1:6', 'Job 2:1', 'Job 38:7', 'Genesis 6:2'], {'compare': 'Job 1:6', 'lex': 'Strong’s H1121 (ben): “a son … in the widest sense”; H430 (elohim): KJV renderings include “angels … God (gods)”', 'witnesses': ['KJV', 'ASV', 'YLT', 'BSB'], 'kind': 'translation'}),
        ('tn', 'The KJV’s “Who hath prevented me” uses “prevent” in its older sense of going first. The Hebrew verb means to precede or come before. ASV reads “Who hath first given unto me,” and YLT “Who hath brought before Me.” Compare Paul’s question in Romans 11:35.', ['Job 41:11', 'Romans 11:35'], {'compare': 'Job 41:11', 'lex': 'Strong’s H6923 (qadam): “to project (one self), i.e. precede; hence, to anticipate, hasten, meet”', 'witnesses': ['ASV', 'YLT', 'BSB'], 'kind': 'archaic-english'}),
      ]},
    ]},
  'interpret': {
    'items': [
      ('trad', 'The Babylonian Talmud records a debate about when Job lived, including one rabbi’s view that Job never existed and the story is a parable, and another rabbi’s reply from Job 1:1 that he did exist.', ['Job 1:1'], trad('Jewish', 'Babylonian Talmud, Bava Batra 15a', BB15A)),
    ],
    'deeper': []},
  'connect': {
    'threads': [],
    'items': [
      ('says', 'James points to Job’s perseverance and to the Lord’s compassion and mercy.', ['James 5:11'], {}),
      ('says', 'Paul quotes Job 5:13, that God catches the wise in their craftiness.', ['1 Corinthians 3:19', 'Job 5:13'], {}),
      ('implies', 'Paul’s question “Who has first given to God, that God should repay him?” closely echoes God’s question in Job 41:11.', ['Romans 11:35', 'Job 41:11'], {}),
      ('says', 'Jesus’ disciples ask whether a man’s blindness came from his own sin or his parents’; Jesus answers that it was neither.', ['John 9:2-3'], {}),
    ],
    'deeper': []},
  'reflect': {
    'items': [
      ('q', 'Job’s friends sat with him in silence for seven days before speaking. When is presence more helpful than explanation?', ['Job 2:13'], {}),
      ('q', 'God rebukes the friends even though much of what they said sounds pious. What made their words wrong in his eyes?', ['Job 42:7'], {}),
      ('q', 'For a group: compare the friends’ reasoning with the disciples’ question in John 9. Where do you see the same assumption today?', ['Job 4:7-8', 'John 9:2-3'], {}),
    ],
    'deeper': []},
}},
# ---------------------------------------------------------------- e1-5
{ 'id': 'e1-5', 'ref': 'Genesis 12–50', 'levels': {
  'observe': {
    'items': [
      ('says', 'God calls Abram to leave his land and promises to make him a great nation, and that all the families of the earth will be blessed through him.', ['Genesis 12:1-3'], {}),
      ('says', 'Abram believes the LORD, and the LORD credits it to him as righteousness.', ['Genesis 15:6'], {}),
      ('says', 'In a covenant ceremony a smoking firepot and a flaming torch pass between the halves of the animals.', ['Genesis 15:9-18'], {}),
      ('says', 'God renames Abram as Abraham and gives circumcision as the sign of the covenant.', ['Genesis 17:5', 'Genesis 17:10-11'], {}),
      ('says', 'God tests Abraham by telling him to offer Isaac; the angel of the LORD stops him, and Abraham offers a ram instead.', ['Genesis 22:1-2', 'Genesis 22:11-13'], {}),
      ('says', 'Jacob wrestles with a man until daybreak and is renamed Israel.', ['Genesis 32:24-28'], {}),
      ('says', 'Joseph’s brothers sell him, and he later rises to authority over Egypt.', ['Genesis 37:28', 'Genesis 41:41'], {}),
      ('says', 'Joseph tells his brothers that they intended harm, but God intended it for good.', ['Genesis 50:20'], {}),
    ],
    'deeper': [
      { 'label': 'The promise under pressure', 'items': [
        ('says', 'Sarai is barren, and both Abraham and Sarah laugh at the promise of a son.', ['Genesis 11:30', 'Genesis 17:17', 'Genesis 18:12'], {}),
        ('says', 'Abraham twice presents Sarah as his sister.', ['Genesis 12:11-13', 'Genesis 20:2'], {}),
        ('says', 'Isaac is born when Abraham is 100 years old.', ['Genesis 21:5'], {}),
        ('says', 'God repeats the promise to Isaac and then to Jacob.', ['Genesis 26:3-4', 'Genesis 28:13-14'], {}),
      ]},
    ]},
  'understand': {
    'items': [
      ('says', 'Melchizedek, king of Salem and priest of God Most High, brings out bread and wine and blesses Abram, and Abram gives him a tenth of everything.', ['Genesis 14:18-20'], {}),
      ('says', 'Psalm 110 speaks of a priest forever in the order of Melchizedek, and Hebrews 7 discusses him at length.', ['Psalm 110:4', 'Hebrews 7:1-3'], {}),
      ('says', 'Paul quotes Genesis 15:6 in both Romans and Galatians.', ['Romans 4:3', 'Galatians 3:6'], {}),
      ('says', 'Galatians says Scripture announced the gospel in advance to Abraham with the promise that all nations would be blessed through him.', ['Galatians 3:8'], {}),
      ('says', 'Hebrews says Abraham reasoned that God could raise the dead.', ['Hebrews 11:17-19'], {}),
      ('says', 'James also cites Abraham’s offering of Isaac and Genesis 15:6.', ['James 2:21-23'], {}),
    ],
    'deeper': [
      { 'label': 'Translation notes: NLT compared with literal versions', 'items': [
        ('tn', 'The NLT reads “the LORD counted him as righteous because of his faith.” The Hebrew is shorter: he believed the LORD, and he counted it to him as righteousness. KJV, ASV, and YLT keep that shorter form. The NLT makes the link to Abram’s believing explicit; Paul quotes the shorter form.', ['Genesis 15:6', 'Romans 4:3'], {'compare': 'Genesis 15:6', 'lex': 'Strong’s H539 (aman): “to trust or believe”; H2803 (chashab): “to think, regard, value, compute”; H6666 (tsedaqah): “rightness”', 'witnesses': ['KJV', 'ASV', 'YLT', 'BSB'], 'kind': 'translation'}),
        ('tn', 'The NLT says God “tested Abraham’s faith.” The Hebrew says that God tested Abraham, without the word “faith.” ASV reads “prove” and YLT “tried.” The KJV’s “God did tempt Abraham” uses “tempt” in its older sense of “test”; compare James 1:13.', ['Genesis 22:1', 'James 1:13'], {'compare': 'Genesis 22:1', 'lex': 'Strong’s H5254 (nasah): “to test; by implication, to attempt”', 'witnesses': ['ASV', 'YLT', 'BSB', 'WEB'], 'kind': 'translation'}),
        ('tn', 'The NLT’s “descendants” renders the Hebrew zera, literally “seed,” as KJV, ASV, and YLT keep it. Paul’s argument in Galatians 3:16 turns on the promise saying “seed,” not “seeds.”', ['Genesis 22:18', 'Galatians 3:16'], {'compare': 'Genesis 22:18', 'lex': 'Strong’s H2233 (zera): “seed; figuratively, fruit, plant, sowing-time, posterity”', 'witnesses': ['KJV', 'ASV', 'YLT'], 'kind': 'translation'}),
      ]},
      { 'label': 'Where the text is silent or needs care', 'items': [
        ('silent', 'Genesis 22 does not state Isaac’s age.', ['Genesis 22:1-19'], {}),
        ('silent', 'Genesis does not name the man who wrestles Jacob. Jacob says he has seen God face to face, and Hosea says Jacob struggled with the angel.', ['Genesis 32:30', 'Hosea 12:3-4'], {}),
        ('says', 'Numbers to compare: Genesis 15 foretells 400 years of oppression, Exodus gives 430 years for Israel’s stay in Egypt, and Paul says the law came 430 years after the covenant.', ['Genesis 15:13', 'Exodus 12:40', 'Galatians 3:17'], {}),
      ]},
    ]},
  'interpret': {
    'items': [
      ('trad', 'The Catechism sees Melchizedek’s bread and wine as a prefiguring of the Church’s own offering in the Eucharist.', ['Genesis 14:18'], trad('Catholic', 'Catechism of the Catholic Church §1333', CCC_3Z)),
      ('trad', 'The Catechism describes Melchizedek as a prefiguration of the priesthood of Christ.', ['Genesis 14:18', 'Hebrews 7:1-3'], trad('Catholic', 'Catechism of the Catholic Church §1544', CCC_4T)),
      ('trad', 'The Westminster Confession teaches that before Christ the covenant of grace was administered through promises, sacrifices, circumcision, and other signs that pointed ahead to Christ.', ['Genesis 17:10-11'], trad('Reformed / Presbyterian', 'Westminster Confession of Faith 7.5', WCF)),
      ('trad', 'The Talmud records that Genesis 22, the binding of Isaac, is read on the second day of Rosh Hashanah to recall the merit of the binding.', ['Genesis 22:1-19'], trad('Jewish', 'Babylonian Talmud, Megillah 31a', MEG31A)),
    ],
    'deeper': []},
  'connect': {
    'threads': ['covenants', 'kingdom'],
    'items': [
      ('says', 'Matthew opens Jesus’ genealogy with Abraham, Isaac, and Jacob.', ['Matthew 1:1-2'], {}),
      ('says', 'Paul reads the promise to Abraham’s “seed” (singular) as pointing to Christ, and says those who belong to Christ are Abraham’s seed.', ['Galatians 3:16', 'Galatians 3:29'], {}),
      ('says', 'Stephen retells Joseph’s story in his speech in Acts.', ['Acts 7:9-10'], {}),
      ('says', 'Exodus opens with a new king over Egypt who did not know Joseph, which leads into Era 2.', ['Exodus 1:8'], {}),
    ],
    'deeper': []},
  'reflect': {
    'items': [
      ('q', 'Abraham believed the promise long before he saw it. What promise of God is hardest for you to trust right now?', ['Genesis 15:5-6', 'Romans 4:18-21'], {}),
      ('q', 'Joseph names his brothers’ wrong plainly and still sees God at work. How do both halves of Genesis 50:20 apply to a hard situation you know?', ['Genesis 50:20'], {}),
      ('q', 'For a group: Abraham deceives (Genesis 12:11–13), Jacob deceives his father (27:18–24), and Jacob’s sons sell their brother (37:28). What does it say about God that the promise continues through this family?', ['Genesis 12:11-13', 'Genesis 27:18-24', 'Genesis 37:28'], {}),
    ],
    'deeper': []},
}},
]
