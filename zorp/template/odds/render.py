import sys, subprocess, pathlib, threading, functools, http.server, socketserver, json
from playwright.sync_api import sync_playwright
D=pathlib.Path(__file__).parent
html=(D/(__import__('os').environ.get('PAGE','full.html'))).read_text(encoding='utf-8').replace('__LINES__',(D/'lines.json').read_text())
(D/'_build.html').write_text(html,encoding='utf-8')
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a): pass
srv=socketserver.ThreadingTCPServer(('127.0.0.1',0),functools.partial(Q,directory=str(D))); srv.daemon_threads=True
threading.Thread(target=srv.serve_forever,daemon=True).start()
mode=sys.argv[1]; FPS=30
with sync_playwright() as pw:
    b=pw.chromium.launch(channel="chrome") if __import__("os").name=="nt" else pw.chromium.launch(); pg=b.new_page(viewport={'width':1080,'height':1920}); pg.on("pageerror",lambda e:print("PAGEERR",e)); pg.on("response",lambda r: r.status>=400 and print("404",r.url))
    pg.goto(f'http://127.0.0.1:{srv.server_address[1]}/_build.html',wait_until='load',timeout=60000)
    pg.wait_for_function("typeof window.render==='function'",timeout=60000)
    dur=pg.evaluate('DUR')
    if mode=='check':
        from PIL import Image
        ts=[float(x) for x in sys.argv[2].split(',')]; ims=[]
        for t in ts: pg.evaluate(f'render({t})'); p=D/'_c.png'; pg.screenshot(path=str(p)); ims.append(Image.open(p).convert('RGB').resize((270,480)))
        cols=6; m=Image.new('RGB',(270*cols,480*((len(ims)+cols-1)//cols)))
        for i,im in enumerate(ims): m.paste(im,(270*(i%cols),480*(i//cols)))
        m.save(D/'_sheet.jpg',quality=85)
    elif mode=='one':
        pg.evaluate(f'render({sys.argv[2]})'); pg.screenshot(path=str(D/'_one.png'))
    else:
        out=sys.argv[2]; n=int(dur*FPS)
        ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','image2pipe','-framerate',str(FPS),'-c:v','mjpeg','-i','-','-i',str(D/'mix.wav'),
            '-map','0:v','-map','1:a','-c:v','libx264','-preset','medium','-crf','18','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-ar','48000','-shortest',str(D/out)],stdin=subprocess.PIPE)
        for f in range(n): pg.evaluate(f'render({f/FPS})'); ff.stdin.write(pg.screenshot(type='jpeg',quality=92))
        ff.stdin.close(); ff.wait()
    print('dur',dur); b.close()
srv.shutdown()
