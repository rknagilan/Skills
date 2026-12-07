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
c('pop', .3, .4); c('vineboom', W('hook', 9) + .04, .45)
c('pop', W('who', 5), .4); c('powerup', W('who', 10) - .05, .3)
c('pop', W('big', 4), .35); c('wow', W('big', 9) + .3, .3)
c('bonk', S['small'] + .4, .45); c('trombone', W('small', 5) + .1, .22); c('vineboom', W('small', 6), .4)
c('winerr', W('crash', 3) + .1, .4); c('glass', W('crash', 3) - .05, .25)
c('bonk', W('legal', 11) - .05, .5); c('fbi', W('legal', 11) + .2, .3)
c('whoosh', W('legal', 16) - .2, .35)
c('ding', W('real', 7), .3); c('scratch', W('real', 9) - .15, .4); c('crickets', W('real', 10) + .3, .35)
c('pop', S['follow'] + .1, .35); c('click', S['follow'] + .95, .55); c('ding', S['follow'] + 1.1, .3)
cache = {}
for n, t, g in C:
    x = cache.setdefault(n, rd(f'{n}.wav')); x = x / (np.abs(x).max() + 1e-9) * .9; i = int(t * SR); e = min(len(out), i + len(x)); out[i:e] += g * x[:e - i]
out /= max(1, np.abs(out).max() / .98)
with wave.open('mix.wav', 'wb') as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((out * 32767).astype(np.int16).tobytes())
print('cues', len(C), 'dur', round(len(out) / SR, 2))
