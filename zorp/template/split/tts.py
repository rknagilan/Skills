import asyncio, edge_tts, subprocess, json, pathlib, numpy as np
D=pathlib.Path(__file__).parent; (D/'lines').mkdir(exist_ok=True)
V='en-US-GuyNeural'; SR=48000
# (id, text, gap-before)
T=[('l1',"Humans... I found something strange.",0.5),
('l2',"Gukesh fans and Sindarov fans... finally agree on one thing.",0.4),
('l3',"The commentary is biased!",0.35),
('l4',"On FIDE's channel, most comments say it's biased... for Sindarov.",0.6),
('l5',"On ChessBase India? Biased... for Gukesh.",0.5),
('l6',"And on Chess dot com, they say it's fine.",0.5),
('l7',"Everyone is right. Everyone is angry.",0.7),
('l8',"Fascinating.",0.35),
('l9',"So, who is right? Tell me, humans.",0.8)]
async def one(i,txt):
    for k in range(8):
        try:
            await edge_tts.Communicate(txt,V,rate='-8%',pitch='+18Hz').save(str(D/f'lines/{i}.mp3'))
            if (D/f'lines/{i}.mp3').stat().st_size>2000: break
        except Exception as e: print('retry',e); await asyncio.sleep(2)
    af='silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse,chorus=0.8:0.9:20:0.15:0.25:2,highpass=f=90'
    subprocess.run(['ffmpeg','-v','error','-y','-i',str(D/f'lines/{i}.mp3'),'-af',af,'-ar',str(SR),'-ac','1',str(D/f'lines/{i}.wav')])
    d=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',str(D/f'lines/{i}.wav')]))
    return dict(id=i,text=txt,dur=round(d,2))
async def main():
    out=[]; t=0
    for i,txt,g in T:
        o=await one(i,txt); t+=g; o['t']=round(t,2); t+=o['dur']; out.append(o)
    DUR=t+1.6
    vo=np.zeros(int(DUR*SR),np.float32)
    for o in out:
        r=subprocess.run(['ffmpeg','-v','error','-i',str(D/f"lines/{o['id']}.wav"),'-f','f32le','-'],capture_output=True); a=np.frombuffer(r.stdout,np.float32)
        s=int(o['t']*SR); vo[s:s+len(a)]+=a[:len(vo)-s]
    fr=SR//30; n=len(vo)//fr; env=np.sqrt((vo[:n*fr].reshape(n,fr)**2).mean(1)); env=np.clip(env/ (np.percentile(env[env>0],95)+1e-6),0,1)
    vo.tofile(D/'voice.f32')
    (D/'lines.json').write_text(json.dumps(dict(lines=out,dur=round(DUR,2),env=[round(float(x),2) for x in env])))
    print([(o['id'],o['t'],o['dur']) for o in out],'DUR',DUR)
asyncio.run(main())
