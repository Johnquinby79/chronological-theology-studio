# Era 8 (Revelation) Go Deeper content. Verification log: docs/verification/era-8-log.md
import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
ERA_ID = 'era-8'; ERA_TITLE = 'Era 8 (Revelation & the New Creation)'; WITNESS_NOTE = NT_WITNESSES
OCA_REV = OCA + 'new-testament/book-of-revelation'
AC17 = BOC + 'augsburg-confession/of-christs-return-to-judgment/'
UMC = 'https://www.umc.org/en/content/articles-of-religion'
UMC_NOTE = {'snote': 'Fetched with WebFetch on 2026-12-09; direct curl requests to umc.org return HTTP 403, so the excerpt was matched against that fetched copy.'}
BLOCKS = [
# ---------------------------------------------------------------- e8-1
{ 'id': 'e8-1', 'ref': 'Revelation 1–3', 'scope': ['Revelation 1-3'], 'levels': {
  'observe': {
    'items': [
      ('says', 'The book calls itself the revelation of Jesus Christ, which God gave Him to show His servants what must soon come to pass, made known through His angel to His servant John.', ['Revelation 1:1'], {}),
      ('says', 'A blessing is pronounced on the one who reads aloud the words of this prophecy and on those who hear and obey what is written in it.', ['Revelation 1:3'], {}),
      ('says', 'John is on the island of Patmos because of the word of God and his testimony about Jesus; on the Lord’s day he is in the Spirit and hears a loud voice like a trumpet.', ['Revelation 1:9-10'], {}),
      ('says', 'The voice tells him to write what he sees and send it to seven churches: Ephesus, Smyrna, Pergamum, Thyatira, Sardis, Philadelphia, and Laodicea.', ['Revelation 1:11'], {}),
      ('says', 'Among seven golden lampstands John sees One like the Son of Man, with eyes like blazing fire and a voice like the roar of many waters.', ['Revelation 1:12-15'], {}),
      ('says', 'John falls at His feet like a dead man, and He says, “Do not be afraid. I am the First and the Last.”', ['Revelation 1:17'], {}),
      ('says', 'To Ephesus He says, “You have abandoned your first love.”', ['Revelation 2:1', 'Revelation 2:4'], {}),
      ('says', 'To Laodicea He says, “Because you are lukewarm—neither hot nor cold—I am about to vomit you out of My mouth.”', ['Revelation 3:14', 'Revelation 3:16'], {}),
    ],
    'deeper': [
      { 'label': 'Patterns to notice', 'items': [
        ('says', 'Each of the seven messages includes the call, “He who has an ear, let him hear what the Spirit says to the churches.”', ['Revelation 2:7', 'Revelation 2:11', 'Revelation 2:17', 'Revelation 2:29', 'Revelation 3:6', 'Revelation 3:13', 'Revelation 3:22'], {}),
        ('says', 'The messages make promises “to the one who overcomes,” such as the right to eat from the tree of life in the Paradise of God, or to sit with Him on His throne.', ['Revelation 2:7', 'Revelation 3:21'], {'v': ('PARTIAL', 'Only two messages were cited, so “each” was narrowed.')}),
        ('says', 'To Smyrna He says, “Be faithful even unto death, and I will give you the crown of life.”', ['Revelation 2:8', 'Revelation 2:10'], {}),
      ]},
    ]},
  'understand': {
    'items': [
      ('says', 'The Lord God says, “I am the Alpha and the Omega,” the One who is and was and is to come, the Almighty.', ['Revelation 1:8'], {}),
      ('says', 'The seven stars are the angels of the seven churches, and the seven lampstands are the seven churches.', ['Revelation 1:20'], {}),
      ('says', 'The risen One says, “I was dead, and behold, now I am alive forever and ever! And I hold the keys of Death and of Hades.”', ['Revelation 1:18'], {}),
      ('says', 'To Laodicea He says, “Behold, I stand at the door and knock. If anyone hears My voice and opens the door, I will come in and dine with him, and he with Me.”', ["Revelation 3:14", "Revelation 3:20"], {'v': ('PARTIAL', 'Laodicea is named in 3:14 (added).')}),
    ],
    'deeper': [
      { 'label': 'Translation notes: NLT compared with literal versions', 'items': [
        ('tn', 'In Revelation 1:18 ASV, YLT, and BSB say He holds the keys of death and of “Hades,” KJV “hell,” and the NLT “the grave.” Strong’s defines the Greek hades as “properly, unseen, i.e. “Hades” or the place (state) of departed souls.”', ['Revelation 1:18'], tn('Revelation 1:18', 'Strong’s G86 (hades): “properly, unseen, i.e. "Hades" or the place (state) of departed souls”', r'\bhades\b', witnesses=['ASV', 'YLT', 'BSB'])),
        ('tn', 'In Revelation 3:14 KJV and ASV call Christ “the beginning of the creation of God,” YLT “the chief of the creation of God,” BSB “the Originator of God’s creation,” and the NLT “the beginning of God’s new creation.” Strong’s defines the Greek arche as “(properly abstract) a commencement, or (concretely) chief (in various applications of order, time, place, or rank).” The word “new” is not in the four literal witnesses.', ['Revelation 3:14'], tn('Revelation 3:14', 'Strong’s G746 (arche): “(properly abstract) a commencement, or (concretely) chief (in various applications of order, time, place, or rank)”', r'beginning|chief|Originator', kind='range', witnesses=['KJV', 'ASV', 'YLT', 'BSB'])),
      ]},
      { 'label': 'Where the text is silent or needs care', 'items': [
        ('silent', 'The author calls himself John, God’s servant, and the readers’ “brother and partner”; Revelation 1 and 22:8-9 do not call him an apostle.', ['Revelation 1:1', 'Revelation 1:9', 'Revelation 22:8-9'], {}),
        ('says', 'Pergamum is rebuked because some hold to “the teaching of Balaam,” who taught Balak to place a stumbling block before the Israelites.', ['Revelation 2:12', 'Revelation 2:14'], {}),
      ]},
    ]},
  'interpret': {
    'items': [
      ('trad', 'The Orthodox Church in America’s catechetical text says the book “is traditionally considered to be the work of the Lord’s apostle who later wrote the fourth gospel and the letters,” and that the seven letters “have both a historical and a universal meaning.”', ['Revelation 1:1', 'Revelation 1:11'], trad('Eastern Orthodox', 'OCA, The Orthodox Faith, Vol. I: “Book of Revelation”', OCA_REV, 'is traditionally considered to be the work of the Lord’s apostle who later wrote the fourth gospel and the letters … the letters to the seven churches have both a historical and a universal meaning')),
      ('trad', 'The same text notes “a certain hesitation on the part of the early Church to include the book of Revelation in the canonical scriptures,” and that it “is never read liturgically in the Orthodox Church.”', ['Revelation 1:3'], trad('Eastern Orthodox', 'OCA, The Orthodox Faith, Vol. I: “Book of Revelation”', OCA_REV, 'There was a certain hesitation on the part of the early Church to include the book of Revelation in the canonical scriptures of the New Testament … it is never read liturgically in the Orthodox Church')),
      ('trad', 'The Catechism teaches that the Church celebrates the Paschal mystery “every seventh day, which day is appropriately called the Lord’s Day or Sunday.”', ['Revelation 1:10'], trad('Catholic', 'Catechism of the Catholic Church §1166', CCC('39'), 'the Church celebrates the Paschal mystery every seventh day, which day is appropriately called the Lord\'s Day or Sunday')),
      ('trad', 'The Thirty-Nine Articles (Anglican) teach that the risen Christ “ascended into Heaven, and there sitteth, until he return to judge all Men at the last day.”', ['Revelation 1:7', 'Revelation 1:18'], trad('Anglican', 'Thirty-Nine Articles, Article IV', ART39, 'wherewith he ascended into Heaven, and there sitteth, until he return to judge all Men at the last day')),
      ('trad', 'Pirkei Avot contrasts the disciples of Abraham with “the disciples of Balaam, the wicked,” marked by “an evil eye, a haughty spirit and a limitless appetite.”', ['Revelation 2:14'], trad('Jewish', 'Mishnah, Pirkei Avot 5:19', SEF('Pirkei_Avot.5.19'), 'An evil eye, a haughty spirit and a limitless appetite he is of the disciples of Balaam, the wicked')),
    ],
    'deeper': []},
  'connect': {
    'threads': ['apocalyptic', 'sacred-space'],
    'items': [
      ('says', 'Daniel sees “One like the Son of Man” coming with the clouds of heaven; John sees “One like the Son of Man” among the lampstands.', ['Daniel 7:13', 'Revelation 1:13'], {'v': ('PARTIAL', 'Daniel quote matched to BSB.')}),
      ('says', 'In Eden the LORD God made the tree of life grow in the garden; in Revelation the overcomer is promised the right to eat from the tree of life in the Paradise of God.', ['Genesis 2:9', 'Revelation 2:7'], {}),
      ('says', 'Moses is told to make a lampstand of pure, hammered gold; John sees seven golden lampstands, which are the seven churches.', ['Exodus 25:31', 'Revelation 1:20'], {'v': ('PARTIAL', '“For the tabernacle” is not in the cited verse; removed.')}),
    ],
    'deeper': []},
  'reflect': {
    'items': [
      ('q', 'Ephesus is praised for its labor and perseverance yet told it has abandoned its first love (Revelation 2:2-4). Can faithfulness continue while love cools? What would “first love” look like for you?', ['Revelation 2:2-5'], {}),
      ('q', 'For a group: If one of the seven messages were written to your community (Revelation 2–3), which praise and which warning might it contain?', ['Revelation 2:1-7', 'Revelation 3:14-22'], {}),
    ],
    'deeper': []},
}},
# ---------------------------------------------------------------- e8-2
{ 'id': 'e8-2', 'ref': 'Revelation 4–16', 'scope': ['Revelation 4-16'], 'levels': {
  'observe': {
    'items': [
      ('says', 'John sees a throne standing in heaven; the four living creatures never stop saying, “Holy, Holy, Holy, is the Lord God Almighty, who was and is and is to come!”', ['Revelation 4:2', 'Revelation 4:8'], {'v': ('PARTIAL', '“Around it” is in 4:6, not cited; removed.')}),
      ('says', 'An elder tells John not to weep, for the Lion of the tribe of Judah has triumphed to open the scroll; then John sees a Lamb who appeared to have been slain.', ['Revelation 5:5-6'], {}),
      ('says', 'They sing a new song: by Your blood You purchased for God those from every tribe and tongue and people and nation.', ['Revelation 5:9'], {}),
      ('says', 'As the Lamb opens the seals, horses and riders appear; one rider’s name is Death, and Hades follows close behind.', ['Revelation 6:1-2', 'Revelation 6:8'], {'v': ('PARTIAL', '“Fourth” is in 6:7, not cited; narrowed.')}),
      ('says', 'John sees a multitude too large to count, from every nation and tribe and people and tongue, standing before the throne and before the Lamb in white robes.', ['Revelation 7:9'], {}),
      ('says', 'When the Lamb opens the seventh seal, there is silence in heaven for about half an hour.', ['Revelation 8:1'], {}),
      ('says', 'At the seventh trumpet loud voices in heaven say, “The kingdom of the world has become the kingdom of our Lord and of His Christ, and He will reign forever and ever.”', ['Revelation 11:15'], {}),
      ('says', 'Michael and his angels fight the dragon, and the great dragon, that ancient serpent called the devil and Satan, is hurled down to the earth.', ['Revelation 12:7-9'], {}),
      ('says', 'A beast with ten horns and seven heads rises out of the sea, and another beast rises out of the earth with two horns like a lamb but speaking like a dragon.', ['Revelation 13:1', 'Revelation 13:11'], {}),
    ],
    'deeper': [
      { 'label': 'Patterns to notice', 'items': [
        ('says', 'The visions come in sevens: a scroll sealed with seven seals, seven angels given seven trumpets, and seven bowls of God’s wrath.', ['Revelation 5:1', 'Revelation 8:2', 'Revelation 16:1'], {'v': ('PARTIAL', '“Judgments” was an interpretive label; matched to the text.')}),
        ('says', 'The Lamb stands on Mount Zion with 144,000 who have His name and His Father’s name written on their foreheads.', ['Revelation 14:1'], {}),
        ('says', 'The kings are assembled at the place called in Hebrew Armageddon.', ['Revelation 16:16'], {}),
      ]},
    ]},
  'understand': {
    'items': [
      ('says', 'The multitude in white robes are those who have come out of the great tribulation; they have washed their robes and made them white in the blood of the Lamb.', ['Revelation 7:14'], {}),
      ('says', 'The second beast requires all people to receive a mark on their right hand or forehead, so that no one can buy or sell without it.', ['Revelation 13:16-17'], {}),
      ('says', 'The text calls for wisdom to calculate the number of the beast, “for it is the number of a man, and that number is 666.”', ['Revelation 13:18'], {}),
      ('says', 'A voice from heaven says, “Blessed are the dead—those who die in the Lord from this moment on.”', ['Revelation 14:13'], {'v': ('PARTIAL', 'Quote matched to BSB.')}),
    ],
    'deeper': [
      { 'label': 'Translation notes: NLT compared with literal versions', 'items': [
        ('tn', 'Archaic-word note: in Revelation 4:6 the KJV calls the four beings around the throne “four beasts”; ASV, YLT, and BSB read “four living creatures,” and the NLT “four living beings.” Strong’s defines the Greek zoon as “a live thing, i.e. an animal.” The KJV also uses “beast” for a different word in 13:1, the beast rising out of the sea.', ['Revelation 4:6', 'Revelation 13:1'], tn('Revelation 4:6', 'Strong’s G2226 (zoon): “a live thing, i.e. an animal”', r'living creatures', kind='archaic', witnesses=['ASV', 'YLT', 'BSB'])),
      ]},
      { 'label': 'Where the text is silent or needs care', 'items': [
        ('silent', 'The word “antichrist” does not appear anywhere in Revelation; it is used in 1 and 2 John.', ['Revelation 1-22', '1 John 2:18', '2 John 1:7'], {'v': ('PARTIAL', '“Only in the letters of John” was not checked across the whole New Testament; narrowed to what was checked.')}),
        ('says', 'Revelation explains some of its own symbols: the Lamb’s seven eyes “represent the seven spirits of God.”', ['Revelation 5:6'], {'v': ('PARTIAL', 'Narrowed wording; the claim rests on the cited verse only.')}),
      ]},
    ]},
  'interpret': {
    'items': [
      ('trad', 'The Catechism teaches that the book of Revelation, “read in the Church’s liturgy, first reveals to us, ‘A throne stood in heaven, with one seated on the throne,’” and then shows the Lamb.', ['Revelation 4:2', 'Revelation 5:6'], trad('Catholic', 'Catechism of the Catholic Church §1137', CCC('37'), "The book of Revelation of St. John, read in the Church's liturgy, first reveals to us, \"A throne stood in heaven, with one seated on the throne\"")),
      ('trad', 'The Catechism reads the four living beings as “all creation” and the twenty-four elders as “the servants of the Old and New Covenants.”', ['Revelation 4:4', 'Revelation 4:6'], trad('Catholic', 'Catechism of the Catholic Church §1138', CCC('37'), 'all creation (the four living beings), the servants of the Old and New Covenants (the twenty-four elders)')),
      ('trad', 'The Orthodox Church in America’s catechetical text says “the wrong method of interpreting the book of Revelation” is to equate its visions with “specific, concrete historical events and persons.”', ['Revelation 13:18'], trad('Eastern Orthodox', 'OCA, The Orthodox Faith, Vol. I: “Book of Revelation”', OCA_REV, 'The wrong method of interpreting the book of Revelation is to give some sort of exclusive meaning to its many visions, equating them with specific, concrete historical events and persons')),
      ('trad', 'The same text reads 666 as “symbolizing total depravity, unlike 7 which is the symbol of fulness,” and 144,000 as “the full number of the saved.”', ['Revelation 13:18', 'Revelation 14:1'], trad('Eastern Orthodox', 'OCA, The Orthodox Faith, Vol. I: “Book of Revelation”', OCA_REV, 'with the number 666 (13.18), for example, symbolizing total depravity, unlike 7 which is the symbol of fulness; and the number 144,000 (14.3) being the symbol of total completion and the full number of the saved')),
      ('trad', 'The Westminster Confession (Reformed) teaches that Christ “will have that day unknown to men, that they may shake off all carnal security, and be always watchful.”', ['Revelation 16:15'], trad('Reformed', 'Westminster Confession of Faith 33.3', WCF, 'so will he have that day unknown to men, that they may shake off all carnal security, and be always watchful')),
      ('trad', 'The Talmud records that “three groups of ministering angels recite a song every day from the verse ‘Holy, holy, holy is the Lord.’”', ['Revelation 4:8', 'Isaiah 6:3'], trad('Jewish', 'Babylonian Talmud, Chullin 91b', SEF('Chullin.91b'), 'Three groups of ministering angels recite a song every day from the verse “Holy, holy, holy is the Lord”')),
    ],
    'deeper': []},
  'connect': {
    'threads': ['apocalyptic', 'kingdom'],
    'items': [
      ('says', 'Isaiah hears the seraphim call, “Holy, holy, holy is the LORD of Hosts”; the four living creatures say, “Holy, Holy, Holy, is the Lord God Almighty.”', ['Isaiah 6:2-3', 'Revelation 4:8'], {'v': ('PARTIAL', '“Around the throne” is not in the cited verse; removed.')}),
      ('says', 'Daniel sees four great beasts coming up out of the sea; John sees a beast rising out of the sea.', ['Daniel 7:3', 'Revelation 13:1'], {}),
      ('says', 'In Egypt the water of the Nile was turned to blood and darkness covered the land; in Revelation 16 one bowl turns the sea to blood and another plunges the beast’s kingdom into darkness.', ["Exodus 7:20", "Exodus 10:22", "Revelation 16:3", "Revelation 16:10"], {'v': ('PARTIAL', 'The darkness in Egypt is in Exodus 10:22 (added); “as in Egypt” framing replaced by side-by-side statements.')}),
    ],
    'deeper': []},
  'reflect': {
    'items': [
      ('q', 'Before any judgment falls, Revelation shows worship around the throne (Revelation 4–5). Why might it matter to see the throne before seeing the troubles?', ['Revelation 4:8-11', 'Revelation 5:9-10'], {}),
      ('q', 'For a group: Revelation 7:9 pictures a multitude from every nation and tongue. How well does your community reflect that picture, and what would move it closer?', ['Revelation 7:9-10'], {}),
    ],
    'deeper': []},
}},
# ---------------------------------------------------------------- e8-3
{ 'id': 'e8-3', 'ref': 'Revelation 17–22', 'scope': ['Revelation 17-22'], 'levels': {
  'observe': {
    'items': [
      ('says', 'On her forehead a mysterious name is written: BABYLON THE GREAT, THE MOTHER OF PROSTITUTES AND OF THE ABOMINATIONS OF THE EARTH.', ['Revelation 17:5'], {'v': ('PARTIAL', '“The woman” is in 17:3-4, not cited; matched to the verse.')}),
      ('says', 'An angel cries out in a mighty voice, “Fallen, fallen is Babylon the great!”', ["Revelation 18:1-2"], {'v': ('PARTIAL', 'The angel is introduced in 18:1 (added).')}),
      ('says', 'Heaven stands open and a rider on a white horse, called Faithful and True and The Word of God, comes out; on His robe is written KING OF KINGS AND LORD OF LORDS.', ['Revelation 19:11', 'Revelation 19:13', 'Revelation 19:16'], {}),
      ('says', 'The dragon, the devil and Satan, is bound for a thousand years, and those beheaded for their testimony come to life and reign with Christ for a thousand years.', ['Revelation 20:2', 'Revelation 20:4'], {}),
      ('says', 'The dead, great and small, stand before the throne, books are opened, and they are judged according to their deeds; Death and Hades are thrown into the lake of fire.', ['Revelation 20:12', 'Revelation 20:14'], {}),
      ('says', 'John sees a new heaven and a new earth, and the holy city, the new Jerusalem, coming down out of heaven from God, prepared as a bride adorned for her husband.', ['Revelation 21:1-2'], {}),
      ('says', 'God will wipe away every tear, and there will be no more death or mourning or crying or pain; the One on the throne says, “Behold, I make all things new.”', ['Revelation 21:4-5'], {}),
      ('says', 'A river of the water of life flows from the throne of God and of the Lamb, and the leaves of the tree of life are for the healing of the nations.', ['Revelation 22:1-2'], {}),
    ],
    'deeper': [
      { 'label': 'Patterns to notice', 'items': [
        ('says', 'John sees no temple in the city, because the Lord God Almighty and the Lamb are its temple, and the Lamb is its lamp.', ['Revelation 21:22-23'], {}),
        ('says', 'Near its close the book warns against adding to or taking away from the words of this book of prophecy.', ['Revelation 22:18-19'], {'v': ('PARTIAL', 'Narrowed: 22:18-19 are not the last verses.')}),
        ('says', 'It ends with the promise “Yes, I am coming soon,” and the reply, “Amen. Come, Lord Jesus!”', ['Revelation 22:20'], {}),
      ]},
    ]},
  'understand': {
    'items': [
      ('says', 'After the thousand years Satan is released to deceive the nations in the four corners of the earth, Gog and Magog, and gather them for battle.', ['Revelation 20:7-8'], {}),
      ('says', 'The fine linen given to the bride is the righteous acts of the saints.', ["Revelation 19:7-8"], {'v': ('PARTIAL', 'The bride is named in 19:7 (added).')}),
      ('says', 'Near the end the speaker says, “I am the Alpha and the Omega, the First and the Last, the Beginning and the End.”', ['Revelation 22:13'], {'v': ('PARTIAL', 'The speaker is not named in the cited verse; narrowed.')}),
    ],
    'deeper': [
      { 'label': 'Translation notes: NLT compared with literal versions', 'items': [
        ('tn', 'In Revelation 21:3 KJV, ASV, and YLT say “the tabernacle of God is with men,” BSB “the dwelling place of God,” and the NLT “God’s home is now among his people.” Strong’s defines the Greek skene as “a tent or cloth hut (literally or figuratively).” YLT also renders the verb that follows, “He will tabernacle with them.”', ['Revelation 21:3'], tn('Revelation 21:3', 'Strong’s G4633 (skene): “a tent or cloth hut (literally or figuratively)”', r'tabernacle', witnesses=['KJV', 'ASV', 'YLT'])),
        ('tn', 'In Revelation 19:8 ASV, YLT, and BSB say the fine linen is “the righteous acts of the saints,” KJV “the righteousness of saints,” and the NLT “the good deeds of God’s holy people.” Strong’s defines the Greek dikaioma as “an equitable deed; by implication, a statute or decision.”', ['Revelation 19:8'], tn('Revelation 19:8', 'Strong’s G1345 (dikaioma): “an equitable deed; by implication, a statute or decision”', r'righteous', witnesses=['KJV', 'ASV', 'YLT', 'BSB'])),
      ]},
      { 'label': 'Where the text is silent or needs care', 'items': [
        ('silent', 'Within Revelation, the thousand years appear only in chapter 20.', ['Revelation 1-19', 'Revelation 21-22', 'Revelation 20:2-7'], {}),
        ('silent', 'The new Jerusalem has no temple and no need of sun or moon; the text names no sanctuary building in the city.', ['Revelation 21:22-23', 'Revelation 21:9-27'], {}),
      ]},
    ]},
  'interpret': {
    'items': [
      ('trad', 'The Catechism teaches that “at the end of time, the Kingdom of God will come in its fullness,” and that “the universe itself will be renewed.”', ['Revelation 21:1', 'Revelation 21:5'], trad('Catholic', 'Catechism of the Catholic Church §1042', CCC('2Q'), 'At the end of time, the Kingdom of God will come in its fullness. After the universal judgment, the righteous will reign for ever with Christ, glorified in body and soul. the universe itself will be renewed')),
      ('trad', 'The Catechism says the Church “has rejected even modified forms of this falsification of the kingdom to come under the name of millenarianism.”', ['Revelation 20:4-6'], trad('Catholic', 'Catechism of the Catholic Church §676', CCC('1V'), 'the Church has rejected even modified forms of this falsification of the kingdom to come under the name of millenarianism')),
      ('trad', 'The Orthodox Church in America’s catechetical text says the image of Babylon “stands for every society which fights against God,” and that the “heavenly Jerusalem” is “perpetually coming, and one day it will come and the final victory will be complete.”', ['Revelation 17:5', 'Revelation 21:2'], trad('Eastern Orthodox', 'OCA, The Orthodox Faith, Vol. I: “Book of Revelation”', OCA_REV, 'The “heavenly Jerusalem” is perpetually coming, and one day it will come and the final victory will be complete … the image of Babylon stands for every society which fights against God')),
      ('trad', 'The same text says Orthodox worship “has traditionally, quite consciously, been patterned after the divine and eternal realities revealed in this book.”', ['Revelation 22:17'], trad('Eastern Orthodox', 'OCA, The Orthodox Faith, Vol. I: “Book of Revelation”', OCA_REV, 'The worship of the Church has traditionally, quite consciously, been patterned after the divine and eternal realities revealed in this book')),
      ('trad', 'The Augsburg Confession (Lutheran) teaches that “at the Consummation of the World Christ will appear for judgment, and will raise up all the dead,” and rejects the opinion “that before the resurrection of the dead the godly shall take possession of the kingdom of the world.”', ['Revelation 20:4-6', 'Revelation 20:12'], trad('Lutheran', 'Augsburg Confession, Article XVII', AC17, 'Also they teach that at the Consummation of the World Christ will appear for judgment, and … will raise up all the dead … that before the resurrection of the dead the godly shall take possession of the kingdom of the world')),
      ('trad', 'The Westminster Confession (Reformed) teaches that “God hath appointed a day, wherein he will judge the world, in righteousness, by Jesus Christ.”', ['Revelation 20:12'], trad('Reformed', 'Westminster Confession of Faith 33.1', WCF, 'God hath appointed a day, wherein he will judge the world, in righteousness, by Jesus Christ')),
      ('trad', 'The Talmud teaches that God said, “I shall not enter Jerusalem above, in heaven, until I enter Jerusalem on earth down below,” and that there are “two cities of Jerusalem, a heavenly one and an earthly one.”', ['Revelation 21:2'], trad('Jewish', 'Babylonian Talmud, Taanit 5a', SEF('Taanit.5a'), 'I shall not enter Jerusalem above, in heaven, until I enter Jerusalem on earth down below … there are two cities of Jerusalem, a heavenly one and an earthly one')),
      ('trad', 'The Mishnah lists “the judgment of Gog and Magog in the time to come” among five judgments that last twelve months.', ['Revelation 20:8', 'Ezekiel 38:2'], trad('Jewish', 'Mishnah Eduyot 2:10', SEF('Mishnah_Eduyot.2.10'), 'The judgment of Gog and Magog in the time to come [will continue] twelve months')),
    ],
    'deeper': []},
  'connect': {
    'threads': ['sacred-space', 'kingdom', 'covenants', 'exile'],
    'items': [
      ('says', 'Genesis opens with God creating the heavens and the earth; near its end Revelation shows a new heaven and a new earth.', ['Genesis 1:1', 'Revelation 21:1'], {'v': ('PARTIAL', 'Revelation 21:1 is not the book’s closing verse; narrowed.')}),
      ('says', 'Ezekiel sees water flowing from the temple and trees whose leaves are for healing; John sees the river of the water of life and the tree whose leaves are for the healing of the nations.', ['Ezekiel 47:1', 'Ezekiel 47:12', 'Revelation 22:1-2'], {}),
      ('says', 'A loud voice from the throne says, “They will be His people, and God Himself will be with them as their God”; through Jeremiah the LORD says, “I will be their God, and they will be My people.”', ['Revelation 21:3', 'Jeremiah 31:33'], {'v': ('PARTIAL', 'The speaker in 21:3 is “a loud voice from the throne”; “the covenant promise” framing replaced by side-by-side quotes.')}),
      ('says', 'Isaiah announces new heavens and a new earth where the former things will not be remembered; Revelation says the former things have passed away.', ['Isaiah 65:17', 'Revelation 21:4'], {}),
    ],
    'deeper': []},
  'reflect': {
    'items': [
      ('q', 'Revelation’s last picture is a city where God dwells with people and wipes away every tear (Revelation 21:3-4). How does that ending shape the way you face loss now?', ['Revelation 21:3-4'], {}),
      ('q', 'For a group: The Bible begins in a garden with a tree of life and ends in a city with a tree of life (Genesis 2:9; Revelation 22:2). What story do you see running between those two pictures?', ['Genesis 2:9', 'Revelation 22:2'], {}),
    ],
    'deeper': []},
}},
]

# ---------------------------------------------------------------- verification records (log only; not shown on the page)
CUT = []
ABSENCE = [
  ('e8-1.understand.d2.1', 'Revelation 1 and 22:8-9 never call John an apostle', ['Revelation 1', 'Revelation 22:8-9'], r'apostle', []),
  ('e8-2.understand.d2.1', 'The word “antichrist” never appears in Revelation (and does appear in 1 John 2:18 and 2 John 7)', ['Revelation 1-22'], r'antichrist', []),
  ('e8-3.understand.d2.1', 'Within Revelation, “thousand years” occurs only in 20:2-7', ['Revelation 1-22'], r'thousand years', ['Revelation 20:2', 'Revelation 20:3', 'Revelation 20:4', 'Revelation 20:5', 'Revelation 20:6', 'Revelation 20:7']),
  ('e8-3.understand.d2.2', 'Revelation 21:9-27 has the word “temple” only in 21:22 (“I saw no temple”)', ['Revelation 21:9-27'], r'\btemple|sanctuary', ['Revelation 21:22']),
]
TN_REVIEW = [
  ('Revelation 1:18', 'hades — “Hades” / KJV “hell” / NLT “the grave”', 'kept', 'ASV, YLT, BSB “Hades.”'),
  ('Revelation 3:14', 'arche — “beginning” / “chief” / “Originator”; NLT “new creation”', 'kept', 'Range note; “new” is in none of the four literal witnesses.'),
  ('Revelation 4:6', 'archaic KJV “beasts” for zoon', 'kept', 'Archaic-word guard; ASV, YLT, BSB “living creatures.”'),
  ('Revelation 21:3', 'skene — “tabernacle” / “dwelling place” / NLT “home”', 'kept', 'KJV, ASV, YLT “tabernacle.”'),
  ('Revelation 19:8', 'dikaioma — “righteous acts” / “righteousness” / NLT “good deeds”', 'kept', 'All four literal witnesses use “righteous/righteousness.”'),
  ('Revelation 6:8', 'hades — NLT “the Grave”', 'dropped', 'Same word and contrast as the Revelation 1:18 note in e8-1.'),
  ('Revelation 1:5', 'KJV “washed us” vs ASV/BSB “loosed/released us”', 'dropped', 'A manuscript difference, not a translation choice; no open source for the textual evidence was used, so held back.'),
  ('(all other flags)', 'God, Christ, spirit, word, kingdom, nations, world, age; archaic “Ghost,” “beasts” elsewhere', 'dropped', 'Not reviewed verse by verse against the NLT: common words most translations share, or passages the Go Deeper text does not discuss.'),
]
COVERAGE_NOTE = ('Every Era 8 block has Catholic (CCC), Eastern Orthodox (OCA catechetical text) and Jewish (Mishnah/Talmud via Sefaria) statements. '
  'Protestant coverage: Anglican (Article IV) in e8-1; Reformed (WCF 33.3) in e8-2; Lutheran (Augsburg Confession XVII) and Reformed (WCF 33.1) in e8-3. No Methodist statement was found that addresses Revelation directly, and none was paraphrased. '
  'Jewish statements describe Jewish teaching (Balaam’s disciples, the angels’ “Holy, holy, holy,” the heavenly Jerusalem, Gog and Magog); they are not Jewish views of Revelation. '
  'The OCA text is quoted for its statement that Revelation is not read liturgically in the Orthodox Church; the Catechism (§1137) speaks of it as read in the Catholic liturgy. Both are reported as each tradition describes itself.')
