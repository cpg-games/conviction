# the fight: the camera stands behind Ario and looks up the square at the guard
import math,random,sys
sys.path.insert(0,'.');exec(open('masters.py').read().split("open('key.svg'")[0]);from paint import *
G=lambda i,a,b,x1=0,y1=0,x2=1,y2=0:f'<linearGradient id="{i}" x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}"><stop offset="0" stop-color="{a}"/><stop offset="1" stop-color="{b}"/></linearGradient>'
RG=lambda i,c,o=1:f'<radialGradient id="{i}"><stop offset="0" stop-color="{c}" stop-opacity="{o}"/><stop offset=".45" stop-color="{c}" stop-opacity="{o*.4}"/><stop offset="1" stop-color="{c}" stop-opacity="0"/></radialGradient>'
BL='<filter id="b3" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="3"/></filter><filter id="b12" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="12"/></filter><filter id="b30" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="30"/></filter>'
def scene():
    R.seed(4);s='<rect width="1600" height="900" fill="#15181a"/><rect width="1600" height="430" fill="url(#sky)"/>'
    for k in range(9):s+=f'<ellipse cx="{R.uniform(0,1600):.0f}" cy="{R.uniform(20,300):.0f}" rx="{R.uniform(200,460):.0f}" ry="{R.uniform(16,46):.0f}" fill="{R.choice(["#2c3231","#20262a","#3a3a33"])}" filter="url(#b30)"/>'
    vx,vy=1130,352
    # the Palace, over everything
    for i,(w,y,h) in enumerate([(900,196,120),(720,120,80),(540,52,72),(360,-8,64)]):
        x=vx-w/2;c=['#3c3a36','#37352f','#33312c','#2f2d29'][i];s+=P([(x,y),(x+w,y),(x+w+18,y+h),(x-18,y+h)],c)+P([(x+w*.6,y),(x+w,y),(x+w+18,y+h),(x+w*.64,y+h)],'#1f1e1c',.75)+P([(x-10,y),(x+w+10,y),(x+w+10,y+8),(x-10,y+8)],'#5b574c')
        for k in range(int((w-20)//34)):
            if R.random()<.8:s+=f'<rect x="{x+14+k*34}" y="{y+22}" width="16" height="{h-40}" fill="{R.choice(["#d98e4a","#e6a65c","#b8703a"])}"/>'
    s+=f'<ellipse cx="{vx}" cy="140" rx="620" ry="220" fill="url(#gl)"/>'
    # wall and gate
    s+=P([(560,300),(1600,300),(1600,470),(560,470)],'#4a4840')+P([(560,300),(1600,300),(1600,314),(560,314)],'#6d695c')
    for k in range(26):q=R.uniform(560,1590);s+=P([(q,314),(q+R.uniform(8,26),314),(q+8,314+R.uniform(30,130))],'#33312b',.8)
    for k in range(3):s+=L(f'M560 {350+k*40}H1600','#38362f',3)
    s+=P([(vx-128,236),(vx+128,236),(vx+128,470),(vx-128,470)],'#34322c')+P([(vx-128,236),(vx+128,236),(vx+128,250),(vx-128,250)],'#77725f')+P([(vx-104,282),(vx+104,282),(vx+104,470),(vx-104,470)],'#0d0d0c')
    for q in(-1,1):s+=P([(vx+q*98,290),(vx+q*4,290),(vx+q*4,470),(vx+q*98,470)],'#4f4c42' if q<0 else '#3b3932')+''.join(f'<circle cx="{vx+q*b}" cy="{a}" r="5" fill="#8a7c58"/>' for a in(312,356,400,444) for b in(24,78))
    for q in(-210,210):s+=P([(vx+q-34,300),(vx+q+34,300),(vx+q+34,428),(vx+q,404),(vx+q-34,428)],'#9c2a22')+P([(vx+q+8,300),(vx+q+34,300),(vx+q+34,428),(vx+q+8,410)],'#5a1916')+eye(vx+q,346,15)
    # ground in perspective
    s+='<rect y="462" width="1600" height="440" fill="url(#gr)"/>'
    ys=[462]
    while ys[-1]<920:ys.append(ys[-1]+(ys[-1]-vy)*.135)
    for i in range(len(ys)-1):
        y0,y1=ys[i],ys[i+1];f0,f1=(y0-vy)/110,(y1-vy)/110
        for k in range(-34,24):
            a=(k+(i%2)*.5)*58;x0,x1=vx+a*f0,vx+(a+56)*f0;x2,x3=vx+(a+56)*f1,vx+a*f1
            if x1<-20 and x2<-20 or x0>1620 and x3>1620:continue
            s+=P([(x0,y0+1),(x1,y0+1),(x2,y1-1.5),(x3,y1-1.5)],R.choice(['#4c4a42','#54524a','#45443d','#5b584e','#3f3e38']))
    for k in range(20):a,b=R.uniform(0,1600),R.uniform(500,890);q=R.uniform(20,90)*(b-vy)/300;s+=f'<ellipse cx="{a:.0f}" cy="{b:.0f}" rx="{q*1.5:.0f}" ry="{q*.2:.0f}" fill="#2b2f2e"/><ellipse cx="{a:.0f}" cy="{b+q*.05:.0f}" rx="{q*1.3:.0f}" ry="{q*.13:.0f}" fill="{"#6d6146" if abs(a-vx)<330 else "#353b3a"}"/>'
    s+=f'<path d="M{vx-90} 462L{vx+90} 462L{vx+230} 900H{vx-330}Z" fill="url(#rf)"/>'
    # houses falling away on the left
    X=[-60,150,320,452,560];C1=['#6d5a4a','#5a6458','#6b6348','#5a5a58']
    for i in range(4):
        a,b=X[i],X[i+1];t=lambda x,q:vy+(q)*(vx-x)/(vx+60);T=[-560,-470,-520,-430][i];y0,y1=t(a,T),t(b,T);g0,g1=t(a,300)+0,t(b,300);c=C1[i];s+=P([(a,y0),(b,y1),(b,g1),(a,g0)],c)+P([(a,g0-90),(b,g1-70),(b,g1),(a,g0)],'#33302a',.6)
        for k in range(5):q=a+(b-a)*R.random();s+=P([(q,t(q,T)),(q+(b-a)*.07,t(q,T)),(q+4,t(q,T)+R.uniform(60,190))],'#2c2a25',.7)
        for r in(T+60,T+270):
            for f in(.12,.6):
                x0,x1=a+(b-a)*f,a+(b-a)*(f+.27);lit=R.random()<.12;s+=P([(x0-3,t(x0,r-8)),(x1+3,t(x1,r-8)),(x1+3,t(x1,r+128)),(x0-3,t(x0,r+128))],'#2a2722')+P([(x0,t(x0,r)),(x1,t(x1,r)),(x1,t(x1,r+118)),(x0,t(x0,r+118))],'#c98f48' if lit else '#121416')
                for m in(.33,.66):q=x0+(x1-x0)*m;s+=L(f'M{q} {t(q,r)}V{t(q,r+118)}','#25221e',3)
        s+=P([(a,y0-10),(b,y1-8),(b,y1+4),(a,y0+8)],'#8a8474',.7)+(P([(a+(b-a)*.1,t(a,T-90)),(b-(b-a)*.1,t(b,T-90)),(b-(b-a)*.1,y1),(a+(b-a)*.1,y0)],'#24231f') if i%2 else '')
        for m in(.2,.5,.8):q=a+(b-a)*m;s+=L(f'M{q} {t(q,T)}V{t(q,T-(120 if i%2 else 34))}','#4a3a30',4)
    s+=C('M0 -20Q300 210 600 250M0 40Q300 240 600 268','none')+L('M-10 -30Q330 230 1002 250M-10 30Q300 262 1002 266M1258 250Q1420 200 1620 60','#0e0e0c',4)
    # a dead loudspeaker or a live one, right
    s+=f'<rect x="1478" y="60" width="20" height="520" fill="#3a352e"/><rect x="1489" y="60" width="9" height="520" fill="#1d1a17"/>'+P([(1470,92),(1396,58),(1396,150),(1470,116)],'#8f7e58')+P([(1506,92),(1580,58),(1580,150),(1506,116)],'#574a34')+f'<ellipse cx="1396" cy="104" rx="13" ry="46" fill="#3a2c1a"/><rect x="1466" y="78" width="44" height="54" fill="#7a1c1a"/>'+eye(1488,105,16)
    # light
    s+=f'<ellipse cx="{vx}" cy="478" rx="470" ry="86" fill="url(#gp)"/><path d="M{vx-300} 296L{vx-190} 520H{vx+40}Z" fill="#e8e0b8" opacity=".10" filter="url(#b12)"/><path d="M{vx+300} 296L{vx+190} 520H{vx-40}Z" fill="#e8e0b8" opacity=".10" filter="url(#b12)"/><circle cx="{vx-300}" cy="296" r="13" fill="#fff3cc"/><circle cx="{vx+300}" cy="296" r="13" fill="#fff3cc"/><circle cx="{vx-300}" cy="296" r="70" fill="url(#gp)"/><circle cx="{vx+300}" cy="296" r="70" fill="url(#gp)"/>'
    s+='<ellipse cx="470" cy="470" rx="300" ry="200" fill="url(#fi)"/><ellipse cx="470" cy="520" rx="330" ry="70" fill="url(#fi)"/>'+'<path d="M446 500V452H494V500Z" fill="#2b2522"/>'+C('M448 454Q440 410 466 384Q470 408 480 396Q500 424 492 454Z','#ff9a3a')+C('M458 454Q456 428 470 410Q486 432 482 454Z','#ffe29a')
    s+='<ellipse cx="1488" cy="110" rx="240" ry="190" fill="url(#rd)"/><rect y="250" width="1600" height="260" fill="url(#mist)"/><rect width="1600" height="900" fill="url(#vg)"/>'
    d=G('sky','#121619','#4a4a40',0,0,0,1)+G('gr','#57544a','#24241f',0,0,0,1)+G('rf','#d8c890','#d8c890',0,0,0,1).replace('/><stop offset="1"',' stop-opacity=".34"/><stop offset="1" stop-opacity="0"')+RG('gl','#e09a50',.26)+RG('gp','#f0e4b4',.62)+RG('fi','#ff8a3a',.62)+RG('rd','#d8301c',.5)+'<linearGradient id="mist" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8f8c78" stop-opacity="0"/><stop offset=".75" stop-color="#8f8c78" stop-opacity=".22"/><stop offset="1" stop-color="#8f8c78" stop-opacity="0"/></linearGradient><radialGradient id="vg" cx=".62" cy=".5" r=".75"><stop offset=".5" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".62"/></radialGradient>'+BL
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 900" width="1600" height="900"><defs>{d}</defs>{s}</svg>'
W=lambda s,w,h,vb=None:f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb or f"0 0 {w} {h}"}" width="{w}" height="{h}"><defs>{BL}</defs>{s}</svg>'
# the guard, whole: about seven heads tall. Feet at y=0
def guardfull(sit=0,sword_=1):
    r,rd,rl,k,kl,m,md='#8e2822','#4d1614','#b84434','#26221f','#4a433c','#8d8b80','#4b4a45';g=''
    g+=C('M-46 -190L-62 -100L-66 -14H-26L-20 -96L-4 -176Z',k)+C('M46 -190L58 -100L66 -14H26L18 -96L4 -176Z','#1a1715')+C('M-70 -26H-22V0H-84Q-86 -16 -70 -26Z','#171412')+C('M70 -26H22V0H84Q86 -16 70 -26Z','#100e0d')
    g+=L('M-60 -98L-24 -94M-62 -60L-24 -58M22 -94L58 -98M24 -58L62 -60',kl,5)
    # greatcoat, open at the front
    g+=C('M-64 -350C-78 -290 -66 -262 -70 -230C-78 -180 -92 -120 -98 -64L-16 -78L0 -232L16 -78L98 -64C92 -120 78 -180 70 -230C66 -262 78 -290 64 -350Z',r)+C('M12 -350L16 -78L98 -64C92 -120 78 -180 70 -230C66 -262 78 -290 64 -350Z',rd,.75)+C('M-64 -350C-78 -290 -66 -262 -70 -230C-78 -180 -92 -120 -98 -64L-72 -68C-62 -130 -50 -180 -48 -230C-46 -270 -54 -300 -44 -350Z',rl,.7)
    g+=L('M-40 -220L-54 -80M-22 -214L-30 -84M34 -218L46 -82M54 -214L74 -76',rd,4)+C('M-98 -64L-16 -78L-15 -68L-98 -52ZM98 -64L16 -78L15 -68L98 -52Z','#2f100e')
    g+=C('M-72 -240H72V-218H-72Z',k)+C('M-15 -244H15V-213H-15Z','#a8935c')+C('M-8 -237H8V-221H-8Z',k)+L('M-50 -346L40 -244',k,13)+L('M-50 -350L42 -248',kl,3)
    for q in(-300,-272):g+=f'<circle cx="16" cy="{q}" r="4.5" fill="#a8935c"/><circle cx="-14" cy="{q+4}" r="4.5" fill="#c2ad74"/>'
    # arms and plates
    g+=C('M-62 -346C-92 -330 -104 -280 -108 -240L-112 -196L-84 -190L-74 -240L-56 -300Z',r)+C('M-62 -346C-92 -330 -104 -280 -108 -240L-112 -196L-102 -194L-94 -244Q-86 -300 -62 -330Z',rl,.7)+C('M-116 -200L-82 -192L-80 -166Q-96 -152 -114 -164Z',k)
    g+=C('M62 -346C94 -330 104 -290 112 -254L122 -214L94 -202L78 -248L56 -300Z',rd)+C('M124 -218L92 -206L98 -180Q116 -172 130 -188Z','#1a1715')
    for q,c1,c2 in((-1,m,md),(1,md,'#33322e')):
        g+=C(f'M{q*34} -356C{q*70} -366 {q*98} -344 {q*102} -308L{q*62} -304Q{q*50} -330 {q*30} -334Z',c1)+C(f'M{q*50} -322Q{q*88} -322 {q*102} -286L{q*66} -282Z',c2)+L(f'M{q*42} -340Q{q*76} -342 {q*92} -316','#b5b2a0' if q<0 else '#5b594f',3)
    g+=C('M-34 -372L-40 -340Q0 -318 40 -340L34 -372Z',k)
    # helmet: old iron, painted red, the paint is coming off
    g+=C('M-50 -366C-58 -430 -44 -486 0 -492C44 -486 58 -430 50 -366C36 -350 -36 -350 -50 -366Z','#96291f')+C('M4 -492C46 -486 58 -430 50 -366C42 -356 22 -352 8 -352C22 -400 22 -450 4 -492Z','#481311')+C('M-46 -386C-52 -430 -38 -474 -14 -486C-28 -452 -34 -420 -34 -380Z','#c4553e')
    for a,b,q in[(-36,-398,9),(30,-452,8),(-22,-474,7),(38,-392,11),(-40,-440,5),(12,-366,8)]:g+=P([(a+q*math.cos(t)*R.uniform(.6,1.3),b+q*math.sin(t)*R.uniform(.6,1.3)) for t in[z*.9 for z in range(7)]],'#5b564c')
    g+=C('M-6 -490L2 -524L9 -490L7 -470H-4Z','#8d7a4a')+eye(0,-430,24)+C('M-39 -390Q0 -378 40 -390L38 -374Q0 -362 -37 -374Z','#0b0808')+'<circle cx="-13" cy="-380" r="3" fill="#cfc4a8"/><circle cx="16" cy="-380" r="3" fill="#a89c86"/>'+L('M-28 -372V-358M-14 -368V-354M0 -367V-352M14 -368V-354M28 -372V-358','#33100e',3)
    if sword_:g+='<g transform="translate(112,-192) rotate(24)">'+C('M-9 -16L-10 -222L0 -254L10 -222L9 -16Z','#a9adaa')+C('M0 -16V-254L10 -222L9 -16Z','#5e625f')+L('M-3 -30V-206','#dfe2da',2)+C('M-34 -20H34V-9H-34Z','#8d7a4a')+C('M-6 -10H6V36H-6Z','#3a2620')+'<circle cx="0" cy="42" r="9" fill="#8d7a4a"/></g>'+C('M126 -212C112 -218 96 -210 96 -196C96 -182 108 -174 122 -178C134 -184 136 -204 126 -212Z','#2a2421')
    return g
# Ario from behind, from the waist up
def arioback(ink=0):
    c,cd,cl,h='#3d5e58','#1b2c2c','#5f8478','#17120f';g=''
    g+=C('M-190 520C-196 400 -204 300 -176 196C-160 142 -110 116 -58 100H58C112 116 166 142 184 198C212 300 204 400 198 520Z',c)+C('M30 100H58C112 116 166 142 184 198C212 300 204 400 198 520H60C84 380 80 220 30 100Z',cd,.85)+C('M-190 520C-196 400 -204 300 -176 196C-164 156 -132 132 -98 116C-136 176 -150 300 -146 520Z',cl,.65)
    g+=L('M2 130C8 260 4 400 2 520',cd,5)+L('M-108 180C-90 280 -96 400 -104 520M-60 330C-50 400 -54 460 -58 520M96 200C82 300 92 420 100 520M50 360C56 420 54 470 52 520','#253a38',5)+L('M-140 210C-120 190 -70 176 -8 178M12 178C70 176 124 190 150 212','#253a38',5)
    for a,b in((-70,430),(76,440)):g+=C(f'M{a-26} {b}l54 -4l2 50l-54 4Z','#4c6a5e')+L(f'M{a-24} {b+2}l50 -4l2 46l-50 4Z','#1b2c2c',2.4)
    # arm and wrench on the right
    g+=C('M120 142C184 152 226 210 246 290L262 372L198 396L170 300Z','#27403e')+C('M176 170C214 200 236 250 246 290L262 372L236 382C232 310 214 230 176 170Z','#122020')
    w='<g transform="translate(236,398) rotate(16)">'+C('M-13 90L-12 -240H13L15 90Z','#7d827e')+C('M2 90V-240H13L15 90Z','#3c413f')+L('M-7 70V-220','#c4c8bf',3)+C('M-14 -226C-46 -246 -52 -298 -24 -326L-18 -278L16 -276L24 -326C52 -300 48 -246 14 -226Z','#8d928c')+C('M4 -226H14C48 -246 52 -300 24 -326L16 -276L4 -277Z','#454a47')+'</g>'
    sk='#8a5634';g+=w+C('M200 380C186 392 188 440 206 456C232 468 268 458 276 438C282 414 276 384 258 374C236 368 214 370 200 380Z',sk)+C('M236 370C262 372 280 400 276 438C268 458 240 466 220 460C250 440 256 400 236 370Z','#4a2c1e')+L('M196 396C216 388 244 390 268 402M194 414C216 408 246 410 272 420M200 434C220 428 246 432 268 440','#3a2217',5)
    if ink:g+=L('M197 405C217 397 246 399 270 411','#7a3fb4',15)
    # neck, scarf, head
    g+=C('M-46 30L-54 116Q0 146 54 116L46 30Z','#7a4a2e')+C('M8 40L46 30L54 116Q34 130 10 132Z','#3f2519')
    g+=C('M-86 74C-60 108 60 110 90 72L104 118C66 158 -64 160 -100 120Z','#a5813c')+C('M16 104C52 100 76 88 90 72L104 118C80 144 48 152 14 153Z','#5d4320')+C('M-70 128L-112 262L-84 256L-74 286L-30 150Z','#a5813c')+C('M-52 140L-74 286L-30 150Z','#6b4f25')+L('M-78 96C-40 120 40 122 86 94','#6b4f25',4)
    g+=C('M-92 -20C-108 -30 -110 6 -96 26C-90 34 -84 30 -82 24Z','#8a5634')+C('M92 -20C106 -30 108 6 95 26C89 34 84 30 82 24Z','#4a2c1e')
    g+=C('M-88 0C-102 -96 -58 -150 2 -152C64 -150 102 -96 88 0C84 44 62 64 44 70C20 60 -20 60 -44 70C-64 62 -84 44 -88 0Z',h)
    rr=random.Random(3)
    for i in range(120):
        t,q=rr.uniform(0,6.28),math.sqrt(rr.random());x,y=q*92*math.cos(t),-44+q*104*math.sin(t);z=rr.uniform(11,20);li=max(0,-x/92*.6-(y+44)/104*.6);col=mixc('#120e0c','#5a4a3e',min(1,max(0,li*.8+rr.uniform(-.1,.15))));g+=f'<path d="M{x-z:.0f} {y:.0f}A{z:.0f} {z:.0f} 0 1 1 {x+z*.4:.0f} {y+z*.8:.0f}" fill="none" stroke="{col}" stroke-width="{rr.uniform(5,9):.1f}" stroke-linecap="round"/>'
    return g
def fight():
    b=rast(scene(),1);cv2.imwrite('/tmp/vb/f_bg0.png',b);o=oil(b[...,:3],((22,.42),(12,.44),(6,.52),(3.2,.62)),jit=.9);cv2.imwrite('/tmp/vb/f_bg.png',o)
    g=rast(W(guardfull(),420,600,'-180 -560 420 600'),1.5);v=volume(g,54,(.3,-.62,.62),.42,.9);cv2.imwrite('/tmp/vb/f_foe.png',cutout(v,layers=((11,.42),(6,.5),(3.2,.55),(2,.65)),jit=.8))
    for k in(0,1):
        a=rast(W(arioback(k),640,700,'-230 -190 640 700'),1.4);v=volume(a,120,(.42,-.55,.6),.34,.9);cv2.imwrite(f'/tmp/vb/f_me{k}.png',cutout(v,layers=((22,.42),(11,.46),(5.5,.52),(3,.6)),jit=.9))
if __name__=='__main__':fight()
