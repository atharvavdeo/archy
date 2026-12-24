# Four extra diagrams for the website, each in its own layout, palette and font.
# Run in a folder that has draw.py and the npm packages from the skill's package.json, plus the fonts named below.
import sys, draw
from draw import *
W,H=1920,1080
def start(font,ink,muted,bg):
    S.clear(); random.seed(11); draw.INK=ink; draw.MUTED=muted; draw.FONT=font; draw.BG=bg
def ln(x1,y1,x2,y2,c): draw.seg(x1,y1,x2,y2,c)
def t(x,y,s,sz,c,head=False,bold=False,a='start'): draw.text(x,y,s,sz,c,head,bold,a)
def box(x,y,w,h,c,fill='#fff',hatch=None): draw.rect(x,y,w,h,fill,c,hatch)
def ic(name,x,y,s,c,lib='lucide-static/icons'):
    svg=open(f'node_modules/{lib}/{name}.svg').read().replace('currentColor',c)
    if lib!='lucide-static/icons': svg=svg.replace('<svg ',f'<svg fill="{c}" ',1)
    S.append(f'<image x="{x}" y="{y}" width="{s}" height="{s}" href="data:image/svg+xml;base64,{base64.b64encode(svg.encode()).decode()}"/>')
def hpoly(pts,fill,c,hatch=None,gap=11,lw=2.6):
    p=' '.join(f'{a},{b}' for a,b in pts); S.append(f'<polygon points="{p}" fill="{fill}"/>')
    if hatch:
        i=f'q{len(S)}'; xs=[a for a,_ in pts]; ys=[b for _,b in pts]; h=max(ys)-min(ys); S.append(f'<clipPath id="{i}"><polygon points="{p}"/></clipPath><g clip-path="url(#{i})">')
        for k in range(0,int(max(xs)-min(xs)+h),gap): path(f'M{min(xs)+k+j()} {min(ys)} L{min(xs)+k-h+j()} {max(ys)}',hatch,lw)
        S.append('</g>')
    for a,b in zip(pts,pts[1:]+pts[:1]): ln(*a,*b,c)
def title(icon,a,b,c,muted,blue,foot,lib='lucide-static/icons'):
    ic(icon,70,48,66,c,lib); t(156,92,a,54,c,head=True); t(158,132,b,24,muted); t(1850,88,'@atharvav75',30,blue,head=True,a='end'); t(70,1048,foot,17,muted)
def out(name):
    fam,files=draw.FONT; css=''
    for f,wt in (('H',700),('B',400),('B',700)):
        d=base64.b64encode(open(f'node_modules/@fontsource/{files}/files/{files}-latin-{wt}-normal.woff2','rb').read()).decode()
        css+=f'@font-face{{font-family:{f};font-weight:{wt};src:url(data:font/woff2;base64,{d})}}'
    svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}"><style>{css}</style><rect width="{W}" height="{H}" fill="{draw.BG}"/>{"".join(S)}</svg>'
    open(name+'.svg','w').write(svg)
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b=p.chromium.launch(); g=b.new_page(viewport=dict(width=W,height=H)); g.set_content('<style>body{margin:0}</style>'+svg); g.evaluate('document.fonts.ready'); g.screenshot(path=name+'.png'); b.close()

def iceberg():
    ink,mu,sea,red='#10223f','#4a5f7f','#1769c9','#d6373f'; start(('Bricolage','bricolage-grotesque'),ink,mu,'#f4f9ff')
    S.append('<rect x="0" y="392" width="1920" height="688" fill="#d5e8fb"/>')
    for y in range(440,1080,62): path(f'M0 {y} '+' '.join(f'q30 {(-1)**k*12} 60 0' for k in range(32)),'#b9d7f4',3)
    title('log-in','What a Log in button hides','People see one button. Most of the work sits under the water.',ink,mu,sea,'A typical sign-in, simplified. Real products add or skip layers.')
    hpoly([(960,196),(1100,300),(1150,392),(756,392),(816,284)],'#ffffff',ink)
    box(858,300,204,62,ink,'#1769c9'); t(960,341,'Log in',28,'#fff',bold=True,a='middle')
    hpoly([(560,392),(1360,392),(1416,560),(1372,770),(1180,940),(960,1012),(730,926),(554,760),(504,548)],'#ffffff',ink,'#cfe3f8',16,3)
    path('M0 392 '+' '.join(f'q30 {(-1)**k*10} 60 0' for k in range(32)),sea,5)
    cells=[(584,436,360,'key-round','Check the password','against a scrambled copy',sea),(976,436,360,'gauge','Slow down guessing','too many tries means a wait',red),
           (584,582,360,'smartphone','Ask for a second proof','a code from your phone',sea),(976,582,360,'map-pin','Notice odd sign-ins','new device, new country',sea),
           (628,728,316,'mail','Forgot password','a link that works once',sea),(976,728,316,'cookie','Remember you','a session that expires',sea)]
    for x,y,w,i,a,b,c in cells:
        box(x,y,w,118,c); ic(i,x+20,y+36,44,c); t(x+82,y+54,a,23,ink,head=True); t(x+82,y+84,b,18,mu)
    box(800,872,320,70,ink,'#fff'); t(960,915,'Write it in the log',21,ink,bold=True,a='middle')
    box(70,258,330,104,ink); t(92,298,'Meera',24,ink,head=True); t(92,332,'"I only pressed one button."',19,mu); arrow([(402,318),(852,318)],sea)
    box(1490,470,360,150,red); t(1514,512,'Five wrong passwords',24,red,head=True); t(1514,548,'The next try has to wait.',19,mu); t(1514,578,'The real owner gets an email.',19,mu); arrow([(1338,495),(1486,495)],red)
    box(1490,760,360,122,'#1c8a4b'); t(1514,802,'Meera is in',24,'#1c8a4b',head=True); t(1514,838,'and stays in until the',19,mu); t(1514,864,'session ends.',19,mu); arrow([(1294,800),(1486,800)],'#1c8a4b')
    out('iceberg')

def waterfall():
    ink,mu='#f3f1ea','#a9adb8'; lime,cor,sky,yel='#c6f24e','#ff7a5c','#7cc4ff','#ffd24a'; start(('JetBrains','jetbrains-mono'),ink,mu,'#15171c')
    title('timer','Where the first second goes','One page load, on one clock. Each bar waits for the one it needs.',ink,mu,lime,'Timings are made up to show the order. Measure your own page before changing it.')
    X0=470; px=lambda ms:X0+ms*1.34
    for ms in range(0,1001,200):
        path(f'M{px(ms)} 214 V960','#343843',2,'4 9'); t(px(ms),204,f'{ms} ms',19,mu,a='middle')
    rows=[('Find the server',0,90,sky,'DNS turns the name into an address'),('Open a safe line',90,220,sky,'connect and encrypt'),('Get the page',220,430,lime,'HTML arrives'),
          ('Get the styles',430,590,lime,'nothing is painted before these'),('Get the font',590,900,cor,'slow: 310 ms'),('Get the photo',590,820,yel,'loads beside the font')]
    for i,(a,s,e,c,b) in enumerate(rows):
        y=236+i*112; t(70,y+46,a,25,ink,head=True); t(70,y+76,'step '+str(i+1),17,mu)
        box(px(s),y+14,px(e)-px(s),66,c,'#15171c',c); 
        if e<700: t(px(e)+22 if i!=3 else px(s)-22,y+54,b,19,mu,a='start' if i!=3 else 'end')
        elif c==cor: t(px(e)+22,y+54,b,19,cor)
        else: t(px(e)+22,y+54,b,19,mu)
    for i,s in ((0,90),(1,220),(2,430),(3,590)): arrow([(px(s),236+i*112+82),(px(s),236+(i+1)*112+12)],mu)
    path(f'M{px(610)} 224 V924',lime,4); box(px(610)-150,908,300,74,lime,'#15171c'); t(px(610),940,'Words appear at 610 ms',18,lime,bold=True,a='middle'); t(px(610),966,'in a stand-in font',16,mu,a='middle')
    box(1470,894,390,100,cor,'#15171c'); t(1494,934,'If the font is late',22,cor,head=True); t(1494,968,'show text first, swap later',18,mu)
    out('waterfall')

def bisect():
    ink,mu,org,teal='#2a1a0c','#7a6249','#e2571e','#0b7f73'; start(('Poppins','poppins'),ink,mu,'#fff5dd')
    title('git','How git bisect finds the bad commit','16 suspects, 4 tests. Every test throws away half.',ink,mu,org,'Works when the bug stays once it appears. Each square is one commit, oldest on the left.','simple-icons/icons')
    X=lambda n:330+(n-1)*78; rounds=[(1,16,8,1,'Runs fine','The bug came later. Drop 1 to 8.'),(9,16,12,0,'Broken','It was already here. Drop 13 to 16.'),(9,12,10,1,'Runs fine','Drop 9 and 10.'),(11,12,11,0,'Broken','11 is the first bad one.')]
    for r,(lo,hi,mid,good,v,why) in enumerate(rounds):
        y=206+r*152; t(70,y+36,f'Test {r+1}',30,ink,head=True); t(70,y+66,f'{hi-lo+1} suspects',19,mu)
        if r: 
            for a,b in ((lo,rounds[r-1][0]),(hi,rounds[r-1][1])): path(f'M{X(b)+(0 if a==lo else 62)} {y-152+66} L{X(a)+(0 if a==lo else 62)} {y-4}',org+'66',3,'5 8')
        for n in range(1,17):
            inn=lo<=n<=hi
            if n==mid: box(X(n),y,62,62,teal if good else org,teal if good else org); t(X(n)+31,y+41,n,25,'#fff',head=True,a='middle')
            elif inn: box(X(n),y,62,62,ink,'#fff'); t(X(n)+31,y+40,n,22,ink,bold=True,a='middle')
            else: S.append(f'<rect x="{X(n)+20}" y="{y+22}" width="22" height="22" rx="5" fill="#ecdcb8"/>')
        c=teal if good else org; t(1610,y+28,v,25,c,head=True); t(1610,y+56,why.split('. ')[0]+('.' if '. ' in why else ''),18,mu)
        if '. ' in why: t(1610,y+80,why.split('. ')[1],18,mu)
    y=846; arrow([(X(11)+31,206+3*152+68),(X(11)+31,y-6)],org); box(X(11)-214,y,490,112,org,'#fff','#ffe1a6'); box(X(11)-198,y+16,458,80,org); t(X(11)+31,y+50,'Commit 11 broke it',26,org,head=True,a='middle'); t(X(11)+31,y+80,'Read one change instead of sixteen.',18,mu,a='middle')
    box(330,y,430,112,'#b98a1f'); t(354,y+44,"A commit won't build?",23,ink,head=True); t(354,y+78,'Skip it. Git tries a neighbour.',18,mu)
    out('bisect')

def cycle():
    ink,mu,pur,pk,red,gr='#2b1038','#735c80','#7a2fd0','#e0408c','#d9363e','#17885a'; start(('Fraunces','fraunces'),ink,mu,'#fdf0f6')
    title('ticket','The life of a cinema seat','SeatKeep never sells seat F7 twice. This is why.',ink,mu,pur,'SeatKeep is invented. The rules are a common way to sell seats.')
    cx,cy,R=960,590,318
    S.append(f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="#fff" stroke="none"/>')
    for r,cc in ((R+26,ink),(R-26,ink)): 
        for k in range(2): S.append(f'<circle cx="{cx+j()}" cy="{cy+j()}" r="{r+j()}" fill="none" stroke="{cc}" stroke-width="1.7"/>')
    S.append(f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="#f3a6cb" stroke-width="48" stroke-dasharray="4 9"/>')
    for deg in (-45,45,135,225):
        a=math.radians(deg); x,y=cx+R*math.cos(a),cy+R*math.sin(a); d=a+math.pi/2; S.append(f'<circle cx="{x}" cy="{y}" r="33" fill="#fff" stroke="{ink}" stroke-width="2.4"/>')
        path(f'M{x-13*math.cos(d)} {y-13*math.sin(d)} L{x+13*math.cos(d)} {y+13*math.sin(d)} l{14*math.cos(d+2.5)} {14*math.sin(d+2.5)} M{x+13*math.cos(d)} {y+13*math.sin(d)} l{14*math.cos(d-2.5)} {14*math.sin(d-2.5)}',ink,4)
    st=[(cx,cy-R,'armchair','Free','anyone can pick it',gr),(cx+R,cy,'hourglass','Held','for 8 minutes',pk),(cx,cy+R,'credit-card','Paid','money arrived',pur),(cx-R,cy,'scan-line','Used','ticket scanned',ink)]
    for x,y,i,a,b,c in st:
        box(x-142,y-52,284,104,c); ic(i,x-122,y-24,48,c); t(x-58,y-2,a,31,c,head=True); t(x-58,y+28,b,18,mu)
    t(cx,cy-22,'Seat F7',58,ink,head=True,a='middle'); t(cx,cy+24,'one seat, one state at a time',20,mu,a='middle')
    for x,y,s in ((1230,330,'Tap the seat'),(1230,872,'Pay'),(690,872,'Show the ticket'),(690,330,'Film ends')):
        t(x,y,s,24,ink,bold=True,a='start' if x>cx else 'end')
    box(1500,226,350,146,red); t(1524,268,'Time runs out',26,red,head=True); t(1524,304,'Seat goes back to Free',19,mu); t(1524,332,'and someone else gets it.',19,mu)
    arrow([(1360,536),(1360,452),(1675,452),(1675,378)],red,'9 8'); path(f'M1498 250 H1108',red,3,'9 8'); path('M1119 243 L1108 250 L1119 257',red,3)
    box(1500,740,350,146,pur); t(1524,782,'Two people, one tap',26,pur,head=True); t(1524,818,'The first tap wins. The',19,mu); t(1524,846,'second sees "just taken".',19,mu)
    box(70,226,330,116,ink); t(94,268,'Kabir',27,ink,head=True); t(94,306,'"F7, middle of the row."',20,mu); arrow([(402,250),(812,250)],ink)
    out('cycle')
globals()[sys.argv[1]]()
