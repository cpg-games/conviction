# our own devils: papier-mache faces bigger than the people under them. The more horns, the more they have to look after
from street_ink import *
from fight import P,C,L,mixc,G,RG,BL,R as RN,rast
from paint import oil
RD='#2b282c'
def mask(I,x,y,z=1,face='#b8382a',acc='#e2b54a',horns=2,dots='#efe6cc',tongue=1,lw=2.4,child=0,seed=0):
    T=lambda p:(x+p[0]*z,y+p[1]*z);w=lw
    hs={2:[-.62,.62],3:[-.75,0,.75],7:[-1.15,-.8,-.42,0,.42,.8,1.15],1:[0]}[horns]
    for a in hs:
        bx,by=math.sin(a)*74,-math.cos(a)*78-6;L_=(62 if abs(a)<.9 else 46)*(1.15 if horns==2 else 1);tx,ty=bx+math.sin(a*1.25)*L_+(12 if a>0 else -12 if a<0 else 0)*.8,by-math.cos(a*.8)*L_;c=math.cos(a)*15,math.sin(a)*15
        I.shape([T(q) for q in[(bx-c[0],by-c[1]+10),((bx+tx)/2-c[0]*.7+(-7 if a>0 else 7 if a<0 else 0),(by+ty)/2-c[1]*.6),(tx,ty),((bx+tx)/2+c[0]*.7+(-7 if a>0 else 7 if a<0 else 0),(by+ty)/2+c[1]*.6),(bx+c[0],by+c[1]+10)]],acc if hs.index(a)%2==0 else dots,w,hatch=(1,0,20,6*max(.5,z),.6))
        for k in(.35,.6):I.line([T((bx+(tx-bx)*k-c[0]*(1-k),by+(ty-by)*k)),T((bx+(tx-bx)*k+c[0]*(1-k),by+(ty-by)*k-3))],w*.8)
    for s in(-1,1):I.shape([T(q) for q in[(s*78,-34),(s*122,-62),(s*128,-20),(s*108,6),(s*82,6)]],face,w,hatch=(s,.2,70,6*max(.5,z),.5));I.shape([T(q) for q in[(s*90,-26),(s*114,-42),(s*114,-16),(s*94,-4)]],acc,w*.7)
    I.shape([T(q) for q in[(-84,-46),(-60,-88),(0,-98),(60,-88),(84,-46),(88,6),(74,58),(40,96),(0,106),(-40,96),(-74,58),(-88,6)]],face,w*1.25,hatch=[(1,.2,58,7*max(.45,z),.4)])
    # stripes and spots, painted by somebody with a lot of time
    for s in(-1,1):
        I.shape([T(q) for q in[(s*10,-94),(s*34,-88),(s*28,-54),(s*8,-58)]],acc,w*.6);
        for k in range(3):I.shape([T((s*(56+k*9)+7*math.cos(t),20+k*19-k*k*2+7*math.sin(t))) for t in np.linspace(0,6.283,8)[:-1]],dots,w*.55,k=.3)
        # eyes: half a ball each
        I.shape([T(q) for q in[(s*14,-30),(s*20,-54),(s*46,-60),(s*66,-40),(s*62,-14),(s*36,-6),(s*18,-14)]],None,w,paper='#f1ead6');I.dot(*T((s*38,-32)),14*z,'#c4301f');I.dot(*T((s*38,-32)),7*z);
        I.shape([T(q) for q in[(s*8,-52),(s*34,-76),(s*72,-62),(s*68,-50),(s*36,-62),(s*14,-42)]],'#1d1613',w*.7,paper='#1d1613')
    I.shape([T(q) for q in[(-20,-10),(-32,14),(-22,28),(0,22),(22,28),(32,14),(20,-10),(0,-20)]],mixc(face,'#3a1010',.25),w,hatch=(1,.3,70,5*max(.5,z),.5));I.dot(*T((-13,17)),5*z);I.dot(*T((13,17)),5*z)
    I.shape([T(q) for q in[(-62,38),(-30,46),(0,42),(30,46),(62,38),(54,72),(24,88),(0,90),(-24,88),(-54,72)]],None,w,paper='#130c0b')
    if tongue:I.shape([T(q) for q in[(-14,64),(14,64),(18,100),(6,122),(-6,122),(-18,100)]],'#c4574a',w*.9);I.line([T((0,68)),T((0,108))],w*.6)
    for k in(-44,-26,26,44):I.shape([T(q) for q in[(k-8,43),(k+8,43),(k,62)]],None,w*.7,sp=0,paper='#f1ead6')
    for s in(-1,1):I.shape([T(q) for q in[(s*40,76),(s*56,70),(s*62,30),(s*50,44)]],None,w*.8,paper='#f1ead6')
def bells(I,x,y,w,n,z=1):
    I.shape([(x-w,y-7*z),(x,y),(x+w,y-7*z),(x+w,y+8*z),(x,y+15*z),(x-w,y+8*z)],'#3a2c28',2.2*z**.5)
    for i in range(n):q=x-w+w*2*(i+.5)/n;I.shape([(q-9*z,y+10*z),(q,y+5*z),(q+9*z,y+10*z),(q+11*z,y+26*z),(q-11*z,y+26*z)],'#c39238',1.9*z**.5);I.dot(q,y+27*z,3*z)
def rattle(I,x,y,ang,z=1,c='#c39238'):
    R=lambda p:(x+(p[0]*math.cos(ang)-p[1]*math.sin(ang))*z,y+(p[0]*math.sin(ang)+p[1]*math.cos(ang))*z)
    I.shape([R(p) for p in[(-5,50),(-5,-40),(6,-40),(6,50)]],'#7a5a3a',2.2*z**.4,sp=0);I.shape([R(p) for p in[(-24,-62),(-26,-88),(-12,-112),(12,-112),(26,-88),(24,-62),(0,-40)]],c,2.4*z**.4,hatch=(1,.2,60,6*max(.5,z),.5));I.line([R((-25,-80)),R((0,-76)),R((25,-80))],2*z**.4);I.line([R((-25,-72)),R((0,-68)),R((25,-72))],2*z**.4,'#b8382a')
def seven():
    I=Ink(600,720,1.15,41);cloth_body(I,290,480,410,CHAR,patch=0);[I.line([(150+k*70,560),(140+k*74,720)],2,'#5a1814') for k in range(5)]
    I.shape([(170,476),(290,540),(410,476),(440,520),(290,612),(140,520)],'#e2b54a',3,hatch=(.3,1,20,7,.45));bells(I,290,640,150,7,1.15)
    mask(I,290,300,1.5,OCHRE,BONE,7,BLACK);rattle(I,500,500,.25,1.5);I.shape([(420,600),(470,560),(520,600),(520,740),(420,740)],RD,2.8,hatch=(1,0,70,6,.5));I.fist(504,572,1.35,.2,SK3);return I.out()
def tiny():
    I=Ink(600,720,1.15,43);cloth_body(I,296,590,230,CHAR,patch=0);bells(I,296,690,84,4,.9);mask(I,296,400,1.36,BONE,OCHRE,2,BLACK,child=1);I.hand(170,650,1.05,-.6,SK,-1,.2);rattle(I,430,590,.5,1);I.fist(420,626,.85,.4,SK);return I.out()
def full(I,arms=0,horns=7,face='#b8382a',acc='#e2b54a',dots='#efe6cc',c=RD,big=1):
    for s in(-1,1):limb(I,(s*34,-150),(s*46,-26),24,16,c,(1,0,80,6,.6),3);I.shape([(s*26,-34),(s*22,0),(s*60,6),(s*96,2),(s*88,-18),(s*60,-34)],SK3,3,hatch=(0,1,10,6,.5));bells(I,s*46,-44,22,3,.55)
    I.shape([(-50,-348),(-82,-300),(-80,-220),(-96,-120),(0,-108),(96,-120),(80,-220),(82,-300),(50,-348)],c,3.4,hatch=(1,.1,72,7,.45));[I.line([(k*22,-330),(k*26,-120)],1.8,'#5a1814') for k in(-3,-2,-1,0,1,2,3)];bells(I,0,-216,84,7,.9)
    I.shape([(-76,-352),(0,-300),(76,-352),(96,-318),(0,-246),(-96,-318)],acc,3,hatch=(.3,1,20,6,.45))
    up=arms
    for s in(-1,1):
        h=(up==1 and s<0) or(up==2 and s>0) or up==3;e=(s*138,-300) if h else(s*128,-250);w=(s*150,-392) if h else(s*140,-160);limb(I,(s*74,-322),e,20,15,c,None,3);limb(I,e,w,15,12,c,None,3)
        if s>0 or up==3:rattle(I,w[0]+4*s,w[1]-(26 if h else -20),s*(.25 if h else 2.7),.95);I.fist(w[0],w[1]-6,.8,s*.2,SK3)
        else:I.hand(w[0],w[1]+6,.9,math.pi*(1 if h else 0)+.1*s,SK3,s,.1)
    mask(I,0,-420,1.0 if big else 1.15,face,acc,horns,dots)
def foe():I=Ink(560,600,1.5,44,-280,-590,1.05);full(I,3,face=OCHRE,acc=BONE,dots=BLACK);return I.out()
KIND=dict(seven=dict(horns=7,face=OCHRE,acc=BONE,dots=BLACK),baker=dict(horns=2,face=SLATE,acc=BONE,dots=OCHRE,c=PALE),tiny=dict(horns=2,face=BONE,acc=OCHRE,dots=BLACK),dv1=dict(horns=3,face=CHAR,acc=OCHRE,dots=BONE),dv2=dict(horns=2,face=WOOD,acc=BONE,dots=OCHRE))
def street(n,f):
    k=.33*(.66 if n=='tiny' else 1);vb=(-74,-262,170,272);I=Ink(170,272,1.7,45+f,vb[0]/k,vb[1]/k,1);I.S*=k;I.FIELD=0;full(I,f,big=n!='tiny',**KIND[n]);return I.out()
# ---- the yard, at the bottom of the dark stairs. 1800 x 900
def yard(vb=(0,0,1800,900),w=1800,h=900):
    RN.seed(21);s='<rect width="1800" height="900" fill="#12181c"/>'
    for k in range(7):s+=f'<ellipse cx="{RN.uniform(0,1800):.0f}" cy="{RN.uniform(0,120):.0f}" rx="{RN.uniform(200,400):.0f}" ry="30" fill="#232b2e" filter="url(#b30)"/>'
    # backs of houses, all the way up
    x=-20
    for q,hh,c in((330,360,'#5f574c'),(260,300,'#56605a'),(380,390,'#6b5a4c'),(300,320,'#5c5a4c'),(300,400,'#665048'),(320,330,'#545c5e')):
        y=450-hh;s+=P([(x,y),(x+q,y),(x+q,450),(x,450)],c)+P([(x+q*.75,y),(x+q,y),(x+q,450),(x+q*.8,450)],mixc(c,'#14100e',.4))+P([(x-6,y-12),(x+q+6,y-12),(x+q+6,y),(x-6,y)],'#38332c')
        for k in range(int(q//30)):a=x+k*30+RN.uniform(0,18);s+=P([(a,y),(a+12,y),(a+6,y+RN.uniform(50,190))],mixc(c,'#221d18',.5),.7)
        for k in range(9):a,b=x+RN.uniform(6,q-40),RN.uniform(y+20,420);s+=f'<rect x="{a:.0f}" y="{b:.0f}" width="{RN.uniform(16,40):.0f}" height="8" fill="{RN.choice(["#7d4a3c","#8a5646","#6e4236"])}"/>'
        for a in(.16,.6):
            wx,wy=x+q*a,y+34;lit=RN.random()<.28;s+=f'<rect x="{wx-6:.0f}" y="{wy-6:.0f}" width="62" height="78" fill="#241f1b"/><rect x="{wx:.0f}" y="{wy:.0f}" width="50" height="66" fill="{"#c98f48" if lit else "#101417"}"/>'+L(f'M{wx+16:.0f} {wy:.0f}V{wy+66:.0f}M{wx+33:.0f} {wy:.0f}V{wy+66:.0f}','#241f1b',4)
        x+=q
    # stairs coming down on the left
    s+=P([(40,120),(300,120),(300,450),(40,450)],'#0f1112')
    for i in range(12):s+=f'<rect x="{52+i*4}" y="{432-i*25}" width="{236-i*8}" height="15" fill="{mixc("#8a8577","#0f1112",i*.075)}"/>'
    s+=P([(26,108),(52,108),(52,450),(26,450)],'#746f62')+P([(288,108),(314,108),(314,450),(288,450)],'#746f62')+P([(20,92),(320,92),(320,112),(20,112)],'#8a8577')
    # the wall where the faces hang: boards, nails, lamps
    s+=P([(420,196),(960,190),(964,214),(420,220)],'#5d4630')+P([(420,322),(960,318),(962,340),(420,344)],'#5d4630')
    # curtain, with feet under it
    s+=P([(1010,150),(1300,150),(1306,170),(1004,170)],'#4a3826')
    for k in range(10):s+=C(f'M{1012+k*29} 168Q{1006+k*29} 290 {1014+k*29} 410L{1040+k*29} 412Q{1046+k*29} 280 {1041+k*29} 168Z',['#7c3a30','#6a3028','#8a4638'][k%3])
    s+='<rect x="1008" y="410" width="294" height="34" fill="#0c0b0a"/>'
    for k in range(9):a=1030+k*30;s+=C(f'M{a} 414h9v16q9 2 9 9h-18Z',['#8a5a38','#a87c58','#6f4630'][k%3])
    # oven
    s+=C('M1392 450V300Q1392 170 1540 168Q1690 170 1690 300V450Z','#7a5a48')+C('M1600 172Q1690 190 1690 300V450H1600Z','#4a342a')+P([(1500,170),(1570,170),(1566,20),(1506,20)],'#5e473a')+P([(1546,170),(1570,170),(1566,20),(1546,20)],'#382a22')
    for k in range(24):a,b=RN.uniform(1400,1660),RN.uniform(200,430);s+=f'<rect x="{a:.0f}" y="{b:.0f}" width="34" height="13" fill="{RN.choice(["#8f6a54","#6b4c3c","#94705c"])}"/>'
    s+=C('M1456 410V330Q1460 268 1540 266Q1620 268 1624 330V410Z','#1c0f0a')+C('M1470 410V336Q1474 284 1540 282Q1606 284 1610 336V410Z','#d8601e')+C('M1490 410Q1486 350 1512 330Q1520 352 1536 310Q1556 350 1566 336Q1592 360 1588 410Z','#ffc25a')+P([(1430,410),(1650,410),(1656,428),(1424,428)],'#8d8474')
    # ground
    s+='<rect y="446" width="1800" height="460" fill="#5c574b"/>'
    for j in range(15):
        for i in range(27):s+=f'<rect x="{i*72+(j%2)*36-30}" y="{448+j*32}" width="69" height="29" rx="4" fill="{RN.choice(["#6a6455","#625d50","#706a5a","#5a5549"])}"/>'
    s+='<rect y="442" width="1800" height="12" fill="#2a2620"/>'
    for i in range(26):a,b=RN.uniform(0,1760),RN.uniform(480,860);q=RN.uniform(16,50);s+=f'<ellipse cx="{a:.0f}" cy="{b:.0f}" rx="{q*1.6:.0f}" ry="{q*.4:.0f}" fill="{RN.choice(["#4c483e","#544f44"])}"/>'
    # a ring worn into the stones by dancing
    s+='<ellipse cx="860" cy="650" rx="330" ry="104" fill="none" stroke="#857d68" stroke-width="26" opacity=".55"/><ellipse cx="860" cy="650" rx="300" ry="92" fill="#7a735f" opacity=".35"/>'
    # strings of small lamps
    for a,b,dy in((300,1010,70),(1010,1690,60),(520,1392,120)):
        s+=L(f'M{a} 128Q{(a+b)/2} {128+dy*2} {b} 128','#0e0d0b',3)
        for k in range(1,9):t=k/9;q=a+(b-a)*t;v=128+dy*4*t*(1-t);s+=f'<circle cx="{q:.0f}" cy="{v+9:.0f}" r="34" fill="url(#lm)"/><circle cx="{q:.0f}" cy="{v+9:.0f}" r="7" fill="#ffd98a"/>'
    d=RG('lm','#ffb84a',.6)+RG('ov','#ff8a2e',.55)+BL
    s+='<ellipse cx="1540" cy="380" rx="430" ry="260" fill="url(#ov)"/>'
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb[0]} {vb[1]} {vb[2]} {vb[3]}" width="{w}" height="{h}"><defs>{d}</defs>{s}</svg>'
def wallmasks(im,vb,z):
    # the hanging faces are ink, like people: they belong to somebody
    for x,y,k,a in((470,268,.44,dict(horns=3,face='#4c6a9a')),(590,262,.5,dict(horns=2,face='#7a8f3f',acc='#d9d0b8',dots='#b8382a')),(716,266,.46,dict(horns=1,face='#8a5f8a')),(836,262,.5,dict(horns=3,face='#c98f48',acc='#b8382a')),(930,270,.38,dict(horns=2,face='#e2b54a',acc='#3f6f69'))):
        I=Ink(150,150,z*1.0,int(x),0,0,1);mask(I,75,84,k,lw=1.7,**a);o=I.out();X,Y=int((x-75-vb[0])*z),int((y-84-vb[1])*z);h,w=o.shape[:2];x0,y0,x1,y1=max(0,X),max(0,Y),min(im.shape[1],X+w),min(im.shape[0],Y+h)
        if x1<=x0 or y1<=y0:continue
        q=o[y0-Y:y1-Y,x0-X:x1-X];al=q[...,3:].astype(np.float32)/255;im[y0:y1,x0:x1]=(im[y0:y1,x0:x1]*(1-al)+q[...,:3]*.82*al).astype(np.uint8)
    return im
def job(j):
    if j=='yard':o=oil(rast(yard(),1,'yd')[...,:3],((17,.42),(9,.45),(5,.52),(3,.6)),jit=.9);cv2.imwrite('/tmp/pic/yard.png',wallmasks(o,(0,0),1))
    if j=='ybg':
        vb=(330,-40,1240,697);b=rast(yard(vb,1600,900),1,'yb').astype(np.float32)[...,:3];h,w=b.shape[:2];yy,xx=np.mgrid[0:h,0:w];v=np.clip(1.12-((xx/w-.62)**2*1.5+(yy/h-.5)**2*1.3)*1.5,.3,1.1)[...,None]
        o=oil(np.clip(b*v,0,255).astype(np.uint8),((22,.42),(12,.44),(6,.52),(3.2,.62)),jit=.9);o=wallmasks(o,vb,1600/1240);cv2.imwrite('/tmp/vb/y_bg.png',o)
    if j=='foe':cv2.imwrite('/tmp/vb/y_foe.png',foe())
    if j in('b_seven','b_tiny'):cv2.imwrite(f'/tmp/pic/{j}.png',dict(b_seven=seven,b_tiny=tiny)[j]())
    if j[:2]=='f:':n,f=j[2:].split(':');cv2.imwrite(f'/tmp/pic/f_{n}_d_{f}.png',street(n,int(f)))
if __name__=='__main__':
    import sys
    J=['yard','ybg','foe','b_seven','b_tiny']+[f'f:{n}:{f}' for n in KIND for f in(0,1,2)];a=sys.argv[1:]
    with Pool(2) as p:p.map(job,[j for j in J if not a or j in a],chunksize=1)
