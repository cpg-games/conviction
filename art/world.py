# the city, engraved. Clean drawing in, copper plate out: lines from the edges, tone from hatching, six colours.
# Big arcs cut it into fields; every field is hatched in its own direction and leans its own way, black, bone or ochre
import cv2,numpy as np,math,sys,os,json,re
import trip
from fine import BLACK,CHAR,BONE,WHITE,TAN,WOOD,OCHRE,RED,SLATE,PALE,hx,Ink
O='/home/claude/core/art/base'
def xdog(g,s=1.,k=1.7,p=16,e=.62,f=9):
    a=cv2.GaussianBlur(g,(0,0),s);b=cv2.GaussianBlur(g,(0,0),s*k);d=(1+p)*a-p*b;return np.clip(np.where(d>e,0,-np.tanh(f*(d-e))),0,1)
def plate(im,seed,size=330,n=22,gap=5.2,gam=.8,gain=1.12,lift=.04,keepred=1,field=1.,dabs=60,line=1.,box=None,night=0.,calm=None,back=.0,wob=2.2,edge=1.):
    r=np.random.default_rng(seed);n=max(n,1);h,w=im.shape[:2];src=im[...,:3].astype(np.float32);al=im[...,3].astype(np.float32)/255 if im.shape[2]==4 else np.ones((h,w),np.float32)
    # hands shake a little
    jx,jy=trip.bend(r,h,w,90,wob*3);src=trip.warp(src,jx,jy,1);al=trip.warp(al,jx,jy) if im.shape[2]==4 else al
    L=(src@np.array([.11,.59,.3],np.float32))/255;hsv=cv2.cvtColor(np.clip(src,0,255).astype(np.uint8),cv2.COLOR_BGR2HSV).astype(np.float32);Hu,Sa=hsv[...,0]*2,hsv[...,1]/255
    red=np.clip((Sa-.55)/.1,0,1)*(((Hu<16)|(Hu>344)))*(L>.1)*keepred;lit=np.clip((Sa-.42)/.12,0,1)*((Hu>=16)&(Hu<58))*np.clip((L-.42)/.12,0,1)
    red=cv2.GaussianBlur(red.astype(np.float32),(0,0),1.);lit=cv2.GaussianBlur(lit.astype(np.float32),(0,0),.8)
    cell,near,N=trip.fields(r,h,w,n,size);kd=r.choice([0,0,0,1,1,2,3],N);dl=np.array([0,-.2,.2,.07])[kd]*field+r.normal(0,.035,N);an=r.uniform(20,160,N);ds=dl[cell].astype(np.float32)
    # local contrast first, so every brick speaks
    lo=cv2.GaussianBlur(L,(0,0),26);T=np.clip(((L-lo)*1.55+lo)*gain+lift,0,1)**gam;n0=trip.fs(r,h,w,130);n1=trip.fs(r,h,w,30);T=np.clip(T+(n0-.5)*.24+(n1-.5)*.1+cv2.GaussianBlur(ds,(0,0),1.2)-night,0,1)
    st=trip.fs(r,h,w,2.4,40)*.6+trip.fs(r,h,w,1.6)*.4
    q=T+(st-.5)*.2;ramp=[(0,BLACK),(.16,'#211f24'),(.34,'#4a4a50'),(.5,SLATE),(.66,PALE),(.82,BONE),(1,WHITE)];c=np.empty((h,w,3),np.float32)
    xs=np.array([a for a,_ in ramp]);cs=np.stack([hx(b) for _,b in ramp]);warm=[(0,BLACK),(.18,'#2a221c'),(.36,'#57452f'),(.54,WOOD),(.7,TAN),(.84,BONE),(1,WHITE)];cw=np.stack([hx(b) for _,b in warm]);xw=np.array([a for a,_ in warm]);och=[(0,BLACK),(.2,'#2e2208'),(.42,'#7a5808'),(.64,OCHRE),(.82,'#d9b04a'),(1,WHITE)];co=np.stack([hx(b) for _,b in och]);xo=np.array([a for a,_ in och])
    if calm is not None:m=np.clip((np.arange(h)-calm)/26,0,1)[:,None];T=T*(1-m)+(T*.5+.13)*m;q=T+(st-.5)*.16
    qs=(np.floor(np.clip(q,0,.999)*9)/9+.055)*.6+np.clip(q,0,1)*.4;G=lambda x,y:np.stack([np.interp(qs,x,y[:,i]) for i in range(3)],2).astype(np.float32);A,B_,C=G(xs,cs),G(xw,cw),G(xo,co);wk=r.choice([0,1,1,2],N,p=[.42,.24,.22,.12])[cell] if 0 else None
    pick=r.random(N);w1=cv2.GaussianBlur((pick<.5).astype(np.float32)[cell],(0,0),1.2)[...,None];w2=cv2.GaussianBlur(((pick>.86)|(kd==3)).astype(np.float32)[cell],(0,0),1.2)[...,None]*.85*field;c=A*(1-w1)+B_*w1;c=c*(1-w2)+C*w2
    rr=np.clip(q*1.5+.12,0,1)[...,None];c=c*(1-red[...,None])+(hx('#3a0c0a')*(1-rr)+hx('#c2362a')*rr)*red[...,None];c=c*(1-lit[...,None])+(hx(OCHRE)*(1-q[...,None])+hx('#f3d68a')*q[...,None])*lit[...,None]
    # hatching: two crossed sets, swelling with the dark
    yy,xx=np.mgrid[0:h,0:w].astype(np.float32);sd=1-T;wv=(n0-.5)*46+(n1-.5)*9;ink=np.zeros((h,w),np.float32);a=np.radians(an)[cell]
    for da,cut,mx in((0,.34,.62),(1.15,.62,.6)):
        ph=(-xx*np.sin(a+da)+yy*np.cos(a+da)+wv*(1 if da==0 else -.6))/gap;d=np.abs(ph-np.floor(ph)-.5)*gap;wd=np.clip(sd-cut,0,1)*mx*gap*.72*(.75+.6*n1);ink=np.maximum(ink,np.clip((wd-d)/.75+.5,0,1)*np.clip((sd-cut)*9,0,1))
    ink*=np.clip((T-.1)/.12,0,1)*(1-lit*.8)
    e=np.maximum(xdog(L,1.05,p=22,e=.0+.5*np.clip(lo,0.05,1),f=16)*.0,0);gg=np.clip(cv2.GaussianBlur(L,(0,0),.7),0,1);D=cv2.GaussianBlur(gg,(0,0),1.)-cv2.GaussianBlur(gg,(0,0),2.4);ln=np.clip((-D*255-.9)/2.4,0,1);D2=cv2.GaussianBlur(gg,(0,0),2.2)-cv2.GaussianBlur(gg,(0,0),5.);ln=np.maximum(ln,np.clip((-D2*255-3.4)/3.5,0,1)*.9);ln*=np.clip(.55+(trip.fs(r,h,w,44)-.3)*1.3,.25,1)*line
    ink=np.clip(np.maximum(ink*.86,ln),0,1);c=c*(1-ink[...,None])+hx('#121014')*ink[...,None]
    hl=np.clip((D*255-1.6)/3,0,1)*np.clip((T-.35)*3,0,1)*.5;c+=(hx(WHITE)-c)*hl[...,None]
    # where two fields meet the plate slipped, just slightly
    sl=trip.stray(near,r,1.,.42,1.5)*.9*edge;c=c*(1-sl[...,None])+hx('#121014')*sl[...,None]
    c+=((trip.fs(r,h,w,1.4)-.5)*13)[...,None]
    if dabs:
        I=Ink(w/2.,h/2.,1,seed);I.c=np.clip(c,0,255);I.a=al.copy();I.ln=np.zeros((h,w),np.float32);x0,y0,x1,y1=box or (0,0,w,h);I.h,I.w=h,w;I.S=2.
        for i in range(dabs):
            x,y=r.uniform(x0,x1)/2,r.uniform(y0,y1)/2;t=T[min(h-1,int(y*2)),min(w-1,int(x*2))];bw=r.normal(0,34);a_=r.choice([0,.1,-.12,1.5,1.62,r.uniform(0,3)]);l=r.uniform(90,230);P=[(x+math.cos(a_)*l*q+r.normal(0,2),y+math.sin(a_)*l*q+q*q*bw) for q in(-.5,-.15,.2,.5)]
            cols=[[WHITE,BONE,PALE],[BONE,TAN]] if t>.5 else [[BLACK,CHAR],[SLATE,CHAR,PALE],[OCHRE,WOOD,OCHRE]];I.dab(P,r.uniform(20,58),cols[r.integers(len(cols))],load=.9,dry=1.2,op=.36)
        c=I.c
    # stand back: the people are the light in this picture
    if back:c=c*(1-back)+hx('#24232a')*back
    o=np.clip(c,0,255).astype(np.uint8);return np.dstack([o,np.clip(al*255,0,255).astype(np.uint8)]) if im.shape[2]==4 else o
def wet(c,seed,y0,k=.6,hz=452):
    r=np.random.default_rng(seed);h,w=c.shape[:2];o=c.copy();f=c[...,:3].astype(np.float32);n=h-y0;ref=cv2.resize(f[max(0,hz-int(n*1.15)):hz],(w,n))[::-1];ref=cv2.GaussianBlur(ref,(0,0),sigmaX=1.4,sigmaY=7);sh=(trip.fs(r,n,w,3,60)-.5)*10;yy,xx=np.mgrid[0:n,0:w].astype(np.float32);ref=cv2.remap(ref,xx+sh,yy,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
    p=.6*trip.fs(r,n,w,46,210)+.3*trip.fs(r,n,w,20,80)+.1*trip.fs(r,n,w,5,14);m=np.clip((p-.53)/.03,0,1)*k*np.clip(yy/20,0,1);ed=np.clip(1-np.abs(p-.535)/.012,0,1);g=f[y0:];ln=np.clip((.8-np.abs((yy/6.5)%1-.5)*6.5)/.8,0,1)*.35;q=g*(1-m[...,None])+(ref*.92+8)*m[...,None];q=q*(1-(m*ln)[...,None]);q=q*(1-ed[...,None]*.75);q+=(np.clip(1-np.abs(p-.548)/.006,0,1)*70*(trip.fs(r,n,w,30)>.5))[...,None];o[y0:,:,:3]=np.clip(q,0,255);return o
if __name__=='__main__':
    a=sys.argv[1:];W=lambda k:not a or k in a
    if W('street') or W('far') or W('props'):
        from build_art import FA,rast
    if W('street'):
        s=rast(FA['street'],1,'st');s=s if s.shape[2]==4 else np.dstack([s,np.full(s.shape[:2],255,np.uint8)]);print(s.shape)
        # the pavement is laid by hand: stones, not a floor
        r=np.random.default_rng(5);y=462;row=0
        while y<900:
            hh=int(11+(y-462)*.075);x=-int(r.uniform(0,60))
            while x<s.shape[1]:
                ww=int(hh*r.uniform(3.6,6.5));v=r.uniform(.84,1.14);q=s[y:y+hh-2,max(0,x):x+ww-3,:3].astype(np.float32);s[y:y+hh-2,max(0,x):x+ww-3,:3]=np.clip(q*v,0,255);s[y+hh-2:y+hh,max(0,x):x+ww,:3]=(s[y+hh-2:y+hh,max(0,x):x+ww,:3]*.62).astype(np.uint8);s[y:y+hh,max(0,x+ww-3):max(0,x+ww),:3]=(s[y:y+hh,max(0,x+ww-3):max(0,x+ww),:3]*.66).astype(np.uint8);x+=ww
            y+=hh;row+=1
        o=plate(s,12,size=300,n=34,gap=5.,gam=.72,gain=1.12,lift=.04,dabs=20,box=(0,130,s.shape[1],880),calm=446,back=.12,field=.85);o=wet(o,2,560);cv2.imwrite('/tmp/pic/street0.png',o[:,:1910]);cv2.imwrite('/tmp/pic/street1.png',o[:,1790:])
    if W('far'):cv2.imwrite('/tmp/pic/far.png',plate(rast(FA['far'],1,'fa')[...,:3],14,size=360,n=20,gap=5.4,gam=.8,gain=1.,lift=0.,dabs=10,night=.06,back=.2,box=(0,0,2300,300)))
    if W('props'):
        for n in ['barrel','hornoff','hornon','pole','table','front']+['win%d'%i for i in range(3)]+['flame%d'%i for i in range(6)]:
            p=f'/tmp/pic_prev/{n}.png';im=cv2.imread(p,-1);fl=n[:3]=='fla';q=plate(im,31,size=160,n=0 if n!='front' else 14,gap=4.2,gam=.8,gain=1.15,lift=.05 if n!='front' else 0,dabs=0,wob=.8,field=0,edge=0)
            if fl:q[...,:3]=(q[...,:3]*.35+im[...,:3]*.65).astype(np.uint8)
            if n[:3]=='win':q[...,:3]=(q[...,:3]*.7+im[...,:3]*.3).astype(np.uint8)
            cv2.imwrite(f'/tmp/pic/{n}.png',q)
    if W('yard'):
        from devils import yard,wallmasks
        y=rast(yard(),1,'yd')[...,:3] if 'rast' in globals() else None
        if y is None:from fight import rast as rs;y=rs(yard(),1,'yd')[...,:3]
        cv2.imwrite('/tmp/pic/yard.png',wallmasks(plate(y,13,size=330,n=20,gam=.78,gain=1.1,lift=.04,keepred=0,dabs=8,box=(0,60,1800,880),calm=440,back=.12,field=.85),(0,0),1))
    if W('fight'):
        b=cv2.imread('/tmp/vb/f_bg0.png')[...,:3];cv2.imwrite('/tmp/vb/f_bg.png',plate(b,15,size=430,n=17,gap=6.,gam=.85,gain=1.02,lift=.03,dabs=7,wob=1.6,calm=470,back=.3,field=.7))
        from devils import yard,wallmasks;from fight import rast as rs
        vb=(330,-40,1240,697);y=rs(yard(vb,1600,900),1,'yb')[...,:3];cv2.imwrite('/tmp/vb/y_bg.png',wallmasks(plate(y,16,size=430,n=15,gap=6.,gam=.8,gain=1.0,lift=.02,keepred=0,dabs=6,wob=1.6,calm=560,back=.3,field=.7),vb,1600/1240))
