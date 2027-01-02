# Iemanjá de frente, desenho dele (iemanja-frente-1, já sem fundo): d = dançando (para a roda), a = acolhendo. python3 iemanja_frente.py
import numpy as np,cv2
S='/tmp/claude-0/s/549310663634/scratchpad/';D='/home/user/meuconga-molde/trabalho/elenco-quadrinho/historia-pipoca/'
b=cv2.imread(D+'iemanja-frente-1-sem-fundo.webp',cv2.IMREAD_UNCHANGED)[...,[2,1,0,3]].astype('float32');e=b.shape[1]/2000.;R={};v=[]
for n,(x0,x1) in dict(a=(150,720),d=(1160,1900)).items():
    q=b[:,int(x0*e):int(x1*e)].copy();al=q[...,3]/255;nb,l,s,_=cv2.connectedComponentsWithStats((al>.10).astype('uint8'));m=l==1+np.argmax(s[1:,4]);fica=cv2.GaussianBlur(cv2.dilate(m.astype('uint8'),np.ones((5,5),'uint8')).astype('float32'),(0,0),1.);al=al*np.clip(fica,0,1);solto=int(((l>0)&~m).sum())
    P=np.dstack([q[...,:3]*al[...,None],al*255]);ys,xs=np.where(al>.05);P=P[ys.min():ys.max()+1,xs.min():xs.max()+1];k=1848/P.shape[0];P=cv2.resize(P,None,fx=k,fy=k,interpolation=cv2.INTER_CUBIC).clip(0,255);P[...,:3]=np.minimum(P[...,:3],P[...,3:]);H,W=P.shape[:2]
    pe=P[int(H*.965):,:,3]>200;px=np.where(pe.any(0))[0];R['iemanja_'+n]=P.round().astype('uint8')
    for t,f in(('.5',.5),('.25',.25)):R['iemanja_'+n+t]=cv2.resize(P,None,fx=f,fy=f,interpolation=cv2.INTER_AREA).round().astype('uint8')
    R['x_iemanja_'+n]=np.array([px.mean()/W,.992]);print(n,P.shape,'pés em',R['x_iemanja_'+n].round(3),'soltos',solto)
    for c in((26,22,52),(150,84,44)):f=np.full(P.shape[:2]+(3,),c,'float32')*(1-P[...,3:]/255)+P[...,:3];v.append(cv2.resize(f,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA))
np.savez(S+'historia/desenhos/iemanja-frente.npz',**R);cv2.imwrite(S+'historia/ver/iemanja-frente.jpg',np.hstack(v)[...,::-1].clip(0,255).astype('uint8'),[1,90]);print(np.hstack(v).shape)
