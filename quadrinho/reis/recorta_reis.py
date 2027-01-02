# tira o fundo azul dos desenhos ampliados e faz as peças: rapaz com a caixa (boca fechada e aberta), os três Reis, o defumador e as bolas de Natal
import sys,numpy as np,cv2
S='/tmp/claude-0/s/549310663634/scratchpad/';O=S+'reis/desenhos/';sys.path.insert(0,S+'copo');sys.path.insert(0,S+'reis')
from PIL import Image
import flow
def rgba(c,a):return np.dstack([np.clip(c*a[...,None],0,a[...,None]*255),a*255]).round().clip(0,255).astype('uint8') # cor vezes transparência
def ver(a,cor=(150,60,140)):a=a.astype('float32');return (a[...,:3]+np.array(cor,'float32')*(1-a[...,3:]/255)).clip(0,255).astype('uint8')
R={}
for n in sys.argv[1:]:
    if n=='rapaz':
        I=[np.load(O+f'g-rapaz{k}.npy') for k in(0,1)];F=[flow.recorta(Image.fromarray(i)) for i in I];A,B=[f[0].astype('float32') for f in F];a0,a1=[f[1].astype('float32') for f in F];H,W=a0.shape;K=3
        def pontos(x):g=cv2.cvtColor(x.round().clip(0,255).astype('uint8'),cv2.COLOR_RGB2GRAY);m=np.zeros(g.shape,'uint8');cv2.rectangle(m,(300*K,10*K),(600*K,360*K),255,-1);return cv2.SIFT_create(5000).detectAndCompute(g,m)
        p,q=pontos(A),pontos(B);mt=[m for m,n_ in cv2.BFMatcher().knnMatch(p[1],q[1],k=2) if m.distance<.72*n_.distance];P,Q=np.float32([p[0][m.queryIdx].pt for m in mt]),np.float32([q[0][m.trainIdx].pt for m in mt]);M,ins=cv2.estimateAffinePartial2D(Q,P,ransacReprojThreshold=2.2*K);print('pontos',len(mt),'certos',int(ins.sum()),'escala',round(float(np.hypot(M[0,0],M[1,0])),4),'anda',M[:,2].round(1))
        B=cv2.warpAffine(B,M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE);b=np.clip(cv2.warpAffine(a1,M,(W,H),flags=cv2.INTER_LINEAR),0,1);np.savez(O+'_rapaz-alinha.npz',A=A.round().clip(0,255).astype('uint8'),B=B.round().clip(0,255).astype('uint8'),a=(a0*255).round().astype('uint8'),b=(b*255).round().astype('uint8'))
        f0,f1=rgba(A,a0),rgba(B,b);mk=np.zeros((H,W),'uint8');cv2.ellipse(mk,(int(400*K),int(262*K)),(int(104*K),int(142*K)),0,0,360,255,-1);mk=(cv2.GaussianBlur(mk,(0,0),5*K).astype('float32')/255)[...,None];f1=(f0*(1-mk)+f1*mk).round().astype('uint8');np.savez(O+'rapaz-caixa.npz',f0=f0,f1=f1);d=np.abs(cv2.GaussianBlur(ver(f0).astype('float32'),(0,0),4)-cv2.GaussianBlur(ver(f1).astype('float32'),(0,0),4)).max(2);R['rapaz']=np.hstack([ver(f0),ver(f1),np.repeat(np.clip(d*3,0,255)[...,None],3,2).astype('uint8')])
        x0,y0,x1,y1=[v*K for v in(199,296,295,411)];bo=f0[y0:y1,x0:x1].astype('float32');m=np.zeros(bo.shape[:2],'uint8');cv2.circle(m,(int((247-199)*K),int((363-296)*K)),int(45*K),255,-1);cv2.rectangle(m,(int((247-199-16)*K),0),(int((247-199+16)*K),int(40*K)),255,-1);bo*=(cv2.GaussianBlur(cv2.dilate(m,np.ones((7,7))),(0,0),1).astype('float32')/255)[...,None];G={'bola_v':bo}
        al=np.maximum(bo[...,3:],1)/255;hsv=cv2.cvtColor((bo[...,:3]/al/255).clip(0,1),cv2.COLOR_RGB2HSV)
        for n_,dh,s_,v_ in(('bola_d',44,.92,1.16),('bola_a',210,.80,1.05)):h=hsv.copy();h[...,0]=(h[...,0]+dh)%360;h[...,1]*=s_;h[...,2]=np.clip(h[...,2]*v_,0,1);c=cv2.cvtColor(h,cv2.COLOR_HSV2RGB)*255;G[n_]=np.dstack([c*al,bo[...,3]])
        cap=np.zeros(bo.shape[:2],'float32');cap[:int(24*K)]=1;cap=cv2.GaussianBlur(cap,(0,0),2)[...,None]
        for n_ in('bola_d','bola_a'):G[n_]=(bo*cap+G[n_]*(1-cap)).astype('float32')
        np.savez(O+'bolas.npz',**{k:v.round().clip(0,255).astype('uint8') for k,v in G.items()});R['bolas']=np.hstack([ver(v,(40,90,60)) for v in G.values()])
    else:
        i=np.load(O+f'g-{n}.npy');c,a=flow.recorta(Image.fromarray(i));r=rgba(c,a.astype('float32'));np.save(O+('reis.npy' if n=='reis' else 'turibulo.npy'),r);R[n]=ver(r);print(n,r.shape)
for k,v in R.items():e=min(1,1500/max(v.shape[:2]));cv2.imwrite(S+f'reis/ver/corte-{k}.jpg',cv2.resize(v,None,fx=e,fy=e,interpolation=cv2.INTER_AREA)[...,::-1],[1,91])
print('ok')
