# builds src/flatart.js: every drawing of the flat poster look, as plain vector shapes
import json,re
src=open('masters.py').read().split("open('key.svg'")[0]
src=src.replace("def ario(x,y,s=1,back=True):","def ario(x,y,s=1,tool='wrench'):").replace("""return f'<g transform="translate({x},{y}) scale({s})">{g}{w}</g>'""","""return f'<g transform="translate({x},{y}) scale({s})">{g}{TOOL(tool,w)}</g>'""",1)
exec(src)
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
F=TTFont('anton-latin-400-normal.woff2');CM=F.getBestCmap();GS=F.getGlyphSet();UP=F['head'].unitsPerEm
def txt(t,x,y,size,f,mid=1,w=0):
    z=size/UP;adv=[GS[CM[ord(c)]].width*z for c in t];W=sum(adv);kx=w/W if w else 1;X=x-(W*kx/2 if mid else 0);o=''
    for c,a in zip(t,adv):
        p=SVGPathPen(GS);GS[CM[ord(c)]].draw(p);d=p.getCommands()
        if d:o+=f'<path transform="translate({X:.1f},{y}) scale({z*kx:.4f},{-z:.4f})" d="{d}" fill="{f}"/>'
        X+=a*kx
    return o
def sword(x=190,y=300,s=1):
    return f'<g transform="translate({x},{y}) scale({s})">'+C('M-17 -60L-21 -420L2 -486L25 -420L19 -60Z','#dfe8ea')+C('M2 -60V-486L25 -420L19 -60Z','#8b98a4')+C('M-62 -64L62 -58L58 -34L-60 -40Z','#e8b65c')+C('M4 -61L62 -58L58 -34L4 -37Z','#a8702c')+C('M-13 -40H15V60H-13Z','#5a2c3c')+'<circle cx="1" cy="70" r="20" fill="#e8b65c"/>'+eye(1,-50,11)+'</g>'
def TOOL(t,w):
    if t=='wrench':return w
    if t=='sword':return sword(186,300,1)+w[w.index('<path d="M122 300'):]
    return ''
def guard(x,y,s=1,armed=1):
    R1,R2,R3='#d3261f','#8f1a1c','#f0563c'
    g=C('M-290 430C-284 300 -210 220 -90 196H92C214 220 286 300 294 430Z',R1)+C('M52 196C214 214 286 300 294 430H84C108 350 98 270 52 196Z',R2)+C('M-290 430C-282 306 -224 246 -140 214C-190 284 -204 352 -200 430Z',R3)
    g+=C('M-250 262C-240 214 -190 186 -120 190L-104 262Q-180 250 -250 300Z','#5d4350')+C('M128 190C200 188 246 216 258 270L262 306Q190 252 112 262Z','#2b1a30')+''.join(f'<circle cx="{a}" cy="{b}" r="7" fill="#e8b65c"/>' for a,b in[(-214,244),(-170,218),(-126,212),(150,212),(198,226),(236,258)])
    g+=C('M-34 214L6 262L46 214L30 430H-18Z','#f3e6cc')+C('M6 262L46 214L30 430H6Z','#a99a9c')
    g+=C('M-74 120L-86 214Q6 268 98 214L86 120Z','#5d4350')+C('M10 130L86 120L98 214Q58 240 14 244Z','#2b1a30')
    # helmet: a red bell with one painted eye and a slot he sees out of
    g+=C('M-128 110C-142 -40 -118 -190 4 -204C126 -190 146 -40 134 110C100 146 -92 146 -128 110Z',R1)+C('M4 -204C126 -190 146 -40 134 110C112 134 66 142 22 144C48 60 54 -100 4 -204Z',R2)+C('M-122 40C-132 -60 -104 -150 -44 -184C-74 -120 -88 -30 -90 60Z',R3)
    g+=C('M-10 -206L4 -250L20 -206L34 146H-16Z','#f3e6cc',.0)+C('M-14 -200L4 -262L24 -200L20 -150H-10Z','#e8b65c')+C('M4 -262L24 -200L20 -150H5Z','#a8702c')
    g+=eye(2,-52,54)+C('M-96 60Q4 88 104 60L100 92Q4 118 -92 92Z','#1a1016')+'<circle cx="-34" cy="86" r="8" fill="#f3e6cc"/><circle cx="42" cy="86" r="8" fill="#d8b8b0"/><circle cx="-32" cy="87" r="4" fill="#1a1016"/><circle cx="44" cy="87" r="4" fill="#1a1016"/>'
    g+=C('M-108 -96L-86 -110L-78 -86L-96 -70Z','#5d4350')+C('M84 0L104 -10L108 18L90 22Z','#5d4350')+L('M-104 116L-90 128M-70 128L-60 138M80 132L92 122','#5a1218',6)
    g+=L('M126 -90C140 -20 142 50 134 108','#c46bff',6)
    if armed:g+=sword(214,318,1.02)+C('M150 320C146 280 178 256 216 260C252 264 270 284 268 322C264 368 238 390 206 388C172 384 154 360 150 320Z','#3a2a3c')+C('M226 262C254 266 270 284 268 322C264 368 238 390 210 388C238 350 242 306 226 262Z','#1d1224')+L('M160 306C186 296 224 298 252 310M156 334C186 324 224 326 256 338M164 360C186 352 220 354 246 364','#1a1016',6)
    return f'<g transform="translate({x},{y}) scale({s})">{g}</g>'
def kid(x,y,s=1):
    sk,li,sh,dp='#b8744a','#ecb27e','#6b3444','#421e34';g=C('M-190 420C-184 300 -130 236 -60 214H64C136 236 188 300 194 420Z','#e8b65c')+C('M40 214C136 232 188 300 194 420H70C84 340 80 270 40 214Z','#93583a')+C('M-190 420C-184 306 -146 256 -96 228C-124 290 -132 350 -130 420Z','#f6d58c')
    g+=C('M-40 120L-46 214Q2 250 50 214L44 120Z',sk)+C('M-4 140C20 170 40 150 44 120L50 214Q28 232 4 232Z',dp)
    g+=C('M-112 -30C-118 -130 -58 -176 4 -176C70 -174 120 -128 116 -30C112 50 82 118 6 134C-72 122 -106 50 -112 -30Z',sk)+C('M8 -176C70 -174 120 -128 116 -30C112 50 82 118 6 134C22 110 14 90 26 70C36 54 22 36 34 18C42 4 26 -14 20 -30C12 -70 34 -120 8 -176Z',sh)+C('M70 -140C104 -110 118 -70 116 -30C112 50 82 118 30 130C74 84 88 30 84 -30C82 -80 84 -112 70 -140Z',dp)
    g+=C('M-106 -4C-82 -16 -54 -6 -46 16C-58 46 -86 46 -98 30Z',li)+C('M-46 104C-32 96 -10 96 0 104C-8 122 -36 120 -46 104Z',li)
    g+='<ellipse cx="-46" cy="-26" rx="27" ry="24" fill="#f6e8cf"/><ellipse cx="56" cy="-26" rx="26" ry="23" fill="#c9a9b8"/><circle cx="-42" cy="-26" r="15" fill="#1a1016"/><circle cx="60" cy="-26" r="15" fill="#1a1016"/><circle cx="-47" cy="-32" r="5" fill="#fff"/><circle cx="55" cy="-32" r="5" fill="#ffd0e8"/>'+L('M-78 -66Q-50 -82 -22 -68M32 -68Q60 -82 86 -64','#1c1420',9)
    g+=C('M-6 -10C-16 10 -20 20 -16 28C-6 38 14 38 24 28C26 18 16 6 12 -8Z',sk)+C('M4 -8C8 10 22 18 24 28C14 38 4 36 0 32C10 22 4 6 2 -8Z',dp)+C('M-36 62Q4 74 46 60Q38 96 4 98Q-30 94 -36 62Z','#5a1c28')+C('M-26 66Q-8 70 -2 70L-3 80Q-18 78 -26 66ZM12 70Q26 69 34 65L30 76Q20 80 12 80Z','#f6e8cf')
    g+=C('M-126 -70C-134 -190 -60 -226 6 -226C78 -224 138 -186 130 -70C96 -104 -86 -108 -126 -70Z','#2f8a86')+C('M10 -226C78 -224 138 -186 130 -70C110 -90 70 -98 30 -98C50 -140 40 -190 10 -226Z','#1f5558')+C('M-126 -70C-90 -112 92 -110 130 -70L150 -50C96 -88 -92 -88 -148 -48Z','#16323a')
    for a,b,c in[(-70,-150,'#d3261f'),(-20,-176,'#e8b65c'),(38,-160,'#f3e6cc')]:g+=f'<circle cx="{a}" cy="{b}" r="17" fill="{c}"/><circle cx="{a-5}" cy="{b}" r="3.4" fill="#1a1016"/><circle cx="{a+5}" cy="{b}" r="3.4" fill="#1a1016"/>'
    return f'<g transform="translate({x},{y}) scale({s})">{g}</g>'
def neighbor(x,y,s=1):
    g=vesna(0,0,1);
    for a,b in[('#b9b3bd','#1c1420'),('#cfc9cf','#241a2c'),('#7a708a','#140e1a'),('#6f6580','#120c16'),('#cfc8cc','#1c1420'),('#8d8294','#1c1420'),('#f1ecea','#4a4258'),('#8a5a74','#d9785a'),('#3f2648','#6b2f42'),('#c98a96','#f0a078'),('#d9785a','#79aec4'),('#6b2f42','#2f5a78')]:g=g.replace(f'"{a}"',f'"@{b}"')
    return f'<g transform="translate({x},{y}) scale({s})">{g.replace("@","")}</g>'
wrap=lambda s,w,h,d=0:f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">{DEFS if d else ""}{s}</svg>'
O={}
for k,f,b,a in[('ario',ario(270,330,1.02),'#1f4a4c','#2f8a86'),('vesna',vesna(300,340,1.08),'#5a3448','#d9785a'),('voice',voice(296,360,.95),'#e8b65c','#f3e6cc'),('button',kid(300,340,1.12),'#d9785a','#e8b65c'),('guard',guard(270,340,1.0),'#3a1626','#d3261f'),('neighbor',neighbor(300,340,1.08),'#7fc4ae','#cfd3a4')]:
    r=''.join(P([(300,330),(300+900*math.cos(i*math.pi/9),330+900*math.sin(i*math.pi/9)),(300+900*math.cos((i+.5)*math.pi/9),330+900*math.sin((i+.5)*math.pi/9))],mixc(b,a,.28)) for i in range(18));O['p_'+k]=wrap(f'<rect width="600" height="720" fill="{b}"/>'+r+f,600,720)
O['me']=wrap(ario(280,290,1.0),600,720);O['me2']=wrap(ario(280,300,1.0,'sword'),600,720);O['foe']=wrap(guard(270,300,1.0),600,730)
# fight: the people's light on one side, the government's red on the other
ry=lambda cx,cy,n,a,b,k:''.join(P([(cx,cy),(cx+2200*math.cos(i*2*math.pi/n),cy+2200*math.sin(i*2*math.pi/n)),(cx+2200*math.cos((i+.5)*2*math.pi/n),cy+2200*math.sin((i+.5)*2*math.pi/n))],[a,b][i%2]) for i in range(n))
f='<clipPath id="lf"><path d="M0 0H760L520 720H0Z"/></clipPath><clipPath id="rt"><path d="M760 0H1280V720H520Z"/></clipPath><g clip-path="url(#lf)"><rect width="1280" height="720" fill="#e8b65c"/>'+ry(250,330,34,'#e8b65c','#f0c978',0)+C('M0 520Q200 440 420 500T900 470V720H0Z','#2f8a86')+C('M0 600Q260 530 700 600V720H0Z','#1f4a4c')+'</g><g clip-path="url(#rt)"><rect width="1280" height="720" fill="#4a1420"/>'+''.join(f'<rect x="500" y="{i*60}" width="800" height="30" fill="#5a1824"/>' for i in range(12))+P([(860,720),(890,150),(1250,150),(1280,720)],'#6b1c26')+P([(1090,150),(1250,150),(1280,720),(1090,720)],'#380e1a')+eye(1070,90,34)+C('M520 720L560 610Q900 560 1280 620V720Z','#2a0d1a')+'</g>'+P([(752,0),(768,0),(528,720),(512,720)],'#1a1016')
O['fight']=wrap(f,1280,720)
# the hill, far away. It moves slower than the street
R.seed(11);W=2300;s=f'<rect y="-70" width="{W}" height="590" fill="#143a44"/>'
for i,c in enumerate(['#1c4f55','#2f6f6c','#8a7a62','#d98a4e','#e8a65c']):s+=C(f'M0 {60+i*62}'+''.join(f'Q{a*230+115} {60+i*62+(-26 if a%2 else 22)} {a*230+230} {60+i*62}' for a in range(10))+f'V520H0Z',c)
s+=C('M0 420Q300 300 700 330Q1300 150 1700 170Q2050 190 2300 320V520H0Z','#1f3b46')
px=1700
for i,(w,y,h) in enumerate([(520,176,50),(440,130,46),(350,88,42),(250,50,38)]):
    x=px-w/2;c=['#5d4350','#6a4a55','#77505a','#845860'][i];s+=P([(x,y),(x+w,y),(x+w+14,y+h),(x-14,y+h)],c)+P([(x+w*.62,y),(x+w,y),(x+w+14,y+h),(x+w*.66,y+h)],mixc(c,'#1a0f22',.55))+P([(x-8,y),(x+w+8,y),(x+w+8,y+6),(x-8,y+6)],'#c08a78')+''.join(f'<rect x="{x+10+k*26}" y="{y+15}" width="13" height="{h-22}" fill="{"#ff6a3c" if R.random()<.86 else "#2a1626"}"/>' for k in range(int((w-10)//26)))
s+=P([(px-56,50),(px+56,50),(px+50,-10),(px-50,-10)],'#a8241f')+P([(px+8,50),(px+56,50),(px+50,-10),(px+8,-10)],'#561420')+eye(px,20,17)
for q in(-170,-80,80,170):s+=P([(px+q-13,132),(px+q+13,132),(px+q+13,226),(px+q,214),(px+q-13,226)],'#d3261f')
for q in(-1,1):s+=P([(px+q*120,48),(px+q*170,24),(px+q*170,78),(px+q*120,60)],'#e8b65c' if q<0 else '#a8702c')
for y,w,h in[(184,24,34),(222,32,44),(268,42,56),(322,56,80),(392,64,90)]:
    x=-10
    while x<W+20:
        d=max(0,1-abs(x-1700)/420)*58;yy=y+R.uniform(-12,12)+(d if y<230 else d*.4 if y<270 else 0);ww=w*R.uniform(.8,1.35);c=mixc(R.choice(PAST),'#2a3a58',.34 if y<300 else .24);s+=house(x,yy,ww,h*R.uniform(1,1.5)+70,c,.05);x+=ww*R.uniform(1.0,1.22)
s=re.sub(r'(\d+)\.\d+',r'\1',s.replace('opacity="0.','opacity=".')).replace(' opacity="1"','');O['far']=wrap(s,W,590).replace('viewBox="0 0 2300 590"','viewBox="0 -70 2300 590"')
# the street: a poor neighbourhood in a blackout. Windows start dark; the game lights them (WN)
R.seed(8);W=3700;WN=[];s='<rect y="430" width="3700" height="470" fill="#6e6c62"/>'
for j in range(15):
    for i in range(54):s+=f'<rect x="{i*72+(j%2)*36-30}" y="{432+j*32}" width="69" height="29" rx="3" fill="{R.choice(["#7c7a6e","#757366","#827f72","#706e63","#7a766c"])}"/>'
for i in range(46): # broken slabs and mud
    a,b=R.uniform(0,3650),R.uniform(470,860);q=R.uniform(16,60);s+=P([(a+q*1.9*math.cos(t)*R.uniform(.6,1.2),b+q*.5*math.sin(t)*R.uniform(.6,1.2)) for t in[k*.7 for k in range(9)]],R.choice(['#5d5b50','#646154','#565449']))
cs=['#a8584c','#b89a62','#5c7d78','#c4baa2','#4a5e5c','#7c94a0']
for i in range(52):
    a,b=520,800;c=mixc(cs[i%6],'#7a776c',.35);g=R.choice([0,0,0,.08]);h=1-R.choice([0,0,0,.1,.3]);f=lambda t:1130+i*11-40*t
    s+=P([(f(g),a+280*g),(f(g)+8,a+280*g),(f(h)+8,a+280*h),(f(h),a+280*h)],c)
for i in range(26):a,b=R.uniform(1100,1690),R.uniform(520,790);q=R.uniform(10,34);s+=P([(a+q*1.6*math.cos(t)*R.uniform(.6,1.2),b+q*.45*math.sin(t)*R.uniform(.6,1.2)) for t in[k*.8 for k in range(8)]],'#75736a')
def brick(x,y,w,h):
    o=P([(x+R.uniform(-8,8),y),(x+w,y+R.uniform(-6,8)),(x+w+R.uniform(-8,10),y+h),(x,y+h+R.uniform(-8,6))],'#6a3a30');r=0
    while r*9<h-8:
        k=-(r%2)*9
        while k<w-6:
            a=max(0,k);e=min(w-2,k+17)
            if e-a>4:o+=f'<rect x="{x+a+2:.0f}" y="{y+r*9+2:.0f}" width="{e-a:.0f}" height="7" fill="{R.choice(["#9a5a48","#8c5042","#a4664f","#7e4a3e"])}"/>'
            k+=19
        r+=1
    return o
def win(x,y,dk,lt):
    k=R.random();o=f'<rect x="{x-6}" y="{y-6}" width="64" height="80" fill="{dk}"/><rect x="{x}" y="{y}" width="52" height="68" fill="#1c2024"/>'
    if k<.26:
        for q in range(4):o+=P([(x-9,y+4+q*17+R.uniform(-4,4)),(x+61,y+4+q*17+R.uniform(-6,6)),(x+61,y+16+q*17),(x-9,y+16+q*17)],R.choice(['#7d6a50','#6d5c46','#8a7658']))
    else:
        o+=P([(x,y),(x+20,y),(x,y+30)],'#2c3236')+L(f'M{x+13} {y}V{y+68}M{x+26} {y}V{y+68}M{x+39} {y}V{y+68}',dk,4);WN.append([round(x),round(y)])
    o+=P([(x-8,y+74),(x+60,y+74),(x+60,y+80),(x-8,y+80)],lt)
    for q in(x+R.uniform(0,20),x+R.uniform(30,50)):o+=P([(q,y+80),(q+7,y+80),(q+4,y+80+R.uniform(20,60))],mixc(dk,lt,.35))
    return o
def facade(x,w,h,c):
    h-=62;c=mixc(c,'#8b8472',.45)
    y=430-h;o='';roof=mixc(c,'#6a4236',.6);dk=mixc(c,'#1e1a1c',.58);lt=mixc(c,'#e8dcc0',.25);two=h>=225
    # another floor that nobody ever finished
    if R.random()<.62:
        u=R.uniform(.5,.95)*w;a=x+R.uniform(0,w-u);t=R.uniform(44,74);o+=P([(a,y-t),(a+u,y-t),(a+u,y),(a,y)],'#38352f')
        for k in range(4):q=a+k*(u-16)/3;o+=P([(q,y-t-8),(q+16,y-t-8),(q+16,y),(q,y)],'#858073')+P([(q+10,y-t-8),(q+16,y-t-8),(q+16,y),(q+10,y)],'#5c584e')+L(f'M{q+4:.0f} {y-t-8:.0f}V{y-t-30:.0f}M{q+11:.0f} {y-t-8:.0f}l4 -24','#4a3830',2.6)
        o+=brick(a+16,y-t*.62,u*.3,t*.62)+P([(a-6,y-t-12),(a+u+6,y-t-12),(a+u+6,y-t),(a-6,y-t)],'#6f6a5e')
        o+=P([(x-4,y-8),(x+w+4,y-8),(x+w+4,y+8),(x-4,y+8)],'#77726560'[:7])
    else:o+=P([(x-6,y-26),(x+w+6,y-26),(x+w+2,y+8),(x-2,y+8)],roof)+''.join(L(f'M{x+k*17+8} {y-24}V{y+6}',mixc(roof,'#1a1016',.4),4) for k in range(int(w//17)))+P([(x+w*.3,y-26),(x+w*.62,y-26),(x+w*.6,y-6),(x+w*.34,y-2)],'#77807c')
    o+=P([(x,y),(x+w,y),(x+w,430),(x,430)],c)+P([(x+w*.72,y),(x+w,y),(x+w,430),(x+w*.8,430)],mixc(c,'#1e1a1c',.22))
    o+=P([(x,380),(x+w*.3,368),(x+w*.6,384),(x+w,366),(x+w,430),(x,430)],mixc(c,'#3c3a30',.45)) # damp
    for k in range(int(w//26)):q=x+k*26+R.uniform(0,18);o+=P([(q,y+8),(q+R.uniform(6,18),y+8),(q+6,y+R.uniform(30,110))],mixc(c,'#3c3a30',.34))
    o+=brick(x+R.uniform(8,w*.3),R.uniform(y+40,300),R.uniform(34,66),R.uniform(28,56))
    if w>230:o+=brick(x+w*.62,R.uniform(300,360),R.uniform(40,70),R.uniform(30,50))
    for k in range(3):q,b=x+R.uniform(20,w-20),R.uniform(y+20,360);o+=L(f'M{q:.0f} {b:.0f}l{R.uniform(-14,14):.0f} 22l{R.uniform(-12,12):.0f} 18l{R.uniform(-16,16):.0f} 20',dk,2.4)
    n=2 if w>230 else 1
    for fl in range(2 if two else 1):
        for i in range(n+1 if fl else n):
            a=x+w*(i+.5)/(n+1 if fl else n)-26 if fl else x+w*(.12 if i==0 else .7);o+=win(a,y+17 if fl else(302 if two else 290),dk,lt)
    if two:a=x+w*.36;o+=f'<rect x="{a}" y="{y+100}" width="40" height="26" fill="#a09c8e"/><rect x="{a+24}" y="{y+100}" width="16" height="26" fill="#6f6c62"/><circle cx="{a+13}" cy="{y+113}" r="9" fill="#5a574e"/>'
    a=x+w*.43
    if R.random()<.4:o+=f'<rect x="{a-7}" y="312" width="68" height="118" fill="{dk}"/>'+''.join(f'<rect x="{a}" y="{318+k*10}" width="54" height="8" fill="{"#7f8078" if k%2 else "#6c6d66"}"/>' for k in range(11))
    else:dc=R.choice(['#4c625f','#75504a','#5a5348','#6d5a44']);o+=f'<rect x="{a-7}" y="312" width="68" height="118" fill="{dk}"/><rect x="{a}" y="319" width="54" height="111" fill="{dc}"/>'+P([(a+27,319),(a+54,319),(a+54,430),(a+27,430)],mixc(dc,'#1a1016',.35))+f'<circle cx="{a+22}" cy="376" r="4" fill="#b89a62"/>'
    return o
def gap(x,w):
    o=f'<rect x="{x}" y="250" width="{w}" height="180" fill="#2a2a28"/>'
    for i in range(7):o+=f'<rect x="{x}" y="{404-i*24}" width="{w}" height="14" fill="{mixc("#87847a","#2a2a28",i*.12)}"/>'
    return o
HS=[];x=330
for w,h,c in[(250,250,1),(230,300,0),(270,230,2),(-90,0,0),(240,310,3),(260,250,4),(300,290,7),(230,230,8),(-90,0,0),(280,310,2),(240,240,9),(260,290,0),(230,250,4)]:
    if w<0:s+=gap(x,-w);x+=-w
    else:s+=facade(x,w,h,PAST[c]);HS.append((x,w,h));x+=w
end=x
s+=P([(0,150),(330,150),(330,430),(0,430)],'#5c5b54')+P([(0,150),(330,150),(330,166),(0,166)],'#8a887c')+C('M60 430V290Q170 190 280 290V430Z','#0f0f10')+''.join(f'<rect x="{86+i*4}" y="{404-i*22}" width="{168-i*8}" height="10" fill="{mixc("#77756a","#0f0f10",i*.12)}"/>' for i in range(8))+'<rect x="70" y="186" width="200" height="52" fill="#33413f"/>'+txt('LINE 4',170,229,46,'#b9b29c')+P([(214,186),(270,186),(270,206)],'#5c5b54')
for k in range(9):q=R.uniform(0,320);s+=P([(q,166),(q+14,166),(q+6,166+R.uniform(20,90))],'#45443e')
s+=P([(end,60),(3700,60),(3700,430),(end,430)],'#5e5b53')+P([(end,60),(3700,60),(3700,86),(end,86)],'#8a867a')+P([(end,60),(end+22,60),(end+22,430),(end,430)],'#3a3833')
for k in range(4):s+=P([(end+22,140+k*76),(3700,140+k*76),(3700,144+k*76),(end+22,144+k*76)],'#4a4842')
for k in range(12):q=R.uniform(end+22,3690);s+=P([(q,86),(q+16,86),(q+8,86+R.uniform(40,180))],'#4a4740')
s+=''.join(P([(q,86),(q+44,86),(q+44,300),(q+22,276),(q,300)],'#b03028')+P([(q+30,86),(q+44,86),(q+44,300),(q+30,284)],'#6e1f1c') for q in(end+30,end+320))
gx=end+200;s+=f'<rect x="{gx-105}" y="130" width="210" height="300" fill="#1c1a18"/>'+P([(gx-92,146),(gx-3,146),(gx-3,430),(gx-92,430)],'#6d6a60')+P([(gx+3,146),(gx+92,146),(gx+92,430),(gx+3,430)],'#55534b')+''.join(f'<circle cx="{gx+a}" cy="{b}" r="7" fill="#a89a78"/>' for a in(-76,-20,20,76) for b in(170,240,310,390))+eye(gx,108,24)
s+='<rect y="424" width="3700" height="22" fill="#918e82"/><rect y="444" width="3700" height="10" fill="#33322e"/>'
for k in range(60):q=R.uniform(0,3690);s+=P([(q,424),(q+R.uniform(8,30),424),(q+14,436)],'#6c6a60')
for a,b in[(330,820),(820,1500),(1500,2120),(2120,2800),(2800,3300)]:
    for k in(0,14,31):s+=L(f'M{a} {150+k}Q{(a+b)/2} {236+k*1.6} {b} {146+k}','#15140f',3)
for X in(820,2120,2800):s+=f'<rect x="{X-7}" y="110" width="14" height="330" fill="#45403a"/><rect x="{X}" y="110" width="7" height="330" fill="#25221f"/><rect x="{X-34}" y="138" width="68" height="9" fill="#45403a"/>'+L(f'M{X} 176Q{X+40} 160 {X+62} 176','#25221f',6)+P([(X+44,176),(X+80,176),(X+92,194),(X+32,194)],'#33302b')
for X,c in[(560,'#a9a596'),(610,'#8a6c5c'),(655,'#76838a'),(1750,'#97886a'),(1800,'#a9a596'),(1850,'#8c7276')]:s+=P([(X,216),(X+34,218),(X+32,268),(X+2,266)],c)
O['street']=wrap(s,W,900)
f=''
for i in range(66):a=i*66-30;t=R.uniform(60,140);f+=C(f'M{a} 170C{a-34} {170-t*.7} {a+R.uniform(-20,40)} {170-t} {a+R.uniform(20,60)} {170-t}C{a+60} {170-t*.6} {a+70} 120 {a+84} 170Z',R.choice(['#12302c','#1a4038','#235448','#0f2a26']))
O['front']=wrap(f,4200,170)
O['poster']=wrap('<rect width="120" height="164" fill="#d3261f"/><rect x="7" y="7" width="106" height="150" fill="none" stroke="#f3e6cc" stroke-width="3.4"/>'+eye(60,58,25)+txt('NO PASA',60,120,29,'#f3e6cc')+txt('NADA',60,149,29,'#f3e6cc'),120,164)
O['basta']=wrap(P([(6,20),(60,8),(116,26),(110,60),(118,120),(60,140),(4,128),(12,70)],'#c4574a',.5)+txt('BASTA',60,100,50,'#16323a')+L('M20 106V146M62 106V160M98 104V140','#16323a',5),120,164)
O['end']=wrap('<rect width="700" height="820" fill="#e8b65c"/>'+ry(350,430,30,'#e8b65c','#f0c978',0)+C('M0 640Q180 560 350 600T700 560V1000H0Z','#1f4a4c')+ario(330,470,1.12,'sword'),700,820)
def ic(s):return wrap(s,100,100)
wr=lambda x,y,r,z:f'<g transform="translate({x},{y}) rotate({r}) scale({z})">'+C('M-9 60V-18H9V60Z','#1a1016')+C('M-9 -14C-30 -22 -32 -48 -14 -60L-12 -36H12L14 -60C32 -48 30 -22 9 -14Z','#1a1016')+'</g>'
cr='#f3e6cc'
O['i_slash']=ic(C('M12 74Q22 18 82 14Q40 34 30 82Z',cr)+wr(56,54,40,.82));O['i_smash']=ic(ry(50,56,9,cr,'none',0).replace('2200','50') and P([(50,4),(61,32),(90,18),(74,46),(98,58),(68,64),(74,94),(50,74),(26,94),(32,64),(2,58),(26,46),(10,18),(39,32)],cr)+wr(50,52,0,.76))
O['i_guard']=ic(C('M50 6L88 20V50Q86 80 50 96Q14 80 12 50V20Z',cr)+wr(50,52,45,.62));O['i_brace']=ic(C('M8 84L30 40H70L92 84Z',cr)+C('M34 84L42 20H58L66 84Z','#1a1016')+C('M28 84H72V94H28Z','#1a1016'))
O['i_riposte']=ic(C('M14 50A36 36 0 0 1 80 30L90 14V48H58L70 38A24 24 0 0 0 28 52Z',cr)+wr(52,64,-60,.6));O['i_follow']=ic(C('M6 78Q14 30 60 24Q30 42 22 84Z',cr)+C('M36 84Q44 36 92 30Q62 48 54 90Z',cr)+wr(58,56,45,.6))
INK='#8450b8';INK2='#4d2a75'
_w=ario(0,0,1);_w=_w[_w.index('<path d="M122 300'):-4]
def hand(x,y,z,skin,dark,finger=0):
    h=_w.replace('#a8663f',skin).replace('#38192e',dark).replace('#5a2c3c',mixc(dark,skin,.25))
    return f'<g transform="translate({x},{y}) scale({z})">{h}</g>'
pen='<path d="M186 420L228 150L240 152L204 424Z" fill="#2a2420"/><path d="M228 150L234 118L240 152Z" fill="#8450b8"/>'
glass=L('M-78 -40A32 30 0 1 0 -14 -40A32 30 0 1 0 -78 -40M20 -40A32 30 0 1 0 84 -40A32 30 0 1 0 20 -40M-14 -42Q3 -52 20 -42','#d8d2c0',5)
def clerk(x,y,s=1):
    g=vesna(0,0,1)
    for a,b in[('#8a5a74','#6f7268'),('#3f2648','#33362f'),('#c98a96','#9a9c8e'),('#d9785a','#c4baa2'),('#6b2f42','#77705f'),('#8f5a40','#b88a68'),('#4e2738','#6a4638'),('#d3986c','#dcb48c')]:g=g.replace(a,'@'+b[1:])
    return f'<g transform="translate({x},{y}) scale({s})">{g.replace("@","#")}{glass}{pen}{hand(0,0,1,INK,INK2)}</g>'
O['b_vesna']=wrap(vesna(300,340,1.08),600,720);O['b_button']=wrap(kid(300,340,1.12),600,720);O['b_guard']=wrap(guard(270,340,1.0),600,720)
O['b_line']=wrap(neighbor(300,340,1.08)+hand(270,330,1.05,'#8f5a40','#2f1629')+L('M402 624C430 614 468 616 506 630',INK,30)+L('M440 634C466 632 490 636 508 644',INK2,9),600,720)
O['b_clerk']=wrap(clerk(280,340,1.04),600,720)
O['b_ario']=O['me'];O['b_ink']=O['me'].replace('</svg>',L('M412 574C440 564 478 566 508 580',INK,27)+L('M452 584C474 582 494 586 508 592',INK2,8)+'</svg>')
def grade(t,sat,val,tint=(1.03,1.0,.88),red=0):
    def f(m):
        r,g,b=[int(m[1][i:i+2],16) for i in(0,2,4)]
        if m[1]in('8450b8','4d2a75'):return '#'+m[1]
        q=sat+(red if r>g*2.2 and r>b*2 else 0);l=.3*r+.59*g+.11*b;v=[min(255,max(0,(l*k+(c-l)*q)*val)) for c,k in zip((r,g,b),tint)];return '#%02x%02x%02x'%tuple(int(c) for c in v)
    return re.sub(r'#([0-9a-f]{6})\b',f,t)
GR={'far':(.34,.8),'street':(.8,.98),'front':(.3,.42),'fight':(.42,.62),'poster':(.75,.85),'basta':(.6,1),'end':(.5,.78)}
for k in list(O):
    if k[:2]=='p_' and k!='p_guard':del O[k];continue
    if k[:2]=='i_':continue
    O[k]=O[k].replace('#c46bff','#8d9a90');v=GR.get(k,(.62,.9));O[k]=grade(O[k],v[0],v[1],red=.18)
def small(s):s=re.sub(r'(\d+\.\d)\d+',r'\1',s);return re.sub(r' opacity="1"','',s)
# keep gradients out, and font scales precise
for k in O:O[k]=re.sub(r' opacity="1" ?','',O[k])
open('flatart_full.js','w').write('// built by art/flat.py\nconst FLA='+json.dumps(O,ensure_ascii=False)+';\nconst WNS='+json.dumps(WN)+';\n')
print({k:len(v)//1000 for k,v in O.items()},'end of houses',end,HS)
for k in O:open(f'/tmp/vb/x_{k}.svg','w').write(O[k])
