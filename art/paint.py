# turns drawn shapes into something that looks painted: gives them volume and light, then lays brush strokes from big to small
import cv2,numpy as np,subprocess,os
rng=np.random.default_rng(3)
def rast(svg,z,name='t'):
    open(f'/tmp/{name}{os.getpid()}.svg','w').write(svg);subprocess.run(['rsvg-convert','-z',str(z),f'/tmp/{name}{os.getpid()}.svg','-o',f'/tmp/{name}{os.getpid()}.png'],check=True);return cv2.imread(f'/tmp/{name}{os.getpid()}.png',cv2.IMREAD_UNCHANGED)
def noise(h,w,s,o=3):
    n=np.zeros((h,w),np.float32);a=1
    for k in range(o):
        q=max(2,int(s/2**k));n+=a*cv2.resize(rng.random((h//q+3,w//q+3)).astype(np.float32),(w,h),interpolation=cv2.INTER_CUBIC);a*=.5
    return (n-n.min())/(n.max()-n.min())
def orient(g,s):
    gx,gy=cv2.Sobel(g,cv2.CV_32F,1,0),cv2.Sobel(g,cv2.CV_32F,0,1);a,b,c=[cv2.GaussianBlur(q,(0,0),s) for q in(gx*gx,gx*gy,gy*gy)];return .5*np.arctan2(2*b,a-c)+np.pi/2
# a flat cut-out becomes a rounded body lit from one side
def volume(im,R,light=(-.62,-.55,.56),amb=.5,k=.95,warm=(8,2,-6)):
    a=im[...,3].astype(np.float32)/255;d=cv2.distanceTransform((a>.5).astype(np.uint8),cv2.DIST_L2,5);t=np.clip(d/R,0,1);H=np.sqrt(1-(1-t)**2)*R
    lum=cv2.GaussianBlur(cv2.cvtColor(im[...,:3],cv2.COLOR_BGR2GRAY).astype(np.float32),(0,0),R*.05+.6);H=cv2.GaussianBlur(H,(0,0),R*.12+.6)+lum*R*.0012
    nx,ny=-cv2.Sobel(H,cv2.CV_32F,1,0,scale=.125),-cv2.Sobel(H,cv2.CV_32F,0,1,scale=.125);n=np.sqrt(nx*nx+ny*ny+1);s=np.clip((nx*light[0]+ny*light[1]+light[2])/n,0,1.2)
    m=(amb+k*s)[...,None];o=im[...,:3].astype(np.float32)*m+np.array(warm,np.float32)*(1-s[...,None])*0+np.array([10,4,-4],np.float32)*(1-np.clip(s,0,1))[...,None];r=im.copy();r[...,:3]=np.clip(o,0,255);return r
def oil(im,layers=((26,.4),(13,.42),(6.5,.5),(3.4,.6)),jit=1.,relief=1.,under=(38,44,46)):
    h,w=im.shape[:2];src=im.astype(np.float32);cv=np.full_like(im,under);H=np.zeros((h,w),np.float32);g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY).astype(np.float32)/255;first=True
    for R,den in layers:
        ref=cv2.GaussianBlur(src,(0,0),R*.32);th=orient(cv2.GaussianBlur(g,(0,0),R*.3+.5),R*1.2);err=np.abs(ref-cv.astype(np.float32)).sum(2);err=cv2.GaussianBlur(err,(0,0),R*.4);st=R*den*1.15
        yy,xx=np.mgrid[0:h:st,0:w:st];X=np.clip(xx+rng.uniform(-.6,.6,xx.shape)*st,0,w-1).ravel();Y=np.clip(yy+rng.uniform(-.6,.6,xx.shape)*st,0,h-1).ravel();e=err[Y.astype(int),X.astype(int)]
        keep=np.ones(len(X),bool) if first else e>(30 if R>9 else 36 if R>5 else 34);idx=np.flatnonzero(keep);rng.shuffle(idx);nm=noise(h,w,90)*3.2
        for i in idx:
            x,y=float(X[i]),float(Y[i]);xi,yi=int(x),int(y);c=ref[yi,xi]+rng.normal(0,(7 if R>9 else 4)*jit)+rng.normal(0,(4.5 if R>9 else 2.4)*jit,3);l=R*rng.uniform(1.8,3.8);p=[(x,y)];a=th[yi,xi]+rng.normal(0,.14)+(nm[yi,xi]-1.6)*(.45 if e[i]<60 else .08)
            for s in range(4):
                nx,ny=p[-1][0]+np.cos(a)*l/4,p[-1][1]+np.sin(a)*l/4;ix,iy=int(nx),int(ny)
                if not(0<=ix<w and 0<=iy<h) or np.abs(ref[iy,ix]-ref[yi,xi]).sum()>70:break
                p.append((nx,ny));b=th[iy,ix];b+=np.round((a-b)/np.pi)*np.pi;a=.6*a+.4*b
            q=(np.array(p)*8).astype(np.int32).reshape(-1,1,2);t=max(1,int(R*rng.uniform(.65,1.05)));cv2.polylines(cv,[q],False,np.clip(c,0,255).tolist(),t,cv2.LINE_AA,3);hh=float(rng.uniform(.25,1));cv2.polylines(H,[q],False,hh,t,cv2.LINE_AA,3)
            if t>6:
                for o in(-.3,.05,.32):cv2.polylines(H,[q+np.array([[[int(-np.sin(a)*t*o*8),int(np.cos(a)*t*o*8)]]],np.int32)],False,hh*rng.uniform(.4,1.2),max(1,t//7),cv2.LINE_AA,3)
        first=False
    H=cv2.GaussianBlur(H+.25*noise(h,w,3,1),(0,0),.8);r=(cv2.Sobel(H,cv2.CV_32F,1,0)*.7+cv2.Sobel(H,cv2.CV_32F,0,1))*-6*relief;lum=.35+.65*cv.max(2).astype(np.float32)/255;return np.clip(cv.astype(np.float32)+(np.clip(r,-20,26)*lum)[...,None],0,255).astype(np.uint8)
# paint a cut-out: strokes spill into the empty part first, then a slightly ragged edge
def cutout(im,**k):
    a=im[...,3];b=im[...,:3].copy();m=(a<200).astype(np.uint8);r=max(4,int(min(im.shape[:2])*.012))
    f=b.astype(np.float32)*(a[...,None]>200);wt=(a>200).astype(np.float32)
    for s in(r*.5,r,r*3,r*9,r*30):
        F=cv2.GaussianBlur(f,(0,0),s);W=cv2.GaussianBlur(wt,(0,0),s)[...,None];q=F/np.maximum(W,1e-4);ok=(W>.02)&(wt[...,None]<.5);f=np.where(ok,q,f);wt=np.where(ok[...,0],1,wt)
    o=oil(np.clip(f,0,255).astype(np.uint8),**k);h,w=a.shape;ed=cv2.GaussianBlur(a.astype(np.float32)/255,(0,0),1.)+(noise(h,w,7,2)-.5)*.42;al=np.clip((ed-.36)*3.6,0,1)*255;return np.dstack([o,al.astype(np.uint8)])
def webp(im,q=82):
    import base64;ok,b=cv2.imencode('.webp',im,[cv2.IMWRITE_WEBP_QUALITY,q]);return 'data:image/webp;base64,'+base64.b64encode(b.tobytes()).decode()
