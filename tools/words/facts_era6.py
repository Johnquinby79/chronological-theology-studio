# Mechanical facts for the Era 6 word studies.
H = lambda ref, *sns: [('has', ref, sn) for sn in sns]
FACTS = {
 'w01': H('Mark 1:1', 'G2098') + H('Mark 1:15', 'G2098') + H('Luke 2:10', 'G2097') + [('drv', 'G2098', 'G2097')],
 'w02': H('Mark 1:15', 'G3340') + H('Luke 15:7', 'G3340'),
 'w03': H('Matthew 4:17', 'G932', 'G3772') + H('Mark 1:15', 'G932') + H('Luke 6:20', 'G932') + H('Matthew 5:3', 'G932', 'G3772'),
 'w04': H('John 1:1', 'G3056') + H('John 1:14', 'G3056') + H('Mark 4:14', 'G3056'),
 'w05': H('Matthew 5:18', 'G281') + H('John 1:51', 'G281') + [('drv', 'G281', 'H0543')],
 'w06': [x for v in range(3, 12) for x in H(f'Matthew 5:{v}', 'G3107')] + H('Luke 6:20', 'G3107'),
 'w07': H('Mark 4:2', 'G3850') + H('Mark 4:34', 'G3850') + H('Luke 4:23', 'G3850'),
 'w08': H('Mark 5:41', 'G5008', 'G2891') + H('Mark 7:34', 'G2188'),
 'w09': H('Luke 16:13', 'G3126') + H('Matthew 6:24', 'G3126'),
 'w10': H('Mark 11:9', 'G5614') + H('Psalm 118:25', 'H3467', 'H4994') + [('drv', 'G5614', 'H03467'), ('drv', 'G5614', 'H04994')],
 'w11': [('only', 'G5', ['Mark 14:36', 'Romans 8:15', 'Galatians 4:6'])] + H('Mark 14:36', 'G3962') + [('drv', 'G5', 'H02')],
 'w12': H('Mark 15:34', 'G1682', 'G4518') + H('Matthew 27:46', 'G2241', 'G4518') + H('Psalm 22:1', 'H410', 'H5800'),
 'w13': H('John 20:16', 'G4462') + H('John 1:38', 'G4461'),
}
