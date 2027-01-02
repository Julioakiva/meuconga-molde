# o pátio da festa (cenário do aplicativo), vazio: tira o Xangô do meio, acende uma porta grande no centro e aumenta o céu e o chão. python3 patio.py
import numpy as np,cv2
D='/tmp/claude-0/s/549310663634/scratchpad/historia/desenhos/';a=np.load(D+'xango-7-2-larga.npy').astype('float32');H,W=a.shape[:2];k=W/1620.;v=lambda x:int(round(x*k));r=np.random.default_rng(5)
C=a.copy();x0,x1=v(590),v(1030);m=(x0+x1)//2
E=a[:,2*x0-m-v(4):x0][:,::-1];D_=a[:,x1:2*x1-m+v(4)][:,::-1] # cada lado continua espelhado até o meio
w=v(34);L=np.zeros((H,x1-x0,3),'float32');n=x1-x0;u=np.arange(n);pe=np.clip((n/2+w-u)/(2*w),0,1)[None,:,None];e=np.zeros_like(L);d=np.zeros_like(L);e[:,:min(n,E.shape[1])]=E[:,:n];d[:,-min(n,D_.shape[1]):]=D_[:,-n:];L=e*pe+d*(1-pe)
y=np.arange(H)[:,None,None];C[:,x0:x1]=L
# céu do meio: onde estava a coroa e a cabeça, só o degradê (as estrelas voltam depois)
t=v(262);M=np.zeros((H,W),'uint8');M[:t,v(735):v(890)]=255;P=cv2.resize(a,(W//8,H//8),interpolation=cv2.INTER_AREA).clip(0,255).astype('uint8');I=cv2.inpaint(P,cv2.resize(M,(W//8,H//8),interpolation=cv2.INTER_NEAREST),5,cv2.INPAINT_TELEA);I=cv2.resize(cv2.GaussianBlur(I,(0,0),2),(W,H),interpolation=cv2.INTER_CUBIC).astype('float32');wm=cv2.GaussianBlur(M,(0,0),16).astype('float32')[...,None]/255
S_=a*(1-wm)+I*wm;c=np.clip((t-np.arange(H))/8.,0,1)[:,None,None];f=np.zeros((1,W,1),'float32');f[:,x0:x1]=1;C=C*(1-c*f)+S_*c*f
# a porta acesa no centro, entre as duas que já existem
Y,X=np.mgrid[0:H,0:W].astype('float32');px0,px1,py0,py1=v(762),v(858),v(452),v(652);cx=(px0+px1)/2;q=(X>px0)&(X<px1)&(Y>py0)&(Y<py1);g=np.exp(-(((X-cx)/v(70))**2+((Y-v(585))/v(120))**2));C+=(g*.55)[...,None]*np.array((235,132,48),'float32');por=np.array((255,176,84),'float32')*(.62+.45*np.exp(-((Y-v(600))/v(70))**2))[...,None];C=np.where(q[...,None],por,C);b=v(6)
for (xa,xb,ya,yb) in((px0-b,px0,py0-b,py1),(px1,px1+b,py0-b,py1),(px0-b,px1+b,py0-b,py0)):C[ya:yb,xa:xb]=(70,40,26)
C=C.clip(0,255)
# mais céu e mais chão
CI,BA=1000,820;topo=cv2.GaussianBlur(C[2:10].mean(0)[None],(0,0),40)[0];u=np.linspace(0,1,CI)[:,None,None]**.8;ceu=(topo[None]*(1-u)+np.array((4,7,26),'float32')*u)[::-1];ceu=ceu+r.normal(0,1.2,(CI,W,1)).astype('float32')
for _ in range(210):x,y_=int(r.integers(8,W-8)),int(r.integers(8,CI-8));cv2.circle(ceu,(x,y_),int(r.integers(1,4)),tuple(float(z) for z in np.array((235,240,255))*(.5+.5*r.random())),-1,cv2.LINE_AA)
chao=C[H-BA:H][::-1].copy();chao*=np.linspace(1,.55,BA)[:,None,None]
P_=np.vstack([ceu,C,chao]).round().clip(0,255).astype('uint8');np.save(D+'patio.npy',P_);print(P_.shape);cv2.imwrite(D+'../ver/patio2.jpg',cv2.resize(P_,None,fx=.42,fy=.42,interpolation=cv2.INTER_AREA)[...,::-1],[1,88])
