# Era 7 (The Early Church: Acts & Letters) Go Deeper content. Verification log: docs/verification/era-7-log.md
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
ERA_ID = 'era-7'; ERA_TITLE = 'Era 7 (The Early Church: Acts & Letters)'; WITNESS_NOTE = NT_WITNESSES
OCA_NT = OCA + 'new-testament/'
OCA_ACTS = OCA_NT + 'acts-of-the-apostles1'; OCA_PAUL = OCA_NT + 'letters-of-saint-paul'; OCA_JAS = OCA_NT + 'letters-of-saint-james'
OCA_PET = OCA_NT + 'letters-of-saint-peter'; OCA_JN = OCA_NT + 'letters-of-saint-john'; OCA_JUDE = OCA_NT + 'letter-of-saint-jude'
AC4 = BOC + 'augsburg-confession/of-justification/'; AC6 = BOC + 'augsburg-confession/of-new-obedience/'
UMC = 'https://www.umc.org/en/content/articles-of-religion'
UMC_NOTE = {'snote': 'Fetched with WebFetch on 2026-12-09; direct curl requests to umc.org return HTTP 403, so the excerpt was matched against that fetched copy.'}
ENOCH1 = 'https://sacred-texts.com/bib/boe/boe004.htm'
ODEBERG = 'https://archive.org/download/3enochorhebrewbo00unse/3enochorhebrewbo00unse_djvu.txt'
ODEBERG_NOTE = {'snote': 'Hugo Odeberg, 3 Enoch or the Hebrew Book of Enoch (Cambridge University Press, 1928), Internet Archive scan (Princeton Theological Seminary Library copy); matched against the scan’s OCR text.'}
EJW = 'https://www.earlyjewishwritings.com/3enoch.html'
BLOCKS = [
# ---------------------------------------------------------------- e7-1
{ 'id': 'e7-1', 'ref': 'Acts 1–14; James', 'scope': ['Acts 1-14', 'James 1-5'], 'levels': {
  'observe': {
    'items': [
      ('says', 'Before he is taken up, Jesus tells the apostles they will receive power when the Holy Spirit comes on them and will be his witnesses in Jerusalem, Judea and Samaria, and to the ends of the earth.', ['Acts 1:8-9'], {}),
      ('says', 'On the day of Pentecost a sound like a mighty rushing wind fills the house, tongues like fire rest on each of them, and they are all filled with the Holy Spirit and speak in other tongues.', ['Acts 2:1-4'], {}),
      ('says', 'Peter tells them to repent and be baptized in the name of Jesus Christ for the forgiveness of their sins, and about three thousand are added that day.', ['Acts 2:38', 'Acts 2:41'], {'v': ('PARTIAL', '“The crowd” is not in the cited verses; narrowed.')}),
      ('says', 'As he is stoned, Stephen calls out, “Lord Jesus, receive my spirit,” and “Lord, do not hold this sin against them.”', ['Acts 7:59-60'], {'v': ('PARTIAL', 'BSB “appealed … cried out”; “prays” replaced with the text’s own verbs.')}),
      ('says', 'The witnesses lay their garments at the feet of a young man named Saul.', ['Acts 7:58'], {}),
      ('says', 'On the road to Damascus a light from heaven flashes around Saul, and a voice says, “Saul, Saul, why do you persecute Me?” … “I am Jesus, whom you are persecuting.”', ['Acts 9:3-5'], {}),
      ('says', 'Peter says that God does not show favoritism but welcomes those from every nation who fear Him and do what is right.', ['Acts 10:34-35'], {'v': ('PARTIAL', 'Cornelius’s house is not in the cited verses; “accepts” matched to BSB “welcomes.”')}),
      ('says', 'The disciples are first called Christians at Antioch.', ['Acts 11:26'], {}),
    ],
    'deeper': [
      { 'label': 'Patterns to notice', 'items': [
        ('says', 'The first believers devote themselves to the apostles’ teaching and to the fellowship, to the breaking of bread and to prayer.', ['Acts 2:42'], {}),
        ('says', 'Peter and the other apostles answer, “We must obey God rather than men.”', ['Acts 5:29'], {'v': ('PARTIAL', 'The council setting is not in the cited verse; removed.')}),
        ('says', 'The Holy Spirit says, “Set apart for Me Barnabas and Saul for the work to which I have called them,” and after fasting and prayer they lay their hands on them and send them off.', ['Acts 13:2-3'], {'v': ('PARTIAL', '“The church” is not in the cited verses; matched to 13:3.')}),
      ]},
    ]},
  'understand': {
    'items': [
      ('says', 'Peter explains Pentecost with words spoken through the prophet Joel: in the last days God will pour out His Spirit on all people.', ['Acts 2:16-17', 'Joel 2:28'], {}),
      ('says', 'Peter says that salvation exists in no one else, for there is no other name under heaven given to men by which we must be saved.', ['Acts 4:12'], {'v': ('PARTIAL', '“The rulers” is not in the cited verse; removed.')}),
      ('says', 'James says to be doers of the word, and not hearers only.', ['James 1:22'], {}),
      ('says', 'James says faith by itself, if it does not result in action, is dead, and that a man is justified by his deeds (WEB “works”) and not by faith alone.', ['James 2:17', 'James 2:24'], {'v': ('PARTIAL', 'Matched to BSB wording (“action,” “deeds”); WEB reads “works.”')}),
    ],
    'deeper': [
      { 'label': 'Translation notes: NLT compared with literal versions', 'items': [
        ('tn', 'In Acts 2:4 KJV, ASV, YLT, and BSB say the disciples began to speak with (or in) “other tongues”; the NLT reads “other languages.” Strong’s defines the Greek glossa as “the tongue; by implication, a language (specially, one naturally unacquired).” In 2:6 the crowd hears them speaking in each one’s own language.', ['Acts 2:4', 'Acts 2:6'], tn('Acts 2:4', 'Strong’s G1100 (glossa): “the tongue; by implication, a language (specially, one naturally unacquired)”', r'\btongues\b', witnesses=['KJV', 'ASV', 'YLT', 'BSB'])),
        ('tn', 'In James 1:2 KJV, ASV, and YLT read “temptations,” BSB “trials,” and the NLT “troubles.” Strong’s defines the Greek peirasmos as “a putting to proof (by experiment (of good), experience (of evil), solicitation, discipline or provocation); by implication, adversity.” Later in the chapter James says God tempts no one (1:13).', ['James 1:2', 'James 1:13'], tn('James 1:2', 'Strong’s G3986 (peirasmos): “a putting to proof (by experiment (of good), experience (of evil), solicitation, discipline or provocation); by implication, adversity”', r'temptations|trials', kind='range', witnesses=['KJV', 'ASV', 'YLT', 'BSB'])),
      ]},
      { 'label': 'Where the text is silent or needs care', 'items': [
        ('silent', 'None of the three accounts of Saul’s experience on the Damascus road mentions a horse; Acts 26:14 says they all fell to the ground.', ['Acts 9:1-9', 'Acts 22:6-11', 'Acts 26:12-18'], {}),
        ('says', 'The accounts describe the companions differently: in Acts 9:7 they hear the voice but do not see anyone; in Acts 22:9 Paul says they saw the light but could not understand the voice of the One speaking to him (WEB “didn’t understand”; KJV “heard not”).', ['Acts 9:7', 'Acts 22:9'], {'v': ('PARTIAL', 'Matched to BSB wording (“did not see anyone,” “could not understand”).')}),
        ('silent', 'The letter of James calls its author only “James, a servant of God and of the Lord Jesus Christ”; it does not say which James he is.', ['James 1:1', 'James 1-5'], {}),
      ]},
    ]},
  'interpret': {
    'items': [
      ('trad', 'The Catechism teaches that on the day of Pentecost “Christ’s Passover is fulfilled in the outpouring of the Holy Spirit.”', ['Acts 2:1-4'], trad('Catholic', 'Catechism of the Catholic Church §731', CCC('24'), "On the day of Pentecost when the seven weeks of Easter had come to an end, Christ's Passover is fulfilled in the outpouring of the Holy Spirit")),
      ('trad', 'The Catechism cites James 5:14-15 as the apostolic Church’s “own rite for the sick.”', ['James 5:14-15'], trad('Catholic', 'Catechism of the Catholic Church §1510', CCC('4K'), 'However, the apostolic Church has its own rite for the sick, attested to by St. James')),
      ('trad', 'The Orthodox Church in America’s catechetical text says the first chapters of Acts “provide us with a vivid picture of the primitive Christian community being built up through the work of the apostles.”', ['Acts 2:42'], trad('Eastern Orthodox', 'OCA, The Orthodox Faith, Vol. I: “Acts of the Apostles”', OCA_ACTS, 'The first chapters of the book tell the story of the first days of the Church in Jerusalem and provide us with a vivid picture of the primitive Christian community being built up through the work of the apostles')),
      ('trad', 'The same text says James “writes very clearly against the doctrine of salvation by ‘faith alone’ without the good works that the believer must necessarily perform if his faith is genuine,” and that James 5 is the first epistle reading for the Orthodox sacrament of the unction of the sick.', ['James 2:24', 'James 5:14-15'], trad('Eastern Orthodox', 'OCA, The Orthodox Faith, Vol. I: “Letters of Saint James”', OCA_JAS, 'Thus, the author writes very clearly against the doctrine of salvation by “faith alone” without the good works that the believer must necessarily perform if his faith is genuine … The letter of James also provides the Church with the first epistle reading for its sacrament of the unction of the sick')),
      ('trad', 'The Augsburg Confession (Lutheran) teaches that “this faith is bound to bring forth good fruits,” and that good works are necessary “because of God’s will,” but that we should not rely on them “to merit justification.”', ['James 2:17', 'James 2:24'], trad('Lutheran', 'Augsburg Confession, Article VI', AC6, 'Also they teach that this faith is bound to bring forth good fruits, and that it is necessary to do good works commanded by God, because of God’s will, but that we should not rely on those works to merit justification')),
      ('trad', 'The Thirty-Nine Articles (Anglican) teach that good works “are the fruits of Faith, and follow after Justification,” and “spring out necessarily of a true and lively Faith; insomuch that by them a lively Faith may be as evidently known as a tree discerned by the fruit.”', ['James 2:17-18'], trad('Anglican', 'Thirty-Nine Articles, Article XII', ART39, "Good Works, which are the fruits of Faith, and follow after Justification … do spring out necessarily of a true and lively Faith; insomuch that by them a lively Faith may be as evidently known as a tree discerned by the fruit")),
      ('trad', 'The Mishnah records of Gamaliel the Elder (named in Acts 5:34 as a teacher of the law): “from the time when Rabban Gamliel the Elder died, the honor of the Torah ceased, and purity and asceticism died.”', ['Acts 5:34'], trad('Jewish', 'Mishnah Sotah 9:15', SEF('Mishnah_Sotah.9.15'), 'from the time when Rabban Gamliel the Elder died, the honor of the Torah ceased, and purity and asceticism died')),
      ('trad', 'Pirkei Avot records the saying of Shimon, Rabban Gamaliel’s son: “Study is not the most important thing, but actions.”', ['James 1:22'], trad('Jewish', 'Mishnah, Pirkei Avot 1:17', SEF('Pirkei_Avot.1.17'), 'Study is not the most important thing, but actions')),
    ],
    'deeper': []},
  'connect': {
    'threads': ['covenants', 'kingdom'],
    'items': [
      ('says', 'At Babel the LORD confused the language of the whole world; at Pentecost each one in the crowd hears them speaking his own language.', ['Genesis 11:9', 'Acts 2:1', 'Acts 2:5-6'], {'v': ('PARTIAL', 'BSB “whole world”; “disciples” removed; Acts 2:1 (Pentecost) added to the references.')}),
      ('says', 'Over forty days Jesus speaks about the kingdom of God, and the disciples ask, “Lord, will You at this time restore the kingdom to Israel?”', ['Acts 1:3', 'Acts 1:6'], {}),
      ('says', 'Peter says the promise belongs to his hearers and their children and to all who are far off.', ['Acts 2:39'], {'v': ('PARTIAL', '“The crowd” is not in the cited verse; matched to “belongs to you.”')}),
    ],
    'deeper': []},
  'reflect': {
    'items': [
      ('q', 'Stephen’s last words echo forgiveness rather than revenge (Acts 7:59-60). What would it take for you to pray that way for someone who has wronged you?', ['Acts 7:59-60'], {}),
      ('q', 'For a group: James says faith without works is dead (James 2:17). Where does your group see faith and action meeting, or coming apart?', ['James 2:14-17'], {}),
    ],
    'deeper': []},
}},
# ---------------------------------------------------------------- e7-2
{ 'id': 'e7-2', 'ref': 'Acts 15–18; Galatians; 1 Thessalonians; 2 Thessalonians', 'scope': ['Acts 15-18', 'Galatians 1-6', '1 Thessalonians 1-5', '2 Thessalonians 1-3'], 'levels': {
  'observe': {
    'items': [
      ('says', 'Men from Judea teach the brothers in Antioch, “Unless you are circumcised according to the custom of Moses, you cannot be saved.”', ['Acts 15:1'], {}),
      ('says', 'The apostles and elders meet to look into this matter.', ['Acts 15:6'], {'v': ('PARTIAL', 'Jerusalem is not named in the cited verse; “question” matched to “matter.”')}),
      ('says', 'James judges that they should not cause trouble for the Gentiles who are turning to God, but write telling them to abstain from food polluted by idols, from sexual immorality, from the meat of strangled animals, and from blood.', ["Acts 15:13", "Acts 15:19-20"], {'v': ('PARTIAL', 'James is named in 15:13 (added); wording matched to BSB.')}),
      ('says', 'Paul and Barnabas have such a sharp disagreement that they part company.', ['Acts 15:39'], {}),
      ('says', 'In a vision a man of Macedonia urges Paul, “Come over to Macedonia and help us.”', ['Acts 16:9'], {}),
      ('says', 'About midnight Paul and Silas are praying and singing hymns to God when a strong earthquake shakes the foundations of the prison.', ['Acts 16:25-26'], {'v': ('PARTIAL', 'Philippi is not named in the cited verses; removed.')}),
      ('says', 'In Athens Paul tells the Areopagus he found an altar inscribed “To an unknown God.”', ['Acts 17:22-23'], {}),
      ('says', 'In Corinth Paul stays with Aquila and Priscilla and works with them, since they are tentmakers like him.', ['Acts 18:1-3'], {}),
    ],
    'deeper': [
      { 'label': 'Patterns to notice', 'items': [
        ('says', 'The Bereans receive the message with great eagerness and examine the Scriptures every day to see if these teachings are true.', ['Acts 17:11'], {'v': ('PARTIAL', 'Matched to BSB wording.')}),
        ('says', 'Paul says the gospel he preached is not of human origin; he received it by revelation of Jesus Christ.', ['Galatians 1:11-12'], {}),
        ('says', 'Paul says that when Cephas came to Antioch, he opposed him to his face.', ['Galatians 2:11'], {}),
      ]},
    ]},
  'understand': {
    'items': [
      ('says', 'Paul writes that a man is not justified by works of the law, but by faith in Jesus Christ.', ['Galatians 2:16'], {}),
      ('says', 'Paul writes that there is neither Jew nor Greek, slave nor free, male nor female, for all are one in Christ Jesus.', ['Galatians 3:28'], {}),
      ('says', 'Paul lists the fruit of the Spirit: love, joy, peace, patience, kindness, goodness, faithfulness, gentleness, and self-control.', ['Galatians 5:22-23'], {}),
      ('says', 'Paul writes that the Lord Himself will descend from heaven with the trumpet of God, the dead in Christ will rise first, and those still alive will be caught up together with them to meet the Lord in the air.', ['1 Thessalonians 4:16-17'], {}),
      ('says', 'Paul writes that the day of the Lord will not come until the rebellion comes and the man of lawlessness is revealed.', ['2 Thessalonians 2:2-3'], {}),
    ],
    'deeper': [
      { 'label': 'Translation notes: NLT compared with literal versions', 'items': [
        ('tn', 'In Galatians 5:16 KJV, ASV, YLT, and BSB speak of the desire (or lust) “of the flesh”; the NLT reads “what your sinful nature craves.” Strong’s defines the Greek sarx as “flesh … or (by implication) human nature (with its frailties (physically or morally) and passions).” The same word is in the list of the works of the flesh in 5:19.', ['Galatians 5:16', 'Galatians 5:19'], tn('Galatians 5:16', 'Strong’s G4561 (sarx): “flesh (as stripped of the skin) … or (by implication) human nature (with its frailties (physically or morally) and passions)”', r'\bflesh\b', witnesses=['KJV', 'ASV', 'YLT', 'BSB'])),
        ('tn', 'In 1 Thessalonians 4:13 KJV, ASV, and YLT speak of those who are “asleep” or have “fallen asleep,” BSB “those who sleep in death,” and the NLT “the believers who have died.” Strong’s defines the Greek koimao as “to put to sleep, i.e. (passively or reflexively) to slumber; figuratively, to decease.”', ['1 Thessalonians 4:13'], tn('1 Thessalonians 4:13', 'Strong’s G2837 (koimao): “to put to sleep, i.e. (passively or reflexively) to slumber; figuratively, to decease”', r'asleep|sleep', witnesses=['KJV', 'ASV', 'YLT', 'BSB'])),
      ]},
      { 'label': 'Where the text is silent or needs care', 'items': [
        ('silent', 'The council’s letter to the Gentile believers does not require circumcision; it lists only the four abstentions. In WEB (and KJV) 15:24 the letter mentions circumcision only as what the unauthorized teachers were saying; BSB does not include that phrase.', ['Acts 15:23-29'], {'v': ('PARTIAL', 'Absence check found “circumcised” in WEB 15:24 (the troublemakers’ words; the phrase is absent from BSB); the claim now says so.')}),
        ('says', 'Paul says that fourteen years later he went up again to Jerusalem with Barnabas, taking Titus along, and that Titus, though a Greek, was not compelled to be circumcised.', ['Galatians 2:1-3'], {'v': ('PARTIAL', 'The second sentence (what Galatians does not say about Acts 15) cannot be checked by script; cut.')}),
        ('says', 'About the times and seasons, Paul writes that the Day of the Lord will come like a thief in the night.', ['1 Thessalonians 5:1-2'], {'v': ('PARTIAL', 'BSB “times and seasons.”')}),
      ]},
    ]},
  'interpret': {
    'items': [
      ('trad', 'The Orthodox Church in America’s catechetical text calls Acts 15 the account of “the first council of the Church in Jerusalem,” which “established the conditions under which the gentiles could enter the Church relative to the Mosaic law.”', ['Acts 15:6', 'Acts 15:28-29'], trad('Eastern Orthodox', 'OCA, The Orthodox Faith, Vol. I: “Acts of the Apostles”', OCA_ACTS, 'the famous fifteenth chapter in which the first council of the Church in Jerusalem is described, the council which established the conditions under which the gentiles could enter the Church relative to the Mosaic law')),
      ('trad', 'The Westminster Confession (Reformed) teaches that “there ought to be such assemblies as are commonly called synods or councils,” and that their decrees, “if consonant to the Word of God, are to be received with reverence and submission.”', ['Acts 15:6', 'Acts 15:28'], trad('Reformed', 'Westminster Confession of Faith 31.1–2', WCF, 'there ought to be such assemblies as are commonly called synods or councils … which decrees and determinations, if consonant to the Word of God, are to be received with reverence and submission')),
      ('trad', 'The Thirty-Nine Articles (Anglican) teach that general councils “may err, and sometimes have erred, even in things pertaining unto God.”', ['Acts 15:6'], trad('Anglican', 'Thirty-Nine Articles, Article XXI', ART39, 'they may err, and sometimes have erred, even in things pertaining unto God')),
      ('trad', 'The Catechism teaches that justification is “the acceptance of God’s righteousness through faith in Jesus Christ,” and that with it “faith, hope, and charity are poured into our hearts.”', ['Galatians 2:16'], trad('Catholic', 'Catechism of the Catholic Church §1991', CCC('6Y'), "Justification is at the same time the acceptance of God's righteousness through faith in Jesus Christ … With justification, faith, hope, and charity are poured into our hearts")),
      ('trad', 'The Augsburg Confession (Lutheran) teaches that people “cannot be justified before God by their own strength, merits, or works, but are freely justified for Christ’s sake, through faith.”', ['Galatians 2:16'], trad('Lutheran', 'Augsburg Confession, Article IV', AC4, 'men cannot be justified before God by their own strength, merits, or works, but are freely justified for … Christ’s sake, through faith')),
      ('trad', 'The Westminster Confession (Reformed) teaches that God justifies “not by infusing righteousness into them, but by pardoning their sins, and by accounting and accepting their persons as righteous.”', ['Galatians 2:16'], trad('Reformed', 'Westminster Confession of Faith 11.1', WCF, 'Those whom God effectually calleth, he also freely justifieth: not by infusing righteousness into them, but by pardoning their sins, and by accounting and accepting their persons as righteous')),
      ('trad', 'The United Methodist Articles of Religion teach: “We are accounted righteous before God only for the merit of our Lord and Saviour Jesus Christ, by faith, and not for our own works or deservings.”', ['Galatians 2:16'], trad('Methodist', 'United Methodist Articles of Religion, Article IX', UMC, 'We are accounted righteous before God only for the merit of our Lord and Saviour Jesus Christ, by faith, and not for our own works or deservings', **UMC_NOTE)),
      ('trad', 'The Orthodox text summarizes Galatians as the gospel “of salvation not by the law, but by grace and faith in the crucified Savior Who gives the Holy Spirit to all who believe,” and says of the Thessalonian letters that “as Jesus truly rose, so will all ‘those who have fallen asleep.’”', ['Galatians 3:2', '1 Thessalonians 4:14'], trad('Eastern Orthodox', 'OCA, The Orthodox Faith, Vol. I: “Letters of Saint Paul”', OCA_PAUL, 'the gospel of salvation not by the law, but by grace and faith in the crucified Savior Who gives the Holy Spirit to all who believe … the apostle teaches that as Jesus truly rose, so will all “those who have fallen asleep”')),
    ],
    'deeper': []},
  'connect': {
    'threads': ['covenants'],
    'items': [
      ('says', 'Paul quotes Genesis: Abraham believed God, and it was credited to him as righteousness; and the Scripture foretold, “All nations will be blessed through you.”', ['Galatians 3:6-8', 'Genesis 15:6', 'Genesis 12:3'], {}),
      ('says', 'James cites the prophets: “After this I will return and rebuild the fallen tent of David.”', ["Acts 15:13", "Acts 15:15-16", "Amos 9:11"], {'v': ('PARTIAL', 'James is named in 15:13; reference added.')}),
      ('says', 'Paul writes that when the time had fully come, God sent His Son, born of a woman, born under the law.', ['Galatians 4:4'], {'v': ('PARTIAL', 'Matched to BSB (“the time had fully come”).')}),
    ],
    'deeper': []},
  'reflect': {
    'items': [
      ('q', 'The Bereans checked what they heard against the Scriptures every day (Acts 17:11). How do you test what you are taught?', ['Acts 17:11'], {}),
      ('q', 'For a group: The Jerusalem meeting settled a hard dispute by listening, testimony, and Scripture (Acts 15:6-21). What can a group learn from how that disagreement was handled?', ['Acts 15:6-21'], {}),
    ],
    'deeper': []},
}},
# ---------------------------------------------------------------- e7-2b
{ 'id': 'e7-2b', 'ref': 'Acts 19–20; 1 Corinthians; 2 Corinthians; Romans', 'scope': ['Acts 19-20', '1 Corinthians 1-16', '2 Corinthians 1-13', 'Romans 1-16'], 'levels': {
  'observe': {
    'items': [
      ('says', 'In Ephesus Paul finds disciples who have not even heard that there is a Holy Spirit; when he lays his hands on them, the Holy Spirit comes on them.', ['Acts 19:1-6'], {}),
      ('says', 'Many who had practiced magic arts bring their books and burn them; their value comes to fifty thousand drachmas (WEB “pieces of silver”).', ['Acts 19:19'], {'v': ('PARTIAL', 'BSB “drachmas,” WEB “pieces of silver.”')}),
      ('says', 'Enraged men shout, “Great is Artemis of the Ephesians!” and the whole city is thrown into disarray.', ['Acts 19:28-29'], {'v': ('PARTIAL', '“Riot” and the city’s name are not in the cited verses; matched to BSB.')}),
      ('says', 'Paul tells the elders of the church from Ephesus to remember the words of the Lord Jesus: “It is more blessed to give than to receive.”', ["Acts 20:17", "Acts 20:35"], {'v': ('PARTIAL', 'The Ephesian elders are named in 20:17 (added).')}),
      ('says', 'Paul is informed there are quarrels among his readers: individuals are saying “I follow Paul,” “I follow Apollos,” “I follow Cephas,” or “I follow Christ.”', ['1 Corinthians 1:11-12'], {'v': ('PARTIAL', 'Corinth is not named in the cited verses; wording matched to BSB.')}),
      ('says', 'Paul hands on what he received from the Lord: on the night He was betrayed, the Lord Jesus took bread and said, “This is My body,” and after supper took the cup and said, “This cup is the new covenant in My blood.”', ['1 Corinthians 11:23-25'], {}),
      ('says', 'Paul passes on that Christ died for our sins according to the Scriptures, was buried, was raised on the third day, and appeared to Cephas and then to the Twelve.', ['1 Corinthians 15:3-5'], {}),
      ('says', 'Paul writes that he is not ashamed of the gospel, because it is the power of God for salvation to everyone who believes, first to the Jew, then to the Greek.', ['Romans 1:16'], {'v': ('PARTIAL', 'Rome is not named in the cited verse; removed.')}),
    ],
    'deeper': [
      { 'label': 'Patterns to notice', 'items': [
        ('says', 'Paul says the body is a unit, though it is composed of many parts; so it is with Christ.', ['1 Corinthians 12:12'], {'v': ('PARTIAL', 'Matched to BSB wording.')}),
        ('says', 'Paul says he was given a thorn in the flesh, and the Lord told him, “My grace is sufficient for you, for My power is perfected in weakness.”', ['2 Corinthians 12:7-9'], {}),
        ('says', 'Paul says five times he received from the Jews the forty lashes minus one.', ['2 Corinthians 11:24'], {}),
      ]},
    ]},
  'understand': {
    'items': [
      ('says', 'Paul writes that all have sinned and fall short of the glory of God, and are justified freely by His grace through the redemption that is in Christ Jesus.', ['Romans 3:23-24'], {}),
      ('says', 'Paul writes that sin entered the world through one man, and death through sin, and so death passed to all men, because all sinned.', ['Romans 5:12'], {'v': ('PARTIAL', 'BSB “was passed on,” WEB “passed”; “spread” replaced.')}),
      ('says', 'Paul writes that there is now no condemnation for those who are in Christ Jesus, and that nothing in all creation can separate us from the love of God in Christ Jesus.', ['Romans 8:1', 'Romans 8:38-39'], {}),
      ('says', 'Paul writes that Christ has been raised from the dead, the firstfruits of those who have fallen asleep.', ['1 Corinthians 15:20'], {}),
      ('says', 'Paul writes that if anyone is in Christ, he is a new creation.', ['2 Corinthians 5:17'], {}),
    ],
    'deeper': [
      { 'label': 'Translation notes: NLT compared with literal versions', 'items': [
        ('tn', 'In Romans 3:25 KJV and ASV say God set Christ forth as “a propitiation,” YLT “a mercy seat,” BSB “an atoning sacrifice,” and the NLT “the sacrifice for sin.” Strong’s defines the Greek hilasterion as “an expiatory (place or thing), i.e. (concretely) an atoning victim, or (specially) the lid of the Ark (in the Temple).” The same word is used for the mercy seat in Hebrews 9:5.', ['Romans 3:25', 'Hebrews 9:5'], tn('Romans 3:25', 'Strong’s G2435 (hilasterion): “an expiatory (place or thing), i.e. (concretely) an atoning victim, or (specially) the lid of the Ark (in the Temple)”', r'propitiation|mercy seat|atoning', kind='range', witnesses=['KJV', 'ASV', 'YLT', 'BSB'])),
        ('tn', 'In Romans 12:1 KJV calls offering one’s body a living sacrifice “your reasonable service,” YLT “your intelligent service,” ASV and BSB “spiritual service,” and the NLT “truly the way to worship him.” Strong’s defines the Greek logikos as “rational (“logical”).”', ['Romans 12:1'], tn('Romans 12:1', 'Strong’s G3050 (logikos): “rational ("logical")”', r'reasonable|intelligent', witnesses=['KJV', 'YLT'])),
        ('tn', 'Archaic-word note: in 1 Corinthians 13 the KJV reads “charity,” which in older English meant love; ASV, YLT, BSB, and the NLT read “love.” Strong’s defines the Greek agape as “love, i.e. affection or benevolence.”', ['1 Corinthians 13:4', '1 Corinthians 13:13'], tn('1 Corinthians 13:4', 'Strong’s G26 (agape): “love, i.e. affection or benevolence”', r'\blove\b', kind='archaic', witnesses=['ASV', 'YLT', 'BSB'])),
      ]},
      { 'label': 'Where the text is silent or needs care', 'items': [
        ('says', 'Paul distinguishes the Lord’s command from his own word: “To the married I give this command (not I, but the Lord)” … “To the rest I say (I, not the Lord).”', ['1 Corinthians 7:10', '1 Corinthians 7:12'], {}),
        ('says', 'Paul mentions an earlier letter to the Corinthians: “I wrote you in my letter not to associate with sexually immoral people.”', ['1 Corinthians 5:9'], {}),
        ('says', 'Near the end of Romans the scribe greets the readers himself: “I, Tertius, who wrote down this letter, greet you in the Lord.”', ['Romans 16:22'], {}),
      ]},
    ]},
  'interpret': {
    'items': [
      ('trad', 'The Catechism cites Romans 5:12 in teaching that “All men are implicated in Adam’s sin.”', ['Romans 5:12'], trad('Catholic', 'Catechism of the Catholic Church §402', CCC('1C'), "All men are implicated in Adam's sin, as St. Paul affirms")),
      ('trad', 'The Catechism notes that “the three synoptic Gospels and St. Paul have handed on to us the account of the institution of the Eucharist.”', ['1 Corinthians 11:23-25'], trad('Catholic', 'Catechism of the Catholic Church §1338', CCC('3Z'), 'The three synoptic Gospels and St. Paul have handed on to us the account of the institution of the Eucharist')),
      ('trad', 'The Catechism teaches that “belief in the resurrection of the dead has been an essential element of the Christian faith from its beginnings.”', ['1 Corinthians 15:12-14'], trad('Catholic', 'Catechism of the Catholic Church §991', CCC('2G'), 'Belief in the resurrection of the dead has been an essential element of the Christian faith from its beginnings')),
      ('trad', 'The Orthodox Church in America’s catechetical text says Paul “urges respect and discernment for the holy eucharist as the central realization of the unity of the Church,” and that Romans upholds “the validity and holiness of the Mosaic law while passionately defending the doctrine that salvation comes only in Christ, by faith and by grace.”', ['1 Corinthians 11:27-29', 'Romans 3:31'], trad('Eastern Orthodox', 'OCA, The Orthodox Faith, Vol. I: “Letters of Saint Paul”', OCA_PAUL, 'The apostle upholds the validity and holiness of the Mosaic law while passionately defending the doctrine that salvation comes only in Christ, by faith and by grace … In his letter Saint Paul urges respect and discernment for the holy eucharist as the central realization of the unity of the Church')),
      ('trad', 'The Westminster Confession (Reformed) teaches that the Lord’s Supper was instituted “for the perpetual remembrance of the sacrifice of himself in his death,” and as “a bond and pledge of their communion with him, and with each other, as members of his mystical body.”', ['1 Corinthians 11:24-26', '1 Corinthians 10:16-17'], trad('Reformed', 'Westminster Confession of Faith 29.1', WCF, 'for the perpetual remembrance of the sacrifice of himself in his death … and, to be a bond and pledge of their communion with him, and with each other, as members of his mystical body')),
      ('trad', 'The United Methodist Articles of Religion teach that the Lord’s Supper “is not only a sign of the love that Christians ought to have among themselves one to another, but rather is a sacrament of our redemption by Christ’s death.”', ['1 Corinthians 11:23-26'], trad('Methodist', 'United Methodist Articles of Religion, Article XVIII', UMC, "The Supper of the Lord is not only a sign of the love that Christians ought to have among themselves one to another, but rather is a sacrament of our redemption by Christ's death", **UMC_NOTE)),
      ('trad', 'The Mishnah sets the number of lashes for a court flogging at “forty lashes less one.”', ['2 Corinthians 11:24', 'Deuteronomy 25:3'], trad('Jewish', 'Mishnah Makkot 3:10', SEF('Mishnah_Makkot.3.10'), 'One flogs him with forty lashes less one')),
    ],
    'deeper': []},
  'connect': {
    'threads': ['covenants', 'sacred-space'],
    'items': [
      ('says', 'Jeremiah promised a new covenant; Paul passes on Jesus’ words, “This cup is the new covenant in My blood.”', ['Jeremiah 31:31', '1 Corinthians 11:25'], {}),
      ('says', 'Paul writes that the first man Adam became a living being; the last Adam a life-giving spirit.', ['1 Corinthians 15:45', 'Genesis 2:7'], {}),
      ('says', 'Paul asks the Corinthians, “Do you not know that you yourselves are God’s temple, and that God’s Spirit dwells in you?”', ['1 Corinthians 3:16'], {}),
    ],
    'deeper': []},
  'reflect': {
    'items': [
      ('q', 'Paul hears “My grace is sufficient for you” in answer to a prayer that was not granted (2 Corinthians 12:7-9). How have you experienced strength in weakness?', ['2 Corinthians 12:7-9'], {}),
      ('q', 'For a group: The Corinthians divided over leaders (1 Corinthians 1:11-13). What divides groups like yours, and what does Paul’s picture of one body (1 Corinthians 12:12-26) suggest?', ['1 Corinthians 1:11-13', '1 Corinthians 12:12-26'], {}),
    ],
    'deeper': []},
}},
# ---------------------------------------------------------------- e7-3
{ 'id': 'e7-3', 'ref': 'Acts 21–28; Ephesians; Philippians; Colossians; Philemon', 'scope': ['Acts 21-28', 'Ephesians 1-6', 'Philippians 1-4', 'Colossians 1-4', 'Philemon 1'], 'levels': {
  'observe': {
    'items': [
      ('says', 'The prophet Agabus ties his own hands and feet with Paul’s belt and says the Jews in Jerusalem will bind its owner and hand him over to the Gentiles.', ['Acts 21:10-11'], {}),
      ('says', 'In Jerusalem a crowd seizes Paul and drags him out of the temple, and the Roman commander arrests him.', ['Acts 21:30-33'], {}),
      ('says', 'When the commander says he paid a high price for his citizenship, Paul answers, “But I was born a citizen.”', ['Acts 22:28'], {'v': ('PARTIAL', 'Matched to BSB wording.')}),
      ('says', 'In the Sanhedrin Paul calls out that he is a Pharisee, on trial because of his hope in the resurrection of the dead.', ['Acts 23:6'], {'v': ('PARTIAL', 'BSB “Sanhedrin,” “my hope in the resurrection.”')}),
      ('says', 'Paul says, “I appeal to Caesar!”', ['Acts 25:11'], {'v': ('PARTIAL', 'Festus is not named in the cited verse; removed.')}),
      ('says', 'The ship runs aground and the stern is broken up by the waves, yet everyone is brought safely to land.', ['Acts 27:41-44'], {'v': ('PARTIAL', 'Matched to BSB (“the stern was being broken up”).')}),
      ('says', 'Acts closes with Paul in Rome, staying two full years in his own rented house and boldly and freely proclaiming the kingdom of God.', ["Acts 28:16", "Acts 28:30-31"], {'v': ('PARTIAL', 'Rome is named in 28:16 (added); BSB “boldly and freely.”')}),
    ],
    'deeper': [
      { 'label': 'Patterns to notice', 'items': [
        ('says', 'King Agrippa says to Paul, “Can you persuade me in such a short time to become a Christian?”', ['Acts 26:28'], {}),
        ('says', 'Paul writes that the whole palace guard and everyone else know he is in chains for Christ.', ['Philippians 1:13'], {}),
        ('says', 'Paul asks Philemon to have Onesimus back no longer as a slave, but better than a slave, as a beloved brother.', ["Philemon 1:10", "Philemon 1:15-16"], {'v': ('PARTIAL', 'Onesimus is named in 1:10 (added).')}),
      ]},
    ]},
  'understand': {
    'items': [
      ('says', 'Paul writes that it is by grace you have been saved through faith, and this not from yourselves; it is the gift of God, not by works, so that no one can boast; and that we are created in Christ Jesus to do good works.', ['Ephesians 2:8-10'], {}),
      ('says', 'Paul writes that Christ Jesus, existing in the form of God, did not consider equality with God something to be grasped, but emptied Himself, taking the form of a servant, and humbled Himself and became obedient to death, even death on a cross.', ["Philippians 2:5-8"], {'v': ('PARTIAL', '“Christ Jesus” is in 2:5 (added); matched to BSB 2:8.')}),
      ('says', 'Paul writes that in Him all things were created, things in heaven and on earth, visible and invisible, and in Him all things hold together.', ['Colossians 1:16-17'], {'v': ('PARTIAL', '“The Son” is in 1:13, not cited; matched to “in Him.”')}),
      ('says', 'Paul writes that our struggle is not against flesh and blood, but against the rulers, the authorities, the powers of this world’s darkness, and the spiritual forces of evil in the heavenly realms.', ['Ephesians 6:12'], {}),
    ],
    'deeper': [
      { 'label': 'Translation notes: NLT compared with literal versions', 'items': [
        ('tn', 'In Philippians 2:7 ASV, YLT, and BSB say Christ “emptied himself,” KJV “made himself of no reputation,” and the NLT “gave up his divine privileges.” Strong’s defines the Greek kenoo as “to make empty, i.e. (figuratively) to abase, neutralize, falsify.”', ['Philippians 2:7'], tn('Philippians 2:7', 'Strong’s G2758 (kenoo): “to make empty, i.e. (figuratively) to abase, neutralize, falsify”', r'empt', witnesses=['ASV', 'YLT', 'BSB'])),
        ('tn', 'In Colossians 1:15 KJV, ASV, YLT, and BSB call the Son “the firstborn” of (or over) all creation; the NLT reads “supreme over all creation.” Strong’s defines the Greek prototokos as “first-born (usually as noun, literally or figuratively).” The same word appears in 1:18, “the firstborn from among the dead.”', ['Colossians 1:15', 'Colossians 1:18'], tn('Colossians 1:15', 'Strong’s G4416 (prototokos): “first-born (usually as noun, literally or figuratively)”', r'first-?born', witnesses=['KJV', 'ASV', 'YLT', 'BSB'])),
      ]},
      { 'label': 'Where the text is silent or needs care', 'items': [
        ('silent', 'Acts ends with Paul in Rome under guard; it does not tell of a verdict at his trial or of his death.', ['Acts 28:16-31'], {'v': ('PARTIAL', '“Awaiting the outcome” went beyond the text; narrowed.')}),
        ('silent', 'Ephesians, Philippians, Colossians, and Philemon speak of Paul as a prisoner or in chains but never name the city where he is held; Philippians sends greetings from “those from the household of Caesar.”', ['Ephesians 3:1', 'Philippians 1:13', 'Philippians 4:22', 'Colossians 4:18', 'Philemon 1:1'], {'v': ('PARTIAL', 'Quote matched to BSB; Colossians 4:18 says “my chains.”')}),
      ]},
    ]},
  'interpret': {
    'items': [
      ('trad', 'The Orthodox Church in America’s catechetical text says Ephesians, Philippians, and Colossians “are called the captivity epistles since they are held to have been written by the apostle from his house arrest in Rome around 60 A.D.”', ['Ephesians 3:1', 'Acts 28:30'], trad('Eastern Orthodox', 'OCA, The Orthodox Faith, Vol. I: “Letters of Saint Paul”', OCA_PAUL, 'The letters of Saint Paul to the Ephesians, Philippians and Colossians are called the captivity epistles since they are held to have been written by the apostle from his house arrest in Rome around 60 A.D.')),
      ('trad', 'The same text points to Paul’s “famous passage about the self-emptying (kenosis) of Christ,” and notes that Ephesians 5:21-33 is the epistle reading at the Orthodox celebration of marriage.', ['Philippians 2:5-11', 'Ephesians 5:21-33'], trad('Eastern Orthodox', 'OCA, The Orthodox Faith, Vol. I: “Letters of Saint Paul”', OCA_PAUL, 'The letter to the Ephesians finds its place in the liturgical lectionary of the Church, with the well-known lines from the sixth chapter being the epistle reading at the sacramental celebration of marriage … Saint Paul’s famous passage about the self-emptying (kenosis) of Christ')),
      ('trad', 'The Catechism quotes the hymn of Philippians 2 as the way “the Church sings the mystery of the Incarnation.”', ['Philippians 2:5-8'], trad('Catholic', 'Catechism of the Catholic Church §461', CCC('1J'), 'In a hymn cited by St. Paul, the Church sings the mystery of the Incarnation')),
      ('trad', 'The Catechism teaches that Christian marriage “becomes an efficacious sign, the sacrament of the covenant of Christ and the Church.”', ['Ephesians 5:25', 'Ephesians 5:32'], trad('Catholic', 'Catechism of the Catholic Church §1617', CCC('51'), 'Christian marriage in its turn becomes an efficacious sign, the sacrament of the covenant of Christ and the Church')),
      ('trad', 'The Thirty-Nine Articles (Anglican) teach: “We are accounted righteous before God, only for the merit of our Lord and Saviour Jesus Christ by Faith, and not for our own works or deservings.”', ['Ephesians 2:8-9'], trad('Anglican', 'Thirty-Nine Articles, Article XI', ART39, "We are accounted righteous before God, only for the merit of our Lord and Saviour Jesus Christ by Faith, and not for our own works or deservings")),
      ('trad', 'The Westminster Confession (Reformed) teaches that good works “are the fruits and evidences of a true and lively faith,” done by believers who are God’s workmanship, “created in Christ Jesus thereunto.”', ['Ephesians 2:10'], trad('Reformed', 'Westminster Confession of Faith 16.2', WCF, 'These good works, done in obedience to God’s commandments, are the fruits and evidences of a true and lively faith … whose workmanship they are, created in Christ Jesus thereunto')),
      ('trad', 'The Mishnah lists among those who have no share in the World-to-Come “one who says: There is no resurrection of the dead derived from the Torah.”', ['Acts 23:6-8'], trad('Jewish', 'Mishnah Sanhedrin 10:1', SEF('Mishnah_Sanhedrin.10.1'), 'One who says: There is no resurrection of the dead derived from the Torah')),
      ('trad', 'The Mishnah describes the end of a nazirite vow, when the nazirite brings his offerings and shaves off “the hair of his consecrated head.”', ['Acts 21:23-24'], trad('Jewish', 'Mishnah Nazir 6:8', SEF('Mishnah_Nazir.6.8'), 'After the nazirite shaved off his hair, he would take the hair of his consecrated head')),
    ],
    'deeper': []},
  'connect': {
    'threads': ['sacred-space', 'kingdom'],
    'items': [
      ('says', 'Paul writes that believers are built on the foundation of the apostles and prophets, with Christ Jesus as the cornerstone, and the whole building rises into a holy temple in the Lord.', ['Ephesians 2:19-21'], {}),
      ('says', 'Paul writes that at the name of Jesus every knee should bow and every tongue confess that Jesus Christ is Lord, echoing Isaiah’s “Every knee will bow before Me.”', ['Philippians 2:10-11', 'Isaiah 45:23'], {'v': ('PARTIAL', 'Isaiah quote matched to BSB.')}),
      ('says', 'Paul quotes Isaiah: “You will be ever hearing but never understanding.”', ['Acts 28:25-26', 'Isaiah 6:9'], {'v': ('PARTIAL', 'Rome is not named in the cited verses; removed.')}),
    ],
    'deeper': []},
  'reflect': {
    'items': [
      ('q', 'Paul writes about joy and contentment while in chains (Philippians 1:12-14; 4:11-13). What shapes your contentment more: circumstances or something else?', ['Philippians 1:12-14', 'Philippians 4:11-13'], {}),
      ('q', 'For a group: Paul asks Philemon to receive Onesimus as a beloved brother (Philemon 1:15-17). What would it look like for your community to receive someone that way?', ['Philemon 1:15-17'], {}),
    ],
    'deeper': []},
}},
# ---------------------------------------------------------------- e7-4
{ 'id': 'e7-4', 'ref': '1 Timothy; Titus; 1 Peter; 2 Timothy; 2 Peter', 'scope': ['1 Timothy 1-6', 'Titus 1-3', '1 Peter 1-5', '2 Timothy 1-4', '2 Peter 1-3'], 'levels': {
  'observe': {
    'items': [
      ('says', 'Paul writes that Christ Jesus came into the world to save sinners, of whom he is the worst.', ['1 Timothy 1:15'], {}),
      ('says', 'Paul writes that there is one God and one mediator between God and men, the man Christ Jesus.', ['1 Timothy 2:5'], {}),
      ('says', 'Paul lists qualifications for an overseer: above reproach, the husband of one wife, temperate, hospitable, able to teach.', ['1 Timothy 3:2'], {}),
      ('says', 'Paul left Titus in Crete to appoint elders in every town.', ['Titus 1:5'], {}),
      ('says', 'Peter writes to the elect exiles of the dispersion in Pontus, Galatia, Cappadocia, Asia, and Bithynia.', ['1 Peter 1:1'], {}),
      ('says', 'Peter calls his readers a chosen people, a royal priesthood, a holy nation.', ['1 Peter 2:9'], {}),
      ('says', 'Paul writes that he is already being poured out like a drink offering: he has fought the good fight, finished the race, and kept the faith.', ['2 Timothy 4:6-7'], {}),
      ('says', 'Second Peter says “we were eyewitnesses of His majesty” and heard the voice, “This is My beloved Son,” on the holy mountain.', ['2 Peter 1:16-18'], {}),
    ],
    'deeper': [
      { 'label': 'Patterns to notice', 'items': [
        ('says', 'Paul writes that the love of money is the root (WEB “a root”) of all kinds of evil.', ['1 Timothy 6:10'], {'v': ('PARTIAL', 'BSB “the root,” WEB “a root.”')}),
        ('says', 'Paul recalls Timothy’s sincere faith, which first lived in his grandmother Lois and his mother Eunice.', ['2 Timothy 1:5'], {}),
        ('says', 'Second Peter says Paul’s letters contain some things hard to understand, which the ignorant and unstable distort, as they do the rest of the Scriptures.', ['2 Peter 3:15-16'], {}),
      ]},
    ]},
  'understand': {
    'items': [
      ('says', 'Paul writes that all Scripture is God-breathed and is useful for instruction, for conviction, for correction, and for training in righteousness.', ['2 Timothy 3:16'], {'v': ('PARTIAL', 'Matched to BSB wording.')}),
      ('says', 'Paul writes that God saved us, not by the righteous deeds we had done, but according to His mercy, through the washing of new birth and renewal by the Holy Spirit.', ['Titus 3:5'], {'v': ('PARTIAL', 'Matched to BSB wording.')}),
      ('says', 'Peter writes that Christ suffered for sins once for all, the righteous for the unrighteous, was made alive in the spirit, and went and preached to the spirits in prison who disobeyed in the days of Noah.', ['1 Peter 3:18-20'], {}),
      ('says', 'Second Peter says no prophecy of Scripture comes from one’s own interpretation, but men spoke from God as they were carried along by the Holy Spirit.', ['2 Peter 1:20-21'], {'v': ('PARTIAL', 'BSB “one’s own interpretation.”')}),
      ('says', 'Second Peter says that with the Lord a day is like a thousand years, and that He is patient, not wanting anyone to perish but everyone to come to repentance.', ['2 Peter 3:8-9'], {}),
    ],
    'deeper': [
      { 'label': 'Translation notes: NLT compared with literal versions', 'items': [
        ('tn', 'In 2 Timothy 3:16 YLT and BSB say all Scripture is “God-breathed,” KJV “given by inspiration of God,” ASV “inspired of God,” and the NLT “inspired by God.” Strong’s defines the Greek theopneustos as “divinely breathed in.”', ['2 Timothy 3:16'], tn('2 Timothy 3:16', 'Strong’s G2315 (theopneustos): “divinely breathed in”', r'breathed', witnesses=['YLT', 'BSB'])),
        ('tn', 'In 1 Timothy 3:2 KJV and ASV read “bishop,” YLT and BSB “overseer,” and the NLT “church leader.” Strong’s defines the Greek episkopos as “a superintendent, i.e. Christian officer.” Titus 1:5-7 speaks of appointing “elders” and then of the qualifications of an “overseer.”', ['1 Timothy 3:2', 'Titus 1:5-7'], tn('1 Timothy 3:2', 'Strong’s G1985 (episkopos): “a superintendent, i.e. Christian officer”', r'bishop|overseer', witnesses=['KJV', 'ASV', 'YLT', 'BSB'])),
      ]},
      { 'label': 'Where the text is silent or needs care', 'items': [
        ('says', 'First Peter closes with greetings from Babylon: BSB “The church in Babylon, chosen together with you, sends you greetings,” WEB “She who is in Babylon,” along with “my son Mark.”', ['1 Peter 5:13'], {'v': ('PARTIAL', 'Quote matched to BSB with the WEB wording; the unscriptable sentence about which city was cut (see the Orthodox statement below for one tradition’s reading).')}),
        ('says', 'In 2 Peter 3:10 the open witnesses differ on the fate of the earth and its works: BSB “will be laid bare,” WEB “will be burned up.”', ['2 Peter 3:10'], {}),
      ]},
    ]},
  'interpret': {
    'items': [
      ('trad', 'The Orthodox Church in America’s catechetical text notes that “most modern scholars do not think that Saint Peter actually wrote the two letters called by his name,” while “the Tradition of the Church, however, maintains the testimony of the letters themselves,” ascribing them to Peter writing from “Babylon,” “the early Church’s name for Rome.”', ['1 Peter 1:1', '1 Peter 5:13', '2 Peter 1:14'], trad('Eastern Orthodox', 'OCA, The Orthodox Faith, Vol. I: “Letters of Saint Peter”', OCA_PET, 'Most modern scholars do not think that Saint Peter actually wrote the two letters called by his name … The Tradition of the Church, however, maintains the testimony of the letters themselves, ascribing them to the foremost leader of Christ’s apostles writing from “Babylon,” which was the early Church’s name for Rome')),
      ('trad', 'The same text reads 2 Peter 3 as teaching that it is “only sin and evil that will be ‘dissolved with fire’ on the ‘day of God,’” not the total destruction of creation.', ['2 Peter 3:10-13'], trad('Eastern Orthodox', 'OCA, The Orthodox Faith, Vol. I: “Letters of Saint Peter”', OCA_PET, 'The third chapter of the second letter of Saint Peter is sometimes wrongly interpreted as teaching the total destruction of creation by God at the end of the world. The Orthodox interpretation is that it is only sin and evil that will be “dissolved with fire” on the “day of God,”')),
      ('trad', 'The same text says the rules for pastoral ministries in 1 Timothy “have remained in the Orthodox Church, being formally incorporated into its canonical regulations.”', ['1 Timothy 3:1-13'], trad('Eastern Orthodox', 'OCA, The Orthodox Faith, Vol. I: “Letters of Saint Paul”', OCA_PAUL, 'The rules concerning the pastoral ministries have remained in the Orthodox Church, being formally incorporated into its canonical regulations')),
      ('trad', 'The Catechism teaches that “everything that the priesthood of the Old Covenant prefigured finds its fulfillment in Christ Jesus, the ‘one mediator between God and men.’”', ['1 Timothy 2:5'], trad('Catholic', 'Catechism of the Catholic Church §1544', CCC('4T'), 'Everything that the priesthood of the Old Covenant prefigured finds its fulfillment in Christ Jesus, the "one mediator between God and men."')),
      ('trad', 'The Catechism teaches that Christ descended to the realm of the dead “as Saviour, proclaiming the Good News to the spirits imprisoned there.”', ['1 Peter 3:18-19'], trad('Catholic', 'Catechism of the Catholic Church §632', CCC('1R'), 'But he descended there as Saviour, proclaiming the Good News to the spirits imprisoned there')),
      ('trad', 'The Catechism teaches that “God is the author of Sacred Scripture,” whose realities “have been written down under the inspiration of the Holy Spirit.”', ['2 Timothy 3:16', '2 Peter 1:20-21'], trad('Catholic', 'Catechism of the Catholic Church §105', CCC('P'), 'God is the author of Sacred Scripture. "The divinely revealed realities, which are contained and presented in the text of Sacred Scripture, have been written down under the inspiration of the Holy Spirit."')),
      ('trad', 'The Westminster Confession (Reformed) teaches that the authority of Scripture “dependeth not upon the testimony of any man, or church; but wholly upon God (who is truth itself) the author thereof.”', ['2 Timothy 3:16', '2 Peter 1:20-21'], trad('Reformed', 'Westminster Confession of Faith 1.4', WCF, 'dependeth not upon the testimony of any man, or church; but wholly upon God (who is truth itself) the author thereof')),
      ('trad', 'The Thirty-Nine Articles (Anglican) teach that “Holy Scripture containeth all things necessary to salvation.”', ['2 Timothy 3:15-16'], trad('Anglican', 'Thirty-Nine Articles, Article VI', ART39, 'Holy Scripture containeth all things necessary to salvation')),
    ],
    'deeper': []},
  'connect': {
    'threads': ['covenants', 'sacred-space'],
    'items': [
      ('says', 'Peter calls believers “a royal priesthood, a holy nation,” words that echo God’s promise at Sinai: “unto Me you shall be a kingdom of priests and a holy nation.”', ['1 Peter 2:9', 'Exodus 19:6'], {'v': ('PARTIAL', 'Exodus quote matched to BSB.')}),
      ('says', 'Peter writes, “By His stripes you are healed,” and that his readers were like sheep going astray, echoing Isaiah 53.', ['1 Peter 2:24-25', 'Isaiah 53:5-6'], {}),
      ('says', 'Second Peter looks forward to a new heaven and a new earth, where righteousness dwells, in keeping with God’s promise; Isaiah announces new heavens and a new earth.', ['2 Peter 3:13', 'Isaiah 65:17'], {'v': ('PARTIAL', 'BSB 2 Peter 3:13 “a new heaven”; wording matched.')}),
    ],
    'deeper': []},
  'reflect': {
    'items': [
      ('q', 'Timothy’s faith first lived in his grandmother and mother (2 Timothy 1:5). Who handed faith on to you, and to whom are you handing it on?', ['2 Timothy 1:5', '2 Timothy 2:2'], {}),
      ('q', 'For a group: Second Peter says the Lord is patient, not wanting anyone to perish (2 Peter 3:9). How does that change the way a group thinks about waiting?', ['2 Peter 3:8-9'], {}),
    ],
    'deeper': []},
}},
# ---------------------------------------------------------------- e7-4b
{ 'id': 'e7-4b', 'ref': 'Hebrews; Jude; 1 John; 2 John; 3 John', 'scope': ['Hebrews 1-13', 'Jude 1', '1 John 1-5', '2 John 1', '3 John 1'], 'levels': {
  'observe': {
    'items': [
      ('says', 'Hebrews opens: long ago God spoke to the fathers through the prophets, but in these last days He has spoken to us by His Son.', ['Hebrews 1:1-2'], {}),
      ('says', 'Hebrews says we have a high priest who can sympathize with our weaknesses, one who was tempted in every way as we are, yet was without sin.', ['Hebrews 4:15'], {}),
      ('says', 'Hebrews says Christ entered the Most Holy Place once for all by His own blood, thus securing eternal redemption.', ['Hebrews 9:11-12'], {'v': ('PARTIAL', 'Matched to BSB wording.')}),
      ('says', 'Hebrews 11 recalls what Abel, Enoch, Noah, and Abraham did “by faith.”', ['Hebrews 11:4-5', 'Hebrews 11:7-8'], {}),
      ('says', 'Surrounded by so great a cloud of witnesses, readers are to run with endurance, fixing their eyes on Jesus, the author and perfecter of faith.', ['Hebrews 12:1-2'], {}),
      ('says', 'Jude urges his readers to contend earnestly for the faith entrusted once for all to the saints.', ['Jude 1:3'], {'v': ('PARTIAL', 'Matched to BSB wording.')}),
      ('says', 'First John opens with what “we have heard,” “seen with our own eyes,” and “touched with our own hands”: the Word of life.', ['1 John 1:1'], {'v': ('PARTIAL', 'Quotes matched to BSB.')}),
      ('says', 'Third John warns about Diotrephes, who loves to be first.', ['3 John 1:9'], {}),
    ],
    'deeper': [
      { 'label': 'Patterns to notice', 'items': [
        ('says', 'Hebrews describes Melchizedek, king of Salem and priest of God Most High, as without father or mother or genealogy, like the Son of God.', ['Hebrews 7:1-3'], {'v': ('PARTIAL', 'Matched to BSB (“like the Son of God”).')}),
        ('says', 'Hebrews quotes Jeremiah’s promise of a new covenant with the house of Israel and the house of Judah.', ['Hebrews 8:8', 'Jeremiah 31:31'], {}),
        ('says', 'First John says whoever does not love does not know God, because God is love.', ['1 John 4:8'], {}),
      ]},
    ]},
  'understand': {
    'items': [
      ('says', 'Hebrews says it is impossible for the blood of bulls and goats to take away sins, and that we have been sanctified through the sacrifice of the body of Jesus Christ once for all.', ['Hebrews 10:4', 'Hebrews 10:10'], {'v': ('PARTIAL', 'BSB “sacrifice” (WEB “offering”).')}),
      ('says', 'Hebrews says it is impossible for those who have once been enlightened and then have fallen away to be restored to repentance.', ['Hebrews 6:4-6'], {}),
      ('says', 'First John says that if we confess our sins, He is faithful and just to forgive us our sins and cleanse us from all unrighteousness.', ['1 John 1:9'], {}),
      ('says', 'First John says every spirit that confesses that Jesus Christ has come in the flesh is from God.', ['1 John 4:2'], {}),
    ],
    'deeper': [
      { 'label': 'Translation notes: NLT compared with literal versions', 'items': [
        ('tn', 'In Hebrews 11:1 KJV calls faith “the substance” of things hoped for, ASV and BSB “assurance,” YLT “a confidence,” and the NLT says faith “shows the reality” of what we hope for. Strong’s defines the Greek hypostasis as “a setting under (support), i.e. (figuratively) concretely, essence, or abstractly, assurance (objectively or subjectively).”', ['Hebrews 11:1'], tn('Hebrews 11:1', 'Strong’s G5287 (hypostasis): “a setting under (support), i.e. (figuratively) concretely, essence, or abstractly, assurance (objectively or subjectively)”', r'substance|assurance|confidence', kind='range', witnesses=['KJV', 'ASV', 'YLT', 'BSB'])),
        ('tn', 'In 1 John 2:2 KJV, ASV, and YLT call Jesus “the propitiation for our sins,” BSB “the atoning sacrifice,” and the NLT “the sacrifice that atones for our sins.” Strong’s defines the Greek hilasmos as “atonement, i.e. (concretely) an expiator.”', ['1 John 2:2'], tn('1 John 2:2', 'Strong’s G2434 (hilasmos): “atonement, i.e. (concretely) an expiator”', r'propitiation', witnesses=['KJV', 'ASV', 'YLT'])),
      ]},
      { 'label': 'Where the text is silent or needs care', 'items': [
        ('silent', 'Hebrews never names its author; the only companion it names is “our brother Timothy.”', ['Hebrews 1-13', 'Hebrews 13:23'], {'v': ('PARTIAL', '“Co-worker” went beyond 13:23; narrowed.')}),
        ('silent', 'Jude tells of the archangel Michael disputing with the devil over the body of Moses; the account of Moses’ death and burial in Deuteronomy 34 mentions no such dispute and no Michael.', ['Jude 1:9', 'Deuteronomy 34:5-6'], {}),
        ('bg', 'Extra-canonical: Jude’s words from “Enoch, the seventh from Adam” (Jude 14-15) closely match 1 Enoch 1:9 in R. H. Charles’s translation: “And behold! He cometh with ten thousands of His holy ones To execute judgement upon all.” 1 Enoch is not in the NLT or in most church canons.', ['Jude 1:14-15'], bg('1 Enoch 1:9, trans. R. H. Charles (1917; public domain), sacred-texts.com', ENOCH1, 'And behold! He cometh with ten thousands of ⌈His⌉ holy ones To execute judgement upon all', tag='extra-canonical')),
      ]},
    ]},
  'interpret': {
    'items': [
      ('trad', 'The Orthodox Church in America’s catechetical text states that “virtually none of the modern scriptural scholars think that Saint Paul is the author of the letter to the Hebrews,” and that its main theme “is to compare the sacrifice of Christ to the sacrifices of the priests of the Old Testament.”', ['Hebrews 9:11-14'], trad('Eastern Orthodox', 'OCA, The Orthodox Faith, Vol. I: “Letters of Saint Paul”', OCA_PAUL, 'Virtually none of the modern scriptural scholars think that Saint Paul is the author of the letter to the Hebrews … The main theme of the letter to the Hebrews is to compare the sacrifice of Christ to the sacrifices of the priests of the Old Testament')),
      ('trad', 'The same text says that “in the Tradition of the Church,” Jude the author and the apostle “Judas, the brother of James” “have usually been identified as the same person.”', ['Jude 1:1', 'Luke 6:16'], trad('Eastern Orthodox', 'OCA, The Orthodox Faith, Vol. I: “Letter of Saint Jude”', OCA_JUDE, 'In the Tradition of the Church, the two have usually been identified as the same person')),
      ('trad', 'The Catechism teaches, citing 1 John, that “God’s very being is love.”', ['1 John 4:8', '1 John 4:16'], trad('Catholic', 'Catechism of the Catholic Church §221', CCC('16'), "But St. John goes even further when he affirms that \"God is love\": … God's very being is love")),
      ('trad', 'The Catechism teaches that the Eucharist “is thus a sacrifice because it re-presents (makes present) the sacrifice of the cross,” which Christ was “once and for all” to offer.', ['Hebrews 10:10', 'Hebrews 10:14'], trad('Catholic', 'Catechism of the Catholic Church §1366', CCC('41'), 'The Eucharist is thus a sacrifice because it re-presents (makes present) the sacrifice of the cross … was once and for all to offer himself to God the Father by his death on the altar of the cross')),
      ('trad', 'The Thirty-Nine Articles (Anglican) teach that “the Offering of Christ once made is that perfect redemption, propitiation, and satisfaction, for all the sins of the whole world.”', ['Hebrews 10:10-14'], trad('Anglican', 'Thirty-Nine Articles, Article XXXI', ART39, 'The Offering of Christ once made is that perfect redemption, propitiation, and satisfaction, for all the sins of the whole world')),
      ('trad', 'The United Methodist Articles of Religion teach the same: “The offering of Christ, once made, is that perfect redemption, propitiation, and satisfaction for all the sins of the whole world.”', ['Hebrews 10:10-14'], trad('Methodist', 'United Methodist Articles of Religion, Article XX', UMC, 'The offering of Christ, once made, is that perfect redemption, propitiation, and satisfaction for all the sins of the whole world', **UMC_NOTE)),
      ('trad', 'The Mishnah teaches that into the Holy of Holies “only the high priest, on Yom Kippur, at the time of the service, may enter.”', ['Hebrews 9:7'], trad('Jewish', 'Mishnah Kelim 1:9', SEF('Mishnah_Kelim.1.9'), 'The Holy of Holies is holier, for only the high priest, on Yom Kippur, at the time of the service, may enter it')),
      ('trad', 'The Talmud records a teaching that God “wanted the priesthood to emerge from Shem,” citing Melchizedek, priest of God Most High (Genesis 14:18).', ['Hebrews 7:1', 'Genesis 14:18'], trad('Jewish', 'Babylonian Talmud, Nedarim 32b', SEF('Nedarim.32b'), 'The Holy One, Blessed be He, wanted the priesthood to emerge from Shem, so that his children would be priests, as it is stated: “And Melchizedek king of Salem brought forth bread and wine; and he was priest of God the Most High” (Genesis 14:18)')),
    ],
    'deeper': []},
  'connect': {
    'threads': ['sacred-space', 'covenants'],
    'items': [
      ('says', 'Hebrews quotes God’s word to Moses to make everything according to the pattern shown him on the mountain.', ['Hebrews 8:5', 'Exodus 25:40'], {}),
      ('says', 'Hebrews says that when Abraham offered Isaac, he reasoned that God could raise the dead.', ['Hebrews 11:17-19', 'Genesis 22:1-2'], {}),
      ('says', 'First John says Cain belonged to the evil one and murdered his brother.', ['1 John 3:12', 'Genesis 4:8'], {}),
    ],
    'deeper': []},
  'reflect': {
    'items': [
      ('q', 'Hebrews pictures a “great cloud of witnesses” surrounding those still running the race (Hebrews 12:1-2). Whose faithfulness encourages you to keep going?', ['Hebrews 12:1-2'], {}),
      ('q', 'For a group: First John ties knowing God to loving one another (1 John 4:7-12). What would that test look like applied to your group?', ['1 John 4:7-12'], {}),
    ],
    'deeper': []},
}},
# ---------------------------------------------------------------- e7-5 (extra-canonical)
{ 'id': 'e7-5', 'ref': '3 Enoch', 'scope': ['Genesis 5:21-24'], 'levels': {
  'observe': {
    'items': [
      ('says', 'In Genesis, Enoch walked with God, and then he was no more, because God had taken him away.', ['Genesis 5:24'], {'v': ('PARTIAL', 'Matched to BSB; the evaluative opening was removed.')}),
      ('bg', 'Extra-canonical: 3 Enoch, also called the Hebrew Book of Enoch, is a Hebrew work presented as revelations given to Rabbi Ishmael by Metatron.', ['Genesis 5:24'], bg('H. Odeberg, 3 Enoch or the Hebrew Book of Enoch (1928), notes to chapters 1–2', ODEBERG, 'purporting to be revelations and communications given to R. Ishmael by Metatron-Enoch', tag='extra-canonical', **ODEBERG_NOTE)),
      ('bg', 'Extra-canonical: In chapter 4, asked why he is called “Youth” in the high heavens, Metatron answers that he is “Enoch, the son of Jared.”', ['Genesis 5:18', 'Genesis 5:24'], bg('H. Odeberg, 3 Enoch or the Hebrew Book of Enoch (1928), chapter 4 (translation)', ODEBERG, 'why do they call thee ‘Youth’ in the high heavens? … Enoch, the son of Jared', tag='extra-canonical', **ODEBERG_NOTE)),
    ],
    'deeper': []},
  'understand': {
    'items': [
      ('silent', 'Genesis 5 does not mention Metatron, angels, or a heavenly office for Enoch; it says he walked with God and then was no more, because God had taken him away.', ['Genesis 5:21-24'], {'v': ('PARTIAL', 'Matched to BSB wording; “only” removed.')}),
      ('says', 'Hebrews says that by faith Enoch was taken up so that he did not see death.', ['Hebrews 11:5'], {}),
      ('bg', 'Historical background (dates disputed): Odeberg, the work’s first editor, dated its main body to “the latter half of the third century”; Philip Alexander, in The Old Testament Pseudepigrapha, concluded that a final redaction “in the fifth or the sixth century A.D. cannot be far from the truth.”', ['Genesis 5:24'], bg('H. Odeberg (1928) introduction; P. Alexander, The Old Testament Pseudepigrapha vol. 1 (1983), pp. 228–229, as quoted at earlyjewishwritings.com', EJW, 'a date for its final redaction in the fifth or the sixth century A.D. cannot be far from the truth', tag='extra-canonical', snote='The Odeberg dating (“the latter half of the third century”) was matched separately in the Internet Archive OCR text of the 1928 edition (Introduction); the Alexander quotation is matched on earlyjewishwritings.com, which reproduces it with the page reference.')),
    ],
    'deeper': []},
  'interpret': {
    'items': [
      ('trad', 'The Aramaic Targum attributed to Jonathan renders Genesis 5:24 as saying Enoch “ascended to the firmament by the Word before the Lord, and his name was called Metatron the Great Saphra” (scribe).', ['Genesis 5:24'], trad('Jewish', 'Targum Jonathan on Genesis 5:24 (Sefaria)', SEF('Targum_Jonathan_on_Genesis.5.24'), 'he ascended to the firmament by the Word before the Lord, and his name was called Metatron the Great Saphra')),
      ('trad', 'The Talmud tells that Elisha ben Abuya (Aḥer) “saw the angel Mitatron, who was granted permission to sit and write the merits of Israel,” and that this led him to heresy; the angel was then struck with “sixty rods” of fire.', ['Genesis 5:24'], trad('Jewish', 'Babylonian Talmud, Chagigah 15a', SEF('Chagigah.15a'), 'He saw the angel Mitatron, who was granted permission to sit and write the merits of Israel … They removed Mitatron from his place in heaven and smote him with sixty rods')),
    ],
    'deeper': []},
  'connect': {
    'threads': ['apocalyptic'],
    'items': [
      ('says', 'Jude quotes a prophecy of “Enoch, the seventh from Adam” about the Lord coming with myriads of His holy ones.', ['Jude 1:14-15'], {}),
    ],
    'deeper': []},
  'reflect': {
    'items': [
      ('q', 'Genesis says very little about Enoch (Genesis 5:21-24), yet later writers said much more. How do you tell the difference between what Scripture says and what later tradition added?', ['Genesis 5:21-24'], {}),
    ],
    'deeper': []},
}},
]

# ---------------------------------------------------------------- verification records (log only; not shown on the page)
CUT = [
  ('e7-2', 'Galatians does not say whether this is the meeting described in Acts 15. [second sentence of a care item]', 'A silence about another book cannot be checked by script; sentence cut, rest of the item kept.'),
  ('e7-4', 'The letter itself does not say which city it means by Babylon. [second sentence of a care item]', 'Cut for the same reason; the Orthodox statement in the Interpret layer reports one tradition’s reading.'),
  ('e7-5', '3 Enoch “is not part of any Bible and is not on Bible Gateway.”', 'No official source found that states this directly; cut. The page’s extra-canonical badge and block note carry the status.'),
  ('e7-5', 'Further background on 3 Enoch (its content beyond chapters 1–4, its place in Hekhalot literature, its relation to 1 and 2 Enoch)', 'Not drafted: Britannica, Jewish Virtual Library and the Anchor Yale Bible Dictionary entry could not be fetched for verbatim matching, so only what the 1928 Odeberg edition shows and one quoted scholarly dating were kept.'),
]
ABSENCE = [
  ('e7-1.understand.d2.1', 'Acts 9:1-9, 22:6-11, 26:12-18 never mention a horse', ['Acts 9:1-9', 'Acts 22:6-11', 'Acts 26:12-18'], r'\bhorse', []),
  ('e7-1.understand.d2.3', 'James never calls its author an apostle or the brother of anyone', ['James 1-5'], r'\bapostle|brother of', []),
  ('e7-2.understand.d2.1', 'The council letter (Acts 15:23-29) mentions circumcision only in WEB 15:24 (the troublemakers’ words)', ['Acts 15:23-29'], r'circumcis', ['Acts 15:24']),
  ('e7-3.understand.d2.1', 'Acts 28:16-31 reports no verdict and no death of Paul', ['Acts 28:16-31'], r'verdict|condemn|executed|behead|\bdied\b|put to death', []),
  ('e7-3.understand.d2.2', 'Ephesians, Philippians, Colossians, Philemon never name Rome', ['Ephesians 1-6', 'Philippians 1-4', 'Colossians 1-4', 'Philemon 1'], r'\bRome\b|\bRoman', []),
  ('e7-4b.understand.d2.1', 'Hebrews never names its author (no Paul; Timothy named only in 13:23)', ['Hebrews 1-13'], r'\bPaul\b|Timothy', ['Hebrews 13:23']),
  ('e7-4b.understand.d2.2', 'Deuteronomy 34 mentions no Michael and no dispute', ['Deuteronomy 34'], r'Michael|dispute|devil', []),
  ('e7-5.understand.1', 'Genesis 5 never mentions Metatron or angels', ['Genesis 5'], r'Metatron|angel', []),
]
TN_REVIEW = [
  ('Acts 2:4', 'glossa — “tongues” / NLT “languages”', 'kept', 'KJV, ASV, YLT, BSB keep “tongues.”'),
  ('James 1:2', 'peirasmos — “temptations” / “trials” / NLT “troubles”', 'kept', 'Range note; KJV/ASV/YLT “temptations,” BSB “trials.”'),
  ('Galatians 5:16', 'sarx — “flesh” / NLT “sinful nature”', 'kept', 'All four literal witnesses keep “flesh.”'),
  ('1 Thessalonians 4:13', 'koimao — “asleep” / NLT “have died”', 'kept', 'KJV, ASV, YLT “asleep,” BSB “sleep in death.”'),
  ('Romans 3:25', 'hilasterion — “propitiation” / “mercy seat” / “atoning sacrifice”', 'kept', 'Range note; witnesses divide three ways.'),
  ('Romans 12:1', 'logikos — “reasonable” / “intelligent” / “spiritual”', 'kept', 'KJV “reasonable,” YLT “intelligent”; ASV/BSB “spiritual.”'),
  ('1 Corinthians 13:4', 'archaic KJV “charity” (agape)', 'kept', 'Archaic-word guard; ASV, YLT, BSB and NLT read “love.”'),
  ('Philippians 2:7', 'kenoo — “emptied himself” / NLT “gave up his divine privileges”', 'kept', 'ASV, YLT, BSB “emptied.”'),
  ('Colossians 1:15', 'prototokos — “firstborn” / NLT “supreme over”', 'kept', 'All four literal witnesses keep “firstborn.”'),
  ('2 Timothy 3:16', 'theopneustos — “God-breathed” / “inspired”', 'kept', 'YLT and BSB “God-breathed”; KJV/ASV/NLT “inspiration/inspired.”'),
  ('1 Timothy 3:2', 'episkopos — “bishop” / “overseer” / NLT “church leader”', 'kept', 'KJV/ASV “bishop,” YLT/BSB “overseer.”'),
  ('Hebrews 11:1', 'hypostasis — “substance” / “assurance” / “confidence”', 'kept', 'Range note.'),
  ('1 John 2:2', 'hilasmos — “propitiation” / “atoning sacrifice”', 'kept', 'KJV, ASV, YLT “propitiation.”'),
  ('Galatians 2:16', 'pistis Christou — KJV/YLT “faith of Jesus Christ” / “faith in”', 'dropped', 'The difference is grammatical (genitive), not lexical; Strong’s cannot document it, so criterion (a) is not met.'),
  ('Hebrews 1:3', 'charakter — “express image” / “exact representation”', 'dropped', 'Block e7-4b already has two notes on central verses; NLT paraphrase is close in sense.'),
  ('(all other flags)', 'spirit, flesh, world, church, faith, grace; archaic “Ghost,” “charity” elsewhere, “conversation”', 'dropped', 'Not reviewed verse by verse against the NLT: common words most translations share, or passages the Go Deeper text does not discuss.'),
]
COVERAGE_NOTE = ('Blocks e7-1 to e7-4b each have Catholic (CCC), Eastern Orthodox (OCA catechetical text) and Jewish (Mishnah/Talmud via Sefaria) statements, plus Protestant statements: '
  'Lutheran (Augsburg Confession IV, VI), Anglican (Articles VI, XI, XII, XXI, XXXI), Reformed (WCF 1.4, 11.1, 16.2, 29.1, 31.1–2) and Methodist (UMC Articles IX, XVIII, XX). '
  'Jewish statements describe Jewish practice and teaching (Gamaliel, lashes, nazirite vows, resurrection, the Holy of Holies, Melchizedek); they are not Jewish views of Jesus or the church. '
  'e7-5 (3 Enoch, extra-canonical) is kept minimal: two primary Jewish statements (Targum Jonathan, Talmud Chagigah 15a) and background drawn from Odeberg’s 1928 edition; no Christian tradition statement was found that addresses 3 Enoch, and none was paraphrased. '
  'umc.org returns HTTP 403 to curl, so UMC excerpts were matched against a WebFetch copy of the official page.')
