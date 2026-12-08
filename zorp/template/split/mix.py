import numpy as np, subprocess, json, pathlib
D=pathlib.Path(__file__).parent; SR=48000
J=json.loads((D/'lines.json').read_text()); L=J['lines']; DUR=J['dur']
T=[l['t'] for l in L]; E=[l['t']+l['dur'] for l in L]
K=dict(vs=T[1]+0.1,stamp=T[2]+0.9,r0=T[3]+0.2,r1=T[4]+0.2,r2=T[5]+0.2,ang=T[6]-0.1,fas=T[7]-0.1,end=T[8]-0.1)
def load(n):
    r=subprocess.run(['ffmpeg','-v','error','-i',str(D/'snd'/n),'-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True); return np.frombuffer(r.stdout,np.float32).copy()
N=int(DUR*SR); fx=np.zeros(N,np.float32)
vo=np.fromfile(D/'voice.f32',np.float32)[:N]; vo=np.pad(vo,(0,N-len(vo)))
def put(a,t,g,maxd=None):
    a=load(a)
    if maxd: a=a[:int(maxd*SR)]; f=min(len(a),int(.05*SR)); a[-f:]*=np.linspace(1,0,f)
    a=a/(np.abs(a).max()+1e-6); i=int(t*SR); a=a[:max(0,N-i)]; fx[i:i+len(a)]+=a*g
put('a4-paper-sound_LRRrTbf.mp3',K['vs']-0.05,.35,0.7)
put('bubble-pop.mp3',K['vs']+1.2,.35)
put('cinematic-impact.mp3',K['stamp'],.45,1.8); put('audience-gasp.mp3',K['stamp']+0.1,.2)
for k in ('r0','r1','r2'): put('computer-typing.mp3',K[k]+0.1,.18,0.9); put('bubble-pop.mp3',K[k]+0.5,.3)
put('chess-com-check-sound.mp3',K['ang'],.45)
put('bell-ding.mp3',K['fas']+0.1,.2,1.5)
put('a4-paper-sound_LRRrTbf.mp3',K['end']-0.05,.3,0.7)
for i in range(3): put('bubble-pop.mp3',K['end']+0.5+i*0.35,.28)
mu=load('Hidden_Agenda.mp3')[:N]; mu=np.pad(mu,(0,N-len(mu))); mu/=np.abs(mu).max()
env=np.convolve(np.abs(vo),np.ones(int(.25*SR))/int(.25*SR),'same'); duck=np.clip(1-env*7,0.4,1)
fade=np.ones(N); fade[:int(0.8*SR)]=np.linspace(0,1,int(0.8*SR)); fade[-int(1.2*SR):]=np.linspace(1,0,int(1.2*SR))
dip=np.ones(N); a,b=int((K['fas']-0.1)*SR),int((K['fas']+1.4)*SR); dip[a:b]=0.3
out=vo+fx*0.55+mu*0.16*duck*fade*dip; out/=max(1,np.abs(out).max()/0.95)
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-af','loudnorm=I=-14:TP=-1.5','-ar','48000',str(D/'mix.wav')],input=out.astype(np.float32).tobytes()); print('ok')
