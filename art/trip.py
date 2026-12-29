# colour that does not obey the drawing. Big arcs cut the picture into fields; each field has its own light, dark and middle,
# and runs through people and walls alike. The black line is a loaded brush: fat, thin, gone, and never exactly on the edge
import cv2,numpy as np,math
H=lambda c:np.array([int(c[i:i+2],16) for i in(5,3,1)],np.float32)
#       dark      middle    light
WARM=[('#4a1712','#d9603c','#f6b88a',.2),('#5a3418','#e2a468','#f8e2bc',.15),('#6a3c0c','#f0ac34','#fbe49a',.18),('#0f3350','#2f97d0','#a6e0ee',.15),('#141f44','#2a5a9c','#86b4d8',.07),('#33100f','#9c3228','#e08a62',.1),('#2c3212','#9aa03a','#e2dc8a',.11),('#3a2836','#c9b8ac','#fbf2e2',.07)]
GOV=[('#2a0a0a','#b02a20','#f08a5c',.42),('#3a1408','#d8582e','#f8c07a',.24),('#141830','#3a4a8a','#c88aa0',.1),('#4a2a0a','#e0a030','#fbe6a0',.12),('#1c0a16','#7a1a30','#e06a50',.12)]
def fs(r,h,w,a,b=None):
    b=b or a;return cv2.resize(r.random((max(2,int(h/a)+2),max(2,int(w/b)+2))).astype(np.float32),(w,h),interpolation=cv2.INTER_CUBIC)
def fields(r,h,w,n,size,edge=1.):
    # arcs, not straight cuts: each is the rim of a circle far bigger than the picture. Done at a quarter size
    q=max(1,int(min(h,w)/420));hh,ww=h//q+1,w//q+1;yy,xx=np.mgrid[0:hh,0:ww].astype(np.float32);xx*=q;yy*=q;wx,wy=(cv2.GaussianBlur(fs(r,hh,ww,60/q*size/300),(0,0),4)-.5)*size*.05,(cv2.GaussianBlur(fs(r,hh,ww,60/q*size/300),(0,0),4)-.5)*size*.05
    idx=np.zeros((hh,ww),np.int64);near=np.full((hh,ww),1e9,np.float32)
    for k in range(n):
        x,y,a,R=r.uniform(-.05*w,1.05*w),r.uniform(-.05*h,1.05*h),r.uniform(0,6.283),size*float(r.choice([.55,.8,1.3,2.4,5.]));d=np.hypot(xx+wx-(x+math.cos(a)*R),yy+wy-(y+math.sin(a)*R))-R;idx=idx*2+(d>0);idx%=1000003;near=np.minimum(near,np.abs(d)+(1e9 if k%5==4 else 0))
    u,inv=np.unique(idx,return_inverse=True);inv=inv.reshape(hh,ww).astype(np.float32);return cv2.resize(inv,(w,h),interpolation=cv2.INTER_NEAREST).astype(np.int32),cv2.resize(near,(w,h)),len(u)
def recolor(c,r,size,k=.6,pal=WARM,n=11,lo=.0,sat=1.,weight=None):
    h,w=c.shape[:2];cell,near,N=fields(r,h,w,n,size);p=np.array([q[3] for q in pal]);p/=p.sum();ch=r.choice(len(pal),N,p=p);kk=np.clip(r.normal(k,.24,N),lo,.95).astype(np.float32)
    L=cv2.GaussianBlur(c@np.array([.11,.59,.3],np.float32),(0,0),max(.6,size/160))/255;L=np.clip((L-.04)*1.12+(fs(r,h,w,size/3)-.5)*.16,0,1)
    D,M,T=[np.stack([H(q[i]) for q in pal])[ch][cell] for i in range(3)];t=L[...,None];o=np.where(t<.42,D+(M-D)*(t/.42),M+(T-M)*((t-.42)/.58));
    if sat<1:g=(o@np.array([.11,.59,.3],np.float32))[...,None];o=g+(o-g)*sat
    m=kk[cell]
    if weight is not None:m=m*weight
    # one colour drags a little into the next
    e=cv2.GaussianBlur(m,(0,0),max(.8,size/220))[...,None];return c*(1-e)+o*e,cell,near,(M,D)
def bristle(r,h,w,z):
    f=.55*fs(r,h,w,3*z,20*z)+.45*fs(r,h,w,1.6*z);return np.clip(f,0,1)
def warp(q,dx,dy,bv=0):
    h,w=q.shape[:2];yy,xx=np.mgrid[0:h,0:w].astype(np.float32);return cv2.remap(q,xx+dx,yy+dy,cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT if bv==0 else cv2.BORDER_REFLECT)
def soft(r,h,w,a,k):return (cv2.GaussianBlur(fs(r,h//4+1,w//4+1,a/4),(0,0),a/14)-.5)*k
def bend(r,h,w,a,k):return cv2.resize(soft(r,h,w,a,k),(w,h)),cv2.resize(soft(r,h,w,a,k),(w,h))
# a thin even line becomes a brush: swollen here, starved there, gone in places
def brushline(ln,r,z,fat=3.4,gap=.24):
    h,w=ln.shape;K=lambda q:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*int(q)+1,)*2);a=cv2.dilate(ln,K(max(1,z*.55)));b=cv2.dilate(ln,K(z*fat*.55));c=cv2.dilate(ln,K(z*fat));n=fs(r,h,w,64*z);g=fs(r,h,w,110*z);br=bristle(r,h,w,z)
    m=np.maximum(np.maximum(ln,a),np.maximum(b*np.clip((n-.36)/.12,0,1),c*np.clip((n-.62)/.14,0,1)));m=cv2.GaussianBlur(m,(0,0),.55*z)
    m=np.clip((m-.30-.34*(br-.5))/.22,0,1);return m*np.clip((g-gap)/.07,0,1)
# the rims of the fields, drawn here and there with the same brush
def stray(near,r,z,amount=.36,wd=1.6):
    h,w=near.shape;n=fs(r,h,w,90*z);v=wd*z*(.5+1.9*fs(r,h,w,50*z));br=bristle(r,h,w,z);return np.clip((v-near)/(.8*z)+.5-(br-.5)*.9,0,1)*np.clip((n-(1-amount))/.05,0,1)

# a few long sweeps of the arm that belong to nothing: they cross the figure and leave
def sweeps(r,h,w,z,n,box,wd=5.,cap=9e9):
    x0,y0,x1,y1=box;m=np.zeros((h,w),np.uint8);S=min(cap,max(x1-x0,y1-y0))
    for i in range(n):
        x,y=r.uniform(x0,x1),r.uniform(y0,y1);a=r.uniform(0,6.283);k=r.normal(0,2.6)/S;L=S*r.uniform(.35,1.05);N=90;ph=r.uniform(0,6);W=wd*z*r.uniform(.5,1.3);p=(x,y)
        for j in range(N):
            t=j/N;a+=k*L/N+r.normal(0,.012);q=(p[0]+math.cos(a)*L/N,p[1]+math.sin(a)*L/N);v=W*(.35+.65*abs(math.sin(ph+t*4.2)))*min(1,7*t+.12,5*(1-t)+.1);cv2.line(m,(int(p[0]*8),int(p[1]*8)),(int(q[0]*8),int(q[1]*8)),255,max(1,int(round(v))),cv2.LINE_AA,3);p=q
    f=m.astype(np.float32)/255;br=bristle(r,h,w,z);return np.clip((f-.3-.4*(br-.5))/.25,0,1)
MUTE=[('#0c1a1e','#5a5a3c','#e8c98a',.3),('#160f1c','#8a4a3e','#f2c49a',.28),('#0a1614','#3f6a62','#cfe0b4',.2),('#1a0f0c','#a8662c','#ffe2a0',.22)]
HERO=[('#0f3350','#2f97d0','#a6e0ee',.24),('#0c2c30','#3d9a92','#c2e8d0',.2),('#6a3c0c','#f0ac34','#fbe49a',.19),('#141f44','#2a5a9c','#86b4d8',.1),('#5a3418','#e2a468','#f8e2bc',.13),('#4a1712','#d9603c','#f6b88a',.08),('#2c3212','#9aa03a','#e2dc8a',.06)]
# the world, cut by the same arcs as the people in it. Streets keep their dark; only the light parts take colour
def place(im,seed,size=430,k=.5,look='trip',sat=.86,line=.2,lean=12,n=17,jit=1.1):
    import paint;r=np.random.default_rng(seed);h,w=im.shape[:2];c=im[...,:3].astype(np.float32);paint.rng=np.random.default_rng(seed)
    c,cell,near,_=recolor(c,r,size,k if look=='trip' else .62,WARM if look=='trip' else MUTE,n,0,sat)
    if look=='soft':
        c+=np.dstack([fs(r,h,w,190)-.5 for _ in range(3)])*np.array([40,22,44],np.float32);jx,jy=bend(r,h,w,150,44);c=warp(c,jx,jy,1);c=paint.oil(np.clip(c,0,255).astype(np.uint8),((40,.38),(22,.4),(10,.34)),jit=1.7,relief=1.6).astype(np.float32)
    else:
        jx,jy=bend(r,h,w,240,lean);c=warp(c,jx,jy,1);c=paint.oil(np.clip(c,0,255).astype(np.uint8),((20,.42),(10,.5),(5,.5)),jit=jit,relief=1.2).astype(np.float32)
        l=np.maximum(stray(near,r,1.15,line,1.9),sweeps(r,h,w,1.1,int(w/170),(0,0,w,h),6.,520))*.86;c=c*(1-l[...,None])+H('#120e0c')*l[...,None]
    o=im.copy();o[...,:3]=np.clip(c,0,255);return o
