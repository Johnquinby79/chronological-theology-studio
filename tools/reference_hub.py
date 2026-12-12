# 5. Reference hub (2026-12-12, John [pt200u]): Tab 5 "Glossary & Maps" becomes "5. Reference" with four jump pills (Glossary, Maps & Places,
# Kings & Prophets, Weights & Measures), a Kings & Prophets chart (United Monarchy, Israel 19 kings, Judah 20 rulers incl. Athaliah, Exile & Return),
# Biblical Weights, Measures & Money with a Quick Converter, a Brian & Emma "Reference overview" Listen button (manifest section "reference"),
# Study Guide AI quick-ask chips + Reference docs in the instant search / AI context, Reference notes in both AI prompts, and cross-reference
# pills on the Era 1, 3, 4, 5 and 6 cards and in 4. How to Use. Called from tools/build_preview.py (REFERENCE_HUB_LIVE). Dates and measures are
# approximate; reign dates follow a Thiele-style reckoning (BCE), with the note below on why chronologists differ.
import html, json
E = lambda t: html.escape(t, quote=True)
BT, DL = chr(96), chr(36)
REFERENCE_PARAS = (
    'Welcome to the Reference tab, your study desk for looking things up while you read. Use the four buttons at the top to jump to each section. '
    'The Glossary explains key terms in plain language, and Maps and Places links to free atlases and place guides. '
    'The Kings and Prophets chart lines up the kings of Israel and Judah, with approximate dates, how Scripture evaluates each reign, and the prophets who spoke in their day. '
    'Weights, Measures, and Money turns cubits, ephahs, shekels, and denarii into modern equivalents, and the quick converter does the math for you. '
    'Every figure is a scholarly approximation. When a question comes up, ask the Study Guide AI.',)
UNITED = [
    ('Saul', '~1050–1010', 'mixed', ['Samuel'], ['1 Samuel 9-31'], 'Began well; rejected for disobedience (1 Samuel 15).'),
    ('David', '~1010–970', 'right', ['Samuel', 'Nathan', 'Gad'], ['2 Samuel 1-24', '1 Chronicles 11-29'], 'The standard later kings are measured against (1 Kings 15:5).'),
    ('Solomon', '~970–930', 'mixed', ['Nathan', 'Ahijah'], ['1 Kings 1-11', '2 Chronicles 1-9'], 'Built the Temple; later “did what was evil” (1 Kings 11:6).'),
]
ISRAEL = [
    ('Jeroboam I', '931–910', 'evil', ['Ahijah'], ['1 Kings 12:25-14:20']),
    ('Nadab', '910–909', 'evil', [], ['1 Kings 15:25-31']),
    ('Baasha', '909–886', 'evil', ['Jehu son of Hanani'], ['1 Kings 15:33-16:7']),
    ('Elah', '886–885', 'evil', [], ['1 Kings 16:8-14']),
    ('Zimri', '885 (7 days)', 'evil', [], ['1 Kings 16:15-20']),
    ('Omri', '885–874', 'evil', [], ['1 Kings 16:21-28']),
    ('Ahab', '874–853', 'evil', ['Elijah', 'Micaiah'], ['1 Kings 16:29-22:40']),
    ('Ahaziah', '853–852', 'evil', ['Elijah'], ['1 Kings 22:51-2 Kings 1:18']),
    ('Joram (Jehoram)', '852–841', 'evil', ['Elisha'], ['2 Kings 3:1-9:26']),
    ('Jehu', '841–814', 'mixed', ['Elisha'], ['2 Kings 9-10']),
    ('Jehoahaz', '814–798', 'evil', ['Elisha'], ['2 Kings 13:1-9']),
    ('Jehoash (Joash)', '798–782', 'evil', ['Elisha'], ['2 Kings 13:10-25']),
    ('Jeroboam II', '793–753', 'evil', ['Jonah', 'Amos', 'Hosea'], ['2 Kings 14:23-29']),
    ('Zechariah', '753 (6 months)', 'evil', ['Hosea'], ['2 Kings 15:8-12']),
    ('Shallum', '752 (1 month)', 'none', ['Hosea'], ['2 Kings 15:13-15']),
    ('Menahem', '752–742', 'evil', ['Hosea'], ['2 Kings 15:16-22']),
    ('Pekahiah', '742–740', 'evil', ['Hosea'], ['2 Kings 15:23-26']),
    ('Pekah', '752–732', 'evil', ['Hosea', 'Oded'], ['2 Kings 15:27-31']),
    ('Hoshea', '732–722', 'evil', ['Hosea'], ['2 Kings 17:1-6']),
]
JUDAH = [
    ('Rehoboam', '931–913', 'evil', ['Shemaiah'], ['1 Kings 14:21-31', '2 Chronicles 10-12']),
    ('Abijah (Abijam)', '913–911', 'evil', ['Iddo'], ['1 Kings 15:1-8', '2 Chronicles 13']),
    ('Asa', '911–870', 'right', ['Azariah son of Oded', 'Hanani'], ['1 Kings 15:9-24', '2 Chronicles 14-16']),
    ('Jehoshaphat', '872–848', 'right', ['Jehu son of Hanani', 'Jahaziel', 'Micaiah'], ['1 Kings 22:41-50', '2 Chronicles 17-20']),
    ('Jehoram', '853–841', 'evil', ['Elijah (letter)', 'Obadiah (date debated)'], ['2 Kings 8:16-24', '2 Chronicles 21']),
    ('Ahaziah', '841', 'evil', [], ['2 Kings 8:25-29', '2 Chronicles 22:1-9']),
    ('Athaliah (queen)', '841–835', 'evil', [], ['2 Kings 11', '2 Chronicles 24:7']),
    ('Joash (Jehoash)', '835–796', 'mixed', ['Joel (date debated)', 'Zechariah son of Jehoiada'], ['2 Kings 12', '2 Chronicles 24']),
    ('Amaziah', '796–767', 'mixed', [], ['2 Kings 14:1-22', '2 Chronicles 25']),
    ('Uzziah (Azariah)', '792–740', 'right', ['Isaiah', 'Amos', 'Hosea'], ['2 Kings 15:1-7', '2 Chronicles 26']),
    ('Jotham', '750–732', 'right', ['Isaiah', 'Micah', 'Hosea'], ['2 Kings 15:32-38', '2 Chronicles 27']),
    ('Ahaz', '735–715', 'evil', ['Isaiah', 'Micah', 'Hosea'], ['2 Kings 16', 'Isaiah 7']),
    ('Hezekiah', '715–686', 'right', ['Isaiah', 'Micah'], ['2 Kings 18-20', '2 Chronicles 29-32']),
    ('Manasseh', '697–642', 'evil', ['Nahum (date debated)'], ['2 Kings 21:1-18', '2 Chronicles 33:1-20']),
    ('Amon', '642–640', 'evil', [], ['2 Kings 21:19-26']),
    ('Josiah', '640–609', 'right', ['Jeremiah', 'Zephaniah', 'Huldah'], ['2 Kings 22:1-23:30', '2 Chronicles 34-35']),
    ('Jehoahaz', '609 (3 months)', 'evil', ['Jeremiah'], ['2 Kings 23:31-34']),
    ('Jehoiakim', '609–598', 'evil', ['Jeremiah', 'Habakkuk', 'Uriah'], ['2 Kings 23:36-24:7', 'Jeremiah 36']),
    ('Jehoiachin', '598–597', 'evil', ['Jeremiah', 'Ezekiel'], ['2 Kings 24:8-17', '2 Kings 25:27-30']),
    ('Zedekiah', '597–586', 'evil', ['Jeremiah', 'Ezekiel'], ['2 Kings 24:18-25:7', 'Jeremiah 52']),
]
EXILE = [
    ('Jeremiah', 'prophet', '~627–580s', 'Warned Judah, stayed after the fall of Jerusalem, later taken to Egypt.', ['Jeremiah 39-44', 'Lamentations 1']),
    ('Daniel', 'prophet', '~605–536', 'Served in the Babylonian and Persian courts.', ['Daniel 1', 'Daniel 6']),
    ('Ezekiel', 'prophet', '~593–571', 'Priest-prophet among the exiles in Babylon.', ['Ezekiel 1', 'Ezekiel 37']),
    ('Zerubbabel & Joshua', 'governor & high priest', '538–~515', 'Led the first return under Cyrus; Temple rebuilt 520–516.', ['Ezra 1-6']),
    ('Haggai', 'prophet', '520', 'Urged the returned community to finish the Temple.', ['Haggai 1-2']),
    ('Zechariah', 'prophet', '520–~518', 'Visions of restoration and the coming king.', ['Zechariah 1', 'Zechariah 9']),
    ('Ezra', 'priest & scribe', '458', 'Taught the Law to the returned community.', ['Ezra 7-10', 'Nehemiah 8']),
    ('Nehemiah', 'governor', '445–~432', 'Rebuilt Jerusalem’s walls and led reforms.', ['Nehemiah 1-13']),
    ('Malachi', 'prophet', '~430s', 'The last Old Testament prophet in the Protestant order.', ['Malachi 1-4']),
]
EVAL = {'right': ('Did right', 'ref-ev-right'), 'evil': ('Did evil', 'ref-ev-evil'), 'mixed': ('Mixed', 'ref-ev-mixed'), 'none': ('No evaluation given', 'ref-ev-none')}
MEASURES = [
    ('length', 'Finger', 'about ¾ in · 1.9 cm', 1.875, [('Jeremiah 52:21', 'Temple pillars')]),
    ('length', 'Handbreadth', 'about 3 in · 7.5 cm', 7.5, [('Exodus 25:25', 'Table rim'), ('Psalm 39:5', 'Life “no longer than the width of my hand”')]),
    ('length', 'Span', 'about 9 in · 23 cm (half a cubit)', 22.5, [('1 Samuel 17:4', 'Goliath: six cubits and a span')]),
    ('length', 'Cubit', 'about 18 in · 45 cm', 45, [('Genesis 6:15', 'Noah’s ark: 300 × 50 × 30 cubits')]),
    ('length', 'Royal (long) cubit', 'about 20.6 in · 52 cm', 52, [('Ezekiel 40:5', 'Ezekiel’s measuring rod')]),
    ('length', 'Fathom', 'about 6 ft · 1.8 m', 183, [('Acts 27:28', 'Sounding the sea')]),
    ('length', 'Stadion (stadium)', 'about 607 ft · 185 m', 18500, [('Luke 24:13', 'Emmaus: 60 stadia'), ('John 6:19', 'Rowing 25–30 stadia')]),
    ('length', 'Roman mile', 'about 4,860 ft · 1.48 km (1,000 paces)', 148000, [('Matthew 5:41', 'Go the extra mile')]),
    ('length', 'Sabbath day’s journey', 'about ⅔ mile · 1 km (2,000 cubits)', 90000, [('Acts 1:12', 'Mount of Olives to Jerusalem')]),
    ('volume', 'Log (liquid)', 'about ⅔ pint · 0.3 L', 0.3, [('Leviticus 14:10', 'Olive oil offering')]),
    ('volume', 'Omer (dry)', 'about 2 quarts · 2.2 L (1/10 ephah)', 2.2, [('Exodus 16:16', 'Daily manna per person')]),
    ('volume', 'Hin (liquid)', 'about 1 gallon · 3.7 L', 3.7, [('Exodus 29:40', 'Oil and wine offering')]),
    ('volume', 'Seah (dry)', 'about 7 quarts · 7.3 L (1/3 ephah)', 7.3, [('1 Kings 18:32', 'Elijah’s trench'), ('Matthew 13:33', 'Three measures of flour')]),
    ('volume', 'Ephah (dry)', 'about ½ bushel · 22 L', 22, [('Ruth 2:17', 'Ruth’s barley'), ('Ezekiel 45:11', 'Ephah equals bath')]),
    ('volume', 'Bath (liquid)', 'about 6 gallons · 22 L', 22, [('1 Kings 7:26', 'Bronze Sea'), ('Isaiah 5:10', 'A poor vineyard’s yield')]),
    ('volume', 'Homer / kor (dry)', 'about 6 bushels · 220 L (10 ephahs)', 220, [('Ezekiel 45:11', 'The standard measure'), ('1 Kings 4:22', 'Solomon’s daily provisions')]),
    ('weight', 'Gerah', 'about 0.02 oz · 0.57 g (1/20 shekel)', 0.57, [('Exodus 30:13', 'Shekel of 20 gerahs')]),
    ('weight', 'Beka', 'about 0.2 oz · 5.7 g (half shekel)', 5.7, [('Exodus 38:26', 'Half-shekel census tax'), ('Genesis 24:22', 'Rebekah’s gold ring')]),
    ('weight', 'Shekel', 'about 0.4 oz · 11.4 g', 11.4, [('Genesis 23:16', 'Abraham buys a field'), ('2 Samuel 14:26', 'Absalom’s hair')]),
    ('weight', 'Mina', 'about 1¼ lb · 570 g (50–60 shekels)', 570, [('Ezekiel 45:12', 'Shekels to a mina')]),
    ('weight', 'Talent', 'about 75 lb · 34 kg (3,000 shekels)', 34200, [('1 Kings 10:14', 'Solomon’s 666 talents of gold'), ('Revelation 16:21', 'Hailstones')]),
    ('money', 'Lepton (“widow’s mite”)', '1/128 denarius · a few minutes’ wage', 1/128, [('Mark 12:42', 'The widow’s two small coins')]),
    ('money', 'Quadrans', '1/64 denarius (two lepta)', 1/64, [('Matthew 5:26', 'The last penny'), ('Mark 12:42', 'Two lepta make a quadrans')]),
    ('money', 'Assarion', '1/16 denarius', 1/16, [('Matthew 10:29', 'Two sparrows for a copper coin')]),
    ('money', 'Drachma', 'about 1 denarius · 1 day’s wage', 1, [('Luke 15:8', 'The lost coin')]),
    ('money', 'Denarius', 'about 1 day’s wage for a laborer', 1, [('Matthew 20:2', 'Vineyard workers’ daily pay'), ('John 6:7', '200 denarii would not feed the crowd')]),
    ('money', 'Didrachma (two drachmas)', 'about 2 days’ wage · the yearly Temple tax', 2, [('Matthew 17:24', 'The Temple tax')]),
    ('money', 'Stater / shekel (four drachmas)', 'about 4 days’ wage', 4, [('Matthew 17:27', 'Coin in the fish’s mouth'), ('Matthew 26:15', 'Thirty pieces of silver')]),
    ('money', 'Mina (Greek)', 'about 100 denarii · ~100 days’ wage', 100, [('Luke 19:13', 'Parable of the ten servants')]),
    ('money', 'Talent', 'about 6,000 denarii · ~20 years’ wage', 6000, [('Matthew 18:24', '10,000 talents vs. 100 denarii (18:28)'), ('Matthew 25:15', 'Parable of the talents')]),
]
CATS = [('length', 'Length'), ('volume', 'Volume (Dry & Liquid)'), ('weight', 'Weight'), ('money', 'Money')]
def bg(ref):
    import urllib.parse
    return 'https://www.biblegateway.com/passage/?search=' + urllib.parse.quote(ref) + '&version=NLT'
def link(ref, label=None):
    return ('<a class="ref-sl" href="' + E(bg(ref)) + '" target="_blank" rel="noopener">' + E((label or ref).replace('-', '–'))
            + '<span class="sr-only"> (opens in a new tab)</span></a>')
def era_badge(eid, n):
    return '<button type="button" class="ref-era" data-ref-era="' + eid + '">Era ' + n + ' in the Timeline →</button>'
def ev(k):
    t, c = EVAL[k]; return '<span class="ref-ev ' + c + '">' + t + '</span>'
def proph(p):
    return ', '.join(E(x) for x in p) if p else '<span class="ref-none">None named</span>'
def king_rows(rows, grp):
    out = []
    for i, r in enumerate(rows):
        name, dates, e, p, refs = r[:5]
        note = (' <span class="ref-note">' + E(r[5]) + '</span>') if len(r) > 5 else ''
        out.append('<tr><td class="ref-n">' + str(i + 1) + '</td><th scope="row">' + E(name) + note + '</th><td>' + dates + '</td><td>' + ev(e)
                   + '</td><td>' + proph(p) + '</td><td>' + ' · '.join(link(x) for x in refs) + '</td></tr>')
    return '\n'.join(out)
def table(cap, grp, body, label):
    return ('<div class="ref-block" data-ref-grp="' + grp + '">\n<h4 class="ref-h4">' + cap + '</h4>\n'
            '<div class="ref-scroll a11y-scroll" tabindex="0" role="region" aria-label="' + E(label) + '"><table class="ref-table"><thead><tr><th scope="col">#</th><th scope="col">Ruler</th>'
            '<th scope="col">Reign (BCE, approx.)</th><th scope="col">Scripture’s evaluation</th><th scope="col">Prophets of the day</th><th scope="col">Read (NLT)</th></tr></thead><tbody>\n'
            + body + '\n</tbody></table></div>\n</div>\n')
def kings_html():
    ex = '\n'.join('<tr><th scope="row">' + E(n) + '</th><td>' + E(role) + '</td><td>' + d + '</td><td>' + E(note) + '</td><td>'
                   + ' · '.join(link(x) for x in refs) + '</td></tr>' for n, role, d, note, refs in EXILE)
    filt = [('all', 'All'), ('united', 'United Monarchy'), ('israel', 'Israel (North)'), ('judah', 'Judah (South)'), ('exile', 'Exile & Return')]
    return ('<div id="refKings" class="ref-sec rounded-2xl border border-stone-200 bg-white p-5 shadow-sm" tabindex="-1" role="region" aria-labelledby="refKingsH">\n'
        '<p class="text-xs font-semibold uppercase tracking-wider text-amber-800">Reference · Eras 3–5</p>\n'
        '<h3 id="refKingsH" class="font-serif-display mt-1 text-xl font-semibold text-stone-900">Kings &amp; Prophets</h3>\n'
        '<p class="mt-1 max-w-3xl text-sm text-stone-600">The rulers of the united and divided kingdoms, how Scripture evaluates each reign (the “did right” / “did evil” verdicts of 1–2 Kings and 2 Chronicles), and the prophets active in their day. Open any reading on Bible Gateway (NLT).</p>\n'
        '<div class="ref-eras mt-2">' + era_badge('era-3', '3') + era_badge('era-4', '4') + era_badge('era-5', '5') + '</div>\n'
        '<div class="ref-filter mt-3" role="group" aria-label="Filter the Kings &amp; Prophets chart">'
        + ''.join('<button type="button" class="ref-fbtn" data-ref-kf="' + k + '" aria-pressed="' + ('true' if k == 'all' else 'false') + '">' + E(l) + '</button>' for k, l in filt) + '</div>\n'
        '<p id="refKingsStatus" class="sr-only" role="status" aria-live="polite"></p>\n'
        + table('United Monarchy · ~1050–930 BCE · Era 3', 'united', king_rows(UNITED, 'united'), 'United Monarchy table')
        + '<div class="ref-split">\n'
        + table('Israel · Northern Kingdom · 19 kings · 931–722 BCE', 'israel', king_rows(ISRAEL, 'israel'), 'Israel, Northern Kingdom table')
        + table('Judah · Southern Kingdom · 20 rulers · 931–586 BCE', 'judah', king_rows(JUDAH, 'judah'), 'Judah, Southern Kingdom table')
        + '</div>\n'
        '<div class="ref-block" data-ref-grp="exile">\n<h4 class="ref-h4">Exile &amp; Return · 586–~430 BCE · Era 5</h4>\n'
        '<div class="ref-scroll a11y-scroll" tabindex="0" role="region" aria-label="Exile and Return table"><table class="ref-table"><thead><tr><th scope="col">Name</th><th scope="col">Role</th><th scope="col">Dates (BCE, approx.)</th><th scope="col">In brief</th><th scope="col">Read (NLT)</th></tr></thead><tbody>\n'
        + ex + '\n</tbody></table></div>\n</div>\n'
        '<div class="ref-callout mt-4" role="note"><strong>Why reign dates differ.</strong> The Bible dates reigns relative to one another (“in the third year of Asa…”), not in BCE years. Chronologists anchor them to Assyrian and Babylonian records, but they reckon differently: some kingdoms counted a king’s first partial year as year one (non-accession reckoning) while others did not (accession reckoning), and some reigns overlapped as co-regencies (for example Uzziah and Jotham). Edwin Thiele’s widely used system dates the division of the kingdom to about 931/930 BCE; W. F. Albright’s to about 922 BCE, with other scholars in between. The dates here follow a Thiele-style reckoning and are approximate; overlapping dates usually reflect co-regencies. Israel falls to Assyria in 722 BCE and Jerusalem to Babylon in 586 BCE. Placement of a few prophets (Obadiah, Joel, Nahum) is debated.</div>\n'
        '</div>\n')
def measures_html():
    cats = '<div class="ref-filter mt-3" role="group" aria-label="Filter Weights, Measures &amp; Money">' + '<button type="button" class="ref-fbtn" data-ref-mf="all" aria-pressed="true">All</button>' + ''.join('<button type="button" class="ref-fbtn" data-ref-mf="' + k + '" aria-pressed="false">' + E(l) + '</button>' for k, l in CATS) + '</div>\n'
    blocks = []
    for k, l in CATS:
        rows = '\n'.join('<tr><th scope="row">' + E(u) + '</th><td>' + E(a) + '</td><td>' + ' · '.join(link(r, r + ' — ' + lb) for r, lb in refs) + '</td></tr>' for c, u, a, v, refs in MEASURES if c == k)
        blocks.append('<div class="ref-block" data-ref-mcat="' + k + '"><h4 class="ref-h4">' + E(l) + '</h4><div class="ref-scroll a11y-scroll" tabindex="0" role="region" aria-label="' + E(l) + ' table"><table class="ref-table ref-mt"><thead><tr><th scope="col">Unit</th><th scope="col">Approximate equivalent</th><th scope="col">Notable passages (NLT)</th></tr></thead><tbody>\n' + rows + '\n</tbody></table></div></div>\n')
    opts = ''.join('<optgroup label="' + E(l) + '">' + ''.join('<option value="' + str(i) + '">' + E(u) + '</option>' for i, (c, u, a, v, r) in enumerate(MEASURES) if c == k) + '</optgroup>' for k, l in CATS)
    conv = ('<div class="ref-conv mt-4" role="group" aria-labelledby="refConvH"><h4 id="refConvH" class="ref-h4">Quick Converter</h4>'
        '<div class="ref-conv-row"><label for="refConvQty">Quantity</label><input id="refConvQty" type="number" inputmode="decimal" min="0" step="any" value="1"></div>'
        '<div class="ref-conv-row"><label for="refConvUnit">Biblical unit</label><select id="refConvUnit">' + opts + '</select></div>'
        '<output id="refConvOut" class="ref-conv-out" for="refConvQty refConvUnit" aria-live="polite"></output>'
        '<p class="ref-note">Approximate: ancient standards varied by region and era. Wages assume a laborer earned about one denarius a day and worked about 300 days a year.</p></div>\n')
    return ('<div id="refMeasures" class="ref-sec rounded-2xl border border-stone-200 bg-white p-5 shadow-sm" tabindex="-1" role="region" aria-labelledby="refMeasuresH">\n'
        '<p class="text-xs font-semibold uppercase tracking-wider text-amber-800">Reference · Old &amp; New Testament</p>\n'
        '<h3 id="refMeasuresH" class="font-serif-display mt-1 text-xl font-semibold text-stone-900">Biblical Weights, Measures &amp; Money</h3>\n'
        '<p class="mt-1 max-w-3xl text-sm text-stone-600">Modern equivalents are <strong>scholarly approximations</strong>: cubits, ephahs, shekels and coins varied by region and period (for example the common and the royal cubit). Money is shown in days of a laborer’s wage, which is how the Gospels’ numbers make sense.</p>\n'
        + cats + conv + ''.join(blocks) + '</div>\n')
CONV = [{'c': c, 'u': u, 'v': v} for c, u, a, v, r in MEASURES]
def sai_docs():
    d = []
    for grp, rows, lab in (('united', UNITED, 'United Monarchy'), ('israel', ISRAEL, 'Israel (North)'), ('judah', JUDAH, 'Judah (South)')):
        for r in rows:
            d.append({'t': r[0] + ' (' + lab + ', ' + r[1] + ' BCE)', 'x': 'Kings & Prophets chart. ' + lab + ': ' + r[0] + ', reigned about ' + r[1] + ' BCE. Scripture’s evaluation: ' + EVAL[r[2]][0] + '. Prophets of the day: ' + (', '.join(r[3]) or 'none named') + '.' + ((' ' + r[5]) if len(r) > 5 else ''), 'r': [x.replace('-', '–') for x in r[4]], 's': 'refKings'})
    for n, role, dt, note, refs in EXILE:
        d.append({'t': n + ' (Exile & Return, ' + dt + ' BCE)', 'x': 'Kings & Prophets chart. Exile & Return: ' + n + ', ' + role + ', ' + dt + ' BCE. ' + note, 'r': [x.replace('-', '–') for x in refs], 's': 'refKings'})
    d.append({'t': 'Why reign dates differ (Thiele vs. Albright)', 'x': 'Kings & Prophets chart. Reign dates vary across chronologists because of accession vs. non-accession reckoning and co-regencies; Thiele dates the division of the kingdom about 931/930 BCE, Albright about 922 BCE.', 'r': [], 's': 'refKings'})
    for c, u, a, v, refs in MEASURES:
        d.append({'t': u + ' (' + dict(CATS)[c] + ')', 'x': 'Weights, Measures & Money: ' + u + ' is ' + a + ' (a scholarly approximation). ' + '; '.join(r + ': ' + lb for r, lb in refs) + '.', 'r': [r for r, _ in refs], 's': 'refMeasures'})
    return d
CHIPS = ['Compare the prophets of Israel vs. Judah', 'Explain the talent vs. denarius in Matthew 18', 'How do the divided kingdom dates line up?', 'How big was a cubit in Noah’s ark?']
CSS = r'''    /* 5. Reference hub (tools/reference_hub.py) */
    .ref-pills, .ref-filter, .ref-eras, .ref-chips { display: flex; flex-wrap: wrap; gap: 0.5rem; }
    .ref-pill, .ref-fbtn, .ref-era, .ref-chip, .ref-xref { display: inline-flex; align-items: center; min-height: 36px; padding: 0.35rem 0.85rem; border-radius: 9999px; border: 1px solid #78716c; background: #fff; color: #1c1917; font-size: 0.8125rem; font-weight: 600; line-height: 1.2; cursor: pointer; text-align: left; }
    .ref-pill:hover, .ref-fbtn:hover, .ref-era:hover, .ref-chip:hover, .ref-xref:hover { background: #f5f5f4; }
    .ref-pill { border-color: #c26a08; background: #fff7ed; }
    .ref-fbtn[aria-pressed="true"] { background: #1c1917; border-color: #1c1917; color: #fff; }
    .ref-era { border-color: #b45309; color: #78350f; background: #fffbeb; min-height: 32px; }
    .ref-chip { border-color: #4338ca; color: #312e81; background: #eef2ff; font-weight: 500; }
    .ref-xrefs { display: flex; flex-wrap: wrap; gap: 0.5rem; margin-top: 1rem; align-items: center; }
    .ref-xrefs-l { font-size: 0.75rem; font-weight: 600; color: #57534e; text-transform: uppercase; letter-spacing: 0.05em; }
    .ref-xref { min-height: 32px; border-color: #b45309; color: #78350f; background: #fffbeb; font-size: 0.75rem; }
    .ref-sec { scroll-margin-top: 150px; }
    .ref-sec:focus { outline: none; }
    .ref-h4 { margin-top: 1rem; font-size: 0.8125rem; font-weight: 700; color: #292524; text-transform: uppercase; letter-spacing: 0.04em; }
    .ref-scroll { position: relative; overflow-x: auto; margin-top: 0.5rem; border: 1px solid #e7e5e4; border-radius: 0.75rem; }
    .ref-table { width: 100%; min-width: 600px; border-collapse: collapse; font-size: 0.8125rem; color: #292524; }
    .ref-table.ref-mt { min-width: 480px; }
    .ref-table th, .ref-table td { padding: 0.45rem 0.6rem; border-top: 1px solid #e7e5e4; text-align: left; vertical-align: top; }
    .ref-table thead th { border-top: 0; background: #f5f5f4; font-size: 0.75rem; color: #44403c; }
    .ref-table tbody th { font-weight: 600; }
    .ref-n, .ref-none { color: #57534e; }
    .ref-note { display: block; font-size: 0.75rem; font-weight: 400; color: #57534e; }
    .ref-sl { display: inline-block; min-height: 24px; line-height: 24px; color: #92400e; text-decoration: underline; text-underline-offset: 2px; }
    .ref-ev { display: inline-block; white-space: nowrap; padding: 0.1rem 0.5rem; border-radius: 9999px; font-size: 0.72rem; font-weight: 700; }
    .ref-ev-right { background: #d1fae5; color: #064e3b; } .ref-ev-evil { background: #fee2e2; color: #7f1d1d; } .ref-ev-mixed { background: #fef3c7; color: #78350f; } .ref-ev-none { background: #e7e5e4; color: #292524; }
    .ref-split { display: grid; gap: 0 1rem; }
    .ref-split > *, .ref-sec, .ref-block, #view-glossary .grid > * { min-width: 0; }
    .ref-conv-row label { flex: 0 0 auto; }
    .ref-callout { border: 1px solid #fde68a; background: #fffbeb; color: #451a03; border-radius: 0.75rem; padding: 0.85rem 1rem; font-size: 0.8125rem; line-height: 1.55; }
    .ref-conv { border: 1px solid #d6d3d1; background: #fafaf9; border-radius: 0.75rem; padding: 0.85rem 1rem; display: grid; grid-template-columns: minmax(0, 1fr); gap: 0.5rem; }
    .ref-conv .ref-h4 { margin-top: 0; }
    .ref-conv-row { display: flex; flex-wrap: wrap; gap: 0.5rem; align-items: center; }
    .ref-conv-row label { min-width: 6.5rem; font-size: 0.8125rem; font-weight: 600; color: #292524; }
    .ref-conv-row input, .ref-conv-row select { flex: 1 1 10rem; width: 100%; min-width: 0; max-width: 100%; min-height: 40px; box-sizing: border-box; padding: 0.35rem 0.6rem; border: 1px solid #78716c; border-radius: 0.5rem; background: #fff; color: #1c1917; font-size: 0.9rem; }
    .ref-conv-out { display: block; font-size: 0.95rem; font-weight: 700; color: #1c1917; }
    .ref-hidden { display: none !important; }
'''
JS = r'''    // ---- 5. Reference hub (tools/reference_hub.py)
    const REF_CONV = __CONV__;
    const REF_DOCS = __DOCS__;
    function refSaiDocs() { return REF_DOCS.map((d) => ({ kind: d.s === 'refKings' ? 'Reference: Kings & Prophets' : 'Reference: Weights & Measures', w: 1.1, title: d.t, text: d.x, tags: 'reference ' + (d.s === 'refKings' ? 'king kings prophet prophets reign divided kingdom israel judah' : 'weights measures money unit coin'), refs: d.r, jump: { tab: 'ref', sec: d.s } })); }
    function refScrollTo(id) {
      const el = document.getElementById(id); if (!el) return;
      const bar = document.querySelector('.tts-tabbar') || document.querySelector('header.sticky');
      const pos = bar ? getComputedStyle(bar).position : '';
      const barH = (pos === 'sticky' || pos === 'fixed') ? bar.offsetHeight : 0;
      window.scrollTo({ top: Math.max(0, el.getBoundingClientRect().top + window.pageYOffset - barH - 12), behavior: ttsMotion() });
      el.focus({ preventScroll: true });
    }
    function refJump(id) {
      if (state.activeTab !== 'glossary') { state.activeTab = 'glossary'; saveState(); renderTabs(); }
      setTimeout(() => refScrollTo(id), 60);
    }
    function refAsk(q) {
      goToTab('seminar');
      setTimeout(() => {
        const t = document.getElementById('saiQuestion'), sec = document.getElementById('studyAiSection');
        if (!t) return;
        t.value = q;
        if (typeof saiUpdateLaunchers === 'function') saiUpdateLaunchers();
        const sb = document.getElementById('saiSearchBtn'); if (sb) sb.click();
        if (sec) { const bar = document.querySelector('.tts-tabbar'); const h = bar ? bar.offsetHeight : 0; window.scrollTo({ top: Math.max(0, sec.getBoundingClientRect().top + window.pageYOffset - h - 12), behavior: ttsMotion() }); }
        t.focus({ preventScroll: true });
      }, 80);
    }
    function refXrefHtml(era) {
      const k = ['era-3', 'era-4', 'era-5'].includes(era.id), w = ['era-1', 'era-3', 'era-4', 'era-5', 'era-6'].includes(era.id);
      if (!k && !w) return '';
      return '<div class="ref-xrefs"><span class="ref-xrefs-l">5. Reference</span>' + (k ? '<button type="button" class="ref-xref" data-ref-jump="refKings">Kings &amp; Prophets chart →</button>' : '') +
        (w ? '<button type="button" class="ref-xref" data-ref-jump="refMeasures">Weights, Measures &amp; Money →</button>' : '') + '</div>';
    }
    function refFmt(n) { return n >= 100 ? Math.round(n).toLocaleString('en-US') : n >= 10 ? (Math.round(n * 10) / 10).toLocaleString('en-US') : String(Math.round(n * 100) / 100); }
    function refConvert() {
      const out = document.getElementById('refConvOut'); if (!out) return;
      const q = parseFloat(document.getElementById('refConvQty').value); const u = REF_CONV[Number(document.getElementById('refConvUnit').value)];
      if (!u || !isFinite(q) || q < 0) { out.textContent = 'Enter a quantity of 0 or more.'; return; }
      const v = q * u.v; let r = '';
      if (u.c === 'length') { const inch = v / 2.54; const us = inch >= 5280 * 12 ? refFmt(inch / 63360) + ' miles' : inch >= 36 ? refFmt(inch / 12) + ' feet' : refFmt(inch) + ' inches'; r = us + ' (' + (v >= 100000 ? refFmt(v / 100000) + ' km' : v >= 100 ? refFmt(v / 100) + ' m' : refFmt(v) + ' cm') + ')'; }
      else if (u.c === 'volume') { const qt = v / 0.946; const dry = /dry/i.test(u.u); const us = dry ? (v >= 35.24 ? refFmt(v / 35.24) + ' bushels' : refFmt(v / 1.101) + ' dry quarts') : (qt >= 4 ? refFmt(v / 3.785) + ' gallons' : refFmt(qt) + ' quarts'); r = us + ' (' + refFmt(v) + ' liters)'; }
      else if (u.c === 'weight') { const oz = v / 28.35; r = (oz >= 16 ? refFmt(oz / 16) + ' pounds' : refFmt(oz) + ' ounces') + ' (' + (v >= 1000 ? refFmt(v / 1000) + ' kg' : refFmt(v) + ' g') + ')'; }
      else { r = refFmt(v) + ' denarii, about ' + (v >= 300 ? refFmt(v) + ' days’ wages (about ' + refFmt(v / 300) + ' years)' : v >= 1 ? refFmt(v) + ' days’ wages' : refFmt(v * 12 * 60) + ' minutes of a 12-hour workday'); }
      out.textContent = refFmt(q) + ' × ' + u.u + ' ≈ ' + r;
    }
    function initReferenceHub() {
      const root = document.getElementById('view-glossary'); if (!root) return;
      const au = document.getElementById('ttsAuReference');
      if (au && typeof audioSecListenHtml === 'function') au.innerHTML = audioSecListenHtml('reference', 'overview', 'Listen to the Reference overview');
      document.addEventListener('click', (ev) => {
        const j = ev.target.closest('[data-ref-jump]'); if (j) { ev.preventDefault(); refJump(j.dataset.refJump); return; }
        const e = ev.target.closest('[data-ref-era]'); if (e && typeof eraNavGo === 'function') { state.activeTab = 'timeline'; saveState(); renderTabs(); eraNavGo(e.dataset.refEra); return; }
        const a = ev.target.closest('[data-ref-ask]'); if (a) { refAsk(a.dataset.refAsk); }
      });
      const kStatus = document.getElementById('refKingsStatus');
      root.querySelectorAll('[data-ref-kf]').forEach((b) => b.addEventListener('click', () => {
        const f = b.dataset.refKf;
        root.querySelectorAll('[data-ref-kf]').forEach((x) => x.setAttribute('aria-pressed', x === b ? 'true' : 'false'));
        root.querySelectorAll('#refKings .ref-block').forEach((blk) => blk.classList.toggle('ref-hidden', f !== 'all' && blk.dataset.refGrp !== f));
        const n = root.querySelectorAll('#refKings .ref-block:not(.ref-hidden) tbody tr').length;
        if (kStatus) kStatus.textContent = 'Showing ' + b.textContent.trim() + ': ' + n + ' rows.';
      }));
      root.querySelectorAll('[data-ref-mf]').forEach((b) => b.addEventListener('click', () => {
        const f = b.dataset.refMf;
        root.querySelectorAll('[data-ref-mf]').forEach((x) => x.setAttribute('aria-pressed', x === b ? 'true' : 'false'));
        root.querySelectorAll('[data-ref-mcat]').forEach((blk) => blk.classList.toggle('ref-hidden', f !== 'all' && blk.dataset.refMcat !== f));
      }));
      ['refConvQty', 'refConvUnit'].forEach((id) => { const el = document.getElementById(id); if (el) { el.addEventListener('input', refConvert); el.addEventListener('change', refConvert); } });
      const cu = document.getElementById('refConvUnit'); if (cu) cu.value = String(REF_CONV.findIndex((u) => u.u === 'Cubit'));
      refConvert();
    }
'''
def js():
    return JS.replace('__CONV__', json.dumps(CONV, ensure_ascii=False)).replace('__DOCS__', json.dumps(sai_docs(), ensure_ascii=False))
def header_html():
    pills = [('glossaryCard', 'Glossary'), ('mapsCard', 'Maps &amp; Places'), ('refKings', 'Kings &amp; Prophets'), ('refMeasures', 'Weights &amp; Measures')]
    return ('      <div class="rounded-2xl border border-stone-200 bg-white p-5 shadow-sm">\n'
        '        <p class="text-xs font-semibold uppercase tracking-wider text-sky-800">Reference · Look Things Up as You Read</p>\n'
        '        <h2 class="font-serif-display mt-1 text-2xl font-semibold text-stone-900">Reference</h2>\n'
        '        <div class="tts-au-listen-row" id="ttsAuReference"></div>\n'
        '        <p class="mt-1 max-w-3xl text-sm text-stone-600">\n'
        '          Your study desk: plain-language definitions, free map and place resources, a Kings &amp; Prophets chart for Eras 3–5, and biblical weights, measures and money with modern equivalents. Keep this tab handy while you work through the eras, then return to your reading.\n'
        '        </p>\n'
        '        <nav class="ref-pills mt-3" aria-label="Jump to a Reference section">' + ''.join('<button type="button" class="ref-pill" data-ref-jump="' + i + '">' + l + '</button>' for i, l in pills) + '</nav>\n'
        '        <div class="mt-4 rounded-xl border border-indigo-200 bg-indigo-50 p-3">\n'
        '          <p class="text-xs font-semibold text-indigo-950">Ask the Study Guide AI (opens 3. Seminar Tutor with your question filled in)</p>\n'
        '          <div class="ref-chips mt-2" role="group" aria-label="Ask the Study Guide AI">' + ''.join('<button type="button" class="ref-chip" data-ref-ask="' + E(q) + '">' + E(q) + '</button>' for q in CHIPS) + '</div>\n'
        '        </div>\n'
        '        <button type="button" data-goto-tab="timeline" class="guide-jump-btn mt-3 rounded-lg border border-stone-300 bg-stone-50 px-3 py-2 text-xs font-semibold text-stone-800 transition hover:bg-stone-100">Back to 1. Timeline &amp; Reading Plan →</button>\n'
        '      </div>\n')
def apply(s):
    def rep(old, new, count=1):
        nonlocal s
        assert s.count(old) == count, ('reference_hub', old[:90], s.count(old))
        s = s.replace(old, new)
    rep('          5. Glossary &amp; Maps\n', '          5. Reference\n')
    a = s.index('    <section id="view-glossary"'); a = s.index('      <div class="rounded-2xl border border-stone-200 bg-white p-5 shadow-sm">\n', a)
    b = s.index('      </div>\n\n', a) + len('      </div>\n\n')
    assert 'Glossary &amp; Maps</h2>' in s[a:b]
    s = s[:a] + header_html() + '\n' + s[b:]
    rep('<div class="rounded-2xl border border-stone-200 bg-white p-6 shadow-sm lg:col-span-8">\n          <h3 class="font-serif-display text-xl font-semibold text-stone-900">Glossary</h3>',
        '<div id="glossaryCard" tabindex="-1" class="ref-sec rounded-2xl border border-stone-200 bg-white p-6 shadow-sm lg:col-span-8">\n          <h3 class="font-serif-display text-xl font-semibold text-stone-900">Glossary</h3>')
    m = s.index('<ul id="mapLinks"'); j = s.rindex('<div class="', 0, m); j = s.rindex('<div class="', 0, j) if '<h3' not in s[j:m] else j
    tag = s[j:s.index('>', j) + 1]
    assert s.count(tag) >= 1 and 'Maps' in s[j:m], tag
    s = s[:j] + tag.replace('<div class="', '<div id="mapsCard" tabindex="-1" class="ref-sec ', 1) + s[j + len(tag):]
    rep('          <dl id="glossaryList" class="mt-3 grid gap-3 sm:grid-cols-2"></dl>\n',
        '          <dl id="glossaryList" class="mt-3 grid gap-3 sm:grid-cols-2"></dl>\n          <p class="mt-4 flex flex-wrap items-center gap-2 text-xs text-stone-600">See also: <button type="button" class="ref-xref" data-ref-jump="refKings">Kings &amp; Prophets →</button><button type="button" class="ref-xref" data-ref-jump="refMeasures">Weights, Measures &amp; Money →</button></p>\n')
    rep('          <ul id="mapLinks" class="mt-3 space-y-2.5"></ul>\n        </div>\n      </div>\n    </section>',
        '          <ul id="mapLinks" class="mt-3 space-y-2.5"></ul>\n          <p class="mt-4 flex flex-wrap items-center gap-2 text-xs text-stone-600">Placing a king or prophet? <button type="button" class="ref-xref" data-ref-jump="refKings">Kings &amp; Prophets →</button></p>\n        </div>\n      </div>\n'
        + kings_html() + measures_html() + '    </section>')
    rep('    function renderEraExtras(era) {\n', '    function renderEraExtras(era) { return refXrefHtml(era) + renderEraExtras0(era); }\n    function renderEraExtras0(era) {\n')
    rep('      <!-- Recommended 4-Step Study Routine -->',
        '      <!-- 5. Reference (tools/reference_hub.py) -->\n      <div class="rounded-2xl border border-stone-200 bg-white p-5 shadow-sm">\n'
        '        <span class="inline-flex rounded-md bg-sky-100 px-2.5 py-0.5 text-xs font-semibold text-sky-900">Tab 5</span>\n'
        '        <h3 class="font-serif-display mt-2 text-xl font-semibold text-stone-900">Reference</h3>\n'
        '        <p class="mt-2 text-sm leading-relaxed text-stone-600">Your lookup desk alongside Tabs 1–4: the <strong>Glossary</strong>, <strong>Maps &amp; Places</strong>, a <strong>Kings &amp; Prophets</strong> chart (Eras 3–5, with approximate dates, Scripture’s evaluation of each reign, and the prophets of the day), and <strong>Weights, Measures &amp; Money</strong> with a quick converter. Era cards in Tab 1 link straight to it, and its quick-ask chips open the Study Guide AI in Tab 3.</p>\n'
        '        <div class="ref-xrefs"><button type="button" class="ref-xref" data-ref-jump="refKings">Kings &amp; Prophets chart →</button><button type="button" class="ref-xref" data-ref-jump="refMeasures">Weights, Measures &amp; Money →</button><button type="button" class="ref-xref" data-ref-jump="glossaryCard">Glossary →</button></div>\n'
        '      </div>\n\n      <!-- Recommended 4-Step Study Routine -->')
    rep('      return docs;\n    }\n    function saiSearch(q, limit) {', "      if (typeof refSaiDocs === 'function') refSaiDocs().forEach((d) => docs.push(d));\n      return docs;\n    }\n    function saiSearch(q, limit) {")
    rep("      } else if (j.tab === 'start') {\n        goToTab('start');\n      }", "      } else if (j.tab === 'start') {\n        goToTab('start');\n      } else if (j.tab === 'ref') {\n        refJump(j.sec);\n      }")
    rep("        'Context: canon setting ' + c.canon + (c.era ? '; era ' + c.era : '') + (c.block ? '; reading block ' + c.block : '') + '.',",
        "        'Context: canon setting ' + c.canon + (c.era ? '; era ' + c.era : '') + (c.block ? '; reading block ' + c.block : '') + '. The site also has a 5. Reference tab (Glossary, Maps & Places, a Kings & Prophets chart of the united and divided kingdoms and the exile, and Biblical Weights, Measures & Money); its dates and measures are approximate.',")
    focus = '        ' + BT + 'Focus: ' + DL + '{focus}' + BT + ',\n'
    rep(focus, focus + "        ['era-3', 'era-4', 'era-5'].includes(era.id) ? 'Companion on the study site: its 5. Reference tab has a Kings & Prophets chart (approximate reign dates, Scripture’s evaluation of each reign, the prophets of the day) and Biblical Weights, Measures & Money. Reign dates vary slightly among chronologists (accession vs. non-accession reckoning, co-regencies), so treat dates as approximate.' : 'Companion on the study site: its 5. Reference tab has a Glossary, Maps & Places, and Biblical Weights, Measures & Money (approximate modern equivalents).',\n")
    i = s.rindex('    canonInit();\n')
    s = s[:i] + js() + '    initReferenceHub();\n' + s[i:]
    rep('  </style>\n</head>', CSS + '  </style>\n</head>')
    return s
