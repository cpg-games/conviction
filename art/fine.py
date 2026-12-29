# everyone in this city is held together by repairs. Pieces of wood, tin, cloth, plaster and paper, engraved, screwed down, and then painted over by hand
import pen,trip,colorsys
from pen import *
BLACK,CHAR,BONE,WHITE,TAN,WOOD,OCHRE,RED,SLATE,PALE='#17151a','#2b282c','#ddd2ba','#f5f0e4','#c4a47c','#80603f','#b8840f','#b0281d','#64727e','#9aa7b0'
def remap(c):
    r,g,b=[int(c[i:i+2],16)/255 for i in(1,3,5)];h,s,v=colorsys.rgb_to_hsv(r,g,b);h*=360
    if c in(BLACK,CHAR,BONE,WHITE,TAN,WOOD,OCHRE,RED,SLATE,PALE):return c
    if v<.24:return BLACK
    if 250<h<300 and s>.3:return '#6b35a0'
    if s<.16:return WHITE if v>.9 else BONE if v>.78 else PALE if v>.55 else SLATE if v>.38 else CHAR
    if 75<h<260:return SLATE if v<.68 else PALE
    if (h<17 or h>335) and s>.42:return RED if v>.5 else '#6e1a14'
    if 34<h<60 and s>.55 and v>.6:return OCHRE
    if v>.82 and s<.3:return BONE
    return BONE if v>.84 else TAN if v>.6 else WOOD if v>.32 else CHAR
class Ink(pen.Ink):
    HALO=1.2
    def __init__(s,*a,**k):super().__init__(*a,**k);s.M=np.eye(3);s.stk=[];s.k=1.;s.ln=np.zeros((s.h,s.w),np.float32);s.lc=np.zeros((s.h,s.w,3),np.float32);s.top=np.zeros((s.h,s.w),np.float32)
    def push(s,x=0,y=0,z=1.,ang=0,flip=0):
        s.stk.append((s.M.copy(),s.k));c,q=math.cos(ang),math.sin(ang);f=-1 if flip else 1;s.M=s.M@np.array([[c*z*f,-q*z,x],[q*z*f,c*z,y],[0,0,1.]]);s.k*=z
    def pop(s):s.M,s.k=s.stk.pop()
    def T(s,p):
        p=np.asarray(p,float);q=p@s.M[:2,:2].T+s.M[:2,2];return (q-np.array(s.o))*s.S
    def U(s):return s.S*s.k
    # ---- lines: heavier on the side away from the light
    def contour(s,q,w,closed=1,col=None,k=.5):
        q=np.asarray(q,float);n=len(q)
        if closed:q=np.vstack([q,q[:1]])
        # resample so the weight can change along the way
        d=np.r_[0,np.cumsum(np.hypot(*np.diff(q,axis=0).T))];N=max(6,int(d[-1]/(5*max(.5,s.U()/2.5))));t=np.linspace(0,d[-1],N);q=np.stack([np.interp(t,d,q[:,i]) for i in(0,1)],1);nz=s.r.normal(0,1,(N,2));kr=np.ones(9)/9;nz=np.stack([np.convolve(np.pad(nz[:,i],4,mode='edge'),kr,'valid') for i in(0,1)],1);q=q+nz*k*s.S*.55
        W=max(1.1,w*.62*s.lw)*s.S*max(.42,min(1.15,s.k**.6));m=np.zeros((s.h,s.w),np.uint8);ph=s.r.uniform(0,6);ar=np.sum(q[:-1,0]*q[1:,1]-q[1:,0]*q[:-1,1]) if closed else 0;sg=1 if ar>0 else -1
        for i in range(N-1):
            v=q[i+1]-q[i];l=math.hypot(*v)+1e-6;nx,ny=v[1]/l*sg,-v[0]/l*sg;f=.62+(.78*max(0,nx*.62+ny*.78) if closed else .3)+.16*math.sin(i*.31+ph)
            if not closed:e=min(i,N-2-i)/max(1,N*.18);f*=min(1,.3+.7*e)
            cv2.line(m,(int(q[i][0]*8),int(q[i][1]*8)),(int(q[i+1][0]*8),int(q[i+1][1]*8)),255,max(1,int(round(W*f))),cv2.LINE_AA,3)
        m=m.astype(np.float32)/255;c=hx(col or BLACK);s.lc=s.lc*(1-m[...,None])+c*m[...,None];s.ln=np.maximum(s.ln*(1-m),m)
    def line(s,P,w=2.2,c=None,closed=0,sp=1,k=1.,taper=1,op=1):
        q=spl(P,closed) if sp and len(P)>2 else np.array([p[:2] for p in P],float);s.contour(s.T(q),w,closed,None if c in(None,INKC) else remap(c))
    def _st(s,q,W,c,op=1):s.contour(q,W/s.S/max(.4,s.k**.6),0,None if c==INKC else remap(c))
    # ---- noise that belongs to the whole picture, made once
    def nzs(s):
        if not hasattr(s,'_n'):
            z=s.S/2.5;r=s.r;s._n=[trip.fs(r,s.h,s.w,90*z),trip.fs(r,s.h,s.w,26*z),trip.fs(r,s.h,s.w,1.5*z),trip.fs(r,s.h,s.w,2.2*z,34*z),trip.fs(r,s.h,s.w,34*z,2.2*z)]
        return s._n
    def poly(s,P,sp=0):
        n=len(P)
        if sp and n>7:q=spl(P)
        elif sp:q=spl(P);l=np.array([np.array(P[i][:2],float)*(1-t/14)+np.array(P[(i+1)%n][:2],float)*t/14 for i in range(n) for t in range(14)]);q=q*.6+l*.4
        else:q=np.array([p[:2] for p in P],float)
        return s.T(q)
    def piece(s,P,col=BONE,mat='tin',ang=None,w=2.3,sp=0,sh=1.,dark=0.,gap=None,op=1,raw=0):
        q=P if raw else s.poly(P,sp);m=np.zeros((s.h,s.w),np.uint8);cv2.fillPoly(m,[(np.asarray(q)*8).astype(np.int32)],255,cv2.LINE_AA,3);U=s.U();x0,y0,W_,H_=cv2.boundingRect(m)
        if W_<2 or H_<2:return m
        if sh and s.k>.05:
            o=int(max(1,4.5*U*sh));pad=int(14*U)+2;a,b,c_,d=max(0,y0-pad),min(s.h,y0+H_+pad+o),max(0,x0-pad),min(s.w,x0+W_+pad+o);f=np.roll(m[a:b,c_:d].astype(np.float32)/255,(int(o*1.1),int(o*.8)),(0,1));f=cv2.GaussianBlur(f,(0,0),max(.8,3.6*U*sh))*.58*np.clip(s.a[a:b,c_:d],0,1);s.c[a:b,c_:d]*=(1-f[...,None])
        S=(slice(y0,y0+H_),slice(x0,x0+W_));f=m[S].astype(np.float32)/255;b=hx(col);n0,n1,gr,sv,shz=[n[S] for n in s.nzs()];v,u=np.mgrid[0:H_,0:W_].astype(np.float32);px,py=u+x0,v+y0;L=max(W_,H_)
        shade=np.clip(.08+(u/W_)*.62+(v/H_)*.34+(n0-.5)*.55+dark,0,1.15)
        # paint: light, body, dark. The brush skips between them
        st=shz if W_>H_ else sv;lt=np.clip((.30-shade+(st-.5)*.42)/.09,0,1);dk=np.clip((shade-.66+(st-.5)*.46)/.10,0,1);d2=np.clip((shade-.93+(st-.5)*.4)/.1,0,1)
        lum=float(b@np.array([.11,.59,.3]));pt=b*(1+(n1-.5)[...,None]*.16);W0=hx(WHITE);K0=hx(BLACK)
        pt=pt+(W0-pt)*(lt*(.5 if lum>110 else .2))[...,None];pt=pt+(b*.52+K0*.12-pt)*(dk*.8)[...,None];pt=pt+(b*.26+K0*.3-pt)*(d2*.8)[...,None];pt+=((gr-.5)*9+(st-np.roll(st,2,0))*20)[...,None]
        s.c[S]=s.c[S]*(1-f[...,None]*op)+np.clip(pt,0,255)*f[...,None]*op;s.a[S]=np.maximum(s.a[S],f);s.ln[S]*=(1-f*op)
        # engraving
        if lum>26 and min(W_,H_)>9*s.S*.5:
            g=(gap or {'wood':5.2,'tin':4.4,'cloth':5.,'plaster':4.8,'paper':5.,'skin':4.2}.get(mat,4.6))*U;g=max(g,3.6);aa=.75;ct=[0]*0
            def eng(an,gp,sd,wmax=.62,wp=0,cut=.0):
                a=math.radians(an);ph=(px*-math.sin(a)+py*math.cos(a)+wp)/gp;d=np.abs(ph-np.floor(ph)-.5)*gp;wd=np.clip(sd-cut,0,1)*wmax*gp*.5*(.8+.5*n1);return np.clip((wd-d)/aa+.5,0,1)*np.clip((sd-cut)*9,0,1)
            wv=(n0-.5)*34*U+(n1-.5)*5*U
            if mat=='wood':
                an=90 if ang is None else ang;a=math.radians(an);uu=(px-x0-W_/2)*math.cos(a)+(py-y0-H_/2)*math.sin(a);vv=-(px-x0-W_/2)*math.sin(a)+(py-y0-H_/2)*math.cos(a);wp=(n0-.5)*22*U
                for _ in range(1+int(L>150*U)):
                    ku,kv,kr=s.r.uniform(-.34,.34)*max(W_,H_),s.r.uniform(-.3,.3)*min(W_,H_),s.r.uniform(7,13)*U;e=np.exp(-((uu-ku)/(kr*3.4))**2);dv=vv-kv;wp=wp+np.sign(dv)*kr*e*np.exp(-np.abs(dv)/(kr*2.4))*-1.35
                    rr=np.hypot((uu-ku)/2.1,dv);ring=np.clip((1.1*s.S*.5-np.abs((rr/(g*.72))%1-.5)*g*.72)/aa+.4,0,1)*(rr<kr*.92)
                    ct.append(ring*.9)
                ph=(vv+wp)/g;d=np.abs(ph-np.floor(ph)-.5)*g;id_=np.floor(ph);br=np.sin(id_*12.9+uu/(38*U)+n1*7);wd=(.16+.34*np.clip(shade,0,1)+.12*np.sin(id_*7.7))*g*.5;ct.append(np.clip((wd-d)/aa+.5,0,1)*np.clip((br+.72)*5,0,1)*.92);ct.append(eng(an+62,g*1.05,shade,.6,wv*.3,.72))
            elif mat=='cloth':
                an=78 if ang is None else ang;ct+= [eng(an,g,shade,.66,wv,.30),eng(an+38,g*1.1,shade,.6,-wv*.6,.74)]
            elif mat in('plaster','skin'):
                d=(gr*.6+trip.fs(s.r,H_,W_,1.9*max(1,U/2.5))*.4);ct.append(np.clip((shade*.62-.16-d+.12)*5,0,.8)*(shade>.25));ct.append(eng(52 if ang is None else ang,g,shade,.6,wv*.8,.56));ct.append(eng(-28,g,shade,.55,wv*.5,.88))
            elif mat=='paper':
                a=math.radians(0 if ang is None else ang);vv=(-(px-x0)*math.sin(a)+(py-y0)*math.cos(a));uu=((px-x0)*math.cos(a)+(py-y0)*math.sin(a));gp=g*2.1;ph=vv/gp;d=np.abs(ph-np.floor(ph)-.5)*gp;id_=np.floor(ph);wr=np.sin(uu/(2.3*U)+id_*9)*np.sin(uu/(5.1*U)+id_*4)*2.2*U;d2_=np.abs(vv-(id_+.5)*gp+wr);en=(np.sin(id_*5.3+uu/(46*U))>-.2);ct.append(np.clip((.55*s.S*.5-d2_)/aa+.5,0,1)*en*.62);ct.append(eng(52,g,shade,.55,wv*.4,.66))
            else:
                ct+= [eng(56 if ang is None else ang,g,shade,.62,wv*.5,.46),eng(-34 if ang is None else ang-84,g,shade,.56,wv*.4,.78)]
            t=np.zeros((H_,W_),np.float32)
            for c_ in ct:t=np.maximum(t,c_)
            t=cv2.GaussianBlur(t.astype(np.float32),(0,0),.55)*f*.93
            if lum<70:s.c[S]=s.c[S]+(hx(PALE)*.55-s.c[S])*(t*.34)[...,None]
            else:s.ln[S]=np.maximum(s.ln[S],t);s.lc[S]=s.lc[S]*(1-t[...,None])+K0*t[...,None]
        # a worn edge on the lit side
        if w and s.k>.3:
            o=max(1,int(1.5*U));e=np.clip(f-np.roll(f,(o,o),(0,1)),0,1);s.c[S]=s.c[S]+(W0-s.c[S])*(e*.55*np.clip((n1-.25)*4,0,1))[...,None]
        if w:s.contour(q,w)
        return m
    # ---- the old calls, in the new materials
    MAT={}
    def matof(s,c):return s.MAT.get(c) or {TAN:'plaster',BONE:'plaster',WHITE:'plaster',WOOD:'wood',PALE:'tin',OCHRE:'cloth',SLATE:'cloth',RED:'cloth',BLACK:'cloth',CHAR:'cloth'}.get(c,'cloth')
    def shape(s,P,fill=None,w=2.4,sp=1,k=1.,hatch=None,wash=1.,paper=PAPER,line=1,off=(0,0)):
        c=remap(fill or paper);n=len(P);q=s.poly(P,sp);e=cv2.boundingRect((np.asarray(q)).astype(np.int32));sm=min(e[2],e[3])<16*s.S*.5;return s.piece(q,c,s.matof(c),w=w if line else 0,sh=0 if sm or not line else .8,raw=1)
    def fill(s,P,c,sp=0):s.piece(P,remap(c),s.matof(remap(c)),w=0,sh=0,sp=sp)
    def pat(s,*a,**k):pass
    def hatch(s,*a,**k):pass
    def dot(s,x,y,r,c='#15110f',ry=None):
        q=s.T([(x+r*math.cos(t),y+(ry or r)*math.sin(t)) for t in np.linspace(0,6.283,17)[:-1]]);m=np.zeros((s.h,s.w),np.uint8);cv2.fillPoly(m,[(q*8).astype(np.int32)],255,cv2.LINE_AA,3);m=m.astype(np.float32)/255;cc=hx(remap(c));s.a=np.maximum(s.a,m)
        s.c=s.c*(1-m[...,None])+cc*m[...,None];s.ln*=(1-m)
    def scrib(s,cx,cy,rx,ry,n=40,r=(7,14),w=2.,c=None,a0=0,a1=6.283):
        for i in range(n//2):
            t,q=s.r.uniform(a0,a1),math.sqrt(s.r.random());x,y=cx+rx*q*math.cos(t),cy+ry*q*math.sin(t);z=sum(r)/2*.8;s.line([(x,y),(x+z,y-z*.35)],w,None,sp=0)
    circ=staticmethod(lambda x,y,r,ry=None,n=26,a=0:[(x+r*math.cos(t+a),y+(ry or r)*math.sin(t+a)) for t in np.linspace(0,6.2832,n+1)[:-1]])
    # ---- a loaded brush: every hair carries its own mix, and runs dry on its own
    def dab(s,P,w,cols,load=1.,op=.95,dry=.55):
        q=s.T(spl(P,0,16) if len(P)>2 else np.array(P,float));d=np.r_[0,np.cumsum(np.hypot(*np.diff(q,axis=0).T))];N=max(8,int(d[-1]/(3*s.S*.5)));t=np.linspace(0,d[-1],N);q=np.stack([np.interp(t,d,q[:,i]) for i in(0,1)],1);g=np.gradient(q,axis=0);l=np.hypot(*g.T)+1e-6;nn=np.stack([-g[:,1]/l,g[:,0]/l],1);W=w*s.U();n=max(5,int(W/(1.15*max(1,s.S*.45))))
        x0,y0=np.floor(q.min(0)-W).astype(int);x1,y1=np.ceil(q.max(0)+W).astype(int);x0,y0,x1,y1=max(0,x0),max(0,y0),min(s.w,x1),min(s.h,y1)
        if x1-x0<3 or y1-y0<3:return
        C=np.zeros((y1-y0,x1-x0,3),np.uint8);A=np.zeros((y1-y0,x1-x0),np.uint8);cs=[hx(c) for c in cols];th=max(1,int(round(W/n*1.5)));pr=.5+.5*np.sin(np.linspace(0,math.pi,N))**.5
        for i in range(n):
            o=(i+.5)/n*2-1;j=s.r.random()*(len(cs)-1);a=int(j);cc=cs[a]+(cs[min(a+1,len(cs)-1)]-cs[a])*(j-a);cc=np.clip(cc+s.r.normal(0,9),0,255);p=q+nn*(o*W*.5*pr)[:,None]-np.array([x0,y0]);e0=int(max(0,s.r.normal(.02,.03))*N);life=min(1,s.r.normal(load*(1.02-.25*abs(o)),dry*.32));e1=max(e0+2,int(N*life));r=p[e0:e1];k=0
            while k<len(r)-1:
                ln_=int(s.r.integers(5,26));z=r[k:k+ln_+1]
                if len(z)>1 and s.r.random()>dry*.42*((k+e0)/N):cv2.polylines(C,[(z*8).astype(np.int32)],0,cc.tolist(),th,cv2.LINE_AA,3);cv2.polylines(A,[(z*8).astype(np.int32)],0,255,th,cv2.LINE_AA,3)
                k+=ln_
        S=(slice(y0,y1),slice(x0,x1));a=A.astype(np.float32)/255*op*(s.a[S]>.35);H_=cv2.GaussianBlur(C.astype(np.float32).mean(2)*(A>0),(0,0),.7);rl=(H_-np.roll(H_,(1,1),(0,1)))*.5;s.c[S]=s.c[S]*(1-a[...,None])+np.clip(C.astype(np.float32)+rl[...,None],0,255)*a[...,None];s.ln[S]*=(1-a*.9)
    # ---- hardware
    def screw(s,x,y,r=6,a=None):
        s.piece(s.circ(x,y,r,n=14),PALE,'tin',w=1.5,sh=.5);a=s.r.uniform(0,3.1) if a is None else a;s.line([(x-r*.7*math.cos(a),y-r*.7*math.sin(a)),(x+r*.7*math.cos(a),y+r*.7*math.sin(a))],1.7,sp=0)
    def rivets(s,P,n,r=3.6,c=PALE):
        q=np.array([p[:2] for p in P],float);d=np.r_[0,np.cumsum(np.hypot(*np.diff(q,axis=0).T))]
        for t in np.linspace(0,d[-1],n):x,y=[np.interp(t,d,q[:,i]) for i in(0,1)];s.piece(s.circ(x,y,r,n=10),c,'tin',w=1.2,sh=.45);s.dot(x-r*.28,y-r*.3,r*.26,WHITE)
    def stitch(s,P,n,l=8,w=1.7,c=None):
        q=np.array([p[:2] for p in P],float);d=np.r_[0,np.cumsum(np.hypot(*np.diff(q,axis=0).T))]
        for t in np.linspace(0,d[-1],n):
            x,y=[np.interp(t,d,q[:,i]) for i in(0,1)];x2,y2=[np.interp(min(d[-1],t+1),d,q[:,i])-np.interp(max(0,t-1),d,q[:,i]) for i in(0,1)];k=math.hypot(x2,y2)+1e-6;a,b=-y2/k,x2/k;j=s.r.normal(0,.14);s.line([(x-a*l*.5-b*l*j,y-b*l*.5+a*l*j),(x+a*l*.5,y+b*l*.5)],w,c,sp=0)
    def curl(s,x,y,a,l,turn=1,w=1.9,c=None,end=None):
        P=[];q=(x,y);N=26;s_=s.r.uniform(.8,1.2)
        for i in range(N):
            t=i/N;a+=turn*(.02+.62*t*t*t*3.1)*s_;st=l/N*(1.55-1.25*t);P.append(q);q=(q[0]+math.cos(a)*st,q[1]+math.sin(a)*st)
        s.line(P,w+1.8,BLACK);s.line(P,max(.8,w*.42),c or OCHRE)
        if end:s.piece(s.circ(*q,end,n=12),OCHRE,'tin',w=1.4,sh=.4);s.dot(q[0]-end*.3,q[1]-end*.35,end*.3,WHITE)
    def gear(s,x,y,r,n=11,c=PALE,hole=.36):
        P=[]
        for i in range(n):
            for t,k in((0,1.),(.28,1.),(.36,.8),(.86,.8)):a=(i+t)/n*6.283;P.append((x+r*k*math.cos(a),y+r*k*math.sin(a)))
        s.piece(P,c,'tin',w=1.9);s.piece(s.circ(x,y,r*.56,n=20),c,'tin',w=1.4,sh=.3,dark=-.1);s.dot(x,y,r*hole*.62)
    def gauge(s,x,y,r,v=.62,face=WHITE):
        s.piece(s.circ(x,y,r*1.2),PALE,'tin',w=2.4);s.rivets(s.circ(x,y,r*1.09,n=8)+[s.circ(x,y,r*1.09,n=8)[0]],8,r*.055);s.piece(s.circ(x,y,r),face,'plaster',w=2.,sh=.3,dark=-.22)
        for i in range(15):a=2.45+i/14*4.52;k=.72 if i%7==0 else .8;s.line([(x+r*k*math.cos(a),y+r*k*math.sin(a)),(x+r*.9*math.cos(a),y+r*.9*math.sin(a))],1.9 if i%7==0 else 1.2,sp=0)
        a0=2.45+.78*4.52;s.dab([(x+r*.62*math.cos(a0+q),y+r*.62*math.sin(a0+q)) for q in np.linspace(0,1.0,5)],r*.16,[RED,'#7e1c14'],dry=.2)
        a=2.45+v*4.52;s.line([(x-r*.2*math.cos(a),y-r*.2*math.sin(a)),(x+r*.72*math.cos(a),y+r*.72*math.sin(a))],3.2,sp=0);s.dot(x,y,r*.13);s.dab([(x-r*.62,y-r*.18),(x-r*.4,y-r*.56),(x,y-r*.7)],r*.1,[WHITE,WHITE],op=.8)
    # an eye in the dark of its socket, with the white ring the painter left
    def eye2(s,x,y,r,look=(.1,0),iris=WOOD,ring=1,lid=.0,tired=1):
        s.dab([(x+r*1.25*math.cos(t),y-r*.05+r*1.0*math.sin(t)) for t in np.linspace(-2.9,3.1,12)],r*1.15,[BLACK,CHAR,BLACK],dry=.25);s.dab([(x-r*1.1,y+r*.1),(x+r*1.1,y)],r*1.5,[BLACK,CHAR],dry=.3)
        if ring:a0=s.r.uniform(1.6,2.6);s.dab([(x+r*1.78*math.cos(a0+t),y-r*.02+r*1.42*math.sin(a0+t)) for t in np.linspace(0,s.r.uniform(3.4,4.6),12)],r*.42,[WHITE,PALE,BONE],load=.96,dry=.7)
        E=[(x+r*1.2*math.cos(t),y+r*.8*math.sin(t)*(1-lid*.5*(math.sin(t)<0))) for t in np.linspace(0,6.283,27)[:-1]];s.piece(E,WHITE,'plaster',w=2.7,sh=.2,dark=-.16,gap=3.6);ix,iy=x+look[0]*r,y+look[1]*r;s.piece(s.circ(ix,iy,r*.53),iris,'tin',w=1.8,sh=0,dark=-.15)
        for i in range(22):a=i/22*6.283+s.r.normal(0,.05);s.line([(ix+r*.27*math.cos(a),iy+r*.27*math.sin(a)),(ix+r*.5*math.cos(a),iy+r*.5*math.sin(a))],.8,sp=0)
        s.dot(ix,iy,r*.25);s.dot(ix-r*.2,iy-r*.22,r*.12,WHITE);s.line([(x-r*1.24,y+r*.1),(x-r*.6,y-r*(.72-lid*.4)),(x+r*.4,y-r*(.76-lid*.4)),(x+r*1.26,y+r*.04)],4.2)
        if tired:
            for k in(1.12,1.36):s.line([(x-r*.95,y+r*k*.72),(x,y+r*k),(x+r*.95,y+r*k*.68)],1.3)
    def gaze(s,x,y,r,dot=1):s.eye2(x,y,r*.92,iris=str(s.r.choice([WOOD,SLATE,OCHRE])),ring=1,tired=0)
    def eye(s,x,y,r,look=0,lid=0,iris=None,sag=1):
        if r*s.k*s.S<10:s.dot(x,y,max(1.3,r*.3));return
        s.eye2(x,y,r,(look*.3,0),ring=0,tired=0)
    # ---- hands: blocks on pins
    def fist2(s,x,y,z=1,ang=0,col=TAN,cuff=SLATE,flip=0,mat='wood',tint=None,arm=1):
        s.push(x,y,z,ang,flip)
        if cuff and arm:s.piece([(-150,-54),(-6,-58),(-2,60),(-168,72)],cuff,'cloth',ang=8)
        if cuff:s.piece([(-22,-64),(14,-62),(12,66),(-20,68)],BONE,'cloth',ang=88);s.screw(-4,40,6)
        s.piece([(10,-50),(70,-62),(110,-30),(116,44),(60,62),(8,54)],col,mat,ang=10)
        for i in range(4):
            yy=-52+i*29;c=tint if tint and i==0 else col;s.piece([(64,yy),(116,yy-5),(138,yy+4),(140,yy+22),(114,yy+28),(66,yy+26)],c,mat,ang=4,w=2.1,sh=.6);s.line([(104,yy-3),(108,yy+26)],1.5,sp=0);s.dot(122,yy+12,2.6)
        s.piece([(20,-46),(44,-84),(96,-88),(108,-70),(78,-56),(52,-34)],col,mat,ang=-20,w=2.2);s.screw(38,-48,5);s.pop()
    def hisfist(s,x,y,z=1,ang=0,flip=0,skin=None,cuff=None,band=None,w=2.4):
        c=remap(skin or TAN);s.push(x,y,z,ang,0);s.fist2(312 if not flip else 210,140,1.42,0,c,remap(cuff) if cuff else None,flip,'tin' if c in(CHAR,SLATE,BLACK) else 'wood');s.pop()
    def fist(s,x,y,z=1,ang=0,fill='#b98a60',tint=None):
        c=remap(fill);mt='tin' if c in(CHAR,SLATE,BLACK,PALE) else 'wood';s.push(x,y,z,ang)
        s.piece([(-28,-34),(-36,2),(-28,38),(24,40),(28,-32)],c,mt,ang=80)
        for i in range(4):yy=-36+i*18;s.piece([(-24,yy+1),(24,yy-3),(33,yy+5),(26,yy+16),(-22,yy+17)],tint if tint and i==0 else c,mt,ang=4,w=1.9,sh=.5)
        s.piece([(-32,-28),(-20,-48),(16,-48),(22,-36),(-4,-28),(-18,-12)],c,mt,ang=-10,w=1.9,sh=.6);s.pop()
    def hand(s,x,y,z=1,ang=0,fill='#c99a70',flip=1,curl=0,tint=None):
        c=remap(fill);mt='tin' if c in(CHAR,SLATE,BLACK,PALE) else 'wood';s.push(x,y,z,ang,flip<0)
        for i,(bx,l,a) in enumerate([(-18,46,.16),(-5,56,.04),(8,54,-.06),(20,42,-.2)]):
            l*=1-curl*.4;s.push(bx,22,1,a);cc=tint if tint and i==1 else c;s.piece([(-7,-4),(7,-4),(6,l*.5),(-6,l*.5)],cc,mt,w=1.8,sh=.4);s.piece([(-6,l*.5),(6,l*.5),(5,l),(0,l+4),(-5,l)],cc,mt,w=1.8,sh=.3);s.pop()
        s.piece([(-26,-20),(-28,12),(-22,30),(24,30),(27,4),(18,-22)],c,mt,ang=85,w=2.1);s.piece([(-26,-6),(-44,12),(-48,34),(-38,38),(-28,22)],c,mt,w=1.9,sh=.5);s.dot(-12,4,2.6);s.dot(12,6,2.6);s.pop()
    def hissword(s,x,y,z=1,ang=0,w=2.4,blade=None,hilt=None,grip=None,long=1):
        s.push(x,y,z,ang);t=-20-112*long;s.piece([(-26,-12),(24,-12),(20,t+44),(0,t),(-22,t+44)],PALE,'tin',ang=86,dark=-.12);s.line([(-1,-20),(-1,t+40)],2.,sp=0);s.dab([(-14,-40),(-13,t+70)],8,[WHITE,WHITE],load=.95,op=.8)
        s.piece([(-74,-24),(74,-22),(80,2),(-80,4)],OCHRE,'tin');s.screw(-58,-10,7);s.screw(58,-9,7);s.piece([(-17,4),(17,4),(15,84),(-15,84)],CHAR,'cloth',w=2.2);[s.line([(-16,14+q*13),(16,8+q*13)],2.,c=OCHRE,sp=0) for q in range(6)];s.piece(s.circ(0,96,17,n=16),OCHRE,'tin');s.pop()
    # ---- last: abstract fields cut through the paint, only ever in black, bone and ochre. Then the edge
    FIELD=.55
    def out(s):
        r=np.random.default_rng(int(s.w*7+s.h*3+s.a.sum())%99991);h,w=s.h,s.w;z=s.S/2.5;A=np.maximum(s.a,s.ln)
        if s.FIELD:
            cell,near,N=trip.fields(r,h,w,9,(330 if s.z<1.6 else 130)*z);kd=r.choice([0,0,0,1,2,3],N);g=s.c@np.array([.11,.59,.3],np.float32);k=s.FIELD;pu=np.clip((np.minimum(s.c[...,0]-s.c[...,1]-26,s.c[...,2]-s.c[...,1]-4))/14,0,1)
            e=lambda i:(cv2.GaussianBlur((kd[cell]==i).astype(np.float32),(0,0),1.1*z)*k*(1-pu))[...,None]
            s.c=s.c*(1-e(1)*.52);s.c=s.c+(np.clip(s.c*1.18+22,0,255)-s.c)*e(2);t=np.clip(g/150,0,1.25)[...,None];s.c=s.c+(hx(OCHRE)*t-s.c)*e(3)*.62
        l=np.clip(s.ln,0,1)[...,None];c=s.c*(1-l)+s.lc*l;c+=(trip.fs(r,h,w,1.5*z)-.5)[...,None]*8
        rr=max(1,int(s.HALO*s.S));d=cv2.dilate((A*255).astype(np.uint8),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*rr+1,2*rr+1)));d=cv2.GaussianBlur(d,(0,0),.5*z).astype(np.float32)/255;rim=np.clip(.35+(trip.fs(r,h,w,40*z)-.3)*1.1,.12,.95);c=c*A[...,None]+hx('#a89a80')*(1-A[...,None]);al=np.maximum(A,d*rim)
        W_,H_=int(w/2),int(h/2);a2=cv2.resize(al,(W_,H_),interpolation=cv2.INTER_AREA);c=cv2.resize(c*al[...,None],(W_,H_),interpolation=cv2.INTER_AREA)/np.maximum(a2,1e-3)[...,None];return np.dstack([np.clip(c,0,255),np.clip(a2,0,1)*255]).astype(np.uint8)
