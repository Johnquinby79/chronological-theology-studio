# Mechanical facts for the Era 7 word studies.
H = lambda ref, *sns: [('has', ref, sn) for sn in sns]
FACTS = {
 'w01': H('Acts 2:42', 'G2842') + H('Romans 15:26', 'G2842') + H('Philippians 1:5', 'G2842'),
 'w02': [('only', 'G5546', ['Acts 11:26', 'Acts 26:28', '1 Peter 4:16']), ('drv', 'G5546', 'G5547')],
 'w03': H('1 Thessalonians 4:15', 'G3952') + H('2 Corinthians 7:6', 'G3952'),
 'w04': H('Acts 19:32', 'G1577') + H('Acts 19:39', 'G1577') + H('Acts 19:41', 'G1577') + H('Acts 7:38', 'G1577'),
 'w05': H('Romans 3:3', 'G4102') + H('Galatians 5:22', 'G4102'),
 'w06': H('Romans 12:6', 'G5485', 'G5486') + H('1 Corinthians 12:4', 'G5486') + H('Ephesians 2:8', 'G5485') + [('drv', 'G5486', 'G5483'), ('drv', 'G5483', 'G5485')],
 'w07': H('John 2:5', 'G1249') + H('Mark 10:43', 'G1249') + H('Philippians 1:1', 'G1249') + H('Romans 16:1', 'G1249'),
 'w08': H('1 Corinthians 16:22', 'G3134'),
 'w09': H('Romans 1:1', 'G652') + H('Philippians 2:25', 'G652') + H('John 13:16', 'G652') + [('drv', 'G652', 'G649')],
 'w10': H('Philippians 1:1', 'G40') + H('Romans 1:7', 'G40'),
 'w11': H('Titus 1:5', 'G4245') + H('Acts 14:23', 'G4245') + H('1 Timothy 5:1', 'G4245'),
}
