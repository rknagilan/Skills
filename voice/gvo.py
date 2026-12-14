"""Gemini TTS voice + word timings for Scribble Ledger and Zorp From Orbit (owner picked these voices 2026-12-14).

    from gvo import speak
    words = speak(text, 'scribble', 'vo.wav')   # -> [{'w','t','d'}] one per text.split() token, times in vo.wav

- Needs env GEMINI_API_KEY (never print it). Free tier = 10 requests/day PER MODEL, so make ONE call per short.
- Gemini sometimes reads the style prompt aloud first: we transcribe with faster-whisper and cut everything
  before the first script word, so that never reaches the video.
- Raises GeminiUnavailable if there is no key or every model is out of quota; callers then fall back to edge-tts.
"""
import base64, difflib, json, os, re, subprocess, time, urllib.error, urllib.request, wave

_CA = '/root/.ccr/ca-bundle.crt'
if os.path.exists(_CA):
    for k in ('SSL_CERT_FILE', 'REQUESTS_CA_BUNDLE', 'CURL_CA_BUNDLE'): os.environ.setdefault(k, _CA)

MODELS = ['gemini-2.5-flash-preview-tts', 'gemini-2.5-pro-preview-tts']
PRESETS = {
    # Scribble Ledger: Puck, cool young American YouTuber with swag
    'scribble': dict(voice='Puck', fx='atempo=1.06',
        style='Speak as a cool, confident young American YouTuber with swagger: relaxed, playful, a little cocky, '
              'fast casual delivery, natural laughs in the voice, never like a news reader.'),
    # Zorp: Fenrir, funny American guy with swag + a light alien colour (pitch up 4%, chorus, short echo)
    'zorp': dict(voice='Fenrir',
        fx='atempo=1.05,asetrate=24000*1.04,aresample=24000,chorus=0.7:0.85:18:0.12:0.2:1.5,highpass=f=90,aecho=0.8:0.5:22:0.12',
        style='Speak as a cool, funny American guy with swagger telling his friends a crazy story: laid-back, playful, '
              'confident, natural casual timing with little comedic pauses. Never like a news reader.'),
}


class GeminiUnavailable(Exception):
    pass


def _call(model, voice, prompt):
    body = {"contents": [{"parts": [{"text": prompt}]}],
            "generationConfig": {"responseModalities": ["AUDIO"],
                                 "speechConfig": {"voiceConfig": {"prebuiltVoiceConfig": {"voiceName": voice}}}}}
    req = urllib.request.Request(
        f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent",
        data=json.dumps(body).encode(),
        headers={"Content-Type": "application/json", "x-goog-api-key": os.environ["GEMINI_API_KEY"]})
    r = json.load(urllib.request.urlopen(req, timeout=300))
    return base64.b64decode(r["candidates"][0]["content"]["parts"][0]["inlineData"]["data"])


def gemini_pcm(text, voice, style):
    if not os.environ.get('GEMINI_API_KEY'):
        raise GeminiUnavailable('no GEMINI_API_KEY')
    prompt = style + "\n\nText:\n" + text
    last = None
    for model in MODELS:
        for k in range(3):
            try:
                return _call(model, voice, prompt)
            except urllib.error.HTTPError as e:
                last = f'{model} HTTP {e.code}'
                if e.code == 429: break          # quota for this model: try the next model
                time.sleep(5 + 5 * k)
            except Exception as e:
                last = f'{model} {type(e).__name__}'; time.sleep(5 + 5 * k)
    raise GeminiUnavailable(last)


_norm = lambda w: re.sub(r"[^a-z0-9]", "", w.lower())
_NUM = {'0': 'zero', '1': 'one', '2': 'two', '3': 'three', '4': 'four', '5': 'five', '6': 'six', '7': 'seven', '8': 'eight', '9': 'nine', '10': 'ten'}


def _whisper_words(wav):
    from faster_whisper import WhisperModel
    m = WhisperModel(os.environ.get('GVO_WHISPER', 'base.en'), device='cpu', compute_type='int8')
    import numpy as np   # decode with ffmpeg (avoids PyAV version problems)
    pcm = subprocess.run(['ffmpeg', '-v', 'error', '-i', wav, '-f', 'f32le', '-ac', '1', '-ar', '16000', '-'], capture_output=True, check=True).stdout
    segs, _ = m.transcribe(np.frombuffer(pcm, np.float32).copy(), word_timestamps=True, vad_filter=False, beam_size=5)
    return [dict(w=w.word.strip(), t=w.start, e=w.end) for s in segs for w in s.words]


def align(wav, text):
    """Timings for every text.split() token. Returns (words, first_word_start)."""
    toks = text.split()
    hw = _whisper_words(wav)
    a = [_NUM.get(_norm(t), _norm(t)) for t in toks]
    b = [_NUM.get(_norm(w['w']), _norm(w['w'])) for w in hw]
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
    tt = [None] * len(toks)
    for blk in sm.get_matching_blocks():
        for j in range(blk.size):
            tt[blk.a + j] = (hw[blk.b + j]['t'], hw[blk.b + j]['e'])
    # fill gaps by interpolating between known neighbours
    known = [i for i, v in enumerate(tt) if v]
    if not known: raise RuntimeError('alignment failed')
    for i in range(len(tt)):
        if tt[i]: continue
        p = max([k for k in known if k < i], default=None); n = min([k for k in known if k > i], default=None)
        if p is None: tt[i] = (max(0, tt[n][0] - .3 * (n - i)), tt[n][0])
        elif n is None: tt[i] = (tt[p][1], tt[p][1] + .3 * (i - p))
        else:
            f0, f1 = tt[p][1], tt[n][0]; step = (f1 - f0) / (n - p)
            tt[i] = (f0 + step * (i - p - 1), f0 + step * (i - p))
    words = [dict(w=t.strip('.,!?;:"…') or t, t=round(float(s), 3), d=round(float(max(.05, e - s)), 3)) for t, (s, e) in zip(toks, tt)]
    return words, words[0]['t']


def speak(text, preset, out_wav, sr=48000):
    """Gemini voice for `text` -> out_wav (mono, sr) with the preset's fx; returns word timings in out_wav."""
    P = PRESETS[preset]
    pcm = gemini_pcm(text, P['voice'], P['style'])
    raw = out_wav + '.raw.wav'
    with wave.open(raw, 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(24000); w.writeframes(pcm)
    # cut anything spoken before the first script word (Gemini sometimes reads the style prompt aloud)
    _, start = align(raw, text)
    cut = max(0.0, start - 0.08)
    fx = P['fx']
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{cut:.3f}', '-i', raw, '-af',
                    fx + ',silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse,apad=pad_dur=0.05',
                    '-ar', str(sr), '-ac', '1', out_wav], check=True)
    words, _ = align(out_wav, text)          # final timings on the processed file
    os.remove(raw)
    return words


def zorp_lines(T, D, lead=0.5, sr=48000):
    """Zorp template helper: T = [(id, text, gap)] -> writes D/voice.f32 + returns (lines, total_dur, vo array).
    One Gemini call for the whole script; line starts/durations come from word timings."""
    import numpy as np
    text = " ".join(t for _, t, _ in T)
    words = speak(text, 'zorp', str(D / 'gem.wav'), sr)
    a = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', str(D / 'gem.wav'), '-f', 'f32le', '-ac', '1', '-ar', str(sr), '-'],
                                     capture_output=True, check=True).stdout, np.float32)
    out, i = [], 0
    for lid, txt, _ in T:
        n = len(txt.split()); ws = words[i:i + n]; i += n
        t0 = ws[0]['t']; t1 = ws[-1]['t'] + ws[-1]['d']
        out.append(dict(id=lid, text=txt, t=round(lead + t0, 2), dur=round(t1 - t0, 2)))
    vo = np.concatenate([np.zeros(int(lead * sr), np.float32), a])
    return out, round(len(vo) / sr + 1.6, 2), vo
