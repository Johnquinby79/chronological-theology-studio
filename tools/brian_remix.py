#!/usr/bin/env python3
# Brian's warmer, deeper mix (staging, 2026-12-14, John [pt364u] "yes, thats great"; sample brian-3-deeper-warmth-faster).
# Re-masters every Brian narration clip from the cached raw edge-tts output (so nothing is EQ'd twice): each part RAW -> new Brian 'af' (tools/audio_build.py VOICES)
# -> WAV, then re-concatenates with the SAME concat lists (same 0.35 s gaps) and encodes the same way (mono, 24 kHz, libmp3lame 64k). Durations must stay identical (<= 10 ms)
# so preview/audio/manifest.json segment timings stay valid. Emma's files, creator-john.mp3 and the live audio/ are never touched.
#   python3 tools/brian_remix.py [--work=<audio-build work dir>] [--out=<dir>] [--welcome-raw=<raw.mp3>]
import json, os, re, sys, glob, subprocess
from concurrent.futures import ThreadPoolExecutor
TOOLS = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, TOOLS)
import audio_build as AB
WORK = AB.WORK; OUT = AB.OUTDIR; NEWW = '/workspace/site-icon/audio-build/work-brianmix'
for a in sys.argv[1:]:
    if a.startswith('--work='): WORK = a[7:]
    if a.startswith('--out='): OUT = a[6:]
AF = AB.VOICES['brian']['af']
def remaster(raw):
    wav = os.path.join(NEWW, 'brian', os.path.basename(raw)[:-len('.raw.mp3')] + '.wav')
    AB.run(['ffmpeg', '-y', '-v', 'error', '-i', raw, '-af', AF, '-ac', '1', '-ar', str(AB.SR), '-c:a', 'pcm_s16le', wav]); return wav
def main():
    os.makedirs(os.path.join(NEWW, 'brian'), exist_ok=True)
    raws = sorted(glob.glob(os.path.join(WORK, 'brian', '*.raw.mp3')))
    with ThreadPoolExecutor(8) as ex: list(ex.map(remaster, raws))
    bad = 0
    for r in raws:
        o = r[:-len('.raw.mp3')] + '.wav'; n = os.path.join(NEWW, 'brian', os.path.basename(o))
        if os.path.exists(o) and abs(AB.dur(o) - AB.dur(n)) > 0.003: bad += 1; print('PART DURATION DIFF', o, AB.dur(o), AB.dur(n))
    assert not bad
    print('re-mastered', len(raws), 'parts, all part durations within 3 ms')
    sil = os.path.join(WORK, 'gap.wav'); rep = {}
    lists = sorted(glob.glob(os.path.join(WORK, 'era-*-brian.txt'))) + [p for p in sorted(glob.glob(os.path.join(WORK, 'x-*-brian.txt'))) if 'x-welcome' not in p]
    for lst in lists:
        base = os.path.basename(lst)[:-4]   # era-1-brian | x-words-2-brian
        name = (re.sub(r'^x-(.*)-1-brian$', r'\1-brian', base) if re.match(r'^x-(lenses|reference|threads)-1-brian$', base) else re.sub(r'^x-', '', base)) + '.mp3'
        old = os.path.join(OUT, name)
        new_lst = os.path.join(NEWW, base + '.txt')
        open(new_lst, 'w').write(open(lst).read().replace(os.path.join(WORK, 'brian') + '/', os.path.join(NEWW, 'brian') + '/'))
        cat = os.path.join(NEWW, base + '.wav'); tmp = os.path.join(NEWW, name)
        AB.run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', new_lst, '-c', 'copy', cat])
        AB.run(['ffmpeg', '-y', '-v', 'error', '-i', cat, '-ac', '1', '-ar', str(AB.SR), '-c:a', 'libmp3lame', '-b:a', '64k', '-write_xing', '1', '-id3v2_version', '0', '-map_metadata', '-1', tmp])
        od, nd = AB.dur(old), AB.dur(tmp); assert abs(od - nd) <= 0.010, (name, od, nd)
        os.replace(tmp, old); rep[name] = (od, nd, os.path.getsize(old)); print(name, od, '->', nd, os.path.getsize(old), flush=True)
    json.dump(rep, open(os.path.join(NEWW, 'report.json'), 'w'), indent=1)
if __name__ == '__main__': main()
