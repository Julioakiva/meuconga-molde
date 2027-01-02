# junta a ampliação (traço firme) com a transparência que ele mandou pronta; separa as brasas do corpo. python3 pecas_obaluae.py
import numpy as np,cv2
from PIL import Image
S='/tmp/claude-0/s/549310663634/scratchpad/';Z=dict(triste=(150,500,860,1090,3),danca=(1100,30,1870,1090,2))
T=np.array(Image.open('/home/user/meuconga-molde/trabalho/elenco-quadrinho/historia-pipoca/obaluae-sem-fundo.webp').convert('RGBA')).astype('float32');R={}
for n,(x0,y0,x1,y1,E) in Z.items():
    p=T[y0:y1,x0:x1];H,W=p.shape[:2];al=np.clip((p[...,3]-9)/243.,0,1);q=p[...,:3]*al[...,None];al=cv2.resize(al,(W*E,H*E),interpolation=cv2.INTER_CUBIC).clip(0,1);q=cv2.resize(q,(W*E,H*E),interpolation=cv2.INTER_CUBIC);cor=q/np.maximum(al[...,None],.02);am=np.load(S+f'historia/desenhos/am-{n}.npy').astype('float32');w=cv2.GaussianBlur(cv2.erode((al>.985).astype('float32'),np.ones((2*E+1,2*E+1))),(0,0),.8*E)[...,None]
    c=np.clip(am*w+cor*(1-w),0,255);al=np.clip((al-.5)*1.06+.5,0,1) if False else al;x=np.dstack([c*al[...,None],al*255]).round().clip(0,255).astype('uint8');R[n]=x;print(n,x.shape)
x=R['triste'];c=x[...,:3].astype('float32');r,g,b=c[...,0],c[...,1],c[...,2];E=3
m=((r-b>64)&(r>150)&(r-g>26)&(x[...,3]>215)).astype('uint8');yy,xx=np.mgrid[0:x.shape[0],0:x.shape[1]]
m[(r-g<60)&(r-b<110)&(g>105)]=0 # palha não é brasa
m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((11,11),'uint8'));n_,l,s,ce=cv2.connectedComponentsWithStats(m);B=[]
for i in range(1,n_):
    X,Y,w,h,A=s[i];B.append((A,X,Y,w,h,ce[i]))
B.sort(key=lambda q:-q[0]);print('candidatas',[(int(A),int(c_[0]),int(c_[1]),int(w),int(h)) for A,X,Y,w,h,c_ in B[:40]])
np.savez(S+'historia/desenhos/obaluae-dele.npz',**R);np.save(S+'historia/desenhos/brasa-m.npy',m)
v=cv2.resize(c*1.,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA)
for k,(A,X,Y,w,h,c_) in enumerate(B[:40]):cv2.rectangle(v,(X//2-6,Y//2-6),((X+w)//2+6,(Y+h)//2+6),(255,40,40),2);cv2.putText(v,str(k),(X//2-6,Y//2-10),0,.7,(255,255,0),2)
cv2.imwrite(S+'historia/ver/brasas.jpg',v[...,::-1].clip(0,255).astype('uint8'),[1,90])
