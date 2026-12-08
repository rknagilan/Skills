import sys,re,json
d=sys.argv[1]
t=open('/home/user/Skills/scribble/template/short.html',encoding='utf-8').read()
c=json.load(open(f'{d}/content.json'))
A=t[:t.index('<div id="stage">')]
B=t[t.index('<canvas id="fxc"'):t.index('<script>')]
B=re.sub(r'<div id="src">.*?</div>','<div id="src">'+c['src']+'</div>',B)
B=B.replace('GTA 6 · PC PORT NEWS','')
S=t[t.index('<script>'):]
s0=S[:S.index('const KEY=')]
hs=S[S.index('const HS='):]; hs=hs[:hs.index('\n')+1]
mid=S[S.index('const HOSTEL'):S.index('const FXQ=')]
fxat=S[S.index('function fxAt'):S.index('// repo minions')]
caps=S[S.index('// captions'):]
NEWFX='''function rnd(i,k){const x=Math.sin(i*127.1+k*311.7)*43758.5453;return x-Math.floor(x);}
const PAL=['#FFE11A','#ffffff','#4ADE80','#ff3b5c','#FFB020'];
function fxAt(name,t0,cx,cy,sc,t){const a=t-t0;if(a<0||a>1.3)return;const g=FXC;
 const ring=(r0,sp,life,col,lw)=>{if(a>life)return;const p=a/life;g.save();g.globalAlpha=(1-p)*.95;g.strokeStyle=col;g.lineWidth=lw*(1-p)+2;g.beginPath();g.arc(cx,cy,r0+sp*Math.pow(p,.6),0,6.2832);g.stroke();g.restore();};
 if(name==='implosion'){ // confetti shower
  for(let i=0;i<70;i++){const x0=cx+(rnd(i,1)-.5)*900,vy=-500-rnd(i,2)*700,vx=(rnd(i,3)-.5)*500,y=cy+vy*a+1300*a*a,x=x0+vx*a;if(a>1.2)continue;
   g.save();g.globalAlpha=Math.max(0,1-a/1.2);g.translate(x,y);g.rotate(rnd(i,4)*6+a*(rnd(i,5)*14-7));g.fillStyle=PAL[i%5];g.fillRect(-9,-5,18,10);g.restore();}
  return;}
 const col=name==='emp-blast'?'#ff3b5c':'#FFE11A';
 ring(30,420*sc/2.4,.45,col,14);ring(10,260*sc/2.4,.35,'#ffffff',6);
 if(a<.28){g.save();g.globalAlpha=(1-a/.28)*.8;g.strokeStyle='#fff';g.lineWidth=4;for(let i=0;i<26;i++){const an=rnd(i,7)*6.2832,r1=140+a*500,r2=r1+160+rnd(i,8)*260;g.beginPath();g.moveTo(cx+Math.cos(an)*r1,cy+Math.sin(an)*r1);g.lineTo(cx+Math.cos(an)*r2,cy+Math.sin(an)*r2);g.stroke();}g.restore();}
 for(let i=0;i<46;i++){const an=rnd(i,1)*6.2832,sp=260+rnd(i,2)*820,life=.45+rnd(i,3)*.5;if(a>life)continue;const p=a/life,d=sp*(1-Math.pow(1-p,2.2))*.9,x=cx+Math.cos(an)*d,y=cy+Math.sin(an)*d+160*a*a;
  g.save();g.globalAlpha=1-p;g.strokeStyle=PAL[i%5];g.lineWidth=7*(1-p)+2;g.lineCap='round';const L=26*(1-p)+6;g.beginPath();g.moveTo(x,y);g.lineTo(x-Math.cos(an)*L,y-Math.sin(an)*L);g.stroke();g.restore();}
}
'''
js=s0+c['js_head']+hs+c['js_face']+mid+c['js_fxq']+'\n'+NEWFX+c['js_tl']+'\n'+caps
A=A.replace('GTA 6 · PC PORT NEWS',c['strap0'])

open(f'{d}/short.html','w',encoding='utf-8').write((A+'<div id="stage">\n'+c['cards']+'\n</div>\n\n'+B+js).replace('background:#060d1f','background:#1a1a1f'))
