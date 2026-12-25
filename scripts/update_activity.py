import random
from xml.sax.saxutils import escape
O=''
INK,ROSE,GOLD,LINE,PINK='#3b1f22','#8a4a52','#c49a52','#d9bd8c','#f8dedb'
def T(x,y,s,sz=16,c=INK,i=0,b=0,a='start',w=0,ls=0):
    e=(f' textLength="{w}" lengthAdjust="spacingAndGlyphs"' if w else '')+(' font-style="italic"' if i else '')+(' font-weight="bold"' if b else '')+(f' letter-spacing="{ls}"' if ls else '')
    return f'<text x="{x}" y="{y}" font-size="{sz}" fill="{c}" text-anchor="{a}"{e}>{escape(s)}</text>'
def R(x,y,w,h,f='#fdf5ee',s=LINE,r=12,cls=''):
    return f'<rect class="{cls}" x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" stroke="{s}"/>'
def P(d,c=ROSE,sw=2,f='none',cls=''):
    return f'<path class="{cls}" d="{d}" fill="{f}" stroke="{c}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round"/>'
def star(x,y,r=8): return f'<g class="a tw" style="animation-delay:-{(x+y)%9/2}s">'+P(f'M{x} {y-r}Q{x} {y} {x+r} {y}Q{x} {y} {x} {y+r}Q{x} {y} {x-r} {y}Q{x} {y} {x} {y-r}Z',GOLD,1,GOLD)+'</g>'
ICON={'user':'M0-10a5 5 0 1 0 .1 0M-9 10q0-10 9-10t9 10z','stack':'M0-10l11 5-11 5-11-5zM-11 1l11 5 11-5M-11 6l11 5 11-5','rocket':'M-7 7q1-12 17-17-4 16-17 17zM-6 1l-5 0 5-6M-1 6l0 5 6-5M-10 10l4-4','case':'M-11-5h22v15h-22zM-4-5v-5h8v5M-11 2h22','cap':'M-13-4l13-6 13 6-13 6zM-7 0v7q7 5 14 0v-7','git':'M-6-8v16M-6 8a3 3 0 1 0 .1 0M-6-10a3 3 0 1 0 .1 0M7-7a3 3 0 1 0 .1 0M7-3q0 8-13 8','send':'M-11-1l22-10-8 22-4-9zM-1 2l12-13','code':'M-6-8l-8 8 8 8M6-8l8 8-8 8M3-11l-6 22','screen':'M-13-10h26v17h-26zM0 7v6M-7 13h14','server':'M-11-11h22v6h-22zM-11-3h22v6h-22zM-11 5h22v6h-22z','db':'M-10-8a10 4 0 1 0 20 0a10 4 0 1 0-20 0v16a10 4 0 0 0 20 0v-16M-10 0a10 4 0 0 0 20 0','cloud':'M-8 8a6 6 0 0 1 0-12a9 9 0 0 1 17 1a5.5 5.5 0 0 1-1 11z','tool':'M10-7l-5 5-4-4 5-5a7 7 0 0 0-8 9l-10 10 4 4 10-10a7 7 0 0 0 8-9z','mail':'M-11-7h22v15h-22zM-11-7l11 9 11-9','link':'M-3 3l6-6M-1-6l3-3a5 5 0 0 1 7 7l-3 3M1 6l-3 3a5 5 0 0 1-7-7l3-3','out':'M2-9h7v7M9-9l-9 9M-3-7h-6v16h16v-6'}
def I(n,x,y,s=1,c=ROSE): return f'<g transform="translate({x} {y}) scale({s})">{P(ICON[n],c)}</g>'
def head(x,y,icon,title,w,pill=None,right=0):
    o=R(x+24,y+6,44,40,PINK,'none')+I(icon,x+46,y+26)+T(x+78,y+35,title,28,i=1,b=1,w=w)
    return o
CSS='''text{font-family:Lora,'Source Serif 4',Georgia,serif}
.a{transform-box:fill-box;transform-origin:center}
.in{animation:in 1.4s cubic-bezier(.22,1,.36,1) both}@keyframes in{from{opacity:0;transform:translateY(10px)}}
.draw{stroke-dasharray:1;animation:draw 2.4s ease-in-out both}@keyframes draw{from{stroke-dashoffset:1}}
.grow{transform-origin:left;animation:grow 2s cubic-bezier(.22,1,.36,1) both}@keyframes grow{from{transform:scaleX(0)}}
.tw{animation:tw 4.5s ease-in-out infinite}@keyframes tw{50%{opacity:.35;transform:scale(.7) rotate(20deg)}}
.drift{animation:drift 12s ease-in-out infinite}@keyframes drift{50%{transform:translate(10px,-5px)}}
.float{animation:float 6s ease-in-out infinite}@keyframes float{50%{transform:translateY(-3px)}}
.wave{animation:wave 7s ease-in-out infinite}@keyframes wave{50%{opacity:.45}}
.ring{animation:ring 3.6s ease-out infinite}@keyframes ring{0%{opacity:.7;transform:scale(1)}70%,100%{opacity:0;transform:scale(2.4)}}
.glow{animation:glow 9s ease-in-out infinite}@keyframes glow{0%,28%,100%{filter:none;stroke:#e6cfae}12%{filter:drop-shadow(0 0 6px #ebb0b0);stroke:#cf8d93}}
.shim{animation:shim 5s ease-in-out infinite}@keyframes shim{from{transform:translateX(-80px)}to{transform:translateX(470px)}}
@media (prefers-reduced-motion:reduce){*{animation:none!important}.ring,.shim{opacity:0}}'''
def save(n,x,y,w,h,body):
    open(O+f'assets/{n}.svg','w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x} {y} {w} {h}" width="{w}" height="{h}"><style>{CSS}</style>{body}</svg>')
def D(d,c=GOLD,sw=1,t=0): return f'<path class="draw" style="animation-delay:{t}s" pathLength="1" d="{d}" fill="none" stroke="{c}" stroke-width="{sw}"/>'
def ring(x,y,t=0): return f'<circle class="a ring" style="animation-delay:{t}s" cx="{x}" cy="{y}" r="6" fill="none" stroke="{GOLD}"/>'
def card(x,y,w,h): return R(x,y,w,h,'#fdf6f0',LINE,14)
def rule(x,y,w): return D(f'M{x} {y}h{w}','#ead8bd',1,.3)
def G(c,b,d=0): return f'<g class="a {c}" style="animation-delay:{d}s">{b}</g>'
# ---- live GitHub card ----
import os,json,datetime,urllib.request
Q='''query($u:String!){user(login:$u){
contributionsCollection{contributionCalendar{totalContributions weeks{contributionDays{date weekday contributionLevel}}}}
repositories(first:100,ownerAffiliations:OWNER,isFork:false,privacy:PUBLIC,orderBy:{field:PUSHED_AT,direction:DESC}){nodes{languages(first:10){edges{size node{name}}}}}}}'''
def fetch():
    token=os.environ.get('GITHUB_TOKEN')
    if not token: return None
    req=urllib.request.Request('https://api.github.com/graphql',json.dumps({'query':Q,'variables':{'u':os.environ.get('GH_USER','ishap222')}}).encode(),{'Authorization':'bearer '+token,'User-Agent':'profile-card'})
    res=json.load(urllib.request.urlopen(req,timeout=30))
    if res.get('errors'): raise SystemExit(res['errors'])
    return res['data']['user']
def render(user):
    cols=['#f9e3df','#f2cbc8','#e3a6a8','#c4737a','#a2525c']
    lv=dict(zip(['NONE','FIRST_QUARTILE','SECOND_QUARTILE','THIRD_QUARTILE','FOURTH_QUARTILE'],cols))
    b=card(545,743,891,209)+head(545,739,'git','GitHub Activity / Coding Journey',386)
    for y,d in [(839,'Mon'),(862,'Wed'),(885,'Fri')]: b+=T(577,y,d,12)
    total=None; langs={}
    if user:
        cal=user['contributionsCollection']['contributionCalendar']; total=cal['totalContributions']
        weeks=cal['weeks'][-53:]; last=None; lx=-99
        for c,w in enumerate(weeks):
            if not w['contributionDays']: continue
            x=612+c*9
            first=datetime.date.fromisoformat(w['contributionDays'][0]['date'])
            if first.month!=last:
                same=sum(1 for ww in weeks[c:c+3] if ww['contributionDays'] and datetime.date.fromisoformat(ww['contributionDays'][0]['date']).month==first.month)
                if (c>0 or same>=3) and x-lx>=24 and c<51: b+=T(x,814,first.strftime('%b'),12); lx=x
                last=first.month
            for d in w['contributionDays']:
                b+=G('in',R(x,820+d['weekday']*11.5,7.5,9.5,lv[d['contributionLevel']],'none',2),.3+c*.035)
        for repo in user['repositories']['nodes']:
            for e in repo['languages']['edges']:
                if e['size']>0:
                    n=e['node']['name']; langs[n]=langs.get(n,0)+e['size']
    else:
        for c in range(53):
            for r in range(7): b+=R(612+c*9,820+r*11.5,7.5,9.5,cols[0],'none',2)
    msg='Waiting for the first update' if total is None else f'{total} contributions in the last year'
    b+=T(592,927,msg,13,i=1)+T(934,927,'Less',13)+''.join(R(965+k*16,917,12,12,c,'none',2) for k,c in enumerate(cols))+T(1048,927,'More',13)
    b+=P('M1113 803v130',LINE,1)+I('stack',1150,808,.8)+T(1175,814,'Top Skills / Language Activity',15.5,i=1,b=1,w=219)
    whole=sum(langs.values())
    for k,(n,v) in enumerate(sorted(langs.items(),key=lambda x:-x[1])[:4]):
        y=842+k*25; pct=round(v*100/whole)
        b+=T(1137,y+5,n,14,w=76 if len(n)>10 else 0)+R(1220,y-5,137,11,'#f3dfda','none',5)+G('grow',R(1220,y-5,max(3,pct*1.37),11,'#d29096','none',5),.6+k*.25)+T(1413,y+5,f'{pct}%',14,a='end')
    if not langs: b+=T(1137,856,'No language data yet',14,i=1)
    save('github',537,737,911,222,b)
render(fetch())
