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
c('pop', .25, .4); c('animewow', W('hook', 6) - .05, .45); c('vineboom', W('hook', 7) - .08, .4)
c('suspense', W('rumor', 3) - .05, .4); c('buzzer', W('rumor', 8) - .03, .4)
c('pop', W('big', 6), .35); c('levelup', W('big', 8) - .05, .4); c('vineboom', W('big', 9), .5)
c('scratch', W('ninety', 6) - .05, .45); c('badum', W('ninety', 11) - .05, .4)
c('fbiopen', W('hunt', 3) - .05, .35); c('huh', W('hunt', 6) - .05, .45)
c('coin', W('price', 7) - .05, .45); c('pirfail', W('price', 8), .4)
c('gasp', W('salt', 2) - .03, .45); c('violin', W('salt', 8) - .03, .35); c('oof', W('salt', 16) - .05, .45)
c('pop', S['follow'] + .1, .35); c('click', S['follow'] + .95, .55); c('cheer', S['follow'] + 1.1, .3)
cache = {}
for n, t, g in C:
    x = cache.setdefault(n, rd(f'{n}.wav'))
    nm = n.split('/')[-1]; dmax = {'vineboom': .9, 'scratch': .6, 'oof': .55, 'gasp': .9, 'badum': 1.3, 'taco': 1.2, 'tada': 1.2, 'buzzer': .8, 'huh': 1.0, 'animewow': 1.1, 'yeahboy': 1.2, 'laugh': 1.4, 'cheer': 1.2, 'spongefail': 1.5, 'fahh': 1.2, 'sparkle': 1.0, 'slip': .3, 'coin': .8, 'levelup': 1.3, 'pipe': 1.0, 'suspense': 1.0, 'noice': 1.0, 'pirfail': 1.5, 'fbiopen': 1.2, 'pop': .35, 'whoosh': .45, 'click': .3, 'ding': .6, 'bruh': .7, 'cash': .8, 'airhorn': .8, 'horn2': .7, 'dundun': 1.0, 'missionpass': 1.0, 'ohno': .9, 'sheesh': .8, 'emotional': 1.0, 'amongus': 1.0, 'wasted': 1.1, 'violin': 1.1}.get(nm, .8)
    x = x[:int(dmax * SR)].copy(); x = x / (np.abs(x).max() + 1e-9) * .9
    fo = min(len(x), int(.12 * SR)); x[-fo:] *= np.linspace(1, 0, fo); fi = min(len(x), int(.004 * SR)); x[:fi] *= np.linspace(0, 1, fi)
    i = max(0, int(t * SR)); e = min(len(out), i + len(x)); out[i:e] += .75 * g * x[:e - i]
out /= max(1, np.abs(out).max() / .98)
with wave.open('mix.wav', 'wb') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out * 32767).astype(np.int16).tobytes())
print('cues', len(C), 'dur', round(len(out) / SR, 2))
