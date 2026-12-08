import json,sys
sys.path.insert(0,'..')
from common import *
c={}
c['strap0']='GTA 6 · ONLINE RUMOR'
c['src']='sources: hothardware · cosmicbook.news · gamescard · Rockstar has confirmed none of this'
dots=''.join(f'<i class="dt" id="d{i}" style="position:absolute;left:{40+(i%20)*44}px;top:{(i//20)*44}px;width:30px;height:30px;border-radius:50%;background:{"#9dff6a" if i<30 else "#ffd23f"}"></i>' for i in range(100))
c['cards']=f'''
 <div class="card" id="k_hook">
  <div class="shot" style="border:16px solid #1c1c21;border-radius:30px;background:#000"><div class="vp" style="height:640px"><img id="h_img" src="web/g_an-extended-look.jpg" style="height:640px;width:auto;margin-left:-120px">
    <div class="abs mono lbl" id="h_v" style="left:22px;top:18px;font-size:46px;color:#9dff6a;background:rgba(0,0,0,.6);padding:4px 14px;border-radius:10px">PLAYERS: 30</div>
    <div class="abs mono" style="right:22px;top:24px;font-size:24px;color:#fff;background:rgba(0,0,0,.6);padding:6px 14px;border-radius:10px">GTA 6 Online · rumor</div></div></div>
  <div class="stamp" id="h_q" style="right:-10px;top:520px;color:#ffd23f;font-size:130px;transform:rotate(-8deg)">100?!</div>
 </div>
 <div class="card" id="k_rumor">
  <div class="bro">{BAR('hothardware.com/news/gta-6-online-rumor-100-player-40-standalone')}<div class="vp" style="height:530px"><img id="r_img" src="web/hot.jpg" style="width:960px;margin-top:-150px">
   <svg class="abs" style="left:0;top:0" width="960" height="640"><rect id="r_box" x="90" y="70" width="540" height="100" rx="12" fill="none" stroke="#ffd23f" stroke-width="8"/></svg></div></div>
  <div class="abs" id="r_c" style="left:20px;top:700px"><span class="chip" style="background:#ff2d55">LEAKER CLAIM</span></div>
  <div class="stamp" id="r_st" style="right:0;top:620px;color:#ff3b5c;font-size:80px;transform:rotate(-8deg)">NOT CONFIRMED</div>
 </div>
 <div class="card" id="k_big">
  <div class="shot" style="height:700px;background:#141418;position:relative">
   <div class="mono" style="position:absolute;left:40px;top:30px;font-size:30px;color:#a9a9b3">LOBBY SIZE</div>
   <div class="lbl mono" id="b_num" style="position:absolute;left:40px;top:70px;font-size:190px;line-height:1;color:#fff">30</div>
   <div class="lbl" style="position:absolute;right:40px;top:150px;font-size:60px;color:#ffd23f">players</div>
   <div style="position:absolute;left:0;top:330px;width:960px">{dots}</div></div>
  <div class="abs" id="b_c" style="left:240px;top:740px"><span class="chip" style="background:#ff2d55">REPORTED TARGET: 96</span></div>
 </div>
 <div class="card" id="k_hunt">
  <div class="bro">{BAR('cosmicbook.news/gta-6-online-leak')}<div class="vp" style="height:640px"><img id="hu_img" src="web/cosmic.jpg" style="width:960px">
   <svg class="abs" style="left:0;top:0" width="960" height="640"><rect id="hu_box" x="10" y="85" width="900" height="120" rx="12" fill="none" stroke="#ffd23f" stroke-width="8"/></svg></div></div>
  <div class="abs" id="hu_c" style="left:20px;top:700px"><span class="chip" style="background:#ff2d55">HUNT 1v1 · reportedly</span></div>
 </div>
 <div class="card" id="k_price">
  <div class="shot" style="height:560px;background:linear-gradient(135deg,#2a2308,#0d0b03);position:relative;display:flex;flex-direction:column;align-items:center;justify-content:center">
   <div class="mono" style="font-size:34px;color:#ffd23f">STANDALONE · REPORTED</div>
   <div class="lbl mono" id="p_num" style="font-size:230px;line-height:1.1;color:#fff">$00.00</div></div>
  <div class="stamp" id="p_st" style="left:150px;top:420px;color:#ff3b5c;font-size:100px;transform:rotate(-10deg)">RUMOR</div>
 </div>
 <div class="card" id="k_salt">
  <div class="shot" style="height:560px;position:relative;background:#000"><img src="web/g_launch-trailer.jpg" style="height:560px;margin-left:-80px;filter:brightness(.45)">
   <div class="abs lbl" id="s_t" style="left:0;right:0;top:80px;text-align:center;font-size:150px">🧂</div>
   <div class="abs lbl" style="left:0;right:0;top:300px;text-align:center;font-size:76px;line-height:1.05">Rockstar hasn't<br><span style="color:#ffd23f">announced Online</span></div></div>
  <div class="stamp" id="s_st" style="left:200px;top:470px;color:#ff3b5c;font-size:90px;transform:rotate(-8deg)">UNCONFIRMED</div>
 </div>
 <div class="card" id="k_follow">
  <div class="shot" id="fo_shot" style="height:560px;position:relative"><img src="web/g_screenshotsDesktop.jpg" style="height:560px;margin-left:-60px;filter:brightness(.55)">
   <div class="abs lbl" style="left:0;right:0;top:110px;text-align:center;font-size:64px">GTA 6 Online:<br><span style="color:#ffd23f">what's actually real</span></div>
   <div class="abs lbl" id="fo_btn" style="left:250px;top:360px;width:460px;padding:26px 0;text-align:center;border-radius:60px;background:#ff2d55;font-size:62px;box-shadow:0 16px 0 #a81f3a">Follow</div>
   <svg class="abs" id="fo_cur" width="70" height="90" viewBox="0 0 24 30" style="left:760px;top:520px"><path d="M2 2 L2 24 L8 18 L12 28 L16 26 L12 16 L20 16 Z" fill="#fff" stroke="#000" stroke-width="1.5"/></svg></div>
 </div>'''
c['js_head']='''const KEY=new Set(["100?!","100","rumor.","NOT","30","100.","96.","rounded","Hunt","one-versus-one","reportedly.","reportedly","forty","dollars.","announced","salt.","Follow,","real."]);
const TXT={hook:"Wait. GTA 6 Online could have 100 players?!",rumor:"That's from a leaker, so it's just a rumor.",big:"The leak says lobbies jump from 30 players to 100.",
 ninety:"One report says the target was 96. So 100 is rounded up.",hunt:"There's also a Hunt one-versus-one mode, reportedly.",price:"And reportedly a standalone version for about forty dollars.",salt:"Rockstar hasn't announced GTA 6 Online yet. Grain of salt. Don\'t believe it until they say so.",follow:"Follow, and I'll tell you what's real."};
const CARD={hook:'#k_hook',rumor:'#k_rumor',big:'#k_big',ninety:'#k_big',hunt:'#k_hunt',price:'#k_price',salt:'#k_salt',follow:'#k_follow'};
const SHARE={ninety:1};const EXT={big:'ninety'};
const STRAP={hook:'GTA 6 ONLINE · 100 PLAYERS?',rumor:'RUMOR · NOT CONFIRMED',big:'30 → 100 PLAYERS (CLAIM)',ninety:'REPORTED TARGET · 96',hunt:'HUNT 1v1 MODE (CLAIM)',price:'$39.99 STANDALONE (CLAIM)',salt:'GRAIN OF SALT',follow:'FOLLOW FOR THE TRUTH'};
'''
c['js_face']='''const FACE=[[0,'aha'],[W('hook',6)-.1,'shock'],[S.rumor,'aha'],[W('rumor',5),'ugh'],[S.big,'aha'],[W('big',9),'shock'],[S.hunt,'happy'],[S.price,'aha'],[W('price',7),'shock'],[S.salt,'ugh'],[W('salt',7),'sad'],[S.follow,'happy']];
const ARM=[[0,0],[S.rumor,-75],[S.big,0],[S.ninety,-75],[S.hunt,0],[S.price,0],[S.salt,-75],[W('salt',7),0],[S.follow,'wave']];
const POS={hook:[560,1170],rumor:[-30,1200],big:[580,1200],ninety:[-30,1200],hunt:[-30,1200],price:[580,1200],salt:[-30,1200],follow:[280,1230]};
'''
c['js_fxq']="const FXQ=[['cartoon-pow',W('hook',6)+.05,940,330,2.4],['cartoon-pow',W('big',9),700,700,2.6],['cartoon-pow',W('price',7),540,700,2.6],['implosion',W('salt',7),540,800,3]];"
c['js_tl']=HEADER+'''
// HOOK
tl.from('#k_hook',{rotationX:-75,y:-300,transformOrigin:'50% 0%',duration:.8,ease:'bounce.out'},0);
tl.fromTo('#h_img',{scale:1.0},{scale:1.15,duration:4.5,ease:'none'},0);
tl.to('#h_v',{duration:.8,scrambleText:{text:'PLAYERS: 100',chars:'0123456789',speed:.6}},W('hook',5)-.2);
stampIn('#h_q',W('hook',6)+.05,-8);tl.to('#k_hook',{x:18,duration:.5,ease:'wig'},W('hook',6)+.1);punch(W('hook',6)+.05);flash(W('hook',6)+.05);
// RUMOR
tl.from('#k_rumor',{rotationY:65,x:300,opacity:0,transformOrigin:'100% 50%',duration:.6,ease:'power3.out'},S.rumor+.05);
tl.fromTo('#r_box',{drawSVG:'0%'},{drawSVG:'100%',duration:.5,ease:'power2.out'},S.rumor+.3);

tl.set(['#r_c','#r_st'],{autoAlpha:0},0);pop('#r_c',W('rumor',3)-.1);
stampIn('#r_st',W('rumor',7)-.1,-8);tl.to('#k_rumor',{y:14,duration:.4,ease:'wig'},W('rumor',7));punch(W('rumor',7),.7);
// BIG
tl.set('.dt',{autoAlpha:0},0);tl.set('#d0',{autoAlpha:1},0);
tl.from('#k_big',{rotationY:-60,x:-300,opacity:0,transformOrigin:'0% 50%',duration:.6,ease:'power3.out'},S.big+.05);
tl.fromTo('.dt',{autoAlpha:0,scale:.2},{autoAlpha:1,scale:1,duration:.2,stagger:{each:.012,from:0,amount:.36},ease:'back.out(2)',immediateRender:false},S.big+.3);
const BN={v:30};tl.fromTo(BN,{v:30},{v:100,duration:.9,ease:'power2.in',immediateRender:false,onUpdate:()=>{document.getElementById('b_num').textContent=Math.round(BN.v)}},W('big',8));
tl.to('#b_num',{color:'#ffd23f',scale:1.3,transformOrigin:'0 50%',duration:.2,yoyo:true,repeat:1},W('big',9));
tl.fromTo('.dt',{backgroundColor:'#9dff6a'},{backgroundColor:'#ffd23f',duration:.1,immediateRender:false,stagger:.004},W('big',8));
punch(W('big',9),.8);flash(W('big',9));
tl.set('#b_c',{autoAlpha:0},0);
tl.to(BN,{v:96,duration:.4,ease:'power2.out',onUpdate:()=>{document.getElementById('b_num').textContent=Math.round(BN.v)}},W('ninety',6));
pop('#b_c',W('ninety',6));tl.set('#b_num',{color:'#ff3b5c'},W('ninety',6));punch(W('ninety',6),.6);
// HUNT
tl.from('#k_hunt',{rotationX:60,y:-200,opacity:0,transformOrigin:'50% 0%',duration:.6,ease:'power3.out'},S.hunt+.05);
tl.fromTo('#hu_box',{drawSVG:'0%'},{drawSVG:'100%',duration:.5,ease:'power2.out'},W('hunt',3)-.2);
tl.set('#hu_c',{autoAlpha:0},0);pop('#hu_c',W('hunt',6)-.2);punch(W('hunt',4),.5);
// PRICE
tl.from('#k_price',{scale:.5,opacity:0,duration:.35,ease:'back.out(1.6)'},S.price+.05);
tl.to('#p_num',{duration:.9,scrambleText:{text:'$39.99',chars:'0123456789',speed:.6}},W('price',7)-.4);
tl.to('#p_num',{scale:1.2,color:'#ffd23f',duration:.2,yoyo:true,repeat:1},W('price',8));
tl.set('#p_st',{autoAlpha:0},0);stampIn('#p_st',W('price',8)+.1,-10);punch(W('price',8),.8);flash(W('price',8));
// SALT
tl.from('#k_salt',{rotationX:60,y:-200,opacity:0,transformOrigin:'50% 0%',duration:.6,ease:'power3.out'},S.salt+.05);
tl.set('#s_st',{autoAlpha:0},0);
tl.fromTo('#s_t',{rotation:-25},{rotation:25,duration:.35,yoyo:true,repeat:5,ease:'sine.inOut'},W('salt',7)-.1);
stampIn('#s_st',W('salt',7),-8);tl.to('#k_salt',{y:16,duration:.4,ease:'wig'},W('salt',7));
// FOLLOW
tl.from('#fo_shot',{scale:.6,opacity:0,duration:.5,ease:'back.out(1.6)'},S.follow+.05);
tl.to('#fo_cur',{x:-260,y:-120,duration:.6,ease:'power2.inOut'},S.follow+.3);
tl.to('#fo_btn',{scale:.9,duration:.08,yoyo:true,repeat:1},S.follow+.95);
tl.set('#fo_btn',{textContent:'✓ Following',background:'#2a2a31',boxShadow:'0 16px 0 #101013'},S.follow+1.05);
tl.to(HS,{x:.7,ry:0,duration:.6},S.follow);
tl.to(HS,{spin:360,duration:.6,ease:'power2.inOut'},W('big',9));tl.set(HS,{spin:0},W('big',9)+.65);
tl.to('#host',{scale:1.18,duration:.15,yoyo:true,repeat:1,transformOrigin:'50% 100%'},W('hook',6));
tl.to('#host',{rotation:-12,duration:.2,yoyo:true,repeat:1,transformOrigin:'50% 100%'},W('salt',7));
[W('hook',6),W('rumor',7),W('big',9),W('price',8),W('salt',7)].forEach(b=>tl.fromTo('#glow',{opacity:0,scale:.6},{opacity:1,scale:1.1,duration:.25,yoyo:true,repeat:1,immediateRender:false},b));
'''+HOST_TL
json.dump(c,open('content.json','w'))
