# Era 7 (Early Church & Letters) "Think it through" guide. Verification log: docs/verification/tit-era-7-log.md
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tit_common import *
ERA_ID = 'era-7'; ERA_TITLE = 'Era 7 (Early Church & Letters): Think it through'; WITNESS_NOTE = NT_WITNESSES
OCA_JAS = OCA + 'new-testament/letters-of-saint-james'
AC6 = BOC + 'augsburg-confession/of-new-obedience/'
RASHI_GEN156 = SEF('Rashi_on_Genesis.15.6')
THINK = [
 {
  'id': 'era-7-t0',
  'orig': 'Paul says in Romans 3:28 that we are made right with God through faith, not by obeying the law—while James 2:24 says we are shown to be right by what we do, not by faith alone. How can both statements be true depending on the problem each author is confronting?',
  'q': 'Romans 3:28 says a person is justified by faith apart from works of the law; James 2:24 says a person is justified by works and not by faith only. Both quote Genesis 15:6 about Abraham. What does each passage mean by faith and works, what example does each use, and how have traditions read the two together?',
  'audit': 'Original quoted the NLT’s two different renderings (“made right with God” in Romans 3:28, “shown to be right” in James 2:24), which can suggest two different verbs; the Greek uses the same verb in both (see the translation note). It also presupposed that each author is “confronting” a specific problem, which neither passage states outright. Reworded to the texts’ own terms and examples and to how traditions relate them.',
  'scope': ['Romans 3:20-28', 'Romans 4:1-5', 'James 2:14-26', 'Genesis 15:6', 'Galatians 5:6', 'Ephesians 2:8-10'],
  'parts': {
   'says': [
    ('says', 'Paul writes that by the works of the law no one will be justified in God’s sight, and that “a man is justified by faith apart from the works of the law” (WEB).', ["Romans 1:1", "Romans 3:20", "Romans 3:28"], {'v': ('PARTIAL', 'Authorship (“Paul”) is stated in Romans 1:1, which was not cited; added.')}),
    ('says', 'Paul says that if Abraham was justified by works he has something to boast about, “but not toward God,” and quotes, “Abraham believed God, and it was accounted to him for righteousness” (WEB).', ['Romans 4:2-3', 'Genesis 15:6'], {}),
    ('says', 'James asks what good it is if someone says he has faith but has no works, and gives the example of telling a brother or sister in need of clothing and food, “Go in peace,” without giving them what the body needs.', ["James 1:1", "James 2:14-16"], {'v': ('PARTIAL', 'Authorship (“James”) is stated in James 1:1, which was not cited; added.')}),
    ('says', 'James says Abraham was justified by works when he offered Isaac on the altar, that his faith worked with his works, and that Genesis 15:6 was thereby fulfilled.', ['James 2:21-23', 'Genesis 15:6'], {}),
    ('says', 'James concludes, “by works a man is justified, and not only by faith” (WEB), and adds that “faith apart from works is dead.”', ['James 2:24', 'James 2:26'], {}),
   ],
   'tension': [
    ('says', 'Both passages use Abraham and quote Genesis 15:6; Romans 4 points to his believing, and James 2 points to his offering of Isaac.', ['Romans 4:3', 'James 2:21-23'], {}),
    ('says', 'Romans 3:28 speaks of “works of the law”; James 2 gives as examples meeting a needy brother or sister’s bodily needs and Rahab receiving the messengers.', ['Romans 3:28', 'James 2:15-16', 'James 2:25'], {'v': ('PARTIAL', '“The works in view” is an interpretive summary; narrowed to the words and examples each passage uses.')}),
    ('says', 'James says even the demons believe that God is one, and shudder.', ['James 2:19'], {}),
    ('says', 'Paul elsewhere writes of “faith working through love” (WEB) and says believers are saved by grace through faith, not of works, yet created in Christ Jesus for good works.', ["Galatians 1:1", "Galatians 5:6", "Ephesians 1:1", "Ephesians 2:8-10"], {'v': ('PARTIAL', 'Authorship (“Paul”) is stated in Galatians 1:1 and Ephesians 1:1, which were not cited; added.')}),
   ],
   'traditions': [
    ('trad', 'The Catechism quotes James, “faith apart from works is dead,” and teaches that when faith is deprived of hope and love it does not fully unite the believer to Christ.', ['James 2:26', 'Galatians 5:6'], trad('Catholic', 'Catechism of the Catholic Church §1815', CCC('66'), 'But "faith apart from works is dead": 81 when it is deprived of hope and love, faith does not fully unite the believer to Christ and does not make him a living member of his Body')),
    ('trad', 'An Orthodox catechetical text says the letter of James aims to correct the false opinion that, because Christians are freed from the ritual works of the Mosaic law through faith in Christ, they need not do any good works, and that it writes against salvation by “faith alone” without the works a believer must perform if his faith is genuine.', ['James 2:14-26'], trad('Eastern Orthodox', 'OCA, The Orthodox Faith, Vol. I: “Letters of Saint James”', OCA_JAS, 'It aims to correct the false opinion that because Christians are freed from the ritual works of the Mosaic law through faith in Christ, they need not do any good works whatsoever and are not subject to any law at all. Thus, the author writes very clearly against the doctrine of salvation by “faith alone” without the good works that the believer must necessarily perform if his faith is genuine')),
    ('trad', 'The Augsburg Confession teaches that faith “is bound to bring forth good fruits,” and that good works commanded by God are necessary, but that we should not rely on those works to merit justification before God.', ['Romans 3:28', 'James 2:17'], trad('Lutheran', 'Augsburg Confession, Article VI (Book of Concord)', AC6, 'Also they teach that this faith is bound to bring forth good fruits, and that it is necessary to do good works commanded by God, because of God’s will, but that we should not rely on those works to merit justification')),
    ('trad', 'The Westminster Confession says faith is “the alone instrument of justification,” yet “is it not alone in the person justified,” and is “no dead faith, but worketh by love.”', ['Romans 3:28', 'James 2:17', 'Galatians 5:6'], trad('Reformed', 'Westminster Confession of Faith 11.2 (OPC)', WCF, 'is the alone instrument of justification: yet is it not alone in the person justified, but is ever accompanied with all other saving graces, and is no dead faith, but worketh by love')),
    ('trad', 'The Church of England’s Articles say “we are justified by Faith only,” and that good works, the fruits of faith, “do spring out necessarily of a true and lively Faith,” so that by them a lively faith may be known “as a tree discerned by the fruit.”', ['Romans 3:28', 'James 2:18'], trad('Anglican', 'Thirty-Nine Articles, Articles XI–XII (Church of England)', ART39, 'that we are justified by Faith only is a most wholesome Doctrine…do spring out necessarily of a true and lively Faith; insomuch that by them a lively Faith may be as evidently known as a tree discerned by the fruit')),
    ('trad', 'On Genesis 15:6 itself, Rashi comments that the Holy One “accounted it unto Abraham as a merit, because of the faith with which he had trusted in Him.”', ['Genesis 15:6'], trad('Jewish', 'Rashi on Genesis 15:6 (Sefaria)', RASHI_GEN156, 'The Holy One, blessed be He, accounted it unto Abraham as a merit, because of the faith with which he had trusted in Him')),
   ],
   'open': [
    ('tn', 'The NLT reads “made right with God” in Romans 3:28 and “shown to be right with God” in James 2:24. The Greek verb is the same in both, dikaioo: KJV, ASV, BSB, and WEB read “justified” in both verses, and YLT reads “declared righteous” in both.', ['Romans 3:28', 'James 2:24'], tn('James 2:24', 'Strong’s G1344 (dikaioo): “to render (i.e. show or regard as) just or innocent”', r'\bjustified\b', witnesses=['KJV', 'ASV', 'BSB', 'WEB'])),
    ('silent', 'Romans 3:28 does not use the word “alone” or “only” (BSB, WEB).', ['Romans 3:28'], {}),
    ('silent', 'James 2:14–26 does not name Paul, and Romans 3–4 does not name James.', ['James 2:14-26', 'Romans 3:1-4:25'], {}),
   ],
   'next': [
    ('q', 'Read Romans 4:1–5 and James 2:21–23 side by side. What part of Abraham’s story does each writer point to, and what does each conclude from it?', ['Romans 4:1-5', 'James 2:21-23'], {}),
    ('q', 'James 2:19 says the demons believe. Set that beside Galatians 5:6. What kind of faith does each passage describe?', ['James 2:19', 'Galatians 5:6'], {}),
   ],
  },
 },
]
BLOCKS = think_blocks(THINK)
CUT = []
ABSENCE = [
 ('era-7-t0.open.2', 'No “alone”/“only” in Romans 3:28', ['Romans 3:28'], r'\balone\b|\bonly\b', []),
 ('era-7-t0.open.3', 'James 2 does not name Paul; Romans 3–4 does not name James', ['James 2:14-26', 'Romans 3:1-4:25'], r'\bPaul\b|\bJames\b', []),
]
TN_REVIEW = [
  ('Romans 3:28 / James 2:24', 'dikaioo — “justified” (KJV/ASV/BSB/WEB), “declared righteous” (YLT) / NLT “made right with God” and “shown to be right with God”', 'kept', 'The original question quoted the two NLT renderings; interlinear shows G1344 in both verses.'),
  ('Watch-list words (pistis, theos, dikaiosyne, christos, charis, sarx, adelphoi, pneuma, tsedaqah, agape)', 'standard renderings', 'dropped', 'Statements quote BSB/WEB wording directly; no statement turns on an NLT difference for these words beyond the dikaioo note.'),
]
COVERAGE_NOTE = ('Coverage note. Catholic, Eastern Orthodox, Lutheran, Reformed, and Anglican statements are all drawn from official or primary texts. '
  'The Jewish statement concerns Genesis 15:6 only; no Jewish source addresses Romans or James, and none is implied.')
