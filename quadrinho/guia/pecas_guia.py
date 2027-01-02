# peças de "É a guia ou é o guia?": a tia (boca aberta e fechada no mesmo corpo), as contas da guia, o Exu Orixá, o Exu guardião, a mão com a pemba e o celular
import numpy as np,cv2,os
from PIL import Image,ImageDraw
S='/tmp/claude-0/s/549310663634/scratchpad/';X={}
def pre(C,a):return np.dstack([C.astype('float32')*(a[...,None].astype('float32')/255),a.astype('float32')]).round().clip(0,255).astype('uint8')
Z=[np.load(S+f'sab/novos/tia{k}-4x.npz') for k in(0,1)];H=np.load(S+'guia/ver/H.npy');C1=Z[1]['C'].astype('float32');a1=Z[1]['a'];T=cv2.warpAffine(Z[0]['C'].astype('float32'),H,(1152,2048),flags=cv2.INTER_CUBIC)
m=np.zeros((2048,1152),'float32');cv2.ellipse(m,(587,857),(92,60),0,0,360,1,-1,cv2.LINE_AA);m=cv2.GaussianBlur(m,(0,0),9)[...,None];C0=C1*(1-m)+T*m
s_=slice(385,2048),slice(55,1095);X['tia0'],X['tia1']=pre(C0,a1)[s_],pre(C1,a1)[s_]
z=np.load(S+'sab/novos/exu-4x.npz');X['exuo']=pre(z['C'],z['a'])[122:1962,100:1036]
X['boia']=np.load(S+'impossivel/desenhos/boia.npz')['a'][304:1968,126:918]
z=np.load(S+'sab/novos/pemba-4x.npz');X['pemba']=pre(z['C'],z['a'])[660:2048,180:1152]
e=np.load(S+'trancarua/cache/exucapa.npy');y,x=np.where(e[...,3]>30);e=e[y.min()-4:y.max()+5,x.min()-4:x.max()+5].astype('float32')
if float((e[::5,::5,:3].max(2)-e[::5,::5,3]).max())>4:e[...,:3]*=e[...,3:]/255
X['exug']=cv2.resize(e,None,fx=.52,fy=.52,interpolation=cv2.INTER_AREA).round().clip(0,255).astype('uint8')
def conta(cor,n=120): # uma conta de guia: bolinha com luz, sombra e contorno de gibi
    k=3;N=n*k;yy,xx=np.mgrid[0:N,0:N].astype('float32');c=N/2;r=N*.455;d=np.hypot(xx-c,yy-c);L=np.clip(1-np.hypot(xx-c+.30*r,yy-c+.34*r)/(1.55*r),0,1)[...,None];cor=np.array(cor,'float32');q=cor*(.52+.62*L)+np.clip(L-.62,0,1)*120;q=np.clip(q,0,255)
    b=np.clip(1-np.hypot((xx-c+.34*r)/1.25,yy-c+.40*r)/(.17*r),0,1)[...,None]**.6;q=q*(1-b)+255*b;b=np.clip(1-abs(np.hypot(xx-c,yy-c)-.80*r)/(.07*r),0,1)[...,None]*np.clip((xx+yy-2*c)/(1.6*r),0,1)[...,None]*.35;q=q*(1-b)+np.array((255,236,220),'float32')*b
    o=np.clip((d-(r-.13*r))/(.03*r),0,1)[...,None];q=q*(1-o)+np.array((34,16,14),'float32')*o;a=np.clip((r-d)/k+.5,0,1);f=(xx>c-.0*r);z=np.dstack([q*a[...,None],a*255]);return cv2.resize(z,(n,n),interpolation=cv2.INTER_AREA).round().clip(0,255).astype('uint8')
X['c0'],X['c1'],X['c2']=conta((246,238,226)),conta((206,34,30)),conta((255,196,60))
k=3;w,h=800,1640;im=Image.new('RGBA',(w*k,h*k),(0,0,0,0));d=ImageDraw.Draw(im);d.rounded_rectangle((0,0,w*k-1,h*k-1),104*k,fill=(14,14,18,255));d.rounded_rectangle((9*k,9*k,(w-9)*k,(h-9)*k),96*k,outline=(120,124,136,255),width=4*k);d.rounded_rectangle((28*k,28*k,(w-28)*k,(h-28)*k),78*k,fill=(0,0,0,0));im=im.resize((w,h),Image.LANCZOS);t=np.array(im).astype('float32');t[...,:3]*=t[...,3:]/255;X['tel']=t.round().astype('uint8')
im=Image.new('L',(w*k,h*k),0);ImageDraw.Draw(im).rounded_rectangle((26*k,26*k,(w-26)*k,(h-26)*k),80*k,fill=255);X['telm']=np.array(im.resize((w,h),Image.LANCZOS))
np.savez(S+'guia/guia.npz',**X);print({k:v.shape for k,v in X.items()})
L=[]
for k in X:
    if k=='telm':continue
    q=X[k].astype('float32');s=min(420/q.shape[0],300/q.shape[1],1);q=cv2.resize(q,None,fx=s,fy=s,interpolation=cv2.INTER_AREA);t=np.full((430,q.shape[1]+8,3),(96,128,150),'float32');y=(430-q.shape[0])//2;t[y:y+q.shape[0],4:4+q.shape[1]]=t[y:y+q.shape[0],4:4+q.shape[1]]*(1-q[...,3:]/255)+q[...,:3];L.append(t)
Image.fromarray(np.hstack(L).clip(0,255).astype('uint8')).save(S+'guia/ver/pecas.jpg',quality=88)
