# the pictures on the cards: small plates, same hand
from cast import *
from devils import mask
def base(col,seed,mat='cloth',ang=20):I=Ink(240,170,1.7,seed);I.FIELD=.5;I.HALO=0;I.piece([(-10,-10),(250,-10),(250,180),(-10,180)],col,mat,ang=ang,w=0,sh=0);return I
def rays(I,x,y,n,r0,r1,c=WHITE,w=7):
    for i in range(n):a=i/n*6.283+I.r.normal(0,.05);I.dab([(x+r0*math.cos(a),y+r0*math.sin(a)),(x+(r0+r1)/2*math.cos(a),y+(r0+r1)/2*math.sin(a)),(x+r1*math.cos(a),y+r1*math.sin(a))],w*I.r.uniform(.6,1.3),[c,c,BONE],load=1,dry=.5)
def arc(I,x,y,r,a,b,w,cs):I.dab([(x+r*math.cos(t),y+r*math.sin(t)) for t in np.linspace(a,b,9)],w,cs,load=1.05,dry=.7)
def swing():
    I=base(SLATE,1);arc(I,96,170,150,-2.5,-.75,34,[WHITE,PALE,WHITE,SLATE]);arc(I,96,170,116,-2.3,-1.0,12,[BONE,WHITE]);wrench(I,110,150,.72,170,.62);I.push(100,150,.6,.72);I.fist(0,0,1.5,0,SK);I.pop();return I
def sting():
    I=base(OCHRE,2,ang=70);rays(I,176,74,11,34,96,WHITE,8);I.piece(I.circ(176,74,26,n=9),WHITE,'plaster',w=2.6);I.push(20,132,1,1.27);I.piece([(-13,40),(-11,-104),(0,-160),(12,-104),(14,40)],PALE,'tin',ang=90,w=2.6);I.line([(0,-60),(0,-140)],1.8,sp=0);I.pop();I.fist2(34,130,.6,-.3,SK,SLATE);return I
def stand():
    I=base(CHAR,3,ang=0);rays(I,120,92,18,74,150,PALE,6);I.push(120,150,1.32,math.pi);I.hand(0,22,1.12,0,SK,1,0);I.pop();I.piece([(80,140),(164,138),(170,180),(74,180)],SLATE,'cloth',w=2.6);I.piece([(78,132),(166,130),(166,148),(78,150)],BONE,'cloth',w=2.2);return I
def backhand():
    I=base(WOOD,4,'wood',2);[I.dab([(6,y),(60,y-3),(120,y-1)],w,[WHITE,BONE,PALE],load=1,dry=.8) for y,w in((38,12),(140,16),(96,6))];I.fist2(108,86,.92,0,SK,SLATE);return I
def smash():
    I=base(BLACK,5);rays(I,126,112,17,20,140,WHITE,11);I.piece([(14,132),(100,118),(118,130),(108,150),(20,176)],RED,'tin',w=2.6);I.piece([(136,130),(152,118),(232,136),(226,176),(130,152)],RED,'tin',w=2.6,dark=.2);I.rivets([(28,140),(92,130)],4);I.rivets([(160,132),(218,146)],4);wrench(I,126,16,math.pi+.0,56,.86);return I
def dash():
    I=base(BONE,6,'plaster',0);[I.dab([(4,y),(50,y-2),(96,y)],w,[SLATE,CHAR,PALE],load=1,dry=.8) for y,w in((44,10),(84,14),(120,9),(150,12))];I.push(150,84,1,-.22);I.piece([(-34,-74),(26,-78),(30,6),(74,24),(78,48),(-36,50)],WOOD,'wood',ang=86,w=2.8);I.piece([(-42,46),(84,44),(84,62),(-42,64)],BLACK,'cloth',w=2.4);[I.line([(2,-58+q*16),(28,-61+q*16)],3.6,c=BONE,sp=0) for q in range(5)];I.piece([(-36,-80),(28,-84),(28,-66),(-36,-62)],OCHRE,'cloth',w=2.2);I.rivets([(40,20),(68,32)],3,3);I.pop();return I
def scarec():
    I=base(BLACK,7);rays(I,120,90,16,76,150,OCHRE,8);mask(I,120,88,.72,OCHRE,BONE,3,BLACK);return I
def applaud():
    I=base(RED,8,'tin',56);rays(I,120,80,13,66,140,'#e0705c',7);I.push(88,96,1,.35);I.hand(0,30,1.05,math.pi,'#2b282c',1,0);I.pop();I.push(150,96,1,-.35);I.hand(0,30,1.05,math.pi,'#2b282c',-1,0);I.pop();return I
def obey():
    I=base(RED,9,'tin',56);x,y,q=120,84,48;I.piece([(x-q*2,y),(x-q*.9,y-q*.95),(x+q*.9,y-q*.95),(x+q*2,y),(x+q*.9,y+q*.92),(x-q*.9,y+q*.92)],BLACK,'tin',w=2.8);I.piece([(x-q*1.75,y),(x-q*.8,y-q*.78),(x+q*.8,y-q*.78),(x+q*1.75,y),(x+q*.8,y+q*.75),(x-q*.8,y+q*.75)],WHITE,'plaster',w=2.4,dark=-.2);I.piece(I.circ(x,y,q*.66),BLACK,'tin',w=1.6);[I.line([(x+q*.66*math.cos(a),y+q*.66*math.sin(a)),(x+q*.32*math.cos(a+.9),y+q*.32*math.sin(a+.9))],1.8,c=PALE,sp=0) for a in np.linspace(0,6.283,9)[:-1]];I.piece(I.circ(x,y,q*.33),RED,'tin',w=1.8,sh=0,dark=-.2);I.dot(x-7,y-8,5,WHITE);return I
CARDS=dict(slash=swing,follow=sting,guard=stand,riposte=backhand,smash=smash,brace=dash,scare=scarec,applaud=applaud,obey=obey)
if __name__=='__main__':
    os.makedirs('/tmp/cards',exist_ok=True);r=[]
    for k,f in CARDS.items():i=f().out()[...,:3];cv2.imwrite(f'/tmp/cards/{k}.png',i);r.append(i)
    cv2.imwrite('/tmp/cs.png',np.vstack([np.hstack(r[:5]),np.hstack(r[5:]+[r[0]*0])]))
