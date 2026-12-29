# everybody else: the tunnel, the districts, the ones who come home, and the strangers who pick up the sword
import sys,inspect
from cast import *
import street_ink
from street_ink import *
SKIN=dict(pine=TAN,plaster=BONE,walnut=WOOD,ash='#d8b890',teak='#a06a44')
def H(I,face=TAN,mat='plaster',cheeks=0,iris=(WOOD,WOOD),look=(.1,.1),brow=5,nose=TAN,mouth='flat',tired=1,wide=1.):
    I.push(0,0,1.);I.piece([(-96*wide,-262),(0,-290),(98*wide,-262),(108*wide,-160),(82*wide,-50),(26,-2),(-28,-2),(-84*wide,-52),(-108*wide,-160)],face,mat,ang=89)
    I.dab([(-72,-236),(-64,-150),(-40,-70)],28,[BONE,WHITE,TAN],load=.8,dry=.85);
    if cheeks:[I.dab([(s*84,-116),(s*54,-100)],24,['#b0584a',face],load=.8,dry=.9,op=.75) for s in(-1,1)]
    for s,i in zip((-1,1),iris):
        if i:I.eye2(s*46,-172,25,look,i,tired=tired);b=brow;I.line([(s*84,-214+(b<0)*8),(s*46,-226),(s*14,-206-(b<0)*10)],abs(b))
    I.piece([(-9,-170),(8,-172),(20,-100),(0,-90),(-22,-102)],nose,'plaster',dark=.1)
    if mouth=='flat':I.dab([(-30,-54),(0,-58),(30,-54)],12,['#8a3a30',face],load=.9,dry=.6);I.line([(-36,-56),(0,-60),(38,-53)],4.4)
    if mouth=='smile':I.line([(-38,-66),(0,-48),(40,-68)],4.6);I.dab([(-22,-50),(20,-50)],8,['#8a3a30',face],load=.8,dry=.8)
    if mouth=='open':I.piece([(-30,-70),(32,-72),(24,-40),(-20,-38)],BLACK,'cloth',w=2.6);I.piece([(-20,-70),(22,-72),(18,-60),(-16,-59)],WHITE,'plaster',w=1.4,sh=0)
    if mouth=='sad':I.line([(-34,-48),(0,-60),(36,-46)],4.6)
    I.pop()
ears=lambda I,c:[I.piece([(s*108,-196),(s*132,-204),(s*128,-140),(s*106,-132)],c,'plaster',dark=.1*s) for s in(-1,1)]
def crop(I,c,n=22,l=(20,44),y=-268):[I.line([(-98+i*196/n,y+26-20*math.sin(i/n*3.14)),(-100+i*200/n+I.r.normal(0,8),y-I.r.uniform(*l)-18*math.sin(i/n*3.14))],8,c=c) for i in range(n+1)];I.piece([(-100,-230),(-96,-280),(0,-304),(98,-280),(102,-232),(60,-262),(-58,-262)],c,'cloth',ang=88,w=2.2)
def longhair(I,c,l=-20):I.piece([(-112,-200),(-104,-300),(0,-336),(106,-300),(114,-200),(126,l),(84,l+14),(92,-190),(40,-262),(-40,-262),(-92,-190),(-86,l+14),(-128,l)],c,'cloth',ang=88)
def cap(I,c,band=BLACK,peak=1,h=60):
    I.piece([(-112,-242),(-116,-290),(-60,-300-h),(64,-302-h),(118,-290),(114,-242)],c,'cloth',ang=80);I.piece([(-116,-264),(116,-268),(116,-240),(-116,-236)],band,'cloth',ang=2)
    if peak:I.piece([(-126,-240),(0,-256),(128,-244),(110,-216),(0,-230),(-112,-212)],BLACK,'tin')
def specs(I,c=PALE,r=33):
    for s in(-1,1):
        q=I.circ(s*46,-172,r);I.line(q,8,BLACK,closed=1);I.line(q,3.6,c,closed=1)
    I.line([(-14,-176),(14,-176)],6,c);I.line([(78,-180),(108,-190)],5,c);I.line([(-78,-180),(-108,-190)],5,c)
def beard(I,cs,n=15,l=70,y=-70,w=8):
    for i in range(n):x=-84+i*168/(n-1);k=math.sin(i/(n-1)*math.pi);I.line([(x,y-44+k*44),(x*1.02,y+l*.4*k),(x*.8+I.r.normal(0,4),y+l*(.35+.75*k))],w+3,BLACK);I.line([(x,y-44+k*44),(x*1.02,y+l*.4*k),(x*.8,y+l*(.3+.72*k))],w*.62,cs[i%len(cs)])
def h_corvin(I):
    H(I,BONE,'paper',iris=(SLATE,SLATE),mouth='flat',brow=4,nose=BONE);[I.line([(-80,-134+q*13),(-36+q*3,-136+q*13)],1.8,sp=0) for q in range(6)];[I.line([(40,-128+q*13),(82-q*5,-130+q*13)],1.8,sp=0) for q in range(5)];crop(I,CHAR,16,(8,26));I.line([(-122,-180),(-112,-296),(0,-344),(114,-298),(124,-184)],15,BLACK);I.line([(-122,-180),(-112,-296),(0,-344),(114,-298),(124,-184)],7,PALE)
    for s in(-1,1):I.piece(I.circ(s*120,-170,30,38),BLACK,'cloth');I.piece(I.circ(s*124,-170,18,24),RED if 0 else OCHRE,'tin',w=1.8)
def h_dunya(I):
    H(I,WOOD,'wood',iris=(WOOD,WOOD),mouth='flat',brow=6,nose=WOOD);longhair(I,BLACK,-140);I.piece([(-106,-236),(-96,-320),(0,-350),(100,-320),(108,-236),(0,-268)],WHITE,'cloth',ang=88);I.piece([(-12,-330),(12,-330),(12,-316),(28,-316),(28,-294),(12,-294),(12,-278),(-12,-278),(-12,-294),(-28,-294),(-28,-316),(-12,-316)],OCHRE,'cloth',w=2);I.stitch([(60,-120),(84,-60)],7,14,2)
def h_ottilie(I):
    [I.piece([(math.cos(a)*70,-250+math.sin(a)*60),(math.cos(a-.12)*170,-250+math.sin(a-.12)*150),(math.cos(a+.12)*178,-250+math.sin(a+.12)*150)],[WHITE,BONE][i%2],'paper',w=2) for i,a in enumerate(np.linspace(-3.3,.16,17))];H(I,BONE,'plaster',iris=(OCHRE,OCHRE),mouth='smile',brow=3,nose=BONE);specs(I,OCHRE,34);I.push(108,-280,1,.7);I.piece([(-6,-70),(6,-70),(6,40),(0,58),(-6,40)],OCHRE,'wood',ang=90,w=2);I.pop()
def h_pim(I):
    H(I,TAN,'wood',cheeks=1,iris=(SLATE,SLATE),mouth='flat',brow=8,wide=1.12);ears(I,TAN);crop(I,WOOD,14,(4,16));beard(I,[WOOD,OCHRE,TAN],17,80,-60,9)
def h_lotte(I):
    H(I,'#d8b890','plaster',cheeks=1,iris=(SLATE,SLATE),mouth='smile',brow=4,nose='#d8b890');yarn(I,0,-318,70,OCHRE);yarn(I,-84,-272,34,OCHRE);yarn(I,86,-272,34,OCHRE);[I.line([(a,-360),(b,-440)],7,PALE,sp=0) or I.dot(b,-444,8,RED if 0 else BONE) for a,b in((-20,-62),(26,74))]
def h_ebbe(I):
    H(I,'#a06a44','wood',iris=(PALE,SLATE),mouth='flat',brow=9,nose='#a06a44');beard(I,[PALE,WHITE,SLATE],17,96,-60,8);I.piece([(-108,-240),(-90,-330),(0,-372),(92,-330),(110,-240)],OCHRE,'tin',ang=80);I.piece([(-160,-216),(-110,-250),(110,-254),(162,-220),(120,-226),(0,-240),(-118,-224)],OCHRE,'tin',dark=.15);[I.line([(x,-300),(x+8,-280),(x-4,-272),(x-10,-284)],3) for x in(-50,0,46)]
def h_sabine(I):
    H(I,TAN,'plaster',iris=(CHAR,CHAR),mouth='open',brow=8,look=(-.2,0));longhair(I,CHAR,-150);I.piece([(-110,-236),(-96,-312),(0,-340),(98,-312),(110,-238),(0,-270)],SLATE,'cloth',ang=20);[I.piece([(-84+q*44,-318+abs(q-1.5)*10),(-48+q*44,-322+abs(q-1.5)*10),(-46+q*44,-282+abs(q-1.5)*8),(-82+q*44,-278+abs(q-1.5)*8)],WOOD,'wood',w=2) is None or I.line([(-76+q*44,-290+abs(q-1.5)*8),(-66+q*44,-310+abs(q-1.5)*9),(-56+q*44,-290+abs(q-1.5)*8)],3.4,sp=0) for q in range(4)];I.dab([(40,-130),(80,-100)],16,[BLACK,CHAR],load=.9)
def h_halvard(I):
    H(I,'#d8b890','plaster',cheeks=1,iris=(SLATE,SLATE),mouth='flat',brow=8);[I.piece([(s*8,-92),(s*70,-88),(s*96,-44),(s*50,-62),(s*10,-72)],WHITE,'cloth',w=2.2) is None or [I.piece([(s*(30+q*18),-70),(s*(42+q*18),-68),(s*(38+q*18),-30+q*4)],PALE,'tin',w=1.6) for q in range(3)] for s in(-1,1)];I.piece([(-118,-240),(-112,-330),(0,-356),(114,-332),(120,-240)],WOOD,'cloth',ang=88);[I.piece([(s*92,-260),(s*136,-268),(s*140,-120),(s*100,-104)],WOOD,'cloth',ang=88) for s in(-1,1)];I.piece([(-126,-272),(126,-276),(124,-232),(-124,-228)],BONE,'cloth',ang=88)
def h_maru(I):
    H(I,TAN,'plaster',iris=(SLATE,SLATE),mouth='sad',brow=5,look=(-.1,.3));[I.line([(x,-292),(x*1.12,-230),(x*1.06+I.r.normal(0,6),-120)],9,[CHAR,SLATE][i%2]) for i,x in enumerate((-96,-84,-72,74,86,98))];crop(I,CHAR,18,(2,10));beard(I,[PALE,SLATE],9,24,-80,6)
def h_tomasa(I):
    H(I,'#a06a44','wood',iris=(OCHRE,OCHRE),mouth='flat',brow=7,nose='#a06a44');crop(I,CHAR,22,(16,40));I.piece([(-114,-250),(114,-256),(114,-226),(-114,-220)],BLACK,'cloth');[I.piece(I.circ(s*44,-250,38),PALE,'tin',w=2.6) is None or I.piece(I.circ(s*44,-250,27),CHAR,'tin',w=1.8) is None or I.dab([(s*44-12,-262),(s*44+4,-268)],8,[WHITE,WHITE],load=1) for s in(-1,1)];I.dab([(-90,-110),(-50,-90)],22,[BLACK,CHAR],load=.8,dry=.9)
def h_kettle(I):
    H(I,BONE,'plaster',iris=(SLATE,SLATE),mouth='smile',brow=9,look=(0,.2));beard(I,[WHITE,PALE,WHITE],19,130,-60,9);I.piece([(-106,-236),(-124,-300),(-90,-370),(90,-374),(126,-300),(108,-240)],SLATE,'tin',ang=88);I.piece([(-94,-366),(94,-370),(80,-386),(-80,-384)],PALE,'tin');I.piece(I.circ(0,-396,14),OCHRE,'tin',w=2);I.piece([(114,-300),(172,-352),(190,-346),(176,-320),(122,-262)],SLATE,'tin');I.line([(-90,-376),(-70,-440),(70,-442),(90,-378)],12,BLACK);I.line([(-90,-376),(-70,-440),(70,-442),(90,-378)],5,WOOD)
# ---- the ones who carry the sword
def h_h1(I):
    H(I,'#a06a44','wood',iris=(WOOD,WOOD),mouth='flat',brow=6,nose='#a06a44',tired=0);longhair(I,BLACK,-150);I.line([(96,-210),(140,-120),(116,-40),(146,40)],30,BLACK);[I.line([(104+q*6,-180+q*44),(140,-160+q*44)],3,PALE,sp=0) for q in range(5)];I.piece(I.circ(140,46,13),OCHRE,'tin',w=2);crop(I,BLACK,8,(0,4))
def h_h2(I):
    H(I,'#d8b890','plaster',iris=(SLATE,SLATE),mouth='sad',brow=7,tired=0);ears(I,'#d8b890');cap(I,SLATE,CHAR,1,40);beard(I,[WOOD,CHAR],13,16,-66,6)
def h_h3(I):
    for i in range(40):a=-3.4+i/39*3.7;I.curl(96*math.cos(a),-236+84*math.sin(a),a,46,1 if i%2 else -1,2,[WOOD,OCHRE,'#b0623c'][i%3])
    H(I,BONE,'plaster',cheeks=1,iris=(OCHRE,WOOD),mouth='flat',brow=4,nose=BONE,tired=0);[I.dot(-70+q*12,-124+(q*5%3)*9,2.6,WOOD) for q in range(12)];[I.curl(-96+i*7.2,-262-18*math.sin(i/26*3.14),-1.57+(i/26-.5)*2.2,58,1 if i%2 else -1,3.4,[WOOD,OCHRE,'#b0623c'][i%3]) for i in range(27)]
def h_h4(I):
    H(I,WOOD,'wood',iris=(OCHRE,OCHRE),mouth='flat',brow=9,nose=WOOD,tired=0);ears(I,WOOD);I.piece([(-104,-226),(-96,-286),(0,-314),(98,-288),(106,-228),(0,-256)],WOOD,'wood',ang=0,w=2);I.piece([(-108,-258),(108,-262),(108,-232),(-108,-228)],BONE,'cloth',ang=2);beard(I,[BLACK,CHAR],17,44,-70,8)
import tunnel
from tunnel import h_nadi
def bust(h,c,skin=TAN,smat='plaster',sc=0,prop=None,patch=1,seed=60,hx_=280,lay=0):
    I=B(seed)
    if lay!=2:
        cloth_body(I,hx_,490,400,c,patch=patch)
        if lay==1:return I.out()
    neckp(I,hx_,410,36,96,skin,smat);head(I,h,hx_,440,1.)
    if sc:scarf(I,hx_,436,120,OCHRE)
    if prop:prop(I)
    return I.out()
def p_radio(I):I.piece([(390,560),(560,540),(572,660),(402,680)],WOOD,'wood',ang=-5,w=3);I.piece(I.circ(440,618,36),BLACK,'cloth',w=2.4);[I.line([(410,600+q*12),(470,594+q*12)],1.8,c=OCHRE,sp=0) for q in range(4)];I.piece([(490,570),(550,562),(554,600),(494,608)],OCHRE,'plaster',w=2,dark=-.3);I.line([(550,540),(590,440)],4,PALE);I.fist2(392,650,.62,-.06,BONE,SLATE)
def p_needle(I):I.fist2(400,620,.7,-.3,WOOD,WHITE);I.line([(500,560),(546,480)],7,PALE,sp=0);I.line([(546,480),(500,420),(440,470),(470,540)],3,OCHRE)
def p_book(I):I.piece([(390,520),(470,540),(470,690),(390,664)],BONE,'paper',w=2.8);I.piece([(470,540),(560,514),(560,660),(470,690)],WHITE,'paper',w=2.8);[I.line([(484,566+q*18),(546,548+q*18)],1.8,sp=0) for q in range(6)];I.fist2(400,680,.6,-.1,BONE,OCHRE)
def p_box(I):I.piece([(360,600),(590,590),(594,720),(364,728)],SLATE,'tin',ang=0,w=3);I.line([(400,598),(420,560),(536,556),(556,592)],12,BLACK);I.line([(400,598),(420,560),(536,556),(556,592)],6,PALE);I.fist2(410,560,.66,.05,TAN,OCHRE)
def p_knit(I):I.piece([(380,600),(520,580),(540,720),(390,736)],SLATE,'cloth',ang=88,w=2.6);[I.line([(390+q*18,606-q*2),(400+q*18,724-q*2)],2,sp=0) for q in range(8)];I.line([(370,616),(580,540)],8,PALE,sp=0);I.fist2(400,590,.6,-.2,'#d8b890',BONE)
def p_lamp(I):I.fist2(390,560,.7,-.2,'#a06a44',OCHRE);I.line([(500,540),(500,580)],5);I.piece([(464,590),(536,590),(546,690),(454,690)],OCHRE,'plaster',w=2.6,dark=-.4);I.piece([(456,580),(544,580),(526,560),(474,560)],BLACK,'tin');I.piece([(450,690),(550,690),(544,710),(456,710)],BLACK,'tin');I.piece([(492,676),(486,646),(500,616),(514,648),(508,676)],WHITE,'plaster',w=1.6,sh=0,dark=-.3)
def p_leaf(I):I.push(470,600,1,.12);I.piece([(-70,-100),(80,-100),(80,100),(-70,100)],WHITE,'paper',w=2.8);[I.line([(-50,-60+q*0),(0,-60)],1) for q in(0,)];[I.piece([(-52,-60+q*40),(60,-62+q*40),(60,-36+q*40),(-52,-34+q*40)],BLACK,'cloth',w=0,sh=0) for q in range(3)];I.pop();I.fist2(400,640,.62,-.05,TAN,SLATE)
def p_stick(I):I.piece([(470,300),(490,300),(500,760),(474,760)],WOOD,'wood',ang=90,w=2.8);I.fist2(410,560,.72,0,'#d8b890',SLATE)
def p_medal(I):[I.piece([(180+q*30,580),(200+q*30,580),(198+q*30,604),(182+q*30,604)],BONE,'cloth',w=1.6) is None or I.dot(190+q*30,612,3) for q in range(4)]
def p_watch(I):I.gauge(470,600,46,.5);I.dot(470,600,24,WHITE);I.fist2(392,650,.66,-.1,'#a06a44',CHAR)
def p_spade(I):I.piece([(470,340),(488,340),(494,640),(472,640)],WOOD,'wood',ang=90,w=2.6);I.piece([(444,280),(520,280),(526,330),(500,360),(462,360),(436,330)],SLATE,'tin',w=2.6);I.fist2(410,580,.7,0,BONE,TAN)
def p_sword(sk,c,m='wood'):
    def f(I):I.hissword(500,560,.95,.06,long=3.0);I.fist2(430,604,.74,-.02,sk,c,mat=m)
    return f
W0,D0='wood','plaster'
BU=dict(corvin=(h_corvin,SLATE,BONE,D0,0,p_radio),dunya=(h_dunya,WHITE,WOOD,W0,0,p_needle),ottilie=(h_ottilie,OCHRE,BONE,D0,0,p_book),pim=(h_pim,SLATE,TAN,W0,0,p_box),lotte=(h_lotte,BONE,'#d8b890',D0,0,p_knit),ebbe=(h_ebbe,OCHRE,'#a06a44',W0,0,p_lamp),sabine=(h_sabine,CHAR,TAN,D0,0,p_leaf),halvard=(h_halvard,SLATE,'#d8b890',D0,0,p_stick),maru=(h_maru,SLATE,TAN,D0,0,p_medal),tomasa=(h_tomasa,WOOD,'#a06a44',W0,0,p_watch),kettle=(h_kettle,TAN,BONE,D0,0,p_spade),
 h0=(h_nadi,OCHRE,WOOD,D0,1,p_sword(WOOD,OCHRE)),h1=(h_h1,SLATE,'#a06a44',W0,1,p_sword('#a06a44',SLATE)),h2=(h_h2,WOOD,'#d8b890',D0,1,p_sword('#d8b890',WOOD)),h3=(h_h3,'#8a5f4a',BONE,D0,1,p_sword(BONE,'#8a5f4a')),h4=(h_h4,BONE,WOOD,W0,1,p_sword(WOOD,BONE)))
NEW=dict(corvin=dict(c='#5f7a86',p='#3a4650',s=SK3),dunya=dict(c='#e8e0cc',p=None,s=SK2,long=1),ottilie=dict(c='#c39238',p=None,s=SK3,long=1),pim=dict(c='#5f7a86',p='#4a4238',s=SK),lotte=dict(c='#d9d0b8',p=None,s=SK,long=1),ebbe=dict(c='#c39238',p='#3a4650',s=SK2),sabine=dict(c='#3a3638',p='#4a4238',s=SK),halvard=dict(c='#5f7a86',p='#4a4238',s=SK,long=1),maru=dict(c='#5f7a86',p='#d9d0b8',s=SK),tomasa=dict(c='#6a4a36',p='#3a3638',s=SK2),kettle=dict(c='#b8956a',p='#4a4238',s=SK3),
 h0=dict(c='#c39238',p='#4a4238',s=SK2,sc='#c39238'),h1=dict(c='#5f7a86',p='#3a3638',s=SK2,sc='#c39238'),h2=dict(c='#6a4a36',p='#3a4650',s=SK,sc='#c39238'),h3=dict(c='#8a5f4a',p='#3a4650',s=SK3,sc='#c39238'),h4=dict(c='#d9d0b8',p='#4a4238',s=SK2,sc='#c39238'))
SP.update(NEW);HEADS.update({k:v[0] for k,v in BU.items()});HR=('h0','h1','h2','h3','h4')
NOSW=[0]
def blade(I,x,y,a,z=.235):
    if NOSW[0]:return
    I.hissword(x,y,z*1.15,a,1.8,long=1.7)
def backh(I,n):
    c={'h0':CHAR,'h1':BLACK,'h2':SLATE,'h3':WOOD,'h4':WOOD}[n];I.piece([(-100,-240),(100,-240),(80,-20),(-80,-20)],SP[n]['s'],'plaster')
    if n=='h0':[I.line([(-90+i*9,-290),(-110+i*11+I.r.normal(0,8),-370-I.r.uniform(0,40))],8,c=CHAR) for i in range(21)]
    if n=='h3':[I.curl(90*math.cos(a),-250+80*math.sin(a),a,40,1 if i%2 else -1,2,[WOOD,OCHRE][i%2]) for i,a in enumerate(np.linspace(-3.6,.5,26))]
    I.piece([(-108,-180),(-104,-290),(-50,-336),(50,-338),(106,-290),(110,-180),(70,-110),(-70,-110)],c,'cloth',ang=88)
    if n=='h1':I.line([(0,-300),(8,-160),(-6,-20),(6,70)],34,BLACK);[I.line([(-14,-150+q*44),(20,-140+q*44)],3,PALE,sp=0) for q in range(5)]
    if n=='h4':I.piece([(-108,-258),(108,-262),(108,-232),(-108,-228)],BONE,'cloth',ang=2)
    if n=='h2':I.piece([(-114,-250),(114,-254),(114,-226),(-114,-222)],CHAR,'cloth')
src=inspect.getsource(street_ink.fig).replace("def fig(","def hfig(").replace("n in('ario','youth')","1").replace("n=='ario'","1").replace("wr(I,","blade(I,").replace("wrench(I,w[0]/.25,w[1]/.25,wa,250,.25) if 0 else ","");exec(src)
srcF=inspect.getsource(street_ink.headF).replace("if n=='ario':backhead(I)","if n in HR:backh(I,n)").replace("def headF","def headF");exec(srcF)
LAY=[2]
def hback(n):
    # from behind, in a fight
    f,c,sk,sm=BU[n][:4];n,lay=n,LAY[0];I=Ink(700,700,1.4,21+ord(n[1]),-230,-190,1.15);I.HALO=1.2
    if lay==1:
     I.piece([(-60,100),(-150,130),(-192,214),(-206,360),(-202,570),(6,570),(2,110)],c,'cloth',ang=82,w=3);I.piece([(0,108),(60,100),(150,134),(192,214),(214,360),(212,570),(4,570)],c,'cloth',ang=98,w=3,dark=.16);I.stitch([(3,140),(6,560)],26,10,2,BONE);I.piece([(-140,250),(-60,242),(-54,336),(-134,344)],TAN,'cloth',ang=20);I.stitch([(-140,250),(-60,242),(-54,336),(-134,344),(-140,250)],22,10,1.7);return I.out()
    I.piece([(-40,40),(40,40),(46,130),(-46,130)],sk,sm);I.push(0,92,.8);backh(I,n);I.pop();scarf(I,0,84,136,OCHRE)
    I.hissword(268,236,1.05,.34,2.6,long=3.0);I.piece([(128,160),(196,190),(286,330),(300,380),(236,400),(150,300)],c,'cloth',ang=60,w=3,dark=.1);I.push(262,300,1,-1.2);I.fist2(0,0,.86,0,sk,None,mat=sm);I.pop();return I.out()
def job(j):
    try:
        if j[:2]=='b_':
            n=j[2:];K=dict(sc=BU[n][4],prop=BU[n][5],seed=60+list(BU).index(n))
            if n in HR:cv2.imwrite(f'/tmp/pic/bb_{n}.png',bust(*BU[n][:4],lay=1,**K));cv2.imwrite(f'/tmp/pic/{j}.png',bust(*BU[n][:4],lay=2,**K))
            else:cv2.imwrite(f'/tmp/pic/{j}.png',bust(*BU[n][:4],**K))
        elif j[:3]=='me_':
            for l in(1,2):LAY[0]=l;cv2.imwrite(f"/tmp/pic/{'mb_' if l==1 else 'me_'}{j[3:]}.png",hback(j[3:]))
        else:
            _,n,d,f=j.split('_');NOSW[0]=len(n)==2 and n[0]=='e';n=n.replace('e','h') if NOSW[0] else n;cv2.imwrite(f'/tmp/pic/{j}.png',(hfig if n in HR else fig)(n,d,f))
    except Exception:import traceback;print(j,traceback.format_exc()[-600:])
if __name__=='__main__':
    a=sys.argv[1:];J=['b_'+k for k in BU]+['me_'+k for k in HR]+[f'f_{n}_{d}_i' for n in NEW for d in'rdu']+[f'f_{n}_{d}_{f}' for n in HR for d in'rdu' for f in range(8)]+[f'f_e{n[1]}_{d}_{f}' for n in HR for d in'rdu' for f in (*range(8),'i')]+[f'f_{n}_r_s{f}' for n in HR for f in range(4)]
    if a:J=[j for j in J if any(j.startswith(q) for q in a)]
    with Pool(2) as p:p.map(job,J,1)
