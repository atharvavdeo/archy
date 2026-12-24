# Set HANDLE in the environment to sign images. All products below are invented.
# Worked examples of four layouts: scene map, sequence lanes, system architecture, central flow.
from draw import *
BRAND={'redis':'#FF4438','apachecassandra':'#1287B1','googlecloud':'#4285F4','mysql':'#4479A1','apachekafka':'#231F20','go':'#00ADD8'}
PUR='#8250df'; W,H=1920,1080

def img(name,x,y,s,c=INK):
    """Brand logo if known, else a tinted generic glyph."""
    brand=name in BRAND
    svg=open(f'node_modules/{"simple-icons/icons" if brand else "lucide-static/icons"}/{name}.svg').read()
    svg=svg.replace('<svg ',f'<svg fill="{BRAND[name]}" ',1) if brand else svg.replace('currentColor',c)
    S.append(f'<image x="{x}" y="{y}" width="{s}" height="{s}" href="data:image/svg+xml;base64,{base64.b64encode(svg.encode()).decode()}"/>')

def head(logo_,title,sub,foot):
    """Shared header, signature and footnote."""
    S.clear(); random.seed(7)
    img(logo_,60,42,60); text(142,84,title,46,head=True); text(144,118,sub,20,MUTED)
    text(1860,78,os.environ.get('HANDLE',''),32,BLUE,head=True,anchor='end'); text(1860,108,'Fictional product, for illustration',15,MUTED,anchor='end')
    text(60,1058,foot,13.5,'#777')

def dot(x,y,n,c):
    """Small numbered marker."""
    S.append(f'<circle cx="{x}" cy="{y}" r="17" fill="{c}" stroke="#fff" stroke-width="3"/>'); text(x,y+6,n,17,'#fff',head=True,anchor='middle')

def card(x,y,w,n,title,chips,c):
    """Numbered callout listing the apps that do the work."""
    rect(x,y,w,58+len(chips)*40,c=c); dot(x,y,n,c); text(x+24,y+34,title,21,head=True)
    for i,(ic,nm,job) in enumerate(chips):
        yy=y+54+i*40; img(ic,x+18,yy,26,c); text(x+56,yy+12,nm,15,bold=True); text(x+56,yy+29,job,13,MUTED)

def car(x,y,c):
    """Top-down car marker."""
    S.append(f'<circle cx="{x}" cy="{y}" r="22" fill="#fff" stroke="{c}" stroke-width="3"/>'); img('car',x-14,y-14,28,c)

def scene():
    """City map with the trip on it and the systems pinned to where they act."""
    head('car','How ZipCab gets you a ride','One trip, shown on the map it happens on.','ZipCab is invented. The map and systems are illustrative.')
    S.append('<rect x="60" y="150" width="1800" height="878" rx="10" fill="#f1f1ef"/>')
    S.append('<clipPath id="map"><rect x="60" y="150" width="1800" height="878" rx="10"/></clipPath><g clip-path="url(#map)">')
    for x,y,w,h in ((790,590,140,140),(1000,790,170,110),(150,860,240,120)): rect(x,y,w,h,'#eef7f0','#b9dcc3',GREEN+'40')
    path('M60 505 C330 480 420 420 560 380 S800 250 700 150','#cfe0fb',46)
    for d in ('M60 450 H1860','M60 560 H1860','M60 760 H1860','M60 890 H1860','M520 150 V1028','M620 150 V1028','M760 150 V1028','M960 150 V1028','M1140 150 V1028','M1300 150 V1028'):
        path(d,'#d8d8d4',26); path(d,'#fff',21)
    S.append('</g>')
    S.append(f'<circle cx="620" cy="650" r="165" fill="{BLUE}" fill-opacity="0.07" stroke="{BLUE}" stroke-width="2.5" stroke-dasharray="8 8"/>')
    path('M620 650 V560 H960 V450 H1300','#fff',17); path('M620 650 V560 H960 V450 H1300',BLUE,9)
    path('M760 868 V760 H620 V672',GREEN,7,'3 13')
    for x,y in ((520,610),(690,760),(690,560)): car(x,y,'#999')
    car(760,890,GREEN)
    S.append(f'<circle cx="620" cy="650" r="20" fill="{BLUE}" stroke="#fff" stroke-width="6"/>')
    rect(1282,432,36,36,INK); img('flag',1288,438,24,'#fff')
    for x,y,s,c in ((642,627,'You',BLUE),(790,916,'Your driver',GREEN),(1330,430,'Destination',INK),(468,826,'Drivers near you',BLUE)):
        rect(x,y,len(s)*9.5+22,30,c=c); text(x+11,y+21,s,15,c,bold=True)
    arrow([(450,300),(560,300),(560,650),(594,650)],BLUE)
    arrow([(960,348),(960,436)],BLUE)
    arrow([(410,700),(453,682)],BLUE)
    arrow([(1450,260),(1300,260),(1300,420)],INK)
    arrow([(1450,600),(1220,600),(1220,890),(790,890)],PUR,'9 8')
    card(90,210,360,1,'You tap Request',[('smartphone','Rider app','sends your pickup and drop'),('network','API gateway','the front door')],BLUE)
    card(760,210,400,2,'Price and ETA',[('route','Routing engine','estimates road time'),('clock','ETA model','neural net corrects it')],BLUE)
    card(80,640,330,3,'Find a driver',[('hexagon','Geo grid','the city split into cells'),('users','Matching','picks who gets the trip')],BLUE)
    card(1450,190,380,4,'Lock the trip in',[('waypoints','Trip service','owns the trip state'),('googlecloud','Spanner','one consistent record')],INK)
    card(1450,480,380,5,'Keep both phones live',[('bell-ring','Trigger','decides when to push'),('radio','Push server','delivers the push'),('arrow-left-right','gRPC','two-way connection')],PUR)
    card(1450,760,380,6,'If a phone loses signal',[('redis','Redis','holds recent messages'),('apachecassandra','Cassandra','stores them to resend')],RED)
    render('example-scene',W,H)

def msg(x,a,b,ly,n,title,line,c,w=186):
    """One message between two lanes, labelled mid-way."""
    d=1 if b>a else -1
    arrow([(x,a+17*d),(x,b-6*d)],c); dot(x,a,n,c)
    rect(x-w/2,ly,w,58,c=c); text(x,ly+24,title,15.5,bold=True,anchor='middle'); text(x,ly+44,line,12.5,MUTED,anchor='middle')

def sequence():
    """Sequence timeline: who talks to whom, left to right."""
    head('wallet','How a PayLeaf payment works','Read it left to right. Each arrow is one message between two parties.','PayLeaf is invented. The flow is a typical payment gateway, simplified.')
    lanes=(('smartphone','You','the buyer',250),('store','Shop','its server',420),('wallet','PayLeaf','payment gateway',620),('landmark','Banks, UPI','cards and accounts',820))
    rect(290,602,1570,36,hatch=YELLOW)
    for ic,nm,job,y in lanes:
        rect(60,y-44,230,88); img(ic,78,y-18,34,INK); text(126,y-3,nm,20,head=True); text(126,y+20,job,13,MUTED)
        seg(290,y,1860,y,'#bbb')
    msg(400,420,620,490,1,'Create order','returns an order_id',BLUE)
    msg(600,620,250,310,2,'Checkout opens','PayLeaf hosts the screen',BLUE,192)
    msg(800,250,620,490,3,'You approve','OTP or UPI PIN',BLUE)
    msg(1000,620,820,660,4,'Ask the bank','smart routing picks a path',BLUE,190)
    msg(1190,820,620,735,5,'Approved','or declined',GREEN,150)
    msg(1350,620,420,520,6,'Webhook','payment.authorized, signed',GREEN,190)
    msg(1540,420,620,460,7,'Verify, capture','check signature first',INK,176)
    msg(1740,620,820,690,8,'Settlement',"to the shop's bank",GREEN,172)
    rect(1340,886,520,86,c=RED); img('refresh-cw',1360,912,34,RED); text(1410,920,'If the money is never captured',19,head=True); text(1410,948,'PayLeaf refunds it to you automatically.',15,MUTED)
    text(60,912,'Inside PayLeaf',22,head=True); text(60,936,'what keeps this running',14,MUTED)
    x=300
    for ic,nm,job in (('go','Go services','microservices'),('mysql','MySQL','records'),('git-branch','Debezium','reads changes'),('apachekafka','Kafka','event stream'),('siren','Anomaly alerts','spots failures')):
        img(ic,x,903,34,PUR); text(x+44,918,nm,15,bold=True); text(x+44,938,job,12.5,MUTED); x+=200
    render('example-sequence',W,H)

def box(x,y,w,ic,nm,job,c=INK,h=70):
    """Component box with an icon."""
    rect(x,y,w,h,c=c); img(ic,x+16,y+h/2-16,32,c); text(x+60,y+h/2-4,nm,17,head=True); text(x+60,y+h/2+18,job,12.5,MUTED)

def store(x,y,w,nm,job):
    """Cylinder for a data store."""
    path(f'M{x} {y} v70 c0 24 {w} 24 {w} 0 v-70',INK,2)
    S.append(f'<ellipse cx="{x+w/2}" cy="{y}" rx="{w/2}" ry="16" fill="#fff" stroke="{INK}" stroke-width="2"/>')
    text(x+w/2,y+50,nm,16,head=True,anchor='middle'); text(x+w/2,y+70,job,12,MUTED,anchor='middle')

def tag(x,y,s,c):
    """Protocol label sitting on a connector."""
    w=len(s)*7.4+20
    S.append(f'<rect x="{x-w/2}" y="{y-14}" width="{w}" height="28" rx="14" fill="#fff" stroke="{c}" stroke-width="1.8"/>'); text(x,y+5,s,13,c,bold=True,anchor='middle')

def architecture():
    """Classic system architecture: zones, components, protocols."""
    head('video','Huddle meetings architecture','Signalling sets the meeting up. Media takes its own path.','Huddle is invented. The design is a typical video meeting system, simplified.')
    for x,w,t in ((60,320,'Your devices'),(590,750,'Huddle cloud'),(1550,310,'Your organisation')):
        rect(x,160,w,740,'#f4f4f4'); text(x+20,196,t,23,head=True)
    for y,t,c,h in ((220,'Signalling services',BLUE,150),(420,'Media cluster, per data centre',GREEN,170),(660,'Data services',INK,210)):
        rect(620,y,690,h,'#fff',c); text(640,y+30,t,16,c,bold=True)
    box(80,260,280,'laptop','Huddle app','desktop, mobile, web',BLUE)
    box(80,470,280,'monitor','Room device','meeting room hardware',BLUE)
    box(80,700,280,'phone','Phone or SIP','dial in',BLUE)
    for i,(ic,nm,job) in enumerate((('user-check','Identity','sign-in'),('video','Meetings','join, roster'),('door-open','Admission','lobby, password'))):
        box(640+i*223,270,208,ic,nm,job,BLUE,76)
    box(690,470,250,'server','Media servers','mix and forward',GREEN,90)
    box(990,470,290,'shield-check','Media encryption','SRTP with AES-256-GCM',GREEN,90)
    for i,(nm,job) in enumerate((('KMS','content keys'),('Directory','people, groups'),('Recordings','cloud option'))): store(660+i*220,740,170,nm,job)
    box(1570,260,270,'settings','Admin console','admin policy',PUR)
    box(1570,470,270,'network','Local relay','on-premises media',GREEN,90)
    box(1570,700,270,'calendar','Calendar','invites and schedules',INK)
    arrow([(360,295),(620,295)],BLUE); tag(485,295,'TLS 1.2 / 1.3',BLUE)
    arrow([(360,335),(470,335),(470,490),(690,490)],GREEN); tag(530,490,'SRTP, UDP first',GREEN)
    arrow([(360,505),(440,505),(440,535),(690,535)],GREEN)
    arrow([(360,735),(530,735),(530,575),(815,575),(815,560)],GREEN); tag(530,680,'dial-in audio',GREEN)
    arrow([(1570,295),(1310,295)],PUR,'9 7'); tag(1445,295,'policy',PUR)
    arrow([(1570,515),(1310,515)],GREEN); tag(1505,515,'cascade',GREEN)
    arrow([(1570,735),(1430,735),(1430,340),(1310,340)],INK); tag(1430,640,'scheduled meetings',INK)
    arrow([(815,370),(815,420)],BLUE); tag(890,395,'sets up media',BLUE)
    arrow([(1125,590),(1125,724)],INK); tag(1125,625,'if recorded',INK)
    arrow([(660,775),(605,775),(605,640),(200,640),(200,540)],INK,'4 7'); tag(330,640,'content keys',INK)
    rect(60,930,1800,96,c=RED); img('lock',84,958,40,RED); text(144,968,'Private meetings: end-to-end encryption',21,head=True)
    text(144,998,'Devices agree keys with MLS and encrypt frames with SFrame. The cloud cannot read the media, so features that need to read it are switched off.',16,MUTED)
    render('example-architecture',W,H)

def who(x,y,w,title,lines,c,h=104):
    """Cast or side note box."""
    rect(x,y,w,h,c=c); text(x+22,y+34,title,21,head=True)
    for i,l in enumerate(lines): text(x+22,y+62+i*23,l,15,MUTED)

def flow():
    """Central numbered flow with cast on the left and consequences on the right."""
    head('cloud','How FileNest syncs a file','Drop a file once. It shows up everywhere you are allowed to see it.','FileNest is invented. The flow is a typical sync service, simplified.')
    rect(470,150,930,882,PANEL); text(496,190,'Inside one upload',24,head=True); text(1376,190,'report.pdf, 40 MB',16,MUTED,anchor='end')
    rect(486,208,898,808,hatch=YELLOW); spine(548,280,940)
    steps=(('Notice','auto',['The desktop app sees a new file in the synced folder.','If too many files change at once, the sync pauses.']),
    ('Ask','check first',['Name, folder and size go first. FileNest checks','sign-in, folder rights and free space.']),
    ('Send','resumable',['The file goes up in chunks over TLS. FileNest confirms','how many bytes have arrived.']),
    ('Commit','now it exists',['Owner, folder, checksum and revision are saved','once every byte is in.']),
    ('Enrich','async',['Malware scan, preview and text extraction run','in the background.']),
    ('Sync','only changes',['A change is logged. Other devices fetch what is new','since their saved bookmark.']))
    ys=[280+i*132 for i in range(6)]
    for i,((t,p,ls),y) in enumerate(zip(steps,ys)):
        c=GREEN if i==5 else BLUE
        rect(600,y-55,764,114); text(628,y-18,t,23,head=True); pill(1346,y-42,p,c)
        for k,l in enumerate(ls): text(628,y+14+k*23,l,15.5,MUTED)
        seg(573,y,600,y); stop(548,y,i+1,c)
    who(60,ys[0]-52,340,"Priya's laptop",['"Saved report.pdf"'],BLUE); arrow([(400,ys[0]),(520,ys[0])],BLUE)
    who(60,ys[2]-52,340,'Flaky Wi-Fi',['"Dropped at 62%"'],RED); arrow([(400,ys[2]),(520,ys[2])],RED,'12 10')
    who(60,ys[5]-70,340,"Arjun's phone",['"Got it."','Shared as viewer: he can','read it, not edit it.'],GREEN,140); arrow([(520,ys[5]),(400,ys[5])],GREEN)
    who(1460,ys[2]-60,400,'If it drops',['Ask the upload session how far it got,','then resume from that byte.'],RED,120); arrow([(1364,ys[2]),(1460,ys[2])],RED,'12 10')
    rect(1460,618,400,404,PANEL); text(1482,654,'What FileNest keeps',21,head=True)
    for y,ic,nm,job in ((672,'database','Metadata database','names, folders, access, versions'),(786,'hard-drive','File storage','encrypted at rest'),(900,'search','Search index','titles and extracted text')):
        box(1480,y,360,ic,nm,job,INK,92)
    arrow([(1364,ys[3]),(1438,ys[3]),(1438,718),(1480,718)]); arrow([(1438,718),(1438,832),(1480,832)])
    arrow([(1364,ys[4]),(1418,ys[4]),(1418,946),(1480,946)])
    render('example-flow',W,H)

for f in (scene,sequence,architecture,flow): f()

def honeycomb():
    """Many apps in clusters with curved, explained arrows."""
    head('hexagon','How ShopMint is wired','Every app is a cell. Every arrow says what travels.','ShopMint is invented. The stack is illustrative.')
    rect(770,345,380,400,PANEL); rect(786,361,348,368,hatch=YELLOW)
    for x,t,c,cells in ((260,'Front door',BLUE,[[('Nginx','nginx'),('Auth',)],[('Gateway',)]]),(882,'Services',INK,[[('Orders',),('Catalog',)],[('Payments',)]]),(1500,'Data',GREEN,[[('MySQL','mysql'),('Redis','redis')],[('Kafka','apachekafka')]])):
        text(x+78,318,t,26,head=True,anchor='middle'); comb(x,480,cells,c=c,r=90)
    curve((416,378),(520,240),(720,240),(840,336),BLUE); curve((1080,336),(1200,240),(1400,240),(1500,378),GREEN)
    note(420,830,360,1,'Request',['Nginx and Auth check who is','asking before any service sees it.'],BLUE)
    note(1140,830,360,2,'Order saved',['The order is stored, then announced','on Kafka so other work can follow.'],GREEN)
    render('example-honeycomb',W,H)

honeycomb()
