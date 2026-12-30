# olhos fechados do rapaz, para antes e na hora do espirro: apaga o olho aberto com a cor da pele e desenha a pálpebra
import numpy as np,cv2
from nanquim import curva,TINTA
def _risco(im,K,P,e,cor=TINTA,fino=.35): # traço de pena que afina nas pontas
    P=curva(P,False,12)*K;n=len(P);m=np.zeros(im.shape[:2],'uint8')
    for j in range(n-1):
        for u in np.linspace(0,1,6,endpoint=False):q=P[j]+(P[j+1]-P[j])*u;v=(j+u)/(n-1);r=e*K/2*(fino+(1-fino)*min(1,min(v,1-v)*4.5));cv2.circle(m,(int(q[0]*16),int(q[1]*16)),max(6,int(r*16)),255,-1,cv2.LINE_AA,4)
    a=(cv2.GaussianBlur(m,(0,0),.6).astype('float32')/255)[...,None];im[...,:3]=(im[...,:3]*(1-a)+np.array(cor,'float32')*a).round().astype('uint8')
def fecha(im,K,olhos,modo): # olhos = [(canto esquerdo, canto direito, topo, base)]
    r=im.copy()
    for (ax,ay),(bx,by),topo,base in olhos:
        cx,cy=(ax+bx)/2,(topo+base)/2;g=np.degrees(np.arctan2(by-ay,bx-ax));m=np.zeros(im.shape[:2],'uint8');cv2.ellipse(m,(int(cx*K),int(cy*K)),(int(((bx-ax)/2+6)*K),int(((base-topo)/2+4)*K)),g,0,360,255,-1);x0,y0,x1,y1=[int(v*K) for v in(ax-24,topo-20,bx+24,base+24)]
        v_=r[y0:y1,x0:x1,:3].astype('float32');lum=v_.mean(2);w=((lum>178)&(cv2.dilate(m[y0:y1,x0:x1],np.ones((5,5),'uint8'))==0)).astype('float32');sg=11*K;q=cv2.GaussianBlur(v_*w[...,None],(0,0),sg)/(cv2.GaussianBlur(w,(0,0),sg)[...,None]+1e-4);s=np.clip(q,0,255) # só cor de pele, sem o preto dos cílios e do aro
        k=(cv2.GaussianBlur(m[y0:y1,x0:x1],(0,0),2.2).astype('float32')/255)[...,None];r[y0:y1,x0:x1,:3]=(r[y0:y1,x0:x1,:3]*(1-k)+s*k).round().astype('uint8');L=lambda u,v:(ax+(bx-ax)*u,ay+(by-ay)*u+v);esq=cx<580
        if modo=='mole': # pálpebra descida
            _risco(r,K,[L(.0,-1),L(.25,7),L(.55,9),L(.82,5),L(1,-2)],5.2);_risco(r,K,[L(.10,-9),L(.45,-6),L(.85,-10)],2.2,(150,88,66))
            for u in((.10,.26,.42) if esq else(.58,.74,.90)):p=L(u,7+2*np.sin(np.pi*u));_risco(r,K,[p,(p[0]+(-3.4 if esq else 3.4),p[1]+7)],2.6)
        else: # bem apertado: > <
            f=(bx,(ay+by)/2+1) if esq else (ax,(ay+by)/2+1);e=ax-2 if esq else bx+2
            for d in(-15,15):_risco(r,K,[(e,f[1]+d),((e+f[0])/2,f[1]+d*.52),f],7.0,fino=.5)
            for d in(-7,9):_risco(r,K,[(e-(5 if esq else -5),f[1]+d*1.1),(e+(6 if esq else -6),f[1]+d*.7)],2.2,(150,88,66))
    return r
CONF=[((496.5,836),(551,822),807,838),((618.5,810),(673,797.5),786,813)]
ASS=[((483.5,803),(543,808),781,818),((617,804),(673,803),780,818)]
def poe_nos(B): # confuso: 2 e 3 = olhos fechados (boca fechada, aberta); assustado: 2 = espirrando
    c,a=B['confuso'],B['assustado'];c.im=c.im[:2]+[fecha(c.im[b],c.K,CONF,'mole') for b in(0,1)];a.im=a.im[:2]+[fecha(a.im[1],a.K,ASS,'aperta')]
