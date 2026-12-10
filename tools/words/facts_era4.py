# Mechanical facts for the Era 4 word studies.
H = lambda ref, *sns: [('has', ref, sn) for sn in sns]
FACTS = {
 'w01': H('Isaiah 5:7', 'H4941', 'H4939', 'H6666', 'H6818') + H('Amos 5:24', 'H4941', 'H6666'),
 'w02': H('Hosea 6:6', 'H2617'),
 'w03': H('Amos 7:14', 'H5030') + H('1 Samuel 9:9', 'H5030', 'H7203'),
 'w04': H('Isaiah 7:14', 'H6005'),
 'w05': H('Isaiah 7:3', 'H7610') + H('Isaiah 10:21', 'H7605', 'H7725') + [('drv', 'H7610', 'H7605'), ('drv', 'H7610', 'H7725')],
 'w06': H('Hosea 1:6', 'H3819') + H('Hosea 1:9', 'H3818'),
 'w07': H('Jonah 3:10', 'H5162') + H('Jonah 4:2', 'H5162'),
 'w08': H('2 Kings 18:4', 'H5180') + [('drv', 'H5180', 'H5178')],
 'w09': H('Isaiah 62:4', 'H2657', 'H1166'),
 'w10': H('Isaiah 41:8', 'H5650') + H('Isaiah 42:1', 'H5650'),
 'w11': H('Jeremiah 3:22', 'H7725', 'H7726', 'H4878') + [('drv', 'H7726', 'H7725'), ('drv', 'H4878', 'H7725')],
 'w12': H('Jeremiah 1:11', 'H8247') + H('Jeremiah 1:12', 'H8245') + [('drv', 'H8247', 'H8245')],
 'w13': H('Amos 8:2', 'H7019', 'H7093'),
}
