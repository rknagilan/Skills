# vo.mp3 + sfx cues -> mix.wav (48k mono)
import json, wave, subprocess, numpy as np
SR = 48000
T = json.load(open('timing.json')); K = [s['key'] for s in T]
W = lambda k, i: next(s for s in T if s['key'] == k)['words'][i]['t']
S = {s['key']: (0 if i == 0 else s['words'][0]['t'] - .12) for i, s in enumerate(T)}
END = T[-1]['words'][-1]['t'] + 1.4
def rd(p):
    with wave.open(p) as w: return np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
vo = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', 'vo.mp3', '-f', 's16le', '-ac', '1', '-ar', str(SR), '-'], capture_output=True).stdout, np.int16).astype(np.float32) / 32768
out = np.zeros(int((END + .5) * SR), np.float32); out[:len(vo)] += vo
C = []
def c(n, t, g=.35): C.append(('mi/' + n, t, g))
# myinstants.com sounds only (fresh set for this video)
for k in K[1:]: c('whoosh', S[k] - .35, .3)
c('pop', .3, .4); c('airhorn', W('hook', 7) + .02, .3)
c('pop', W('who', 1), .4); c('click', W('who', 8), .4)
c('cashreg', W('big', 1) + .1, .4); c('powerup', W('big', 1) + .6, .25); c('pop', W('big', 5), .35)
c('bruh', W('small', 4) + .05, .45); c('emodmg', W('small', 5) + .05, .35)
c('glass', W('crash', 2) - .05, .25); c('violin', W('crash', 6) - .1, .3)
c('dundun', W('legal', 4) - .05, .4); c('ohno', W('legal', 7), .25)
c('ding', W('real', 3), .3); c('scratch', W('real', 5) - .1, .4); c('gtafail', W('real', 6) + .1, .3)
c('pop', S['follow'] + .1, .35); c('click', S['follow'] + .95, .55); c('ding', S['follow'] + 1.1, .3)
cache = {}
for n, t, g in C:
    x = cache.setdefault(n, rd(f'{n}.wav')); x = x / (np.abs(x).max() + 1e-9) * .9; i = int(t * SR); e = min(len(out), i + len(x)); out[i:e] += g * x[:e - i]
out /= max(1, np.abs(out).max() / .98)
with wave.open('mix.wav', 'wb') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out * 32767).astype(np.int16).tobytes())
print('cues', len(C), 'dur', round(len(out) / SR, 2))
