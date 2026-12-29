import json,sys,re,os
from figs import *
from multiprocessing import Pool
FN={}
def lett(t,x,y,size,f,font='permanent-marker-latin-400-normal.woff2',mid=1,sk=0):
    from fontTools.ttLib import TTFont;from fontTools.pens.svgPathPen import SVGPathPen
    if font not in FN:F=TTFont(font);FN[font]=(F.getBestCmap(),F.getGlyphSet(),F['head'].unitsPerEm)
    CM,GS,UP=FN[font];z=size/UP;adv=[GS[CM[ord(c)]].width*z for c in t];X=x-(sum(adv)/2 if mid else 0);o=''
    for c,a in zip(t,adv):p=SVGPathPen(GS);GS[CM[ord(c)]].draw(p);o+=f'<path transform="translate({X:.1f},{y}) scale({z:.4f},{-z:.4f})" d="{p.getCommands()}" fill="{f}"/>';X+=a
    return o
AN='anton-latin-400-normal.woff2'
FA=json.loads(re.search(r'const FLA=(\{.*\});\n',open('flatart_full.js').read())[1])
OUT='/tmp/pic';os.makedirs(OUT,exist_ok=True)
sv=lambda n,i:cv2.imwrite(f'{OUT}/{n}.png',i)
def job(j):
    global rng
    import paint;paint.rng=np.random.default_rng(abs(hash(j))%9999);k=j.split(':')
    if k[0]=='street':
        n=int(k[1]);a=rast(FA['street'],1,'st')[...,:]
        x0=n*1850-60;x0=max(0,x0);im=a[:,x0:min(3700,x0+1970)];g=im[...,:3].astype(np.float32);al=im[...,3]
        h,w=al.shape;g*=(.82+.36*noise(h,w,220,4))[...,None]*(.9+.2*noise(h,w,26,3))[...,None];sh=np.ones((h,w),np.float32);sh[446:560]*=np.linspace(.62,1,114)[:,None];sh[150:330]*=1;g*=sh[...,None]
        i2=np.dstack([np.clip(g,0,255).astype(np.uint8),al]);o=cutout(i2,layers=((17,.42),(9,.45),(5,.52),(3,.6)),jit=.9);sv(f'street{n}',o)
    elif k[0]=='far':
        a=rast(FA['far'],1,'fa')[...,:3].astype(np.float32);h,w=a.shape[:2];y=np.linspace(0,1,h)[:,None];a*=(1-.0*y)[...,None];f=np.clip((y-.25)*1.1,0,.32)*np.ones((h,w));a=a*(1-f[...,None])+np.array([70,78,76])*f[...,None];sv('far',oil(np.clip(a,0,255).astype(np.uint8),((15,.42),(8,.46),(4.5,.52),(2.6,.62)),jit=.9))
    elif k[0]=='bust':
        g=FA['b_'+k[1]];a=rast(g,1.15,'b'+k[1]);v=volume(a,78,(-.5,-.5,.7),.46,.8)
        h,w=v.shape[:2];y=np.linspace(1.08,.62,h)[:,None,None];v=np.dstack([np.clip(v[...,:3]*y,0,255).astype(np.uint8),v[...,3]]);sv('b_'+k[1],cutout(v,layers=((22,.42),(11,.46),(5.5,.52),(3,.6),(1.9,.7)),jit=1.1))
    elif k[0]=='end':sv('end',oil(rast(FA['end'],1.1,'en')[...,:3],((26,.42),(13,.46),(6,.52),(3.2,.6),(2,.7))))
    elif k[0]=='fig': # n:dir:frame
        n,d,fr=k[1],k[2],k[3];vb=(-46,-196,104,206) if n!='ario' else (-74,-262,170,272)
        if fr[0]=='s':sw=[-.6,2.6,1.95,1.45][int(fr[1])];g=person(n,'r',None,1,sw)
        else:g=person(n,d,None if fr=='i' else int(fr)*math.pi/4,n=='ario')
        sv(f'f_{n}_{d}_{fr}',paintfig(g,vb,1.7))
    elif k[0]=='guard':
        z=.44
        if k[1]=='stand':g=f'<g transform="scale({z})">{guardfull()}</g>'
        else:
            gg=guardfull(0,0);i=gg.index('<path d="M-64 -350');g=f'<g transform="translate(0,46) scale({z})">'+C('M-60 -190L-96 -118L-92 -104H-30L-10 -170Z','#26221f')+C('M60 -190L96 -118L92 -104H30L10 -170Z','#1a1715')+C('M-96 -124H-52L-50 -104H-104ZM96 -124H52L50 -104H104Z','#100e0d')+'<g transform="translate(0,-10)"><clipPath id="c"><rect x="-140" y="-560" width="280" height="378"/></clipPath><g clip-path="url(#c)">'+gg[i:]+'</g></g></g>'+f'<g transform="translate(-98,-10) rotate(96) scale({z})">'+C('M-9 -16L-10 -222L0 -254L10 -222L9 -16Z','#a9adaa')+C('M-34 -20H34V-9H-34Z','#8d7a4a')+C('M-6 -10H6V36H-6Z','#3a2620')+'</g>'
        sv('g_'+k[1],paintfig(g,(-110,-240,220,250),1.7,20))
    elif k[0]=='prop':
        n=k[1]
        if n in('flame0','flame1','flame2','flame3','flame4','flame5'):
            t=int(n[-1])*2*math.pi/6;f=lambda q,c,o:C(f'M{-23*q:.0f} 0Q{-30*q+math.sin(t+o)*8*q:.0f} {-50*q:.0f} {-4*q+math.sin(t+o)*9*q:.0f} {-(84+math.sin(t+o*2)*12)*q:.0f}Q{6*q:.0f} {-50*q:.0f} {17*q+math.sin(t*1+o)*5*q:.0f} {-62*q:.0f}Q{32*q:.0f} {-24*q:.0f} {23*q:.0f} 0Z',c);a=rast(W(f(1,'#d8501e',0)+f(.72,'#f08a2a',1.4)+f(.42,'#ffd88a',2.6),110,110,'-55 -106 110 110'),1.7,'fl');sv(n,cutout(a,layers=((8,.45),(4.5,.5),(2.4,.6)),jit=1));return
        if n=='barrel':g,vb,R_=C('M-28 -52H28V2H-28Z','#5d5048')+C('M5 -52H28V2H5Z','#2e2723')+C('M-31 -57H31V-48H-31Z','#77685a')+C('M-18 -32h9v13h-9ZM-2 -32h9v13h-9ZM12 -14h8v9h-8Z','#ffae4a')+L('M-28 -20H28','#3a302a',3),(-40,-64,80,72),16
        if n=='table':
            g=C('M-100 -20h12v50h-12ZM88 -20h12v50h-12Z','#3e362c')+C('M-112 -46H112V6H-112Z','#8f2620')+C('M20 -46H112V6H20Z','#5c1916')+C('M-116 -58H116V-44H-116Z','#97886c')+C('M-52 -60L-2 -64L48 -60L42 -70L-2 -73L-46 -70Z','#cfc4a8')+L('M-38 -65H-10M8 -66H36M-36 -68H-12','#6b5c80',1.4)+''.join(f'<ellipse cx="{-88+q*17}" cy="{-66-(9 if q==1 else 0)}" rx="14" ry="8" fill="{"#a87a48" if q%2 else "#8f6236"}"/>' for q in(0,2,1))+C('M72 -78h24v20h-24Z','#1d1916')+C('M75 -81h18v7h-18Z','#7a3fb4');vb,R_=(-124,-94,248,128),14
        if n=='pole':g,vb,R_=C('M-9 -300H9V0H-9Z','#4a433a')+C('M1 -300H9V0H1Z','#211d19')+C('M-20 -8H20V4H-20Z','#2c2823'),(-26,-306,52,314),8
        if n in('hornon','hornoff'):g=C('M-8 -12L-76 -46V44L-8 12Z','#97845a')+C('M8 -12L76 -46V44L8 12Z','#5a4b32')+'<ellipse cx="-76" cy="-1" rx="12" ry="45" fill="#3a2c1a"/><ellipse cx="76" cy="-1" rx="12" ry="45" fill="#251c12"/>'+C('M-20 -26H20V26H-20Z','#7c1d1a')+(eye(0,0,15,c='#ff3a24') if n=='hornon' else C('M-16 0Q0 -4 16 0Q0 5 -16 0Z','#b8ac92'));vb,R_=(-94,-54,188,106),20
        if n[:3]=='win':g=f'<rect width="52" height="68" fill="{["#c98f3e","#d9a655","#b89a5c"][int(n[3])]}"/>'+['',C('M0 0H20Q14 34 18 68H0Z','#9a5a34')+C('M52 0H36Q42 34 38 68H52Z','#7c4628'),'<circle cx="30" cy="38" r="9" fill="#3a2418"/>'+C('M14 68Q14 48 30 47Q46 48 46 68Z','#3a2418')][int(n[3])]+'<ellipse cx="22" cy="22" rx="20" ry="22" fill="#ffe3a0" opacity=".6"/>'+L('M13 0V68M26 0V68M39 0V68M0 34H52','#1c1814',4);a=rast(W(g,52,68),1.7,'w'+n);sv(n,np.dstack([oil(a[...,:3],((7,.45),(3.6,.5),(2,.6))),a[...,3]]));return
        sv(n,paintfig(g,vb,1.7,R_))
    elif k[0]=='sign':
        T=[('NO','BREAD'),('NO','LIGHT'),('NO','WATER'),('NO','GAS')];n=int(k[1]);c=['#8f7650','#a39a84','#86693f','#9a917c'][n];g=f'<g transform="rotate({[-3,2.5,-1.5,4][n]} 60 45)">'+P([(8,10),(112,7),(114,82),(6,85)],c)+P([(8,10),(112,7),(112,14),(8,17)],mixc(c,'#ffffff',.15))+lett(*(T[n][0],60,42,27,'#1a1512'))+lett(T[n][1],60,74,25 if len(T[n][1])>4 else 32,'#1a1512')+'</g>';a=rast(W(g,120,92),2.2,'sg'+k[1]);sv('sign'+k[1],cutout(a,layers=((8,.45),(4,.5),(2.2,.6),(1.5,.7)),jit=.7))
    elif k[0]=='basta':
        g=lett('ENOUGH',74,70,34,'#b8ac90')+L('M24 72V104M66 72V122M104 72V98','#b8ac90',3.4);sv('basta',cutout(rast(W(g,148,130),2,'ba'),layers=((6,.5),(3,.55),(1.8,.65)),jit=1))
    elif k[0]=='coast': # the government's things stay flat and clean on purpose
        g='<rect width="120" height="164" fill="#b3271c"/><rect x="6" y="6" width="108" height="152" fill="none" stroke="#ece0c4" stroke-width="3"/>'+eye(60,52,24,a='#ece0c4',c='#b3271c')+lett('THE COAST',60,113,31,'#ece0c4',AN)+lett('IS LOVELY',60,148,37,'#ece0c4',AN);sv('coast',rast(W(g,120,164),2,'pt'))
    elif k[0]=='poster':
        g='<rect width="120" height="164" fill="#b3271c"/><rect x="6" y="6" width="108" height="152" fill="none" stroke="#ece0c4" stroke-width="3"/>'+eye(60,56,25,a='#ece0c4',c='#b3271c')+lett('ALL IS',60,118,34,'#ece0c4',AN)+lett('WELL',60,149,34,'#ece0c4',AN);sv('poster',rast(W(g,120,164),2,'ps'))
        g='<rect width="120" height="164" fill="#b3271c"/><rect x="6" y="6" width="108" height="152" fill="none" stroke="#ece0c4" stroke-width="3"/>'+C('M34 34Q30 14 18 12Q22 40 36 50ZM86 34Q90 14 102 12Q98 40 84 50Z','#ece0c4')+C('M32 44Q60 22 88 44Q92 78 60 94Q28 78 32 44Z','#ece0c4')+C('M42 54L56 62L42 66ZM78 54L64 62L78 66Z','#b3271c')+C('M44 76Q60 84 76 76L72 84L66 80L60 86L54 80L48 84Z','#b3271c')+lett('DEVILS TAKE',60,118,20,'#ece0c4',AN)+lett('CHILDREN',60,146,25,'#ece0c4',AN);sv('poster2',rast(W(g,120,164),2,'pd'))
    elif k[0]=='fight':fight()
J=['fight','street:0','street:1','far','end','basta','coast','poster']+['bust:'+b for b in('vesna','button','guard','line','clerk','ario','ink')]+[f'sign:{i}' for i in range(4)]+['prop:'+p for p in['barrel','table','pole','hornon','hornoff','win0','win1','win2']+[f'flame{i}' for i in range(6)]]+['guard:stand','guard:sit']
J+=[f'fig:ario:{d}:{f}' for d in'rdu' for f in['i']+list('01234567')]+[f'fig:ario:r:s{i}' for i in range(4)]+[f'fig:{n}:{d}:i' for n in('vesna','button','w1') for d in'rdu']+[f'fig:{n}:r:i' for n in('w2','w3','w4','w5')]+['fig:clerk:d:i']
if __name__=='__main__':
    a=sys.argv[1:];j=[q for q in J if not a or any(q.startswith(z) for z in a)]
    with Pool(2) as p:p.map(job,j,chunksize=1)
