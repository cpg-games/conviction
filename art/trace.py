# the sketch pen, taken off the page as strokes
import numpy as np,json,cv2,math
from skimage.morphology import skeletonize
a=np.load('/tmp/ska.npy')
im=cv2.imread('/mnt/user-data/uploads/96df62ae-image.jpg');g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY);bg=cv2.GaussianBlur(cv2.dilate(cv2.medianBlur(g,5),np.ones((25,25))),(0,0),20).astype(np.float32);faint=np.clip((.93-g/bg)/.2,0,1)
B=dict(head1=(205,355,392,540),head2=(538,1105,832,1424),sword=(846,1276,1026,1552),knife=(774,1553,1124,1750),fist=(240,1520,762,1806))
# things on the page that are not part of the drawing
CUT=dict(head1=[(380,0,392,600),(375,480,392,540)],head2=[(790,1105,832,1130)],sword=[(1020,0,1040,1450),(846,1270,920,1318)],knife=[(960,1540,1035,1590),(880,1540,930,1570)],fist=[(410,1500,500,1569),(425,1625,492,1680),(230,1500,300,1556),(760,1600,800,1810),(230,1500,300,1562)])
D={}
for k,(x0,y0,x1,y1) in B.items():
    m=(faint if k=='head1' else a).copy()
    for c in CUT[k]:m[c[1]:c[3],c[0]:c[2]]=0
    c=m[y0:y1,x0:x1];z=3;c=cv2.resize(c.astype(np.float32),None,fx=z,fy=z,interpolation=cv2.INTER_CUBIC);c=cv2.GaussianBlur(c,(0,0),1.6);b=c>(.45 if k=='head1' else .3)
    n,lab,st,_=cv2.connectedComponentsWithStats(b.astype(np.uint8),connectivity=8)
    for i in range(1,n):
        if st[i,4]<70:b[lab==i]=0
    dt=cv2.distanceTransform(b.astype(np.uint8),cv2.DIST_L2,5);dots=[]
    if k=='head2':
        for i in range(1,n):
            mx=dt[lab==i].max()
            if mx>9:ys,xs=np.nonzero(lab==i);dots.append([float(xs.mean()/z),float(ys.mean()/z),float(mx/z)]);b[lab==i]=0
    s=skeletonize(b);P=set(map(tuple,np.argwhere(s)));nb=lambda p:[(p[0]+i,p[1]+j) for i in(-1,0,1) for j in(-1,0,1) if (i or j) and (p[0]+i,p[1]+j) in P]
    paths=[];left=set(P)
    def walk(p):
        o=[p];left.discard(p);d=None
        while 1:
            q=[r for r in nb(o[-1]) if r in left]
            if not q:return o
            if len(o)>6:d=(o[-1][0]-o[-6][0],o[-1][1]-o[-6][1]);q.sort(key=lambda r:-((r[0]-o[-1][0])*d[0]+(r[1]-o[-1][1])*d[1])/math.hypot(r[0]-o[-1][0],r[1]-o[-1][1]))
            o.append(q[0]);left.discard(q[0])
    while left:
        e=[p for p in left if len([r for r in nb(p) if r in left])==1];o=walk(e[0] if e else next(iter(left)))
        if len(o)>9:
            q=np.array([[x/z,y/z] for y,x in o]);
            if len(q)>12:kr=np.ones(7)/7;q=np.stack([np.convolve(np.pad(q[:,i],3,mode='edge'),kr,'valid') for i in(0,1)],1)
            q=q[::4] if len(q)>12 else q[[0,-1]];paths.append(np.round(np.vstack([q,q[-1:]]),1).tolist())
    D[k]=dict(w=x1-x0,h=y1-y0,s=paths,dots=dots);print(k,len(paths),dots)
json.dump(D,open('sketches.json','w'))
