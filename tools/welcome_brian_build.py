#!/usr/bin/env python3
# Brian's Start Here welcome, re-recorded as one continuous read (2026-12-14, John [pt306u]: "it sounds choppy and unnatural. Emma's sounds great").
# Cause: the shared recipe (tools/audio_build.py VOICES) gives Brian pitch -10Hz (Emma -3Hz) at rate -7%; on the long, list-heavy welcome the
# BrianMultilingual voice pauses about 0.5 s at every comma and up to 0.8 s at semicolons (Emma: 0.37 s / 0.63 s), and the -10Hz pitch shift adds a
# processed tone. This script: one edge-tts call (no stitching), Brian at rate -5% and his natural pitch (+0Hz), the same EQ / loudnorm mastering as
# before, then every internal pause of 0.15 s or more is shortened to 78% of its length (at most 0.62 s), which matches Emma's pause pattern.
# Writes preview/audio/welcome-brian.mp3 and updates the "welcome" brian entry in preview/audio/manifest.json. welcome-emma.mp3 is not touched.
#   python3 tools/welcome_brian_build.py [--raw=<cached raw.mp3>]
# The mastering 'af' is AB.VOICES['brian']['af'], so since 2026-12-14 (John [pt364u]) this also gives the warmer, deeper Brian mix.
import json, os, subprocess, sys, wave, tempfile
import numpy as np
TOOLS = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, TOOLS)
import audio_build as AB, audio_build_extra as X
TEXT = X.say(X.WELCOME)
AF = AB.VOICES['brian']['af']
def main():
    d = tempfile.mkdtemp(); raw = os.path.join(d, 'raw.mp3'); m = os.path.join(d, 'm.wav'); cap = os.path.join(d, 'cap.wav')
    RAW = next((x[6:] for x in sys.argv[1:] if x.startswith('--raw=')), None)  # --raw=<raw.mp3>: re-master a cached raw TTS read (used for the 2026-12-14 warmer mix) instead of speaking again
    if RAW: raw = RAW
    else: AB.run([AB.EDGE, '--voice', AB.VOICES['brian']['voice'], '--rate=-5%', '--pitch=+0Hz', '--text', TEXT, '--write-media', raw])
    AB.run(['ffmpeg', '-y', '-v', 'error', '-i', raw, '-af', AF, '-ac', '1', '-ar', str(AB.SR), '-c:a', 'pcm_s16le', m])
    w = wave.open(m); sr = w.getframerate(); x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32)
    thr = 32768 * 10 ** (-40 / 20); fr = int(sr * 0.01); n = len(x) // fr
    q = np.sqrt((x[:n * fr].reshape(n, fr) ** 2).mean(1)) < thr
    out = []; i = 0
    while i < n:
        j = i
        while j < n and q[j] == q[i]: j += 1
        seg = x[i * fr:j * fr]
        if q[i] and i > 0 and j < n and (j - i) >= 15:
            k = int(min(len(seg) * 0.78, 0.62 * sr)); seg = np.concatenate([seg[:k // 2], seg[-(k - k // 2):]])
        out.append(seg); i = j
    out.append(x[n * fr:])
    o = wave.open(cap, 'wb'); o.setnchannels(1); o.setsampwidth(2); o.setframerate(sr); o.writeframes(np.concatenate(out).astype(np.int16).tobytes()); o.close()
    dst = os.path.join(AB.OUTDIR, 'welcome-brian.mp3')
    AB.run(['ffmpeg', '-y', '-v', 'error', '-i', cap, '-ac', '1', '-ar', str(AB.SR), '-c:a', 'libmp3lame', '-b:a', '64k', '-write_xing', '1', '-id3v2_version', '0', '-map_metadata', '-1', dst])
    dur = round(AB.dur(dst), 3)
    mp = os.path.join(AB.OUTDIR, 'manifest.json'); man = json.load(open(mp, encoding='utf-8'))
    e = man['sections']['welcome']['brian']
    e['files']['audio/welcome-brian.mp3'] = {'duration': dur, 'bytes': os.path.getsize(dst)}
    seg = e['segments']['start']; seg['end'] = round(dur - 0.048, 3); seg['duration'] = seg['end']
    open(mp, 'w', encoding='utf-8').write(json.dumps(man, ensure_ascii=False, indent=1) + ('\n' if open(mp, encoding='utf-8').read().endswith('\n') else ''))
    print('welcome-brian.mp3', dur, 's')
if __name__ == '__main__': main()
