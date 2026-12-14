import os, asyncio, json
# cloud sandbox: its proxy uses its own CA bundle; point certifi/aiohttp at it so edge-tts can reach speech.platform.bing.com
_CA = '/root/.ccr/ca-bundle.crt'
if os.path.exists(_CA):
    import certifi; certifi.where = lambda: _CA
    os.environ.setdefault('SSL_CERT_FILE', _CA); os.environ.setdefault('REQUESTS_CA_BUNDLE', _CA)
import edge_tts
# Voice (owner 2026-12-14): Gemini "Puck" via ../voice/gvo.py (needs GEMINI_API_KEY); edge-tts below is only the fallback.
# Scripts start with a funny cold open, then the topic.
VOICE, RATE = "en-US-AndrewMultilingualNeural", "+8%"
# scene key -> spoken text (one call so prosody flows)
SCENES = [
 ("hook",   "Wait. GTA 6 is running on PC... at 50 FPS?!"),
 ("who",    "A fan port called CNF LARP just got a huge upgrade."),
 ("big",    "On an RTX 5080, players say it hits around 50 FPS. With ray tracing!"),
 ("small",  "On a 3070 Ti? About 23. Oof."),
 ("crash",  "And it still crashes. A lot."),
 ("legal",  "It's built on a leaked Xbox build, so downloading it is illegal. And Take-Two is wiping repos by the thousands."),
 ("real",   "The real PC version? Take-Two hinted it's coming. Just no date."),
 ("follow", "Follow, and I'll tell you the day it's real."),
]
async def synth(text):
    c = edge_tts.Communicate(text, VOICE, rate=RATE, boundary="WordBoundary")
    words, audio = [], bytearray()
    async for ch in c.stream():
        if ch["type"] == "audio": audio += ch["data"]
        elif ch["type"] == "WordBoundary":
            words.append({"w": ch["text"], "t": ch["offset"]/1e7, "d": ch["duration"]/1e7})
    return audio, words
async def main():
    text = " ".join(t for _, t in SCENES)
    words = None
    try:   # owner's pick (2026-12-14): Gemini "Puck" swag voice, one call per short
        import sys, pathlib, subprocess
        here = pathlib.Path(__file__).resolve()
        sys.path += [str(p / 'voice') for p in here.parents]
        from gvo import speak
        words = speak(text, 'scribble', 'vo.wav')
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', 'vo.wav', '-b:a', '192k', 'vo.mp3'], check=True)
        print('voice: gemini Puck')
    except Exception as e:
        print('GEMINI VOICE FAILED -> edge-tts fallback:', type(e).__name__, str(e)[:120])
    if words is None:
        for k in range(6):  # the service sometimes returns no audio: retry
            try:
                audio, words = await synth(text); break
            except Exception as e:
                print("retry", k, type(e).__name__); await asyncio.sleep(3 + 3 * k)
        open("vo.mp3", "wb").write(audio)
    # assign words to scenes by counting tokens
    out, i = [], 0
    for key, t in SCENES:
        n = len(t.split())
        ws = []
        while i < len(words) and len(" ".join(x["w"] for x in ws).split()) < n:
            ws.append(words[i]); i += 1
        out.append({"key": key, "words": ws})
    json.dump(out, open("timing.json", "w"), indent=1)
    for s in out: print(s["key"], round(s["words"][0]["t"],2), [w["w"] for w in s["words"]])
asyncio.run(main())
