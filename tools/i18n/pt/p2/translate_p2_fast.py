#!/usr/bin/env python3
# Parallel 3-model Brazilian Portuguese translator for tools/i18n/pt/p2/strings.json.
# Runs openai/gpt-oss-120b (6500 chars), openai/gpt-oss-20b (6500 chars), and qwen/qwen3.8-27b (2400 chars)
# concurrently, each respecting its own TPM/RPM rate limit, saving after every batch.
import json, os, sys, threading, time, urllib.request, urllib.error

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(HERE))))
ES_P2 = os.path.join(REPO, 'tools', 'i18n', 'es', 'p2')
sys.path.insert(0, os.path.join(REPO, 'tools'))
sys.path.insert(0, ES_P2)
from spec import SPEC, extract

CAT_PATH = os.path.join(HERE, 'strings.json')
LOCK = threading.Lock()

RULES = """You translate a free, non-denominational, chronological Bible study website (Theology Timeline Studio) from English into warm, natural, idiomatic Brazilian Portuguese.
Return ONLY a JSON object with exactly the same keys as the input; each value is the Brazilian Portuguese translation of that input value.
Rules:
- Address the reader naturally with "você". Clear, plain, warm Brazilian Portuguese.
- Descriptive and balanced across traditions (Protestant, Catholic, Eastern Orthodox, Ethiopian Orthodox, Jewish); never add opinions.
- Keep the meaning precise: do not add, drop, or soften claims.
- STRICT PUNCTUATION RULE: NEVER use em dashes (—) or en dashes (–) as sentence dashes! Replace any sentence dash with a comma, colon, parentheses, or period. En dashes (–) are ONLY permitted inside numeric ranges like "Gênesis 1:26–31" or "2000–1500 a.e.c.".
- Bible book names: Gênesis, Êxodo, Levítico, Números, Deuteronômio, Josué, Juízes, Rute, 1–2 Samuel, 1–2 Reis, 1–2 Crônicas, Esdras, Neemias, Ester, Jó, Salmos (singular: Salmo), Provérbios, Eclesiastes, Cantares, Isaías, Jeremias, Lamentações, Ezequiel, Daniel, Oseias, Joel, Amós, Obadias, Jonas, Miqueias, Naum, Habacuque, Sofonias, Ageu, Zacarias, Malaquias, Mateus, Marcos, Lucas, João, Atos, Romanos, 1–2 Coríntios, Gálatas, Efésios, Filipenses, Colossenses, 1–2 Tessalonicenses, 1–2 Timóteo, Tito, Filemom, Hebreus, Tiago, 1–2 Pedro, 1–3 João, Judas, Apocalipse, Tobias, Judite, 1–4 Macabeus, Sabedoria, Eclesiástico (Sirácida), Baruque, 1–2 Enoque. Keep chapter:verse numbers exact.
- Names: Moisés, Abraão/Abrão, Isaque, Jacó, José, Davi, Salomão, Elias, Eliseu, Jesus, Paulo, Pedro, João Batista, Maria. "the LORD" -> "o SENHOR"; "LORD God" -> "SENHOR Deus".
- Terms: covenant = aliança; tabernacle = tabernáculo; Tent of Meeting = Tenda do Encontro; temple = templo; Second Temple = Segundo Templo; exile = exílio; kingdom = reino; Messiah = Messias; image-bearers = portadores da imagem; Red Thread(s) = Fio(s) Vermelho(s); Key Word Studies = Estudos de Palavras-Chave; Go Deeper = Aprofunde-se; Tradition Perspectives = Perspectivas das Tradições; Seminar Module = Módulo de Seminário; deuterocanonical = deuterocanônico; extra-canonical = extracanônico; canon = cânon; Protestant = protestante; Catholic = católica/católico; Eastern Orthodox = ortodoxa oriental; Orthodox = ortodoxa; Jewish = judaica; Ethiopian = etíope; Church Fathers = Pais da Igreja; Catechism of the Catholic Church = Catecismo da Igreja Católica.
- Dates: BCE -> a.e.c., CE -> e.c.
- Keep EXACTLY as written: Hebrew and Greek script, transliterations, Strong's numbers (H1234, G5678; write "Strong" for "Strong's"), translation abbreviations (KJV, ASV, YLT, BSB, NLT, WEB, NRSVUE, LXX, MT), URLs, HTML tags, and symbols ·, §, →, ↗, ~.
- Never write "sem anúncios", "grátis para sempre", "gratuito para sempre", "no ads", or "free forever"."""

def sanitize_dashes(t):
    t = t.replace(' — ', ', ').replace('— ', ', ').replace(' —', ', ').replace('—', ', ')
    t = t.replace(' – ', ', ').replace(' –', ', ').replace('– ', ', ')
    return t

cat = json.load(open(CAT_PATH, encoding='utf-8')) if os.path.exists(CAT_PATH) else {}
page = open(os.path.join(REPO, 'preview', 'index.html'), encoding='utf-8').read()
queue = []
seen = set()
for name in SPEC:
    for en in extract(page, name):
        if en not in seen and (en not in cat or not str(cat[en]).strip()):
            seen.add(en); queue.append(en)
total_missing = len(queue)
print(f'Starting parallel PT p2 translation: {total_missing} missing ({sum(map(len, queue))} chars)', flush=True)

def take_batch(max_chars, max_items=75):
    with LOCK:
        if not queue: return {}
        batch, size = {}, 0
        while queue and (size + len(queue[0]) < max_chars or not batch) and len(batch) < max_items:
            en = queue.pop(0)
            batch[str(len(batch) + 1)] = en
            size += len(en)
        return batch

def return_batch(items):
    with LOCK:
        for en in reversed(items):
            queue.insert(0, en)

def save_results(pairs):
    with LOCK:
        for en, pt in pairs:
            cat[en] = pt
        json.dump(cat, open(CAT_PATH, 'w', encoding='utf-8'), ensure_ascii=False, indent=0, sort_keys=True)
        return len(cat), len(queue)

def worker(model, max_chars, tpm_cap):
    while True:
        batch = take_batch(max_chars)
        if not batch:
            print(f'[{model}] queue empty, done!', flush=True)
            return
        body = {
            'model': model,
            'messages': [
                {'role': 'system', 'content': RULES},
                {'role': 'user', 'content': json.dumps(batch, ensure_ascii=False)}
            ],
            'response_format': {'type': 'json_object'},
            'temperature': 0.2,
        }
        if 'gpt-oss' in model: body['reasoning_effort'] = 'low'
        elif 'qwen' in model: body['reasoning_effort'] = 'none'
        est = sum(len(v) for v in batch.values()) // 3
        body['max_tokens'] = min(7000, int(est * 1.6) + 800)
        req = urllib.request.Request(
            'https://api.groq.com/openai/v1/chat/completions',
            data=json.dumps(body).encode('utf-8'),
            headers={
                'Authorization': 'Bearer ' + os.environ['GROQ_API_KEY'],
                'Content-Type': 'application/json',
                'User-Agent': 'tts-i18n-pt/1.0',
            }
        )
        t0 = time.time()
        try:
            r = urllib.request.urlopen(req, timeout=300)
            d = json.loads(r.read())
            out = json.loads(d['choices'][0]['message']['content'])
            usage = d.get('usage', {})
            toks = usage.get('total_tokens') or 4000
            rem = r.headers.get('x-ratelimit-remaining-requests')
            lim_tok = int(r.headers.get('x-ratelimit-limit-tokens') or tpm_cap)
            pairs, missed = [], []
            for bk, en in batch.items():
                v = out.get(bk)
                if isinstance(v, str) and v.strip():
                    pairs.append((en, sanitize_dashes(v.strip())))
                else:
                    missed.append(en)
            if missed: return_batch(missed)
            done_n, left_n = save_results(pairs)
            elapsed = time.time() - t0
            print(f'[{model}] +{len(pairs)}/{len(batch)} total={done_n} left={left_n} toks={toks} rem={rem} ({elapsed:.1f}s)', flush=True)
            wait = max(0.0, (toks / max(lim_tok, 2500)) * 61.0 - elapsed)
            if wait > 0: time.sleep(wait)
        except urllib.error.HTTPError as e:
            msg = e.read().decode('utf-8', 'replace')[:250]
            return_batch(list(batch.values()))
            if e.code == 429:
                ra = float(e.headers.get('retry-after') or 25)
                print(f'[{model}] 429 wait={ra}s {msg[:120]}', flush=True)
                if ra > 600 or 'per day' in msg.lower():
                    print(f'[{model}] daily limit reached, exiting worker', flush=True)
                    return
                if 'Request too large' in msg:
                    max_chars = max(1200, int(max_chars * 0.65))
                    print(f'[{model}] shrinking max_chars to {max_chars}', flush=True)
                time.sleep(ra + 2)
            else:
                print(f'[{model}] HTTP {e.code}: {msg[:160]}', flush=True)
                time.sleep(10)
        except Exception as e:
            return_batch(list(batch.values()))
            print(f'[{model}] ERR: {repr(e)[:160]}', flush=True)
            time.sleep(10)

threads = [
    threading.Thread(target=worker, args=('openai/gpt-oss-120b', 6800, 8000)),
    threading.Thread(target=worker, args=('openai/gpt-oss-20b', 6800, 8000)),
    threading.Thread(target=worker, args=('qwen/qwen3.8-27b', 2600, 6000)),
]
for t in threads: t.start()
for t in threads: t.join()
print(f'FINISHED! cat={len(cat)}, remaining={len(queue)}', flush=True)
