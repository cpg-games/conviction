from fine import *
SK,SK2,SK3='#c99a70','#b5825a','#dcb78e';INKP='#6b35a0'
def limb2(I,*a):pass
def neckp(I,x,y,w,h,c=WOOD,mat='wood'):I.piece([(x-w,y),(x+w,y),(x+w+4,y+h),(x-w-4,y+h)],c,mat,dark=.12);[I.line([(x-w-1,y+q),(x+w,y+q-3)],1.8,sp=0) for q in(18,h-22)]
def h_ario(I):
    # a man who fixed himself: planks, tin, a strap, and a pressure gauge for a bad eye
    for i in range(30):
        t=i/29;x=-112+t*214;y=-334-10*math.sin(t*3.1);I.curl(x,y+8,-1.57+(t-.5)*1.9+I.r.normal(0,.3),I.r.uniform(46,104),1 if I.r.random()>.45 else -1,1.7,OCHRE if i%3 else PALE,end=5.5 if i%9==4 else None)
    I.piece([(-160,-222),(-122,-232),(-120,-150),(-150,-146),(-168,-176)],PALE,'tin');I.piece(I.circ(-146,-186,13,n=16),CHAR,'tin',w=2);I.gear(134,-186,30,9)
    I.piece([(-122,-318),(-60,-340),(-40,-336),(-44,-100),(-116,-104)],TAN,'wood',ang=89);I.piece([(-52,-344),(48,-352),(56,-104),(-46,-98)],BONE,'wood',ang=91);I.piece([(44,-346),(106,-332),(130,-246),(124,-106),(52,-100)],WOOD,'wood',ang=88,dark=.1)
    I.piece([(-108,-122),(-20,-116),(-14,2),(-56,8),(-98,-34)],WOOD,'wood',ang=90,dark=-.1);I.piece([(-26,-118),(70,-122),(66,-4),(-18,6)],TAN,'wood',ang=88);I.piece([(62,-124),(122,-128),(104,-24),(60,2)],WOOD,'wood',ang=92,dark=.18)
    I.dab([(-84,-318),(-30,-330),(30,-326)],30,[WHITE,BONE,WHITE],load=.8,dry=.8);I.dab([(-30,-300),(-24,-250)],22,[WHITE,PALE],load=.8,dry=.8)
    I.piece([(-132,-180),(-26,-166),(-34,-84),(-98,-70),(-128,-108)],SLATE,'tin');I.rivets([(-124,-170),(-36,-156)],5);I.rivets([(-42,-92),(-96,-80),(-120,-112)],5);I.dab([(-112,-150),(-70,-142)],16,[PALE,WHITE],load=.8,dry=.8)
    I.piece([(-130,-276),(134,-302),(136,-268),(-128,-240)],BLACK,'cloth');[(I.dot(-112+q*22,-256-q*2.35,4.4,OCHRE)) for q in range(11)];I.stitch([(-126,-268),(132,-294)],26,5,1.1,BONE);I.stitch([(-126,-247),(132,-274)],26,5,1.1,BONE)
    I.eye2(-62,-206,27,(.12,.05),WOOD);I.gauge(70,-208,33,.66)
    I.piece([(8,-262),(34,-250),(48,-124),(34,-108),(14,-112)],WOOD,'wood',ang=86,dark=.4);I.piece([(-18,-256),(10,-266),(18,-112),(-12,-102),(-32,-118)],BONE,'wood',ang=90,dark=-.1);I.dot(-10,-112,5,ry=3.6);I.dot(24,-116,5,ry=3.6);I.screw(-4,-238,6)
    I.dab([(-52,-96),(-8,-92),(34,-98)],18,['#8a2a1e',TAN,RED],load=.7,dry=.9,op=.7);I.piece([(-62,-74),(-20,-82),(40,-86),(74,-78),(68,-62),(-56,-56)],BLACK,'cloth',w=2.6);[I.piece([(-44+q*22,-79-q*.9),(-27+q*22,-80-q*.9),(-28+q*22,-68-q*.6),(-43+q*22,-67-q*.6)],BONE,'plaster',w=1.4,sh=0,dark=-.1) for q in range(5)]
    I.piece([(-54,-58),(66,-66),(56,-44),(-44,-38)],TAN,'wood',ang=-3);I.screw(-88,-52,6);I.screw(92,-62,6);I.dab([(-60,-14),(-10,-18),(40,-20)],20,[OCHRE,WOOD,OCHRE],load=.8,dry=.9,op=.8);I.stitch([(-20,-32),(-18,2)],4,14)
def yarn(I,x,y,r,c=PALE):
    I.piece(I.circ(x,y,r),c,'cloth',dark=-.05,gap=40)
    for k in range(5):
        a=I.r.uniform(0,3.1);b=I.r.uniform(-.5,.5)*r
        for j in range(5):
            o=b+(j-2)*r*.13;L=math.sqrt(max(0,r*r-o*o))*.97;I.push(x,y,1,a);I.line([(-L,o*.8),(-L*.4,o+r*.16),(L*.4,o+r*.16),(L,o*.8)],1.7);I.pop()
def h_vesna(I):
    # she has been mending things so long that she is mostly mending
    I.push(18,-392,1,.5);I.piece([(-4,-92),(4,-92),(5,100),(0,112),(-5,100)],WOOD,'wood',w=1.9);I.piece(I.circ(0,-96,9,n=14),OCHRE,'tin',w=1.8);I.pop();I.push(-8,-392,1,-.62);I.piece([(-4,-96),(4,-96),(5,100),(0,112),(-5,100)],WOOD,'wood',w=1.9);I.piece(I.circ(0,-100,9,n=14),OCHRE,'tin',w=1.8);I.pop();yarn(I,0,-388,56,PALE);I.curl(40,-352,.5,90,1,1.6,PALE)
    I.piece([(-126,-214),(-128,-292),(-70,-344),(66,-346),(128,-292),(126,-210),(96,-250),(-94,-250)],PALE,'cloth',ang=90,sp=0);[I.line([(q*22,-340+abs(q)*3),(q*29,-262+abs(q)*3)],1.8) for q in range(-4,5)]
    I.piece([(-104,-262),(0,-276),(104,-264),(118,-170),(100,-70),(48,-4),(-48,-2),(-102,-66),(-118,-168)],BONE,'plaster',sp=0);I.piece([(-136,-206),(-114,-216),(-108,-148),(-128,-140),(-140,-168)],BONE,'plaster');I.piece([(136,-206),(114,-214),(108,-148),(128,-140),(142,-168)],BONE,'plaster',dark=.3);I.dot(-128,-138,6,OCHRE);I.dot(130,-138,6,OCHRE)
    I.piece([(-114,-132),(-36,-142),(-26,-70),(-62,-30),(-104,-70)],TAN,'cloth',ang=20);I.stitch([(-112,-130),(-36,-140),(-27,-70),(-62,-31)],15,11,1.8);I.piece([(28,-264),(100,-258),(104,-218),(34,-222)],SLATE,'cloth',ang=80);I.stitch([(30,-262),(36,-222),(104,-218)],9,10,1.8)
    I.dab([(-80,-246),(-20,-256),(20,-252)],24,[WHITE,WHITE,PALE],load=.8,dry=.8);I.dab([(60,-120),(74,-80),(40,-40)],26,[PALE,WHITE,BONE],load=.8,dry=.8)
    I.eye2(-50,-182,25,(.1,.05),SLATE);I.eye2(54,-180,22,(.1,.05),SLATE);I.line([(-92,-222),(-56,-236),(-18,-222)],4.4);I.line([(24,-220),(58,-232),(92,-216)],4.)
    I.piece([(0,-196),(16,-188),(28,-106),(8,-94)],TAN,'plaster',dark=.4);I.piece([(-8,-198),(4,-200),(12,-98),(-14,-92),(-26,-106)],BONE,'plaster',dark=-.1);I.dot(-12,-99,4,ry=3);I.dot(16,-101,4,ry=3)
    I.line([(-40,-52),(-14,-60),(6,-56),(26,-62),(46,-54)],4.);I.dab([(-30,-50),(0,-50),(34,-54)],11,['#8a3a30',TAN,'#8a3a30'],load=.85,dry=.7,op=.85);I.line([(-24,-38),(6,-34),(34,-40)],1.8)
    for a in([(-86,-116),(-78,-92),(-62,-74)],[(84,-122),(78,-96),(60,-76)],[(-40,-258),(0,-262),(24,-258)],[(-24,-18),(0,-14),(24,-18)],[(102,-196),(112,-204)],[(100,-188),(113,-190)],[(-56,-60),(-50,-44)],[(62,-64),(56,-46)]):I.line(a,1.6)
def h_button(I):
    I.piece([(-104,-196),(104,-198),(98,-70),(56,-8),(-48,-4),(-94,-62)],TAN,'plaster');I.dab([(-80,-150),(-60,-90),(-30,-40)],28,[BONE,WHITE,TAN],load=.8,dry=.8);I.piece([(30,-96),(96,-104),(92,-60),(48,-46)],SLATE,'tin');I.rivets([(38,-90),(88,-96)],4,3);I.rivets([(52,-54),(86,-64)],3,3)
    # a cooking pot, worn as a promise
    I.piece([(118,-262),(176,-272),(182,-250),(122,-238)],CHAR,'tin');I.piece([(-134,-206),(-142,-300),(-108,-352),(-40,-380),(48,-380),(110,-350),(140,-298),(134,-206)],SLATE,'tin',sp=0);I.piece([(-146,-218),(146,-220),(148,-196),(-148,-192)],PALE,'tin');I.rivets([(-134,-206),(136,-208)],13,3.4);I.dab([(-112,-300),(-84,-344),(-30,-364)],20,[WHITE,PALE,WHITE],load=.8,dry=.7);I.line([(-20,-300),(4,-286),(30,-300)],2);I.line([(-14,-292),(6,-280),(24,-292)],1.4)
    for x,y,r,c,n in((-92,-280,23,OCHRE,4),(-36,-332,18,BONE,2),(38,-318,26,WHITE,4),(98,-270,18,BLACK,2),(-24,-252,15,BLACK,2),(46,-248,13,OCHRE,2),(-116,-238,11,BONE,2),(94,-326,12,BONE,2)):
        I.piece(I.circ(x,y,r),c,'tin',w=2,dark=-.12);I.line(I.circ(x,y,r*.72),1.2,closed=1);[I.dot(x+math.cos(q*6.283/n+.6)*r*.32,y+math.sin(q*6.283/n+.6)*r*.32,r*.13,BONE if c==BLACK else BLACK) for q in range(n)];n==4 and I.line([(x-r*.22,y-r*.22),(x+r*.22,y+r*.22)],2,sp=0)
    I.eye2(-46,-132,25,(.1,-.05),WOOD,tired=0);x,y,r=48,-134,29;I.dab([(x-r,y),(x+r,y)],r*2.2,[BLACK,CHAR],dry=.3);I.piece(I.circ(x,y,r),WHITE,'plaster',w=2.6,dark=-.2);I.line(I.circ(x,y,r*.74),1.6,closed=1);I.line([(x-10,y-10),(x+10,y+10)],3.4,sp=0);I.line([(x+10,y-10),(x-10,y+10)],3.4,sp=0);[I.dot(x+a,y+b,4) for a in(-11,11) for b in(-11,11)]
    I.piece([(-8,-126),(8,-128),(14,-92),(0,-84),(-14,-90)],TAN,'plaster',w=2);I.line([(-80,-172),(-46,-184),(-16,-172)],4)
    I.piece([(-46,-62),(50,-70),(38,-32),(-26,-28)],BLACK,'cloth',w=2.6);I.piece([(-30,-63),(-8,-65),(-10,-46),(-27,-45)],WHITE,'plaster',w=1.5,sh=0,dark=-.2);I.piece([(14,-67),(34,-68),(30,-54),(16,-52)],WHITE,'plaster',w=1.5,sh=0,dark=-.2);I.dab([(-16,-33),(20,-36)],9,['#8a3a30','#b0584a'],dry=.4)
    [I.dot(-70+q*9,-92+(q%2)*7,2,WOOD) for q in range(4)]
def h_prof(I,i=0,det=1):
    c=[BONE,TAN,BONE,WOOD,TAN][i];m=['plaster','wood','paper','wood','plaster'][i];hc=[CHAR,WOOD,PALE,BLACK,SLATE][i]
    I.piece([(-92,-300),(20,-316),(66,-270),(70,-218),(112,-146),(78,-128),(82,-112),(76,-104),(80,-92),(66,-72),(62,-28),(20,2),(-60,-12),(-96,-90)],c,m,ang=88)
    if det:
        I.dab([(-10,-280),(30,-274),(44,-240)],22,[WHITE,BONE],load=.8,dry=.8);I.dab([(-20,-90),(10,-60),(24,-30)],26,[TAN,WHITE,BONE],load=.8,dry=.8);I.piece([(-60,-128),(12,-136),(20,-86),(-40,-66)],PALE,'tin');I.rivets([(-52,-122),(8,-128)],4,3.2);I.rivets([(-36,-74),(14,-90)],3,3.2)
    I.eye2(38,-204,20 if det else 17,(.35,0),SLATE,ring=det,tired=det);I.line([(12,-238),(40,-248),(66,-234)],4);I.line([(44,-98),(76,-101)],3.4,sp=0);I.line([(70,-134),(84,-142),(98,-140)],2.2)
    I.piece([(-108,-40),(-128,-180),(-116,-286),(-50,-346),(36,-340),(74,-292),(58,-276),(4,-282),(-24,-236),(-36,-150),(-52,-30)],hc,'cloth',ang=80,sp=0)
    if det:[I.line([(-96+q*17,-56-q*8),(-104+q*21,-190-q*8),(-70+q*24,-300-q*3)],1.7) for q in range(5)];[I.dot(-92+((q*37)%120),-300+((q*53)%180) if ((q*37)%120)<60 else -318+q%9,3,OCHRE) for q in range(9)]
def h_clerk(I):
    # filed, stamped, and stapled shut
    I.push(20,-372,1,1.0);I.piece([(-5,-84),(5,-84),(5,70),(0,88),(-5,70)],OCHRE,'wood',w=1.9);I.piece([(-5,-84),(5,-84),(5,-70),(-5,-70)],'#8a3a30','cloth',w=1.6);I.pop()
    I.piece(I.circ(0,-374,46),PALE,'paper',ang=20);[I.line([(-38+q*5,-374+q*9-20),(0,-392+q*9),(38-q*5,-374+q*9-20)],1.7) for q in range(5)]
    I.piece([(-112,-200),(-114,-290),(-62,-340),(60,-342),(114,-292),(112,-198),(86,-262),(-84,-262)],PALE,'paper',ang=86)
    I.piece([(-98,-268),(96,-276),(102,-120),(-92,-110)],BONE,'paper',ang=-2);I.piece([(-90,-140),(94,-150),(78,-6),(-64,-2)],WHITE,'paper',ang=2);I.piece([(4,-288),(104,-268),(92,-196),(-2,-212)],TAN,'paper',ang=9)
    I.dab([(-76,-250),(-20,-254)],26,[WHITE,WHITE],load=.8,dry=.8);I.dab([(46,-60),(60,-30)],22,[PALE,WHITE],load=.8,dry=.8)
    for x in(-50,50):I.eye2(x,-196,21,(.05,.08),WOOD,ring=0)
    for x in(-50,50):I.line(I.circ(x,-196,44),5.4,closed=1);I.line(I.circ(x,-196,44),1.5,c=PALE,closed=1);I.dab([(x-34,-206),(x-22,-226)],7,[WHITE,WHITE],op=.7)
    I.line([(-8,-200),(0,-206),(8,-200)],5);I.line([(-94,-200),(-114,-210)],5,sp=0);I.line([(94,-200),(114,-210)],5,sp=0)
    I.piece([(2,-188),(16,-182),(24,-104),(6,-94)],TAN,'paper',dark=.4);I.piece([(-8,-190),(4,-192),(10,-96),(-22,-102)],BONE,'paper',ang=90,dark=-.1)
    I.line([(-46,-56),(-10,-62),(46,-60)],4.6);[(I.line([(-38+q*19,-74),(-38+q*19,-46)],4.4,sp=0),I.line([(-38+q*19,-73),(-38+q*19,-47)],1.4,c=PALE,sp=0)) for q in range(5)]
    I.push(44,-28,1,-.3);I.line([(-34,-14),(34,-14),(34,14),(-34,14),(-34,-14)],2.4,c=RED,sp=0);I.line([(-24,-3),(24,-3)],3,c=RED,sp=0);I.line([(-24,5),(14,5)],3,c=RED,sp=0);I.pop()
def h_singer(I):
    # carved from the same tree as his guitar. The beard is strings
    I.piece([(-118,-226),(-92,-232),(-90,-150),(-112,-148),(-126,-178)],WOOD,'wood');I.piece([(-94,-284),(98,-288),(104,-120),(60,-60),(-56,-56),(-98,-118)],WOOD,'wood',ang=91);I.piece([(-94,-150),(-24,-140),(-30,-84),(-80,-86)],TAN,'wood',ang=8);I.piece([(30,-142),(100,-156),(92,-96),(38,-84)],TAN,'wood',ang=-8,dark=.25)
    I.dab([(-70,-262),(-10,-268),(50,-262)],26,[TAN,BONE,TAN],load=.8,dry=.8)
    for s in(-1,1):
        x=s*48;I.dab([(x-32,-196),(x+32,-198)],40,[BLACK,CHAR,BLACK],dry=.3);I.dab([(x-40,-214),(x,-232),(x+40,-212)],12,[WHITE,PALE],load=.9,dry=.8);I.piece([(x-32,-200),(x,-216),(x+32,-200),(x,-186)],WOOD,'wood',ang=0,dark=-.2,w=2);I.line([(x-34,-198),(x,-184),(x+34,-198)],4.4);[I.line([(x-24+q*12,-190+(4 if 0<q<4 else 0)),(x-28+q*14,-179+(4 if 0<q<4 else 0))],1.7,sp=0) for q in range(5)]
    I.line([(-86,-232),(-48,-246),(-14,-230)],5);I.line([(16,-232),(50,-250),(86,-234)],5)
    I.piece([(4,-206),(20,-196),(36,-112),(12,-100)],WOOD,'wood',dark=.45);I.piece([(-10,-208),(6,-212),(16,-102),(-22,-98),(-34,-114)],TAN,'wood',ang=90,dark=-.1);I.dot(-14,-106,5,ry=3.6);I.dot(20,-108,5,ry=3.6)
    # moustache, then the strings
    n=38
    for i in range(n):
        t=i/(n-1);x=-88+t*180;y=-104-26*math.sin(t*3.14)**.6*0+(-34 if t<.06 or t>.94 else -4 if .3<t<.7 else -16);e=(-34+t*76,52+22*math.sin(t*3.14)+I.r.normal(0,5));I.line([(x,y),(x*1.04,y*.45),(e[0]*1.15,8),e],3.4);I.line([(x,y),(x*1.04,y*.45),(e[0]*1.15,8),e],1.6,c=[WHITE,PALE,BONE][i%3])
    I.piece([(-30,20),(34,18),(30,34),(-26,36)],OCHRE,'cloth',w=2);I.dab([(-70,-92),(-34,-104),(-4,-92)],20,[WHITE,PALE,WHITE],load=.95,dry=.7);I.dab([(74,-94),(38,-106),(8,-92)],20,[PALE,WHITE,PALE],load=.95,dry=.7);I.line([(-20,-74),(2,-70),(24,-76)],4)
    I.piece([(-86,-306),(-70,-404),(-12,-420),(64,-406),(84,-308)],CHAR,'cloth',ang=80);I.line([(-14,-416),(-4,-380),(20,-372)],2.4,c=PALE);I.piece([(-90,-322),(90,-326),(92,-292),(-92,-288)],OCHRE,'cloth',ang=2);I.piece([(-186,-284),(0,-304),(190,-292),(186,-268),(0,-272),(-184,-260)],BLACK,'cloth',ang=0);I.dab([(-160,-276),(-60,-288),(20,-290)],12,[PALE,CHAR],load=.8,dry=.9,op=.7)
def h_baker(I,down=0):
    from devils import mask
    if not down:
        # a good crust, scored before it went in
        I.piece([(-134,-190),(-112,-200),(-108,-132),(-128,-126),(-140,-150)],TAN,'plaster');I.piece([(136,-190),(114,-200),(108,-132),(128,-126),(142,-150)],TAN,'plaster',dark=.3)
        I.piece([(-108,-232),(-60,-262),(60,-264),(110,-232),(118,-140),(96,-40),(44,-2),(-44,0),(-98,-42),(-116,-142)],'#b98a4a','plaster',sp=1);I.dab([(-90,-120),(-70,-60),(-20,-20)],40,[OCHRE,TAN,WOOD],load=.9,dry=.7,op=.8);I.dab([(-60,-244),(0,-252),(60,-244)],34,[WHITE,WHITE,BONE],load=.9,dry=.8);I.dab([(70,-110),(84,-70)],30,[WHITE,BONE],load=.8,dry=.9)
        for q in range(3):I.line([(-86+q*9,-70+q*17),(-62+q*8,-84+q*15),(-40+q*7,-80+q*13)],2.6);I.line([(-84+q*9,-66+q*17),(-60+q*8,-79+q*15),(-40+q*7,-76+q*13)],1.4,c=BONE)
        I.eye2(-46,-172,22,(.1,.05),WOOD);I.eye2(48,-172,24,(.1,.05),WOOD);I.line([(-86,-206),(-48,-220),(-14,-206)],5.4);I.line([(16,-206),(50,-222),(88,-204)],5.4);I.piece([(-18,-160),(0,-172),(18,-160),(30,-112),(12,-96),(-14,-96),(-30,-112)],TAN,'plaster',sp=1);I.dab([(-10,-140),(-8,-116)],12,[WHITE,BONE],load=.8,dry=.8)
        I.line([(-22,-48),(4,-44),(30,-50)],4)
        for s in(-1,1):I.dab([(s*2,-90),(s*36,-92),(s*66,-70)],26,[WHITE,PALE,WHITE,BONE],load=1,dry=.5);[I.line([(s*(6+q*9),-98+q*1.5),(s*(16+q*10),-88+q*3),(s*(28+q*10),-76+q*4)],1.5) for q in range(5)]
        I.push(0,-318,1);mask(I,0,0,.98,SLATE,BONE,2,OCHRE,tongue=0);I.pop()
    else:mask(I,0,-128,1.36,SLATE,BONE,2,OCHRE)
def cloth_body(I,cx,top,w,c,h=760,patch=1):
    a,b,l,m=cx-w*.5,cx+w*.5,top+46,h
    I.piece([(cx-w*.18,top),(a+w*.05,l),(a-w*.06,m),(cx+4,m),(cx-4,top+60)],c,'cloth',ang=80);I.piece([(cx+w*.18,top-2),(b-w*.04,l-4),(b+w*.08,m),(cx-2,m),(cx-8,top+60)],c,'cloth',ang=98,dark=.18)
    I.line([(a+w*.13,l+60),(a+w*.16,m)],2.4);I.line([(b-w*.12,l+60),(b-w*.13,m)],2.4)
    if patch:I.piece([(a+w*.16,l+100),(a+w*.36,l+92),(a+w*.38,l+170),(a+w*.17,l+176)],TAN,'cloth',ang=12);I.stitch([(a+w*.16,l+100),(a+w*.36,l+92),(a+w*.38,l+170),(a+w*.17,l+176),(a+w*.16,l+100)],22,10,1.7)
def buttons(I,x,ys,c=OCHRE,r=9):
    for y in ys:I.piece(I.circ(x,y,r),c,'tin',w=1.8,sh=.6);I.dot(x-3,y,1.6);I.dot(x+3,y,1.6)
def wrench(I,x,y,ang,l=300,z=1,w=2.4):
    I.push(x,y,z,ang);I.piece([(-14,74),(-12,-l),(13,-l),(15,74)],PALE,'tin',ang=88);I.piece([(-6,50),(-5,-l+30),(5,-l+30),(6,50)],SLATE,'tin',ang=88,w=1.4,sh=0);I.piece([(-15,-l+10),(-48,-l-22),(-50,-l-66),(-22,-l-102),(-18,-l-54),(2,-l-40),(22,-l-54),(28,-l-104),(54,-l-64),(46,-l-16),(15,-l+10)],PALE,'tin');I.dab([(-34,-l-40),(-30,-l-70)],10,[WHITE,WHITE],load=.9,op=.85);I.screw(0,-l-16,7);I.pop()
def scarf(I,cx,y,w,c=OCHRE,tail=1):
    if tail:
        I.piece([(cx-w*.5,y+30),(cx-w*.72,y+158),(cx-w*.28,y+166),(cx-w*.1,y+40)],c,'cloth',ang=98);[I.line([(cx-w*(.68-q*.09),y+160),(cx-w*(.71-q*.09),y+188)],2.,sp=0) for q in range(5)];[I.line([(cx-w*.6-q*2,y+62+q*22),(cx-w*.2-q*3,y+68+q*22)],1.6,sp=0) for q in range(4)]
    I.piece([(cx-w,y),(cx,y+26),(cx+w,y-4),(cx+w*1.04,y+34),(cx+4,y+66),(cx-w*1.05,y+38)],c,'cloth',ang=8);[I.line([(cx+q*w*.18,y+22-abs(q)*3.2),(cx+q*w*.18+5,y+58-abs(q)*3.6)],1.5) for q in range(-5,6)]
def B(seed):return Ink(600,720,1.15,seed)
def head(I,f,x,y,z=1.12,a=0,*k):I.push(x,y,z,a);f(I,*k);I.pop()
def ario(ink=0):
    I=B(11);neckp(I,262,400,40,110);cloth_body(I,254,470,380,SLATE);scarf(I,260,464,100);head(I,h_ario,256,434,1.08,.03);buttons(I,262,(590,640,690));wrench(I,494,560,.07,310);I.fist2(430,566,.86,-.04,TAN,SLATE,tint=INKP if ink else None)
    if ink:[I.dot(x,y,r,INKP) for x,y,r in((560,560,7),(566,640,6),(556,690,9),(536,662,4))]
    return I.out()
def vesna():
    I=B(12);neckp(I,292,410,38,96,BONE,'plaster');cloth_body(I,292,486,400,CHAR,patch=0);head(I,h_vesna,290,438,.94);I.piece([(150,500),(290,560),(434,494),(470,556),(292,664),(114,560)],WOOD,'cloth',ang=20);I.stitch([(118,552),(292,652),(466,548)],30,12,2,OCHRE);I.stitch([(154,512),(290,572),(430,506)],26,9,1.6,BONE)
    for s in(-1,1):I.push(292,676,1,0,s<0);I.piece([(-10,-30),(40,-50),(140,-34),(168,20),(150,60),(20,56)],BONE,'plaster');[I.piece([(-34,-30+q*19),(30,-36+q*19),(34,-18+q*19),(-28,-12+q*19)],BONE,'plaster',w=2,sh=.5) for q in range(4)] if s>0 else 0;I.pop()
    I.dab([(330,650),(390,640)],20,[WHITE,PALE],load=.8,dry=.8);return I.out()
def button():
    I=B(13)
    for q in range(6):I.piece(I.circ(300,498+q*15,26-(q%2)*2,9),PALE,'tin',w=2.2,sh=.4)
    cloth_body(I,298,574,290,OCHRE);head(I,h_button,300,500,1.06,-.04);buttons(I,300,(634,684),BLACK,11)
    for s in(-1,1):I.hand(300+s*112,656,1.,math.pi+s*.2,'#c99a70',s,.2)
    return I.out()
def line_():
    I=B(14)
    for i in range(4,-1,-1):
        x=250-i*46;y=i*16;c=[WOOD,SLATE,CHAR,TAN,SLATE][i];I.piece([(x-60,500+y),(x+40,470+y),(x+110,500+y),(x+190,560+y),(x+220,760),(x-100,760)],c,'cloth',ang=78);I.piece([(x-8,410+y),(x+62,406+y),(x+70,500+y),(x-14,504+y)],TAN,'plaster',dark=.2);head(I,h_prof,x+36,434+y,.98,0,i,i==0)
    I.piece([(330,560),(420,548),(426,612),(336,626)],WHITE,'paper');I.dot(346,574,4);m=np.zeros((I.h,I.w),np.uint8);cv2.putText(m,'912',tuple(int(v) for v in I.T((348,604))),cv2.FONT_HERSHEY_DUPLEX,2.0,255,5,cv2.LINE_AA);t=m.astype(np.float32)/255;I.ln=np.maximum(I.ln,t);I.fist2(430,660,.72,-.05,TAN,WOOD,tint=INKP);return I.out()
def clerk():
    I=B(15);neckp(I,252,404,34,96,BONE,'paper');cloth_body(I,250,486,350,CHAR,patch=0);I.piece([(200,484),(252,560),(306,480),(342,510),(256,612),(164,514)],WHITE,'paper',ang=40);head(I,h_clerk,252,436,.98)
    I.piece([(320,556),(410,548),(462,474),(486,340),(492,200),(528,200),(532,350),(514,500),(448,612),(334,640)],INKP,'cloth',ang=80);I.dab([(508,230),(506,360),(480,490)],16,['#9a6ac8','#6b35a0'],load=.95,dry=.7);I.piece([(484,206),(476,132),(510,34),(546,132),(538,206)],PALE,'tin');I.piece([(480,196),(540,196),(540,214),(480,214)],OCHRE,'tin');I.line([(510,46),(511,130)],2.4,sp=0);I.dot(511,138,6);[I.dot(x,y,r,INKP) for x,y,r in((410,668,12),(450,646,7),(380,692,7),(474,690,10),(511,14,6))];return I.out()
def inner(I,x,y,z,w=2.6):
    # the only real face in the picture, and it is in the dark
    I.push(x,y,z);P=[(-2,-2),(242,-4),(246,222),(-6,224)];I.piece(P,BLACK,'cloth',w=0,sh=0);I.piece([(14,18),(120,-6),(230,14),(236,150),(190,222),(66,224),(8,140)],TAN,'skin',w=0,sh=0,sp=1)
    I.dab([(30,40),(90,20),(130,24)],36,[WHITE,BONE,TAN],load=.9,dry=.6);I.dab([(196,20),(224,90),(200,190)],58,[BLACK,CHAR,WOOD],load=1,dry=.4);I.dab([(20,120),(60,150),(80,200)],34,[RED,'#8a2a1e',TAN],load=.8,dry=.8,op=.85);I.dab([(100,96),(92,150)],20,[WHITE,BONE],load=.9,dry=.7)
    I.eye2(66,80,34,(.1,.12),WOOD);I.eye2(176,74,24,(-.2,.1),WOOD);I.line([(16,42),(62,24),(112,50)],6);I.line([(136,46),(178,28),(222,42)],5)
    I.dab([(128,60),(136,110),(132,146)],20,[CHAR,WOOD,BLACK],load=.95,dry=.5);I.line([(120,56),(116,104),(96,140),(110,156),(140,152)],3);I.dot(108,150,4,ry=3);I.dot(130,149,4,ry=3)
    I.dab([(66,186),(112,178),(168,186)],20,['#7e2018',RED,'#5a1812'],load=.95,dry=.5);I.line([(60,188),(106,180),(130,184),(174,182)],4.4);I.dab([(90,206),(140,208)],12,[WHITE,TAN],load=.8,dry=.8)
    for q in range(4):I.piece([(40+q*44,234),(38+q*44,206),(54+q*44,196),(72+q*44,206),(74+q*44,234)],TAN,'skin',w=2.2,sh=.6,dark=.05);I.line([(46+q*44,212),(56+q*44,207),(66+q*44,212)],1.6)
    I.pop()
def helmet(I,cx,top,z=1):
    # stamped out of one sheet, with a lens for a mind
    I.push(cx,top,z);I.piece([(-22,8),(0,-54),(24,8)],OCHRE,'tin');I.piece([(-142,420),(-160,200),(-118,62),(0,4),(118,60),(162,200),(144,420)],RED,'tin',w=3);I.piece([(4,6),(118,60),(162,200),(144,420),(8,420)],RED,'tin',w=0,sh=0,dark=.24);I.line([(0,4),(4,60)],2.4);I.rivets([(-150,196),(-110,70),(0,16),(110,68),(152,196)],15,4.2,OCHRE)
    x,y,q=0,122,56;I.piece([(x-q*2,y),(x-q*.9,y-q*.95),(x+q*.9,y-q*.95),(x+q*2,y),(x+q*.9,y+q*.92),(x-q*.9,y+q*.92)],OCHRE,'tin',w=2.8);I.piece([(x-q*1.75,y),(x-q*.8,y-q*.78),(x+q*.8,y-q*.78),(x+q*1.75,y),(x+q*.8,y+q*.75),(x-q*.8,y+q*.75)],WHITE,'plaster',w=2.4,dark=-.2)
    I.piece(I.circ(x,y,q*.72),PALE,'tin',w=2.2);I.piece(I.circ(x,y,q*.6),BLACK,'tin',w=1.6,sh=.2)
    for i in range(8):a=i/8*6.283;I.line([(x+q*.6*math.cos(a),y+q*.6*math.sin(a)),(x+q*.3*math.cos(a+.9),y+q*.3*math.sin(a+.9))],1.6,c=PALE,sp=0)
    I.piece(I.circ(x,y,q*.31),RED,'tin',w=1.8,sh=0,dark=-.2);I.dot(x-6,y-7,4.5,WHITE);I.dab([(-128,160),(-108,96),(-60,48)],20,['#e0705c',WHITE,RED],load=.8,dry=.9,op=.8)
    I.piece([(-134,196),(134,194),(142,432),(-140,434)],CHAR,'tin',w=2.8);I.pop()
def guard():
    I=B(16);I.piece([(44,760),(70,570),(146,466),(278,470),(282,760)],RED,'tin',ang=70,w=2.8);I.piece([(276,470),(408,462),(484,560),(512,760),(280,760)],RED,'tin',ang=110,w=2.8,dark=.2);I.rivets([(90,740),(110,580),(160,494)],8,4,OCHRE);I.piece([(256,470),(306,470),(312,760),(258,760)],BLACK,'cloth',w=2.4);buttons(I,284,(548,604,660,712),OCHRE,10)
    for q in(-1,1):x=278+q*182;I.piece([(x-72,476),(x-58,428),(x,416),(x+58,428),(x+72,478)],OCHRE,'tin',w=2.6);I.rivets([(x-56,462),(x+56,462)],6,3.6);[I.line([(x-64+k*11,480),(x-66+k*11.5+I.r.normal(0,2),522)],3.4) for k in range(12)];[I.line([(x-64+k*11,480),(x-66+k*11.5,518)],1.2,c=OCHRE) for k in range(12)]
    for k in range(3):I.piece([(150+k*30,590),(172+k*30,590),(168+k*30,622),(154+k*30,622)],[OCHRE,BLACK,BONE][k],'cloth',w=1.8);I.piece(I.circ(161+k*30,638,14,n=10),OCHRE,'tin',w=2)
    helmet(I,278,44);inner(I,156,250,1.01);I.hissword(512,540,1.02,.02,long=3.6);I.fist2(446,590,.78,-.02,CHAR,RED,mat='tin');return I.out()
def guitar(I,x,y,z=1,a=0):
    I.push(x,y,z,a);I.piece([(96,-16),(350,-12),(350,14),(96,18)],BLACK,'wood',ang=0);I.piece([(346,-24),(420,-30),(430,24),(346,28)],WOOD,'wood',ang=0);[I.piece(I.circ(366+q*20,s*34,6,n=10),PALE,'tin',w=1.6) for q in range(2) for s in(-1,1)]
    I.piece([(-150,0),(-140,-84),(-70,-108),(0,-74),(50,-86),(112,-66),(130,0),(112,68),(50,88),(0,76),(-70,110),(-140,86)],'#b98a4a','wood',ang=2,sp=1,w=2.8);I.line([(-138,0),(-128,-76),(-68,-97),(0,-64),(50,-76),(102,-58),(119,0),(102,60),(50,78),(0,66),(-68,99),(-128,78)],1.7,closed=1);I.piece(I.circ(30,0,33),BLACK,'cloth',w=2.4);I.line(I.circ(30,0,41),2,closed=1);I.stitch(I.circ(30,0,46,n=24)+[(76,0)],30,6,1.2);I.piece([(-92,-30),(-76,-30),(-76,30),(-92,30)],BLACK,'wood',w=2);I.dab([(-120,-40),(-84,-78),(-40,-80)],22,[BONE,WHITE,TAN],load=.8,dry=.9,op=.8)
    [I.line([(-84,-9+q*6),(372,-12+q*8)],1.3,c=WHITE,sp=0) for q in range(4)];[I.line([(120+q*32,-15),(120+q*32,17)],1.6,c=OCHRE,sp=0) for q in range(7)];I.pop()
def singer():
    I=B(17);neckp(I,268,404,40,100);cloth_body(I,268,486,420,BONE,patch=1);I.piece([(212,484),(264,560),(322,480),(356,508),(266,612),(178,510)],WHITE,'cloth',ang=40);head(I,h_singer,268,428,.98);guitar(I,196,640,.96,-.44);I.fist2(120,634,.66,.1,WOOD,BONE);I.push(466,520,1,-.42);[I.piece([(-30+q*17,-34),(-16+q*17,-36),(-14+q*17,18),(-28+q*17,20)],WOOD,'wood',w=2,sh=.5) for q in range(4)];I.piece([(-36,14),(40,8),(44,56),(-30,60)],WOOD,'wood',ang=5);I.pop();return I.out()
def baker(down=0):
    I=B(42);neckp(I,290,430,40,100,TAN,'plaster');cloth_body(I,290,510,400,SLATE,patch=0);I.piece([(180,570),(404,566),(430,760),(154,760)],WHITE,'cloth',ang=88);I.line([(180,570),(230,486)],3.4,sp=0);I.line([(404,566),(350,484)],3.4,sp=0);I.dab([(210,620),(260,640),(300,632)],36,[WHITE,PALE],load=.8,dry=.9)
    head(I,h_baker,290,452,.98,0,down);I.piece([(268,668),(576,642),(584,670),(276,698)],WOOD,'wood',ang=-5);I.piece([(326,664),(340,612),(398,586),(472,580),(526,602),(544,644)],'#b98a4a','plaster',sp=1);[I.piece([(372+k*46,612-k*6),(386+k*46,602-k*6),(402+k*46,636-k*6),(388+k*46,642-k*6)],BONE,'plaster',w=1.8,sh=0) for k in range(3)];I.dab([(350,610),(410,592)],16,[WHITE,WHITE],load=.8,dry=.9)
    I.push(196,560,1,-.42);I.piece([(-14,-14),(60,-16),(62,16),(-14,18)],BLACK,'wood',ang=0);I.dot(8,0,4,OCHRE);I.dot(40,0,4,OCHRE);I.piece([(58,-22),(246,-24),(238,10),(190,34),(58,32)],PALE,'tin',ang=0);I.dab([(80,16),(200,14)],10,[WHITE,WHITE],load=.9);I.pop();I.fist2(140,586,.74,-.1,TAN,SLATE);return I.out()
BUST=dict(ario=ario,ink=lambda:ario(1),vesna=vesna,button=button,line=line_,clerk=clerk,guard=guard,singer=singer,baker=baker,baker2=lambda:baker(1))
HEADS=dict(ario=h_ario,vesna=h_vesna,button=h_button,clerk=h_clerk,singer=h_singer,w1=lambda I:h_prof(I,0,0),w2=lambda I:h_prof(I,3,0),w3=lambda I:h_prof(I,2,0),w4=lambda I:h_prof(I,1,0),w5=lambda I:h_prof(I,4,0))
