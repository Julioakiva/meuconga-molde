# desenhos feitos no Flow: tira o fundo liso, encaixa a boca aberta em cima da fechada e põe a figura na cena
import os,math,numpy as np,cv2
from PIL import Image
LARG,ALT=1080,1920
def recorta(img): # fundo de uma cor só (azul-claro) vira transparente; o contorno preto fica inteiro
    a=np.asarray(img.convert('RGBA'));rgb=a[...,:3].copy();H,W=rgb.shape[:2]
    if (a[...,3]<250).mean()>.05:return rgb.astype('float32'),a[...,3].astype('float32')/255
    lab=cv2.cvtColor(rgb.astype('float32')/255,cv2.COLOR_RGB2LAB);m=max(6,W//60);topo=int(H*.55)
    borda=np.concatenate([lab[:m].reshape(-1,3),lab[:topo,:m].reshape(-1,3),lab[:topo,-m:].reshape(-1,3)]);c=np.median(borda,0);ok=np.sqrt(((borda-c)**2).sum(1))<14;c=borda[ok].mean(0) if ok.any() else c
    d=np.sqrt((((lab-c)*np.array([.75,1.15,1.15],'float32'))**2).sum(2));p=(d<15).astype('uint8');n,L,st,_=cv2.connectedComponentsWithStats(p,connectivity=4)
    b=set(L[0])|set(L[:,0])|set(L[:,-1]);dm=np.bincount(L.ravel(),d.ravel(),n)/np.maximum(1,st[:,4]);b|={k for k in range(1,n) if st[k,4]>W*H*.000016 and dm[k]<11};b.discard(0);fora=np.isin(L,list(b)).astype('uint8') # fundo de fora e o que aparece entre braço e corpo
    di=cv2.distanceTransform(1-fora,cv2.DIST_L2,5);de=cv2.distanceTransform(fora,cv2.DIST_L2,5);Li=lab[...,0];z=W/756;al=np.where(fora==1,0,1).astype('float32');fx=(di<=2.8*z)|((fora==1)&(de<=1.8*z));esc=Li<c[0]-4;tinta=np.clip((c[0]-Li)/max(10,c[0]-13),0,1);ramp=np.clip((d-6)/16,0,1)
    al=np.where(fx,np.where(esc,np.maximum(tinta,ramp*(fora==0)*.0),np.where(fora==1,0,ramp)),al);cor=rgb.astype('float32');al3=np.clip(al,.05,1)[...,None];fundo=cv2.cvtColor(np.float32([[c]]),cv2.COLOR_LAB2RGB)[0,0]*255;un=np.clip((cor-fundo*(1-al3))/al3,0,255);cor=np.where(fx[...,None],un,cor);return cor,al.astype('float32')
def encaixa(A,B): # B (boca aberta) alinhada com A (fechada); devolve A com só o pedaço que mudou
    ga,gb=[cv2.cvtColor(x.round().astype('uint8'),cv2.COLOR_RGB2GRAY) for x in(A,B)];H,W=ga.shape
    if gb.shape!=ga.shape:B=cv2.resize(B,(W,H),interpolation=cv2.INTER_AREA);gb=cv2.resize(gb,(W,H),interpolation=cv2.INTER_AREA)
    k=cv2.ORB_create(4000);p,q=k.detectAndCompute(ga,None),k.detectAndCompute(gb,None);mt=sorted(cv2.BFMatcher(cv2.NORM_HAMMING,True).match(p[1],q[1]),key=lambda m:m.distance)[:900];P,Q=np.float32([p[0][m.queryIdx].pt for m in mt]),np.float32([q[0][m.trainIdx].pt for m in mt]);M,ins=cv2.estimateAffinePartial2D(Q,P,ransacReprojThreshold=2.5)
    B=cv2.warpAffine(B,M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE);d=np.abs(cv2.GaussianBlur(A,(0,0),W/500)-cv2.GaussianBlur(B,(0,0),W/500)).max(2);return B,d,dict(escala=round(float(np.hypot(M[0,0],M[1,0])),4),dx=round(float(M[0,2]),1),dy=round(float(M[1,2]),1),pontos=int(ins.sum()),de=len(mt))
def aumenta(cor,al,k,q=.5): # tamanho de uso, com o traço firme
    x=np.dstack([cor*al[...,None],al*255]).astype('float32');h,w=al.shape;g=cv2.resize(x,(round(w*k),round(h*k)),interpolation=cv2.INTER_LANCZOS4 if k>1 else cv2.INTER_AREA)
    if k>1.05:g=g+(g-cv2.GaussianBlur(g,(0,0),1.6))*q
    A=np.clip(g[...,3],0,255);return np.dstack([np.clip(g[...,:3],0,A[...,None]),A]).round().astype('uint8')
class Boneco:
    """im = lista de versões (0 = boca fechada, 1 = aberta), já recortadas; K = pixels guardados por pixel do desenho; pts = pontos que se mexem"""
    def __init__(s,ims,K,pts=None,cab=(),piv=None):s.im=ims;s.K=K;s.h,s.w=ims[0].shape[0]/K,ims[0].shape[1]/K;s.n=list(pts or {});s.p=np.array([complex(*pts[k]) for k in s.n]) if pts else None;s.cab=cab;s.piv=piv
    def desenha(s,b,z,foco,pos,giro=0,cabeca=(0,0,0),mexe=None,resp=0,alfa=1.7):
        """z = pixels da tela por pixel do desenho; cabeca = (graus, dx, dy); resp = quanto o peito sobe"""
        im=s.im[min(b,len(s.im)-1)]
        if s.p is None or (cabeca==(0,0,0) and not mexe):
            g=math.radians(giro);c,n=math.cos(g)*z/s.K,math.sin(g)*z/s.K;fx,fy=foco[0]*s.K,foco[1]*s.K;e=1+resp;M=np.float32([[c,-n*e,pos[0]-c*fx+n*e*fy],[n,c*e,pos[1]-n*fx-c*e*fy]]);return np.clip(cv2.warpAffine(im,M,(LARG,ALT),flags=cv2.INTER_LINEAR if z<=s.K*1.05 else cv2.INTER_CUBIC,borderMode=cv2.BORDER_CONSTANT).astype('float32'),0,255)
        q=10;gy,gx=np.mgrid[0:ALT+q:q,0:LARG+q:q].astype('float64');V=((gx-pos[0])+1j*(gy-pos[1])/(1+resp))/z*np.exp(-1j*np.radians(giro))+complex(*foco);P=s.p.copy();g,dx,dy=cabeca
        for i,n in enumerate(s.n):
            if n in s.cab:P[i]=(P[i]-complex(*s.piv))*np.exp(1j*np.radians(g))+complex(*s.piv)+dx+1j*dy
            if mexe and n in mexe:P[i]+=complex(*mexe[n])
        f=V.ravel();d=np.abs(P[None]-f[:,None])**2+1e-3;W=d**-alfa;Ws=W.sum(1);pc=(W@P)/Ws;qc=(W@s.p)/Ws;a=(W*np.conj(P[None]-pc[:,None])*(s.p[None]-qc[:,None])).sum(1);a/=np.abs(a)+1e-9;V=(a*(f-pc)+qc).reshape(V.shape)
        M=lambda u:cv2.warpAffine(u.astype('float32'),np.float32([[q,0,0],[0,q,0]]),(LARG,ALT),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);return np.clip(cv2.remap(im,M(V.real*s.K),M(V.imag*s.K),cv2.INTER_LINEAR if z<=s.K*1.05 else cv2.INTER_CUBIC,borderMode=cv2.BORDER_CONSTANT).astype('float32'),0,255)
