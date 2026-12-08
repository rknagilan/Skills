import json,sys
sys.path.insert(0,'..')
from common import *
c={}
c['strap0']='GTA 6 · NEW PATCH'
c['src']='sources: planetgta6 · gtanews.fr · playstationlifestyle · Rockstar Support notes'
row=lambda i,name,top:f'''<div class="abs fxrow" id="f{i}" style="left:0;top:{top}px;width:960px;height:200px;border-radius:28px;background:#141418;box-shadow:0 0 0 3px rgba(255,255,255,.12),0 30px 60px rgba(0,0,0,.6);display:flex;align-items:center;justify-content:space-between;padding:0 44px">
  <div><div class="mono" style="font-size:28px;color:#a9a9b3">STORY MISSION</div><div class="lbl" style="font-size:62px;line-height:1.05">{name}</div></div>
  <div class="lbl" id="f{i}s" style="font-size:54px;padding:14px 30px;border-radius:20px;background:#ff3b5c;color:#fff;white-space:nowrap">BUG</div></div>'''
c['cards']=f'''
 <div class="card" id="k_hook">
  <div class="shot" style="border:16px solid #1c1c21;border-radius:30px;background:#000"><div class="vp" style="height:640px"><img id="h_img" src="web/g_launch-trailer.jpg" style="height:640px;width:auto;margin-left:-80px">
    <div class="abs mono lbl" id="h_v" style="left:22px;top:18px;font-size:46px;color:#9dff6a;background:rgba(0,0,0,.6);padding:4px 14px;border-radius:10px">v0.000.000</div>
    <div class="abs mono" style="right:22px;top:24px;font-size:24px;color:#fff;background:rgba(0,0,0,.6);padding:6px 14px;border-radius:10px">PS5 · Xbox Series X|S</div></div></div>
  <div class="stamp" id="h_q" style="right:-10px;top:520px;color:#ffd23f;font-size:110px;transform:rotate(-8deg)">NEW PATCH</div>
  <div class="stamp" id="h_q2" style="left:-10px;top:60px;color:#ff3b5c;font-size:100px;transform:rotate(7deg)">STUCK?</div>
 </div>
 <div class="card" id="k_update">
  <div class="bro">{BAR('planetgta6.com/en/news/gta-6-update-01-003-001')}<div class="vp" style="height:640px"><img id="u_img" src="web/planet.jpg" style="width:960px">
   <svg class="abs" style="left:0;top:0" width="960" height="640"><rect id="u_box" x="70" y="84" width="650" height="92" rx="12" fill="none" stroke="#ffd23f" stroke-width="8"/></svg></div></div>
  <div class="abs" id="u_c1" style="left:20px;top:700px"><span class="chip" style="background:#ff2d55">DEC 8 · v01.003.001</span></div>
  <div class="abs" id="u_c2" style="right:10px;top:740px"><span class="chip" style="background:#9dff6a;color:#0b0b0d;font-size:52px">PS5 ≈ <span id="u_mb" class="mono">0</span> MB</span></div>
 </div>
 <div class="card" id="k_fix">
  <div class="lbl" style="font-size:44px;color:#ffd23f;margin:0 0 18px 8px;letter-spacing:2px">STORY BLOCKERS</div>
  {row(1,'Fully Catered',70)}{row(2,'Power Play',290)}{row(3,'The Cartel Heist',510)}
  <div class="stamp" id="f_st" style="left:420px;top:730px;color:#9dff6a;font-size:96px;transform:rotate(-8deg)">ALL FIXED</div>
 </div>
 <div class="card" id="k_more">
  <div class="bro">{BAR('gtanews.fr/en/articles/gta-6-update-01-003-001')}<div class="vp" style="height:560px"><img src="web/gtanews.jpg" style="width:1000px;margin-left:-20px"></div></div>
  <div class="abs" id="m_1" style="left:20px;top:600px"><span class="chip" style="background:#76b900;color:#0b0b0d">AUTOSAVES ✓</span></div>
  <div class="abs" id="m_2" style="right:10px;top:660px"><span class="chip" style="background:#9dff6a;color:#0b0b0d">INVISIBLE PLAYERS ✓</span></div>
  <div class="abs" id="m_3" style="left:60px;top:740px"><span class="chip" style="background:#ffd23f;color:#0b0b0d">LOD POP-IN ✓</span></div>
  <div class="stamp" id="m_st" style="left:40px;top:300px;color:#ff3b5c;font-size:76px;transform:rotate(-8deg)">NO NEW CONTENT</div>
 </div>
 <div class="card" id="k_follow">
  <div class="shot" id="fo_shot" style="height:560px;position:relative"><img src="web/g_screenshotsDesktop.jpg" style="height:560px;margin-left:-60px;filter:brightness(.55)">
   <div class="abs lbl" style="left:0;right:0;top:110px;text-align:center;font-size:64px">Every GTA 6 patch:<br><span style="color:#ffd23f">explained fast</span></div>
   <div class="abs lbl" id="fo_btn" style="left:250px;top:360px;width:460px;padding:26px 0;text-align:center;border-radius:60px;background:#ff2d55;font-size:62px;box-shadow:0 16px 0 #a81f3a">Follow</div>
   <svg class="abs" id="fo_cur" width="70" height="90" viewBox="0 0 24 30" style="left:760px;top:520px"><path d="M2 2 L2 24 L8 18 L12 28 L16 26 L12 16 L20 16 Z" fill="#fff" stroke="#000" stroke-width="1.5"/></svg></div>
 </div>'''
c['js_head']='''const KEY=new Set(["patch.","stuck","mission?","1.003.001","today.","small,","600","twice,","crashes","photograph","flip","vanish","autosaves,","invisible","LOD","No","new","content,","Fixes","only.","Follow","patch."]);
const TXT={hook:"GTA 6 just got a patch. Did it fix your stuck mission?",update:"Update 1.003.001 dropped today. It's small, about 600 megabytes on PS5.",fully:"Fully Catered no longer shows up twice, or crashes when you finish it.",
 power:"Power Play? You can photograph the items and flip the whiteboard again.",cartel:"The Cartel Heist? Explosive bags no longer vanish from the van.",more:"Also fixed: autosaves, invisible players, and LOD pop-in.",
 but:"No new content, though. Fixes only.",follow:"Follow for every GTA 6 patch."};
const CARD={hook:'#k_hook',update:'#k_update',fully:'#k_fix',power:'#k_fix',cartel:'#k_fix',more:'#k_more',but:'#k_more',follow:'#k_follow'};
const SHARE={power:1,cartel:1,but:1};const EXT={fully:'cartel',more:'but'};
const STRAP={hook:'GTA 6 · NEW PATCH',update:'UPDATE 01.003.001 · DEC 8',fully:'MISSION FIX · FULLY CATERED',power:'MISSION FIX · POWER PLAY',cartel:'MISSION FIX · CARTEL HEIST',more:'ALSO FIXED',but:'FIXES ONLY',follow:'FOLLOW FOR PATCHES'};
'''
c['js_face']='''const FACE=[[0,'aha'],[W('hook',5),'shock'],[S.update,'happy'],[S.fully,'aha'],[W('fully',3),'happy'],[S.power,'aha'],[W('power',3),'happy'],[S.cartel,'shock'],[W('cartel',5),'happy'],[S.more,'aha'],[S.but,'ugh'],[S.follow,'happy']];
const ARM=[[0,0],[S.update,-75],[S.fully,0],[S.more,-75],[S.but,0],[S.follow,'wave']];
const POS={hook:[560,1170],update:[-30,1200],fully:[580,1200],power:[-30,1200],cartel:[580,1200],more:[-30,1200],but:[580,1200],follow:[280,1230]};
'''
c['js_fxq']="const FXQ=[['cartoon-pow',W('hook',5)+.05,900,330,2.4],['cartoon-pow',W('fully',6)+.05,800,860,2.4],['implosion',W('cartel',7),540,800,3],['cartoon-pow',W('but',4),540,600,2.6]];"
c['js_tl']=HEADER+'''
// HOOK
tl.from('#k_hook',{rotationX:-75,y:-300,transformOrigin:'50% 0%',duration:.8,ease:'bounce.out'},0);
tl.fromTo('#h_img',{scale:1.0},{scale:1.15,duration:4.5,ease:'none'},0);
tl.to('#h_v',{duration:.8,scrambleText:{text:'v1.003.001',chars:'0123456789',speed:.6}},W('hook',2));
stampIn('#h_q',W('hook',5)+.05,-8);tl.to('#k_hook',{x:18,duration:.5,ease:'wig'},W('hook',5)+.1);punch(W('hook',5)+.05);flash(W('hook',5)+.05);
stampIn('#h_q2',W('hook',10),7);punch(W('hook',10),.6);
tl.set('#h_q2',{autoAlpha:0},0);
// UPDATE
tl.from('#k_update',{rotationY:65,x:300,opacity:0,transformOrigin:'100% 50%',duration:.6,ease:'power3.out'},S.update+.05);
tl.fromTo('#u_box',{drawSVG:'0%'},{drawSVG:'100%',duration:.5,ease:'power2.out'},W('update',1)-.2);
tl.fromTo('#u_img',{scale:1},{scale:1.12,duration:4,ease:'none'},S.update);
pop('#u_c1',W('update',3)-.1);
tl.set('#u_c2',{autoAlpha:0},0);pop('#u_c2',W('update',7)-.1);
const MB={v:0};tl.fromTo(MB,{v:0},{v:612,duration:.9,ease:'power2.out',immediateRender:false,onUpdate:()=>{document.getElementById('u_mb').textContent=Math.round(MB.v)}},W('update',7)-.1);
punch(W('update',3),.5);
// FIX rows
tl.set('.fxrow',{autoAlpha:0},0);tl.set('#f_st',{autoAlpha:0},0);
const fixRow=(i,k,fw)=>{tl.fromTo('#f'+i,{autoAlpha:0,x:-500},{autoAlpha:1,x:0,duration:.45,ease:'back.out(1.4)',immediateRender:false},S[k]+.1);
 tl.set('#f'+i+'s',{textContent:'FIXED ✓',background:'#9dff6a',color:'#0b0b0d'},W(k,fw));
 tl.fromTo('#f'+i+'s',{scale:2.2,rotation:-12},{scale:1,rotation:0,duration:.3,ease:'power4.out',immediateRender:false},W(k,fw));
 tl.to('#f'+i,{x:14,duration:.4,ease:'wig'},W(k,fw));punch(W(k,fw),.7);flash(W(k,fw));};
fixRow(1,'fully',3);fixRow(2,'power',3);fixRow(3,'cartel',7);
stampIn('#f_st',W('cartel',9)+.1,-8);
// MORE
tl.set(['#m_1','#m_2','#m_3','#m_st'],{autoAlpha:0},0);
tl.from('#k_more',{rotationX:60,y:-200,opacity:0,transformOrigin:'50% 0%',duration:.6,ease:'power3.out'},S.more+.05);
pop('#m_1',W('more',2));pop('#m_2',W('more',3));pop('#m_3',W('more',6));
stampIn('#m_st',W('but',2)-.1,-8);tl.to('#k_more',{y:14,duration:.4,ease:'wig'},W('but',4));punch(W('but',4),.8);flash(W('but',4));
// FOLLOW
tl.from('#fo_shot',{scale:.6,opacity:0,duration:.5,ease:'back.out(1.6)'},S.follow+.05);
tl.to('#fo_cur',{x:-260,y:-120,duration:.6,ease:'power2.inOut'},S.follow+.3);
tl.to('#fo_btn',{scale:.9,duration:.08,yoyo:true,repeat:1},S.follow+.95);
tl.set('#fo_btn',{textContent:'✓ Following',background:'#2a2a31',boxShadow:'0 16px 0 #101013'},S.follow+1.05);
tl.to(HS,{x:.7,ry:0,duration:.6},S.follow);
tl.to(HS,{spin:360,duration:.6,ease:'power2.inOut'},W('fully',3));tl.set(HS,{spin:0},W('fully',3)+.65);
tl.to('#host',{scale:1.18,duration:.15,yoyo:true,repeat:1,transformOrigin:'50% 100%'},W('hook',5));
tl.to('#host',{rotation:-12,duration:.2,yoyo:true,repeat:1,transformOrigin:'50% 100%'},W('but',4));
[W('hook',5),W('fully',3),W('power',3),W('cartel',7),W('but',4)].forEach(b=>tl.fromTo('#glow',{opacity:0,scale:.6},{opacity:1,scale:1.1,duration:.25,yoyo:true,repeat:1,immediateRender:false},b));
'''+HOST_TL
json.dump(c,open('content.json','w'))
