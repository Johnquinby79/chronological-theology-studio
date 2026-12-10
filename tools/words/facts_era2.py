# Mechanical facts for the Era 2 word studies.
H = lambda ref, *sns: [('has', ref, sn) for sn in sns]
FACTS = {
 'w01': H('Deuteronomy 4:44', 'H8451') + H('Deuteronomy 33:10', 'H8451', 'H3384') + [('drv', 'H8451', 'H3384')],
 'w02': H('Ruth 3:12', 'H1350') + H('Leviticus 25:25', 'H1350') + H('Leviticus 25:48', 'H1350') + H('Leviticus 25:49', 'H1350') + H('Isaiah 41:14', 'H1350'),
 'w03': H('Exodus 40:34', 'H3519') + H('Exodus 8:15', 'H3513') + H('Exodus 8:32', 'H3513') + [('drv', 'H3519', 'H3513')],
 'w04': H('Exodus 25:9', 'H4908') + H('Exodus 25:8', 'H7931') + H('Exodus 29:45', 'H7931') + H('Exodus 29:46', 'H7931') + [('drv', 'H4908', 'H7931')],
 'w05': H('Exodus 12:11', 'H6453') + H('Exodus 12:13', 'H6452') + H('Exodus 12:27', 'H6453', 'H6452') + [('drv', 'H6453', 'H6452')],
 'w06': H('Exodus 16:15', 'H4478') + H('Exodus 16:31', 'H4478'),
 'w07': H('Leviticus 25:10', 'H3104') + H('Exodus 19:13', 'H3104') + H('Joshua 6:4', 'H3104'),
 'w08': H('Leviticus 19:34', 'H1616') + H('Exodus 22:21', 'H1616') + H('Exodus 23:9', 'H1616'),
 'w09': H('Numbers 6:2', 'H5139') + H('Judges 13:5', 'H5139') + [('drv', 'H5139', 'H5144')],
 'w10': H('Numbers 21:9', 'H5175', 'H5178') + [('prefix', 'Numbers 21:9', 'H5175', 'H5178')],
 'w11': H('Deuteronomy 6:4', 'H8085') + H('Exodus 19:5', 'H8085'),
 'w12': H('Joshua 2:18', 'H8615') + H('Ruth 1:12', 'H8615') + [('drv', 'H8615', 'H6960')],
 'w13': H('Judges 2:16', 'H8199') + H('Judges 3:10', 'H8199') + H('Judges 4:4', 'H8199'),
 'w14': H('Judges 21:25', 'H3477') + H('Judges 17:6', 'H3477') + H('Deuteronomy 12:8', 'H3477'),
 'w15': H('Ruth 2:10', 'H5237', 'H5234') + [('drv', 'H5237', 'H5235'), ('drv', 'H5235', 'H5234')],
}
