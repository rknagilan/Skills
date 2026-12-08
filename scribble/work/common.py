def BAR(u): return f'<div class="bar"><i class="dot" style="background:#ff5f57"></i><i class="dot" style="background:#febc2e"></i><i class="dot" style="background:#28c840"></i><div class="url">🔒 {u}</div></div>'
HOST_TL='''
gsap.set('#host',{x:POS[ORDER[0]][0],y:POS[ORDER[0]][1]});tl.fromTo('#host',{y:2100},{y:POS[ORDER[0]][1],duration:.7,ease:'back.out(1.4)'},0);
ORDER.slice(1).forEach(k=>{const p=POS[k],c=S[k];tl.to('#host',{keyframes:[{y:'-=260',x:(p[0]+540)/2,duration:.28,ease:'power2.out'},{x:p[0],y:p[1],duration:.32,ease:'power2.in'}]},c-.1);});
tl.fromTo('#prog',{width:0},{width:1080,duration:END,ease:'none'},0);
'''
HEADER='''
const tl=gsap.timeline({paused:true});
const punch=(t,a=1)=>{tl.to(HS,{punch:a,duration:.12,ease:'power2.out'},t);tl.to(HS,{punch:0,duration:.6,ease:'power2.inOut'},t+.18);};
const flash=t=>tl.fromTo('#flash',{opacity:.7},{opacity:0,duration:.25,immediateRender:false},t);
const stampIn=(id,t,rot)=>tl.fromTo(id,{autoAlpha:0,scale:3,rotation:rot-30},{autoAlpha:1,scale:1,rotation:rot,duration:.3,ease:'power4.out',immediateRender:false},t);
const pop=(id,t)=>tl.fromTo(id,{autoAlpha:0,scale:.3},{autoAlpha:1,scale:1,duration:.35,ease:'back.out(2.6)',immediateRender:false},t);
ORDER.forEach((k,i)=>{if(SHARE[k])return;let end=NX(k);if(EXT[k])end=NX(EXT[k]);tl.set(CARD[k],{autoAlpha:1},S[k]);tl.set(CARD[k],{autoAlpha:0},end);
 if(i>0){const c=S[k];['#wpA','#wpB','#wpC'].forEach((w,j)=>tl.fromTo(w,{x:0},{x:3500,duration:.5,ease:'power2.inOut',immediateRender:false},c-.3+j*.06));}});
ORDER.forEach(k=>{tl.set('#strapT',{textContent:STRAP[k]},S[k]);tl.fromTo('#strapT',{clipPath:'inset(0 100% 0 0)'},{clipPath:'inset(0 0% 0 0)',duration:.35,ease:'power2.out',immediateRender:false},S[k]+.05);});
'''
