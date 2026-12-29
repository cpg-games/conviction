from people import *
import sys
from multiprocessing import Pool
def limb(I,a,b,w0,w1,f,hatch=None,w=1.25):
    dx,dy=b[0]-a[0],b[1]-a[1];l=math.hypot(dx,dy) or 1;nx,ny=-dy/l,dx/l;m=((a[0]+b[0])/2,(a[1]+b[1])/2);wm=(w0+w1)/2*.92
    I.shape([(a[0]+nx*w0,a[1]+ny*w0),(m[0]+nx*wm,m[1]+ny*wm),(b[0]+nx*w1,b[1]+ny*w1),(b[0]-nx*w1,b[1]-ny*w1),(m[0]-nx*wm,m[1]-ny*wm),(a[0]-nx*w0,a[1]-ny*w0)],f,w,k=.5,hatch=hatch)
ro=lambda x,y,a,l:(x+math.sin(a)*l,y+math.cos(a)*l)
SP=dict(ario=dict(c='#3f6f69',p='#4a4238',s=SK,h='curl',sc='#c39238'),vesna=dict(c='#7a5a68',p=None,s=SK3,h='bun',hc='#c9c4b8',sc='#b0623c',long=1),button=dict(c='#cf9f45',p='#4c5660',s=SK,h='helm',kid=1),
 w1=dict(c='#b0623c',p=None,s=SK2,h='hair',hc='#2a211d',long=1,ink=1,bag='#77725f'),w2=dict(c='#5f7a86',p='#4a4238',s=SK,h='cap',hc='#4a4a46',ink=1),w3=dict(c='#8b8a62',p=None,s=SK2,h='shawl',hc='#6e5560',long=1,ink=1),w4=dict(c='#8a5f68',p=None,s=SK3,h='shawl',hc='#a39c8c',long=1,ink=1,bag='#5b6c5f'),singer=dict(c='#d9d0b8',p='#6a4a36',s=SK2,h='hat',hc='#6a4a36'),w5=dict(c='#4c6a5c',p='#4a4238',s=SK2,h='hair',hc='#1d1613',ink=1),clerk=dict(c='#777a6c',p=None,s=SK3,h='bun',hc='#b5b1a4',long=1),
 youth=dict(c='#ddd2ba',p='#44505e',s=SK,h='moto',sc='#d8a840'))
def headR(I,q,x,y,z=1):
    n=next(k for k in SP if SP[k] is q)
    if n in HEADS:
        zz={'button':.2,'w1':.17,'w2':.17,'w3':.17,'w4':.17,'w5':.17}.get(n,.172)*z;I.push(x-(1 if n[0]!='w' else 2),y+9,zz);HEADS[n](I);I.pop();return
    R=lambda p:(x+p[0]*z,y+p[1]*z);I.piece([R(p) for p in[(-13,-40),(-15,-6),(6,4),(14,-6),(15,-38)]],TAN,'plaster');I.piece([R(p) for p in[(-2,-20),(20,-22),(24,-10),(14,0),(-2,-2)]],CHAR,'tin');I.piece(I.circ(*R((19,-8)),6),OCHRE,'tin',w=1.6);I.dot(*R((10,-27)),2);I.piece([R(p) for p in[(-20,-22),(-20,-46),(-6,-60),(10,-60),(21,-44),(20,-32),(-6,-31),(-10,-18)]],BONE,'tin')
def headF(I,q,x,y,z=1,up=0):
    if not up:return headR(I,q,x,y,z)
    n=next(k for k in SP if SP[k] is q);I.push(x,y+9,.172*z)
    if n=='ario':backhead(I)
    elif n=='button':
        I.piece([(-100,-200),(100,-200),(80,-20),(-80,-20)],TAN,'plaster');I.piece([(-134,-206),(-142,-300),(-108,-352),(-40,-380),(48,-380),(110,-350),(140,-298),(134,-206)],SLATE,'tin');I.piece([(-146,-218),(146,-220),(148,-196),(-148,-192)],PALE,'tin');[I.piece(I.circ(a,b,24),c,'tin') for a,b,c in((-70,-280,BONE),(30,-320,OCHRE),(80,-250,BONE))]
    else:
        I.piece([(-120,-200),(-116,-300),(-60,-345),(60,-345),(116,-300),(120,-200),(80,-20),(-80,-20)],PALE,'cloth');I.piece(I.circ(0,-384,50),PALE,'cloth')
    I.pop()
def backhead(I):
    for i in range(34):
        t=i/33;x=-112+t*224;I.curl(x,-326-10*math.sin(t*3.1),-1.57+(t-.5)*1.9+I.r.normal(0,.3),I.r.uniform(46,108),1 if I.r.random()>.45 else -1,1.7,OCHRE if i%3 else PALE,end=5.5 if i%9==4 else None)
    I.gear(-138,-186,32,9);I.piece([(160,-222),(122,-232),(120,-150),(150,-146),(168,-176)],PALE,'tin');I.piece(I.circ(146,-186,13,n=16),CHAR,'tin',w=2)
    I.piece([(-126,-316),(-50,-342),(-44,-6),(-92,-24),(-120,-110)],TAN,'wood',ang=89);I.piece([(-54,-344),(52,-350),(50,2),(-48,2)],WOOD,'wood',ang=91);I.piece([(46,-346),(110,-326),(128,-250),(118,-110),(90,-24),(46,-2)],WOOD,'wood',ang=88,dark=.18)
    I.piece([(-96,-150),(18,-166),(26,-74),(-80,-58)],SLATE,'tin');I.rivets([(-88,-140),(14,-154)],6);I.rivets([(-74,-68),(18,-82)],5);I.piece([(-134,-276),(136,-298),(138,-262),(-130,-240)],BLACK,'cloth');[I.dot(-112+q*22,-256-q*1.9,4.4,OCHRE) for q in range(11)];I.stitch([(-128,-266),(134,-288)],26,5,1.1,BONE);I.piece([(52,-300),(86,-304),(90,-248),(56,-244)],OCHRE,'tin');I.piece([(60,-292),(80,-294),(82,-258),(62,-256)],BLACK,'cloth',w=1.6);I.dab([(-90,-300),(-40,-316),(10,-320)],24,[BONE,WHITE,TAN],load=.8,dry=.8);I.screw(-100,-60,6);I.screw(86,-60,6)
def foot(I,x,y,q,d=1):
    f=q['s'] if q['p'] is None else '#3a2f28';I.shape([(x-6*d,y-9),(x-8*d,y),(x+6*d,y+1),(x+20*d,y),(x+19*d,y-5),(x+7*d,y-9)],f,1.4,k=.4)
def fig(n,d,fr):
    q=SP[n];big=n in('ario','youth');vb=(-74,-262,170,272) if big else(-50,-216,112,226);I=Ink(vb[2],vb[3],1.7,abs(hash(n+d))%99+3,vb[0],vb[1],1.);I.FIELD=0;I.HALO=1.5;kid=q.get('kid');Z=.72 if kid else 1
    I.o=(vb[0]/Z,vb[1]/Z);I.S*=Z;I.lw=1/Z
    mv=n!='singer' and fr not in('i',) and fr[0]!='s';ph=int(fr)*math.pi/4 if mv else 0;legc=q['p'] or q['s'];co=q['c'];H=(1,.1,70,3.6,.42,.8);bob=-abs(math.cos(ph))*3 if mv else 0;HD=q['s'] if not q.get('ink') else INKP
    hem=-34 if q.get('long') else -62;hz=.34
    if d=='r':
        S=math.sin(ph)*.58 if mv else .07
        def leg(a,lift):
            k=ro(0,-74+bob,a,38);kn=max(0,-math.cos(ph+lift))*.95 if mv else 0;f=ro(*k,a-kn,36);limb(I,(0,-74+bob),k,6.5,4.6,legc);limb(I,k,f,4.6,3.4,legc);foot(I,f[0],f[1]+3,q)
        def arm(a,b,col,hd,z=hz):
            e=ro(-2,-120+bob,a,30);w=ro(*e,a+b,30);limb(I,(-2,-120+bob),e,6.5,5,col);limb(I,e,w,5,4,col);return w
        w=arm(S*.9,.3 if mv else .1,co,HD);I.hand(w[0],w[1]+4,hz,-S*.4,q['s'],1,.2);leg(-S,math.pi);leg(S,0)
        if n=='youth':c=math.sin(ph)*6;I.shape([(-4,-128),(-30,-122),(-58-c,-108),(-50-c,-96),(-66-c,-78),(-40,-80),(-22,-70),(-8,-96)],q['sc'],1.5,hatch=(0,1,20,4,.5,.8))
        t=S*8;I.shape([(-10,-130+bob),(-15,-104+bob),(-17-abs(t),hem),(0,hem+4),(17+abs(t),hem+1),(13,-104+bob),(8,-131+bob)],co,1.6,k=.6,hatch=(-1,.1,105,3.6,.42,.8))
        if q.get('bag'):I.shape([(-26,-66),(-8,-68),(-6,-38),(-28,-36)],q['bag'],1.4,k=.5,hatch=(1,0,60,4,.5,.8));I.line([(-23,-66),(-17,-82),(-11,-67)],1.4)
        I.shape([(-6,-126+bob),(-5,-142+bob),(6,-142+bob),(7,-126+bob)],q['s'],1.3,k=.3);headR(I,q,0,-138+bob)
        if q.get('sc'):I.shape([(-13,-140+bob),(0,-134+bob),(13,-141+bob),(14,-131+bob),(0,-124+bob),(-14,-131+bob)],q['sc'],1.4,k=.4)
        if n=='ario':
            I.shape([(-10,-134+bob),(-28-abs(S)*16,-118+bob),(-32-abs(S)*18,-106+bob),(-22-abs(S)*10,-108+bob),(-6,-126+bob)],q['sc'],1.4,k=.4)
            sw=[-.6,2.7,2.0,1.4][int(fr[1])] if fr[0]=='s' else .5-S*.35;e=ro(-2,-120+bob,sw,30);w=ro(*e,sw+.25,30);wa={0:-2.6,1:.35,2:.9,3:1.7}[int(fr[1])] if fr[0]=='s' else .95-S*.3
            wrench(I,w[0]/.25,w[1]/.25,wa,250,.25) if 0 else wr(I,w[0],w[1]+4,wa,.19 if fr[0]=='s' else .235);limb(I,(-2,-120+bob),e,6.5,5,co);limb(I,e,w,5,4,co);I.fist(w[0],w[1]+2,.27,wa,q['s'])
        else:
            a=-S*.9 if mv else .12;w=arm(a,.3 if mv else .15,co,HD);I.hand(w[0],w[1]+4,hz,-a,q['s'],1,.2,INKP if q.get('ink') else None)
        if n=='youth':I.piece([(8,-138),(32,-135),(31,-54),(7,-58)],WOOD,'wood');[I.line([(13,y),(27,y+1)],2,'#f0e8d2') for y in(-116,-104,-86)]
    else:
        up=d=='u';k=math.sin(ph) if mv else 0
        for s in(-1,1):l=max(0,s*k)*11;limb(I,(s*7,-74+bob),(s*9,-6-l),6.5,3.6,legc);I.shape([(s*3,-9-l),(s*2,1-l),(s*12,4-l),(s*22,1-l),(s*15,-8-l)],q['s'] if q['p'] is None else '#3a2f28',1.4,k=.4)
        
        for s in(-1,1):
            cl=n=='clerk';e=(s*25,-96+bob);w=(s*(12 if cl else 27),-70+bob+s*k*6);limb(I,(s*12,-122+bob),e,6.5,5,co);(n!='singer' or s<0) and limb(I,e,(-10,-86) if n=='singer' else w,5,4,co);n!='singer' and I.hand(w[0],w[1]+3,hz*(1.15 if cl else 1),s*-.1,INKP if cl and s>0 else q['s'],-s,.3,INKP if q.get('ink') and s>0 else None)
        I.shape([(-8,-131+bob),(-16,-124+bob),(-17,-100+bob),(-22,hem),(0,hem+4),(22,hem),(17,-100+bob),(16,-124+bob),(8,-131+bob)],co,1.6,k=.6,hatch=H);I.line([(0,-126+bob),(1,hem+3)],1.2)
        I.shape([(-6,-128+bob),(-6,-142+bob),(6,-142+bob),(6,-128+bob)],q['s'],1.3,k=.3);headF(I,q,0,-138+bob,1,up)
        if q.get('sc'):I.shape([(-15,-140+bob),(0,-133+bob),(15,-140+bob),(16,-130+bob),(0,-122+bob),(-16,-130+bob)],q['sc'],1.4,k=.4);(not up) and n=='ario' and I.shape([(-9,-128),(-14,-98),(-5,-96),(0,-126)],q['sc'],1.4,k=.4)
        if n=='singer':g=2 if fr=='1' else 0;I.shape([(-26,-84),(-18,-98),(-4,-92),(8,-100),(18,-88),(12,-70),(-6,-68),(-18,-62)],'#c98f48',1.6,k=.4);I.shape([(8,-88),(42,-108),(45,-103),(12,-81)],'#7a5338',1.5,sp=0);I.dot(-1,-82,4,'#2a1a12');I.shape([(-14,-94+g),(-4,-92+g),(2,-84+g),(-6,-78+g),(-15,-82+g)],SK2,1.5,sp=0);I.shape([(30,-106),(38,-112),(44,-104),(36,-96)],SK2,1.5,sp=0)
        if up and n=='ario':wr(I,30,-66,.35);I.fist(30,-66,.27,.35,q['s'])
        if not up and n=='ario':wr(I,-28,-68,-.3);I.fist(-28,-68,.27,-.3,q['s'])
    return I.out()
def wr(I,x,y,a,z=.235):
    return wrench(I,x,y,a,220,z)
    R=lambda p:(x+(p[0]*math.cos(a)-p[1]*math.sin(a))*z,y+(p[0]*math.sin(a)+p[1]*math.cos(a))*z);l=220
    I.shape([R(p) for p in[(-13,70),(-11,-l),(13,-l),(15,70)]],'#9aa199',1.3,sp=0,k=.3);I.shape([R(p) for p in[(-14,-l+6),(-46,-l-20),(-50,-l-66),(-26,-l-100),(-19,-l-52),(0,-l-42),(21,-l-54),(29,-l-102),(52,-l-62),(44,-l-16),(14,-l+6)]],'#b2b8b0',1.4,k=.3)
# the guard, whole. A great red bell on small legs
def guardfull(I,sit=0,sword=1):
    if not sit:
        for q in(-1,1):I.piece([(q*18,-150),(q*54,-150),(q*60,-26),(q*28,-24)],CHAR,'cloth',ang=88);I.piece([(q*20,-56),(q*66,-58),(q*68,-20),(q*104,-4),(q*102,8),(q*18,8)],BLACK,'cloth',ang=20,w=2.8);I.dab([(q*40,-46),(q*46,-14)],9,[PALE,CHAR],load=.8,dry=.9)
    I.piece([(-60,-316),(-88,-280),(-90,-206),(-118,-92),(0,-84),(2,-316)],RED,'tin',ang=66,w=3);I.piece([(0,-316),(60,-316),(88,-280),(90,-206),(118,-92),(0,-84)],RED,'tin',ang=114,w=3,dark=.2);I.rivets([(-104,-100),(-12,-94)],6,3.4,OCHRE);I.rivets([(12,-94),(104,-100)],6,3.4,OCHRE);I.piece([(-14,-316),(14,-316),(16,-88),(-16,-88)],BLACK,'cloth');[(I.piece(I.circ(0,y,6,n=14),OCHRE,'tin',w=1.6),) for y in(-286,-258,-230)]
    I.piece([(-94,-212),(94,-212),(98,-180),(-98,-180)],BLACK,'cloth',ang=0);I.piece([(-24,-216),(24,-216),(24,-176),(-24,-176)],OCHRE,'tin');I.piece([(-13,-206),(13,-206),(13,-186),(-13,-186)],BLACK,'cloth',w=1.6)
    for k in range(3):I.piece([(-72+k*18,-270),(-58+k*18,-270),(-60+k*18,-250),(-70+k*18,-250)],[OCHRE,BLACK,BONE][k],'cloth',w=1.4,sh=.4);I.piece(I.circ(-65+k*18,-242,8,n=10),OCHRE,'tin',w=1.5,sh=.4)
    A=lambda a,b,w0,w1:limb(I,a,b,w0,w1,'#b0281d',None,3)
    A((-76,-298),(-132,-214),21,17);I.rivets([(-124,-226),(-138,-206)],2,4,OCHRE);A((-132,-214),(-128,-124),17,14);I.piece([(-146,-134),(-110,-134),(-112,-112),(-144,-112)],BONE,'cloth',w=2);I.hand(-128,-98,.95,.08,'#2b282c',1,.2)
    if sword:I.hissword(152,-190,.72,.42,2.2,long=3.);A((76,-298),(134,-246),21,17);A((134,-246),(148,-196),17,14);I.fist(151,-176,.86,.42,'#2b282c')
    else:A((76,-298),(128,-206),21,17);A((128,-206),(98,-122),17,14);I.hand(94,-104,.95,.2,'#2b282c',-1,.2)
    for q in(-1,1):x=q*82;I.piece([(x-44,-304),(x-34,-332),(x,-340),(x+36,-331),(x+46,-302),(x,-294)],OCHRE,'tin',w=2.6);[I.line([(x-38+k*8.4,-300),(x-39+k*8.7,-272)],2.8) for k in range(10)];[I.line([(x-38+k*8.4,-300),(x-39+k*8.7,-275)],1.1,c=OCHRE) for k in range(10)]
    helmet(I,0,-534,.58);I.push(0,-534,.58);inner(I,-122,206,1.01);I.pop()
def back(ink=0):
    I=Ink(700,700,1.4,21,-230,-190,1.15)
    I.piece([(-60,100),(-150,130),(-192,214),(-206,360),(-202,570),(6,570),(2,110)],SLATE,'cloth',ang=82,w=3);I.piece([(0,108),(60,100),(150,134),(192,214),(214,360),(212,570),(4,570)],SLATE,'cloth',ang=98,w=3,dark=.16);I.stitch([(3,140),(6,560)],26,10,2,BONE)
    I.piece([(-140,250),(-60,242),(-54,336),(-134,344)],TAN,'cloth',ang=14);I.stitch([(-140,250),(-60,242),(-54,336),(-134,344),(-140,250)],30,11,1.9);I.piece([(-104,440),(-24,436),(-22,470),(-102,474)],SLATE,'cloth',ang=0);I.piece([(24,436),(104,432),(104,468),(24,470)],SLATE,'cloth',ang=0,dark=.1);[(I.piece(I.circ(x,452,7,n=14),OCHRE,'tin',w=1.6)) for x in(-90,-36,38,92)]
    wrench(I,302,372,.24,250,.95);I.piece([(118,160),(172,152),(256,276),(212,316),(150,250)],SLATE,'cloth',ang=130,w=3);I.piece([(210,318),(258,272),(306,330),(266,372)],SLATE,'cloth',ang=130,w=3,dark=.1);I.piece([(258,372),(306,328),(322,348),(276,390)],BONE,'cloth',w=2.4);I.fist(298,378,1.34,.24,SK,INKP if ink else None)
    I.piece([(-36,50),(36,50),(42,126),(-42,126)],WOOD,'wood',dark=.15,w=2.8);I.push(0,96,.66);backhead(I);I.pop()
    I.piece([(-70,120),(-136,232),(-132,300),(-88,296),(-30,150)],OCHRE,'cloth',ang=60,w=2.8);[I.line([(-126+q*9,300),(-130+q*9,330)],2.4,sp=0) for q in range(5)];I.piece([(-118,70),(-60,108),(0,116),(62,106),(118,64),(126,108),(68,152),(0,162),(-70,154),(-128,114)],OCHRE,'cloth',ang=8,w=2.8);[I.line([(q*20,114-abs(q)*3),(q*21,156-abs(q)*3.4)],1.7) for q in range(-5,6)];return I.out()
def foe():I=Ink(560,600,1.5,22,-210,-580,1.05);guardfull(I);return I.out()
def small(sit):
    I=Ink(220,250,1.7,23,-110/.44,-240/.44,1);I.S*=.44;I.lw=1.15
    if sit:
        I.o=(-110/.44,-240/.44+(-118));guardfull(I,1,0);
        for s in(-1,1):I.shape([(s*30,-104),(s*70,-128),(s*128,-116),(s*140,-88),(s*60,-84)],'#4a4038',3);I.shape([(s*118,-124),(s*110,-86),(s*150,-84),(s*172,-90),(s*150,-118)],'#2a2320',3)
        I.shape([(-196,-96),(20,-90),(56,-84),(20,-78),(-196,-80)],'#b2b8b0',2.6,sp=0);I.shape([(-206,-108),(-194,-108),(-192,-68),(-204,-68)],'#c39238',2.4,sp=0)
    else:guardfull(I)
    return I.out()
def kid():
    # the poster: a shield made from a door
    I=Ink(700,820,1.1,31,-330,-690,1.1);co='#ddd2ba'
    I.shape([(-40,-470),(-120,-452),(-190,-392),(-268,-380),(-236,-330),(-310,-250),(-246,-246),(-250,-160),(-170,-176),(-100,-120),(-30,-240)],'#d8a840',3.6,hatch=(0,1,24,8,.5));I.line([(-70,-446),(-150,-380),(-230,-352)],2);I.line([(-60,-400),(-130,-310),(-230,-250)],2)
    for s,a,b in((1,(26,-250),(64,-60)),(-1,(-26,-250),(-50,-20))):
        m=((a[0]+b[0])/2+s*10,(a[1]+b[1])/2);limb(I,a,m,24,15,'#44505e',(1,0,75,7,.5),3);limb(I,m,b,15,10,'#44505e',(1,0,75,7,.5),3);I.shape([(b[0]-22,b[1]-14),(b[0]-34,b[1]+18),(b[0]+4,b[1]+30),(b[0]+s*62+10,b[1]+24),(b[0]+s*50,b[1]+2),(b[0]+18,b[1]-14)],'#17151a',3.2)
    I.shape([(-52,-470),(-74,-420),(-66,-320),(-58,-226),(0,-214),(58,-226),(66,-320),(74,-420),(52,-470)],co,3.4,hatch=(1,.1,72,7,.45));I.line([(-38,-466),(-46,-380),(-40,-300)],7);I.line([(38,-466),(46,-380),(40,-300)],7)
    limb(I,(-62,-440),(-118,-350),18,13,SK,None,3);limb(I,(-118,-350),(-140,-262),13,10,SK,None,3)
    a=3.5;x,y=-142,-246;R=lambda p:(x+p[0]*math.cos(a)-p[1]*math.sin(a),y+p[0]*math.sin(a)+p[1]*math.cos(a));I.shape([R(p) for p in[(-11,-14),(-12,-240),(0,-280),(12,-240),(11,-14)]],'#c4c9c0',2.8,sp=0,hatch=(1,0,80,5,.5));I.shape([R(p) for p in[(-36,-18),(36,-20),(37,-6),(-35,-4)]],'#c39238',2.6,sp=0);I.fist(-138,-256,.9,.4,'#5a6066')
    I.shape([(14,-456),(184,-432),(172,-140),(22,-160)],'#8a6640',4,sp=0,hatch=(1,0,86,8,.5));I.shape([(38,-432),(150,-416),(146,-326),(42,-334)],'#a37c50',2.6,sp=0);I.shape([(42,-304),(144,-296),(138,-172),(46,-182)],'#a37c50',2.6,sp=0);I.dot(158,-292,8,'#c39238')
    for x,y,q in((62,-400,6),(130,-206,7),(70,-250,5)):I.dot(x,y,q);[I.line([(x,y),(x+q*3*math.cos(t),y+q*3*math.sin(t))],1.6) for t in(.3,2.2,4.4)]
    I.shape([(-26,-500),(-28,-456),(0,-446),(28,-456),(26,-500)],SK2,2.6);I.shape([(-78,-484),(0,-444),(78,-484),(74,-448),(0,-408),(-74,-448)],'#d8a840',3.2,hatch=(.3,1,16,6,.5))
    I.shape([(-54,-590),(-52,-530),(-30,-486),(0,-476),(30,-486),(52,-530),(54,-590)],SK,3,hatch=(1,.1,60,5,.4));I.eye(-22,-556,14,.1,0,sag=0);I.eye(24,-556,14,.1,0,sag=0);I.line([(-44,-576),(-22,-574),(-6,-566)],6);I.line([(8,-566),(24,-574),(46,-576)],6)
    I.shape([(-44,-534),(0,-546),(44,-534),(38,-486),(0,-466),(-38,-486)],'#5a6066',3,hatch=(1,.3,60,5,.5));
    for s in(-1,1):
        I.shape([(s*42+20*math.cos(t),-498+20*math.sin(t)) for t in np.linspace(0,6.283,10)[:-1]],'#c7b48a',2.8)
        for q in range(4):I.line([(s*42-9+q*6,-508),(s*42-9+q*6,-488)],1.6)
    I.shape([(-68,-572),(-74,-624),(-44,-668),(4,-678),(50,-664),(76,-622),(68,-572),(0,-590)],'#cfccbf',3.6,hatch=(1,.2,56,7,.42));I.line([(-26,-668),(-34,-626),(-32,-586)],2.2);I.line([(30,-668),(38,-626),(34,-586)],2.2);I.shape([(-14,-646),(12,-648),(12,-620),(-13,-618)],'#c4301f',2,sp=0)
    return I.out()
def job(j):
    k=j.split(':')
    if k[0]=='f':cv2.imwrite(f'/tmp/pic/f_{k[1]}_{k[2]}_{k[3]}.png',fig(*k[1:]))
    if j=='back0':cv2.imwrite('/tmp/vb/f_me0.png',back())
    if j=='back1':cv2.imwrite('/tmp/vb/f_me1.png',back(1))
    if j=='foe':cv2.imwrite('/tmp/vb/f_foe.png',foe())
    if j=='gs':cv2.imwrite('/tmp/pic/g_stand.png',small(0))
    if j=='gt':cv2.imwrite('/tmp/pic/g_sit.png',small(1))
    if j=='kid':
        import youth;from fight import rast,W;from paint import oil;import build_art as BA
        f=kid();cv2.imwrite('/tmp/vb/kid.png',f)
    if j[:2]=='b_':cv2.imwrite(f'/tmp/pic/{j}.png',BUST[j[2:]]())
J=['back0','back1','foe','gs','gt','kid']+['b_'+k for k in BUST]+[f'f:ario:{d}:{f}' for d in'rdu' for f in['i']+list('01234567')]+[f'f:ario:r:s{i}' for i in range(4)]+[f'f:{n}:{d}:i' for n in('vesna','button','w1') for d in'rdu']+[f'f:{n}:r:i' for n in('w2','w3','w4','w5')]+['f:clerk:d:i','f:singer:d:i','f:singer:d:1']+[f'f:youth:r:{f}' for f in['i']+list('01234567')]
if __name__=='__main__':
    a=sys.argv[1:];j=[q for q in J if not a or any(q.startswith(z) for z in a)]
    with Pool(2) as p:p.map(job,j,chunksize=1)
