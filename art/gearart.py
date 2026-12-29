# what you can wear, drawn once in the place where it is worn, and once on its own for the bag
import sys
from folk import *
import folk
CO,CO2=SLATE,PALE
def heronmask(I,b):
    I.piece([(-104,-250),(-80,-310),(0,-336),(82,-310),(106,-250),(96,-150),(40,-120),(-40,-120),(-96,-150)],PALE,'plaster',ang=88)
    [I.piece([(x,-300),(x-20,-400+abs(x)*.6),(x+16,-306)],WHITE if x%20 else SLATE,'cloth',w=2) for x in(-70,-40,-10,20,50)]
    if not b:
        for s in(-1,1):I.piece(I.circ(s*44,-196,30),OCHRE,'tin',w=2.4);I.piece(I.circ(s*44,-196,20),BLACK,'cloth',w=1.6);I.dot(s*44-5,-202,6,WHITE)
        I.piece([(-22,-180),(24,-180),(12,-60),(0,10),(-10,-60)],OCHRE,'tin',ang=90,w=2.6);I.line([(0,-176),(0,-10)],2.2,sp=0)
def diverhelm(I,b):
    I.piece(I.circ(0,-170,152),OCHRE,'tin',w=3);I.dab([(-90,-240),(-50,-290),(10,-300)],20,[WHITE,WHITE],load=.9);I.piece([(-118,-60),(118,-60),(134,-14),(-134,-14)],PALE,'tin');I.rivets([(-120,-36),(120,-36)],8,6,OCHRE)
    if not b:I.piece(I.circ(0,-170,104),PALE,'tin',w=2.8);I.rivets(I.circ(0,-170,93,n=12),12,5);I.piece(I.circ(0,-170,80),SLATE,'tin',w=2.6,dark=-.2);I.eye2(-30,-170,20,(.1,.1),WOOD,ring=0,tired=0);I.eye2(32,-170,20,(.1,.1),WOOD,ring=0,tired=0);I.dab([(-50,-210),(-20,-226)],10,[WHITE,WHITE],load=1);[I.line([(-78,y),(78,y)],6,PALE,sp=0) for y in(-128,)]
def crown(I,b):
    I.piece([(-108,-240),(0,-262),(110,-242),(106,-284),(0,-304),(-104,-282)],OCHRE,'tin',w=2.6)
    for x,h in((-84,38),(-44,58),(0,74),(44,56),(84,36)):
        y=-290;I.piece([(x-11,y),(x-11,y-h),(x+11,y-h),(x+11,y)],WHITE,'plaster',w=2);I.piece([(x-8,y-h-8),(x-1,y-h-40),(x+8,y-h-10),(x,y-h-2)],OCHRE,'plaster',w=1.6,dark=-.4,sh=0)
def helm(I,b):
    I.piece([(-124,-210),(-118,-300),(-60,-356),(62,-358),(120,-302),(126,-210)],WOOD,'tin',ang=88,w=3);I.piece([(-134,-222),(136,-226),(136,-198),(-134,-194)],SLATE,'tin');I.rivets([(-122,-208),(124,-212)],9,5);I.dab([(-90,-290),(-50,-330)],16,[WHITE,TAN],load=.9)
    if not b:I.line([(-60,-300),(60,-250)],9,WHITE,sp=0);I.line([(60,-300),(-60,-250)],9,WHITE,sp=0)
def houndhood(I,b):
    I.piece([(-130,-130),(-126,-280),(-150,-400),(-84,-350),(0,-366),(86,-352),(152,-402),(128,-280),(132,-130),(104,-60),(92,-220),(0,-256),(-92,-220),(-104,-60)],SLATE,'cloth',ang=88,w=3);[I.piece([(s*-92+s*0,-220),(s*-70,-238),(s*-78,-190)],WHITE,'plaster',w=1.8) for s in(-1,1)];[I.piece([(x,-256+abs(x)*.3),(x+14,-256+abs(x)*.3),(x+6,-226+abs(x)*.3)],WHITE,'plaster',w=1.6) for x in(-50,-26,0,26)]
    if not b:[I.dot(s*44,-306,8,OCHRE) for s in(-1,1)]
    else:I.piece([(-94,-224),(0,-258),(94,-224),(104,-60),(-104,-60)],SLATE,'cloth',ang=80)
def strawhat(I,b):
    I.piece([(-70,-270),(-50,-360),(52,-364),(72,-272)],TAN,'paper',ang=8,w=2.8);I.piece([(-180,-236),(-70,-280),(72,-282),(182,-240),(120,-216),(0,-236),(-120,-212)],TAN,'paper',ang=4,w=3);I.piece([(-72,-290),(74,-292),(74,-272),(-72,-270)],BLACK,'cloth',w=2);[I.line([(-160+q*27,-230-abs(q-6)*-1),(-156+q*27,-214)],2,sp=0) for q in range(13)]
HEAD=dict(heronmask=heronmask,diverhelm=diverhelm,crown=crown,helm=helm,houndhood=houndhood,strawhat=strawhat)
# front, in the coordinates of a bust. back: from behind, in a fight
def panels(I,c,mat,b,ang=88):
    if b:I.piece([(-60,96),(-160,126),(-206,214),(-222,370),(-218,572),(4,572),(0,106)],c,mat,ang=ang-8,w=3);I.piece([(0,104),(60,96),(160,130),(206,214),(228,370),(228,572),(2,572)],c,mat,ang=ang+8,w=3,dark=.16)
    else:I.piece([(196,484),(84,524),(48,760),(252,760),(262,600)],c,mat,ang=ang-8,w=3);I.piece([(364,482),(478,522),(518,760),(308,760),(298,600)],c,mat,ang=ang+8,w=3,dark=.16)
def plague(I,b):panels(I,'#55663a','cloth',b);X=(0,300) if b else (280,640);[I.piece(I.circ(X[0]+dx,X[1]+dy,r,n=9),OCHRE,'plaster',w=2) for dx,dy,r in((-130,-20,12),(-150,60,9),(150,20,12),(120,90,8))];[I.stitch([(X[0]+s*150,X[1]-90),(X[0]+s*80,X[1]-60)],6,14,2.2) for s in(-1,1)]
def shell(I,b):
    if b:I.piece([(-170,120),(170,124),(196,360),(0,440),(-196,360)],OCHRE,'tin',ang=86,w=3);I.rivets([(-156,140),(156,144)],9,6);I.rivets([(-180,350),(0,424),(180,350)],9,6)
    else:I.piece([(120,520),(440,516),(470,700),(280,756),(92,704)],OCHRE,'tin',ang=86,w=3);I.rivets([(134,536),(428,532)],9,6);I.rivets([(108,696),(280,742),(456,692)],9,6);I.dab([(150,570),(180,550),(230,552)],16,[WHITE,WHITE],load=.9)
def ferrycoat(I,b):panels(I,'#3f5a50','cloth',b);X=(0,120) if b else (280,510);[I.piece(I.circ(X[0]+s*(70+q*22),X[1]+30+q*36,12,n=10),OCHRE,'tin',w=1.8) for s in(-1,1) for q in range(3)]
def apron(I,b):
    if b:[I.piece([(s*30,110),(s*60,104),(s*96,420),(s*60,424)],WOOD,'cloth',ang=88) for s in(-1,1)];I.piece([(-206,380),(214,380),(212,420),(-204,420)],WOOD,'cloth',ang=0)
    else:I.piece([(180,540),(380,536),(410,760),(150,760)],WOOD,'cloth',ang=88,w=3);[I.piece([(x,470),(x+26,470),(x2+24,548),(x2,548)],WOOD,'cloth',ang=88) for x,x2 in((160,184),(376,352))];I.piece([(210,640),(350,636),(356,720),(206,724)],TAN,'cloth',ang=0);I.rivets([(192,552),(368,548)],6,5,OCHRE)
def mothc(I,b):
    panels(I,TAN,'cloth',b);P=((-120,300),(120,300)) if b else ((140,650),(430,660))
    for x,y in P:I.piece(I.circ(x,y,46),BLACK,'cloth',w=2);I.piece(I.circ(x,y,33),OCHRE,'plaster',w=1.8);I.piece(I.circ(x,y,18),BLACK,'cloth',w=1.4);I.dot(x-6,y-8,5,WHITE)
def winter(I,b):
    panels(I,SLATE,'cloth',b);y0,cx=(110,0) if b else (490,280)
    for i in range(17):a=math.pi*i/16;x,y=cx-math.cos(a)*170,y0+18-math.sin(a)*(24 if b else -10);I.piece([(x-20,y+18),(x-14,y-22),(x+14,y-24),(x+22,y+16),(x,y+32)],[WHITE,BONE,PALE][i%3],'cloth',w=1.9,sh=.5)
CHEST=dict(plague=plague,shell=shell,ferrycoat=ferrycoat,apron=apron,moth=mothc,winter=winter)
GLOVE=dict(wraps=('#55663a','cloth'),eelgloves=(SLATE,'tin'),waxgloves=(WHITE,'plaster'),gauntlets=(PALE,'tin'))
def gl(I,id,x,y,z,a):
    c,m=GLOVE[id];I.fist2(x,y,z*1.06,a,c,c,mat=m,arm=0)
    if id=='wraps':I.push(x,y,z,a);[I.line([(14+q*22,-56),(22+q*22,52)],4,WHITE,sp=0) for q in range(3)];I.pop()
    if id=='gauntlets':I.push(x,y,z,a);I.rivets([(24,-34),(24,44)],4,5,OCHRE);I.pop()
    if id=='eelgloves':I.push(x,y,z,a);[I.line([(30+q*18,-50),(38+q*18,-6),(30+q*18,40)],2.2,OCHRE) for q in range(3)];I.pop()
def trousers(I,c,m='cloth',ang=88):I.piece([(-90,-130),(0,-134),(4,-60),(-14,130),(-92,130)],c,m,ang=ang,w=3);I.piece([(0,-134),(90,-130),(92,130),(16,130),(-2,-60)],c,m,ang=ang,w=3,dark=.16);I.piece([(-96,-146),(96,-148),(94,-112),(-94,-110)],BLACK,'cloth',ang=0);I.piece([(-18,-150),(18,-150),(18,-108),(-18,-108)],OCHRE,'tin')
def eeltrousers(I):trousers(I,SLATE,'tin',0);[I.line([(s*88,-90+q*36),(s*46,-78+q*36),(s*10,-90+q*36)],2.6) for q in range(6) for s in(-1,1)]
def waders(I):trousers(I,'#4c6a62','tin');[I.piece([(s*52-44,60),(s*52+44,60),(s*52+46,134),(s*52-46,134)],BLACK,'tin') for s in(-1,1)];I.line([(-60,-140),(-40,-170)],7,OCHRE);I.line([(60,-140),(40,-170)],7,OCHRE)
def ashlegs(I):trousers(I,CHAR);[I.piece([(x,y),(x+40,y-4),(x+42,y+44),(x+2,y+46)],WOOD,'cloth',w=2.2) for x,y in((-80,0),(36,30))];[I.dot(x,y,5,OCHRE) for x,y in((-60,80),(-30,-40),(60,-50),(70,100))]
def furlegs(I):
    trousers(I,WOOD)
    for j in range(7):[I.piece([(x-12,-90+j*32),(x+12,-90+j*32),(x+4,-58+j*32)],[TAN,WOOD,BONE][(j+k)%3],'cloth',w=1.6,sh=.4) for k,x in enumerate((-74,-48,-24,26,50,76))]
def greaves(I):
    for s in(-1,1):I.push(s*56,0,1,s*.03);I.piece([(-44,-140),(44,-140),(52,-30),(34,130),(-34,130),(-52,-30)],PALE,'tin',ang=88,w=3);I.piece([(-40,-150),(0,-176),(40,-150),(34,-100),(-34,-100)],PALE,'tin',w=2.6);I.dab([(-20,-80),(-24,60)],12,[WHITE,WHITE],load=1);I.rivets([(-30,110),(30,110)],4,5);[I.piece([(x,120),(x+14,120),(x+6,160)],WHITE,'tin',w=1.6) for x in(-26,0)];I.pop()
def bt(I,c,m,h=-110,f=None):
    for s in(-1,1):
        I.push(s*70,0,1,0,s<0);I.piece([(-36,h),(36,h),(34,30),(92,58),(94,100),(-38,100)],c,m,ang=20,w=3);I.piece([(-42,96),(98,94),(98,116),(-42,118)],BLACK,'cloth',w=2.4)
        if f:f(s)
        I.pop()
def sandals(I):
    for s in(-1,1):I.push(s*74,0,1,s*.12);I.piece([(-46,-130),(0,-150),(46,-130),(40,120),(0,140),(-40,120)],TAN,'paper',ang=0,w=3);I.line([(-44,-40),(0,-90),(44,-40)],14,BLACK);I.line([(-44,-40),(0,-90),(44,-40)],8,'#7d7440');I.line([(0,-90),(0,-116)],8,'#7d7440',sp=0);[I.line([(-38,q*22),(38,q*22-4)],2,sp=0) for q in range(1,6)];I.pop()
def spurs(I):bt(I,BLACK,'cloth',f=lambda s:(I.gear(-58,70,30,8,OCHRE),I.dab([(-10,-80),(-6,0)],12,[SLATE,PALE],load=.8)))
def ironboots(I):bt(I,SLATE,'tin',f=lambda s:(I.rivets([(-26,-90),(26,-90)],4,5),I.rivets([(-20,80),(80,82)],6,5),I.piece([(40,50),(94,62),(96,100),(40,100)],PALE,'tin')))
def snowshoes(I):
    for s in(-1,1):
        I.push(s*76,0,1,s*.08);q=[(0,-160),(52,-110),(58,20),(20,150),(0,176),(-20,150),(-58,20),(-52,-110)];I.line(q,17,BLACK,closed=1);I.line(q,10,WOOD,closed=1);[I.line([(-50+abs(k)*5,k*34-10),(50-abs(k)*5,k*34+14)],3,TAN,sp=0) or I.line([(-50+abs(k)*5,k*34+14),(50-abs(k)*5,k*34-10)],3,TAN,sp=0) for k in range(-3,4)];I.piece([(-34,-30),(34,-34),(34,6),(-34,8)],BLACK,'cloth');I.pop()
LOW=dict(eeltrousers=eeltrousers,waders=waders,ashlegs=ashlegs,furlegs=furlegs,greaves=greaves,sandals=sandals,spurs=spurs,ironboots=ironboots,snowshoes=snowshoes)
def icon(id):
    I=Ink(200,200,1.3,len(id)*7+ord(id[0]));I.HALO=1.2
    if id in HEAD:I.push(100,176,.52 if id in('strawhat','houndhood','crown','heronmask') else .56);I.push(0,40 if id in('strawhat','crown','helm') else -4,1);I.push(0,10,1);HEAD[id](I,0);I.pop();I.pop();I.pop()
    elif id in CHEST:
        I.push(-30,-206,.46)
        if id=='apron':pass
        CHEST[id](I,0);I.pop()
    elif id in GLOVE:gl(I,id,52,104,.86,-.1)
    else:I.push(100,100,.56);LOW[id](I);I.pop()
    return I.out()
def job(j):
    try:
        k,id=j
        if k=='i':o=icon(id)
        elif k=='hb':I=B(5);head(I,lambda I:HEAD[id](I,0),280,440,1.);o=I.out()
        elif k=='hw':I=Ink(110,110,1.7,5,-55,-100,1.);I.FIELD=0;I.HALO=1.2;I.push(0,0,.172);HEAD[id](I,0);I.pop();o=I.out()
        elif k=='hu':I=Ink(110,110,1.7,5,-55,-100,1.);I.FIELD=0;I.HALO=1.2;I.push(0,0,.172);HEAD[id](I,1);I.pop();o=I.out()
        elif k=='hm':I=Ink(700,700,1.4,9,-230,-190,1.15);I.HALO=1.2;I.push(0,92,.8);HEAD[id](I,1);I.pop();o=I.out()
        elif k=='cb':I=B(6);CHEST[id](I,0);o=I.out()
        elif k=='cm':I=Ink(700,700,1.4,9,-230,-190,1.15);I.HALO=1.2;CHEST[id](I,1);o=I.out()
        elif k=='gb':I=B(7);gl(I,id,430,604,.74,-.02);o=I.out()
        elif k=='gm':I=Ink(700,700,1.4,9,-230,-190,1.15);I.HALO=1.2;gl(I,id,262,300,.86,-1.2);o=I.out()
        cv2.imwrite(f'/tmp/gear/{k}_{id}.png',o)
    except Exception:import traceback;print(j,traceback.format_exc()[-400:])
if __name__=='__main__':
    os.makedirs('/tmp/gear',exist_ok=True);J=[(k,i) for k in('i','hb','hw','hu','hm') for i in HEAD]+[(k,i) for k in('i','cb','cm') for i in CHEST]+[(k,i) for k in('i','gb','gm') for i in GLOVE]+[('i',i) for i in LOW]
    with Pool(2) as p:p.map(job,J,1)
