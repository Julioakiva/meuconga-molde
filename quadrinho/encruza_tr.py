# encruzilhada de noite, desenhada por código: céu, lua atrás da nuvem, casinhas ao longe, duas estradas de terra que se cruzam e velas nos cantos
from danca_tr import *
from pecas_tr import _nuvem
W_,H_=1240,2140;HZ=1075 # horizonte
def _chao():
    r=np.random.default_rng(12);f=Folha(W_,H_,61,1);yy_,xx_=np.mgrid[0:H_,0:W_].astype('float32');n=_nuvem(63,H_,W_);f.a[:]=1;d=np.clip((yy_-HZ)/(H_-HZ),0,1)[...,None];f.c[:]=(np.array([44,42,54],'float32')*(1-d)+np.array([62,42,38],'float32')*d)*(1+.13*n[...,None]+.02*f.fino[...,None])
    vx=620;terra=(150,108,80)
    def beira(P,amp):P=np.array(P,float);P[:,0]+=r.normal(size=len(P))*amp;P[:,1]+=r.normal(size=len(P))*amp*.35;return P
    X0,X1=(lambda y:vx-26-(y-HZ)*.52),(lambda y:vx+26+(y-HZ)*.52);ys=np.linspace(HZ+2,H_+10,16);longa=curva(np.vstack([beira([(X0(y),y) for y in ys],6),beira([(X1(y),y) for y in ys[::-1]],6)]),True,6)
    xs=np.linspace(-20,W_+20,14);atrav=curva(np.vstack([beira([(x,1372+10*math.sin(x/170)) for x in xs],8),beira([(x,1604+12*math.sin(x/190+1)) for x in xs[::-1]],8)]),True,6)
    ma,mb=f._m(longa),f._m(atrav);m=np.maximum(ma,mb);luz=1.10-.34*np.clip(np.abs(xx_-620)/760,0,1)-.20*np.clip((HZ+240-yy_)/240,0,1);f.tinta(m,terra,.10,.22,luz)
    for q,mm in((longa,mb),(atrav,ma)): # contorno só onde uma estrada não entra na outra
        g=Folha(W_,H_,64,1);g.pena(q,7,True,treme=1.6);f._poe(TINTA,g.a*(1-(mm>.5)))
    for _ in range(46): # marcas de roda e riscos no chão
        y=HZ+40+(H_-HZ-60)*r.random();k=(y-HZ)/(H_-HZ);x=vx+r.choice([-1,1])*(40+300*k)*(.35+.6*r.random());L=(18+60*r.random())*(.4+k);f.pena([(x,y),(x+(x-vx)*.10*k,y+L)],1.6+2.6*k,cor=(96,62,44))
    for _ in range(40):x,y=r.random()*W_,1385+r.random()*200;L=30+70*r.random();f.pena([(x,y),(x+L,y+3*r.normal())],2.6,cor=(102,66,46))
    for _ in range(70): # pedrinhas
        y=HZ+60+(H_-HZ-60)*r.random()**.8;k=(y-HZ)/(H_-HZ);x=r.random()*W_;R=(3+9*r.random())*(.4+k);f.forma(bola(x,y,R*1.4,R),(118,98,88),2.2 if R>4 else 0,mancha=.05)
    fora=(m<.5)
    for _ in range(420): # capim
        y=HZ+16+(H_-HZ-10)*r.random();x=r.random()*W_;k=(y-HZ)/(H_-HZ)
        if not fora[min(H_-1,int(y)),min(W_-1,int(x))]:continue
        for j in range(3):a=(j-1)*.34+.2*r.normal();L=(14+44*k)*(.6+.6*r.random());f.pena(curva([(x+j*4*k,y),(x+j*4*k+a*L*.45,y-L*.6),(x+j*4*k+a*L,y-L)],n=5),2.0+3.2*k,cor=(26,34,34) if r.random()<.6 else (48,60,50))
    al=np.clip((yy_-HZ+3)/6,0,1);mor=curva([(-20,HZ+20),(-20,930),(110,895),(250,950),(400,985),(560,1010),(700,1012),(850,975),(980,915),(1110,880),(1260,925),(1260,HZ+20)],True);g=Folha(W_,H_,65,1);g.forma(mor,(34,38,62),7,mancha=.08)
    def casa(x,y,w,h,ac): # casinha com a janela acesa
        g.forma(reta([(x,y),(x+w,y),(x+w,y-h),(x,y-h)]),(52,48,64),5,mancha=.05);g.forma(reta([(x-12,y-h+3),(x+w+12,y-h+3),(x+w-10,y-h-.52*w),(x+10,y-h-.52*w)]) if w>100 else reta([(x-10,y-h+3),(x+w+10,y-h+3),(x+w/2,y-h-.55*w)]),(40,30,40),5,mancha=.06)
        for u in ac:g.forma(reta([(x+w*u,y-h*.66),(x+w*u+17,y-h*.66),(x+w*u+17,y-h*.30),(x+w*u,y-h*.30)]),(255,196,92),3,mancha=.02)
    casa(150,HZ+16,120,74,(.18,.62));casa(300,HZ+8,72,52,(.40,));casa(900,HZ+10,82,56,(.36,));casa(1010,HZ+18,130,80,(.16,.66))
    def arvore(x,y,e,s): # árvore escura no canto
        rr=np.random.default_rng(s);g.forma(curva([(x-20*e,y),(x-13*e,y-150*e),(x-20*e,y-300*e),(x+16*e,y-300*e),(x+13*e,y-150*e),(x+26*e,y)],True),(30,24,30),6);m=np.zeros_like(g.a)
        for _ in range(17):a=rr.random()*6.28;R=(66+48*rr.random())*e;m=np.maximum(m,g._m(bola(x+math.cos(a)*120*e*rr.random()**.5,y-400*e+math.sin(a)*130*e*rr.random()**.5,R,R*.9)))
        g.tinta(m,(26,38,46),.12,.2);e_=np.clip(m-np.roll(np.roll(m,10,0),5 if x<620 else -5,1),0,1);g._poe((120,140,190),cv2.GaussianBlur(e_,(0,0),3)*.75*m)
        for c in cv2.findContours((m>.5).astype('uint8'),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)[0]:g.pena(c.reshape(-1,2)[::6].astype('float32'),7,True,afina=False)
    arvore(18,HZ+110,1.25,3);arvore(1226,HZ+120,1.35,8);a=np.maximum(al*1.0,0);c=np.dstack([f.c*a[...,None],a*255]);q=g.a[...,None];c[...,:3]=c[...,:3]*(1-q)+g.c*q;c[...,3:]=c[...,3:]*(1-q)+255*q;return np.clip(c,0,255).astype('uint8')
CHAO=guarda('encruza',_chao)
def _vela(cor):
    f=Folha(44,120,71,2);f.forma(reta([(11,14),(33,12),(34,116),(10,116)]),cor,5,mancha=.05);f.pena([(17,24),(17,60)],3,cor=tuple(min(255,c+70) for c in cor));f.pena([(22,14),(22,4)],3);return f.pronta()
VELA=[guarda(f'vela{k}',lambda c=c:_vela(c)) for k,c in enumerate(((176,34,32),(46,40,44),(232,222,200)))]
LUGAR=[(208,1392,.66,0),(262,1404,.60,1),(158,1410,.62,2),(1014,1390,.66,0),(966,1404,.60,1),(1068,1408,.62,2),(120,1668,1.0,1),(192,1690,1.06,0),(1052,1690,1.06,0),(1128,1668,1.0,1)] # velas nos quatro cantos do cruzamento
def encruzilhada(tl,t,u,FL): # u = andamento da cena (a câmera chega devagar)
    z=1.0+.07*u;P=lambda x,y,k=1:(540+(x-620)*z*k,1130+(y-1130)*z*k);T=lambda x,y,k=1:np.float32([[z*k,0,P(x,y,k)[0]],[0,z*k,P(x,y,k)[1]]])
    tl[:]=cv2.warpAffine(JA['ceu'],T(0,-60,.98),(LARG,ALT),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);tl*=1.02;mx,my=P(640,520,.98);clareia(tl,mx,my,560,(150,170,255),.52);clareia(tl,mx,my,300,(255,238,206),.40);cola(tl,JA['lua'].astype('float32'),mx,my,z*.98)
    for n,x,y,s in(('n3',800,470,.90),('n1',430,640,1.0),('n2',890,700,.94)):x_,y_=P(x+22*math.sin(t*.7+s*9),y,1);cola(tl,JA[n].astype('float32'),x_,y_,z*s)
    poe(tl,cv2.warpAffine(CHAO,T(0,0),(LARG,ALT),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE).astype('float32')*np.array([.86,.88,1.0,1],'float32'))
    for j,(x,y,e,k) in enumerate(LUGAR):x_,y_=P(x,y);b=tre(j%3,t+j);clareia(tl,x_,y_-20*e,150*e,(255,150,70),.44*b,90*e)
    for j,(x,y,e,k) in enumerate(LUGAR):x_,y_=P(x,y);cola(tl,VELA[k],x_,y_,e*z,ancora=(22,116));cola(tl,FL[(int(t*11)+j*3)%7],x_,y_-108*e*z,.58*e*z*(1+.05*math.sin(t*13+j)),5*math.sin(t*6.3+j*1.9),ancora=(42,122))
    np.clip(tl,0,255,out=tl)
