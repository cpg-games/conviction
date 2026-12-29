# the first place you walk: LINE 4. Two platforms, carriages people live in, and a heater that isn't on
import sys
from fight import P,C,L,mixc,RG,BL,R as RN,rast
import build_art as BA, numpy as np, cv2
from world import plate,wet
from street_ink import *
W_=2100
def carriage(x,w,c,door=1):
    s=C(f'M{x} 446V178Q{x+6} 146 {x+44} 142H{x+w-44}Q{x+w-6} 146 {x+w} 178V446Z',c)+C(f'M{x} 178Q{x+6} 146 {x+44} 142H{x+w-44}Q{x+w-6} 146 {x+w} 178V192H{x}Z','#8a8577')+f'<rect x="{x}" y="352" width="{w}" height="22" fill="#b3271c"/><rect x="{x}" y="430" width="{w}" height="18" fill="#1a1816"/>'
    n=int((w-60)//150)
    for i in range(n):
        a=x+44+i*150
        if i%3==1 and door:
            s+=f'<rect x="{a}" y="198" width="106" height="238" fill="#2c2722"/><rect x="{a+6}" y="204" width="94" height="226" fill="#100e0d"/>'
            s+=C(f'M{a+6} 204h94v14q-20 18 -26 90q-4 60 -30 118q8 -90 -4 -130q-14 -50 -34 -76Z',RN.choice(['#7c3a30','#8a6a3a','#5b6c5f']))+f'<rect x="{a+62}" y="230" width="38" height="200" fill="#c98f48" opacity=".75"/>'
        else:
            lit=RN.random()<.6;s+=f'<rect x="{a}" y="206" width="110" height="112" rx="10" fill="#241f1b"/><rect x="{a+8}" y="214" width="94" height="96" rx="6" fill="{"#d99a4c" if lit else "#14181b"}"/>'
            if lit:s+=C(f'M{a+8} 214h40q-6 40 -20 60q-10 14 -20 16Z','#8a4638')+C(f'M{a+102} 214h-34q6 44 16 58q8 14 18 14Z','#7c3a30')
            s+=L(f'M{a+55} 214V310','#241f1b',6)
            for k in range(3):s+=P([(a+20+k*28,318),(a+28+k*28,318),(a+24+k*28,318+RN.uniform(12,30))],'#221d18',.6)
    return s
def tunnel():
    RN.seed(33);s=f'<rect width="{W_}" height="900" fill="#141618"/>'
    # the far wall: tiles, some of them missing
    s+=f'<rect y="60" width="{W_}" height="390" fill="#6a6a60"/>'
    for j in range(13):
        for i in range(int(W_//46)+1):
            if RN.random()<.9:s+=f'<rect x="{i*46+(j%2)*23-20}" y="{64+j*30}" width="43" height="27" fill="{RN.choice(["#8a8a7c","#7d7e72","#97968a","#8f8c7a"])}"/>'
    s+=f'<rect y="196" width="{W_}" height="16" fill="#2f5a56"/>'
    # roots and damp
    for i in range(34):a=RN.uniform(0,W_);s+=L(f'M{a:.0f} 60q{RN.uniform(-30,30):.0f} 60 {RN.uniform(-20,20):.0f} {RN.uniform(60,190):.0f}','#2a2620',RN.uniform(3,8))
    # home: shelf, bed, washing
    s+=P([(150,250),(420,246),(420,262),(150,266)],'#5d4630')
    for k,(w,h,c) in enumerate(((26,40,'#8a4638'),(34,30,'#c39238'),(22,52,'#5f7a86'),(40,26,'#d9d0b8'),(24,44,'#4c6a5c'),(30,34,'#8a8577'))):s+=f'<rect x="{166+k*41}" y="{250-h}" width="{w}" height="{h}" rx="4" fill="{c}"/>'
    s+=P([(80,398),(330,398),(336,446),(76,446)],'#4a3826')+C('M84 398Q90 356 150 352Q260 350 326 372L332 400Z','#8a5646')+C('M84 398Q92 350 150 350L156 398Z','#d9d0b8')
    for k in range(5):s+=f'<rect x="{170+k*32}" y="{360+(k%2)*8}" width="28" height="28" fill="{["#c39238","#5f7a86","#d9d0b8","#4c6a5c","#c39238"][k]}"/>'
    s+=L('M40 120Q300 176 560 112','#0e0d0b',4)
    for k,(c,h) in enumerate((('#d9d0b8',88),('#8a4638',70),('#5f7a86',96),('#c39238',60))):a=150+k*96;s+=P([(a,140),(a+60,142),(a+56,142+h),(a+6,140+h)],c)
    # carriages: nobody has gone anywhere in them for six years
    s+=carriage(620,520,'#5f6a66')+carriage(1420,390,'#6b5a4c')
    # rails between them, and what has grown there
    s+='<rect x="1140" y="330" width="280" height="120" fill="#161412"/>'+P([(1140,404),(1420,404),(1420,414),(1140,414)],'#8a8577')+P([(1140,434),(1420,434),(1420,446),(1140,446)],'#a39c8c')
    for k in range(7):s+=P([(1150+k*40,410),(1172+k*40,410),(1168+k*40,440),(1146+k*40,440)],'#4a3826')
    for k in range(16):a=RN.uniform(1150,1410);h=RN.uniform(12,36);s+=L(f'M{a:.0f} 446V{446-h:.0f}','#d9d0b8',4)+C(f'M{a-10:.0f} {448-h:.0f}q10 -20 20 0Z',RN.choice(['#c39238','#b0623c','#d9d0b8']))
    s+='<rect x="1218" y="226" width="168" height="62" fill="#1c1a18"/><rect x="1224" y="232" width="156" height="50" fill="#0f0f10"/>'+BA.lett('18:40  DELAYED',1302,267,25,'#d9a045',BA.AN)
    s+=L('M1244 226V64M1360 226V64','#1c1a18',6)
    # the stairs up, and real daylight nearly
    s+=P([(1820,96),(2090,96),(2090,450),(1820,450)],'#23211e')
    for i in range(13):s+=f'<rect x="{1846+i*4}" y="{428-i*25}" width="{218-i*8}" height="15" fill="{mixc("#5e5a50","#e6dcc2",i*.07)}"/>'
    s+=P([(1806,86),(1834,86),(1834,450),(1806,450)],'#8a8577')+P([(2076,86),(2100,86),(2100,450),(2076,450)],'#8a8577')+P([(1800,62),(2100,62),(2100,100),(1800,100)],'#b3271c')+BA.lett('WAY OUT',1950,94,32,'#ece0c4',BA.AN)
    # columns, sign
    for a in(560,1170,1390):s+=P([(a,60),(a+44,60),(a+44,470),(a,470)],'#75705f')+P([(a+28,60),(a+44,60),(a+44,470),(a+28,470)],'#3a362e')+P([(a-12,60),(a+56,60),(a+50,84),(a-6,84)],'#8f8976')+P([(a-10,446),(a+54,446),(a+58,474),(a-14,474)],'#5a5549')
    s+='<rect x="446" y="292" width="104" height="70" fill="#2f5a56"/>'+BA.lett('LINE 4',498,340,34,'#ece0c4',BA.AN)
    # the heater with a spoon on a string
    x=960;s+=f'<rect x="{x-8}" y="456" width="150" height="16" fill="#1a1816"/>'
    for k in range(6):s+=f'<rect x="{x+k*23}" y="336" width="19" height="124" rx="9" fill="{["#a39c8c","#8f8976"][k%2]}"/>'
    s+=f'<rect x="{x-6}" y="352" width="146" height="9" fill="#5a5549"/><rect x="{x-6}" y="436" width="146" height="9" fill="#5a5549"/>'+L(f'M{x+140} 440h30V60','#6e695a',10)+f'<circle cx="{x-14}" cy="356" r="14" fill="#b3271c"/><circle cx="{x-14}" cy="356" r="5" fill="#1a1816"/>'
    s+=L(f'M{x+30} 336q-4 34 2 62','#d9d0b8',3)+f'<ellipse cx="{x+32}" cy="432" rx="8" ry="11" fill="#e6dcc2"/>'+L(f'M{x+32} 398V424','#e6dcc2',5)
    # roof: beams, pipes, lamps
    s+=f'<rect width="{W_}" height="64" fill="#1c1a18"/>'+L(f'M0 34H{W_}','#4a463c',14)+L(f'M0 54H{W_}','#6e695a',7)
    for a in(300,840,1280,1620):s+=L(f'M{a} 40V110','#0e0d0b',4)+P([(a-30,122),(a+30,122),(a+14,104),(a-14,104)],'#3a362e')+f'<circle cx="{a}" cy="126" r="70" fill="url(#lm)"/><circle cx="{a}" cy="127" r="9" fill="#ffd98a"/>'
    # platform: stone, and a line nobody has to stand behind
    s+=f'<rect y="446" width="{W_}" height="460" fill="#5c574b"/>'
    y=462
    while y<900:
        hh=int(16+(y-462)*.1);a=-RN.uniform(0,80)
        while a<W_:q=hh*RN.uniform(3.2,5);s+=f'<rect x="{a:.0f}" y="{y}" width="{q-3:.0f}" height="{hh-3}" fill="{RN.choice(["#767061","#6a6455","#807a69","#625d50"])}"/>';a+=q
        y+=hh
    s+=P([(0,446),(W_,446),(W_,462),(0,462)],'#a39c8c')
    s+=P([(0,472),(W_,472),(W_,482),(0,482)],'#c99a30')
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W_} 900" width="{W_}" height="900"><defs>{RG("lm","#ffb84a",.6)+BL}</defs>{s}</svg>'
# ---- three more people
def h_cond(I):
    # his face stopped when the clock did
    I.piece([(-96,-250),(96,-254),(110,-150),(84,-44),(36,0),(-40,2),(-88,-46),(-112,-150)],BONE,'plaster');I.piece([(-134,-190),(-110,-200),(-106,-136),(-126,-128)],BONE,'plaster');I.piece([(134,-190),(110,-200),(106,-136),(126,-128)],TAN,'plaster',dark=.2)
    I.dab([(-80,-120),(-60,-60),(-20,-20)],30,[TAN,BONE,WHITE],load=.8,dry=.8)
    I.piece(I.circ(48,-170,50),OCHRE,'tin',w=2.8);I.piece(I.circ(48,-170,40),WHITE,'plaster',w=2,dark=-.1);[I.line([(48+30*math.cos(q*math.pi/6),-170+30*math.sin(q*math.pi/6)),(48+37*math.cos(q*math.pi/6),-170+37*math.sin(q*math.pi/6))],2.4,sp=0) for q in range(12)];I.line([(48,-170),(38,-151)],5,sp=0);I.line([(48,-170),(20,-154)],3.4,sp=0);I.dot(48,-170,5,RED)
    I.eye2(-46,-168,24,(.2,.1),SLATE);I.line([(-84,-206),(-48,-216),(-16,-202)],5)
    I.piece([(-10,-170),(6,-172),(16,-98),(-6,-90),(-26,-100)],BONE,'plaster',dark=.05)
    for s in(-1,1):I.dab([(s*4,-78),(s*34,-86),(s*70,-66)],20,[WHITE,PALE,WHITE],load=1,dry=.5)
    I.line([(-24,-48),(4,-42),(28,-48)],4);I.line([(-16,-28),(8,-26)],1.8)
    I.piece([(-116,-244),(-128,-320),(-60,-372),(62,-374),(130,-322),(116,-246)],SLATE,'cloth',ang=88);I.piece([(-120,-268),(120,-272),(122,-240),(-122,-236)],RED,'cloth',ang=2);I.piece([(-128,-240),(0,-256),(128,-244),(112,-218),(0,-232),(-114,-214)],BLACK,'tin');I.piece([(-34,-338),(34,-340),(30,-290),(-30,-288)],OCHRE,'tin')
    I.line([(-16,-300),(-16,-326),(-2,-308),(-20,-308)],3,sp=0);I.line([(8,-326),(18,-326)],3,sp=0)
def h_nadi(I):
    # wire, matches, and somebody else's goggles
    for i in range(26):
        t=i/25;x=-104+t*208;a=-1.57+(t-.5)*2.3+I.r.normal(0,.16);l=I.r.uniform(60,120);y=-300-26*math.sin(t*3.14);c=[CHAR,BLACK,CHAR][i%3];I.line([(x*.9,y+50),(x,y),(x+math.cos(a)*l,y+math.sin(a)*l)],7,c=c);i%4==0 and I.dot(x+math.cos(a)*l,y+math.sin(a)*l,8,RED)
    I.piece([(-94,-292),(0,-318),(96,-292),(104,-170),(74,-52),(18,-4),(-20,-4),(-76,-54),(-104,-170)],WOOD,'plaster');I.dab([(-70,-230),(-60,-140),(-34,-60)],30,[TAN,BONE,TAN],load=.8,dry=.8);I.piece([(28,-110),(92,-126),(80,-64),(44,-40)],TAN,'plaster',dark=.25)
    I.piece([(-108,-276),(108,-282),(110,-250),(-110,-244)],BLACK,'cloth',ang=2)
    for x in(-44,46):I.piece(I.circ(x,-272,36),OCHRE,'tin',w=2.6);I.piece(I.circ(x,-272,27),SLATE,'tin',w=1.8,dark=-.1);I.dab([(x-14,-282),(x-2,-292)],9,[WHITE,WHITE],load=1,op=.9)
    I.eye2(-46,-178,24,(.3,-.05),OCHRE,tired=0);I.eye2(46,-178,24,(.3,-.05),OCHRE,tired=0);I.line([(-84,-212),(-48,-218),(-18,-200)],7);I.line([(16,-200),(46,-220),(84,-214)],7)
    I.piece([(-10,-172),(8,-174),(16,-102),(-4,-94),(-22,-104)],TAN,'plaster');I.piece([(-30,-138),(22,-146),(26,-126),(-26,-118)],WHITE,'cloth',w=1.8);I.line([(-14,-136),(-12,-122)],1.4);I.line([(10,-140),(12,-126)],1.4)
    I.dab([(-28,-56),(0,-60),(28,-58)],13,['#8a3a30',WOOD],load=.9,dry=.6);I.line([(-32,-58),(0,-62),(34,-52)],4.6)
def h_ilse(I):
    # always half out of the kitchen
    I.piece([(-138,-190),(-126,-300),(-62,-362),(64,-364),(130,-300),(140,-190),(104,-90),(70,-250),(-70,-250),(-104,-90)],RED,'cloth',ang=80);I.piece([(-40,-352),(-84,-410),(-20,-396),(6,-420),(20,-392),(78,-404),(38,-350)],RED,'cloth',ang=20)
    for x,y in((-96,-250),(-70,-310),(-10,-334),(56,-318),(100,-256),(118,-200),(-118,-196)):I.dot(x,y,8,BONE)
    I.piece([(-90,-258),(0,-272),(92,-258),(104,-160),(80,-50),(24,-2),(-26,-2),(-82,-52),(-104,-160)],TAN,'plaster');I.dab([(-60,-230),(0,-240),(50,-226)],26,[BONE,WHITE,BONE],load=.8,dry=.8);I.dab([(-84,-120),(-52,-100)],26,['#b0584a',TAN],load=.8,dry=.9,op=.8);I.dab([(56,-104),(84,-120)],26,['#b0584a',TAN],load=.8,dry=.9,op=.8)
    [I.curl(x,-252,.9+x*.004,34,1 if x<0 else -1,1.6,CHAR) for x in(-64,-44,40,62)]
    I.eye2(-44,-172,27,(.0,.1),WOOD);I.eye2(48,-172,25,(.0,.1),WOOD);I.line([(-82,-222),(-46,-236),(-12,-214)],5);I.line([(16,-214),(50,-236),(86,-222)],5)
    I.piece([(-8,-170),(8,-172),(20,-104),(0,-94),(-22,-106)],TAN,'plaster',dark=.1);I.piece([(-36,-70),(0,-78),(42,-72),(28,-36),(-22,-34)],BLACK,'cloth',w=2.8);I.piece([(-24,-70),(28,-72),(24,-60),(-20,-58)],WHITE,'plaster',w=1.4,sh=0);I.dab([(-10,-42),(18,-42)],9,['#8a3a30','#b0584a'],load=.9)
    [I.dot(-34+q*11,-112+(q%2)*8,2.2,WOOD) for q in range(7)]
def cond():
    I=B(51);neckp(I,276,410,36,96,BONE,'plaster');cloth_body(I,276,490,400,SLATE,patch=0);buttons(I,276,(560,610,660,710),OCHRE,11);head(I,h_cond,276,440,1.);I.piece([(180,540),(232,536),(236,560),(184,564)],OCHRE,'tin')
    I.piece([(400,600),(520,566),(536,616),(416,652)],BONE,'paper');[I.dot(424+q*20,628-q*6,4) for q in range(5)];I.piece([(498,560),(566,520),(582,540),(530,596)],PALE,'tin');I.piece([(498,600),(574,612),(570,636),(510,626)],PALE,'tin');I.fist2(420,650,.72,-.06,BONE,SLATE);return I.out()
def nadi():
    I=B(52);neckp(I,280,420,32,90,WOOD,'plaster');cloth_body(I,280,500,340,OCHRE,patch=1);I.piece([(200,500),(280,540),(362,498),(376,540),(280,592),(186,544)],SLATE,'cloth',ang=10);head(I,h_nadi,280,446,.98,-.05)
    I.piece([(420,360),(620,340),(640,760),(440,760)],WOOD,'wood',ang=90,w=3);I.piece([(446,396),(596,380),(602,520),(456,532)],TAN,'wood',ang=90);I.piece([(458,560),(606,548),(612,700),(466,708)],TAN,'wood',ang=90,dark=.1);[I.screw(432,y,8) for y in(384,560,720)];I.piece(I.circ(612,560,12),OCHRE,'tin',w=2)
    I.piece([(300,560),(316,556),(372,700),(356,706)],PALE,'tin') if 0 else None;I.push(404,560,1,.5);I.piece([(-9,-120),(9,-124),(10,20),(-9,20)],PALE,'tin');I.dab([(0,-110),(0,-40)],8,[WHITE,WHITE],load=.9);I.pop();I.fist2(388,616,.7,.4,WOOD,OCHRE);return I.out()
def ilse():
    I=B(53);neckp(I,286,414,36,96,TAN,'plaster');cloth_body(I,286,494,410,BONE,patch=0);I.piece([(190,560),(388,556),(420,760),(160,760)],WOOD,'cloth',ang=88);I.line([(190,560),(236,486)],3.6,sp=0);I.line([(388,556),(338,484)],3.6,sp=0);head(I,h_ilse,286,442,.98)
    for dx,a in((0,-.1),(46,.12)):I.push(452+dx,560,1,a);I.piece([(-26,-104),(26,-106),(28,24),(74,50),(70,82),(6,76),(-28,44)],SLATE,'cloth',ang=88);I.piece([(-26,-104),(26,-106),(27,-76),(-27,-74)],RED,'cloth',w=2);[I.line([(-25,-60+q*18),(27,-62+q*18)],1.6) for q in range(5)];I.pop()
    I.fist2(446,506,.74,-.05,TAN,BONE);return I.out()
SP.update(cond=dict(c='#5f7a86',p='#3a4650',s=SK3),nadi=dict(c='#c39238',p='#4a4238',s=SK2),ilse=dict(c='#d9d0b8',p=None,s=SK,long=1))
HEADS.update(cond=h_cond,nadi=h_nadi,ilse=h_ilse);import street_ink;street_ink.SP.update(SP);street_ink.HEADS.update(HEADS)
def job(j):
    if j=='bg':
        t=rast(tunnel(),1,'tn');o=plate(t[...,:3],17,size=340,n=26,gap=5.,gam=.76,gain=1.12,lift=.04,dabs=4,box=(560,480,W_,880),calm=446,back=.1,field=.8);cv2.imwrite('/tmp/pic/tunnel.png',o)
    elif j[:2]=='b_':cv2.imwrite(f'/tmp/pic/{j}.png',dict(b_cond=cond,b_nadi=nadi,b_ilse=ilse)[j]())
    elif j=='coast':cv2.imwrite('/tmp/pic/coast.png',lie())
    else:_,n,d,f=j.split('_');cv2.imwrite(f'/tmp/pic/{j}.png',fig(n,d,f))
def lie():
    # what goes up on every wall afterwards: a beach, printed by people who have never seen one
    g='<rect width="120" height="164" fill="#b3271c"/><rect x="6" y="6" width="108" height="152" fill="none" stroke="#ece0c4" stroke-width="3"/><circle cx="60" cy="56" r="20" fill="#ece0c4"/>'+''.join(f'<path d="M12 {58+k*10}q12 -8 24 0t24 0t24 0t24 0" fill="none" stroke="{"#b3271c" if k<2 else "#ece0c4"}" stroke-width="4"/>' if 0 else f'<path d="M14 {74+k*9}q11.5 -7 23 0t23 0t23 0t23 0" fill="none" stroke="#ece0c4" stroke-width="3.6"/>' for k in range(3))+BA.lett('THE COAST',60,126,25,'#ece0c4',BA.AN)+BA.lett('IS LOVELY',60,151,25,'#ece0c4',BA.AN)
    return rast(BA.W(g,120,164),2,'pt')
if __name__=='__main__':
    J=['bg','coast','b_cond','b_nadi','b_ilse']+[f'f_{n}_{d}_i' for n in('cond','nadi','ilse') for d in'rdu']
    a=sys.argv[1:]
    with Pool(4) as p:p.map(job,[j for j in J if not a or j in a],1)
