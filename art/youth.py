import math
# the one who comes after Ario: a kid with a bike helmet, a mask made at home, a door for a shield, and his scarf
from figs import *
import build_art as BA
def big():
    g='';sk='#94603c';skd='#4f2e20'
    # the scarf became a cape
    g+=C('M-40 -470C-120 -450 -190 -380 -262 -372C-236 -330 -276 -300 -300 -250C-250 -254 -226 -214 -246 -160C-190 -190 -140 -170 -96 -120L-30 -240Z','#d1a03c')+C('M-40 -470C-90 -420 -120 -330 -210 -290C-160 -280 -130 -230 -150 -170Q-120 -160 -96 -120L-30 -240Z','#8a6222')+L('M-250 -368C-180 -350 -130 -390 -60 -440M-290 -256C-220 -270 -150 -290 -80 -380','#f0cc70',5)
    # legs, walking at us
    g+=C('M-46 -250L-60 -128L-52 -20H-14L-10 -130L4 -240Z','#3c4450')+C('M46 -250L60 -140L74 -52L38 -44L18 -140L-4 -240Z','#22272f')+C('M-60 -22H-12L-8 4H-74Q-76 -14 -60 -22Z','#8f2e24')+C('M36 -56L76 -60L92 -30L52 -18Z','#5a1c18')+L('M-54 -90L-22 -86M-50 -60L-20 -58','#5b6674',4)
    # shirt, straps
    g+=C('M-60 -466C-76 -420 -66 -350 -64 -300L-58 -232Q0 -216 58 -232L64 -300C66 -350 76 -420 60 -466Z','#8c2a2a')+C('M10 -470L14 -224Q38 -226 58 -232L64 -300C66 -350 76 -420 60 -466Z','#4a1618')+L('M-38 -468C-44 -420 -40 -380 -46 -340M38 -468C46 -420 42 -380 48 -340','#23262b',13)+L('M-30 -300L-26 -240M20 -330L26 -240','#5a1a1c',4)
    # left arm holds the shield, right arm holds the sword low
    g+=C('M-60 -462C-92 -444 -100 -400 -112 -360L-136 -300L-110 -286L-80 -340L-60 -390Z',sk)+C('M-60 -466C-92 -452 -98 -420 -104 -392L-72 -376L-58 -420Z','#a83632')+C('M-138 -306L-108 -292L-106 -268Q-122 -254 -142 -266Z','#2c2f33')
    g+='<g transform="translate(-128,-282) rotate(200)">'+C('M-9 -16L-10 -222L0 -254L10 -222L9 -16Z','#b9bdb8')+C('M0 -16V-254L10 -222L9 -16Z','#6e726e')+C('M-34 -20H34V-9H-34Z','#a08a50')+C('M-6 -10H6V36H-6Z','#3a2620')+'<circle cx="0" cy="42" r="9" fill="#a08a50"/></g>'
    g+=C('M-140 -304L-110 -290L-106 -272Q-122 -256 -142 -268Z','#33373c')
    g+=P([(22,-446),(176,-424),(168,-150),(28,-166)],'#7a5a3a')+P([(150,-428),(176,-424),(168,-150),(144,-152)],'#4a3420')+P([(40,-428),(148,-412),(142,-322),(44,-332)],'#8f6d48')+P([(44,-300),(142,-292),(138,-176),(48,-184)],'#6d5032')+L('M22 -446L176 -424L168 -150L28 -166Z','#3a2818',5)+'<circle cx="152" cy="-300" r="7" fill="#b79a58"/>'
    g+=f'<g transform="rotate(6 96 -300)">'+''+'</g>'
    for a,b,c in((60,-396,5),(128,-206,6),(76,-270,4)):g+=f'<circle cx="{a}" cy="{b}" r="{c}" fill="#1a1412"/>'
    # neck, scarf, head
    g+=C('M-26 -488L-32 -456Q0 -436 32 -456L26 -488Z',skd)+C('M-66 -476Q0 -430 66 -476L62 -448Q0 -404 -64 -448Z','#c79638')+C('M8 -450Q44 -456 66 -476L62 -448Q36 -428 8 -424Z','#7a561e')
    g+=C('M-44 -548C-44 -500 -28 -472 0 -470C28 -472 44 -500 44 -548Z',sk)+C('M8 -560H44C44 -500 28 -472 4 -470C16 -500 14 -530 8 -560Z',skd)
    g+=C('M-36 -545H-8V-529H-36ZM8 -545H36V-529H8Z','#1a1210')+'<ellipse cx="-21" cy="-537" rx="9" ry="5.6" fill="#efe6cc"/><ellipse cx="21" cy="-537" rx="9" ry="5.6" fill="#cbb9a0"/><circle cx="-20" cy="-537" r="4.6" fill="#1a1210"/><circle cx="22" cy="-537" r="4.6" fill="#1a1210"/>'+L('M-38 -551L-8 -546M8 -546L38 -551','#17100d',6)
    g+=C('M-40 -522Q0 -532 40 -522L34 -484Q0 -458 -34 -484Z','#3b4045')+C('M4 -527Q24 -527 40 -522L34 -484Q18 -470 4 -468Z','#1e2125')+C('M-14 -512H14L10 -484H-10Z','#565d63')
    for q in(-1,1):g+=f'<circle cx="{q*38}" cy="-494" r="17" fill="{"#c7b48a" if q<0 else "#7d6e50"}"/><circle cx="{q*38}" cy="-494" r="10" fill="#5b5240"/>'
    g+=C('M-56 -546C-62 -606 -34 -636 2 -636C38 -636 62 -606 56 -546Q0 -566 -56 -546Z','#b9b7ac')+C('M6 -636C38 -636 62 -606 56 -546Q30 -554 6 -556Q22 -596 6 -636Z','#66655e')+L('M-20 -628Q-30 -596 -28 -560M22 -628Q32 -596 30 -558','#8a887e',4)+L('M-40 -590l16 10M30 -604l-10 16','#3c3b36',3)+P([(-12,-606),(12,-608),(12,-584),(-12,-582)],'#b3271c')
    return g
def poster():
    R.seed(12);W0,H0=700,820;b='<rect width="700" height="820" fill="#a8790f"/>'
    for i in range(30):
        t0,t1=i*2*math.pi/30,(i+.5)*2*math.pi/30;b+=P([(330,300),(330+1200*math.cos(t0),300+1200*math.sin(t0)),(330+1200*math.cos(t1),300+1200*math.sin(t1))],'#d2a53a')
    for i in range(170): # the world breaking back into color
        x=R.uniform(-40,740);y=R.uniform(330,860);c=R.choice(['#64727e','#9aa7b0','#2b282c','#17151a','#b8840f','#ddd2ba','#f5f0e4','#4a4a50']);q=R.uniform(20,80);b+=L(f'M{x:.0f} {y:.0f}q{q:.0f} {-q*.8:.0f} {q*1.7:.0f} {R.uniform(-20,20):.0f}t{q:.0f} {R.uniform(-30,30):.0f}',c,R.uniform(10,34))
    for i in range(46):x,y=R.uniform(0,700),R.uniform(330,820);b+=f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{R.uniform(4,12):.0f}" ry="{R.uniform(8,22):.0f}" transform="rotate({R.uniform(-30,30):.0f} {x:.0f} {y:.0f})" fill="#17130f"/>'
    for i in range(16):x,y=R.uniform(0,660),R.uniform(360,800);b+=L(f'M{x:.0f} {y:.0f}q{R.uniform(-40,60):.0f} {R.uniform(-60,20):.0f} {R.uniform(30,110):.0f} {R.uniform(-30,40):.0f}t{R.uniform(20,60):.0f} {R.uniform(-30,30):.0f}','#efe8d6',R.uniform(3,7))
    bg=oil(rast(W(b,W0,H0),1.1,'yb')[...,:3],((24,.42),(12,.46),(6,.52),(3.2,.6)))
    f=cv2.imread('/tmp/vb/kid.png',-1);t=rast(W(f'<g transform="rotate(6 96 -300)">'+BA.lett('NOT',95,-346,44,'#1a1412')+BA.lett('AFRAID',92,-230,25,'#1a1412')+'</g>',W0,H0,'-330 -690 700 820'),1.1,'yt');t=cv2.resize(t,(f.shape[1],f.shape[0]));q=t[...,3:].astype(np.float32)/255;f[...,:3]=(f[...,:3]*(1-q)+t[...,:3]*q).astype(np.uint8);a=f[...,3:].astype(np.float32)/255;h=min(bg.shape[0],f.shape[0]);w=min(bg.shape[1],f.shape[1]);return (bg[:h,:w]*(1-a[:h,:w])+f[:h,:w,:3]*a[:h,:w]).astype(np.uint8)
SP['youth']=dict(c='#a23430',d='#561a1c',l='#c85a48',p='#3f4856',s='#94603c',h='helmet',len=84,scarf='#d8a840')
_h=hair
def hair(q,k,dr):
    if q.get('h')!='helmet':return _h(q,k,dr)
    return C('M-12 -152H12L10 -143Q0 -137 -9 -143Z','#3b4045')+'<circle cx="8" cy="-147" r="4.4" fill="#c7b48a"/>'+C('M-14 -160Q-15 -180 0 -180Q15 -180 14 -160Q0 -166 -14 -160Z','#c4c2b6')+C('M4 -180Q15 -180 14 -160L6 -162Z','#66655e')
import figs;figs.hair=hair
def walker(ph):
    g=person('youth','r',ph);sh='<g transform="translate(17,-104) rotate(-3)">'+P([(-11,-34),(13,-32),(12,38),(-9,36)],'#7a5a3a')+P([(6,-32),(13,-32),(12,38),(6,37)],'#4a3420')+L('M-6 -14H6M-6 -4H7M-6 8H4','#efe6cc',3.4)+'</g>';q=math.sin(ph or 0)*5
    cape=C(f'M-6 -142C-22 -136 {-40-q:.0f} -128 {-58-q:.0f} -118C{-48-q:.0f} -104 {-56-q:.0f} -96 {-64-q:.0f} -84C-40 -88 -22 -92 -8 -104Z','#d8a840')+C(f'M-6 -142C-20 -120 -30 -108 {-64-q:.0f} -84C-40 -88 -22 -92 -8 -104Z','#8f6624');return cape+g+sh
if __name__=='__main__':
    cv2.imwrite('/tmp/pic/end.png',poster())
    a=rast(BA.FA['front'],1,'fr');cv2.imwrite('/tmp/pic/front.png',cutout(volume(a,40,(0,-.8,.6),.35,.8),layers=((14,.42),(7,.46),(4,.54))))
    from pen import Ink
    I=Ink(200,60,1.7,6);I.MINW=1.1;I.HALO=2;I.hissword(44,31,.32,math.pi/2,1.8,long=2.9);cv2.imwrite('/tmp/pic/sword.png',I.out())
