"""Fetch-and-match check for tradition and background statements.
Every 'trad' or 'bg' item carries extra['ex'], a verbatim excerpt from the source at extra['src']['url'].
The source is fetched (cached locally, never committed) and the excerpt must be found in it after
normalizing whitespace, quotes, and case. '…' in an excerpt splits it into pieces that must appear in order."""
import os, re, json, html, subprocess, hashlib, urllib.parse
CACHE = os.environ.get('CTS_SRC_CACHE', '/workspace/cts-eras/work/srccache/')
CCC_DIR = '/workspace/cts-eras/work/ccc/'
UA = 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124 Safari/537.36'
os.makedirs(CACHE, exist_ok=True)
def _curl(url, ua=True):
    args = ['curl', '-sL', '--max-time', '40'] + (['-A', UA] if ua else []) + [url]
    return subprocess.run(args, capture_output=True).stdout.decode('utf-8', 'replace')
def _strip(s):
    s = re.sub(r'(?is)<(script|style)[^>]*>.*?</\1>', ' ', s)
    return re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', s)))
def _flat(x):
    if isinstance(x, list): return ' '.join(_flat(i) for i in x)
    return str(x or '')
def fetch(url):
    fn = CACHE + hashlib.sha1(url.encode()).hexdigest()[:16] + '.txt'
    if os.path.exists(fn) and os.path.getsize(fn) > 200: return open(fn, encoding='utf-8').read()
    m = re.match(r'https://www\.vatican\.va/archive/ENG0015/__P(\w+)\.HTM', url)
    if m and os.path.exists(CCC_DIR + f'P{m.group(1)}.txt'):
        t = open(CCC_DIR + f'P{m.group(1)}.txt').read()
    elif url.startswith('https://www.sefaria.org/'):
        ref = url.split('sefaria.org/')[1].split('?')[0]
        j = json.loads(_curl('https://www.sefaria.org/api/texts/' + ref + '?context=0&commentary=0', ua=False))
        t = _strip(_flat(j.get('text')) + ' ' + _flat(j.get('he')))
    else:
        t = _strip(_curl(url))
    open(fn, 'w', encoding='utf-8').write(t)
    return t
def norm(s):
    s = html.unescape(s).replace('’', "'").replace('‘', "'").replace('“', '"').replace('”', '"').replace('—', '-').replace('–', '-')
    s = re.sub(r'[\"\'\[\]\(\)]', '', s)
    return re.sub(r'\s+', ' ', s).strip().lower()
def check(excerpt, url):
    t = norm(fetch(url)); pos = 0
    for piece in [p.strip(' .,;:') for p in re.split(r'…|\.\.\.', excerpt)]:
        if not piece: continue
        i = t.find(norm(piece), pos)
        if i < 0: return False, piece
        pos = i + len(norm(piece))
    return True, ''
def ccc_url(par):
    idx = json.load(open(CCC_DIR + 'para_index.json'))
    return f"https://www.vatican.va/archive/ENG0015/__P{idx[str(par)]}.HTM"
