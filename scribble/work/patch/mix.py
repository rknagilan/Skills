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
# myinstants.com sounds only
for k in K[1:]: c('whoosh', S[k] - .35, .3)
for k in K[1:]: c('whoosh', S[k] - .35, .3)
c('airhorn', W('hook', 5) + .05, .3); c('dundun', W('hook', 10), .3)
c('pop', W('update', 1), .4); c('cash', W('update', 7), .3)
c('pop', S['fully'] + .1, .35); c('missionpass', W('fully', 3), .3)
c('pop', S['power'] + .1, .35); c('missionpass', W('power', 3), .3)
c('pop', S['cartel'] + .1, .35); c('missionpass', W('cartel', 7), .3)
c('pop', W('more', 2), .35); c('pop', W('more', 3), .35); c('pop', W('more', 6), .35)
c('bruh', W('but', 4) - .05, .5); c('ohno', W('but', 5) + .05, .25)
c('pop', S['follow'] + .1, .35); c('click', S['follow'] + .95, .55); c('ding', S['follow'] + 1.1, .3)
cache = {}
for n, t, g in C:
    x = cache.setdefault(n, rd(f'{n}.wav'))
    nm = n.split('/')[-1]; dmax = {'pop': .35, 'whoosh': .45, 'click': .3, 'ding': .6, 'bruh': .7, 'cash': .8, 'airhorn': .8, 'horn2': .7, 'dundun': 1.0, 'missionpass': 1.0, 'ohno': .9, 'sheesh': .8, 'emotional': 1.0, 'amongus': 1.0, 'wasted': 1.1, 'violin': 1.1}.get(nm, .8)
    x = x[:int(dmax * SR)].copy(); x = x / (np.abs(x).max() + 1e-9) * .9
    fo = min(len(x), int(.12 * SR)); x[-fo:] *= np.linspace(1, 0, fo); fi = min(len(x), int(.004 * SR)); x[:fi] *= np.linspace(0, 1, fi)
    i = max(0, int(t * SR)); e = min(len(out), i + len(x)); out[i:e] += .75 * g * x[:e - i]
out /= max(1, np.abs(out).max() / .98)
with wave.open('mix.wav', 'wb') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out * 32767).astype(np.int16).tobytes())
print('cues', len(C), 'dur', round(len(out) / SR, 2))
