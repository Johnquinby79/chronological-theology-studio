"""Fetch ONLY specific verses from Bible Gateway NLT for comparison (limited quotation).
Cached locally for this verification run; NLT text is never committed or published in bulk."""
import re, html, json, os, time, sys, urllib.parse, subprocess
from bs4 import BeautifulSoup
CACHE = '/workspace/theology-v3/nlt_cache/nlt_verses.json'
UA = 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/124 Safari/537.36'
ABBR = {'Genesis': 'Gen', 'Job': 'Job'}
def load():
    return json.load(open(CACHE)) if os.path.exists(CACHE) else {}
def fetch(refs):
    cache = load()
    need = [r for r in refs if r not in cache]
    for i in range(0, len(need), 10):
        chunk = need[i:i+10]
        q = ';'.join(chunk)
        url = 'https://www.biblegateway.com/passage/?search=' + urllib.parse.quote(q) + '&version=NLT'
        out = subprocess.run(['curl', '-s', '-A', UA, url], capture_output=True, text=True).stdout
        soup = BeautifulSoup(out, 'html.parser')
        for sup in soup.select('sup'): sup.decompose()
        for h in soup.select('h3, h4'): h.decompose()
        acc = {}
        for sp in soup.select('span.text'):
            cls = [c for c in sp.get('class', []) if re.match(r'^\d?[A-Za-z]+-\d+-\d+$', c)]
            if not cls: continue
            if sp.find_parent('span', class_='text'): continue
            acc.setdefault(cls[0], []).append(sp.get_text(' ', strip=True))
        for r in chunk:
            m = re.match(r'^(.+?) (\d+):(\d+)$', r)
            key = f"{ABBR[m.group(1)]}-{m.group(2)}-{m.group(3)}"
            cache[r] = re.sub(r'\s+', ' ', ' '.join(acc.get(key, []))).replace(' ,', ',').replace(' .', '.').strip()
        json.dump(cache, open(CACHE, 'w'), indent=1, ensure_ascii=False)
        time.sleep(2)
    return {r: cache[r] for r in refs}
if __name__ == '__main__':
    print(json.dumps(fetch(sys.argv[1:]), indent=1, ensure_ascii=False))
