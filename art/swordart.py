# the sword, on its own: upright for the scenes, lying down for the street
import cv2,numpy as np
from folk import Ink
I=Ink(300,900,1.4,5,-150,-640,1.15);I.HALO=1.4;I.hissword(0,150,1.25,0,1.6,long=2.6);a=I.out()
ys,xs=np.where(a[...,3]>10);a=a[ys.min():ys.max()+1,xs.min():xs.max()+1];cv2.imwrite('/tmp/pic/sword2.png',a)
b=cv2.rotate(a,cv2.ROTATE_90_CLOCKWISE);k=340/b.shape[1];cv2.imwrite('/tmp/pic/sword.png',cv2.resize(b,None,fx=k,fy=k,interpolation=cv2.INTER_AREA));print(a.shape)
