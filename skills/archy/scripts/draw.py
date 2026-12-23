# Sketch-style drawing helpers and renderer for project diagrams.
import random, base64, asyncio, math, os
from playwright.async_api import async_playwright
INK,MUTED,BLUE,GREEN,RED,YELLOW,GREY,PANEL='#1e1e1e','#555','#2f6fdd','#2da44e','#d9363e','#f4c430','#c9c9c9','#eee'
S=[]; random.seed(7)

def j(v=1.6): return random.uniform(-v,v)
def path(d,c=INK,w=2,dash=''):
    S.append(f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-dasharray="{dash}"/>')

def seg(x1,y1,x2,y2,c=INK):
    """Hand-drawn line: two slightly different passes."""
    for _ in range(2): path(f'M{x1+j()} {y1+j()} Q{(x1+x2)/2+j(3)} {(y1+y2)/2+j(3)} {x2+j()} {y2+j()}',c,1.6)

def rect(x,y,w,h,fill='#fff',c=INK,hatch=None):
    """Sketch box, optionally hatched at 45 degrees."""
    S.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{fill}"/>')
    if hatch:
        i=f'c{len(S)}'; S.append(f'<clipPath id="{i}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8"/></clipPath><g clip-path="url(#{i})">')
        for k in range(0,int(w+h),8): path(f'M{x+k+j()} {y} L{x+k-h+j()} {y+h}',hatch,2.4)
        S.append('</g>')
    for a in ((x,y,x+w,y),(x+w,y,x+w,y+h),(x+w,y+h,x,y+h),(x,y+h,x,y)): seg(*a,c)

def text(x,y,s,sz=15,c=INK,head=False,bold=False,anchor='start'):
    s=str(s).replace('&','&amp;').replace('<','&lt;')
    S.append(f'<text x="{x}" y="{y}" font-family="{"H" if head else "B"}" font-size="{sz}" font-weight="{700 if head or bold else 400}" fill="{c}" text-anchor="{anchor}">{s}</text>')

def stop(x,y,n,c=BLUE):
    """Numbered circle on the timeline."""
    S.append(f'<circle cx="{x}" cy="{y}" r="25" fill="#fff" stroke="{INK}" stroke-width="2"/><circle cx="{x}" cy="{y}" r="18" fill="{c}"/>')
    text(x,y+7,n,19,'#fff',head=True,anchor='middle')

def spine(x,y1,y2,c=BLUE):
    """Straight hatched timeline behind the stops."""
    path(f'M{x} {y1} V{y2}',c+'38',22); S.append(f'<path d="M{x} {y1} V{y2}" stroke="{c}" stroke-width="22" stroke-dasharray="3 6"/>')
    for o in (-12,12): seg(x+o,y1,x+o,y2)

def pill(right,y,label,c=BLUE):
    w=len(label)*9+26
    S.append(f'<rect x="{right-w}" y="{y}" width="{w}" height="28" rx="14" fill="{c}" opacity="0.13"/>')
    text(right-w/2,y+19,label,14,c,bold=True,anchor='middle')

def arrow(pts,c=INK,dash=''):
    """Orthogonal arrow through the given points."""
    path('M'+' L'.join(f'{x} {y}' for x,y in pts),c,3,dash)
    (a,b),(x,y)=pts[-2],pts[-1]
    if y==b:
        d=1 if x>a else -1; path(f'M{x-11*d} {y-7} L{x} {y} L{x-11*d} {y+7}',c,3)
    else:
        d=1 if y>b else -1; path(f'M{x-7} {y-11*d} L{x} {y} L{x+7} {y-11*d}',c,3)

def logo(file,x,y,size=44,color=None):
    """Official logo, shape untouched, inside a sketch tile."""
    svg=open(file).read()
    if color: svg=svg.replace('<svg ',f'<svg fill="{color}" ',1)
    rect(x,y,size+18,size+18)
    S.append(f'<image x="{x+9}" y="{y+9}" width="{size}" height="{size}" href="data:image/svg+xml;base64,{base64.b64encode(svg.encode()).decode()}"/>')

def render(name,w=1600,h=1000):
    """Writes name.svg and a 2x name.png with embedded fonts."""
    def face(f,p,wt):
        d=base64.b64encode(open(f'node_modules/@fontsource/{p}/files/{p}-latin-{wt}-normal.woff2','rb').read()).decode()
        return f'@font-face{{font-family:{f};font-weight:{wt};src:url(data:font/woff2;base64,{d})}}'
    css=face('H','space-grotesk',700)+face('B','inter',400)+face('B','inter',700)
    svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}"><style>{css}</style><rect width="{w}" height="{h}" fill="#fff"/>{"".join(S)}</svg>'
    open(name+'.svg','w').write(svg)
    async def shot():
        async with async_playwright() as p:
            b=await p.chromium.launch(); g=await b.new_page(viewport={'width':w,'height':h},device_scale_factor=2)
            await g.set_content('<style>body{margin:0}</style>'+svg); await g.evaluate('document.fonts.ready')
            await g.screenshot(path=name+'.png'); await b.close()
    asyncio.run(shot())

def icon_at(name,x,y,size=30):
    """Places an official logo without a tile, if the packages have it."""
    col={'nginx':'#009639','spring':'#6DB33F','springsecurity':'#6DB33F','mysql':'#4479A1','redis':'#FF4438','apachekafka':'#231F20','elasticsearch':'#005571','minio':'#C72E49','github':'#181717','gitlab':'#FC6D26','jenkins':'#D24939','docker':'#2496ED','kubernetes':'#326CE5','argo':'#EF7B4D','prometheus':'#E6522C','grafana':'#F46800','kibana':'#005571','logstash':'#005571'}
    f=f'node_modules/simple-icons/icons/{name}.svg'
    if os.path.exists(f): svg=open(f).read().replace('<svg ',f'<svg fill="{col.get(name,INK)}" ',1)
    else:
        f=f'node_modules/devicon/icons/{name}/{name}-original.svg'
        if not os.path.exists(f): print('missing',name); return
        svg=open(f).read()
    S.append(f'<image x="{x}" y="{y}" width="{size}" height="{size}" href="data:image/svg+xml;base64,{base64.b64encode(svg.encode()).decode()}"/>')

def hexa(x,y,name,logo_=None,c=INK,r=62):
    """One honeycomb cell: logo (or monogram) above the app name."""
    pts=[(x+r*math.cos(math.radians(60*i-90)),y+r*math.sin(math.radians(60*i-90))) for i in range(6)]
    S.append(f'<polygon points="{" ".join(f"{a},{b}" for a,b in pts)}" fill="#fff"/>')
    for i in range(6): seg(*pts[i],*pts[(i+1)%6],c)
    n=len(S)
    if logo_: icon_at(logo_,x-19,y-36,38)
    if len(S)==n: text(x,y-6,''.join(w[0] for w in name.split())[:3].upper(),24,c,head=True,anchor='middle')
    for i,l in enumerate(name.split('|')): text(x,y+22+i*14,l,12.5,INK,bold=True,anchor='middle')

def comb(x0,y0,rows,c=INK,r=62):
    w=r*1.732
    for k,row in enumerate(rows):
        for i,cell in enumerate(row): hexa(x0+i*w+(k%2)*w/2,y0+k*r*1.5,*cell,c=c,r=r)

def curve(p0,p1,p2,p3,c,dash=''):
    """Curved arrow with a head aligned to its end."""
    path(f'M{p0[0]} {p0[1]} C{p1[0]} {p1[1]} {p2[0]} {p2[1]} {p3[0]} {p3[1]}',c,3.5,dash)
    a=math.atan2(p3[1]-p2[1],p3[0]-p2[0])
    for d in (2.6,-2.6): path(f'M{p3[0]} {p3[1]} l{14*math.cos(a+d)} {14*math.sin(a+d)}',c,3.5)

def note(x,y,w,n,title,lines,c):
    rect(x,y,w,50+len(lines)*20,c=c); S.append(f'<circle cx="{x}" cy="{y}" r="17" fill="{c}"/>')
    text(x,y+6,n,17,'#fff',head=True,anchor='middle'); text(x+24,y+27,title,17,head=True)
    for i,l in enumerate(lines): text(x+16,y+52+i*20,l,13.5,MUTED)

