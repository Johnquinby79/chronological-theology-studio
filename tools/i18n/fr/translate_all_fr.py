#!/usr/bin/env python3
# Translates all English catalogs into natural, idiomatic standard international French
# using 3 concurrent Groq workers (openai/gpt-oss-120b, openai/gpt-oss-20b, qwen/qwen3.8-27b).
# Saves progress after every batch so it is 100% resumable.
import json, os, re, sys, threading, time, urllib.request, urllib.error

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
ES_DIR = os.path.join(REPO, 'tools', 'i18n', 'es')
PT_DIR = os.path.join(REPO, 'tools', 'i18n', 'pt')
os.makedirs(os.path.join(HERE, 'p2'), exist_ok=True)
sys.path.insert(0, os.path.join(REPO, 'tools'))
sys.path.insert(0, os.path.join(ES_DIR, 'p2'))

RULES = """You translate a free, non-denominational, chronological Bible study website (Theology Timeline Studio) from English into warm, natural, idiomatic standard international French.
Return ONLY a JSON object with exactly the same keys as the input; each value is the French translation of that input value.
Rules:
- Address the reader naturally with "vous". Clear, plain, warm French, written like a real person.
- Descriptive and balanced across traditions (protestante, catholique, orthodoxe orientale, orthodoxe éthiopienne, juive); never add opinions or extra content.
- Keep the meaning precise: these are carefully verified statements about what the Bible text says. Do not add, drop, or soften claims.
- STRICT PUNCTUATION RULE: NEVER use em dashes (—) or en dashes (–) as sentence dashes anywhere in the French text! Replace any English sentence dash (— or –) with a comma, colon, parentheses, or period. En dashes (–) are ONLY permitted inside numeric ranges such as "Genèse 1:26–31" or "2000–1500 av. n. è.".
- Bible book names in French: Genèse, Exode, Lévitique, Nombres, Deutéronome, Josué, Juges, Ruth, 1–2 Samuel, 1–2 Rois, 1–2 Chroniques, Esdras, Néhémie, Esther, Job, Psaumes (singular: Psaume), Proverbes, Ecclésiaste, Cantique des Cantiques, Ésaïe, Jérémie, Lamentations, Ézéchiel, Daniel, Osée, Joël, Amos, Abdias, Jonas, Michée, Nahum, Habacuc, Sophonie, Aggée, Zacharie, Malachie, Matthieu, Marc, Luc, Jean, Actes, Romains, 1–2 Corinthiens, Galates, Éphésiens, Philippiens, Colossiens, 1–2 Thessaloniciens, 1–2 Timothée, Tite, Philémon, Hébreux, Jacques, 1–2 Pierre, 1–3 Jean, Jude, Apocalypse, Tobie, Judith, Esther (grec), 1–4 Maccabées, Sagesse, Siracide (Ecclésiastique), Baruch, Daniel (grec), 1 Esdras, Prière de Manassé, Psaume 151, 1–2 Hénoch.
- Keep Hebrew/Greek/Aramaic scripts, Strong's numbers (H1234, G5678), HTML tags, URLs, {placeholders}, and brand names ("Theology Timeline Studio", "John Quinby", "Bible Gateway", "Google Analytics", "Google Signals", "Meta Pixel", "Supabase") intact.
- Use "deutérocanonique" and "extra-canonique" (never leave English "deuterocanonical" or "extra-canonical").
- Translate "BCE" as "av. n. è." and "CE" as "n. è." (or "av. J.-C." / "apr. J.-C." only if clearly matching; prefer "av. n. è." / "n. è." for neutrality).
- Translate "LORD" (in all caps referring to YHWH) as "ÉTERNEL" or "SEIGNEUR" where discussing the English rendering.
- Never write "sans publicité", "gratuit pour toujours", "gratuit à jamais", "no ads", or "free forever".
- Avoid AI writing clichés like "pas seulement X, mais Y" or hype openers."""

def sanitize_dashes(t):
    t = t.replace(' — ', ', ').replace('— ', ', ').replace(' —', ', ').replace('—', ', ')
    t = t.replace(' – ', ', ').replace(' –', ', ').replace('– ', ', ')
    return t

def run_parallel(missing_keys, target_dict, save_fn, label):
    if not missing_keys:
        print(f'=== {label}: 0 missing (already complete) ===', flush=True)
        return
    queue = list(missing_keys)
    lock = threading.Lock()
    print(f'=== {label}: {len(queue)} missing ({sum(map(len, queue))} chars) ===', flush=True)

    def take_batch(max_chars, max_items=75):
        with lock:
            if not queue: return {}
            batch, size = {}, 0
            while queue and (size + len(queue[0]) < max_chars or not batch) and len(batch) < max_items:
                en = queue.pop(0)
                batch[str(len(batch) + 1)] = en
                size += len(en)
            return batch

    def return_batch(items):
        with lock:
            for en in reversed(items):
                queue.insert(0, en)

    def worker(model, max_chars, tpm_cap):
        while True:
            batch = take_batch(max_chars)
            if not batch: return
            body = {
                'model': model,
                'messages': [
                    {'role': 'system', 'content': RULES},
                    {'role': 'user', 'content': json.dumps(batch, ensure_ascii=False)},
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
                    'User-Agent': 'tts-i18n-fr/1.0',
                },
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
                with lock:
                    for en, fr in pairs:
                        target_dict[en] = fr
                    save_fn()
                    left_n = len(queue)
                    done_n = len(target_dict)
                elapsed = time.time() - t0
                print(f'[{label}][{model}] +{len(pairs)}/{len(batch)} done={done_n} left={left_n} toks={toks} rem={rem} ({elapsed:.1f}s)', flush=True)
                wait = max(0.0, (toks / max(lim_tok, 2500)) * 61.0 - elapsed)
                if wait > 0: time.sleep(wait)
            except urllib.error.HTTPError as e:
                msg = e.read().decode('utf-8', 'replace')[:250]
                return_batch(list(batch.values()))
                if e.code == 429:
                    ra = float(e.headers.get('retry-after') or 25)
                    print(f'[{label}][{model}] 429 wait={ra}s {msg[:100]}', flush=True)
                    if ra > 600 or 'per day' in msg.lower():
                        print(f'[{label}][{model}] daily limit reached, exiting worker', flush=True)
                        return
                    if 'Request too large' in msg:
                        max_chars = max(1200, int(max_chars * 0.65))
                    time.sleep(ra + 2)
                else:
                    print(f'[{label}][{model}] HTTP {e.code}: {msg[:140]}', flush=True)
                    time.sleep(10)
            except Exception as e:
                return_batch(list(batch.values()))
                print(f'[{label}][{model}] ERR: {repr(e)[:140]}', flush=True)
                time.sleep(10)

    threads = [
        threading.Thread(target=worker, args=('openai/gpt-oss-120b', 6400, 8000)),
        threading.Thread(target=worker, args=('openai/gpt-oss-20b', 6400, 8000)),
        threading.Thread(target=worker, args=('qwen/qwen3.8-27b', 2600, 6000)),
    ]
    for t in threads: t.start()
    for t in threads: t.join()

def main():
    # 1. static.json
    es_static = json.load(open(os.path.join(ES_DIR, 'static.json'), encoding='utf-8'))
    fr_static_path = os.path.join(HERE, 'static.json')
    fr_static_map = {e['en']: e['fr'] for e in json.load(open(fr_static_path, encoding='utf-8'))} if os.path.exists(fr_static_path) else {}
    def save_static():
        arr = []
        for e in es_static:
            item = {'en': e['en'], 'fr': fr_static_map.get(e['en'], '')}
            if e.get('staging_only'): item['staging_only'] = True
            arr.append(item)
        json.dump(arr, open(fr_static_path, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    run_parallel([e['en'] for e in es_static if not fr_static_map.get(e['en'])], fr_static_map, save_static, 'static.json')

    # 2. eras.json
    es_eras = json.load(open(os.path.join(ES_DIR, 'eras.json'), encoding='utf-8'))
    fr_eras_path = os.path.join(HERE, 'eras.json')
    fr_eras_map = {e['en']: e['fr'] for e in json.load(open(fr_eras_path, encoding='utf-8'))} if os.path.exists(fr_eras_path) else {}
    def save_eras():
        arr = [{'en': e['en'], 'fr': fr_eras_map.get(e['en'], '')} for e in es_eras]
        json.dump(arr, open(fr_eras_path, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    run_parallel([e['en'] for e in es_eras if not fr_eras_map.get(e['en'])], fr_eras_map, save_eras, 'eras.json')

    # 3. dict.json and dict_p2.json (union of es and pt keys)
    for dname in ('dict.json', 'dict_p2.json'):
        es_d = json.load(open(os.path.join(ES_DIR, dname), encoding='utf-8'))
        pt_d = json.load(open(os.path.join(PT_DIR, dname), encoding='utf-8'))
        keys = sorted(set(es_d.keys()) | set(pt_d.keys()))
        fr_d_path = os.path.join(HERE, dname)
        fr_d = json.load(open(fr_d_path, encoding='utf-8')) if os.path.exists(fr_d_path) else {}
        def save_d(p=fr_d_path, obj=fr_d):
            json.dump(obj, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1, sort_keys=True)
        run_parallel([k for k in keys if not fr_d.get(k)], fr_d, save_d, dname)

    # 4. p2/static_auto.json
    es_sa = json.load(open(os.path.join(ES_DIR, 'p2', 'static_auto.json'), encoding='utf-8'))
    sa_keys = [e['en'] for e in es_sa] if isinstance(es_sa, list) and es_sa and isinstance(es_sa[0], dict) else (list(es_sa.keys()) if isinstance(es_sa, dict) else [e[0] for e in es_sa])
    fr_sa_path = os.path.join(HERE, 'p2', 'static_auto.json')
    fr_sa = json.load(open(fr_sa_path, encoding='utf-8')) if os.path.exists(fr_sa_path) else {}
    def save_sa():
        json.dump(fr_sa, open(fr_sa_path, 'w', encoding='utf-8'), ensure_ascii=False, indent=1, sort_keys=True)
    run_parallel([k for k in sa_keys if not fr_sa.get(k)], fr_sa, save_sa, 'p2/static_auto.json')

    # 5. study-ai/qa-bank-fr.json + preview/study-ai/qa-bank-fr.json
    qa_en = json.load(open(os.path.join(REPO, 'study-ai', 'qa-bank.json'), encoding='utf-8'))
    qa_fr_path = os.path.join(REPO, 'study-ai', 'qa-bank-fr.json')
    qa_prev_path = os.path.join(REPO, 'preview', 'study-ai', 'qa-bank-fr.json')
    qa_cache_path = '/workspace/site-icon/fr-qa-cache.json'
    qa_cache = json.load(open(qa_cache_path, encoding='utf-8')) if os.path.exists(qa_cache_path) else {}
    qa_keys = []
    for item in qa_en.get('items', []):
        for field in ('q', 'a', 'question', 'answer'):
            if isinstance(item.get(field), str) and item[field].strip():
                qa_keys.append(item[field])
    def save_qa():
        json.dump(qa_cache, open(qa_cache_path, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        out_qa = json.loads(json.dumps(qa_en))
        for item in out_qa.get('items', []):
            for field in ('q', 'a', 'question', 'answer'):
                if isinstance(item.get(field), str) and item[field] in qa_cache:
                    item[field] = qa_cache[item[field]]
        s = json.dumps(out_qa, ensure_ascii=False, indent=2)
        open(qa_fr_path, 'w', encoding='utf-8').write(s)
        os.makedirs(os.path.dirname(qa_prev_path), exist_ok=True)
        open(qa_prev_path, 'w', encoding='utf-8').write(s)
    run_parallel([k for k in qa_keys if not qa_cache.get(k)], qa_cache, save_qa, 'qa-bank-fr.json')

    # 6. p2/strings.json (all Go Deeper, Key Word Studies, Quizzes, Think It Through, Seminar Modules)
    from spec import SPEC, extract
    page = open(os.path.join(REPO, 'preview', 'index.html'), encoding='utf-8').read()
    fr_str_path = os.path.join(HERE, 'p2', 'strings.json')
    fr_str = json.load(open(fr_str_path, encoding='utf-8')) if os.path.exists(fr_str_path) else {}
    want, seen = [], set()
    for name in SPEC:
        for en in extract(page, name):
            if en not in seen:
                seen.add(en); want.append(en)
    def save_str():
        json.dump(fr_str, open(fr_str_path, 'w', encoding='utf-8'), ensure_ascii=False, indent=0, sort_keys=True)
    run_parallel([k for k in want if not fr_str.get(k)], fr_str, save_str, 'p2/strings.json')
    print('ALL FRENCH TRANSLATIONS COMPLETE!', flush=True)

if __name__ == '__main__':
    main()
