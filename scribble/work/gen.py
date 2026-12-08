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
js=s0+c['js_head']+hs+c['js_face']+mid+c['js_fxq']+'\n'+fxat+c['js_tl']+'\n'+caps
A=A.replace('GTA 6 · PC PORT NEWS',c['strap0'])
open(f'{d}/short.html','w',encoding='utf-8').write(A+'<div id="stage">\n'+c['cards']+'\n</div>\n\n'+B+js)
