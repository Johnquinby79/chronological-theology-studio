# Mechanical facts for the Era 8 word studies.
H = lambda ref, *sns: [('has', ref, sn) for sn in sns]
FACTS = {
 'w01': H('Revelation 1:1', 'G602') + H('Galatians 1:12', 'G602') + [('drv', 'G602', 'G601')],
 'w02': H('Matthew 18:16', 'G3144') + H('Revelation 1:5', 'G3144') + H('Revelation 3:14', 'G3144') + H('Revelation 2:13', 'G3144'),
 'w03': H('Revelation 1:8', 'G1', 'G5598') + H('Revelation 22:13', 'G1', 'G5598'),
 'w04': [('only', 'G239', ['Revelation 19:1', 'Revelation 19:3', 'Revelation 19:4', 'Revelation 19:6'])] + H('Psalm 150:1', 'H1984', 'H3050'),
 'w05': H('Revelation 21:1', 'G2537') + H('Revelation 21:2', 'G2537') + H('Revelation 21:5', 'G2537') + H('Mark 2:22', 'G2537'),
}
