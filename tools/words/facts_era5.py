# Mechanical facts for the Era 5 word studies.
H = lambda ref, *sns: [('has', ref, sn) for sn in sns]
FACTS = {
 'w01': H('Daniel 7:13', 'H1247', 'H606') + H('Ezekiel 2:1', 'H1121', 'H120'),
 'w02': H('Daniel 2:28', 'H7328', 'H1541') + H('Ezra 4:10', 'H1541'),
 'w03': H('Daniel 5:25', 'H4484', 'H8625', 'H6537') + H('Daniel 5:28', 'H6537', 'H6540'),
 'w04': H('Lamentations 1:1', 'H349') + H('Lamentations 2:1', 'H349') + H('Lamentations 4:1', 'H349'),
 'w05': H('Esther 2:7', 'H1919', 'H635') + H('Zechariah 1:8', 'H1918') + [('drv', 'H1919', 'H1918')],
 'w06': H('Esther 3:7', 'H6332') + H('Esther 9:26', 'H6332'),
 'w07': H('Zechariah 3:8', 'H6780') + H('Zechariah 6:12', 'H6780', 'H6779') + [('drv', 'H6780', 'H6779')] + H('Jeremiah 23:5', 'H6780'),
 'w08': H('Malachi 1:1', 'H4401') + H('Malachi 3:1', 'H4397') + H('Zechariah 1:11', 'H4397') + [('drv', 'H4401', 'H4397')],
 'w09': H('Psalm 150:1', 'H1984', 'H3050') + H('Psalm 150:6', 'H1984', 'H3050') + [('drv', 'H3050', 'H3068')],
 'w10': [('only', 'H2830', ['Ezekiel 1:4', 'Ezekiel 1:27', 'Ezekiel 8:2'])],
}
