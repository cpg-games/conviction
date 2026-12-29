import cv2,glob,os,json,re
from paint import webp
O={};Q={'far':58,'yard':58,'tunnel':58,'street0':60,'street1':60,'end':74,'poster':86,'coast':86}
def q(n):
    if n in Q:return Q[n]
    if re.match('(lake|iron|frost)\\d',n):return 52
    if re.match('f_(h\\d|e\\d|ario)_',n):return 46
    if n[:2]=='f_':return 58
    if n[:2] in('b_','bb'):return 62
    if n[:3] in('me_','mb_'):return 56
    return 72
def sm(i,k):return cv2.resize(i,None,fx=k,fy=k,interpolation=cv2.INTER_AREA)
for f in sorted(glob.glob('/tmp/pic/*.png')):
    n=os.path.basename(f)[:-4]
    if n in('m','m1','m2','kid','end0'):continue
    i=cv2.imread(f,-1)
    if n[:7]=='cv_reed':i[...,:3]=(i[...,:3]*[.46,.66,.62]).astype('uint8')
    if n[:3] in('me_','mb_'):i=sm(i,.8)
    if re.match('f_(h\\d|e\\d|ario)_',n):i=sm(i,.8)
    if n[:2]=='b_' or n[:3]=='bb_':i=sm(i,.85)
    O[n]=webp(i,q(n))
for f in glob.glob('/tmp/gear/*.png'):
    n=os.path.basename(f)[:-4];i=cv2.imread(f,-1)
    if n[:3] in('hm_','cm_','gm_'):i=sm(i,.8)
    i=sm(i,.85) if n[:3] in('hb_','cb_','gb_') else i;O[n]=webp(i,58)
for f in glob.glob('/tmp/foe/*.png'):O['x_'+os.path.basename(f)[:-4]]=webp(sm(cv2.imread(f,-1),.92),62)
for a,b,k in(('fbg','f_bg',60),('ffoe','f_foe',74),('ybg','y_bg',60),('yfoe','y_foe',74),('fme0','f_me0',66),('fme1','f_me1',66),('pbg','p_bg',60)):O[a]=webp(cv2.imread(f'/tmp/vb/{b}.png',-1 if b[-2:]!='bg' else 1),k)
open('../src/painted.js','w').write('// built by art/*.py and art/pack.py. The painted look\nconst PIC='+json.dumps(O)+';\n');print(len(O),sum(map(len,O.values()))//1000,'KB')
g={}
for k,v in O.items():r=re.match('[a-z]+_?h?',k)[0];g[r]=g.get(r,0)+len(v)//1000
print(sorted(g.items(),key=lambda x:-x[1])[:24])
t=open('flatart_full.js').read();F=json.loads(re.search(r'const FLA=(\{.*\});\n',t)[1]);wn=re.search(r'const WNS=.*;\n',t)[0];F={}
im=lambda k:'<img alt="" draggable="false" src="'+webp(cv2.imread(f'/tmp/cards/{k}.png'),68)+'">'
# w_: the wrench. The same card with a sword is i_
for f in glob.glob('/tmp/cards/*.png'):
    k=os.path.basename(f)[:-4]
    if k[:2]=='m_':F['i_'+k[2:]]=im(k)
    elif k in('slash','follow','smash'):F['w_'+k]=im(k)
    else:F['i_'+k]=im(k)
open('../src/flatart.js','w').write('// card pictures, and where the windows are\nconst FLA='+json.dumps(F,ensure_ascii=False)+';\n'+wn);print(len(F),sum(map(len,F.values()))//1000,'KB')
