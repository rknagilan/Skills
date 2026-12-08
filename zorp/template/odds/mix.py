import numpy as np, subprocess, json, pathlib
D=pathlib.Path(__file__).parent; SR=48000
J=json.loads((D/'lines.json').read_text()); L=J['lines']; DUR=J['dur']
T=[l['t'] for l in L]; E=[l['t']+l['dur'] for l in L]
K=dict(card=T[0]+0.2,d1=T[0]+0.5,d2=T[1]+2.6,d3e=T[2]+1.3,d3=T[2]+0.5,d4=T[4]-0.05,stamp=T[4]+0.9,sip=E[5]+0.1,money=T[6]+0.1,end=T[7]-0.2)
def load(n):
    r=subprocess.run(['ffmpeg','-v','error','-i',str(D/'snd'/n),'-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True); return np.frombuffer(r.stdout,np.float32).copy()
N=int(DUR*SR); fx=np.zeros(N,np.float32)
vo=np.fromfile(D/'voice.f32',np.float32)[:N]; vo=np.pad(vo,(0,N-len(vo)))
def put(a,t,g,maxd=None):
    a=load(a)
    if maxd: a=a[:int(maxd*SR)]; f=min(len(a),int(.05*SR)); a[-f:]*=np.linspace(1,0,f)
    a=a/(np.abs(a).max()+1e-6); i=int(t*SR); a=a[:max(0,N-i)]; fx[i:i+len(a)]+=a*g
put('a4-paper-sound_LRRrTbf.mp3',K['card']-0.05,.35,0.7)
put('bubble-pop.mp3',T[0]+0.7,.3); put('bubble-pop.mp3',T[1]+0.1,.3)
for tt in (K['d1'],K['d1']+0.7,K['d1']+1.4): put('chess-com-piece-move.mp3',tt,.4)
put('clock-tick.mp3',T[1]+1.2,.25,1.4)
put('cinematic-impact.mp3',K['d2']+0.3,.5,1.8)
put('chess-com-piece-move.mp3',K['d3'],.4); put('bell-ding.mp3',K['d3e']-0.1,.22,1.2)
put('d-damage-heartbeat-slow.mp3',T[3]-0.2,.45,2.2)
put('cinematic-impact.mp3',K['d4']+0.25,.75,2.5)
put('camera-shutter-01.mp3',K['stamp'],.3)
put('256579__sjnewton__cup-saucer.mp3',T[5]-0.15,.35)
put('drinksip_sfxb.mp3',K['sip']+0.15,.35,1.0)
put('cash-register-cha-ching_6aNWTGV.mp3',K['money']+0.1,.35,1.6)
put('chess-com-check-sound.mp3',K['end']+0.1,.5)
mu=load('Darkling.mp3')[int(0*SR):][:N]; mu=np.pad(mu,(0,N-len(mu))); mu/=np.abs(mu).max()
env=np.convolve(np.abs(vo),np.ones(int(.25*SR))/int(.25*SR),'same'); duck=np.clip(1-env*7,0.4,1)
fade=np.ones(N); fade[:int(0.8*SR)]=np.linspace(0,1,int(0.8*SR)); fade[-int(1.2*SR):]=np.linspace(1,0,int(1.2*SR))
dip=np.ones(N); a,b=int((T[3]-0.2)*SR),int((K['d4']+1.6)*SR); dip[a:b]=0.0; w=int(.4*SR); dip=np.convolve(dip,np.ones(w)/w,'same')
out=vo+fx*0.55+mu*0.16*duck*fade*dip; out/=max(1,np.abs(out).max()/0.95)
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af','loudnorm=I=-14:TP=-1.5','-ar','48000',str(D/'mix.wav')],input=out.astype(np.float32).tobytes()); print('ok')
