import random,math
R=random.Random(7)
def P(pts,f,o=1,x=''): return f'<path d="M'+' L'.join(f'{a:.1f} {b:.1f}' for a,b in pts)+f'Z" fill="{f}" opacity="{o}" {x}/>'
def C(d,f,o=1,x=''): return f'<path d="{d}" fill="{f}" opacity="{o}" {x}/>'
def L(d,s,w,o=1,x=''): return f'<path d="{d}" fill="none" stroke="{s}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" opacity="{o}" {x}/>'
def mixc(a,b,t):
    p=lambda h:[int(h[i:i+2],16) for i in(1,3,5)];A,B=p(a),p(b);return '#'+''.join(f'{int(u+(v-u)*t):02x}' for u,v in zip(A,B))
DEFS='''<defs><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0f2f3c"/><stop offset=".38" stop-color="#256063"/><stop offset=".62" stop-color="#d98a4e"/><stop offset=".8" stop-color="#e8b36a"/></linearGradient>
<radialGradient id="red"><stop offset="0" stop-color="#ff4a32" stop-opacity=".95"/><stop offset=".5" stop-color="#d3261f" stop-opacity=".45"/><stop offset="1" stop-color="#d3261f" stop-opacity="0"/></radialGradient>
<radialGradient id="warm"><stop offset="0" stop-color="#ffd98a" stop-opacity=".95"/><stop offset="1" stop-color="#ff9a3a" stop-opacity="0"/></radialGradient>
<radialGradient id="pur"><stop offset="0" stop-color="#b14bff" stop-opacity=".8"/><stop offset="1" stop-color="#6a1fa8" stop-opacity="0"/></radialGradient>
<linearGradient id="dk" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0d1420" stop-opacity="0"/><stop offset="1" stop-color="#0d1420" stop-opacity=".85"/></linearGradient><filter id="b"><feGaussianBlur stdDeviation="9"/></filter><filter id="b3"><feGaussianBlur stdDeviation="3"/></filter></defs>'''
PAST=['#7fc4ae','#e79a8c','#e8b65c','#79aec4','#d9785a','#cfd3a4','#b5654a','#e6cdb0','#5f9d8f','#d88fa4']
def eye(x,y,r,a='#f3e6cc',b='#1a1016',c='#d3261f'):
    return C(f'M{x-r*1.9} {y}Q{x} {y-r*1.7} {x+r*1.9} {y}Q{x} {y+r*1.7} {x-r*1.9} {y}Z',a)+f'<circle cx="{x}" cy="{y}" r="{r*.82}" fill="{b}"/><circle cx="{x}" cy="{y}" r="{r*.36}" fill="{c}"/>'
def house(x,y,w,h,c,lit=.45):
    s='';d=mixc(c,'#2a1838',.55);li=mixc(c,'#ffe0a8',.35)
    s+=P([(x,y),(x+w,y),(x+w,y+h),(x,y+h)],c)+P([(x+w,y),(x+w+w*.22,y-w*.12),(x+w+w*.22,y+h),(x+w,y+h)],d)+P([(x,y),(x+w*.22,y-w*.12),(x+w*1.22,y-w*.12),(x+w,y)],li)
    for i in range(3): # peeling to brick
        a,b=x+R.random()*w*.7,y+h*(.4+R.random()*.5);q=w*.16;s+=P([(a,b),(a+q*R.uniform(.7,1.3),b-q*.3),(a+q*1.5,b+q*.5),(a+q*.6,b+q*.9),(a-q*.2,b+q*.5)],mixc(c,'#7a3a2c',.6),.8)
    n=max(1,int(w//26));
    for j in range(max(1,int(h//34))):
        for i in range(n):
            wx=x+w*(i+.5)/n-7;wy=y+10+j*32
            if wy+18<y+h: on=R.random()<lit;s+=f'<rect x="{wx-1.5}" y="{wy-1.5}" width="16" height="20" fill="#241628"/><rect x="{wx}" y="{wy}" width="13" height="17" fill="{"#ffc65a" if on else "#33284a"}"/>'+(L(f'M{wx+6.5} {wy}V{wy+17}M{wx} {wy+8}H{wx+13}','#241628',1.6))
    if R.random()<.4:s+=f'<rect x="{x+w*.5}" y="{y-w*.12-18}" width="20" height="18" fill="#3a6f8a"/><rect x="{x+w*.5+13}" y="{y-w*.12-18}" width="7" height="18" fill="#1f4258"/>'
    return s
def palm(x,y,h,f,s=1,l=0):
    o=L(f'M{x} {y}Q{x+l*.3} {y-h*.5} {x+l} {y-h}',f,9*s)
    for a in range(9):
        t=math.radians(-200+a*27.5);q=95*s;ex,ey=x+l+math.cos(t)*q,y-h+math.sin(t)*q*.75+18*s;mx,my=x+l+math.cos(t)*q*.55,y-h+math.sin(t)*q*.75-14*s;o+=C(f'M{x+l} {y-h}Q{mx} {my-9*s} {ex} {ey}Q{mx} {my+15*s} {x+l} {y-h}Z',f)
    return o
def corrupt(paths,k=1):
    o=''
    for w,c in[(46,'#1d0a33'),(40,'#c46bff'),(35,'#2a0d45'),(30,'#ff5ac8'),(25,'#2a0d45'),(20,'#8a3ce0'),(15,'#1d0a33'),(10,'#e6b3ff'),(4.5,'#5a1fa0')]:
        for d in paths:o+=L(d,c,w*k)
    return o
def ario(x,y,s=1,back=True):
    H='#1c1420';sk,li,sh,dp='#a8663f','#e6a76a','#5a2c3c','#38192e'
    g=''
    # shirt
    g+=C('M-250 420C-240 250 -150 200 -70 180L80 180C170 200 250 250 268 420Z','#3f7a78')+C('M60 184C175 200 250 252 268 420H70C96 340 92 250 60 184Z','#1f3f4c')+C('M-250 420C-240 262 -166 216 -100 194C-150 260 -166 340 -160 420Z','#79b5a2')
    g+=C('M-60 176L-14 260L2 420H-52C-70 330 -86 250 -96 192Z','#e6cdb0')+C('M66 178L22 262L6 420H50C74 330 92 250 98 192Z','#8f7480')+L('M-2 262V420','#241628',4)
    # neck
    g+=C('M-56 90L-62 190Q0 262 66 188L60 90Z',sk)+C('M-20 120C10 160 56 130 60 90L66 188Q40 222 6 230C-6 190 -10 160 -20 120Z',sh)
    # head
    g+=C('M-104 -60C-110 -150 -52 -200 10 -200C78 -198 116 -146 110 -62C108 -4 96 50 70 92C48 124 18 138 -8 138C-40 134 -66 108 -84 70C-98 34 -102 -10 -104 -60Z',sk)
    g+=C('M14 -200C78 -198 116 -146 110 -62C108 -4 96 50 70 92C48 124 18 138 -4 138C8 104 6 92 20 74C28 60 14 40 30 22C40 8 24 -8 18 -28C10 -60 34 -90 22 -130Z',sh)
    g+=C('M56 -160C96 -140 114 -100 110 -62C108 -4 96 50 70 92C58 108 46 120 32 128C62 84 78 30 74 -20C72 -70 78 -110 56 -160Z',dp)
    g+=C('M-92 -120C-70 -160 -30 -166 2 -160C-10 -136 -40 -124 -88 -96Z',li)+C('M-98 -26C-74 -34 -46 -26 -36 -6C-46 20 -74 26 -90 16C-96 2 -98 -12 -98 -26Z',li)+C('M-14 -70L-2 -74L2 14L-16 22Z',li)+C('M-46 104C-34 94 -10 94 0 102C-6 118 -34 122 -46 104Z',li)
    # ear
    g+=C('M-106 -48C-130 -58 -134 -20 -118 4C-112 12 -102 10 -98 4Z',sk)+C('M-110 -38C-122 -38 -122 -16 -110 -4Z',sh)
    # sockets brows eyes
    g+=C('M-78 -58C-60 -74 -28 -72 -16 -56C-22 -38 -64 -34 -78 -58Z',sh)+C('M22 -58C38 -74 74 -72 86 -56C76 -36 36 -36 22 -58Z','#260f22')
    g+=C('M-70 -52C-58 -62 -34 -62 -24 -50C-36 -42 -58 -42 -70 -52Z','#f6e8cf')+C('M30 -50C42 -61 66 -61 78 -50C66 -42 42 -42 30 -50Z','#c9a9b8')+'<circle cx="-46" cy="-53" r="8.6" fill="#1a1016"/><circle cx="55" cy="-53" r="8.6" fill="#1a1016"/><circle cx="-49" cy="-56" r="2.6" fill="#fff"/><circle cx="52" cy="-56" r="2.6" fill="#ffd0e8"/>'
    g+=C('M-88 -78C-66 -100 -34 -98 -12 -80C-34 -84 -62 -82 -84 -66Z',H)+C('M16 -80C40 -100 78 -98 94 -74C72 -84 42 -84 20 -70Z',H)
    # nose
    g+=C('M-6 -66C-16 -30 -28 0 -30 18C-20 32 18 34 30 18C24 4 14 -20 14 -62Z',sk)+C('M4 -66C8 -30 22 2 30 18C20 32 2 32 -4 26C10 14 4 -20 0 -66Z',dp)+C('M-14 -40L-6 -44L-4 8L-22 14Z',li)
    # mouth, moustache, stubble
    g+=C('M-60 52C-40 40 44 40 66 54C70 100 40 132 0 134C-40 130 -62 96 -60 52Z','#4a2636',.45)+C('M-46 48C-30 28 -6 30 0 38C8 30 34 28 52 50C30 54 14 50 2 54C-12 50 -28 54 -46 48Z',H)+C('M-30 66C-14 60 16 60 34 68C18 78 -12 80 -30 66Z','#8a3a3a')+L('M-34 64Q2 72 38 66','#1a1016',4)
    # hair: curls
    for a,b,q in[(-92,-126,30),(-78,-166,34),(-44,-196,36),(0,-212,38),(44,-204,36),(82,-174,34),(104,-134,30),(110,-96,22),(-104,-92,20),(-20,-176,30),(26,-178,30),(66,-160,28),(-58,-160,26)]:g+=f'<circle cx="{a}" cy="{b}" r="{q}" fill="{H}"/>'
    for a,b,q in[(-88,-138,15),(-62,-184,17),(-22,-212,17),(-40,-176,11),(16,-222,14)]:g+=L(f'M{a-q} {b+4}A{q} {q} 0 0 1 {a+q*.7} {b-q*.5}','#5f5a6e',7)
    # scarf
    g+=C('M-112 196C-60 238 70 240 118 188L128 226C74 284 -62 286 -124 236Z','#e8b65c')+C('M20 232C70 226 100 210 118 188L128 226C96 262 60 276 16 278Z','#93583a')+C('M-104 236L-134 350L-98 340L-82 366L-62 262Z','#e8b65c')
    # rim of corruption light on the right
    g+=L('M110 -110C120 -60 108 20 78 82','#c46bff',6)+L('M150 206C220 230 256 290 268 420','#c46bff',7)
    # hand + wrench
    w=C('M150 440L196 -120L236 -116L198 440Z','#8b98a0')+C('M176 440L214 -118L236 -116L198 440Z','#4a5564')+C('M166 -112C146 -160 160 -214 206 -232L210 -178L238 -176L250 -230C290 -206 296 -152 262 -110C240 -90 190 -92 166 -112Z','#a9b6ba')+C('M224 -96C240 -96 254 -102 262 -110C296 -152 290 -206 250 -230L242 -190C262 -170 256 -124 224 -96Z','#55606f')
    w+=C('M122 300C118 262 150 236 190 240C226 244 246 262 244 300C240 350 214 372 180 370C146 366 126 340 122 300Z',sk)+C('M200 242C230 246 246 264 244 300C240 350 214 372 184 370C214 330 216 290 200 242Z',dp)+L('M134 286C160 276 196 278 226 290M130 314C160 304 196 306 230 318M136 340C160 332 190 334 220 344',sh,6)+C('M126 290C124 266 144 246 168 242C150 262 146 276 144 288Z',li)
    return f'<g transform="translate({x},{y}) scale({s})">{g}{w}</g>'
def vesna(x,y,s=1):
    sk,li,sh,dp='#8f5a40','#d3986c','#4e2738','#2f1629';g=C('M-260 420C-250 270 -170 214 -80 188H90C180 214 256 270 270 420Z','#8a5a74')+C('M60 190C180 214 256 270 270 420H80C104 340 96 260 60 190Z','#3f2648')+C('M-260 420C-250 280 -190 232 -118 202C-166 270 -176 350 -172 420Z','#c98a96')
    g+=C('M-52 90L-60 196Q0 250 62 194L54 90Z',sk)+C('M-10 120C20 156 52 126 54 90L62 194Q36 224 6 226Z',dp)
    g+=C('M-100 -50C-106 -142 -50 -190 6 -190C72 -188 106 -140 102 -56C100 6 84 62 54 100C34 122 14 130 -8 130C-40 126 -68 100 -84 58C-96 24 -98 -10 -100 -50Z',sk)+C('M10 -190C72 -188 106 -140 102 -56C100 6 84 62 54 100C34 122 14 130 -4 130C10 100 0 84 16 66C26 50 8 34 24 14C32 0 18 -20 14 -40C8 -80 30 -110 10 -190Z',sh)+C('M60 -150C92 -124 104 -90 102 -56C100 6 84 62 54 100C44 112 36 118 26 124C54 80 70 20 68 -30C68 -80 72 -110 60 -150Z',dp)
    g+=C('M-88 -108C-64 -146 -30 -150 0 -146C-14 -124 -50 -112 -84 -86Z',li)+C('M-94 -10C-72 -22 -46 -12 -38 6C-50 30 -76 30 -88 18Z',li)+C('M-14 -60L-2 -64L0 18L-16 26Z',li)+C('M-40 100C-28 90 -8 92 0 98C-8 114 -30 114 -40 100Z',li)
    g+=C('M-76 -46C-60 -62 -28 -60 -16 -44C-24 -26 -64 -24 -76 -46Z',sh)+C('M20 -46C36 -62 70 -60 82 -44C72 -24 34 -26 20 -46Z','#210c1e')+C('M-66 -40C-54 -48 -34 -48 -26 -38C-36 -32 -56 -32 -66 -40Z','#efdcc4')+C('M28 -38C40 -48 62 -48 72 -38C60 -32 40 -32 28 -38Z','#b795a8')+'<circle cx="-45" cy="-40" r="7" fill="#1a1016"/><circle cx="51" cy="-40" r="7" fill="#1a1016"/><circle cx="-47" cy="-42" r="2" fill="#fff"/>'
    g+=C('M-86 -64C-64 -80 -34 -78 -14 -62L-16 -54C-38 -66 -64 -66 -84 -54Z','#cfc8cc')+C('M16 -62C40 -80 74 -76 90 -58L86 -50C66 -64 42 -66 20 -54Z','#8d8294')
    g+=C('M-4 -56C-14 -24 -26 4 -30 24C-18 38 18 40 30 24C22 8 12 -16 12 -54Z',sk)+C('M4 -56C8 -26 22 8 30 24C20 38 2 38 -4 32C10 16 2 -16 0 -56Z',dp)+C('M-14 -34L-6 -38L-6 14L-22 20Z',li)
    g+=L('M-34 62Q-8 52 0 56Q12 52 36 62Q4 70 -34 62','#7a3340',7)+L('M-40 62Q0 68 42 60','#1f0f1c',4)
    for d in['M-80 -96Q-46 -112 -10 -104','M-74 -112Q-44 -128 -12 -120','M-70 -14Q-50 -4 -36 -8','M-54 40Q-62 58 -56 78','M50 38Q60 58 52 80','M-92 -30L-104 -22M-90 -40L-106 -42','M-24 84Q0 80 26 86']:g+=L(d,sh,3.4)
    for a,b,q in[(-90,-108,26),(-70,-150,32),(-30,-180,34),(16,-188,34),(58,-168,32),(88,-128,28),(100,-88,18)]:g+=f'<circle cx="{a}" cy="{b}" r="{q}" fill="#b9b3bd"/>'
    g+=C('M20 -222C80 -214 122 -150 112 -74C100 -110 84 -140 56 -156C44 -170 40 -200 20 -222Z','#6f6580')+f'<circle cx="8" cy="-234" r="40" fill="#cfc9cf"/><path d="M12 -274A40 40 0 0 1 20 -196Q34 -234 12 -274Z" fill="#7a708a"/>'
    for d in['M-94 -112Q-60 -160 -4 -168','M-84 -132Q-50 -182 4 -190','M-22 -246Q6 -264 34 -246','M-60 -150Q-20 -176 26 -172']:g+=L(d,'#f1ecea',5)
    g+=C('M-122 208C-70 250 76 250 124 200L136 250C80 300 -66 304 -136 256Z','#d9785a')+C('M20 246C70 240 104 222 124 200L136 250C104 284 60 296 16 298Z','#6b2f42')
    g+=L('M102 -100C108 -50 96 30 62 92','#c46bff',5)
    return f'<g transform="translate({x},{y}) scale({s})">{g}</g>'
def voice(x,y,s=1):
    g=C('M-280 430C-270 270 -180 214 -80 196H90C190 214 280 270 290 430Z','#c4261e')+C('M50 196C190 214 280 270 290 430H80C106 350 96 270 50 196Z','#6d1020')+C('M-280 430C-270 286 -206 236 -130 208C-180 280 -194 350 -190 430Z','#f0563c')
    g+=C('M-46 196L0 300L52 196Z','#f3e6cc')+C('M-12 214H16L26 330L2 366L-20 330Z','#1a1016')
    for i in range(5): g+=f'<rect x="{-190+i*26}" y="{300+(i%2)*4}" width="20" height="26" fill="{["#e8b65c","#79aec4","#7fc4ae","#e8b65c","#f3e6cc"][i]}"/><circle cx="{-180+i*26}" cy="{340+(i%2)*4}" r="12" fill="#e8b65c"/><circle cx="{-177+i*26}" cy="{342+(i%2)*4}" r="8" fill="#a8702c"/>'
    g+=C('M-30 130H40V210H-30Z','#55606f')+C('M8 130H40V210H8Z','#2a3040')
    g+=C('M-180 -170L150 -178L160 140L-172 146Z','#a4453a')+C('M150 -178L196 -200L206 112L160 140Z','#4a1420')+C('M-180 -170L-134 -196L196 -200L150 -178Z','#e87a5a')+C('M-158 -148L130 -154L138 118L-150 122Z','#2a1020')
    g+='<circle cx="-34" cy="-22" r="106" fill="#5a1a24"/>'+''.join(f'<circle cx="-34" cy="-22" r="{q}" fill="none" stroke="#d3462f" stroke-width="5"/>' for q in(98,82,66))+eye(-34,-22,44)
    g+=''.join(f'<rect x="{88}" y="{-130+i*20}" width="34" height="9" fill="{"#ffc65a" if i<5 else "#7a2a2c"}"/>' for i in range(8))+f'<circle cx="104" cy="64" r="20" fill="#e8b65c"/><path d="M104 64L116 50" stroke="#1a1016" stroke-width="5"/>'
    g+=L('M-120 -186L-190 -300M120 -192L200 -290','#3a2430',9)+'<circle cx="-190" cy="-300" r="13" fill="#ff4a32"/><circle cx="200" cy="-290" r="13" fill="#ff4a32"/>'
    # it leaks
    g+=''.join(corrupt([d],w/24) for d,w in[('M-110 122C-116 170 -100 190 -112 240',13),('M-34 20C-30 80 -44 120 -30 180C-22 220 -40 250 -36 290',16),('M60 120C66 160 52 180 62 226',12),('M124 118C130 150 120 170 126 196',9)])
    return f'<g transform="translate({x},{y}) scale({s})">{g}</g>'
def keyart():
    W,H=1600,900;s=DEFS+f'<rect width="{W}" height="{H}" fill="url(#sky)"/>'
    for i in range(9):y=70+i*52;a=R.uniform(-200,900);s+=C(f'M{a} {y}Q{a+300} {y-34} {a+760} {y+6}Q{a+340} {y+30} {a} {y}Z','#e8a070' if i>3 else '#2f7072',.35)
    s+='<ellipse cx="620" cy="210" rx="640" ry="330" fill="url(#red)" opacity=".75"/>'
    s+=C('M0 560Q300 380 620 350Q1000 380 1300 480T1600 540V900H0Z','#1f3b46')
    # the palace: stacked concrete rings on the hill, horns, one eye
    for i,(w,y,h) in enumerate([(560,330,74),(470,268,66),(380,212,60),(280,162,54)]):
        x=620-w/2;c=['#5d4350','#6a4a55','#77505a','#845860'][i];s+=P([(x,y),(x+w,y),(x+w+18,y+h),(x-18,y+h)],c)+P([(x+w*.62,y),(x+w,y),(x+w+18,y+h),(x+w*.66,y+h)],mixc(c,'#1a0f22',.55))+P([(x-10,y),(x+w+10,y),(x+w+10,y+8),(x-10,y+8)],'#c08a78')
        for k in range(int(w//30)):s+=f'<rect x="{x+12+k*30}" y="{y+22}" width="15" height="{h-32}" fill="{"#ff6a3c" if R.random()<.5 else "#2a1626"}"/>'
    s+=P([(560,162),(680,162),(672,60),(568,60)],'#8f2620')+P([(630,162),(680,162),(672,60),(632,60)],'#561420')+eye(620,108,25)+L('M620 60V8M600 24H640','#2a1626',5)+f'<circle cx="620" cy="8" r="7" fill="#ff4a32"/>'
    for q in(-1,1):s+=P([(620+q*140,150),(620+q*196,122),(620+q*196,186),(620+q*140,164)],'#c98a3c')+P([(620+q*186,126),(620+q*200,118),(620+q*200,190),(620+q*186,182)],'#7a4a24')
    for q in(-190,-95,95,190):s+=P([(620+q-16,268),(620+q+16,268),(620+q+16,380),(620+q,364),(620+q-16,380)],'#d3261f')
    # the barrio
    rows=[(420,26,46),(470,36,56),(530,48,70),(600,64,88),(690,84,120)]
    for y,w,h in rows:
        x=-20+R.random()*20
        while x<1640:
            yy=y+R.uniform(-16,16)+abs(x-620)*.045;ww=w*R.uniform(.8,1.35);s+=house(x,yy,ww,h*R.uniform(1,1.5)+60,R.choice(PAST));x+=ww*R.uniform(1.0,1.22)
        s+=f'<rect x="0" y="{y+40}" width="1600" height="{h+90}" fill="url(#dk)" opacity=".22"/>'
    s+=corrupt(['M600 380C560 450 660 500 610 570C570 640 680 680 640 780C620 830 660 870 650 900','M640 380C720 430 700 480 780 530C840 580 800 650 880 720C920 770 900 840 930 900','M580 384C500 420 520 480 440 520C380 560 420 640 340 690','M780 530C860 540 900 580 960 570'],1)
    s+='<ellipse cx="640" cy="640" rx="380" ry="260" fill="url(#pur)" opacity=".4"/>'
    for i in range(7):a=R.uniform(280,620);s+=L(f'M{-20} {a}Q{800} {a+R.uniform(60,150)} 1620 {a+R.uniform(-60,60)}','#1a1220',2.4,.8)
    for x,y,h,z,l in[(1010,690,190,1.0,30),(560,760,130,.8,-16)]:s+=palm(x,y,h,'#17302f',z,l)
    s+=f'<rect width="{W}" height="{H}" fill="url(#dk)" opacity=".5"/>'
    # wall on the left: peeling pink, the government's poster, somebody's answer
    s+=P([(0,120),(330,176),(330,900),(0,900)],'#dd8b80')+P([(330,176),(372,166),(372,900),(330,900)],'#5a2f48')
    for i in range(22):a,b,q=R.uniform(-10,310),R.uniform(170,880),R.uniform(14,46);s+=P([(a+q*math.cos(t)*R.uniform(.6,1.3),b+q*math.sin(t)*R.uniform(.5,1.1)) for t in[k*.9 for k in range(7)]],R.choice(['#7fc4ae','#b5654a','#e6cdb0','#8a4a44']),.9)
    s+=P([(0,760),(330,790),(330,900),(0,900)],'#3f6f58',.6)
    s+=f'<g transform="translate(48,250) skewY(8)"><rect width="230" height="320" fill="#d3261f"/><rect x="12" y="12" width="206" height="296" fill="none" stroke="#f3e6cc" stroke-width="5"/>'+eye(115,120,48)+'<text x="115" y="232" font-family="Anton" font-size="40" fill="#f3e6cc" text-anchor="middle">NO PASA</text><text x="115" y="278" font-family="Anton" font-size="44" fill="#f3e6cc" text-anchor="middle">NADA</text></g>'
    s+=P([(214,560),(278,570),(278,612),(250,598)],'#dd8b80')+f'<g transform="translate(26,690) skewY(8) rotate(-4)"><text font-family="Anton" font-size="82" fill="#16323a" textLength="270">BASTA</text></g>'
    s+=L('M46 708L42 760M150 716L152 772M250 720L248 762','#16323a',6)
    # people with candles
    for x,z in[(420,1),(500,.86),(566,1.06),(660,.92),(742,1),(820,.84)]:
        s+=f'<g transform="translate({x},{900}) scale({z*1.15})">'+C('M-34 0C-36 -70 -22 -98 0 -100C22 -98 36 -70 34 0Z','#241a30')+'<circle cx="0" cy="-116" r="20" fill="#2f2038"/><circle cx="14" cy="-62" r="46" fill="url(#warm)" opacity=".8"/><rect x="10" y="-62" width="8" height="20" fill="#f3e6cc"/><path d="M14 -80Q22 -68 14 -62Q6 -68 14 -80Z" fill="#ffd24a"/>'+L('M-14 -124A20 20 0 0 1 10 -134','#e8a060',4)+'</g>'
    s+=ario(1230,470,1.25)
    for d in['M1600 900C1500 800 1420 830 1360 900Z','M1600 760C1520 740 1470 790 1450 860C1520 830 1570 830 1600 850Z','M0 900C60 800 150 820 210 900Z']:s+=C(d,'#0f2a26')
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">{s}</svg>'
def port(f,bg,a='#e8b65c'):
    s=DEFS+f'<rect width="600" height="720" fill="{bg}"/>'
    for i in range(10):s+=C(f'M{R.uniform(-60,300)} {i*78}Q300 {i*78-40} {R.uniform(400,660)} {i*78+20}Q300 {i*78+60} 0 {i*78+30}Z',mixc(bg,a,.35),.5)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 720" width="600" height="720">{s}{f}</svg>'
def man(x,y,coat,hair='#1c1420',sk='#a8663f',arm=''):
    d=mixc(coat,'#1a0f28',.5);return f'<g transform="translate({x},{y})"><ellipse cx="4" cy="4" rx="26" ry="9" fill="#170d1e" opacity=".5"/>'+C('M-12 0V-22H-2V0ZM2 0V-22H12V0Z','#2a2038')+C('M-20 -14C-22 -46 -14 -58 0 -58C14 -58 22 -46 20 -14Z',coat)+C('M4 -58C16 -56 22 -44 20 -14H6C10 -30 10 -46 4 -58Z',d)+arm+f'<circle cx="0" cy="-72" r="17" fill="{sk}"/>'+C('M-18 -72C-20 -94 18 -96 18 -72C12 -82 -10 -82 -18 -72Z',hair)+C('M4 -56C12 -58 17 -66 17 -74C14 -62 10 -60 4 -56Z','#5a2c3c')+'<circle cx="-6" cy="-70" r="2.4" fill="#1a1016"/><circle cx="6" cy="-70" r="2.4" fill="#1a1016"/></g>'
def street():
    W,H=1600,900;s=DEFS+f'<rect width="{W}" height="{H}" fill="#4d5560"/>'
    for j in range(20):
        for i in range(24):x,y=i*70+(j%2)*35-20,300+j*34;s+=f'<rect x="{x+R.uniform(0,2)}" y="{y}" width="66" height="31" rx="5" fill="{R.choice(["#6a6f72","#626769","#757876","#5a6068"])}"/>'
    # painted crossing, worn
    cs=['#d3261f','#e8b65c','#2f8a86','#16323a','#79aec4']
    for i in range(46):
        if R.random()<.9:s+=P([(560+i*11,520),(568+i*11,520),(520+i*11,760),(512+i*11,760)],cs[i%5],R.uniform(.55,.95))
    x=-30
    for w,h,c in[(260,300,'#7fc4ae'),(230,250,'#e79a8c'),(300,330,'#e8b65c'),(210,270,'#79aec4'),(280,300,'#d9785a'),(240,260,'#cfd3a4'),(260,310,'#d88fa4')]:
        y=330-h;s+=P([(x,y-30),(x+w,y-30),(x+w,330),(x,330)],c)+P([(x,y-30),(x+w,y-30),(x+w,y+24),(x,y+24)],mixc(c,'#7a3028',.55))
        for k in range(int(w//18)):s+=L(f'M{x+k*18+8} {y-30}V{y+22}',mixc(c,'#3a1420',.7),3)
        for i in range(9):a,b,q=x+R.uniform(0,w-30),R.uniform(y+40,310),R.uniform(10,28);s+=P([(a+q*math.cos(t)*R.uniform(.6,1.3)+q,b+q*math.sin(t)*R.uniform(.5,1.1)) for t in[k*.9 for k in range(7)]],mixc(c,R.choice(['#7a3a2c','#f3e6cc','#2f5a4a']),.6),.9)
        for q in(.16,.66):
            on=R.random()<.6;a=x+w*q;s+=f'<rect x="{a-5}" y="{y+56}" width="58" height="74" fill="#241628"/><rect x="{a}" y="{y+61}" width="48" height="64" fill="{"#ffc65a" if on else "#33284a"}"/>'+L(f'M{a+12} {y+61}V{y+125}M{a+24} {y+61}V{y+125}M{a+36} {y+61}V{y+125}','#241628',3)
        s+=f'<rect x="{x+w*.4}" y="232" width="56" height="98" fill="#241628"/><rect x="{x+w*.4+5}" y="237" width="46" height="93" fill="{R.choice(["#2f6a6a","#8a3a3a","#4a3a6a"])}"/>'
        s+=P([(x+w-8,y-30),(x+w,y-30),(x+w,330),(x+w-8,330)],'#2a1838',.6);x+=w
    s+='<rect y="326" width="1600" height="26" fill="#8f8a80"/><rect y="350" width="1600" height="10" fill="#33303c"/>'
    for a,b in[(236,196),(742,180),(1240,190)]:s+=f'<g transform="translate({a},{b})"><rect width="74" height="102" fill="#d3261f"/><rect x="5" y="5" width="64" height="92" fill="none" stroke="#f3e6cc" stroke-width="2.5"/>'+eye(37,38,15)+'<rect x="13" y="68" width="48" height="8" fill="#f3e6cc"/><rect x="19" y="81" width="36" height="7" fill="#f3e6cc"/></g>'
    s+='<text x="960" y="300" font-family="Anton" font-size="50" fill="#16323a" transform="rotate(-4 960 300)">BASTA</text>'
    s+='<rect y="800" width="1600" height="100" fill="#2f4f42"/>'+''.join(C(f'M{i*62-20} 900C{i*62-40} {800-R.uniform(0,60)} {i*62+10} {770-R.uniform(0,40)} {i*62+30} 900Z',R.choice(['#1f4a3c','#2f6a50','#3f8060'])) for i in range(28))
    s+=corrupt(['M1600 420C1500 440 1480 520 1380 520C1300 520 1290 600 1200 600C1130 600 1120 680 1050 700','M1380 520C1400 620 1330 660 1360 780','M1200 600C1210 560 1150 540 1140 500'],.9)+'<ellipse cx="1360" cy="560" rx="330" ry="190" fill="url(#pur)" opacity=".45"/>'
    for x,y in[(150,520),(860,420)]:s+=f'<circle cx="{x}" cy="{y}" r="170" fill="url(#warm)" opacity=".55"/><rect x="{x-24}" y="{y-10}" width="48" height="52" fill="#5a5060"/><rect x="{x+4}" y="{y-10}" width="20" height="52" fill="#2f2838"/>'+C(f'M{x-20} {y-10}Q{x-24} {y-46} {x-2} {y-72}Q{x+6} {y-44} {x+20} {y-52}Q{x+26} {y-24} {x+20} {y-10}Z','#ff8a2e')+C(f'M{x-8} {y-10}Q{x-10} {y-30} {x+2} {y-44}Q{x+12} {y-26} {x+8} {y-10}Z','#ffe08a')
    for a in[(80,610,'#d9785a','#b9b3bd'),(230,590,'#8a5a74'),(300,430,'#e8b65c'),(350,440,'#79aec4','#5a2f2a'),(400,432,'#5f9d8f'),(930,500,'#d88fa4')]:s+=man(*a)
    s+=man(700,660,'#3f7a78',arm=L('M22 -30L52 -86','#a9b6ba',9)+'<circle cx="55" cy="-92" r="13" fill="#a9b6ba"/><circle cx="58" cy="-97" r="7" fill="#626769"/>'+C('M-20 -56Q0 -44 20 -56L20 -46Q0 -36 -20 -46Z','#e8b65c'))
    # a palace guard: red, helmet with the eye
    g='<g transform="translate(1130,470) scale(1.35)"><ellipse cx="4" cy="4" rx="30" ry="10" fill="#170d1e" opacity=".5"/>'+C('M-26 -10C-28 -50 -18 -64 0 -64C18 -64 28 -50 26 -10Z','#c4261e')+C('M6 -64C20 -60 28 -48 26 -10H10Z','#6d1020')+C('M-24 -62V-100Q0 -118 24 -100V-62Q0 -50 -24 -62Z','#8f2620')+C('M6 -110Q18 -108 24 -100V-62Q16 -57 8 -56Z','#4a1420')+eye(0,-82,9)+L('M34 10V-120','#2a1626',7)+C('M26 -120L34 -150L42 -120Z','#a9b6ba')+'</g>';s+=g
    for i in range(5):a=60+i*36;s+=L(f'M-10 {a}Q800 {a+R.uniform(50,120)} 1620 {a+R.uniform(-40,40)}','#17101e',3,.85)
    s+=palm(1500,860,300,'#143028',1.5,-40)+palm(40,900,230,'#143028',1.4,30)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">{s}</svg>'
open('key.svg','w').write(keyart());open('street.svg','w').write(street());open('p_ario.svg','w').write(port(ario(280,330,1.02),'#1f4a4c'));open('p_vesna.svg','w').write(port(vesna(300,330,1.08),'#5a3448'));open('p_voice.svg','w').write(port(voice(296,360,.95),'#e8b65c','#f3e6cc'))
