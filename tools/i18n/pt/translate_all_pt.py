#!/usr/bin/env python3
# Translates all English catalogs from the Spanish mirror structure into natural Brazilian Portuguese
# using Groq (alternating openai/gpt-oss-120b and qwen/qwen3.8-27b for higher throughput and quota headroom).
# Saves progress after every batch so it is 100% resumable.
import json, os, re, sys, time, urllib.request, urllib.error

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
ES_DIR = os.path.join(REPO, 'tools', 'i18n', 'es')
sys.path.insert(0, os.path.join(REPO, 'tools'))
sys.path.insert(0, os.path.join(ES_DIR, 'p2'))

MODELS = ['openai/gpt-oss-120b', 'qwen/qwen3.8-27b']
model_next_ok = {m: 0.0 for m in MODELS}
model_dead = set()

RULES = """You translate a free, non-denominational, chronological Bible study website (Theology Timeline Studio) from English into warm, natural, idiomatic Brazilian Portuguese.
Return ONLY a JSON object with exactly the same keys as the input; each value is the Brazilian Portuguese translation of that input value.
Rules:
- Address the reader naturally with "você". Clear, plain, warm Brazilian Portuguese, written like a real person.
- Descriptive and balanced across traditions (Protestant, Catholic, Eastern Orthodox, Ethiopian Orthodox, Jewish); never add opinions or extra content.
- Keep the meaning precise: these are carefully verified statements about what the Bible text says. Do not add, drop, or soften claims.
- STRICT PUNCTUATION RULE: NEVER use em dashes (—) or en dashes (–) as sentence dashes anywhere in the Portuguese text! Replace any English sentence dash (— or –) with a comma, colon, parentheses, or period. En dashes (–) are ONLY permitted inside numeric ranges such as "Gênesis 1:26–31" or "2000–1500 a.e.c.".
- Bible book names in Brazilian Portuguese: Gênesis, Êxodo, Levítico, Números, Deuteronômio, Josué, Juízes, Rute, 1–2 Samuel, 1–2 Reis, 1–2 Crônicas, Esdras, Neemias, Ester, Jó, Salmos (singular: Salmo), Provérbios, Eclesiastes, Cantares, Isaías, Jeremias, Lamentações, Ezequiel, Daniel, Oseias, Joel, Amós, Obadias, Jonas, Miqueias, Naum, Habacuque, Sofonias, Ageu, Zacarias, Malaquias, Mateus, Marcos, Lucas, João, Atos, Romanos, 1–2 Coríntios, Gálatas, Efésios, Filipenses, Colossenses, 1–2 Tessalonicenses, 1–2 Timóteo, Tito, Filemom, Hebreus, Tiago, 1–2 Pedro, 1–3 João, Judas, Apocalipse, Tobias, Judite, Ester (grego), 1–4 Macabeus, Sabedoria, Eclesiástico (Sirácida), Baruque, Daniel (grego), 1 Esdras, Oração de Manassés, Salmo 151, 1–2 Enoque. Keep chapter:verse numbers exact.
- Names: Moisés, Abraão/Abrão, Isaque, Jacó, José, Davi, Salomão, Elias, Eliseu, Jesus, Paulo, Pedro, João Batista, Maria. "the LORD" -> "o SENHOR"; "LORD God" -> "SENHOR Deus".
- Terms: covenant = aliança; tabernacle = tabernáculo; Tent of Meeting = Tenda do Encontro; temple = templo; Second Temple = Segundo Templo; exile = exílio; kingdom = reino; Messiah = Messias; image-bearers = portadores da imagem; Red Thread(s) = Fio(s) Vermelho(s); Key Word Studies = Estudos de Palavras-Chave; Go Deeper = Aprofunde-se; Tradition Perspectives = Perspectivas das Tradições; Seminar Module = Módulo de Seminário; deuterocanonical = deuterocanônico; extra-canonical = extracanônico; canon = cânon; Protestant = protestante; Catholic = católica/católico; Eastern Orthodox = ortodoxa oriental; Orthodox = ortodoxa; Jewish = judaica; Ethiopian = etíope; Church Fathers = Pais da Igreja; Catechism of the Catholic Church = Catecismo da Igreja Católica.
- Dates: BCE -> a.e.c., CE -> e.c., "c." / "~" stay as written.
- Keep EXACTLY as written: Hebrew and Greek script, transliterations (tselem, berit, karat, logos...), Strong's numbers (H1234, G5678; write "Strong" for "Strong's"), translation abbreviations (KJV, ASV, YLT, BSB, NLT, WEB, NRSVUE, LXX, MT, BLIVRE, BPM, NVT), URLs, HTML tags, entities (&amp;, &rarr;), and symbols such as ·, §, →, ↗, ~.
- When an English Bible translation's wording is quoted (e.g. KJV renders it “image”), keep the quoted English word(s) in English inside quotes and you may add a short Portuguese gloss in parentheses.
- If a source string mentions BSB/WEB/NLT as the site's reader translation for the English page in static UI/credits text, adapt cleanly to Portuguese context where appropriate, or keep exact when comparing English translations.
- NEVER write "sem anúncios", "grátis para sempre", "gratuito para sempre", "no ads", or "free forever"."""

def sanitize_dashes(t):
    # Remove any sentence em dashes or spaced en dashes
    t = t.replace(' — ', ', ').replace('— ', ', ').replace(' —', ', ').replace('—', ', ')
    t = t.replace(' – ', ', ').replace(' –', ', ').replace('– ', ', ')
    return t

def pick_model():
    avail = [m for m in MODELS if m not in model_dead]
    if not avail:
        raise SystemExit('All Groq models exhausted!')
    avail.sort(key=lambda m: model_next_ok[m])
    m = avail[0]
    wait = model_next_ok[m] - time.time()
    if wait > 0:
        time.sleep(wait)
    return m

def call_groq(batch):
    for attempt in range(12):
        model = pick_model()
        body = {
            'model': model,
            'messages': [
                {'role': 'system', 'content': RULES},
                {'role': 'user', 'content': json.dumps(batch, ensure_ascii=False)}
            ],
            'response_format': {'type': 'json_object'},
            'temperature': 0.2,
        }
        if 'gpt-oss' in model:
            body['reasoning_effort'] = 'low'
        elif 'qwen' in model:
            body['reasoning_effort'] = 'none'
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
            toks = usage.get('total_tokens') or 5000
            rem_req = r.headers.get('x-ratelimit-remaining-requests')
            # Pace per model based on 8000 TPM (or faster if qwen has higher limit)
            lim_tok = int(r.headers.get('x-ratelimit-limit-tokens') or 8000)
            pace = max(1.0, (toks / max(lim_tok, 4000)) * 60.0)
            model_next_ok[model] = t0 + pace
            return out, model, toks, rem_req
        except urllib.error.HTTPError as e:
            msg = e.read().decode('utf-8', 'replace')[:300]
            if e.code == 429:
                ra = float(e.headers.get('retry-after') or 25)
                print(f'[{model}] 429 wait={ra}s {msg[:120]}', flush=True)
                if ra > 600 or 'tokens per day' in msg.lower() or 'requests per day' in msg.lower():
                    model_dead.add(model)
                    print(f'[{model}] daily limit reached, switching model', flush=True)
                    continue
                model_next_ok[model] = time.time() + ra + 1.5
                continue
            print(f'[{model}] HTTP {e.code}: {msg[:180]}', flush=True)
            model_next_ok[model] = time.time() + 10
        except Exception as e:
            print(f'[{model}] ERR: {repr(e)[:180]}', flush=True)
            model_next_ok[model] = time.time() + 10
    return None, None, 0, None

def translate_dict_items(keys_to_translate, target_dict, save_fn, label, batch_chars=4500):
    missing = [k for k in keys_to_translate if k not in target_dict or not str(target_dict[k]).strip()]
    print(f'=== {label}: {len(missing)} missing / {len(keys_to_translate)} total ({sum(map(len, missing))} chars) ===', flush=True)
    i = 0
    while i < len(missing):
        batch, size = {}, 0
        while i < len(missing) and (size + len(missing[i]) < batch_chars or not batch) and len(batch) < 80:
            batch[str(len(batch) + 1)] = missing[i]
            size += len(missing[i])
            i += 1
        out, model, toks, rem = call_groq(batch)
        if out is None:
            print(f'[{label}] batch failed, stopping', flush=True)
            break
        ok = 0
        for bk, en in batch.items():
            v = out.get(bk)
            if isinstance(v, str) and v.strip():
                target_dict[en] = sanitize_dashes(v.strip())
                ok += 1
        save_fn()
        print(f'[{label}] {i}/{len(missing)} ok={ok}/{len(batch)} model={model} toks={toks} rem={rem}', flush=True)

def main():
    # 1. Translate static.json (list of {en, es, ...})
    es_static = json.load(open(os.path.join(ES_DIR, 'static.json'), encoding='utf-8'))
    pt_static_path = os.path.join(HERE, 'static.json')
    pt_static_map = {e['en']: e['pt'] for e in json.load(open(pt_static_path, encoding='utf-8'))} if os.path.exists(pt_static_path) else {}
    def save_static():
        arr = []
        for e in es_static:
            item = {'en': e['en'], 'pt': pt_static_map.get(e['en'], '')}
            if e.get('staging_only'): item['staging_only'] = True
            arr.append(item)
        json.dump(arr, open(pt_static_path, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    translate_dict_items([e['en'] for e in es_static], pt_static_map, save_static, 'static.json')

    # 2. Translate eras.json (list of {en, es})
    es_eras = json.load(open(os.path.join(ES_DIR, 'eras.json'), encoding='utf-8'))
    pt_eras_path = os.path.join(HERE, 'eras.json')
    pt_eras_map = {e['en']: e['pt'] for e in json.load(open(pt_eras_path, encoding='utf-8'))} if os.path.exists(pt_eras_path) else {}
    def save_eras():
        arr = [{'en': e['en'], 'pt': pt_eras_map.get(e['en'], '')} for e in es_eras]
        json.dump(arr, open(pt_eras_path, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    translate_dict_items([e['en'] for e in es_eras], pt_eras_map, save_eras, 'eras.json')

    # 3. Translate dict.json and dict_p2.json
    for dname in ('dict.json', 'dict_p2.json'):
        es_d = json.load(open(os.path.join(ES_DIR, dname), encoding='utf-8'))
        pt_d_path = os.path.join(HERE, dname)
        pt_d = json.load(open(pt_d_path, encoding='utf-8')) if os.path.exists(pt_d_path) else {}
        def save_d(p=pt_d_path, obj=pt_d):
            json.dump(obj, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1, sort_keys=True)
        translate_dict_items(list(es_d.keys()), pt_d, save_d, dname)

    # 4. Translate p2/static_auto.json (list of {en, es} or dict)
    es_sa = json.load(open(os.path.join(ES_DIR, 'p2', 'static_auto.json'), encoding='utf-8'))
    sa_keys = [e['en'] for e in es_sa] if isinstance(es_sa, list) and es_sa and isinstance(es_sa[0], dict) else (list(es_sa.keys()) if isinstance(es_sa, dict) else [e[0] for e in es_sa])
    pt_sa_path = os.path.join(HERE, 'p2', 'static_auto.json')
    pt_sa = json.load(open(pt_sa_path, encoding='utf-8')) if os.path.exists(pt_sa_path) else {}
    def save_sa():
        json.dump(pt_sa, open(pt_sa_path, 'w', encoding='utf-8'), ensure_ascii=False, indent=1, sort_keys=True)
    translate_dict_items(sa_keys, pt_sa, save_sa, 'p2/static_auto.json', batch_chars=4500)

    # 5. Translate study-ai/qa-bank-pt.json
    qa_en = json.load(open(os.path.join(REPO, 'study-ai', 'qa-bank.json'), encoding='utf-8'))
    qa_pt_path = os.path.join(REPO, 'study-ai', 'qa-bank-pt.json')
    qa_cache_path = os.path.join(HERE, 'qa_cache.json')
    qa_cache = json.load(open(qa_cache_path, encoding='utf-8')) if os.path.exists(qa_cache_path) else {}
    qa_keys = []
    for item in qa_en.get('items', qa_en if isinstance(qa_en, list) else []):
        for field in ('q', 'a', 'question', 'answer'):
            if isinstance(item.get(field), str) and item[field].strip():
                qa_keys.append(item[field])
    def save_qa():
        json.dump(qa_cache, open(qa_cache_path, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        out_qa = json.loads(json.dumps(qa_en))
        arr = out_qa.get('items', out_qa if isinstance(out_qa, list) else [])
        for item in arr:
            for field in ('q', 'a', 'question', 'answer'):
                if isinstance(item.get(field), str) and item[field] in qa_cache:
                    item[field] = qa_cache[item[field]]
        json.dump(out_qa, open(qa_pt_path, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
    if qa_keys:
        translate_dict_items(qa_keys, qa_cache, save_qa, 'qa-bank-pt.json')

    # 6. Translate p2/strings.json (all Go Deeper, Key Word Studies, Quizzes, Think It Through, Seminar Modules)
    from spec import SPEC, extract
    page = open(os.path.join(REPO, 'preview', 'index.html'), encoding='utf-8').read()
    pt_str_path = os.path.join(HERE, 'p2', 'strings.json')
    pt_str = json.load(open(pt_str_path, encoding='utf-8')) if os.path.exists(pt_str_path) else {}
    want = []
    seen = set()
    for name in SPEC:
        for en in extract(page, name):
            if en not in seen:
                seen.add(en); want.append(en)
    def save_str():
        json.dump(pt_str, open(pt_str_path, 'w', encoding='utf-8'), ensure_ascii=False, indent=0, sort_keys=True)
    translate_dict_items(want, pt_str, save_str, 'p2/strings.json', batch_chars=4500)
    print('ALL TRANSLATIONS COMPLETE!', flush=True)

if __name__ == '__main__':
    main()
