# os cinco pratos desenhados por código (servem de reserva até chegarem os desenhos): pipoca, quiabo no dendê, canjica branca, acarajé e feijoada; e os grãos soltos de pipoca
import numpy as np,cv2,math
S='/tmp/claude-0/s/549310663634/scratchpad/pipoca/'
Z=2;LZ=np.array((-.46,-.62,.64),'float32');LZ/=np.linalg.norm(LZ);TI=np.array((34,18,14),'float32')
def ss(a,b,x):u=np.clip((x-a)/(b-a),0,1);return u*u*(3-2*u)
class Monte: # várias bolinhas/elipses: fica com a mais alta em cada ponto; guarda de quem é, e para onde a superfície olha
    def __init__(s,W,H):s.W,s.H=W*Z,H*Z;s.z=np.full((s.H,s.W),-1e9,'float32');s.id=np.full((s.H,s.W),-1,'int32');s.n=np.zeros((s.H,s.W,3),'float32');s.n[...,2]=1;s.lo=np.full((s.H,s.W),-1,'int32');s.k=0;s.cor=[]
    def bola(s,cx,cy,rx,ry,giro,z0,cor,novo=True,alt=None): # elipse com volume
        if novo:s.cor.append(cor)
        i=len(s.cor)-1;s.k+=1;cx,cy,rx,ry=cx*Z,cy*Z,rx*Z,ry*Z;alt=(alt*Z if alt else min(rx,ry));R=int(max(rx,ry))+2;x0,x1,y0,y1=max(0,int(cx-R)),min(s.W,int(cx+R)+1),max(0,int(cy-R)),min(s.H,int(cy+R)+1)
        if x0>=x1 or y0>=y1:return
        Y,X=np.mgrid[y0:y1,x0:x1].astype('float32');g=math.radians(giro);c,n=math.cos(g),math.sin(g);dx,dy=X-cx,Y-cy;u=(dx*c+dy*n)/rx;v=(-dx*n+dy*c)/ry;d=u*u+v*v;w=np.sqrt(np.clip(1-d,0,1));z=z0*Z+alt*w;m=(d<1)&(z>s.z[y0:y1,x0:x1])
        nx=(u*c/rx-v*n/ry)*alt;ny=(u*n/rx+v*c/ry)*alt;nz=np.maximum(w,.05);L=np.sqrt(nx*nx+ny*ny+nz*nz);N=np.dstack([nx/L,ny/L,nz/L])
        s.z[y0:y1,x0:x1][m]=z[m];s.id[y0:y1,x0:x1][m]=i;s.lo[y0:y1,x0:x1][m]=s.k;s.n[y0:y1,x0:x1][m]=N[m]
    def pinta(s,esp=3.2,vinco=.0,quente=None,brilho=.0,dureza=26,sombra=.50,chao=None,gran=0,seed=1,ocl=.35): # devolve RGBA (premultiplicado) já com o contorno de gibi
        m=(s.id>=0);C=np.zeros((s.H,s.W,3),'float32');P=np.array(s.cor,'float32').reshape(-1,3);C[m]=P[s.id[m]];n=s.n
        if gran:r=np.random.default_rng(seed);g=cv2.GaussianBlur(r.normal(0,1,(s.H,s.W)).astype('float32'),(0,0),2.2*Z);g/=g.std();gx=cv2.Sobel(g,cv2.CV_32F,1,0);gy=cv2.Sobel(g,cv2.CV_32F,0,1);n=n.copy();n[...,0]-=gx*gran;n[...,1]-=gy*gran;n/=np.linalg.norm(n,axis=2,keepdims=True)
        d=np.clip((n*LZ).sum(2),0,1);l=sombra+(1-sombra)*ss(.05,.78,d);z=np.where(m,s.z,0);f=cv2.GaussianBlur(z,(0,0),9*Z)/np.maximum(cv2.GaussianBlur(m.astype('float32'),(0,0),9*Z),.05);l*=1-ocl*ss(0,16*Z,f-z) # fundo entre os grãos mais escuro
        l3=l[...,None] if quente is None else l[...,None]+(1-l[...,None])*np.array(quente,'float32');X=C*l3+(255-C)*(.28*ss(.84,1,d))[...,None]
        if brilho:hv=LZ+np.array((0,0,1));hv=hv/np.linalg.norm(hv);e=np.clip((n*hv).sum(2),0,1)**dureza;X+=(255-X)*(brilho*e)[...,None]
        def borda(a,w):k=np.zeros(a.shape,'uint8');k[:,1:]|=a[:,1:]!=a[:,:-1];k[1:]|=a[1:]!=a[:-1];k=cv2.dilate(k,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(w,w)));return cv2.GaussianBlur(k.astype('float32'),(0,0),.55*Z)
        t=borda(s.id,max(1,int(esp*Z/1.6)));t=np.clip(t*1.15,0,1)*.88
        if vinco:t=np.maximum(t,borda(s.lo,Z)*vinco)
        A=cv2.GaussianBlur(cv2.dilate(m.astype('uint8'),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(int(esp*Z/2)*2+1,)*2)).astype('float32'),(0,0),.5*Z);X=np.where(m[...,None],X,TI);X=X*(1-t[...,None])+TI*t[...,None];return np.dstack([X*A[...,None],A*255])
def por(a,b):return a*(1-b[...,3:]/255)+b
def menor(a,w=None,h=None):return cv2.resize(a,(a.shape[1]//Z,a.shape[0]//Z),interpolation=cv2.INTER_AREA)
def elip(W,H,cx,cy,rx,ry,n=240,a=0,b=360):w=np.radians(np.linspace(a,b,n));return np.c_[cx+rx*np.cos(w),cy+ry*np.sin(w)]
def masc(W,H,P):m=np.zeros((H*Z,W*Z),'uint8');cv2.fillPoly(m,[np.round(np.array(P)*Z*16).astype('int32')],255,cv2.LINE_AA,4);return m.astype('float32')/255
def pena(a,P,esp,cor=TI,fecha=True):
    m=np.zeros(a.shape[:2],'uint8');cv2.polylines(m,[np.round(np.array(P)*Z*16).astype('int32')],fecha,255,max(1,int(esp*Z)),cv2.LINE_AA,4);k=m.astype('float32')[...,None]/255;c=np.append(np.array(cor,'float32'),255);return a*(1-k)+c*k
def nuvem(W,H,s,seed):r=np.random.default_rng(seed);g=cv2.GaussianBlur(r.normal(0,1,(H*Z,W*Z)).astype('float32'),(0,0),s*Z);return g/g.std()
def vaso(W,H,cx,cy,rx,ry,fundo,base,cor,seed=1,veio=0,aba=26,dentro=None,risco=None): # tigela vista um pouco de cima: (corpo atrás, aba da frente)
    Y,X=np.mgrid[0:H*Z,0:W*Z].astype('float32')/Z;a=np.zeros((H*Z,W*Z,4),'float32');w=np.radians(np.linspace(0,180,160));l=np.c_[cx+rx*np.cos(w),cy+ry*np.sin(w)];k=np.linspace(0,1,60);dire=np.c_[cx+rx-(rx-base)*k**1.9,cy+(fundo)*k];esq=dire*np.array((-1,1))+np.array((2*cx,0));bx=np.linspace(0,1,40);pe=np.c_[cx+base*np.cos(np.pi*bx),cy+fundo+base*.16*np.sin(np.pi*bx)];P=np.r_[[(cx-rx,cy)],[(cx+rx,cy)],dire,pe,esq[::-1]];m=masc(W,H,P)
    u=(X-cx)/rx;v=np.clip((Y-cy)/fundo,0,1.2);l=.62+.50*np.exp(-((u+.42)/.40)**2)-.34*ss(.25,1.05,u)-.20*v;c=np.array(cor,'float32')*l[...,None];g=nuvem(W,H,1.1,seed)*3.2+nuvem(W,H,7,seed+1)*5;c+=g[...,None]
    if veio:q=np.sin((Y+10*np.sin(X/130+1)+nuvem(W,H,20,seed+2)*9)/7.5)*veio;c+=q[...,None]*np.array((1,.72,.5),'float32')
    if risco:
        for yy,hh,cc in risco:
            b=np.abs((Y-cy)-(yy+ry*np.sqrt(np.clip(1-u*u,0,1))))<hh;c=np.where(b[...,None],np.array(cc,'float32')*l[...,None]*1.05,c)
    a=por(a,np.dstack([np.clip(c,0,255)*m[...,None],m*255]));a=pena(a,P[1:],5.2)
    m=masc(W,H,elip(W,H,cx,cy,rx,ry));c=np.array(cor,'float32')*(1.05+.16*np.exp(-((u+.5)/.4)**2)-.18*ss(.2,1,u))[...,None]+g[...,None]*.6;a=por(a,np.dstack([np.clip(c,0,255)*m[...,None],m*255]));a=pena(a,elip(W,H,cx,cy,rx,ry),5.2)
    i=masc(W,H,elip(W,H,cx,cy+2,rx-aba,ry-aba*.52));d=np.array(dentro if dentro else [x*.42 for x in cor],'float32')*(.72+.35*ss(cy-ry,cy+ry,Y))[...,None];a=por(a,np.dstack([np.clip(d,0,255)*i[...,None],i*255]));a=pena(a,elip(W,H,cx,cy+2,rx-aba,ry-aba*.52),3.4);return a
def frente(W,H,a,cx,cy,rx,ry,aba): # só a borda da frente, para passar por cima do que está dentro
    m=masc(W,H,elip(W,H,cx,cy,rx+4,ry+4))-masc(W,H,elip(W,H,cx,cy+2,rx-aba,ry-aba*.52));Y=np.mgrid[0:H*Z,0:W*Z][0]/Z;m=np.clip(m,0,1)*ss(cy-2,cy+14,Y.astype('float32'));return a*m[...,None]
def monta(W,H,cx,cy,rx,ry,aba,n,dome,seed): # lugares dentro da boca da tigela, de trás para a frente, fazendo um montinho
    r=np.random.default_rng(seed);L=[]
    for k in range(n):q=math.sqrt((k+.5)/n);a=k*2.39996+r.random()*.5;x,y=q*math.cos(a),q*math.sin(a);L.append((cx+x*(rx-aba-16),cy+y*(ry-aba*.52-6)-dome*(1-q*q)**.7,q,r.random(),r.random(),r.random()))
    return sorted(L,key=lambda p:p[1])
FORMA=((-.10,.06,.40),(.27,-.10,.33),(.02,-.36,.28),(-.38,-.20,.23),(.16,.30,.24),(-.28,.34,.17),(.48,.16,.15)) # bolhas desiguais: pipoca de verdade não é redonda
def grao(M,x,y,s,z0,r,cor=(255,243,212)): # uma pipoca: bolhas de tamanhos diferentes, sem miolo de flor
    g=r.random()*6.283;e=-1 if r.random()<.5 else 1;c,n=math.cos(g),math.sin(g);F=[(u+.07*(r.random()-.5),v+.07*(r.random()-.5),q*(.86+.30*r.random())) for u,v,q in FORMA if q>.2 or r.random()<.7];T=lambda u,v:(x+s*(u*e*c-v*n),y+s*(u*e*n+v*c));nv=True
    for u,v,q in F:px,py=T(u,v);M.bola(px,py,s*q,s*q*.94,0,z0+s*.16*r.random(),cor,nv);nv=False
    for _ in range(3):w=r.random()*6.28;d=.16+.22*r.random();px,py=T(d*math.cos(w),d*math.sin(w));M.bola(px,py,s*(.09+.05*r.random()),s*(.08+.05*r.random()),0,z0+s*.34,cor,False)
def casca(a,x,y,s,r): # a casquinha do milho: uma meia-lua fina
    g=(90 if r.random()<.5 else 270)+(r.random()-.5)*50;h=s*.13; # sempre em pé: deitada vira boca e a pipoca ganha cara
    t=np.linspace(-1.2,1.2,18);P=np.r_[np.c_[h*1.3*np.sin(t),-h*1.0*np.cos(t)],np.c_[h*1.3*np.sin(t),-h*.45*np.cos(t)][::-1]];c,n=math.cos(math.radians(g)),math.sin(math.radians(g));P=np.c_[x+P[:,0]*c-P[:,1]*n,y+P[:,0]*n+P[:,1]*c];H_,W_=a.shape[0]//Z,a.shape[1]//Z;m=masc(W_,H_,P)*(a[...,3]/255)*.95;k=m[...,None];a[...,:3]=a[...,:3]*(1-k)+np.array((206,132,40),'float32')*k;return pena(a,P,1.3,(104,54,16))
BAR=(188,92,54);OUT={};CX,CY,RX,RY=500,300,450,128
def pipoca():
    W,H=1000,700;r=np.random.default_rng(5);a=vaso(W,H,CX,CY,RX,RY,330,215,BAR,3,risco=[(64,5,(238,206,160)),(92,5,(238,206,160))]);b=frente(W,H,a,CX,CY,RX,RY,26);M=Monte(W,H);L=monta(W,H,CX,CY+6,RX,RY,26,128,150,8);K=[]
    for j,(x,y,q,u,v,w) in enumerate(L):s=78+24*u;z=j*2.2;grao(M,x,y-6,s,z,r,tuple(np.array((255,243,212))*(.95+.05*v)));K.append((x,y-6,s,z,w))
    q=M.pinta(2.6,.34,(.52,.34,.12),.10,20,.44,ocl=.50)
    for x,y,s,z,w in K:
        if w<.15:
            xx,yy=x+(w-.075)*s*2.2,y+(.075-w)*s*1.6;i=M.id[min(M.H-1,max(0,int(yy*Z))),min(M.W-1,max(0,int(xx*Z)))];j=M.id[min(M.H-1,max(0,int(y*Z))),min(M.W-1,max(0,int(x*Z)))]
            if i==j and i>=0:q=casca(q,xx,yy,s*.8,r)
    OUT['pipoca']=menor(por(por(a,q),b))
def quiabo():
    W,H=1000,600;r=np.random.default_rng(6);a=vaso(W,H,CX,CY-60,RX+16,RY+6,235,250,(134,78,40),13,veio=9,aba=34);cy=CY-60;b=frente(W,H,a,CX,cy,RX+16,RY+6,34);Y,X=np.mgrid[0:H*Z,0:W*Z].astype('float32')/Z
    m=masc(W,H,elip(W,H,CX,cy-4,RX-24,RY-16));g=nuvem(W,H,9,3);c=np.array((214,112,20),'float32')*(.80+.10*g+.25*ss(cy-RY,cy+RY,Y))[...,None];c+=(ss(1.1,2.0,g)*90)[...,None]*np.array((1,.9,.6),'float32');a=por(a,np.dstack([np.clip(c,0,255)*m[...,None],m*255]))
    L=monta(W,H,CX,cy-4,RX,RY,34,74,64,4)
    for j,(x,y,q,u,v,w) in enumerate(L): # rodelas de quiabo
        if w<.90:
            s=42+10*u;f=.62+.30*v;g=(w*400)%360;A=np.radians(np.arange(0,360,6));R_=s*(1+.13*np.cos(5*A));P0=np.c_[R_*np.cos(A),R_*np.sin(A)];c_,n_=math.cos(math.radians(g)),math.sin(math.radians(g));T=lambda P,dy=0:np.c_[x+(P[:,0]*c_-P[:,1]*n_),y+dy+(P[:,0]*n_+P[:,1]*c_)*f]
            for d in(13,):m=masc(W,H,T(P0,d));a=por(a,np.dstack([np.ones((H*Z,W*Z,1),'float32')*np.array((74,112,34),'float32')*m[...,None],m*255]));a=pena(a,T(P0,d),2.6)
            m=masc(W,H,T(P0));C_=np.array((128,172,58),'float32')*(.86+.22*v);a=por(a,np.dstack([np.ones((H*Z,W*Z,1),'float32')*C_*m[...,None],m*255]));m=masc(W,H,T(P0*.80));a=por(a,np.dstack([np.ones((H*Z,W*Z,1),'float32')*np.array((206,222,128),'float32')*m[...,None],m*255]));a=pena(a,T(P0),3.0)
            for k in range(5):
                t=math.radians(72*k+0);B=np.c_[np.cos(A)*s*.20+s*.44,np.sin(A)*s*.15];cc,nn=math.cos(t),math.sin(t);B=np.c_[B[:,0]*cc-B[:,1]*nn,B[:,0]*nn+B[:,1]*cc];m=masc(W,H,T(B));a=por(a,np.dstack([np.ones((H*Z,W*Z,1),'float32')*np.array((250,244,206),'float32')*m[...,None],m*255]));a=pena(a,T(B),1.5,(92,104,40))
        else: # camarão
            A=np.linspace(-.3,3.9,40);R1=34+6*u;E=np.linspace(1,.35,40)*13;cxs,cys=x+R1*np.cos(A),y-6+R1*.72*np.sin(A);nx,ny=np.cos(A),np.sin(A)*.72;P=np.r_[np.c_[cxs+nx*E,cys+ny*E],np.c_[cxs-nx*E,cys-ny*E][::-1]];m=masc(W,H,P);a=por(a,np.dstack([np.ones((H*Z,W*Z,1),'float32')*np.array((244,140,88),'float32')*m[...,None],m*255]));a=pena(a,P,2.8)
            for k in range(6,38,6):a=pena(a,[(cxs[k]+nx[k]*E[k],cys[k]+ny[k]*E[k]),(cxs[k]-nx[k]*E[k],cys[k]-ny[k]*E[k])],1.6,(150,58,30),False)
    for x,y,g,s in((330,cy-62,-24,1.),(520,cy-98,12,1.1),(676,cy-52,34,.95)): # quiabos inteiros por cima
        u=np.linspace(0,1,60);w=(20*np.sin(np.pi*np.clip(u*.86+.10,0,1))**.7)*s;xs=(u-.5)*200*s;c_,n_=math.cos(math.radians(g)),math.sin(math.radians(g));R=lambda xx,yy:np.c_[x+xx*c_-yy*n_,y+xx*n_+yy*c_];P=np.r_[R(xs,-w+10*np.sin(u*2.4)),R(xs,w+10*np.sin(u*2.4))[::-1]];m=masc(W,H,P);l=(.80+.30*np.exp(-((Y-y+6)/13)**2))[...,None];a=por(a,np.dstack([np.clip(np.array((104,152,48),'float32')*l,0,255)*m[...,None],m*255]));a=pena(a,P,3.6)
        for k in(-.45,.05,.5):a=pena(a,R(xs[4:-3],(w*k+10*np.sin(u*2.4))[4:-3]),1.6,(58,92,28),False)
        Q=R(np.array((-104,-122,-122,-104))*s,np.array((-9,-6,8,12))*s);m=masc(W,H,Q);a=por(a,np.dstack([np.ones((H*Z,W*Z,1),'float32')*np.array((84,118,40),'float32')*m[...,None],m*255]));a=pena(a,Q,2.8)
    OUT['quiabo']=menor(por(a,b))
def canjica():
    W,H=1000,640;r=np.random.default_rng(7);a=vaso(W,H,CX,CY-60,RX-10,RY,300,190,(244,246,250),23,aba=24,dentro=(222,218,210),risco=[(40,4,(150,176,214))]);cy=CY-60;b=frente(W,H,a,CX,cy,RX-10,RY,24);m=masc(W,H,elip(W,H,CX,cy,RX-40,RY-16));a=por(a,np.dstack([np.ones((H*Z,W*Z,1),'float32')*np.array((246,240,226),'float32')*m[...,None],m*255]));M=Monte(W,H)
    for j,(x,y,q,u,v,w) in enumerate(monta(W,H,CX,cy,RX-10,RY,24,250,62,9)):M.bola(x,y,25+5*u,17+4*v,w*180,j*.9,tuple(np.array((255,251,238))*(.95+.05*v)))
    OUT['canjica']=menor(por(por(a,M.pinta(2.2,0,(.30,.26,.16),.30,40,.60,ocl=.42)),b))
def acaraje():
    W,H=1000,560;a=np.zeros((H*Z,W*Z,4),'float32');r=np.random.default_rng(8);cy=330
    for k,(rx,ry,dy,c) in enumerate(((450,128,26,(150,70,40)),(450,128,0,(196,100,58)),(372,98,-4,(164,80,46)))):
        m=masc(W,H,elip(W,H,CX,cy+dy,rx,ry));X=np.mgrid[0:H*Z,0:W*Z][1].astype('float32')/Z;l=(1.10-.30*ss(300,950,X))[...,None];a=por(a,np.dstack([np.clip(np.array(c,'float32')*l+nuvem(W,H,3,40+k)[...,None]*4,0,255)*m[...,None],m*255]));a=pena(a,elip(W,H,CX,cy+dy,rx,ry),4.6 if k<2 else 2.6)
    M=Monte(W,H)
    for j,(x,y,s) in enumerate(((300,262,122),(700,262,122),(500,214,126),(392,330,124),(618,334,126))):M.bola(x,y,s,s*.80,0,j*46,(224,128,44),alt=s*.9)
    OUT['acaraje']=menor(por(a,M.pinta(4.6,0,(.16,.06,0),.14,16,.50,gran=.40,seed=4,ocl=.25)))
def feijoada():
    W,H=1000,760;r=np.random.default_rng(9);a=vaso(W,H,CX,CY-40,RX-36,RY+14,330,300,(150,74,46),33,aba=26,risco=[(70,4,(96,42,26))]);cy=CY-40;Y,X=np.mgrid[0:H*Z,0:W*Z].astype('float32')/Z
    for s in(-1,1): # alças
        A=np.linspace(-1.35,1.35,40);P=np.r_[np.c_[CX+s*(RX-58+74*np.cos(A)),cy+120+66*np.sin(A)],np.c_[CX+s*(RX-58+38*np.cos(A)),cy+120+32*np.sin(A)][::-1]];m=masc(W,H,P);h=np.dstack([np.ones((H*Z,W*Z,1),'float32')*np.array((136,64,38),'float32')*m[...,None],m*255]);h=pena(h,P,5);a=h*(1-a[...,3:]/255)+a
    b=frente(W,H,a,CX,cy,RX-36,RY+14,26);m=masc(W,H,elip(W,H,CX,cy+2,RX-66,RY-2));g=nuvem(W,H,12,5);c=np.array((46,22,20),'float32')*(1+.25*g)[...,None];a=por(a,np.dstack([np.clip(c,0,255)*m[...,None],m*255]));M=Monte(W,H)
    for j,(x,y,q,u,v,w) in enumerate(monta(W,H,CX,cy+2,RX-44,RY+12,26,230,38,10)):M.bola(x,y,25+5*u,16+4*v,w*180,j*.8,(64+18*u,30+10*v,40+12*w))
    a=por(a,M.pinta(2.4,0,None,.75,60,.44,ocl=.35))
    for x,y,s,f in((330,cy-26,58,.72),(430,cy+34,54,.66),(640,cy-34,60,.74),(560,cy+46,50,.62)): # rodelas de linguiça
        for d,cc in((16,(122,38,26)),(0,(196,72,48))):m=masc(W,H,elip(W,H,x,y+d,s,s*f));a=por(a,np.dstack([np.ones((H*Z,W*Z,1),'float32')*np.array(cc,'float32')*m[...,None],m*255]));a=pena(a,elip(W,H,x,y+d,s,s*f),3.2)
        for k in range(9):q,w=r.random()**.5*.72,r.random()*6.28;m=masc(W,H,elip(W,H,x+s*q*math.cos(w),y+s*f*q*math.sin(w),5+4*r.random(),4+3*r.random(),20));a=por(a,np.dstack([np.ones((H*Z,W*Z,1),'float32')*np.array((246,196,160),'float32')*m[...,None],m*255]))
    for x,y,rx,ry,g in((500,cy-44,70,42,-10),(720,cy+22,58,38,16)): # pedaços de carne
        P=elip(W,H,0,0,rx,ry,14)*(1+.10*np.sin(np.arange(14)*2.3))[:,None];c_,n_=math.cos(math.radians(g)),math.sin(math.radians(g));P=np.c_[x+P[:,0]*c_-P[:,1]*n_,y+P[:,0]*n_+P[:,1]*c_]
        for d,cc in((14,(84,36,28)),(0,(150,76,58))):Q=P+np.array((0,d));m=masc(W,H,Q);a=por(a,np.dstack([np.ones((H*Z,W*Z,1),'float32')*np.array(cc,'float32')*m[...,None],m*255]));a=pena(a,Q,3.2)
        for k in(-.35,.05,.4):a=pena(a,[(x-rx*.6,y+ry*k),(x+rx*.55,y+ry*(k-.12))],2.,(206,140,116),False)
    for x,y,g in((620,cy-66,-28),(660,cy-58,16)): # folha de louro
        u=np.linspace(0,1,40);w=19*np.sin(np.pi*u)**.8;xs=(u-.5)*130;c_,n_=math.cos(math.radians(g)),math.sin(math.radians(g));R=lambda xx,yy:np.c_[x+xx*c_-yy*n_,y+xx*n_+yy*c_];P=np.r_[R(xs,-w),R(xs,w)[::-1]];m=masc(W,H,P);a=por(a,np.dstack([np.ones((H*Z,W*Z,1),'float32')*np.array((92,134,62),'float32')*m[...,None],m*255]));a=pena(a,P,2.8);a=pena(a,R(xs,xs*0),1.6,(48,78,34),False)
    OUT['feijoada']=menor(por(a,b))
def soltos():
    r=np.random.default_rng(21)
    for k in range(8):M=Monte(260,260);grao(M,130,130,132,0,r);a=M.pinta(4.0,.42,(.52,.34,.12),.12,20,.46,ocl=.22);yy_,xx_=np.mgrid[:a.shape[0],:a.shape[1]].astype('float32')/Z;m_=np.exp(-((xx_-130-(r.random()-.5)*56)**2+(yy_-130-(r.random()-.5)*50)**2)/(2*17**2))[...,None]*.42*a[...,3:]/255;a[...,:3]=a[...,:3]*(1-m_)+np.array((226,158,62),'float32')*m_;OUT[f'g{k}']=menor(a) # só um fundinho dourado, sem risco
def grande(): # a pipoca grande do final, sem casquinha (para não parecer um rosto)
    r=np.random.default_rng(3);M=Monte(480,480);s=262;cor=(255,244,216)
    for j,(u,v,q,z) in enumerate(((-.12,.10,.38,0),(.26,-.04,.33,6),(-.02,-.34,.30,2),(-.42,-.14,.24,-6),(.20,.34,.25,4),(-.30,.40,.19,-8),(.50,.20,.17,-6),(.36,-.38,.18,-4),(-.30,-.40,.15,-4))):M.bola(240+s*u,240+s*v,s*q,s*q*.95,0,z,cor,j==0)
    for w in range(9):a=r.random()*6.28;d=.20+.24*r.random();M.bola(240+s*d*math.cos(a),240+s*d*math.sin(a),s*(.055+.045*r.random()),s*(.05+.04*r.random()),r.random()*90,s*.27,cor,False)
    OUT['grande']=menor(M.pinta(5.0,.42,(.52,.34,.12),.12,20,.46,ocl=.30))
if __name__=='__main__': # pratos_cod.py nome | pratos_cod.py folha
    import sys,glob,os
    if sys.argv[1]!='folha':
        cv2.setNumThreads(1);globals()[sys.argv[1]]();np.savez(S+f'desenhos/cod-{sys.argv[1]}.npz',**{k:np.clip(v,0,255).round().astype('uint8') for k,v in OUT.items()});print(sys.argv[1],'ok',flush=True);sys.exit()
    for f in glob.glob(S+'desenhos/cod-*.npz'):
        z=np.load(f);OUT.update({k:z[k].astype('float32') for k in z.files})
    F=np.zeros((1180,2060,3),'float32')+np.array((150,186,214),'float32')
    def cola(im,x,y,s=1.):
        im=cv2.resize(im,None,fx=s,fy=s,interpolation=cv2.INTER_AREA);h,w=im.shape[:2];q=F[y:y+h,x:x+w];q[:]=q*(1-im[...,3:]/255)+im[...,:3]
    for (k,x,y) in(('pipoca',10,0),('quiabo',690,20),('canjica',1370,10),('acaraje',10,520),('feijoada',690,500)):k in OUT and cola(OUT[k],x,y,.68)
    for k in range(8):f'g{k}' in OUT and cola(OUT[f'g{k}'],1390+160*(k%4),560+170*(k//4),.66)
    cv2.imwrite(S+'ver/pratos-cod.jpg',np.clip(F,0,255)[...,::-1],[1,90]);print(sorted(OUT))
