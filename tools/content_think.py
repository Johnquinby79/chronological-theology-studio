"""Era 1 'Think it through' guides (2 Socratic questions) and the Era 1 Comprehension Check pool (20 questions).
Single source of truth. Item tuples: (type, text, refs, extra). Types: says, implies, silent, trad, bg, q, tn.
Every statement is verified per docs/ACCURACY_STANDARD.md and logged in docs/verification/era-1-log.md."""

CCC_59 = {'label': 'Catechism of the Catholic Church §59–60', 'url': 'https://www.vatican.va/archive/ENG0015/__PG.HTM'}
OCA_ABR = {'label': 'Orthodox Church in America, The Orthodox Faith: Abraham', 'url': 'https://www.oca.org/orthodoxy/the-orthodox-faith/doctrine-scripture/salvation-history/abraham'}
RASHI_123 = {'label': 'Rashi on Genesis 12:3 (Sefaria)', 'url': 'https://www.sefaria.org/Rashi_on_Genesis.12.3'}
SD = {'label': 'John Paul II, Salvifici Doloris (1984), §§10–12', 'url': 'https://www.vatican.va/content/john-paul-ii/en/apost_letters/1984/documents/hf_jp-ii_apl_11021984_salvifici-doloris.html'}
BB16A = {'label': 'Babylonian Talmud, Bava Batra 16a (Sefaria)', 'url': 'https://www.sefaria.org/Bava_Batra.16a'}
OCA_HT = {'label': 'Orthodox Church in America, Scripture readings for Holy Thursday', 'url': 'https://www.oca.org/readings/daily/2026/04/09'}

THINK = [
 {
  'id': 'era-1-t0',
  'orig': 'Why does Genesis 12 choose one specific, flawed family (Abraham) to eventually bless "all the families on earth" rather than speaking to every nation at once?',
  'q': 'Genesis 12:1–3 tells of God calling one man, Abram, and promising that all the families of the earth will be blessed through him. What does the text say about how that blessing is meant to reach others, and what does it leave unsaid about why it begins with one man?',
  'audit': 'Original presupposed that (1) Genesis 12 itself calls the family “flawed”, (2) God considered and rejected “speaking to every nation at once”, and (3) the text gives a reason for the choice. None of these is stated in Genesis 12:1–3. Reworded to the text’s own terms and invited the reader to look for what is said and unsaid.',
  'parts': {
   'says': [
    ('says', 'God tells Abram to leave his country, his kindred, and his father’s household for a land God will show him, and promises to make him into a great nation.', ['Genesis 12:1-2'], {}),
    ('says', 'God says he will bless those who bless Abram and curse those who curse him.', ['Genesis 12:3'], {}),
    ('says', 'God says all the families of the earth will be blessed through Abram.', ['Genesis 12:3'], {}),
    ('says', 'The promise of blessing for the nations is repeated to Isaac and to Jacob, where it is tied to their offspring.', ['Genesis 26:2-4', 'Genesis 28:13-14'], {}),
    ('says', 'God says Abraham will become a great nation through whom all the nations of the earth will be blessed, and gives a purpose: that Abraham will command his children and his household after him to keep the way of the LORD by doing what is right and just.', ['Genesis 18:18-19'], {}),
    ('says', 'Galatians says Scripture foretold the gospel to Abraham with the words “All nations will be blessed through you.”', ['Galatians 3:8'], {}),
   ],
   'tension': [
    ('says', 'The promise reaches “all the families of the earth,” yet it is spoken to one man and tied to a great nation from him.', ['Genesis 12:2-3'], {}),
    ('says', 'Abram asks Sarai to say she is his sister; she is taken into Pharaoh’s palace, and the LORD afflicts Pharaoh and his household with plagues.', ['Genesis 12:11-13', 'Genesis 12:15', 'Genesis 12:17'], {}),
    ('says', 'Joshua says Terah, Abraham’s father, lived beyond the Euphrates and worshiped other gods.', ['Joshua 24:2'], {}),
    ('says', 'Melchizedek, king of Salem and priest of God Most High, blesses Abram.', ['Genesis 14:18-20'], {}),
   ],
   'traditions': [
    ('trad', 'The Catechism says God calls Abram “in order to gather together scattered humanity,” and that Abraham’s descendants would be called to prepare for the day when God would gather all his children into the unity of the Church.', ['Genesis 12:1-3'], {'tradition': 'Catholic', 'src': CCC_59}),
    ('trad', 'The Orthodox Church in America teaches that God made “the first promise of His salvation of all the people of the earth” to Abraham, and that the fulfillment of the promise comes in Jesus Christ.', ['Genesis 12:1-3'], {'tradition': 'Orthodox', 'src': OCA_ABR}),
    ('trad', 'Rashi gives as the plain sense of “and in you shall be blessed” that a man will say to his son, “May you become like Abraham.”', ['Genesis 12:3'], {'tradition': 'Jewish', 'src': RASHI_123}),
   ],
   'open': [
    ('silent', 'Genesis 12:1–3 does not give a reason for choosing Abram.', ['Genesis 12:1-3'], {}),
    ('tn', 'In Genesis 12:2 the NLT reads “you will be a blessing to others.” The Hebrew reads “be a blessing,” with no word for “others,” as KJV, ASV, YLT, WEB, and BSB render it. Genesis 12:3 then says all the families of the earth will be blessed through Abram.', ['Genesis 12:2', 'Genesis 12:3'], {'compare': 'Genesis 12:2', 'lex': 'Strong’s H1293 (berakah): “benediction; by implication prosperity”', 'witnesses': ['KJV', 'ASV', 'YLT', 'WEB', 'BSB'], 'kind': 'added-wording'}),
    ('tn', 'In Genesis 18:19 the NLT reads “I have singled him out.” The Hebrew verb is the common word for “know.” KJV reads “I know him,” and ASV, YLT, and WEB read “I have known him.” BSB reads “I have chosen him.”', ['Genesis 18:19'], {'compare': 'Genesis 18:19', 'lex': 'Strong’s H3045 (yada): “to know (properly, to ascertain by seeing); used in a great variety of senses”', 'witnesses': ['KJV', 'ASV', 'YLT', 'WEB', 'BSB'], 'kind': 'translation'}),
    ('silent', 'Genesis 12:1–3 does not mention Babel, so it does not say whether the call is a response to the scattering in Genesis 11:8–9.', ['Genesis 12:1-3', 'Genesis 11:8-9'], {}),
    ('silent', 'Genesis 12:3 does not say how the blessing reaches the other families; it says only that they will be blessed “through” Abram.', ['Genesis 12:3'], {}),
   ],
   'next': [
    ('q', 'Read Genesis 12:3 and Genesis 18:18–19 together. What does each say about the purpose of the promise, and what does each leave unsaid?', ['Genesis 12:3', 'Genesis 18:18-19'], {}),
    ('q', 'Compare Genesis 12:3 with Genesis 28:14. What stays the same in how the promise is stated, and what is added?', ['Genesis 12:3', 'Genesis 28:14'], {}),
   ],
  },
 },
 {
  'id': 'era-1-t1',
  'orig': 'In Job 38–42, God never actually explains *why* Job suffered—He shows Job the grandeur of creation instead. Why is that answer satisfying to Job?',
  'q': 'In God’s speeches in Job 38:1–41:34, God does not tell Job why he suffered; he asks Job questions, including questions about the earth’s foundations, the sea, and wild animals. How does Job respond in Job 42:1–6, and what do you make of that response?',
  'audit': 'Original presupposed that (1) “never” explains across Job 38–42, though 42:7–10 also contains divine speech; (2) creation is “instead” of an explanation, which is an interpretation; and (3) Job finds the answer “satisfying,” which the text does not say. Reworded to the checkable statement about 38:1–41:34 and asked how Job responds in his own words.',
  'parts': {
   'says': [
    ('says', 'The LORD answers Job out of the whirlwind and asks, “Where were you when I laid the foundations of the earth?”', ['Job 38:1', 'Job 38:4'], {}),
    ('says', 'God’s speeches turn to the sea and its boundaries, to lions and ravens, to Behemoth, and to Leviathan.', ['Job 38:8-11', 'Job 38:39-41', 'Job 40:15', 'Job 41:1'], {}),
    ('says', 'Job places his hand over his mouth, and later says he knows God can do all things and that he spoke of things he did not understand.', ['Job 40:4', 'Job 42:2-3'], {}),
    ('says', 'Job says that his ears had heard of God, but now his eyes have seen him.', ['Job 42:5'], {}),
    ('says', 'The LORD tells Eliphaz that he and his two friends have not spoken about him accurately, as his servant Job has.', ['Job 42:7'], {}),
   ],
   'tension': [
    ('says', 'Job says he wants to speak to the Almighty and argue his case before God.', ['Job 13:3', 'Job 23:3-4'], {}),
    ('says', 'Eliphaz says the innocent do not perish and that those who sow trouble reap it, while Job says he will maintain his integrity until he dies.', ['Job 4:7-8', 'Job 27:5-6'], {}),
    ('says', 'In the opening scenes the LORD calls Job blameless and upright, and tells Satan that he incited the LORD against Job “to ruin him without cause.”', ['Job 1:8', 'Job 2:3'], {}),
    ('says', 'God asks Job, “Would you really annul My justice?” and later says Job has spoken about him accurately.', ['Job 40:8', 'Job 42:7'], {}),
   ],
   'traditions': [
    ('trad', 'The Talmud records Rabba linking Job’s complaint about a tempest with God’s answer “out of the tempest”: Job asked whether God had confused Job with an enemy, and God’s answer is read as saying that he does not confuse even hairs or drops of water.', ['Job 9:17', 'Job 38:1'], {'tradition': 'Jewish', 'src': BB16A}),
    ('trad', 'The same Talmud discussion records a disagreement over Job 9:24: Rava says Job sinned in his heart, and Abaye says Job was referring only to Satan.', ['Job 9:24'], {'tradition': 'Jewish', 'src': BB16A}),
    ('trad', 'John Paul II’s Salvifici Doloris says the Book of Job shows that not all suffering is a consequence of a fault, and that the book poses the question of the “why” of suffering but “does not yet give the solution to the problem.”', ['Job 1:8', 'Job 42:7'], {'tradition': 'Catholic', 'src': SD}),
    ('trad', 'The Orthodox Church in America lists Job 38:1–23 and Job 42:1–5 among the readings for Holy Thursday. The source records the reading, not an interpretation of it.', ['Job 38:1-23', 'Job 42:1-5'], {'tradition': 'Orthodox', 'src': OCA_HT}),
   ],
   'open': [
    ('silent', 'In God’s speeches in Job 38:1–41:34, God does not tell Job why he suffered.', ['Job 38:1-41:34'], {}),
    ('silent', 'After chapter 2 the book never mentions Satan again, and God’s speeches from the whirlwind do not mention him.', ['Job 2:7', 'Job 38:1-41:34'], {}),
    ('silent', 'The text does not say whether Job ever learns of the exchange between the LORD and Satan in Job 1–2.', ['Job 1:6-12', 'Job 2:1-7'], {}),
    ('tn', 'In Job 42:6 the Hebrew verb behind “despise” or “abhor” has no stated object. KJV and ASV supply “myself” in brackets, YLT supplies “it” in brackets, and BSB and WEB read “myself.” The NLT reads “I take back everything I said.”', ['Job 42:6'], {'compare': 'Job 42:6', 'lex': 'Strong’s H3988 (ma’as): “to spurn; also (intransitively) to disappear”; H5162 (nacham): “to sigh … to be sorry … to pity, console or (reflexively) rue”', 'witnesses': ['KJV', 'ASV', 'YLT', 'BSB', 'WEB'], 'kind': 'translation'}),
   ],
   'next': [
    ('q', 'What did Job ask for in Job 13:3, and what does he say in Job 42:5?', ['Job 13:3', 'Job 42:5'], {}),
    ('q', 'In Job 42:7 God says Job spoke about him accurately, and in Job 42:3 Job says he spoke of things he did not understand. How might both be true?', ['Job 42:3', 'Job 42:7'], {}),
   ],
  },
 },
]

# ---- Comprehension Check pool. 'opts' has 3 strings; 'ok' is the index of the correct option.
# 'correct' = claim made by the correct option; 'wrong' = {option index: (claim made by that option, refutation refs)}.
def Q(id, block, q, opts, ok, correct_refs, wrong, expl, expl_refs):
    return {'id': id, 'block': block, 'q': q, 'opts': opts, 'ok': ok, 'correct_refs': correct_refs, 'wrong': wrong, 'expl': expl, 'expl_refs': expl_refs}

QUIZ = [
 Q('qz01', 'e1-1', 'On which day does Genesis 1 say God created humankind?', ['The third day', 'The sixth day', 'The seventh day'], 1, ['Genesis 1:26-31'],
   {0: ('God created humankind on the third day.', ['Genesis 1:9-13']), 2: ('God created humankind on the seventh day.', ['Genesis 2:2-3'])},
   'Genesis 1:26–31 records God making humankind in his image, and the section closes with “the sixth day.” On the third day (Genesis 1:9–13) dry land and plants appear; on the seventh day (Genesis 2:2–3) God rests.', ['Genesis 1:26-31', 'Genesis 1:9-13', 'Genesis 2:2-3']),
 Q('qz02', 'e1-1', 'Which tree does God tell the man not to eat from in Genesis 2:16–17?', ['The tree of life', 'Every tree in the garden', 'The tree of the knowledge of good and evil'], 2, ['Genesis 2:16-17'],
   {0: ('God forbade the man to eat from the tree of life.', ['Genesis 2:9', 'Genesis 2:16-17']), 1: ('God forbade the man to eat from every tree in the garden.', ['Genesis 2:16'])},
   'God says the man may eat freely from every tree of the garden except one: the tree of the knowledge of good and evil (Genesis 2:16–17). The tree of life stood in the middle of the garden too (Genesis 2:9).', ['Genesis 2:16-17', 'Genesis 2:9']),
 Q('qz03', 'e1-1', 'When the LORD God asks what they have done, what do the man and the woman each say (Genesis 3:11–13)?', ['The man points to the woman, and the woman points to the serpent.', 'Both say the serpent made them eat.', 'Both deny that they ate the fruit.'], 0, ['Genesis 3:12-13'],
   {1: ('The man and the woman both say the serpent made them eat.', ['Genesis 3:12']), 2: ('The man and the woman both deny that they ate the fruit.', ['Genesis 3:12-13'])},
   'The man says, “The woman whom You gave me, she gave me fruit from the tree, and I ate it,” and the woman says, “The serpent deceived me, and I ate” (Genesis 3:12–13). Both say they ate.', ['Genesis 3:12-13']),
 Q('qz04', 'e1-1', 'When the LORD asks Cain where his brother Abel is, what does Cain answer (Genesis 4:9)?', ['He says Abel has gone to the land of Nod.', 'He confesses at once and asks for mercy.', 'He says he does not know and asks, “Am I my brother’s keeper?”'], 2, ['Genesis 4:8-9'],
   {0: ('Cain says Abel has gone to the land of Nod.', ['Genesis 4:9', 'Genesis 4:16']), 1: ('Cain confesses at once and asks for mercy.', ['Genesis 4:9'])},
   'After killing Abel in the field, Cain answers, “I do not know!” and asks, “Am I my brother’s keeper?” (Genesis 4:8–9). Nod is where Cain himself later settles (Genesis 4:16).', ['Genesis 4:8-9', 'Genesis 4:16']),
 Q('qz05', 'e1-1', 'What does God give as the sign of his covenant with Noah and every living creature (Genesis 9)?', ['A pillar of stones', 'The rainbow', 'Circumcision'], 1, ['Genesis 9:12-17'],
   {0: ('God gave a pillar of stones as the sign of his covenant with Noah.', ['Genesis 9:12-17']), 2: ('God gave circumcision as the sign of his covenant with Noah.', ['Genesis 9:12-17', 'Genesis 17:10-11'])},
   'God says, “I have set My rainbow in the clouds, and it will be a sign of the covenant between Me and the earth” (Genesis 9:12–17). Circumcision is the sign God names later, for the covenant with Abraham (Genesis 17:10–11).', ['Genesis 9:12-17', 'Genesis 17:10-11']),
 Q('qz06', 'e1-1', 'What happens at Babel in Genesis 11?', ['God commands the people to build a tower to reach heaven.', 'The people propose building a city with a tower, and the LORD scatters them over the earth.', 'The LORD destroys the city with a flood.'], 1, ['Genesis 11:3-4', 'Genesis 11:8-9'],
   {0: ('God commanded the people to build a tower to reach heaven.', ['Genesis 11:3-4']), 2: ('The LORD destroyed the city of Babel with a flood.', ['Genesis 11:8-9'])},
   'The people say to one another, “let us build for ourselves a city with a tower,” and the LORD scatters them over the face of all the earth (Genesis 11:3–4, 8–9). The proposal is theirs, and the scattering, not a flood, ends the building.', ['Genesis 11:3-4', 'Genesis 11:8-9']),
 Q('qz07', 'e1-2', 'Which New Testament letter quotes a prophecy of “Enoch, the seventh from Adam”?', ['Philemon', 'Jude', 'Titus'], 1, ['Jude 1:14-15'],
   {0: ('Philemon quotes a prophecy of Enoch.', ['Philemon 1:1-25']), 2: ('Titus quotes a prophecy of Enoch.', ['Titus 1:1-3:15'])},
   'Jude 1:14–15 says Enoch, the seventh from Adam, prophesied about the Lord coming with his holy ones to judge. Extra-canonical note: the prophecy Jude quotes closely matches 1 Enoch 1:9, and 1 Enoch is not in the Protestant or Catholic Bible. Neither Philemon nor Titus mentions Enoch.', ['Jude 1:14-15']),
 Q('qz08', 'e1-3', 'Genesis 5:21–24 gives the Bible’s own account of Enoch. Which statement matches it?', ['Enoch lived 969 years.', 'Enoch built the ark.', 'Enoch lived 365 years and walked with God, and then he was no more, because God took him.'], 2, ['Genesis 5:21-24'],
   {0: ('Enoch lived 969 years.', ['Genesis 5:23', 'Genesis 5:27']), 1: ('Enoch built the ark.', ['Genesis 6:13-22'])},
   'Genesis 5:23–24 says Enoch lived 365 years, walked with God, and was no more because God took him. Methuselah, his son, lived 969 years (Genesis 5:27), and God told Noah, not Enoch, to build the ark (Genesis 6:13–22).', ['Genesis 5:21-24', 'Genesis 5:27', 'Genesis 6:13-22']),
 Q('qz09', 'e1-4', 'How does the LORD describe Job in Job 1:8?', ['A man who is wise but cares nothing about God', 'A man who is blameless and upright, who fears God and shuns evil', 'A man of great wealth but poor character'], 1, ['Job 1:8'],
   {0: ('The LORD describes Job as a man who cares nothing about God.', ['Job 1:8']), 2: ('The LORD describes Job as a man of poor character.', ['Job 1:8'])},
   'The LORD says there is no one on earth like Job, “a man who is blameless and upright, who fears God and shuns evil” (Job 1:8). Job 1:1 describes him the same way.', ['Job 1:8', 'Job 1:1']),
 Q('qz10', 'e1-4', 'How do Job’s three friends first respond when they come to him (Job 2:11–13)?', ['They tell him his suffering must be the result of his sin.', 'They urge him to curse God and die.', 'They sit on the ground with him for seven days and seven nights, and no one speaks.'], 2, ['Job 2:11-13'],
   {0: ('When they first come to Job, his friends tell him his suffering is the result of his sin.', ['Job 2:13']), 1: ('Job’s friends urge him to curse God and die.', ['Job 2:9', 'Job 2:13'])},
   'They sit with Job on the ground seven days and seven nights, and “no one spoke a word to him” (Job 2:11–13). The words “curse God and die” are spoken by Job’s wife (Job 2:9).', ['Job 2:11-13', 'Job 2:9']),
 Q('qz11', 'e1-4', 'How does the LORD begin to answer Job in Job 38:1–4?', ['In a dream at night, asking why Job sinned', 'Through Elihu, asking whether Job still trusts him', 'Out of the whirlwind, asking where Job was when he laid the foundations of the earth'], 2, ['Job 38:1-4'],
   {0: ('The LORD answers Job in a dream at night, asking why Job sinned.', ['Job 38:1-4']), 1: ('The LORD answers Job through Elihu, asking whether Job still trusts him.', ['Job 38:1-4'])},
   'The LORD answers Job “out of the whirlwind” and asks, “Where were you when I laid the foundations of the earth?” (Job 38:1–4). It is God who answers Job directly, not a dream or Elihu.', ['Job 38:1-4']),
 Q('qz12', 'e1-4', 'In Job 42:7, to whom does the LORD say, “My wrath is kindled against you and your two friends”?', ['Elihu the Buzite', 'Eliphaz the Temanite', 'Job'], 1, ['Job 42:7'],
   {0: ('The LORD directs his wrath to Elihu the Buzite in Job 42:7.', ['Job 42:7']), 2: ('The LORD directs his wrath to Job in Job 42:7.', ['Job 42:7'])},
   'The LORD says this to Eliphaz the Temanite, and adds, “you have not spoken about Me accurately, as My servant Job has” (Job 42:7). Job is called “My servant” in the same verse, and Elihu is not mentioned there.', ['Job 42:7']),
 Q('qz13', 'e1-4', 'According to Job 42:10, when does the LORD restore Job’s prosperity?', ['After Job prayed for his friends', 'After Job cursed the day of his birth', 'Before the LORD speaks to Job out of the whirlwind'], 0, ['Job 42:10'],
   {1: ('The LORD restored Job’s prosperity after Job cursed the day of his birth.', ['Job 42:10']), 2: ('The LORD restored Job’s prosperity before he spoke to Job out of the whirlwind.', ['Job 38:1', 'Job 42:7', 'Job 42:10'])},
   'Job 42:10 says, “After Job had prayed for his friends, the LORD restored his prosperity and doubled his former possessions.” Job’s cry about the day of his birth comes much earlier, in Job 3.', ['Job 42:10', 'Job 3:1']),
 Q('qz14', 'e1-4', 'In which part of the book of Job does Satan appear?', ['In the heavenly scenes in chapters 1–2', 'In the friends’ speeches in chapters 4–25', 'In God’s speeches from the whirlwind'], 0, ['Job 1:6-12', 'Job 2:1-7'],
   {1: ('Satan appears in the friends’ speeches in Job 4–25.', ['Job 4:1-25:6']), 2: ('Satan appears in God’s speeches from the whirlwind.', ['Job 38:1-41:34'])},
   'Satan appears before the LORD in Job 1:6–12 and Job 2:1–7. He is not mentioned in the friends’ speeches in chapters 4–25 or in God’s speeches in Job 38:1–41:34.', ['Job 1:6-12', 'Job 2:1-7']),
 Q('qz15', 'e1-5', 'In Genesis 12:3, what does God say will happen through Abram?', ['Only Abram’s own household will be blessed.', 'All the families of the earth will be blessed through him.', 'Those who bless Abram will be cursed.'], 1, ['Genesis 12:3'],
   {0: ('God says only Abram’s own household will be blessed.', ['Genesis 12:3']), 2: ('God says those who bless Abram will be cursed.', ['Genesis 12:3'])},
   'God says, “all the families of the earth will be blessed through you” (Genesis 12:3). In the same verse God says he will bless those who bless Abram.', ['Genesis 12:3']),
 Q('qz16', 'e1-5', 'In Genesis 15:6, what does the LORD credit to Abram as righteousness?', ['His circumcision', 'His offering of Isaac', 'His belief in the LORD'], 2, ['Genesis 15:6'],
   {0: ('The LORD credited Abram’s circumcision to him as righteousness in Genesis 15:6.', ['Genesis 15:6']), 1: ('The LORD credited Abram’s offering of Isaac to him as righteousness in Genesis 15:6.', ['Genesis 15:6'])},
   'Genesis 15:6 says, “Abram believed the LORD, and it was credited to him as righteousness.” Circumcision is commanded later (Genesis 17:10–11), and the offering of Isaac comes later still (Genesis 22).', ['Genesis 15:6', 'Genesis 17:10-11', 'Genesis 22:1-2']),
 Q('qz17', 'e1-5', 'What does God name as the sign of his covenant with Abraham in Genesis 17?', ['The rainbow', 'Circumcision', 'The seventh day'], 1, ['Genesis 17:10-11'],
   {0: ('God named the rainbow as the sign of his covenant with Abraham.', ['Genesis 17:10-11']), 2: ('God named the seventh day as the sign of his covenant with Abraham.', ['Genesis 17:10-11'])},
   'God says every male must be circumcised, and this “will be a sign of the covenant between Me and you” (Genesis 17:10–11). The rainbow is the sign of the covenant with Noah (Genesis 9:12–13).', ['Genesis 17:10-11', 'Genesis 9:12-13']),
 Q('qz18', 'e1-5', 'In Genesis 22:11–13, who stops Abraham, and what does Abraham offer instead of Isaac?', ['Sarah stops him, and he offers a lamb.', 'The angel of the LORD calls from heaven, and Abraham offers a ram caught in a thicket.', 'Isaac is offered and then restored to life.'], 1, ['Genesis 22:11-13'],
   {0: ('Sarah stops Abraham, and he offers a lamb.', ['Genesis 22:11-13']), 2: ('Isaac is offered and then restored to life.', ['Genesis 22:12'])},
   'The angel of the LORD calls to Abraham from heaven, says, “Do not lay a hand on the boy,” and Abraham offers a ram caught in a thicket (Genesis 22:11–13).', ['Genesis 22:11-13']),
 Q('qz19', 'e1-5', 'What new name does Jacob receive after wrestling until daybreak (Genesis 32:24–28)?', ['Abraham', 'Isaac', 'Israel'], 2, ['Genesis 32:24-28'],
   {0: ('Jacob’s new name is Abraham.', ['Genesis 32:28', 'Genesis 17:5']), 1: ('Jacob’s new name is Isaac.', ['Genesis 32:28'])},
   'The man says, “Your name will no longer be Jacob, but Israel” (Genesis 32:28). The name Abraham was given to Abram (Genesis 17:5), and Isaac is Jacob’s father.', ['Genesis 32:24-28', 'Genesis 17:5']),
 Q('qz20', 'e1-5', 'What does Joseph tell his brothers in Genesis 50:19–20?', ['That he will repay them for what they did', 'That God was not involved in what happened', 'That they intended harm, but God intended it for good'], 2, ['Genesis 50:19-20'],
   {0: ('Joseph tells his brothers he will repay them for what they did.', ['Genesis 50:19-21']), 1: ('Joseph tells his brothers that God was not involved in what happened.', ['Genesis 50:20'])},
   'Joseph says, “what you intended against me for evil, God intended for good” (Genesis 50:20). He tells them not to be afraid and promises to provide for them (Genesis 50:19–21).', ['Genesis 50:19-21']),
]

# ---- Balance the position of the correct option (deterministic); keep chronological/ordered lists as written.
_KEEP = {'qz01'}
def _rebalance():
    for i, q in enumerate(QUIZ):
        if q['id'] in _KEEP: continue
        target = i % 3
        shift = (target - q['ok']) % 3
        if not shift: continue
        n = len(q['opts'])
        new_opts = [None] * n; new_wrong = {}
        for j, o in enumerate(q['opts']):
            nj = (j + shift) % n; new_opts[nj] = o
            if j in q['wrong']: new_wrong[nj] = q['wrong'][j]
        q['opts'] = new_opts; q['wrong'] = new_wrong; q['ok'] = (q['ok'] + shift) % n
_rebalance()

for _q in QUIZ:
    if _q['id'] == 'qz07':
        _q['expl_src'] = {'label': '1 Enoch 1:9, R. H. Charles translation (1917)', 'url': 'https://sacred-texts.com/bib/boe/boe004.htm'}
