# Mechanical facts for the Era 1 word studies. Kinds:
#  has(ref, sn): Strong's number appears in the Berean interlinear alignment of that verse
#  only(sn, [refs]): the number occurs in exactly those verses in the whole Old Testament
#  outside(sn, book, [refs]): occurrences outside `book` are exactly these verses
#  first(sn, ref): first verse (canonical order) in which the number occurs
#  art(ref, sn): the WLC word carries the definite article
#  prefix(ref, sn_a, sn_b): consonants of sn_a's form are a prefix of sn_b's form
#  drv(sn, parent): Strong's derivation names the parent number
H = lambda ref, *sns: [('has', ref, sn) for sn in sns]
FACTS = {
 'w01': H('Genesis 1:26', 'H6754') + H('Genesis 1:27', 'H6754') + H('Genesis 9:6', 'H6754') + H('Numbers 33:52', 'H6754') + H('2 Kings 11:18', 'H6754'),
 'w02': H('Genesis 15:18', 'H3772', 'H1285') + H('Genesis 9:9', 'H1285') + H('Genesis 17:2', 'H1285'),
 'w03': [('only', 'H922', ['Genesis 1:2', 'Isaiah 34:11', 'Jeremiah 4:23'])] + H('Genesis 1:2', 'H8414', 'H922') + H('Isaiah 34:11', 'H8414', 'H922') + H('Jeremiah 4:23', 'H8414', 'H922'),
 'w04': H('Genesis 1:2', 'H7307') + H('Genesis 8:1', 'H7307') + H('Genesis 6:17', 'H7307') + H('Genesis 7:15', 'H7307'),
 'w05': H('Genesis 1:8', 'H7549') + H('Genesis 1:14', 'H7549') + H('Genesis 1:15', 'H7549') + H('Genesis 1:17', 'H7549') + H('Genesis 1:20', 'H7549'),
 'w06': H('Genesis 2:2', 'H7673') + H('Genesis 2:3', 'H7673') + H('Exodus 20:10', 'H7676') + H('Exodus 31:17', 'H7673'),
 'w07': [('first', 'H6942', 'Genesis 2:3')],
 'w08': H('Genesis 2:4', 'H8435') + H('Genesis 5:1', 'H8435') + H('Genesis 6:9', 'H8435') + H('Genesis 11:27', 'H8435') + H('Genesis 25:19', 'H8435') + H('Genesis 37:2', 'H8435'),
 'w09': H('Genesis 2:7', 'H120', 'H127') + H('Genesis 3:19', 'H127') + [('prefix', 'Genesis 2:7', 'H120', 'H127'), ('drv', 'H120', 'H119'), ('drv', 'H127', 'H119')],
 'w10': H('Genesis 2:15', 'H5647', 'H8104') + H('Numbers 3:7', 'H5647', 'H8104') + H('Numbers 3:8', 'H5647', 'H8104'),
 'w11': H('Genesis 3:1', 'H6175') + H('Genesis 2:25', 'H6174') + H('Proverbs 12:16', 'H6175') + H('Proverbs 14:15', 'H6175') + [('drv', 'H6175', 'H6191'), ('drv', 'H6174', 'H6191')],
 'w12': [('only', 'H8669', ['Genesis 3:16', 'Genesis 4:7', 'Song of Songs 7:10'])],
 'w13': H('Genesis 4:1', 'H7069') + H('Genesis 14:19', 'H7069') + H('Genesis 14:22', 'H7069') + [('drvtext', 'H7014', 'play upon the affinity to H7069')],
 'w14': [('only', 'H5303', ['Genesis 6:4', 'Numbers 13:33'])],
 'w15': [('first', 'H2580', 'Genesis 6:8')] + H('Genesis 19:19', 'H2580') + H('Genesis 33:10', 'H2580') + H('Genesis 39:4', 'H2580'),
 'w16': H('Genesis 6:9', 'H8549') + H('Genesis 17:1', 'H8549') + H('Exodus 12:5', 'H8549') + H('Job 1:1', 'H8535') + [('drv', 'H8549', 'H8552'), ('drv', 'H8535', 'H8552')],
 'w17': [('outside', 'H8392', 'Genesis', ['Exodus 2:3', 'Exodus 2:5'])] + H('Genesis 6:14', 'H8392') + H('Exodus 2:3', 'H8392'),
 'w18': H('Genesis 6:14', 'H3722', 'H3724') + H('Leviticus 16:30', 'H3722'),
 'w19': H('Genesis 8:21', 'H7381', 'H5207') + H('Exodus 29:18', 'H7381', 'H5207') + H('Leviticus 1:9', 'H7381', 'H5207') + [('drv', 'H5207', 'H5117')],
 'w20': H('Genesis 9:13', 'H7198') + H('Genesis 27:3', 'H7198'),
 'w21': [('art', 'Job 1:6', 'H7854')] + H('1 Samuel 29:4', 'H7854') + H('1 Kings 11:14', 'H7854'),
 'w22': H('Leviticus 25:25', 'H1350') + H('Ruth 3:9', 'H1350') + H('Exodus 6:6', 'H1350') + H('Job 19:25', 'H1350'),
 'w23': H('Genesis 24:12', 'H2617') + H('Genesis 39:21', 'H2617'),
 'w24': [('only', 'H5551', ['Genesis 28:12'])],
 'w25': H('Genesis 32:28', 'H8280', 'H3478'),
 'w26': H('Genesis 37:35', 'H7585') + H('Job 14:13', 'H7585') + H('Deuteronomy 32:22', 'H7585'),
}
