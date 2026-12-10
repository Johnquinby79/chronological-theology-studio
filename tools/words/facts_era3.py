# Mechanical facts for the Era 3 word studies.
H = lambda ref, *sns: [('has', ref, sn) for sn in sns]
FACTS = {
 'w01': H('1 Samuel 24:6', 'H4899') + H('Leviticus 4:3', 'H4899') + H('Psalm 2:2', 'H4899') + [('drv', 'H4899', 'H4886')],
 'w02': H('Psalm 39:5', 'H1892') + H('Ecclesiastes 1:2', 'H1892') + H('Ecclesiastes 12:8', 'H1892') + H('Genesis 4:2', 'H1893') + [('drv', 'H1893', 'H1892')],
 'w03': H('1 Samuel 4:21', 'H350', 'H3519') + H('1 Samuel 4:22', 'H3519') + [('drv', 'H350', 'H3519')],
 'w04': [('only', 'H72', ['1 Samuel 4:1', '1 Samuel 5:1', '1 Samuel 7:12'])],
 'w05': H('1 Samuel 25:25', 'H5037', 'H5039'),
 'w06': H('1 Samuel 16:11', 'H7462') + H('2 Samuel 5:2', 'H7462') + H('Psalm 23:1', 'H7462'),
 'w07': H('2 Samuel 6:2', 'H727') + H('Genesis 50:26', 'H727') + H('2 Kings 12:9', 'H727') + H('Genesis 6:14', 'H8392') + H('Exodus 2:3', 'H8392'),
 'w08': H('Psalm 3:2', 'H5542') + H('Psalm 3:4', 'H5542') + H('Psalm 3:8', 'H5542') + [('outside', 'H5542', 'Psalm', ['Habakkuk 3:3', 'Habakkuk 3:9', 'Habakkuk 3:13'])],
 'w09': H('Psalm 51:10', 'H1254') + [('first', 'H1254', 'Genesis 1:1')],
 'w10': H('2 Samuel 15:10', 'H53') + H('2 Samuel 15:9', 'H7965') + [('drv', 'H53', 'H7965')],
 'w11': H('1 Chronicles 22:9', 'H8010', 'H7965') + [('drv', 'H8010', 'H7965')],
 'w12': H('Song of Songs 2:16', 'H1730') + H('1 Samuel 16:13', 'H1732') + [('drv', 'H1732', 'H1730')],
 'w13': H('1 Kings 7:14', 'H2451') + H('Proverbs 1:20', 'H2451'),
 'w14': H('Proverbs 1:1', 'H4912') + H('1 Kings 9:7', 'H4912'),
}
