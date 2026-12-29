# the three districts, each drawn as one long picture and then engraved. People have been living here the whole time
import sys
from fight import P,C,L,mixc,RG,BL,R as RN,rast
import build_art as BA,numpy as np,cv2,math
from world import plate,wet
WL=6300
E=lambda x,y,a,b,f,o=1:f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{a}" ry="{b}" fill="{f}" opacity="{o}"/>'
B=lambda x,y,w,h,f,o=1:f'<rect x="{x:.0f}" y="{y:.0f}" width="{w}" height="{h}" fill="{f}" opacity="{o}"/>'
T=lambda s,x,y,z,c,f=None:BA.lett(s,x,y,z,c,f or BA.AN)
def svg(s):return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {WL} 900" width="{WL}" height="900"><defs>{RG("lm","#ffb84a",.7)+RG("gl","#ff7a2a",.9)+BL}</defs>{s}</svg>'
def sky(a,b,n=10,sd=1):
    RN.seed(sd);s=B(0,0,WL,460,a)
    for i in range(n*3):x=RN.uniform(-200,WL);y=RN.uniform(-20,300);w=RN.uniform(300,900);h=RN.uniform(24,90);s+=P([(x,y),(x+w*.4,y-h*.5),(x+w,y-h*.2),(x+w*1.05,y+h*.4),(x+w*.3,y+h*.6)],mixc(a,b,RN.uniform(.15,1)),.8)
    return s
def stones(y0,cols,sd,big=1.):
    RN.seed(sd);s=B(0,446,WL,460,mixc(cols[0],'#000000',.35));y=y0
    while y<905:
        hh=int((13+(y-462)*.085)*big);x=-RN.uniform(0,80)
        while x<WL:w=hh*RN.uniform(2.6,6);j=lambda:RN.uniform(-3,3);s+=P([(x+j(),y+j()),(x+w-4+j(),y+j()),(x+w-4+j(),y+hh-3+j()),(x+j(),y+hh-3+j())],RN.choice(cols));x+=w
        y+=hh
    return s
def drifts(y0,cols,sd,n=420,peb=0):
    RN.seed(sd);s=B(0,446,WL,460,cols[0])
    for i in range(n):
        t=RN.random();y=y0+t*t*(900-y0)+RN.uniform(0,40);w=RN.uniform(120,460)*(.4+(y-446)/380);h=w*RN.uniform(.05,.1);x=RN.uniform(-200,WL);s+=C(f'M{x:.0f} {y:.0f}Q{x+w*.3:.0f} {y-h:.0f} {x+w*.6:.0f} {y-h*.5:.0f}T{x+w:.0f} {y:.0f}Q{x+w*.5:.0f} {y+h*.6:.0f} {x:.0f} {y:.0f}Z',RN.choice(cols))
    for i in range(peb):y=RN.uniform(456,896);z=.4+(y-446)/380;x=RN.uniform(0,WL);a=RN.uniform(8,26)*z;s+=E(x,y,a,a*.6,RN.choice(['#5e5b50','#a9a48e','#6f6b5e','#3f3d38','#c2bca4']))+E(x-a*.2,y-a*.16,a*.5,a*.22,'#d9d3bd',.5)
    return s
def grade(o,k):
    f=o.astype(np.float32);l=(f@np.array([.11,.59,.3],np.float32))[...,None];hsv=cv2.cvtColor(o,cv2.COLOR_BGR2HSV);red=(((hsv[...,0]<7)|(hsv[...,0]>174))&(hsv[...,1]>130)).astype(np.float32);red=cv2.GaussianBlur(red,(0,0),1.5)[...,None];yy=np.arange(o.shape[0],dtype=np.float32)[:,None,None]
    t={'lake':((1.13,1.03,.9),.62),'iron':((.72,.92,1.2),.45),'frost':((1.1,1.04,.97),.72)}[k];g=f*(1-t[1])+l*np.array(t[0],np.float32)*t[1]
    if k=='frost':g=g+(np.array([236,240,238],np.float32)-g)*np.clip((yy-440)/30,0,1)*.42
    if k=='lake':g=g*(1-np.clip((yy-440)/30,0,1)*.08)
    return np.clip(f*red+g*(1-red),0,255).astype(np.uint8)
def lampp(x,c='#2a2620'):return L(f'M{x} 470V190Q{x} 160 {x+34} 160',c,9)+P([(x+16,160),(x+54,160),(x+46,186),(x+24,186)],c)+f'<circle cx="{x+35}" cy="188" r="84" fill="url(#lm)"/>'+E(x+35,188,11,8,'#ffd98a')
def flagp(x,h=250):return L(f'M{x} 456V{456-h}','#1c1a18',8)+P([(x+4,462-h),(x+120,470-h),(x+96,500-h),(x+122,534-h),(x+4,528-h)],'#b3271c')+E(x+54,498-h,22,13,'#ece0c4')+E(x+54,498-h,8,8,'#1a1210')
def poster(x,y,t1,t2):return B(x,y,96,126,'#b3271c')+f'<rect x="{x+5}" y="{y+5}" width="86" height="116" fill="none" stroke="#ece0c4" stroke-width="3"/>'+T(t1,x+48,y+80,25,'#ece0c4')+T(t2,x+48,y+108,25,'#ece0c4')+E(x+48,y+32,26,14,'#ece0c4')+E(x+48,y+32,9,9,'#1a1210')
# ---- the Still Lake. The water does not move, so nobody moves either
def lake():
    s=sky('#2a3a40','#7d959a',10,3);RN.seed(4)
    for i in range(16):x=i*420+RN.uniform(-90,90);h=RN.uniform(40,120);s+=P([(x-240,336),(x-60,336-h),(x+80,336-h*.7),(x+300,336)],'#33454a')
    s+=B(0,326,WL,130,'#4c666c')
    for i in range(240):x=RN.uniform(0,WL);y=RN.uniform(334,440);w=RN.uniform(40,220)*(.4+(y-330)/110);s+=L(f'M{x:.0f} {y:.0f}h{w:.0f}',RN.choice(['#7f9aa0','#33484e','#a7bcc0','#3d555b']),RN.uniform(2,6))
    # the fleet, still standing where it sank
    for x,a,z in((1900,-.14,1),(2320,.1,.8),(2700,-.05,1.2),(3280,.2,.9),(3700,-.1,.7),(4900,.12,.8),(5900,-.16,.7)):
        g=P([(-150,8),(-126,-34),(130,-46),(170,8)],'#2b2521')+P([(-126,-34),(130,-46),(134,-30),(-122,-20)],'#8a8577')+L('M-30 -36V-250M60 -40V-210','#1c1815',9)+L('M-90 -190H40M10 -170H110M-70 -120H20','#1c1815',6)+P([(-86,-186),(30,-186),(10,-128),(-40,-140),(-74,-120)],'#c9bfa4')+P([(14,-166),(106,-166),(94,-110),(40,-122)],'#a49a80')+''.join(E(-80+k*38,-14,7,7,'#0f0d0c') for k in range(6));s+=f'<g transform="translate({x},390) scale({z}) rotate({a*57:.1f})">{g}</g>'
    x=3020;s+=P([(x-60,420),(x-60,190),(x,70),(x+60,190),(x+60,420)],'#6f7a78')+P([(x+10,90),(x+60,190),(x+60,420),(x+24,420)],'#3d4746')+E(x,250,28,28,'#ece0c4')+L(f'M{x} 250V232M{x} 250H{x+12}','#1a1210',5)+B(x-16,310,32,60,'#14110f')
    # the drowned temple, where the Admiral sits
    s+=P([(240,470),(300,418),(1500,418),(1560,470)],'#8f9b95')+P([(200,480),(240,456),(1560,456),(1600,480)],'#a9b3aa')+B(330,150,1140,270,'#1b2526')
    for i in range(9):
        x=330+i*140
        if i in(4,):continue
        h=0 if i not in(2,7) else 90;s+=B(x,150+h,56,270-h,'#b4beb4')+B(x+34,150+h,22,270-h,'#6d7a76')+B(x-10,400,76,20,'#c9d0c4');s+=(B(x-10,140,76,18,'#c9d0c4') if not h else P([(x,150+h),(x+20,130+h),(x+40,152+h),(x+56,140+h),(x+56,170+h),(x,170+h)],'#b4beb4'))
    s+=P([(290,146),(900,20),(1510,146)],'#a0aba4')+P([(900,20),(1510,146),(960,146)],'#5d6a67')+P([(380,136),(900,44),(1420,136)],'#4a5755')+E(900,104,60,28,'#b3271c')+E(900,104,42,18,'#ece0c4')+E(900,104,13,13,'#1a1210')
    for x in(440,720,1080,1300):s+=P([(x,170),(x+70,170),(x+66,330),(x+35,300),(x+4,332)],'#b3271c')+T('ALL IS',x+35,216,22,'#ece0c4')+T('CALM',x+35,242,24,'#ece0c4')
    for i in range(46):x=RN.uniform(300,1500);s+=L(f'M{x:.0f} {RN.uniform(140,300):.0f}q{RN.uniform(-20,20):.0f} 40 {RN.uniform(-14,14):.0f} {RN.uniform(60,140):.0f}','#33503f',RN.uniform(3,7))
    # shore
    s+=drifts(456,['#77735f','#8a8672','#69665a','#9a9580','#5f6660'],5,520,900)
    for k in range(9):x=1650+k*56;s+=P([(x,448),(x+44,446),(x+50,476),(x+6,478)],'#5a4632')
    # Ebbe’s hut, boats, nets, lamps
    x=5000;s+=L(f'M{x+20} 470V380M{x+240} 470V380M{x+130} 470V380','#2b2018',14)+P([(x,390),(x,240),(x+260,236),(x+262,390)],'#7a5a3c')+''.join(L(f'M{x} {258+k*24}H{x+260}','#4a3524',4) for k in range(6))+P([(x-34,250),(x+60,150),(x+220,146),(x+300,246)],'#3f4a4a')+B(x+40,270,66,66,'#1a1512')+B(x+46,276,54,54,'#e0a24a')+B(x+160,272,64,118,'#2b2018')+B(x+90,110,26,60,'#2b2018')+T('FISH: NONE',x+130,232,24,'#ece0c4',BA.PH if hasattr(BA,'PH') else None)
    for x in(4180,4420,5560,2500):s+=C(f'M{x} 470Q{x+20} 404 {x+120} 396Q{x+220} 404 {x+240} 470Z','#6b4c34')+C(f'M{x+120} 396Q{x+220} 404 {x+240} 470H{x+150}Z','#3c2a1d')+L(f'M{x+20} 440Q{x+120} 424 {x+222} 440','#a3835a',5)
    for x in(3420,3520,3620):s+=L(f'M{x} 470V300','#2b2018',9)
    s+=L('M3420 306Q3470 380 3520 306Q3570 384 3620 306','#c9bfa4',5)+''.join(L(f'M{3420+k*14} {312+34*abs(math.sin(k*.45)):.0f}v60','#a49a80',2) for k in range(15))
    for x in(1760,4000,5420):s+=lampp(x)
    s+=poster(2940,330,'NO','WAVES')*0+poster(4700,326,'KEEP','CALM')+poster(2150,330,'STAY','STILL')+flagp(1610)+flagp(200,280)
    s+=P([(6090,470),(6090,250),(6270,250),(6270,470)],'#4a4238')+P([(6076,250),(6180,190),(6290,250)],'#7a3b2c')+B(6110,290,140,64,'#2f5a56')+T('THE CITY',6180,334,32,'#ece0c4')
    return svg(s)
# ---- the Iron District. The quota is always one more
def iron():
    s=sky('#2b2422','#8a6a50',10,7);RN.seed(8)
    for i in range(26):
        x=i*250+RN.uniform(-60,60);h=RN.uniform(120,280);s+=B(x,440-h*.8,RN.uniform(120,220),h,RN.choice(['#3a302c','#332a27','#443833']))
        if i%2:s+=B(x+40,440-h-90,30,h+60,'#4a3a33')+B(x+34,436-h-92,42,14,'#6e5a4c')+''.join(E(x+55+k*30,330-h-k*26,26+k*13,18+k*9,mixc('#57483f','#b8a084',k/5),.85) for k in range(5))
    s+=B(0,250,WL,200,'#54443c')
    for j in range(8):
        for i in range(int(WL//52)+1):
            if RN.random()<.88:s+=B(i*52+(j%2)*26-20,252+j*25,49,22,RN.choice(['#6d5548','#5f4a3f','#7a6050','#4f3f37']))
    # windows with people behind them, all doing the same thing
    for i in range(19):
        x=640+i*240+(i%3)*14
        if 1180<x<1560 or 3000<x<3640 or x>4760:continue
        s+=B(x,286,120,86,'#1a1512')+B(x+6,292,108,74,'#d08a3a' if i%3 else '#2a2320')+''.join(L(f'M{x+6+k*27} 292v74','#1a1512',5) for k in range(1,4))+(E(x+40,344,13,16,'#1a1512')+B(x+24,352,32,14,'#1a1512') if i%3 else '')
    for k in range(3):s+=L(f'M0 {214+k*16}H{WL}',['#6e695a','#3a342e','#8f5a3c'][k],[11,8,7][k])
    for i in range(24):x=i*265;s+=B(x,206,14,52,'#2a2522')
    # the checkpoint
    s+=B(560,210,26,260,'#3a342e')+B(420,226,110,244,'#5a5f60')+B(436,252,78,60,'#161412')+B(440,256,70,52,'#d9a045')+P([(400,230),(476,190),(550,230)],'#b3271c')+T('PAPERS',475,350,28,'#ece0c4')+P([(586,326),(1010,250),(1014,276),(588,354)],'#ece0c4')+''.join(P([(620+k*84,320-k*15),(660+k*84,313-k*15),(662+k*84,339-k*15),(622+k*84,346-k*15)],'#b3271c') for k in range(5))
    # the wall of clocks
    s+=B(3010,196,620,254,'#2a2522')
    for i in range(14):x=3056+(i%7)*88;y=250+(i//7)*92;s+=E(x,y,36,36,'#8a8577')+E(x,y,29,29,'#ece0c4')+L(f'M{x} {y}L{x+20*math.sin(i*1.1):.0f} {y-20*math.cos(i*1.1):.0f}M{x} {y}L{x+13*math.sin(i*2.3):.0f} {y-13*math.cos(i*2.3):.0f}','#1a1210',5)
    s+=B(3150,390,340,52,'#0f0f10')+T('QUOTA: ONE MORE',3320,428,32,'#d9a045')
    # belts, crates, gears
    s+=B(1660,414,1240,18,'#1f1b19')+B(1660,404,1240,8,'#8a8577')+''.join(E(1690+k*62,434,13,13,'#6e695a') for k in range(20))+''.join(B(1700+k*170,360,64,46,RN.choice(['#7a5a3c','#8f6d48','#5a5f60'])) for k in range(7))
    for x,r in((2700,90),(2820,56),(4360,110),(4500,66)):s+=''.join(P([(x+math.cos(a-.12)*r,330+math.sin(a-.12)*r),(x+math.cos(a-.08)*r*1.2,330+math.sin(a-.08)*r*1.2),(x+math.cos(a+.08)*r*1.2,330+math.sin(a+.08)*r*1.2),(x+math.cos(a+.12)*r,330+math.sin(a+.12)*r)],'#7d7a70') for a in np.linspace(0,6.283,13)[:-1])+E(x,330,r,r,'#7d7a70')+E(x,330,r*.62,r*.62,'#4a463e')+E(x,330,r*.2,r*.2,'#161412')
    # the foundry
    s+=B(4900,60,1260,390,'#3d302b')+''.join(B(4920+k*300,8,70,120,'#5a4238')+B(4912+k*300,0,86,18,'#8a8577') for k in range(4))+P([(5230,450),(5230,230),(5300,150),(5700,150),(5770,230),(5770,450)],'#8a8577')+P([(5262,450),(5262,244),(5318,180),(5682,180),(5738,244),(5738,450)],'#1a0f0a')+P([(5290,450),(5290,300),(5350,240),(5650,240),(5710,300),(5710,450)],'#c8501e')+P([(5340,450),(5360,330),(5420,380),(5470,270),(5520,370),(5580,290),(5640,390),(5660,450)],'#f0b04a')+P([(5420,450),(5450,380),(5500,410),(5530,350),(5580,450)],'#ffeab0')+f'<circle cx="5500" cy="360" r="330" fill="url(#gl)" opacity=".7"/>'
    s+=B(5180,76,640,66,'#b3271c')+T('WORK IS WARM',5500,126,46,'#ece0c4')
    for x in(4960,5060,5860,5980):s+=B(x,250,64,120,'#120d0b')+B(x+6,256,52,108,'#e08a34')+L(f'M{x+32} 256v108M{x+6} 300h52','#120d0b',6)
    s+=stones(456,['#5d5550','#6b625b','#4f4844','#77695e','#575250'],9,1.25)
    for x in(300,1120,2960,3700,4760):s+=lampp(x)
    s+=poster(1330,290,'WORK','IS WARM')*0+poster(1330,286,'ONE','MORE')+poster(4080,290,'NO','HANDS')*0+poster(4100,286,'SMILE','FASTER')+flagp(4840,300)+flagp(6200,280)
    for i in range(30):x=RN.uniform(1100,4800);y=RN.uniform(446,464);s+=RN.choice([B(x,y-22,40,30,'#7a5a3c'),E(x,y,16,16,'#6e695a'),P([(x,y),(x+30,y-26),(x+44,y+4)],'#8f5a3c')])
    s+=P([(40,470),(40,250),(220,250),(220,470)],'#4a4238')+P([(26,250),(130,190),(236,250)],'#7a3b2c')+B(60,290,140,64,'#2f5a56')+T('THE CITY',130,334,32,'#ece0c4')
    return svg(s)
# ---- Frostwood. Spring was announced
def frost():
    s=sky('#8fa2b0','#e4e8e6',10,11);RN.seed(12)
    for i in range(20):x=i*340+RN.uniform(-80,80);h=RN.uniform(80,190);s+=P([(x-260,360),(x-40,360-h),(x+40,360-h*.8),(x+290,360)],'#a9b8c2')+P([(x-90,360-h*.7),(x-40,360-h),(x+40,360-h*.8),(x+20,360-h*.6)],'#f3f3ec')
    s+=B(0,340,WL,120,'#dfe6e8')
    def pine(x,y,z,c='#33474a'):
        g=B(x-8*z,y-40*z,16*z,44*z,'#3a2c22')
        for t in range(5):w=(120-t*21)*z;q=y-30*z-t*52*z;g+=P([(x-w,q),(x-w*.4,q-40*z),(x,q-84*z),(x+w*.4,q-40*z),(x+w,q),(x+w*.3,q-10*z),(x-w*.3,q-10*z)],c)+P([(x-w*.9,q-6*z),(x-w*.36,q-42*z),(x,q-84*z),(x-w*.1,q-40*z)],'#f0f1ea')
        return g
    for i in range(46):x=RN.uniform(0,WL);s+=pine(x,RN.uniform(366,396),RN.uniform(.45,.7),'#5a7076')
    for i in range(34):
        x=60+i*190+RN.uniform(-50,50)
        if 2560<x<3760 or 1180<x<1640 or 4560<x<5080 or 380<x<640 and 0:continue
        s+=pine(x,RN.uniform(436,456),RN.uniform(.85,1.3))
    # coats, still waiting for the people
    for x in(700,860,2240,2380,4240,5300,5460):s+=L(f'M{x} 460V260M{x-44} 280H{x+44}','#3a2c22',9)+P([(x-46,276),(x+46,276),(x+58,400),(x-58,402)],RN.choice(['#6b4a3a','#4d5f6b','#7a6a4c','#5a4a55']))+L(f'M{x} 280V400','#1a1512',3)+C(f'M{x-50} 278q50 -22 100 0l-4 10h-92Z','#f3f3ec')
    # the pond, with skates nobody came back for
    s+=E(1400,430,250,26,'#7fa0b0')+E(1400,428,230,20,'#a9c4cf')+L('M1240 432l90 -12l60 14l120 -16M1330 420l-30 -8','#f3f8f8',4)+P([(1330,410),(1364,410),(1366,424),(1322,424)],'#6b4a3a')+L('M1318 428H1370','#8a8577',5)
    # Halvard’s cabin
    x=4640;s+=P([(x,450),(x,270),(x+340,266),(x+342,450)],'#7a5638')+''.join(L(f'M{x} {290+k*26}H{x+340}','#4a3220',6) for k in range(6))+P([(x-50,280),(x+80,150),(x+260,148),(x+396,276)],'#f0f1ea')+P([(x+200,149),(x+260,148),(x+396,276),(x+340,268)],'#b7c4cc')+B(x+50,310,80,74,'#1a1512')+B(x+57,317,66,60,'#e8ab50')+L(f'M{x+90} 317v60M{x+57} 346h66','#1a1512',5)+B(x+210,304,76,146,'#2b1d14')+B(x+70,96,40,90,'#6d6a66')+''.join(E(x+90+k*14,84-k*24,18+k*8,13+k*5,'#d5dadb',.8) for k in range(3))
    # the great tree, and what hangs on it
    x=3150;s+=C(f'M{x-90} 470Q{x-50} 340 {x-60} 200L{x+50} 200Q{x+46} 340 {x+100} 470Z','#4a3a30')+C(f'M{x+10} 200L{x+50} 200Q{x+46} 340 {x+100} 470H{x+40}Q{x+4} 340 {x+10} 200Z','#2a201a')
    for a,l,w in((-2.9,520,44),(-2.6,430,36),(-2.25,360,34),(-1.9,300,30),(-1.35,300,30),(-1.0,360,34),(-.6,440,36),(-.25,520,44)):
        x1,y1=x+math.cos(a)*l*.5,220+math.sin(a)*l*.42;x2,y2=x+math.cos(a+.12)*l,220+math.sin(a+.1)*l*.55;s+=L(f'M{x} 230Q{x1:.0f} {y1:.0f} {x2:.0f} {y2:.0f}','#4a3a30',w)+L(f'M{x} 222Q{x1:.0f} {y1-w*.4:.0f} {x2:.0f} {y2-8:.0f}','#f0f1ea',w*.34)
        for k in(.45,.7,.95):xx,yy=x+math.cos(a+.05)*l*k,232+math.sin(a+.05)*l*k*.52;s+=L(f'M{xx:.0f} {yy:.0f}v{40+k*40:.0f}','#1a1512',3)+E(xx,yy+52+k*40,13,13,'#d9a045')+P([(xx-9,yy+28+k*40),(xx+9,yy+28+k*40),(xx+7,yy+44+k*40),(xx-7,yy+44+k*40)],'#b3271c')
    s+=P([(x-120,470),(x-104,330),(x-60,300),(x+60,300),(x+106,330),(x+124,470)],'#6d7f8a')+P([(x-70,470),(x-64,350),(x+66,350),(x+72,470)],'#33424a')
    s+=drifts(456,['#e9ebe6','#d9dfe0','#f6f5ee','#c9d3d8','#f0f0e8'],13,420)
    for x in(520,1900,4120,5700):s+=lampp(x)
    s+=B(2000,300,200,120,'#4a3a2c')*0+poster(2060,300,'SPRING','SOON')+poster(4440,300,'SPRING','SOON')+poster(1060,306,'SPRING','SOON')+flagp(2700,300)+flagp(3560,300)
    for x,t in((130,'THE LAKE'),(6170,'IRON')):s+=L(f'M{x} 470V280','#3a2c22',12)+P([(x-90,276),(x+80,270),(x+110,304),(x+82,338),(x-88,340)] if x>3000 else [(x+90,276),(x-80,270),(x-110,304),(x-82,338),(x+88,340)],'#7a5638')+T(t,x,320,32,'#f3f0e4')
    x=2480;s+=L(f'M{x} 470V270','#3a2c22',12)+P([(x-80,262),(x+80,258),(x+82,322),(x-80,326)],'#7a5638')+T('THE CITY',x,304,30,'#f3f0e4')
    return svg(s)
# the room where the Voice sits: wires, reels, and one chair nobody uses
def palace():
    RN.seed(21);s=B(0,0,1600,900,'#2a1512')+''.join(B(i*100,0,96,560,RN.choice(['#5a1c16','#6b231b','#4a1712'])) for i in range(16))+B(0,520,1600,30,'#d9a045')
    for i in range(7):x=60+i*230;s+=B(x,60,150,400,'#17120f')+''.join(B(x+12,76+k*62,126,50,'#3a342e')+E(x+44,101+k*62,19,19,'#8a8577')+E(x+106,101+k*62,19,19,'#8a8577')+E(x+44,101+k*62,6,6,'#17120f')+E(x+106,101+k*62,6,6,'#17120f') for k in range(6))
    s+=E(800,240,330,150,'#b3271c')+E(800,240,290,118,'#ece0c4')+E(800,240,96,96,'#1a1210')+E(800,240,40,40,'#b3271c')
    s+=P([(0,550),(1600,550),(1600,900),(0,900)],'#4a4038')+''.join(P([(800+(k-8)*60,550),(800+(k-7)*60,550),(800+(k-7)*230,900),(800+(k-8)*230,900)],['#6d6254','#3a322c'][k%2]) for k in range(16))+P([(690,550),(910,550),(1240,900),(360,900)],'#b3271c')
    for i in range(22):x=RN.uniform(0,1600);s+=L(f'M{x:.0f} 0Q{x+RN.uniform(-90,90):.0f} {RN.uniform(120,320):.0f} {RN.uniform(0,1600):.0f} {RN.uniform(20,90):.0f}','#0f0c0b',RN.uniform(4,10))
    return s
def props():
    RN.seed(41);W1=lambda g,w,h:f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}">{g}</svg>'
    def reed(n):
        g=''
        for i in range(26):x=20+i*7+RN.uniform(-6,6);h=RN.uniform(90,170);b=RN.uniform(-26,26);g+=L(f'M{x:.0f} 186Q{x:.0f} {186-h*.6:.0f} {x+b:.0f} {186-h:.0f}',RN.choice(['#5d6b3c','#7d8a4c','#46542f','#8f8a55']),RN.uniform(4,7))+(P([(x+b-6,186-h-26),(x+b+5,186-h-28),(x+b+6,186-h+6),(x+b-5,186-h+8)],'#7a4f2c') if i%4==0 else '')
        return g
    def ash(n):
        g=C('M6 188Q20 110 70 96Q110 60 150 104Q206 116 214 188Z','#4a4240')+C('M30 188Q50 130 90 122Q140 100 160 140Q190 150 196 188Z','#665a54')
        for i in range(16):x,y=RN.uniform(30,190),RN.uniform(110,180);g+=RN.choice([E(x,y,13,13,'#8a8577')+E(x,y,6,6,'#1a1615'),P([(x,y),(x+34,y-24),(x+38,y-14),(x+4,y+8)],'#8f5a3c'),B(x,y,20,14,'#2c2725'),E(x,y,5,5,'#e08a34')])
        return g+L(f'M{70+n*30} 110L{90+n*20} 40',"#6e695a",9)
    def snow(n):
        g=''.join(L(f'M{x} 180L{x+RN.uniform(-30,30):.0f} {RN.uniform(30,90):.0f}','#4a3a2c',5) for x in(40,70,120,160))+''.join(E(RN.uniform(30,190),RN.uniform(40,110),7,7,'#c39238') for _ in range(7));return g+C('M2 190Q16 118 66 112Q104 76 146 116Q210 118 218 190Z','#cfdade')+C('M14 190Q34 132 74 128Q110 100 140 134Q180 134 194 190Z','#f6f6f0')
    out={}
    for k,f in(('reed',reed),('ash',ash),('snow',snow)):
        for n in(0,1):out[f'cv_{k}{n}']=W1(f(n),220,192)
    out['chest']=W1(P([(8,60),(20,26),(112,24),(126,58),(126,112),(8,114)],'#7a5a3c')+P([(8,60),(126,58),(126,72),(8,74)],'#3a2a1e')+B(56,54,22,30,'#d9a045')+B(18,28,10,84,'#8a8577')+B(104,28,10,84,'#8a8577'),134,120);out['chesto']=W1(P([(8,30),(26,4),(110,2),(126,28)],'#5a4230')+P([(8,60),(126,58),(126,112),(8,114)],'#7a5a3c')+P([(12,34),(122,32),(126,60),(8,62)],'#120f0d')+B(18,60,10,52,'#8a8577')+B(104,60,10,52,'#8a8577'),134,120)
    out['vig']=W1(E(80,108,76,14,'#2a2522')+''.join(B(x,104-h,18,h,'#ece0c4')+P([(x+3,100-h),(x+9,72-h),(x+15,100-h)],'#f0b04a') for x,h in((14,26),(40,44),(66,60),(94,38),(120,24))),160,124)
    out['swst']=W1(P([(20,150),(180,150),(190,186),(10,186)],'#5a4632')+''.join(B(x,150-h,14,h,'#ece0c4')+P([(x+2,146-h),(x+7,124-h),(x+12,146-h)],'#f0b04a') for x,h in((22,30),(44,18),(144,20),(164,34))),200,190)
    for k,v in out.items():im=rast(v,1.7,'pr');cv2.imwrite(f'/tmp/pic/{k}.png',plate(im,31,size=160,n=0,gap=4.2,gam=.8,gain=1.15,lift=.05,dabs=0,wob=.8,field=0,edge=0))
def go(k):
    if k=='props':return props()
    if k=='palace':
        t=rast(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 900" width="1600" height="900">{palace()}</svg>',1,'pa')[...,:3];cv2.imwrite('/tmp/vb/p_bg.png',plate(t,41,size=430,n=15,gap=6.,gam=.85,gain=1.0,lift=.02,dabs=5,wob=1.6,calm=560,back=.3,field=.6));return
    f,sd,g,a=dict(lake=(lake,31,.74,{}),iron=(iron,32,.7,{}),frost=(frost,33,1.05,{}))[k];t=rast(f(),1,'l'+k)[...,:3]
    o=plate(t,sd,size=340,n=62,gap=5.,gam=g,gain=1.1,lift=.04 if k!='frost' else 0,dabs=26,box=(0,30,WL,440),calm=446,back=.12,field=dict(lake=.6,iron=.75,frost=.45)[k])
    if k=='lake':o=wet(o,4,540,.5)
    o=grade(o,k)
    for i in range(3):cv2.imwrite(f'/tmp/pic/{k}{i}.png',o[:,i*2100:(i+1)*2100])
    cv2.imwrite(f'/tmp/{k}.jpg',cv2.resize(o,None,fx=.4,fy=.4,interpolation=3))
if __name__=='__main__':
    for k in(sys.argv[1:] or('lake','iron','frost','palace','props')):go(k)
