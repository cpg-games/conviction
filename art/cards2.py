# the rest of the deck
from cards import *
import cards,gearart
from fine import *
import sys
def blade_(I,x,y,a,z=1.):I.hissword(x,y,z,a,2.6,long=1.5)
def burst(I,c1,c2,n=13,x=120,y=88,s=1):rays(I,x,y,n,60,150,c1,9);return I
def drop(I,x,y,r,c='#55803a'):I.piece([(x,y-r*1.7),(x+r*.8,y-r*.2),(x+r*.7,y+r*.6),(x,y+r),(x-r*.7,y+r*.6),(x-r*.8,y-r*.2)],c,'plaster',w=2.2);I.dab([(x-r*.36,y-r*.2),(x-r*.3,y+r*.3)],r*.28,[WHITE,WHITE],load=1)
G,GD,PU='#5d7a34','#2f4020','#6b35a0'
def m_slash():I=base(SLATE,1);arc(I,96,170,150,-2.5,-.75,34,[WHITE,PALE,WHITE,SLATE]);arc(I,96,170,116,-2.3,-1.0,12,[BONE,WHITE]);blade_(I,112,146,.72,.62);I.fist2(96,160,.44,.4,TAN,None);return I
def m_follow():I=base(OCHRE,2,ang=70);rays(I,186,70,11,30,96,WHITE,8);blade_(I,96,112,1.05,.62);I.fist2(74,132,.46,.4,TAN,SLATE);return I
def m_smash():I=base(BLACK,5);rays(I,126,112,17,20,140,WHITE,11);I.piece([(14,132),(100,118),(118,130),(108,150),(20,176)],SLATE,'tin',w=2.6);I.piece([(136,130),(152,118),(232,136),(226,176),(130,152)],SLATE,'tin',w=2.6,dark=.2);blade_(I,126,-6,math.pi,.62);return I
def knife(I,x,y,a,z=1):I.push(x,y,z,a);I.piece([(-12,10),(-14,-92),(-2,-126),(12,-86),(12,10)],PALE,'tin',ang=90,w=2.6);I.dab([(-6,-90),(-6,0)],6,[WHITE,WHITE],load=1);I.piece([(-24,8),(24,8),(24,20),(-24,20)],OCHRE,'tin',w=2);I.piece([(-10,20),(10,20),(10,72),(-10,72)],BLACK,'cloth',w=2);I.pop()
def stab():I=base(SLATE,11,ang=10);[I.dab([(4,y),(70,y-4),(120,y)],w,[WHITE,PALE],load=1,dry=.8) for y,w in((60,10),(110,14))];knife(I,120,92,1.45,1.);I.fist2(62,96,.5,0,TAN,BLACK);return I
def cloak():I=base(BLACK,12);I.piece([(120,14),(70,40),(50,100),(30,180),(210,180),(190,100),(170,40)],CHAR,'cloth',ang=88,w=2.8);I.piece([(120,40),(88,64),(86,104),(120,128),(154,104),(152,64)],BLACK,'cloth',w=2.4);[I.eye2(x,84,10,(0,0),OCHRE,ring=0,tired=0) for x in(104,136)];return I
def venom():I=base(GD,13);[drop(I,x,y,r,G) for x,y,r in((120,104,46),(52,80,20),(188,70,24),(196,140,14))];return I
def backstab():I=base(BLACK,14);I.piece([(60,180),(70,70),(110,40),(160,44),(190,80),(196,180)],SLATE,'cloth',ang=88,w=2.8);knife(I,128,86,2.6,.9);I.fist2(172,34,.44,2.5,TAN,None);return I
def twist():I=base(OCHRE,15,ang=40);[I.curl(120,88,a,150,1,4,WHITE) for a in np.linspace(0,6.28,8)[:-1]];knife(I,120,100,.4,.9);return I
def finish():I=base('#6e1a14' if 0 else BLACK,16);rays(I,120,94,21,16,150,WHITE,12);knife(I,86,120,.7,1.05);knife(I,156,120,-.7,1.05);return I
def fester():I=base(GD,17);[(I.piece(I.circ(x,y,r),G,'plaster',w=2.4),I.piece(I.circ(x,y,r*.56),OCHRE,'plaster',w=1.8),I.dot(x-r*.2,y-r*.2,r*.16,WHITE)) for x,y,r in((90,100,44),(158,70,34),(170,136,24),(40,50,20),(214,110,18),(110,36,16))];return I
def rupture():
    I=base(BLACK,18);rays(I,120,86,23,24,150,G,14);rays(I,120,86,13,30,110,'#c8d89a',6);n=14;I.piece([(120+(58 if i%2 else 30)*math.cos(i*math.pi/n),86+(58 if i%2 else 30)*math.sin(i*math.pi/n)) for i in range(2*n)],PU,'plaster',w=2.8);I.piece(I.circ(120,86,18),WHITE,'plaster',w=2);return I
def flamep(I,x,y,z=1):
    I.push(x,y,z);I.piece([(-50,60),(-60,10),(-34,-30),(-30,10),(-10,-70),(14,-20),(26,-44),(56,14),(46,60),(0,80)],RED,'plaster',w=2.8,dark=-.2);I.piece([(-30,60),(-34,24),(-14,-6),(-4,20),(8,-24),(30,24),(26,60),(0,72)],OCHRE,'plaster',w=2.2,dark=-.4,sh=0);I.piece([(-12,60),(-12,36),(0,14),(14,38),(10,62)],WHITE,'plaster',w=1.4,dark=-.3,sh=0);I.pop()
def fire():I=base(BLACK,19);flamep(I,120,88,1.02);return I
def blaze():I=base(OCHRE,20,ang=88);flamep(I,60,110,.7);flamep(I,184,112,.66);flamep(I,122,84,1.);return I
def ice(I,x,y,r):
    for i in range(6):a=i/6*6.283;I.push(x,y,1,a);I.piece([(-8,0),(-10,-r*.7),(0,-r),(10,-r*.7),(8,0)],PALE,'tin',w=2.4,dark=-.3);I.piece([(-26,-r*.62),(0,-r*.42),(26,-r*.62),(20,-r*.72),(0,-r*.54),(-20,-r*.72)],WHITE,'tin',w=1.8);I.pop()
    I.piece(I.circ(x,y,14,n=6),WHITE,'tin',w=2)
def frost():I=base(SLATE,21);ice(I,120,86,74);return I
def rime():I=base(CHAR,22);[I.piece([(x-18,180),(x-14,180-h*.8),(x,180-h),(x+16,180-h*.7),(x+20,180)],PALE,'tin',w=2.6,dark=-.3) or I.dab([(x-6,176),(x-4,184-h*.8)],6,[WHITE,WHITE],load=1) if 0 else (I.piece([(x-18,180),(x-14,180-h*.8),(x,180-h),(x+16,180-h*.7),(x+20,180)],PALE,'tin',w=2.6,dark=-.3),I.dab([(x-6,176),(x-4,184-h*.8)],6,[WHITE,WHITE],load=1)) for x,h in((30,80),(70,120),(116,150),(160,110),(206,130))];return I
def bolt(I,x,y,z=1,c=OCHRE):I.push(x,y,z);I.piece([(14,-84),(-34,8),(-4,4),(-22,84),(40,-18),(8,-12),(34,-84)],c,'tin',w=2.8,dark=-.2);I.pop()
def storm():I=base(CHAR,23,ang=8);bolt(I,120,88,1.);bolt(I,46,70,.5,WHITE);bolt(I,196,76,.54,WHITE);return I
def eye():I=base(PU,24,'plaster');rays(I,120,88,17,60,140,WHITE,6);I.eye2(120,88,46,(0,0),OCHRE,ring=0,tired=0);return I
def roll():I=base(BONE,25,'plaster',0);[arc(I,120,96,r,-2.8,2.2,w,[SLATE,CHAR,PALE]) for r,w in((68,16),(46,9))];I.piece([(176,150),(206,112),(214,162)],SLATE,'cloth',w=2.4);I.piece([(86,96),(104,70),(140,72),(156,98),(138,122),(100,122)],OCHRE,'cloth',ang=30,w=2.6);I.piece(I.circ(148,84,18),TAN,'plaster',w=2.2);return I
def parry():I=base(CHAR,26);rays(I,124,84,15,14,110,OCHRE,8);blade_(I,60,170,.62,.66);blade_(I,186,170,-.62,.66);return I
def jump():I=base(SLATE,27,ang=88);[I.dab([(x,176),(x+4,110),(x,60)],w,[WHITE,PALE],load=1,dry=.8) for x,w in((60,12),(120,18),(182,10))];blade_(I,122,30,math.pi+.1,.6);I.piece([(20,176),(100,150),(140,152),(224,178)],WOOD,'tin',w=2.4);return I
def charge():I=base(OCHRE,28,ang=0);rays(I,60,100,19,50,220,WHITE,10);blade_(I,100,96,1.571,.78);I.fist2(66,96,.6,0,TAN,SLATE);return I
def bottle(I,x,y,c,z=1,cork=1):
    I.push(x,y,z);I.piece([(-16,-70),(16,-70),(16,-34),(42,-4),(42,58),(-42,58),(-42,-4),(-16,-34)],PALE,'tin',ang=90,w=2.8,dark=-.3);I.piece([(-34,4),(34,0),(36,52),(-36,52)],c,'plaster',w=2,sh=0);I.dab([(-26,-2),(-26,40)],8,[WHITE,WHITE],load=1);I.piece([(-14,-84),(14,-84),(14,-66),(-14,-66)],WOOD,'wood',w=2);I.pop()
def flask():I=base(CHAR,29);rays(I,120,90,13,60,130,BONE,6);bottle(I,120,96,'#b0584a',1.1);return I
def tonic():I=base(BONE,30,'plaster');bottle(I,120,98,'#b0584a',1.15);I.piece([(92,104),(148,102),(148,134),(92,136)],WHITE,'paper',w=2);I.line([(120,108),(120,130)],5,'#b0584a',sp=0);I.line([(108,119),(132,119)],5,'#b0584a',sp=0);return I
def vial():I=base(GD,31);bottle(I,86,100,G,.9);bottle(I,164,104,G,.76);return I
def oil(c,seed,b):
    def f():
        I=base(b,seed,ang=30);blade_(I,60,166,.95,.78);[I.dab([(90+q*36,140-q*26),(98+q*36,150-q*26),(98+q*36,172-q*20)],12,[c,c],load=1.2) for q in range(4)];I.dab([(76,146),(140,102),(200,60)],16,[c,WHITE,c],load=1.1);return I
    return f
def anchor():I=base(SLATE,35);I.push(120,92,.62);I.piece([(-10,96),(-10,-100),(10,-100),(10,96)],PALE,'tin',ang=90,w=2.6);I.piece(I.circ(0,-112,22),PALE,'tin',w=2.8);I.dot(0,-112,10);I.piece([(-54,-70),(54,-70),(54,-50),(-54,-50)],PALE,'tin',w=2.4);I.piece([(-100,20),(-90,74),(-46,112),(0,128),(46,112),(90,74),(100,20),(64,48),(36,82),(0,92),(-36,82),(-64,48)],PALE,'tin',w=2.8);I.pop();return I
def furnace():I=base(WOOD,36,'tin');I.piece([(40,24),(200,24),(204,160),(36,160)],BLACK,'tin',w=3);I.piece([(54,38),(186,38),(190,148),(50,148)],OCHRE,'plaster',dark=-.3,w=2);flamep(I,120,96,.72);[I.line([(66+q*27,38),(64+q*28,148)],6,sp=0) for q in range(5)];return I
C2=dict(m_slash=m_slash,m_follow=m_follow,m_smash=m_smash,stab=stab,cloak=cloak,venom=venom,backstab=backstab,twist=twist,finish=finish,fester=fester,rupture=rupture,fire=fire,blaze=blaze,frost=frost,rime=rime,storm=storm,eye=eye,roll=roll,parry=parry,jump=jump,charge=charge,flask=flask,tonic=tonic,vial=vial,poil=oil(G,32,CHAR),hoil=oil(OCHRE,33,CHAR),soil=oil('#5a68cf',34,CHAR),anchor=anchor,furnace=furnace)
def job(k):
    try:cv2.imwrite(f'/tmp/cards/{k}.png',C2[k]().out()[...,:3])
    except Exception:import traceback;print(k,traceback.format_exc()[-400:])
if __name__=='__main__':
    for k in(sys.argv[1:] or C2):job(k)
