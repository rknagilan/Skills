import sys
from playwright.sync_api import sync_playwright
U={"rockstar":"https://www.rockstargames.com/VI","gamerant":"https://gamerant.com/gta-6-unofficial-pc-port-progress-cnf-larp/","nvidia":"https://www.nvidia.com/en-us/geforce/graphics-cards/50-series/rtx-5080/","beebom":"https://beebom.com/?s=gta+6+pc+port"}
with sync_playwright() as p:
    b=p.chromium.launch(channel="chrome")
    for k,u in U.items():
        try:
            pg=b.new_page(viewport={"width":1280,"height":900},user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36")
            pg.goto(u,wait_until="domcontentloaded",timeout=45000);pg.wait_for_timeout(5000)
            for t in ["Reject All","Reject all","Decline","Necessary only","Accept Only Necessary"]:
                try: pg.get_by_role("button",name=t).first.click(timeout=800); break
                except Exception: pass
            pg.wait_for_timeout(1000);pg.screenshot(path=f"web/{k}.jpg",quality=88);print(k,"ok",pg.title()[:70])
        except Exception as e: print(k,"ERR",str(e)[:120])
    b.close()
