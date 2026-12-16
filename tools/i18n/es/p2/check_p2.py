#!/usr/bin/env python3
# Checks the Phase 2 catalog (tools/i18n/es/p2/strings.json + fixes.json): every Hebrew/Greek word and every number of the English is kept,
# no banned money wording, no English tags left (extra-canonical, LORD, BCE...), and no empty or untranslated entries.
#   python3 tools/i18n/es/p2/check_p2.py [--list]
import json, os, re, sys, collections
HERE = os.path.dirname(os.path.abspath(__file__))
cat = json.load(open(os.path.join(HERE, 'strings.json'), encoding='utf-8'))
fx = os.path.join(HERE, 'fixes.json')
if os.path.exists(fx): cat.update(json.load(open(fx, encoding='utf-8')))
HG = re.compile(r'[\u0590-\u05FF\u0370-\u03FF\u1F00-\u1FFF]+')
BAN = re.compile(r'sin anuncios|gratis para siempre|no ads|free forever', re.I)
LEFT = re.compile(r'\b(extra-canonical|deuterocanonical|the LORD|LORD|BCE|Church Fathers|Catechism of the Catholic Church)\b')
probs = collections.defaultdict(list)
for en, es in cat.items():
    if not es.strip(): probs['empty'].append(en); continue
    for w in set(HG.findall(en)):
        if w not in es: probs['hebrew/greek'].append((en[:80], w))
    nen = collections.Counter(re.findall(r'\d+', en)); nes = collections.Counter(re.findall(r'\d+', es))
    if any(nes[k] < v for k, v in nen.items()): probs['numbers'].append((en[:100], es[:100]))
    if BAN.search(es): probs['banned'].append(es[:100])
    m = LEFT.search(es)
    if m and not LEFT.search(en.replace(m.group(0), '')) and m.group(0) not in ('LORD',) or (m and m.group(0) == 'LORD' and 'SEÑOR' not in es): probs['english left: ' + m.group(0)].append((en[:80], es[:120]))
    if es == en and re.search(r'[a-z]{3,} [a-z]{3,} [a-z]{3,}', en): probs['unchanged'].append(en[:100])
print('catalog', len(cat))
for k, v in probs.items():
    print(k, len(v))
    if '--list' in sys.argv:
        for x in v[:40]: print('   ', x)
sys.exit(1 if probs.get('banned') or probs.get('empty') else 0)
