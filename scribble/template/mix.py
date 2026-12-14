# vo.mp3 + soft music bed + a FEW purposeful SFX -> mix.wav (48k mono, -14 LUFS)
# SOUND RULES (owner, 2026-12-14): no meme sounds, no random sounds. Max 6 SFX per short.
# Every SFX must match something you SEE on screen at that moment (see PLAYBOOK "Sound").
import json, wave, subprocess, numpy as np
SR = 48000
T = json.load(open('timing.json')); K = [s['key'] for s in T]
W = lambda k, i: next(s for s in T if s['key'] == k)['words'][i]['t']
S = {s['key']: (0 if i == 0 else s['words'][0]['t'] - .12) for i, s in enumerate(T)}
END = T[-1]['words'][-1]['t'] + 1.4
N = int((END + .5) * SR)
def load(p, ss=0):
    r = subprocess.run(['ffmpeg', '-v', 'error', '-ss', str(ss), '-i', p, '-f', 'f32le', '-ac', '1', '-ar', str(SR), '-'], capture_output=True)
    return np.frombuffer(r.stdout, np.float32).copy()
vo = load('vo.mp3')[:N]; vo = np.pad(vo, (0, N - len(vo)))

# ---- SFX: one line per on-screen event. Keep it to the 3-6 moments that matter. ----
# kit in sfx/: swoosh swoosh2 whoosh impact pop click ding paper shutter typing cash tick riser
C = []
def c(n, t, g=.3): C.append((f'sfx/{n}.wav', t, g))
c('impact', W('hook', 0) + .02, .35)             # hook title slams in
c('shutter', S['who'] + .15, .25)                # screenshot card appears
c('swoosh', S['legal'] - .2, .25)                # big scene change (only the main ones, not every cut)
c('impact', W('big', 9), .3)                     # the key number stamp (peak)
c('click', S['follow'] + .9, .35)                # follow button tap
assert len(C) <= 6, 'too many SFX: keep only the moments that matter'
sfx = np.zeros(N, np.float32)
for p, t, g in C:
    x = load(p); x = x / (np.abs(x).max() + 1e-9)
    x = x[:int(1.6 * SR)]; f = int(.08 * SR); x[-f:] *= np.linspace(1, 0, f)
    i = max(0, int(t * SR)); e = min(N, i + len(x)); sfx[i:e] += g * x[:e - i]

# ---- music bed: quiet, ducked under the voice, fades in/out. Pick a track per video from bgm/ ----
mus = load('bgm/mixkit_369.mp3', 4)[:N]; mus = np.pad(mus, (0, N - len(mus)))
mus = mus / (np.abs(mus).max() + 1e-9) * .5
w = int(.03 * SR); e2 = np.convolve(vo ** 2, np.ones(w) / w, 'same')
talk = (np.sqrt(e2) > .02).astype(np.float32)
k = int(.35 * SR); duck = np.convolve(talk, np.ones(k) / k, 'same')
mus *= (1 - .7 * np.clip(duck, 0, 1))
fi = int(.6 * SR); mus[:fi] *= np.linspace(0, 1, fi); fo = int(1.5 * SR); mus[-fo:] *= np.linspace(1, 0, fo)

out = vo + .22 * mus + sfx
raw = (np.clip(out / max(1, np.abs(out).max() / .98), -1, 1) * 32767).astype(np.int16)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 's16le', '-ar', str(SR), '-ac', '1', '-i', '-',
                '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-ar', str(SR), 'mix.wav'], input=raw.tobytes(), check=True)
print('sfx cues', len(C), 'dur', round(N / SR, 2))
