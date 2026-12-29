# The pen, by the house rules: one thin line that never changes weight, straight cuts, corners that miss each other,
# dots for eyes, an L for a nose, a slit for a mouth, no shading. Paper stays paper; clothes get one flat colour
import ink,json,os,trip
from ink import *
CD=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'sketches.json')))
def mixh(a,b,t):A,B=[[int(c[i:i+2],16) for i in(1,3,5)] for c in(a,b)];return '#%02x%02x%02x'%tuple(int(p+(q-p)*t) for p,q in zip(A,B))
PAPER='#ece4d0';INKC='#15120f';H_=hx;H_INK=hx('#120e0c')
class Ink(ink.Ink):
    HALO=2.;MINW=1.5
    def wob(s,q,k):return super().wob(q,k*.55)
    def hatch(s,*a,**k):pass
    # the paint and the line live on two layers: oil underneath, pen on top. A new patch of paint hides the lines under it
    def put(s,m,col):
        super().put(m,col)
        if hasattr(s,'ln'):s.ln*=(1-m)
    def _st(s,q,W,c,op=1):
        if not hasattr(s,'ln'):s.ln=np.zeros((s.h,s.w),np.float32);s.lc=np.zeros((s.h,s.w,3),np.float32)
        m=np.zeros((s.h,s.w),np.uint8);cv2.polylines(m,[(np.asarray(q)*8).astype(np.int32)],0,255,max(1,int(round(W))),cv2.LINE_AA,3);m=m.astype(np.float32)/255*op;s.lc=s.lc*(1-m[...,None])+hx(c)*m[...,None];s.ln=np.maximum(s.ln*(1-m),m)
    def W(s,w):return 1.16*min(3.1,max(s.MINW,s.MINW*.6+w*.72*(1 if s.MINW>1.2 else .5)))*s.S*s.lw
    def line(s,P,w=2.2,c=INKC,closed=0,sp=1,k=1.,taper=1,op=1):
        q=spl(P,closed) if sp and len(P)>2 else np.array([p[:2] for p in P]+([P[0][:2]] if closed else []),float)
        if closed and sp:q=np.vstack([q,q[:1]])
        s._st(s.wob(s.T(q),k),s.W(w),c,op)
    def shape(s,P,fill=None,w=2.4,sp=1,k=1.,hatch=None,wash=1.,paper=PAPER,line=1,off=(1.5,1)):
        n=len(P);tight=.55 if sp else 0
        if sp and n>7:q=spl(P)
        elif sp:q=spl(P);l=np.array([np.array(P[i][:2],float)*(1-t/14)+np.array(P[(i+1)%n][:2],float)*t/14 for i in range(n) for t in range(14)]);q=q*tight+l*(1-tight)
        else:q=np.array([p[:2] for p in P],float)
        q=s.wob(s.T(q),k) if sp else s.T(q);m=np.zeros((s.h,s.w),np.uint8);cv2.fillPoly(m,[(q*8).astype(np.int32)],255,cv2.LINE_AA,3);f=m.astype(np.float32)/255
        s.put(f,hx(paper))
        if fill or(paper==PAPER):
            g=np.roll(f,(int(off[1]*s.S*.5),int(off[0]*s.S*.5)),(0,1))*f if line else f;s.oil(g,fill or paper)
        if line:
            if sp:s._st(np.vstack([q,q[:1]]),s.W(w),INKC)
            else:
                # every side is its own stroke, and it overshoots or falls short
                for i in range(n):
                    a,b=q[i],q[(i+1)%n];d=(b-a)/(np.linalg.norm(b-a)+1e-6);e=s.r.uniform(-.8,2.8,2)*s.S*s.lw;a,b=a-d*e[0],b+d*e[1];u=np.linspace(0,1,9)[:,None];p=a+(b-a)*u+np.array([-d[1],d[0]])*np.sin(u*np.pi)*s.r.normal(0,.9)*s.S;s._st(p,s.W(w),INKC)
        return m
    def br(s):
        if not hasattr(s,'_b'):
            r=s.r;z=s.S/2.3;H,W=s.h,s.w;f=lambda a,b:cv2.resize(r.random((max(2,int(H/a)),max(2,int(W/b)))).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC)
            yy,xx=np.mgrid[0:H,0:W].astype(np.float32);wx,wy=[(cv2.GaussianBlur(f(60*z,60*z),(0,0),12*z)-.5)*70*z for _ in(0,1)];wp=lambda q:cv2.remap(q,xx+wx,yy+wy,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
            s._b=[wp(np.clip(.5*f(3*z,26*z)+.5*f(7*z,48*z),0,1)),wp(np.clip(.5*f(26*z,3*z)+.5*f(48*z,7*z),0,1)),f(60*z,60*z),f(1.3*z,1.3*z)]
        return s._b
    # a loaded brush, then a dry one. Light comes from the left; planes are patches, never gradients
    def oil(s,f,c):
        ys,xs=np.nonzero(f>.02)
        if not len(xs):return
        x0,x1,y0,y1=xs.min(),xs.max()+1,ys.min(),ys.max()+1;w,h=(x1-x0)/s.S,(y1-y0)/s.S;b=hx(c);lum=b@np.array([.11,.59,.3],np.float32)
        if lum<48 or min(w,h)<7*s.DAB:return s.put(f*.97,b)
        S=(slice(y0,y1),slice(x0,x1));bh,bv,bl,gr=[q[S] for q in s.br()];H,W=bh.shape;v,u=np.mgrid[0:H,0:W].astype(np.float32);u/=W;v/=H;o=np.empty((H,W,3),np.float32);o[:]=b;r=s.r;up=h>w*1.1;st=bv if up else bh
        skin=c in s.SKIN
        def dab(cu,cv,ru,rv,col,k,hard=.34,br_=None):
            br_=st if br_ is None else br_;d=1-np.sqrt(((u-cu)/ru)**2+((v-cv)/rv)**2);m=np.clip((d+(br_-.5)*1.15+(bl-.5)*.5+(gr-.5)*.25)/hard+.1,0,1)*k;o[:]=o*(1-m[...,None])+hx(col)*m[...,None]
        mx=lambda a,t:mixh(c,a,t)
        if skin and min(w,h)>16*s.DAB:
            J=lambda k:r.normal(0,k)
            dab(.9+J(.03),.5,.42,.9,mx('#2c2522',.52),.9);dab(.84,.16+J(.04),.34,.3,mx('#5d686c',.62),.85)
            dab(.3+J(.05),.14+J(.03),.36,.2,mx('#e79a80',.6),.9);dab(.56,.1,.16,.2,mx('#f7efdf',.55),.8)
            dab(.24+J(.04),.66+J(.04),.3,.26,mx('#f6ecd8',.5),.85);dab(.7,.74,.24,.2,mx('#d9973a',.45),.65);dab(.6+J(.05),.95,.5,.16,mx('#5d686c',.6),.85);dab(.05,.35,.13,.4,mx('#6d7a80',.5),.75)
        else:
            dab(.95,.55,.46,.95,mx('#14181b',.5),.88);dab(.18+r.normal(0,.05),.25+r.normal(0,.08),.3,.42,mx('#f3e8cf',.34),.85)
            for q in range(2 if min(w,h)<40 else 5):dab(r.uniform(.1,.9),r.uniform(.1,.95),r.uniform(.12,.3),r.uniform(.08,.24),mx(str(r.choice(['#d9a24a','#8fa0a4','#f3e8cf','#22282b','#b5604a'])),r.uniform(.22,.42)),.75,br_=[bh,bv][q%2])
            dab(.5,1.06,.8,.24,mx('#14181b',.42),.8)
        # ridges the bristles leave behind
        e=(st-np.roll(st,2,0 if not up else 1))*26+(gr-.5)*9;o+=e[...,None];s.fcol(f,S,np.clip(o,0,255))
    DAB=1.;SKIN={'#c99a70','#b5825a','#dcb78e'}
    def fcol(s,f,S,o):
        m=f[S][...,None]*.98;s.c[S]=s.c[S]*(1-m)+o*m;s.a=np.maximum(s.a,f)
        if hasattr(s,'ln'):s.ln*=(1-f)
    # a patch of dry paint with no line round it
    def pat(s,P,c,k=.85,edge=3.2):
        q=s.T(np.array(P,float));m=np.zeros((s.h,s.w),np.uint8);cv2.fillPoly(m,[(q*8).astype(np.int32)],255,cv2.LINE_AA,3);bh,bv,bl,gr=s.br();d=cv2.GaussianBlur(m.astype(np.float32)/255,(0,0),edge*s.S);f=np.clip((d+(bv-.5)*.75+(gr-.5)*.2-.42)/.22,0,1)*k*(s.a>.5);s.c=s.c*(1-f[...,None])+(hx(c)+((bv-.5)*40)[...,None])*f[...,None]
    def fill(s,P,c,sp=0):s.shape(P,c,0,sp=sp,line=0,paper=c,k=.2,off=(0,0))
    def eye(s,x,y,r,look=0,lid=0,iris=None,sag=1):s.gaze(x,y,r) if r>12 else s.dot(x+look*r*.2,y,max(1.5,r*.27))
    def gaze(s,x,y,r,dot=1):
        # eyes stay sharp: the last thing painted, with the smallest brush
        if not hasattr(s,'keep'):s.keep=np.zeros((s.h,s.w),np.float32)
        k=float(s.r.uniform(.86,1.36)) if s.LOOK!='now' else 1;r*=k;t0=float(s.r.normal(0,.14));c=s.T((x,y));cv2.ellipse(s.keep,(int(c[0]),int(c[1])),(int(r*1.4*s.S),int(r*.98*s.S)),0,0,360,1,-1)
        def e(k,o=0,q=.86):return[(x+r*k*1.25*math.cos(t)*math.cos(t0)-r*k*q*math.sin(t)*math.sin(t0),y+o+r*k*1.25*math.cos(t)*math.sin(t0)+r*k*q*math.sin(t)*math.cos(t0)) for t in np.linspace(0,6.283,15)[:-1]]
        s.pat(e(1.7,-r*.2),'#2c2230',.8,2.4);s.pat(e(1.42,r*.5),str(s.r.choice(['#f0ac34','#e2a468','#d9603c'])),.85,2.2);s.pat(e(1.),'#fbf4e4',.98,1.)
        I=lambda k,ox=0:[(x+ox+r*k*math.cos(t),y+r*k*1.12*math.sin(t)) for t in np.linspace(0,6.283,13)[:-1]];g=float(s.r.uniform(-.16,.16))*r
        s.line(e(1.02),2.6,closed=1,k=.4);s.pat(I(.56,g),str(s.r.choice(['#2f97d0','#9aa03a','#8a4a24','#5a3d28'])),.95,.7);s.line(I(.56,g),1.8,closed=1,k=.3)
        if dot:s.dot(x+g,y,r*.17,ry=r*.36)
    def scrib(s,cx,cy,rx,ry,n=40,r=(7,14),w=2.,c=INKC,a0=0,a1=6.283):
        for i in range(n//2):
            t,q=s.r.uniform(a0,a1),math.sqrt(s.r.random());x,y=cx+rx*q*math.cos(t),cy+ry*q*math.sin(t);z=sum(r)/2*.8;s.line([(x,y),(x+z,y-z*.35)],w,c,sp=0,k=.3)
    def hand(s,x,y,z=1,ang=0,fill='#c99a70',flip=1,curl=0,tint=None):
        # a mitten with three cuts in it
        R=lambda p:(x+(p[0]*math.cos(ang)*flip-p[1]*math.sin(ang))*z,y+(p[0]*math.sin(ang)*flip+p[1]*math.cos(ang))*z)
        s.shape([R(p) for p in[(-24,-20),(-34,10),(-46,26),(-38,38),(-26,30),(-22,66),(4,76),(24,62),(28,10),(18,-22)]],fill,2.3,sp=0)
        if tint:s.fill([R(p) for p in[(-4,34),(-4,74),(-22,66),(-22,36)]],tint)
        for q in((-8,34,-9,70),(6,32,7,72),(18,30,19,62)) if z>.5 else((2,38,2,70),):s.line([R(q[:2]),R(q[2:])],2.1,sp=0,k=.2)
    # one of his drawings, at any size
    def his(s,k,x,y,z=1,w=2.4,flip=0,ang=0,skip=(),c=INKC):
        d=CD[k];ca,sa=math.cos(ang),math.sin(ang);R=lambda p:(x+((d['w']-p[0] if flip else p[0])*ca-p[1]*sa)*z,y+((d['w']-p[0] if flip else p[0])*sa+p[1]*ca)*z)
        for i,p in enumerate(d['s']):
            if i not in skip:s._st(s.T([R(q) for q in p]),s.W(w),c)
        for a,b,r in d['dots']:s.dot(*R((a,b)),max(1.4,r*z))
        return R
    # then the whole layer of paint is laid down again, stroke by stroke, the way the world is
    def stroke(s):
        k=(1.15 if s.z<1.6 else .72)*s.S/2.3;a=(s.a>.5).astype(np.uint8)
        if a.sum()<50:return
        # spread colour outside the figure first, so strokes at the edge don't pick up black
        f=1/3;c=s.c.copy();w=s.a[...,None];q=cv2.GaussianBlur(cv2.resize(c*w,None,fx=f,fy=f),(0,0),9*s.S*f);g=cv2.GaussianBlur(cv2.resize(s.a,None,fx=f,fy=f),(0,0),9*s.S*f);q=cv2.resize(q/np.maximum(g,1e-3)[...,None],(s.w,s.h));c=c*w+q*(1-w)
        p=paint.oil(np.clip(c,0,255).astype(np.uint8),((13*k,.42),(7*k,.5),(4*k,.56)),jit=.8).astype(np.float32)
        m=np.clip(cv2.GaussianBlur(getattr(s,'keep',np.zeros_like(s.a)),(0,0),1.2*s.S),0,1)[...,None]*.85;s.c=s.c*(m+(1-m)*.22)+p*(1-m)*.78
    def out_now(s):
        # cut out of the notebook: a thin edge of paper all the way round
        s.a=np.maximum(s.a,s.ln) if hasattr(s,'ln') else s.a;r=max(1,int(s.HALO*s.S));a8=(s.a*255).astype(np.uint8);d=cv2.dilate(a8,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,2*r+1)));e=cv2.GaussianBlur(d,(0,0),s.S*.35).astype(np.float32)/255;s.stroke();al=s.a[...,None];l=(s.ln if hasattr(s,'ln') else np.zeros_like(s.a))[...,None];s.c=s.c*(1-l)+(s.lc if hasattr(s,'ln') else 0)*l;s.a=np.maximum(s.a,l[...,0]);al=s.a[...,None];c=s.c*al+hx('#cfc6b0')*(1-al);W,H=int(s.w/2),int(s.h/2)
        c=cv2.resize(c,(W,H),interpolation=cv2.INTER_AREA);e=cv2.resize(e,(W,H),interpolation=cv2.INTER_AREA);return np.dstack([np.clip(c*np.array([.93,.955,.965],np.float32),0,255),np.clip(e,0,1)*255]).astype(np.uint8)
    LOOK=os.environ.get('LOOK','trip');PAL=None;TK=.62;TN=15
    def out(s):
        if s.LOOK=='now' or not hasattr(s,'ln'):return s.out_now()
        r=np.random.default_rng(int(s.w*7+s.h*3+s.a.sum())%99991);h,w=s.h,s.w;z=s.S/2.3*(1 if s.MINW>1.2 else .62);small=s.z>=1.6;big=1. if not small else .34
        s.keep=getattr(s,'keep',np.zeros((h,w),np.float32));LN=np.maximum(s.ln,0);A=np.maximum(s.a,LN)
        if s.LOOK=='soft':return s.out_soft(r,z,small)
        size=(330 if not small else 150)*s.S/2.3
        # spread the paint past the edge of the figure before anything else happens to it
        c=s.c.copy();a3=s.a[...,None];f=1/3;q=cv2.GaussianBlur(cv2.resize(c*a3,None,fx=f,fy=f),(0,0),8*s.S*f);g=cv2.GaussianBlur(cv2.resize(s.a,None,fx=f,fy=f),(0,0),8*s.S*f);q=cv2.resize(q/np.maximum(g,1e-3)[...,None],(w,h));c=c*a3+q*(1-a3)
        kp=np.clip(cv2.GaussianBlur(s.keep,(0,0),1.4*s.S),0,1)
        # two things keep their colour whatever field they stand in: purple, because it is corruption, and metal
        B,G,R=c[...,0],c[...,1],c[...,2];pu=np.clip((np.minimum(B-G-38,R-G-8))/14,0,1);mt=np.clip((20-(c.max(2)-c.min(2)))/6,0,1)*np.clip((G-140)/16,0,1)*.6;pu=cv2.GaussianBlur(np.maximum(pu,mt),(0,0),1.2*z)
        # carved by light from the left before the colours get to it
        vv=paint.volume(np.dstack([np.clip(c,0,255).astype(np.uint8),(s.a*255).astype(np.uint8)]),(64 if not small else 20)*z,(-.7,-.45,.5),.44,.92)[...,:3].astype(np.float32);c=c*.25+vv*.75;c*=(1-.35*cv2.GaussianBlur(LN,(0,0),3*z))[...,None]
        c,cell,near,(M,D)=trip.recolor(c,r,size,s.TK,s.PAL or trip.WARM,s.TN,weight=(1-kp*.55)*(1-pu))
        out=np.clip(M*.9,0,255);e=np.clip(cv2.GaussianBlur(s.a,(0,0),3*s.S),0,1)[...,None];c=c*e+(c*.35+out*.65)*(1-e)
        p=paint.oil(np.clip(c,0,255).astype(np.uint8),((17*z,.42),(9*z,.5),(5*z,.55)) if not small else ((8*z*1.6,.45),(4.4*z*1.6,.55)),jit=1.25).astype(np.float32);kk=kp[...,None]*.9;c=c*(kk+(1-kk)*.16)+p*(1-kk)*.84
        # everything leans, and the line leans a different way
        bx,by=trip.bend(r,h,w,190*z*(1 if not small else .8),30*z*(1 if not small else .42));lx,ly=trip.bend(r,h,w,120*z,20*z*(1 if not small else .3))
        E=np.minimum(np.minimum(np.arange(w)[None,:],np.arange(w)[None,::-1])*np.ones((h,1)),np.minimum(np.arange(h)[:,None],np.arange(h)[::-1,None])*np.ones((1,w)));E=np.clip(E/(46*z),0,1).astype(np.float32);bx,by,lx,ly=bx*E,by*E,lx*E,ly*E
        l=trip.brushline(LN,r,z*(1 if not small else .8),3.6 if not small else 1.7,.17 if not small else .06);l=trip.warp(l,bx+lx,by+ly);kw=trip.warp(kp,bx,by);l0=trip.warp(trip.brushline(LN,r,z*.8,1.6,0),bx,by);l=l*(1-kw)+l0*kw
        c=trip.warp(c,bx,by,1);AW=trip.warp(A,bx,by)
        # the edge is where the brush happened to stop
        br=trip.bristle(r,h,w,z);d=cv2.GaussianBlur(cv2.dilate(AW,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*int(2.4*z)+1,)*2)),(0,0),2.2*z);al=np.clip((d-.42-(br-.5)*.5)/.2,0,1)
        st=trip.stray(near,r,z*(1 if not small else .7),.4 if not small else .16)*np.clip((cv2.GaussianBlur(AW,(0,0),9*z)-.12)/.12,0,1)*(1-kw);ys,xs=np.nonzero(AW>.4);sw=trip.sweeps(r,h,w,z*(1 if not small else .6),9 if not small else 3,(xs.min(),ys.min(),xs.max(),ys.max()) if len(xs) else (0,0,w,h),7.)*np.clip((cv2.GaussianBlur(AW,(0,0),12*z)-.06)/.1,0,1)*(1-kw);l=np.maximum(l,np.maximum(st*.96,sw))
        c=c*(1-l[...,None])+H_INK*l[...,None];al=np.maximum(al,l);W_,H_=int(w/2),int(h/2);c=c*al[...,None]
        a2=cv2.resize(al,(W_,H_),interpolation=cv2.INTER_AREA);c=cv2.resize(c,(W_,H_),interpolation=cv2.INTER_AREA)/np.maximum(a2,1e-3)[...,None];return np.dstack([np.clip(c*np.array([.95,.96,.97],np.float32),0,255),np.clip(a2,0,1)*255]).astype(np.uint8)
    # a study: no lines at all. Faces are carved out of the dark with a wide brush, and the colour around the head is a mood, not a place
    def out_soft(s,r,z,small):
        h,w=s.h,s.w;a8=(s.a*255).astype(np.uint8);c=s.c.copy();a3=s.a[...,None];f=1/3;q=cv2.GaussianBlur(cv2.resize(c*a3,None,fx=f,fy=f),(0,0),8*s.S*f);g=cv2.GaussianBlur(cv2.resize(s.a,None,fx=f,fy=f),(0,0),8*s.S*f);q=cv2.resize(q/np.maximum(g,1e-3)[...,None],(w,h));c=c*a3+q*(1-a3)
        ln=cv2.GaussianBlur(s.ln,(0,0),2.6*z);kp=np.clip(cv2.GaussianBlur(s.keep,(0,0),1.2*s.S),0,1)
        # form from light: a pale side, a hard shadow side, a cold edge
        v=paint.volume(np.dstack([np.clip(c,0,255).astype(np.uint8),a8]),(74 if not small else 26)*z,(-.72,-.42,.42),.24,1.12)[...,:3].astype(np.float32);xx=np.linspace(0,1,w)[None,:,None];v*=np.clip(1.22-.75*np.clip(xx-.42,0,1)*1.6,.34,1.3);v=v*(1-.62*ln[...,None])
        lum=(v@np.array([.11,.59,.3],np.float32))[...,None]/255;cold=H_('#2c5a6a');hot=H_('#f2b06a');v=v*(1-.42*(1-lum)*(lum<.4))+cold*.42*(1-lum)*(lum<.4)*.55;v=v*(1-.3*np.clip(lum-.5,0,1)*2)+hot*np.clip(lum-.5,0,1)*.6
        v,_,_,_=trip.recolor(np.clip(v,0,255),r,(210 if not small else 100)*s.S/2.3,.72,trip.MUTE,13,weight=1-kp*.6)
        v+=(np.dstack([trip.fs(r,h,w,80*z)-.5 for _ in range(3)])*np.array([44,24,50],np.float32))
        jx,jy=trip.bend(r,h,w,70*z,46*z);v=trip.warp(v,jx*(1-kp),jy*(1-kp),1)
        p=paint.oil(np.clip(v,0,255).astype(np.uint8),((34*z,.38),(19*z,.36)) if not small else ((13*z,.42),(7*z,.45)),jit=1.5,relief=1.7).astype(np.float32);q=paint.oil(np.clip(v,0,255).astype(np.uint8),((12*z,.42),(6*z,.5)),jit=1.2,relief=1.4).astype(np.float32);dt=np.clip(cv2.GaussianBlur(np.maximum(s.keep,(ln>.10)*.5),(0,0),16*z)*2,0,1)[...,None];p=p*(1-dt)+q*dt;k=kp[...,None]*.75;c=v*k+p*(1-k)
        br=trip.bristle(r,h,w,2*z);n=trip.fs(r,h,w,40*z);al=np.clip((cv2.GaussianBlur(s.a,(0,0),5*z)-.4-(br-.5)*.5-(n-.5)*.4)/.16,0,1);al=al[...,None];W_,H2=int(w/2),int(h/2);c=c*al;a2=cv2.resize(al[...,0],(W_,H2),interpolation=cv2.INTER_AREA);c=cv2.resize(c,(W_,H2),interpolation=cv2.INTER_AREA)/np.maximum(a2,1e-3)[...,None];return np.dstack([np.clip(c,0,255),a2*255]).astype(np.uint8)
    # his fist: a cuff, a band, four short lines
    FIST=[(80,54),(260,55),(262,53),(312,49),(312,96),(380,55),(418,10),(495,24),(483,47),(461,49),(488,88),(512,155),(507,191),(411,245),(322,231),(312,226),(303,278),(259,278),(253,255),(38,240)]
    HAND=[(306,96),(380,55),(418,10),(495,24),(483,47),(461,49),(488,88),(512,155),(507,191),(411,245),(322,231),(306,226)]
    CUFF=[(83,52),(260,55),(253,257),(36,238)];BAND=[(260,54),(312,49),(303,278),(258,278)]
    def hisfist(s,x,y,z=1,ang=0,flip=0,skin='#c99a70',cuff=None,band='#ece4d0',w=2.4):
        ca,sa=math.cos(ang),math.sin(ang);d=CD['fist'];R=lambda p:(x+((d['w']-p[0] if flip else p[0])*ca-p[1]*sa)*z,y+((d['w']-p[0] if flip else p[0])*sa+p[1]*ca)*z)
        s.fill([R(p) for p in s.HAND],skin)
        if cuff:s.fill([R(p) for p in s.CUFF],cuff)
        s.fill([R(p) for p in s.BAND],band);s.his('fist',x,y,z,w,flip,ang)
    def hissword(s,x,y,z=1,ang=0,w=2.4,blade='#c9cdc4',hilt='#c39238',grip='#7a5338',long=1):
        # drawn point up: his blade can be pulled longer
        ca,sa=math.cos(ang),math.sin(ang);R=lambda p:(x+(p[0]*ca-p[1]*sa)*z,y+(p[0]*sa+p[1]*ca)*z);d=CD['sword'];th=math.radians(-31);c,q=math.cos(th),math.sin(th);O=(100,150)
        def N(p):X,Y=p[0]-O[0],p[1]-O[1];u,v=X*c-Y*q,X*q+Y*c;v=v if v>-22 else -22+(v+22)*long;return R((u,v))
        B=[N(p) for p in d['s'][0]];s.SW=[[N(p) for p in t] for t in d['s']]
        s.fill([R(p) for p in[(-30,-16),(16,-16),(-1,-22-108*long)]],blade);s.fill([R(p) for p in[(-84,-22),(64,-20),(70,10),(-84,16)]],hilt);s.fill([R(p) for p in[(-34,14),(14,14),(20,118),(-34,116)]],grip)
        for t in s.SW:s._st(s.T(t),s.W(w),INKC)
