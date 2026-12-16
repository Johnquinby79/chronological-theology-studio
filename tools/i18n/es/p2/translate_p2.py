#!/usr/bin/env python3
# Spanish Phase 2 (staging): extracts the study content that Phase 1 left in English from the built English page
# (preview/index.html) and keeps the Spanish catalog tools/i18n/es/p2/strings.json ({english: spanish}) up to date.
# Draft translations of new strings come from a language model (Groq, openai/gpt-oss-120b; qwen/qwen3.8-27b once its daily quota is used; GROQ_API_KEY) with the style rules
# below; every entry is then checked by tools/i18n/es/p2/check_p2.py (Hebrew/Greek script, numbers, references, banned phrases).
#   python3 tools/i18n/es/p2/translate_p2.py [--dry]      (--dry: list how many strings are missing, translate nothing)
import json, os, re, sys, time, urllib.request, urllib.error
HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(HERE))))
sys.path.insert(0, os.path.join(REPO, 'tools')); sys.path.insert(0, HERE)
from spec import SPEC, extract
CAT = os.path.join(HERE, 'strings.json')
MODEL = os.environ.get('P2_MODEL', 'openai/gpt-oss-120b')
RULES = '''You translate a free, non-denominational, chronological Bible study website from English into warm, natural Latin American Spanish.
Return ONLY a JSON object with exactly the same keys as the input; each value is the Spanish translation of that input value.
Rules:
- Address the reader with "tú". Clear, warm, simple Latin American Spanish; descriptive and balanced across traditions; never add opinions or content.
- Keep the meaning precise: these are carefully verified statements about what the Bible text says. Do not add, drop or soften claims.
- Bible book names in Spanish: Génesis, Éxodo, Levítico, Números, Deuteronomio, Josué, Jueces, Rut, 1-2 Samuel, 1-2 Reyes, 1-2 Crónicas, Esdras, Nehemías, Ester, Job, Salmos (one psalm: Salmo), Proverbios, Eclesiastés, Cantares, Isaías, Jeremías, Lamentaciones, Ezequiel, Daniel, Oseas, Joel, Amós, Abdías, Jonás, Miqueas, Nahúm, Habacuc, Sofonías, Hageo, Zacarías, Malaquías, Mateo, Marcos, Lucas, Juan, Hechos, Romanos, 1-2 Corintios, Gálatas, Efesios, Filipenses, Colosenses, 1-2 Tesalonicenses, 1-2 Timoteo, Tito, Filemón, Hebreos, Santiago, 1-2 Pedro, 1-3 Juan, Judas, Apocalipsis, 1-2 Macabeos, Sabiduría, Eclesiástico (Sirácida), Tobit, Judit, Baruc, 1-2 Enoc. Keep chapter:verse numbers exactly as written (e.g. "Genesis 1:26–31" -> "Génesis 1:26–31").
- Names: Moisés, Abraham/Abram, Isaac, Jacob, José, David, Salomón, Elías, Eliseo, Jesús, Pablo, Pedro, Juan el Bautista, María. "the LORD" -> "el SEÑOR"; "LORD God" -> "SEÑOR Dios".
- Terms: covenant = pacto; tabernacle = tabernáculo; Tent of Meeting = Tienda del Encuentro; temple = templo; Second Temple = Segundo Templo; exile = exilio; kingdom = reino; Messiah = Mesías; image-bearers = portadores de la imagen; Red Thread(s) = Hilo(s) rojo(s); Key Word Studies = Estudios de palabras clave; Go Deeper stays "Go Deeper"; Tradition Perspectives = Perspectivas de las tradiciones; Seminar Module = Módulo de seminario; deuterocanonical = deuterocanónico; extra-canonical = extracanónico; canon = canon; Protestant = protestante; Catholic = católica/católico; Eastern Orthodox = ortodoxa oriental; Orthodox = ortodoxa; Jewish = judía; Ethiopian = etíope; Church Fathers = Padres de la Iglesia; Catechism of the Catholic Church = Catecismo de la Iglesia Católica.
- Dates: BCE -> a.e.c., CE -> e.c., "c." / "~" stay as written.
- Keep EXACTLY as written: Hebrew and Greek script, transliterations (tselem, berit, karat, logos...), Strong's numbers (H1234, G5678; write "Strong" for "Strong’s"), translation abbreviations (KJV, ASV, YLT, BSB, NLT, WEB, NRSVUE, LXX, MT), URLs, the "Era 1" style labels, and symbols such as ·, §, →, ↗, ~.
- When an English Bible translation's wording is quoted (for example: KJV renders it “image”), keep the quoted English word(s) in English inside the quotes and you may add a short Spanish gloss in parentheses.
- Quoted dictionary definitions (Strong's): translate the definition into Spanish but keep the quotation marks.
- Use Spanish typographic quotes “ ” as in the source. Keep any HTML tags exactly.
- Never write "sin anuncios", "gratis para siempre", "no ads" or "free forever".'''

def call(batch):
    body = {'model': MODEL, 'messages': [{'role': 'system', 'content': RULES}, {'role': 'user', 'content': json.dumps(batch, ensure_ascii=False)}],
            'response_format': {'type': 'json_object'}, 'temperature': 0.2}
    if 'gpt-oss' in MODEL: body['reasoning_effort'] = 'low'
    if 'qwen' in MODEL: body['reasoning_effort'] = 'none'
    est = sum(len(v) for v in batch.values()) // 3
    body['max_tokens'] = min(6500, int(est * 1.5) + 600)
    req = urllib.request.Request('https://api.groq.com/openai/v1/chat/completions', data=json.dumps(body).encode(),
        headers={'Authorization': 'Bearer ' + os.environ['GROQ_API_KEY'], 'Content-Type': 'application/json', 'User-Agent': 'tts-i18n/1.0'})
    for attempt in range(8):
        try:
            r = urllib.request.urlopen(req, timeout=300)
            d = json.loads(r.read()); out = json.loads(d['choices'][0]['message']['content'])
            rem = r.headers.get('x-ratelimit-remaining-requests')
            return out, d.get('usage', {}), rem
        except urllib.error.HTTPError as e:
            msg = e.read().decode('utf-8', 'replace')[:300]
            if e.code == 429:
                ra = float(e.headers.get('retry-after') or 20)
                print('429, waiting', ra, msg[:160], flush=True)
                if ra > 900: raise SystemExit('daily limit reached: ' + msg)
                time.sleep(ra + 1); continue
            print('HTTP', e.code, msg, flush=True); time.sleep(10)
        except Exception as e:
            print('error', repr(e)[:200], flush=True); time.sleep(10)
    return None, {}, None

def main():
    cat = json.load(open(CAT, encoding='utf-8')) if os.path.exists(CAT) else {}
    page = open(os.path.join(REPO, 'preview', 'index.html'), encoding='utf-8').read()
    want = []
    for name in SPEC:
        for en in extract(page, name):
            if en not in cat and en not in want: want.append(en)
    print('missing', len(want), 'chars', sum(map(len, want)), flush=True)
    if '--dry' in sys.argv: return
    LIMIT = int(os.environ.get('P2_BATCH_CHARS', '8000'))
    i = 0
    while i < len(want):
        batch, size = {}, 0
        while i < len(want) and (size + len(want[i]) < LIMIT or not batch):
            batch[str(len(batch) + 1)] = want[i]; size += len(want[i]); i += 1
        t0 = time.time()
        out, usage, rem = call(batch)
        if out is None: print('batch failed; stopping'); break
        ok = 0
        for k, en in batch.items():
            v = out.get(k)
            if isinstance(v, str) and v.strip(): cat[en] = v; ok += 1
        json.dump(cat, open(CAT, 'w', encoding='utf-8'), ensure_ascii=False, indent=0, sort_keys=True)
        print(f'{i}/{len(want)} ok {ok}/{len(batch)} tokens {usage.get("total_tokens")} rem_req {rem} {time.time()-t0:.0f}s', flush=True)
        wait = max(0, (usage.get('total_tokens') or 6000) / 8000 * 60 - (time.time() - t0))
        time.sleep(wait)
    print('done; catalog', len(cat))

if __name__ == '__main__': main()
