# the people on the street: real proportions, small, painted. Feet at (0,0), about 172 tall
from fight import *
def rot(x,y,a,l):return x+math.sin(a)*l,y+math.cos(a)*l
def limb(p,w,c):return ''.join(L(f'M{a[0]:.1f} {a[1]:.1f}L{b[0]:.1f} {b[1]:.1f}',c,w-i*1.4) for i,(a,b) in enumerate(zip(p,p[1:])))
SP=dict(ario=dict(c='#4a7068',d='#22363a',l='#6f9686',p='#3a352e',s='#8a5634',h='curl',scarf='#b08a44',len=62),
 vesna=dict(c='#6e545c',d='#3a2c34',l='#92747a',p='#2f2a2c',s='#7f523a',h='bun',hc='#b9b4aa',scarf='#a86c4e',len=34,sk=1,stoop=5),
 button=dict(c='#b8924a',d='#6b4f28',l='#d8b46c',p='#3a3a3c',s='#94603c',h='hat',hc='#2f7a70',len=66,big=1.26),
 w1=dict(c='#8a5c46',d='#4a302a',l='#ad7c60',p='#2f2a2c',s='#7f523a',h='bun',hc='#1d1714',scarf='#6e8288',len=44,sk=1,ink=1,bag='#6d6a5c'),
 w2=dict(c='#4f6068',d='#2a343a',l='#71848c',p='#33302c',s='#94603c',h='cap',hc='#3a3a38',len=56,ink=1),
 w3=dict(c='#77745c',d='#403e32',l='#97947a',p='#2a2624',s='#5e3a26',h='shawl',hc='#5a4a50',len=38,sk=1,ink=1,stoop=6),
 w4=dict(c='#6a4c50',d='#382629',l='#8a686c',p='#2f2a2c',s='#a06c46',h='shawl',hc='#8a8478',len=40,sk=1,ink=1,bag='#4a5a52'),
 w5=dict(c='#475a50',d='#26322d',l='#687c70',p='#2f2c28',s='#74482e',h='short',hc='#1a1512',len=54,ink=1),
 clerk=dict(c='#71736a',d='#3d3e38',l='#94968a',p='#33332f',s='#a87c5a',h='bun',hc='#aaa598',len=40,sk=1,ink=2,glass=1,scarf='#b4a88c'))
def hair(q,k,dr):
    h=q.get('h');c=q.get('hc','#17120f');d=mixc(c,'#0a0808',.5);l=mixc(c,'#d8ccb0',.22);o=''
    if h=='curl':
        rr=random.Random(5)
        for i in range(26):
            a=rr.uniform(-3.4,.3) if dr!='u' else rr.uniform(-3.6,.5);r=rr.uniform(.6,1.05);x,y=11.5*r*math.cos(a),-159+13*r*math.sin(a)-1;x-=2 if dr=='r' else 0
            if dr!='u' and y>-160 and abs(x)<8:continue
            o+=f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{rr.uniform(2.6,4.4):.1f}" fill="{mixc("#120e0c","#4a3e34",max(0,-x/16+.15))}"/>'
        if dr=='u':o=f'<ellipse cx="0" cy="-159" rx="11.6" ry="13.6" fill="#17120f"/>'+o
        return o
    if h=='hat':return C('M-14 -159Q-15 -180 0 -181Q15 -180 14 -159L18 -156Q0 -163 -18 -156Z',c)+C('M3 -181Q15 -180 14 -159L18 -156L6 -159Z',d)+''.join(f'<circle cx="{a}" cy="{b}" r="2.4" fill="{e}"/>' for a,b,e in((-7,-168,'#b03a2c'),(0,-173,'#d8b46c'),(7,-168,'#d9d0b8')))
    if h=='shawl':
        o=C('M-14 -146Q-18 -176 0 -177Q18 -176 14 -146L20 -132Q0 -122 -20 -132Z',c)+C('M4 -177Q18 -176 14 -146L20 -132Q10 -126 4 -126Z',d)
        return o if dr=='u' else o+(f'<ellipse cx="{4 if dr=="r" else 0}" cy="-157" rx="{8 if dr=="r" else 9}" ry="11.5" fill="{q["s"]}"/>')
    top=C('M-12.5 -156Q-14 -176 0 -176Q14 -176 12.5 -156Q9 -168 0 -168Q-9 -168 -12.5 -156Z',c)+C('M2 -176Q14 -176 12.5 -156Q9 -168 2 -168Z',d)
    if dr=='r':top=C('M-13 -150Q-16 -176 0 -176Q11 -176 12 -165Q4 -168 0 -164Q-2 -154 -5 -147Z',c)
    if dr=='u':top=f'<ellipse cx="0" cy="-160" rx="12.6" ry="15" fill="{c}"/>'+C('M2 -175Q14 -174 12.6 -156Q10 -146 2 -145Z',d)
    if h=='bun':top+=f'<circle cx="{-9 if dr=="r" else 0}" cy="{-172 if dr!="r" else -167}" r="6.4" fill="{l}"/>'
    if h=='cap':top+=C('M-13 -162Q-13 -178 0 -178Q13 -178 13 -162Z',c)+(C('M8 -165L20 -162L10 -160Z',d) if dr=='r' else '')
    return top
def person(n,dr,ph=None,tool=0,sw=None):
    q=SP[n];s='';mv=ph is not None;ph=ph or 0;A,B,D,K,PC=q['c'],q['d'],q['l'],q['s'],q['p'];hem=-q['len'];sk=q.get('sk');bob=-abs(math.cos(ph))*2.4 if mv else 0;st=q.get('stoop',0);BT='#1a1614'
    hand1=hand2=K
    if q.get('ink'):hand2='#7a3fb4'
    if q.get("ink")==2:hand1='#7a3fb4'
    wr=lambda x,y,r:f'<g transform="translate({x:.1f},{y:.1f}) rotate({r}) scale(.23)">'+C('M-13 60L-12 -240H13L15 60Z','#8a8f8a')+C('M2 60V-240H13L15 60Z','#454a47')+C('M-14 -226C-46 -246 -52 -298 -24 -326L-18 -278L16 -276L24 -326C52 -300 48 -246 14 -226Z','#a2a7a0')+C('M4 -226H14C48 -246 52 -300 24 -326L16 -276L4 -277Z','#50554f')+'</g>'
    if dr=='r':
        S=math.sin(ph)*.52 if mv else 0
        def leg(a,c,lift):
            hx_,hy=0,-86;k=rot(hx_,hy,a,42);kn=max(0,-math.cos(ph+lift))*.85 if mv else 0;f=rot(*k,a-kn,42);return limb([(hx_,hy),k,f],15,c)+C(f'M{f[0]-6:.1f} {f[1]-6:.1f}H{f[0]+4:.1f}L{f[0]+14:.1f} {f[1]+1:.1f}V{f[1]+4:.1f}H{f[0]-7:.1f}Z',BT)
        def arm(a,c,h):e=rot(-1,-136,a,27);w=rot(*e,a+(.35 if mv else .12),25);return limb([(-1,-136),e,w],11,c)+f'<circle cx="{w[0]:.1f}" cy="{w[1]+3:.1f}" r="4.6" fill="{h}"/>',w
        s+=arm(S*.9,mixc(B,'#0c0a0a',.3),hand1)[0]+leg(-S,mixc(PC,'#0a0808',.45),math.pi)+leg(S,PC,0)
        t=S*7;s+=C(f'M-12 -141C-16 -120 -13 -108 -14 -96L{-17-abs(t):.1f} {hem}L{16+abs(t):.1f} {hem+2}L13 -98C15 -112 14 -130 9 -142Z',A)+C(f'M-12 -141C-16 -120 -13 -108 -14 -96L{-17-abs(t):.1f} {hem}L{-6-t*.3:.1f} {hem}L-5 -98C-6 -112 -6 -130 -4 -142Z',B,.85)+C(f'M9 -142C14 -130 15 -112 13 -98L{16+abs(t):.1f} {hem+2}L{10+abs(t)*.6:.1f} {hem}L8 -98Z',D,.7)
        if q.get('bag'):s+=C('M-22 -84h16l3 30h-22Z',q['bag'])+L('M-20 -84Q-14 -100 -8 -84',q['bag'],2.4)
        a,w=arm(sw if sw is not None else -S*.9 if not tool else .42-S*.35,A,hand2 if n!='ario' else K);s2=a
        if tool:s2=wr(w[0],w[1]+3,(52-S*20) if sw is None else 90-sw*57.3)+a
        s+=C('M-5 -150L-6 -138H7L6 -148Z',mixc(K,'#1a1010',.35))
        s+=f'<g transform="translate({st},{st*.6}) rotate({st*1.6} 0 -150)">'+f'<ellipse cx="1.5" cy="-158" rx="10.4" ry="12.8" fill="{K}"/>'+C('M10 -164L15.5 -154.5L10 -152Z',K)+C('M-6 -166Q-10 -158 -8 -150Q-2 -146 4 -146Q0 -154 -2 -162Z',mixc(K,'#140c0c',.55),.8)+'<circle cx="7.6" cy="-160" r="1.4" fill="#120c0c"/>'+L('M5 -163.6L10.6 -163','#1a1210',1.6)+(L('M7 -150.4H11.6','#17100e',2.6) if n=='ario' else L('M7.4 -150H11','#4a2420',1.4))+hair(q,0,'r')+'</g>'
        if q.get('scarf'):s+=C('M-10 -147Q0 -139 10 -146L11 -138Q0 -130 -11 -139Z',q['scarf'])+(C(f'M-8 -140L{-20-abs(S)*14:.0f} -120L{-14-abs(S)*12:.0f} -114L-3 -136Z',mixc(q['scarf'],'#2a1a10',.3)) if n=='ario' else '')
        s+=s2
    else:
        up=dr=='u';k=math.sin(ph) if mv else 0
        for z in(-1,1):
            l=max(0,z*k)*9;g=z*8.5;s+=limb([(z*6.5,-88),(g,-44-l*.4),(g,-5-l)],15,PC if z<0 else mixc(PC,'#0a0808',.35))+C(f'M{g-7} {-8-l}H{g+7}L{g+8} {1-l}H{g-8}Z',BT)
        if up and tool:s+=wr(31,-84,24)
        for z in(-1,1):
            e=(z*23.5,-112);w=(z*(23.5 if not(n=='clerk') else 10),-88+z*k*5-(6 if n=='clerk' else 0));col=A if z<0 else B;s+=limb([(z*16.5,-136),e,w],11.5,col)+f'<circle cx="{w[0]:.1f}" cy="{w[1]+4:.1f}" r="4.7" fill="{(hand1 if z<0 else hand2)}"/>'
        s+=C(f'M-9 -146C-20 -143 -22 -136 -20 -124C-17 -112 -16 -104 -17 -96L-22 {hem}Q0 {hem+5} 22 {hem}L17 -96C16 -104 17 -112 20 -124C22 -136 20 -143 9 -146Z',A)+C(f'M4 -146L6 {hem+4}Q14 {hem+3} 22 {hem}L17 -96C16 -104 17 -112 20 -124C22 -136 20 -143 9 -146Z',B,.8)+C(f'M-9 -146C-20 -143 -22 -136 -20 -124C-17 -112 -16 -104 -17 -96L-22 {hem}L-14 {hem+2}L-11 -98L-13 -124Z',D,.6)
        s+=L(f'M1 -132L2 {hem+4}',mixc(B,'#0a0808',.3),1.8)+L(f'M-9 -96L-12 {hem+3}M12 -96L14 {hem+3}',B,1.6)
        if not up:s+=C('M-5 -146L1 -124L7 -146Z','#b8ac92')
        s+=C('M-5 -152L-6 -142Q0 -138 6 -142L5 -152Z',mixc(K,'#1a1010',.4));f=1
        s+=f'<g transform="translate(0,{st*.7})">'
        if up:s+=f'<ellipse cx="0" cy="-157" rx="10.4" ry="12.6" fill="{mixc(K,"#1a1010",.3)}"/>'+hair(q,0,'u')
        else:
            if q['h']=='shawl':s+=hair(q,0,dr)
            s+=f'<ellipse cx="0" cy="-157" rx="10" ry="12.8" fill="{K}"/>'+C('M1 -169Q11 -168 10 -156Q9 -146 1 -144Q4 -150 2 -156Q5 -160 1 -169Z',mixc(K,'#140c0c',.6),.85)+C('M-8 -161H-2V-157.5H-8ZM2 -161H8V-157.5H2Z',mixc(K,'#0c0808',.72))+L('M0 -158L-1 -152.6H2',mixc(K,'#140c0c',.5),1.4)+(C('M-6 -151Q0 -153.6 6 -151L5 -149H-5Z','#17100e') if n=='ario' else L('M-3.4 -149.4H3.4','#4a2420',1.5))+(L('M-8.4 -159.4a3.4 3.4 0 1 0 6.8 0a3.4 3.4 0 1 0 -6.8 0M1.6 -159.4a3.4 3.4 0 1 0 6.8 0a3.4 3.4 0 1 0 -6.8 0','#cfc8b4',1) if q.get('glass') else '')+(hair(q,0,dr) if q['h']!='shawl' else '')
        s+='</g>'
        if q.get('scarf'):s+=C('M-11 -148Q0 -138 11 -148L13 -139Q0 -130 -13 -139Z',q['scarf'])+(C('M-8 -139L-12 -112L-4 -110L0 -136Z',mixc(q['scarf'],'#2a1a10',.15)) if n=='ario' else '')
        if not up and tool:s+=wr(-24,-82,-24)+f'<circle cx="-23.5" cy="-84" r="4.7" fill="{K}"/>'
    g=f'<g transform="translate(0,{bob:.1f})">{s}</g>'
    if q.get('big'):g=f'<g transform="scale(.7)">{g}</g>'
    return g
def paintfig(g,vb,z=2.2,R=13,layers=((7,.45),(4,.5),(2.4,.6),(1.6,.7)),light=(-.5,-.6,.62)):
    x,y,w,h=vb;a=rast(W(g,w,h,f'{x} {y} {w} {h}'),z,'fg');return cutout(volume(a,R*z,light,.5,.85),layers=layers,jit=.7)
