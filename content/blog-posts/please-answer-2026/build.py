"""Rebuild ../please-answer-2026.html from the .md next to it:  python3 build.py"""
import re, os
from markdown_it import MarkdownIt
D=os.path.dirname(os.path.abspath(__file__)); N=os.path.basename(D); BASE=os.path.dirname(D)
src=open(f'{BASE}/{N}.md').read()
md=MarkdownIt('commonmark')
title=re.search(r'^# (.+)$',src,re.M).group(1)
DESC='一位同学问：AI 的自主科研能力越来越强，我对它所做工作的理解却越来越低，该怎么办？从本科生到毕业多年的研究者，各自写下了自己的回答。'
intro=md.render(re.search(r'(?ms)^# .+?\n(.*?)(?=^## )',src).group(1).strip())
P=[]
for s in re.split(r'(?m)^(?=## <img )',src)[1:]:
    h,b=s.split('\n',1); m=re.match(r'## <img src="([^"]+)"[^>]*> ([^（]+)(?:（(.+)）)?$',h.strip())
    img,name,lab=m.group(1),m.group(2).strip(),m.group(3) or ''
    w=re.match(r'\[(.+)\]\((.+)\)$',name); name,url=w.groups() if w else (name,'')  # [name](personal website)
    b=re.sub(r'(?<![<(\[])(https?://[A-Za-z0-9._~:/?#@!$&*+,;=%-]+)',r'<\1>',b.strip())
    P.append(dict(img=img,name=name,url=url,lab=lab,raw=b,html=md.render(b).replace("<p>（后续补充）",'<p class="add">（后续补充）').replace("<p>补一条",'<p class="add">补一条')))
q,A=P[0],P[1:]
for i,a in enumerate(A):
    a['id']=f'a{i+1}'; m=re.match(r'PhD ([+-]\d+(?:\.\d+)?) 年(（[^）]*）)?(?:，(.+))?$',a['lab'])
    if m:
        y=float(m.group(1)); a.update(sub=f'PhD {m.group(1)} 年{m.group(2) or ""}',city=m.group(3) or '',cls='post' if y>=0 else 'pre',y=y)
    elif a['name']=='格格巫': a.update(sub=a['lab'],city='',cls='ai')
    else: raise SystemExit(f"label not understood: {a['name']} {a['lab']}")
for a in A:
    if a['cls']=='ai': a['html']='<details><summary><span class="o">展开回答</span><span class="c">收起回答</span></summary>\n'+a['html']+'</details>\n'
# Timeline, in slots of one avatar width: one slot per year, stretched where a year has so many people that two rows need more room
Y=sorted({a['y'] for a in A if 'y' in a},reverse=True); G={y:[a for a in A if a.get('y')==y] for y in Y}
W={y:(len(G[y])+1)//2-1 for y in Y}; X={Y[0]:W[Y[0]]/2}
for u,v in zip(Y,Y[1:]): X[v]=X[u]+max(u-v,1+(W[u]+W[v])/2)
def pos(y):
    for u,v in zip(Y,Y[1:]):
        if u>=y>=v: return X[u]+(X[v]-X[u])*(u-y)/(u-v)
for y in Y:
    n=len(G[y])
    for i,a in enumerate(G[y]): a['slot']=X[y]-W[y]/2+(i//2 if n%2==0 else i/2)
AI=X[Y[-1]]+W[Y[-1]]/2+1; SL=AI+1
for a in A: a.setdefault('slot',AI)
seen=[]; nodes=''
for a in A:
    k=0  # lowest row where no avatar is less than one slot away
    while any(j==k and abs(t-a["slot"])<1 for t,j in seen): k+=1
    seen.append((a["slot"],k))
    nodes+=f'<a class="node {a["cls"]}" href="#{a["id"]}" style="left:{(a["slot"]+.5)/SL*100:.3f}%;--k:{k}"><img src="{a["img"]}" alt=""><span>{a["name"].split()[0]}</span></a>\n'
if max(k for _,k in seen)>1: print('WARNING: more than two rows on the timeline')
ticks=''.join(f'<i style="left:{(pos(y)+.5)/SL*100:.3f}%"{" class=zero" if y==0 else ""}>{"拿到 PhD" if y==0 else ("+" if y>0 else "−")+str(abs(y))+" 年"}</i>' for y in (15,10,5,0,-6))
ticks+=f'<i style="left:{(AI+.5)/SL*100:.3f}%">AI</i>'
for a in A: a['link']=f'<a href="{a["url"]}" title="{a["name"]}的网站">{a["name"]}</a>' if a['url'] else a['name']
arts=''.join(f'''<article id="{a["id"]}" class="{a["cls"]}">
<header><div class="who"><img src="{a["img"]}" alt=""><div><h2>{a["link"]}</h2><p><b>{a["sub"]}</b>{"<br>"+a["city"] if a["city"] else ""}</p></div></div></header>
<div class="body">
{a["html"]}</div>
</article>
''' for a in A)
rail=f'<a href="#q" class="ai" title="问题" aria-label="问题"><img src="{q["img"]}" alt=""></a>'+''.join(f'<a href="#{a["id"]}" class="{a["cls"]}" title="{a["name"]}" aria-label="{a["name"]}"><img src="{a["img"]}" alt=""></a>' for a in A)
CSS='''
/* --u: 1px, smaller when the window is narrower than the timeline, so the whole timeline always fits */
:root{--bg:#F4F7F9;--panel:#FFFFFF;--ink:#12202B;--mut:#546371;--line:#C9D4DB;--post:#0C5C70;--pre:#B0420C;--ai:#12202B;color-scheme:light dark}
@media(prefers-color-scheme:dark){:root{--bg:#0E161C;--panel:#16212A;--ink:#E3EBF0;--mut:#9AAAB6;--line:#2C3B46;--post:#63C3D8;--pre:#F2935A;--ai:#E3EBF0}}
*{box-sizing:border-box}html{scroll-behavior:smooth}
body{margin:0;background:var(--bg);color:var(--ink);font:18px/1.9 "PingFang SC","Noto Sans SC","Microsoft YaHei",sans-serif;overflow-wrap:break-word}
.post{--c:var(--post)}.pre{--c:var(--pre)}.ai{--c:var(--ai)}
.wrap{max-width:1180px;margin:0 auto;padding:0 32px}
h1{font-family:"Songti SC","Noto Serif SC","STSong",serif}
.top{padding:72px 0 0}
h1 span{display:inline-block}h1{margin:0;text-align:center;text-wrap:balance;font-size:clamp(30px,4.9vw,60px);line-height:1.32;font-weight:900}
.intro{max-width:41em;margin:36px auto 0;padding:0 48px}.intro p{margin:0}.intro a{color:var(--post)}
.ask{max-width:41em;margin:32px auto 0;background:var(--panel);border-radius:6px;padding:40px 48px}
.intro,.ask,.body{text-align:justify;text-autospace:normal;text-spacing-trim:trim-start;line-break:strict;hanging-punctuation:allow-end}
.ask p{margin:0 0 1.15em}.ask p:last-child{margin:0}
.asker{display:flex;flex-direction:column;align-items:center;gap:8px;margin-top:40px}.asker a{line-height:0;border-radius:50%}.asker img{width:72px;height:72px;border-radius:50%;transition:transform .2s}.asker a:hover img,.asker a:focus-visible img{transform:scale(1.1)}.ask{scroll-margin-top:32px}
.scroll{container-type:inline-size}.fan{--u:min(1px,100cqw/1116);position:relative;height:400px}
.fan svg{position:absolute;inset:0;width:100%;height:100%}.fan path{fill:none;stroke:var(--c);stroke-width:1.6;opacity:.55;transition:opacity .2s,stroke-width .2s}.fan path.on{opacity:1;stroke-width:3.5}
.node{position:absolute;bottom:calc(64px + var(--k)*84*var(--u));transform:translateX(-50%);display:flex;flex-direction:column;align-items:center;color:var(--ink);text-decoration:none;font-size:calc(14*var(--u));line-height:calc(24*var(--u));white-space:nowrap}
.node img{width:calc(42*var(--u));height:calc(42*var(--u));border-radius:50%;border:3px solid var(--c);background:var(--panel);object-fit:cover;transition:transform .2s}.node:hover img,.node:focus-visible img{transform:scale(1.18)}
.node span{background:var(--bg);padding:0 3px}
.axis{position:absolute;left:0;right:0;bottom:44px;height:2px;background:var(--ink)}.axis i{position:absolute;top:8px;transform:translateX(-50%);font-style:normal;font-size:max(11px,14*var(--u));line-height:22px;color:var(--mut);white-space:nowrap}
.axis i::before{content:"";position:absolute;left:50%;top:-13px;width:2px;height:10px;background:var(--ink)}.axis .zero{color:var(--ink);font-weight:600}
.rail{position:sticky;top:0;z-index:5;background:var(--bg);border-bottom:1px solid var(--line);margin-top:32px}
.rail .wrap{display:flex;gap:6px;justify-content:safe center;padding-top:10px;padding-bottom:10px;overflow-x:auto}
.rail a{flex:none;border-radius:50%;border:3px solid transparent;line-height:0;opacity:.5;transition:opacity .2s}.rail a:hover,.rail a.on{opacity:1}.rail a.on{border-color:var(--c)}.rail img{width:32px;height:32px;border-radius:50%;object-fit:cover}
article{display:grid;grid-template-columns:280px minmax(0,1fr);gap:64px;padding:80px 0;border-bottom:1px solid var(--line);scroll-margin-top:58px}
article:last-of-type{border:0}article header{position:sticky;top:92px;align-self:start}
.who{display:flex;gap:16px;align-items:center}.who img{width:72px;height:72px;border-radius:50%;object-fit:cover;background:var(--panel)}
h2{margin:0;font-size:24px;line-height:1.4}h2 a{color:inherit;text-decoration:underline;text-decoration-color:var(--c);text-decoration-thickness:2px;text-underline-offset:6px}h2 a:hover{color:var(--c)}.who p{margin:2px 0 0;font-size:14px;line-height:1.6;color:var(--mut)}.who b{color:var(--c);font-size:17px}
.body{max-width:37em}.body>p{margin:0 0 1.25em}.body>:last-child{margin-bottom:0}.body hr{margin:2em 0 1.2em;border:0;border-top:1px dashed var(--mut)}.body .add{margin-top:2em;padding-top:1.2em;border-top:1px dashed var(--mut)}.body>:first-child{margin-top:0}
blockquote{margin:2em 0 1em;padding:16px 22px;background:var(--panel);border-radius:4px;color:var(--mut)}blockquote p{margin:0}
.body ul,.body ol{padding-left:1.5em;margin:0 0 1.1em}.body li{margin-bottom:.7em;padding-left:.3em}.body li p{margin:0}details p{margin:0 0 1.25em}details p:last-child{margin-bottom:0}summary{cursor:pointer;width:fit-content;padding:6px 0;color:var(--c);font-weight:600;text-align:left}details[open] summary{margin-bottom:.8em}details[open] .o,details:not([open]) .c{display:none}.body li::marker{color:var(--c);font-weight:600}.body a{color:var(--c);word-break:break-all}
footer{padding:32px 0 72px;color:var(--mut);font-size:14px;border-top:3px solid var(--ink)}
:focus-visible{outline:3px solid var(--post);outline-offset:3px}
@media(max-width:820px){.wrap{padding:0 20px}.top{padding-top:40px}.ask{padding:24px 20px}.intro{padding:0}body{font-size:17px}.intro,.ask,.body{text-align:left}article{grid-template-columns:minmax(0,1fr);gap:28px;padding:52px 0}article header{position:static;display:flex;justify-content:space-between;align-items:center;gap:12px}.rail .wrap{gap:10px;justify-content:flex-start;scrollbar-width:none}.rail .wrap::-webkit-scrollbar{display:none}
.asker,.scroll{display:none}.who img{width:60px;height:60px}}
@media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}*{transition:none!important}}
@media print{.rail{display:none}article header{position:static}}
'''
JS='''
const fan=document.querySelector('.fan'),svg=fan.querySelector('svg'),nodes=[...fan.querySelectorAll('.node')],calm=matchMedia('(prefers-reduced-motion: reduce)').matches;
let first=true;
function draw(){const f=fan.getBoundingClientRect(),x0=f.width/2;if(!x0)return;svg.innerHTML='';
 nodes.forEach((n,i)=>{const r=n.querySelector('img').getBoundingClientRect(),x=r.left-f.left+r.width/2,y=r.top-f.top;
  const p=document.createElementNS('http://www.w3.org/2000/svg','path');p.setAttribute('class',n.classList[1]);p.setAttribute('d',`M${x0},6 C${x0},${y*.62} ${x},${y*.3} ${x},${y}`);svg.append(p);
  if(first&&!calm){const L=p.getTotalLength();p.animate([{strokeDasharray:L,strokeDashoffset:L},{strokeDasharray:L,strokeDashoffset:0}],{duration:1100,delay:i*60,easing:'ease-out',fill:'backwards'})}
  n.onmouseenter=n.onfocus=()=>p.classList.add('on');n.onmouseleave=n.onblur=()=>p.classList.remove('on')});first=false}
new ResizeObserver(draw).observe(fan);
const links=new Map([...document.querySelectorAll('.rail a')].map(a=>[a.hash.slice(1),a]));
const io=new IntersectionObserver(es=>es.forEach(e=>{const a=links.get(e.target.id);a.classList.toggle('on',e.isIntersecting);if(e.isIntersecting){const w=a.parentNode;w.scrollTo({left:a.offsetLeft-w.offsetLeft-(w.clientWidth-a.offsetWidth)/2,behavior:calm?'auto':'smooth'})}}),{rootMargin:'-30% 0px -69% 0px'});
document.querySelectorAll('article,.ask').forEach(a=>io.observe(a));
'''
page=f'''<!DOCTYPE html>
<html lang="zh-CN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{title}</title><meta name="description" content="{DESC}"><meta property="og:type" content="article"><meta property="og:title" content="{title}"><meta property="og:description" content="{DESC}"><style>{CSS}</style></head><body>
<div class="wrap"><section class="top"><h1>{"".join(f"<span>{s}</span>" for s in re.findall("[^：]+：?",title))}</h1>
<div class="intro">{intro}</div><div class="ask" id="q">{q["html"]}</div>
<div class="asker"><a href="#q" title="回到问题" aria-label="回到问题"><img src="{q["img"]}" alt=""></a></div></section>
<div class="scroll"><nav class="fan" aria-label="按年级排列的回答者"><svg aria-hidden="true"></svg>{nodes}<div class="axis">{ticks}</div></nav></div></div>
<nav class="rail" aria-label="跳到某位的回答"><div class="wrap">{rail}</div></nav>
<main class="wrap">{arts}</main>
<div class="wrap"><footer>PhD 后面的数字：正数是拿到 PhD 后的年数，负数是距离拿到 PhD 的年数。</footer></div>
<script>{JS}</script></body></html>'''
page=page.replace('<a href="http','<a target="_blank" rel="noopener" href="http')  # links to other pages open in a new tab
open(f'{BASE}/{N}.html','w').write(page); print('wrote',len(A),'answers',len(page))
