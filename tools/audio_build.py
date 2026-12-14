#!/usr/bin/env python3
# Audio narration builder (staging): Brian & Emma neural narration of every era lesson and every reading-block guide.
# Reads the era / block text from the built page (preview/index.html, the ERAS array), speaks it with edge-tts,
# applies the locked voice recipe with ffmpeg, and writes one MP3 per era and voice (preview/audio/era-<n>-<voice>.mp3)
# plus preview/audio/manifest.json with exact start / end / duration (seconds) of the era lesson and each block guide.
#   python3 tools/audio_build.py [--work=<dir>] [--edge-tts=<path>]
# The displayed text is never changed; only the spoken copy is normalised (e.g. "~" -> "around", "1–11" -> "1 to 11").
import json, os, re, subprocess, sys, shutil, asyncio
TOOLS = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.dirname(TOOLS)
OUTDIR = os.path.join(REPO, 'preview', 'audio')
WORK = '/workspace/site-icon/audio-build/work'
EDGE = '/workspace/site-icon/audio-samples/.venv/bin/edge-tts'
for a in sys.argv[1:]:
    if a.startswith('--work='): WORK = a[7:]
    if a.startswith('--edge-tts='): EDGE = a[11:]
GAP = 0.35; SR = 24000
# Brian's 'af' = the warmer, deeper mix (2026-12-14, John [pt364u]): more 110/250 Hz body, less treble. To re-master existing clips from the cached raw TTS: python3 tools/brian_remix.py
VOICES = {
    'brian': {'voice': 'en-US-BrianMultilingualNeural', 'rate': '-7%', 'pitch': '-10Hz',
              'af': 'equalizer=f=110:t=q:w=1.0:g=6.5,equalizer=f=250:t=q:w=1.2:g=2.0,equalizer=f=2600:t=q:w=1.2:g=0.5,treble=g=-3:f=6000,loudnorm=I=-16:TP=-1.5:LRA=12'},
    'emma':  {'voice': 'en-US-EmmaMultilingualNeural', 'rate': '-7%', 'pitch': '-3Hz',
              'af': 'equalizer=f=190:t=q:w=1.1:g=2.5,equalizer=f=2800:t=q:w=1.2:g=1.5,treble=g=-1.5:f=6500,loudnorm=I=-16:TP=-1.5:LRA=12'},
}
def load_eras():
    s = open(os.path.join(REPO, 'preview', 'index.html'), encoding='utf-8').read()
    js = r"""const fs=require('fs');const s=fs.readFileSync(process.argv[1],'utf8');const i=s.indexOf('const ERAS = [');let j=i+13,d=0,k=j,q=null;
for(;k<s.length;k++){const c=s[k];if(q){if(c==='\\'){k++;continue}if(c===q)q=null;continue}if(c==='"'||c==="'"||c==='\x60'){q=c;continue}
if(c==='['||c==='{')d++;if(c===']'||c==='}'){d--;if(d===0){k++;break}}}
const E=eval('('+s.slice(j,k)+')');process.stdout.write(JSON.stringify(E.map(e=>({id:e.id,badge:e.badge,title:e.title,dates:e.dates,overview:e.overview,empires:e.empires||'',historicalContext:e.historicalContext,theologicalAnchors:e.theologicalAnchors||[],isBridge:!!e.isBridge,blocks:e.blocks.map(b=>({id:b.id,ref:b.ref,note:b.note||'',canon:b.canon||'protestant'}))}))));"""
    out = subprocess.run(['node', '-e', js, os.path.join(REPO, 'preview', 'index.html')], capture_output=True, text=True, check=True).stdout
    return json.loads(out)
CANON_SPOKEN = {'extra-canonical': 'Extra-canonical.', 'deuterocanonical': 'Deuterocanonical.', 'historical-context': 'Historical context.', 'protestant': ''}
ABBR = [(r'\bDan (\d)', r'Daniel \1'), (r'\b2 Sam (\d)', r'2 Samuel \1'), (r'\b1 Sam (\d)', r'1 Samuel \1'), (r'\bchs?\. ', 'chapters '),
        (r'(\d)(st|nd|rd|th) c\. ', r'\1\2 century '), (r'\bc\. (\d)', r'around \1'), (r'\bvs\. ', 'versus '), (r'\bYr\b', 'Year')]
# "Era 1" .. "Era 9" (spoken copy only; the displayed text is never changed). The Microsoft Multilingual voices read a standalone "Era 1." as
# Spanish ("Era uno", "Era dos", ...). Tested with Brian and Emma plus a local speech-to-text (faster-whisper) check: "The first era." is read
# as clear American English by both voices for every number, so "Era N" is spoken "the <ordinal> era" and "Era N and M" "the <ordinal> and <ordinal> eras".
ORD = {'1': 'first', '2': 'second', '3': 'third', '4': 'fourth', '5': 'fifth', '6': 'sixth', '7': 'seventh', '8': 'eighth', '9': 'ninth'}
def _era(m):
    a, b = m.group(1), m.group(2)
    body = (ORD[a] + ' and ' + ORD[b] + ' eras') if b else (ORD[a] + ' era')
    pre = m.string[:m.start()].rstrip()
    return ('The ' if (pre == '' or pre[-1:] in '.!?:;"”') else 'the ') + body
def era_words(t): return re.sub(r'(?<![\w-])Era ([1-9])(?: (?:and|&) ([1-9]))?\b', _era, t)
def speak(t):
    t = era_words(t.replace('&amp;', '&')).replace('&', 'and').replace('—', ', ').replace('…', '...')
    t = re.sub(r'<[^>]+>', '', t)
    for a, b in ABBR: t = re.sub(a, b, t)
    t = re.sub(r'\s*·\s*', ', ', t)
    t = re.sub(r'\s*(?:→|->)\s*', ', then ', t)
    t = re.sub(r'\s+/\s+', ' or ', t)
    t = re.sub(r'\s*–\s*(?=[\d~])', ' to ', t)
    t = re.sub(r'(\d)-(\d)', r'\1 to \2', t)
    t = re.sub(r'([a-z])–([a-z])', r'\1 to \2', t)
    t = re.sub(r'~\s*', 'around ', t)
    t = re.sub(r'(\d)\s*/\s*(\d)', r'\1 or \2', t)
    t = re.sub(r'([A-Za-z])/([A-Za-z])', r'\1 and \2', t)
    t = re.sub(r'\s+', ' ', t).strip()
    return t
def end(t): t = t.strip(); return t if t[-1:] in '.!?”"' else t + '.'
def era_text(e):
    # Spoken order (the on-screen text is unchanged): era + title, dates, "Ruling Powers & Setting" line, overview, Historical & Cultural Backdrop,
    # Core Theological Turning Points (heading, then each bullet). Added 2026-12-11 (John [pt171u], [pt172u]).
    title = re.sub(r'^\d+\.\s*', '', e['title'])
    head = title if e['isBridge'] else e['badge'] + '. ' + title
    parts = [end(head), end(e['dates'])]
    if e.get('empires'): parts.append(end('Ruling powers and setting: ' + e['empires']))
    parts += [end(e['overview']), 'Historical and cultural backdrop.', end(e['historicalContext'])]
    if e.get('theologicalAnchors'): parts += ['Core theological turning points.'] + [end(a) for a in e['theologicalAnchors']]
    return speak(' '.join(parts))
def block_text(b):
    parts = [end(b['ref'])]
    if CANON_SPOKEN.get(b['canon']): parts.append(CANON_SPOKEN[b['canon']])
    if b['note']: parts.append(end(b['note']))
    return speak(' '.join(parts))
def run(cmd): subprocess.run(cmd, check=True, capture_output=True)
def dur(p): return float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', p], capture_output=True, text=True, check=True).stdout.strip())
def tts(vk, key, text):
    v = VOICES[vk]; d = os.path.join(WORK, vk); os.makedirs(d, exist_ok=True)
    txt = os.path.join(d, key + '.txt'); raw = os.path.join(d, key + '.raw.mp3'); wav = os.path.join(d, key + '.wav')
    if os.path.exists(wav) and os.path.exists(txt) and open(txt, encoding='utf-8').read() == text: return wav
    open(txt, 'w', encoding='utf-8').write(text)
    for attempt in range(4):
        try:
            run([EDGE, '--voice', v['voice'], '--rate=' + v['rate'], '--pitch=' + v['pitch'], '--text', text, '--write-media', raw]); break
        except subprocess.CalledProcessError:
            if attempt == 3: raise
    run(['ffmpeg', '-y', '-v', 'error', '-i', raw, '-af', v['af'], '-ac', '1', '-ar', str(SR), '-c:a', 'pcm_s16le', wav])
    return wav
def main():
    eras = load_eras()
    assert len(eras) == 9 and sum(len(e['blocks']) for e in eras) == 57
    os.makedirs(OUTDIR, exist_ok=True); os.makedirs(WORK, exist_ok=True)
    sil = os.path.join(WORK, 'gap.wav')
    run(['ffmpeg', '-y', '-v', 'error', '-f', 'lavfi', '-i', f'anullsrc=r={SR}:cl=mono', '-t', str(GAP), '-c:a', 'pcm_s16le', sil])
    gapd = dur(sil)
    texts = {}
    man = {'version': 1, 'gap': GAP, 'bitrate': '64k', 'voices': {k: {'name': k.capitalize(), 'voice': v['voice'], 'rate': v['rate'], 'pitch': v['pitch']} for k, v in VOICES.items()}, 'brian': {}, 'emma': {}}
    for vk in VOICES:
        for n, e in enumerate(eras, 1):
            segs = [('era', era_text(e))] + [(b['id'], block_text(b)) for b in e['blocks']]
            files = []; t = 0.0; entry = {'file': f'audio/era-{n}-{vk}.mp3', 'id': e['id'], 'title': e['title'], 'blocks': {}}
            for i, (key, text) in enumerate(segs):
                texts[f'{e["id"]}/{key}'] = text
                wav = tts(vk, f'{e["id"]}__{key}', text); d = dur(wav)
                seg = {'start': round(t, 3), 'end': round(t + d, 3), 'duration': round(d, 3)}
                if key == 'era': entry['era'] = seg
                else: entry['blocks'][key] = seg
                files.append(wav); t += d
                if i < len(segs) - 1: files.append(sil); t += gapd
            lst = os.path.join(WORK, f'era-{n}-{vk}.txt')
            open(lst, 'w').write(''.join(f"file '{f}'\n" for f in files))
            cat = os.path.join(WORK, f'era-{n}-{vk}.wav')
            run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', cat])
            out = os.path.join(OUTDIR, f'era-{n}-{vk}.mp3')
            run(['ffmpeg', '-y', '-v', 'error', '-i', cat, '-ac', '1', '-ar', str(SR), '-c:a', 'libmp3lame', '-b:a', '64k', '-write_xing', '1', '-id3v2_version', '0', '-map_metadata', '-1', out])
            entry['duration'] = round(dur(out), 3); entry['bytes'] = os.path.getsize(out)
            assert abs(entry['duration'] - t) < 0.2, (out, entry['duration'], t)
            man[vk][str(n)] = entry
            print(vk, n, e['id'], len(segs), 'segments', entry['duration'], 's', entry['bytes'], 'bytes', flush=True)
    # checks
    for vk in VOICES:
        assert sorted(man[vk], key=int) == [str(i) for i in range(1, 10)]
        ids = [b for x in man[vk].values() for b in x['blocks']]
        assert len(ids) == 57 == len(set(ids)), len(ids)
        for x in man[vk].values():
            for sg in [x['era']] + list(x['blocks'].values()):
                assert sg['duration'] > 3.0 and sg['end'] > sg['start'] and sg['end'] <= x['duration'] + 0.05, (x['file'], sg)
    json.dump(man, open(os.path.join(OUTDIR, 'manifest.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    json.dump(texts, open(os.path.join(WORK, 'spoken_texts.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('manifest ok')
if __name__ == '__main__':
    if '--texts' in sys.argv:
        for e in load_eras():
            print('##', e['id'], era_text(e))
            for b in e['blocks']: print('  ', b['id'], block_text(b))
    else: main()
