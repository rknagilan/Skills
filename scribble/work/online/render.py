# Render short.html (needs timing.json + mix.wav) -> mp4.
#   python render.py check 1.0,5.0,9.0      -> _chkNN.jpg freeze-frames
#   python render.py full OUT.mp4 [W H]     -> video (default 1080x1920; use 1920 1080 for the weekly main video)
import sys, subprocess, pathlib
from playwright.sync_api import sync_playwright
D = pathlib.Path(__file__).parent
html = (D/"short.html").read_text(encoding="utf-8").replace("__TIMING__", (D/"timing.json").read_text())
(D/"_build.html").write_text(html, encoding="utf-8")
mode = sys.argv[1]; FPS = 30
W, H = (int(sys.argv[3]), int(sys.argv[4])) if len(sys.argv) > 4 else (1080, 1920)
with sync_playwright() as pw:
    try: b = pw.chromium.launch(channel="chrome")
    except Exception: b = pw.chromium.launch()
    pg = b.new_page(viewport={"width": W, "height": H}); errs = []
    pg.on("pageerror", lambda e: (errs.append(str(e)), print("PAGEERR", e)))
    pg.goto((D/"_build.html").as_uri(), wait_until="load", timeout=120000); pg.wait_for_function("window.DUR", timeout=120000); pg.wait_for_timeout(1500)
    dur = pg.evaluate("DUR")
    if mode == "check":
        for i, t in enumerate(float(x) for x in sys.argv[2].split(",")):
            pg.evaluate(f"render({t})"); pg.screenshot(path=str(D/f"_chk{i:02d}.jpg"), type="jpeg", quality=80)
    else:
        out = sys.argv[2] if len(sys.argv) > 2 else "out.mp4"
        ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "image2pipe", "-framerate", str(FPS), "-c:v", "mjpeg", "-i", "-",
            "-i", str(D/"mix.wav"), "-filter_complex", "[1:a]loudnorm=I=-14:TP=-1.5:LRA=11,apad[a]", "-map", "0:v", "-map", "[a]",
            "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-shortest",
            str(D/out)], stdin=subprocess.PIPE)
        for f in range(int(dur*FPS)):
            pg.evaluate(f"render({f/FPS})"); ff.stdin.write(pg.screenshot(type="jpeg", quality=92))
        ff.stdin.close(); ff.wait()
    print("dur", dur, "errors", errs); b.close()
