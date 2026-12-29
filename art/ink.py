# a pen, a brush of dirty water and a bit of paper. Everything that is a person gets drawn with this
import cv2,numpy as np,math
from paint import noise
import paint
hx=lambda c:np.array([int(c[i:i+2],16) for i in(5,3,1)],np.float32)
def spl(P,closed=1,n=14):
    P=[np.array(p[:2],float) for p in P];m=len(P);o=[]
    for i in range(m if closed else m-1):
        g=(lambda k:P[k%m]) if closed else (lambda k:P[min(max(k,0),m-1)]);a,b,c,d=g(i-1),g(i),g(i+1),g(i+2)
        for s in range(n):t=s/n;o.append(.5*((2*b)+(-a+c)*t+(2*a-5*b+4*c-d)*t*t+(-a+3*b-3*c+d)*t**3))
    if not closed:o.append(P[-1])
    return np.array(o)
class Ink:
    def __init__(s,w,h,z=2,seed=1,ox=0,oy=0,lw=1.):
        s.S=z*2;s.w,s.h=int(w*s.S),int(h*s.S);s.z=z;s.r=np.random.default_rng(seed);paint.rng=np.random.default_rng(seed);s.c=np.zeros((s.h,s.w,3),np.float32);s.a=np.zeros((s.h,s.w),np.float32);s.o=(ox,oy);s.lw=lw;s.n1=noise(s.h,s.w,90,4);s.n2=noise(s.h,s.w,14,3);s.f=[]
    def T(s,p):return (np.asarray(p,float)-np.array(s.o))*s.S
    def wob(s,q,k):
        n=len(q);a=np.cumsum(s.r.normal(0,1,(n,2)),0);a-=np.linspace(0,1,n)[:,None]*a[-1];kr=np.ones(9)/9;a=np.stack([np.convolve(np.pad(a[:,i],4,mode='edge'),kr,'valid') for i in(0,1)],1);return q+a*k*s.S*.16
    def line(s,P,w=2.2,c='#15110f',closed=0,sp=1,k=1.,taper=1,op=1):
        q=spl(P,closed) if sp else np.array(P,float);q=s.wob(s.T(q),k);col=hx(c);n=len(q);ph=s.r.uniform(0,6);W=w*s.S*s.lw;m=np.zeros((s.h,s.w),np.uint8)
        for i in range(n-1+(1 if closed else 0)):
            t=i/max(1,n-1);v=W*(.72+.42*math.sin(i*.13+ph)*math.sin(i*.041+ph*2))*(min(1,.35+4*t,.35+4*(1-t)) if taper and not closed else 1);a,b=q[i],q[(i+1)%n];cv2.line(m,(int(a[0]*8),int(a[1]*8)),(int(b[0]*8),int(b[1]*8)),255,max(1,int(round(v))),cv2.LINE_AA,3)
        s.put(m.astype(np.float32)/255*op,col)
    def put(s,m,col):s.c=s.c*(1-m[...,None])+col*m[...,None];s.a=np.maximum(s.a,m)
    def mask(s,P,sp=1,k=1.):
        q=s.wob(s.T(spl(P) if sp else np.array(P,float)),k);m=np.zeros((s.h,s.w),np.uint8);cv2.fillPoly(m,[(q*8).astype(np.int32)],255,cv2.LINE_AA,3);return m,q
    # wash: paper first, then color that pools at the edges and misses a little
    def shape(s,P,fill='#d9c7a4',w=2.4,sp=1,k=1.,hatch=None,wash=1.,paper='#e9dfc8',line=1,off=(1.5,1)):
        m,q=s.mask(P,sp,k);f=m.astype(np.float32)/255;s.put(f,hx(paper))
        if fill:
            g=np.roll(f,(int(off[1]*s.S),int(off[0]*s.S)),(0,1))*f;d=cv2.distanceTransform((m>127).astype(np.uint8),cv2.DIST_L2,3);e=np.exp(-d/(3.2*s.S));t=np.clip((.52+.62*s.n1+.34*e-.2*(s.n2>.7)*s.n2)*wash,0,1)*g;s.c=s.c*(1-t[...,None])+(s.c*.0+hx(fill)*(.86+.28*(1-e)[...,None]))*t[...,None]
        if hatch:
            for h in(hatch if isinstance(hatch,list) else [hatch]):s.hatch(m,*h)
        if line:
            q2=q;n=len(q);ph=s.r.uniform(0,6);W=w*s.S*s.lw;l=np.zeros((s.h,s.w),np.uint8)
            for i in range(n):v=W*(.74+.46*math.sin(i*.09+ph)*math.sin(i*.031+ph*2));a,b=q2[i],q2[(i+1)%n];cv2.line(l,(int(a[0]*8),int(a[1]*8)),(int(b[0]*8),int(b[1]*8)),255,max(1,int(round(v))),cv2.LINE_AA,3)
            s.put(l.astype(np.float32)/255,hx('#15110f'))
        return m
    # hatch(mask, where, angle, gap, reach): 'where' is the side the shadow falls on, as a direction
    def hatch(s,m,dx=1,dy=.3,ang=60,gap=6,reach=.5,w=1.15,c='#15110f'):
        ys,xs=np.nonzero(m>127)
        if len(xs)<20:return
        pr=xs*dx+ys*dy;lo,hi=pr.min(),pr.max();edge=hi-(hi-lo)*reach;yy,xx=np.mgrid[0:s.h:1,0:s.w:1] if 0 else (None,None)
        x0,x1,y0,y1=xs.min(),xs.max(),ys.min(),ys.max();L=math.hypot(x1-x0,y1-y0);a=math.radians(ang);ux,uy=math.cos(a),math.sin(a);nx,ny=-uy,ux;cx,cy=(x0+x1)/2,(y0+y1)/2;o=np.zeros((s.h,s.w),np.uint8);G=gap*s.S
        k=-L/2
        while k<L/2:
            k+=G*s.r.uniform(.6,1.4);b=s.r.uniform(-.06,.06);pp=None;t=-L/2
            while t<L/2:
                x=cx+nx*k+ux*t+nx*b*t*t/L*2;y=cy+ny*k+uy*t+ny*b*t*t/L*2;ix,iy=int(x),int(y);ok=0<=ix<s.w and 0<=iy<s.h and m[iy,ix]>127 and ix*dx+iy*dy>edge+s.r.normal(0,(hi-lo)*.05)
                if ok and pp:cv2.line(o,(int(pp[0]*8),int(pp[1]*8)),(int(x*8),int(y*8)),255,max(1,int(w*s.S*s.lw*s.r.uniform(.6,1.2))),cv2.LINE_AA,3)
                pp=(x,y) if ok else None;t+=3*s.S
        s.put(o.astype(np.float32)/255*.92,hx(c))
    def scrib(s,cx,cy,rx,ry,n=40,r=(7,14),w=2.,c='#15110f',a0=0,a1=6.283):
        for i in range(n):
            t,q=s.r.uniform(a0,a1),math.sqrt(s.r.random());x,y=cx+rx*q*math.cos(t),cy+ry*q*math.sin(t);z=s.r.uniform(*r);b=s.r.uniform(0,6.28);s.line([(x+z*math.cos(b+u)*(.6+u*.1),y+z*math.sin(b+u)*(.6+u*.1)) for u in np.linspace(0,5.4,8)],w,c,k=.5)
    def dot(s,x,y,r,c='#15110f',ry=None):s.shape([(x+r*math.cos(t),y+(ry or r)*math.sin(t)) for t in np.linspace(0,6.283,9)[:-1]],c,0,line=0,paper=c,k=.3)
    def eye(s,x,y,r,look=0,lid=0,iris='#15110f',sag=1):
        s.shape([(x-r*1.25,y+r*.1),(x-r*.6,y-r*.85),(x+r*.5,y-r*.8),(x+r*1.25,y),(x+r*.5,y+r*.8),(x-r*.6,y+r*.75)],None,2.2,paper='#f3ecd9');s.dot(x+look*r*.45,y+r*.08,r*.42,iris);s.dot(x+look*r*.45,y+r*.08,r*.18)
        if lid:s.shape([(x-r*1.4,y-r*.1),(x-r*.6,y-r*1.15),(x+r*.5,y-r*1.1),(x+r*1.4,y-r*.1),(x,y-r*(1-lid*1.5))],lid and '#b99a72',2.4)
        if sag:s.line([(x-r*1.1,y+r*1.1),(x,y+r*1.5),(x+r*1.1,y+r*1.05)],1.3);s.line([(x-r*.8,y+r*1.55),(x+r*.1,y+r*1.9),(x+r*.9,y+r*1.5)],1.)
    def hand(s,x,y,z=1,ang=0,fill='#b98a60',flip=1,curl=0,tint=None):
        # too big, all knuckles
        R=lambda p:(x+(p[0]*math.cos(ang)*flip-p[1]*math.sin(ang))*z,y+(p[0]*math.sin(ang)*flip+p[1]*math.cos(ang))*z);H=(1.,.35,55,4.5*max(.6,z),.4)
        for i,(bx,l,a) in enumerate([(-22,46,-.2),(-8,56,-.06),(7,54,.08),(20,42,.26)]):
            l*=(1-curl*.45);tx,ty=bx+math.sin(a)*l,24+math.cos(a)*l;s.shape([R(p) for p in[(bx-8,18),(bx-9+math.sin(a)*l*.5,24+l*.5),(tx-8,ty-4),(tx,ty+6),(tx+8,ty-4),(bx+9+math.sin(a)*l*.5,24+l*.5),(bx+8,18)]],tint if tint and i in(1,) or tint=='#7a3fb4' and curl<0 else fill,2.1);s.line([R((bx-5+math.sin(a)*l*.5,24+l*.48)),R((bx+5+math.sin(a)*l*.5,26+l*.5))],1.2)
        s.shape([R(p) for p in[(-24,-20),(-30,6),(-26,30),(0,36),(26,28),(26,0),(18,-22)]],fill,2.3,hatch=H);s.shape([R(p) for p in[(-24,-8),(-44,8),(-52,34),(-42,40),(-32,22),(-18,16)]],fill,2.2)
    # a closed hand, wrapped around whatever was drawn before it
    def fist(s,x,y,z=1,ang=0,fill='#b98a60',tint=None):
        R=lambda p:(x+(p[0]*math.cos(ang)-p[1]*math.sin(ang))*z,y+(p[0]*math.sin(ang)+p[1]*math.cos(ang))*z)
        s.shape([R(p) for p in[(-30,-34),(-40,0),(-32,36),(0,42),(24,36),(28,0),(22,-34),(-2,-42)]],fill,2.4,hatch=(1,.35,55,4.5*max(.6,z),.4))
        for i in range(4):s.shape([R(p) for p in[(-26,-34+i*18),(-4,-38+i*18),(26,-35+i*18),(34,-26+i*18),(26,-18+i*18),(-4,-20+i*18),(-24,-18+i*18)]],tint if tint and i==0 else fill,2.1)
        s.shape([R(p) for p in[(-34,-30),(-22,-46),(6,-48),(22,-40),(16,-28),(-6,-30),(-20,-14)]],fill,2.1)
    def out(s):
        W,H=int(s.w/2),int(s.h/2);a=cv2.resize(s.a,(W,H),interpolation=cv2.INTER_AREA);c=cv2.resize(s.c*s.a[...,None],(W,H),interpolation=cv2.INTER_AREA)/np.maximum(a,1e-3)[...,None];g=(c*np.array([.11,.59,.3],np.float32)).sum(2,keepdims=True);c=(g+(c-g)*.8)*np.array([.86,.9,.93],np.float32);return np.dstack([np.clip(c,0,255),a*255]).astype(np.uint8)
