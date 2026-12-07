import os, asyncio, json
# cloud sandbox: its proxy uses its own CA bundle; point certifi/aiohttp at it so edge-tts can reach speech.platform.bing.com
_CA = '/root/.ccr/ca-bundle.crt'
if os.path.exists(_CA):
    import certifi; certifi.where = lambda: _CA
    os.environ.setdefault('SSL_CERT_FILE', _CA); os.environ.setdefault('REQUESTS_CA_BUNDLE', _CA)
import edge_tts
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
async def main():
    text = " ".join(t for _, t in SCENES)
    c = edge_tts.Communicate(text, "en-US-AndrewNeural", rate="+15%", boundary="WordBoundary")
    words = []
    with open("vo.mp3", "wb") as f:
        async for ch in c.stream():
            if ch["type"] == "audio": f.write(ch["data"])
            elif ch["type"] == "WordBoundary":
                words.append({"w": ch["text"], "t": ch["offset"]/1e7, "d": ch["duration"]/1e7})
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
