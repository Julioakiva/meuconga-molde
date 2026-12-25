# cenário da gira de Exu: a mesma sala, com a cortina branca fechada na frente do congá e velas no chão
import sys,math,numpy as np,cv2
from PIL import Image
from nanquim import Folha,curva,reta,caixa,bola,_nuvem,TINTA
S=3 # pixels por pixel do desenho
def sala():
    A=np.array(Image.open('amp/sala3.png').convert('RGB')).astype('float32');H,W=A.shape[:2]
    # ---- barra da toalha do congá, já desenhada, vira a barra da cortina
    x0,x1=110,650;sx0,sx1=131.5,624;yt,yb=241,992 # cortina de parede a parede
    w=(x1-x0)*S;gx=(np.arange(w)+.5)/w;srcx=(sx0+gx*(sx1-sx0))*S;h=(yb+6-yt)*S;Y=yt+(np.arange(h)+.5)/S
    esc=(x1-x0)/(sx1-sx0);y_barra=940;fim=985+6 # do desenho: abaixo de 940 fica a renda
    sy=np.where(Y>yb-(fim-6-y_barra)*esc,y_barra+(Y-(yb-(fim-6-y_barra)*esc))/esc,0)
    topo=sy==0;yy=Y[topo];u=(yy-yt)/(yy[-1]-yt)
    r=np.random.default_rng(5);vai=np.interp(np.arange(len(yy)),np.linspace(0,len(yy),9),r.random(9));sy[topo]=919+vai*17*(1-u**6)+(940-919)*u**6 # o pano liso sobe esticado, passeando na aguada
    mx=np.repeat(srcx[None].astype('float32'),h,0);my=np.repeat((sy*S)[:,None].astype('float32'),w,1)
    # as dobras balançam um pouco de cima a baixo
    q=np.clip((Y-yt)/(yb-yt),0,1);onda=(9*np.sin(q*3.1+.6)*(1-q)**.8+4*np.sin(q*7.3)*(1-q))[:,None]*S*.5*np.sin(np.arange(w)/w*17)[None];mx+=onda.astype('float32')
    P=cv2.remap(A,mx,my,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    n=_nuvem(8,h,w);fino=np.random.default_rng(2).normal(size=(h,w)).astype('float32');P=P*(1+.030*n+.012*fino)[...,None]
    lum=P.mean(2,keepdims=True);P=np.clip((P-lum)*.85+lum*1.05+5,0,255) # branco um pouco mais limpo
    f=Folha(w,h,12,1);f.c[:]=P;f.a[:]=1
    X=lambda zx:((90+zx/3)-sx0)/(sx1-sx0)*w # posição marcada na ampliação da saia
    bal=lambda px:lambda yv:px+np.interp(yv,Y,onda[:,int(min(w-1,max(0,px)))])*-1
    D=[(182,.35),(250,.22),(318,1),(405,.5),(468,.92),(545,.34),(640,.8),(735,.45),(803,1),(860,.3),(985,1),(1045,.55),(1128,.9),(1190,.35),(1290,.78),(1365,.42),(1425,1),(1478,.6),(1555,.85)]
    for k,(zx,l) in enumerate(D): # linhas das dobras: nascem na vara e descem
        px=X(zx);g=bal(px);yv=np.linspace(yt+10,yt+10+(yb-yt-46)*l,26);f.pena(np.stack([g(yv)+2.2*np.sin(yv/37+k)*(1-l*.4),(yv-yt)*S],1),6.4 if l>.7 else 4.4,treme=1.6)
        if l>.7: # sombra pintada ao lado da dobra funda
            m=np.zeros((h,w),'float32');gx_=g(Y);d=(np.arange(w)[None]-gx_[:,None]);m=np.exp(-np.clip(d,0,None)/(20*S*.55))*(d>0)*(1-.35*q[:,None]);f._poe((132,108,104),m*.34)
    for k in range(64): # franzido no alto e hachura solta, como no resto do desenho
        px=r.random()*w;a=r.random();f.pena([(px,6+a*8),(px+r.normal()*5,(26+a*74)*S*.8)],3.4,cor=(52,36,32))
    for k in range(9):
        zx=D[(k*2+2)%len(D)][0];px=X(zx);yy0=yt+140+r.random()*430
        for j in range(9+int(r.random()*8)):f.pena([(px+6+r.random()*8,(yy0-yt+j*7)*S),(px+(20+r.random()*16)*1.6,(yy0-yt+j*7-13)*S)],2.8,cor=(74,54,50))
    # meio da cortina: as duas partes se encontram
    mm=X(803);C=f.c.copy()
    # luz: mais escura no alto e nas pontas
    luz=(.80+.20*np.clip((Y-yt)/190,0,1))[:,None]*(1-.16*np.abs((np.arange(w)/w-.5)*2)**3)[None];C*=luz[...,None]
    # ---- recorta a barra ondulada e põe na sala
    B=[(120,605),(165,612),(175,636),(230,647),(295,632),(305,657),(370,669),(430,647),(480,634),(550,664),(610,652),(660,642),(720,670),(800,652),(810,670),(885,677),(960,670),(995,642),(1040,652),(1100,652),(1140,637),(1160,657),(1215,664),(1270,647),(1310,642),(1360,667),(1420,652),(1435,627),(1500,642),(1550,642),(1565,612),(1605,606)]
    yb_=lambda zy:(yb-(fim-6-y_barra)*esc)+((760+zy/3)-y_barra)*esc
    linha=curva([(X(a),(yb_(b)-yt)*S) for a,b in B],n=8);linha[:,0]=np.clip(linha[:,0],0,w-1);m=f._m(np.vstack([[(0,0)],[(0,linha[0,1])],linha,[(w-1,linha[-1,1])],[(w-1,0)]]))
    out=A.copy();yy_,xx_=np.mgrid[0:H,0:W].astype('float32')/S
    # sombra da cortina no chão, antes do pano
    s=np.exp(-np.clip(yy_-996,0,None)/20)*(yy_>985)*np.clip((xx_-92)/22,0,1)*np.clip((668-xx_)/22,0,1);out*=(1-.62*s)[...,None]
    y0,X0=yt*S,x0*S;q=out[y0:y0+h,X0:X0+w];q[:]=q*(1-m[...,None])+C*m[...,None]
    F=Folha(W,H,31,1);F.pena(np.stack([linha[:,0]+X0,linha[:,1]+y0],1),7,afina=False,treme=1)
    F.pena([(X0,y0),(X0-3,y0+linha[0,1])],7,afina=False,treme=1.8);F.pena([(X0+w,y0),(X0+w+3,y0+linha[-1,1])],7,afina=False,treme=1.8)
    # vara de madeira com argolas
    vy=(yt-3)*S;F.forma(caixa(X0-20,vy-11,X0+w+20,vy+11,9),(104,66,40),6,mancha=.12);F.pena([(X0-8,vy-3),(X0+w+8,vy-4)],3,cor=(152,104,66))
    for zx,l in D[::1]:F.forma(bola(X0+X(zx),vy+3,12,17),(196,150,70),5,mancha=.05);F.forma(bola(X0+X(zx),vy+3,5.5,10),(70,44,30),0)
    out=out*(1-F.a[...,None])+F.c*F.a[...,None];return np.clip(out,0,255)
VELAS=[(128,1030,48,'v'),(159,1052,66,'b'),(192,1026,36,'p'),(568,1028,38,'b'),(602,1054,62,'v'),(636,1030,46,'p')] # x, pé, altura, cor (desenho)
def vela(h,cor,seed): # vela no pires, com cera escorrida
    w=30;f=Folha(int(w*S*1.9),int((h+34)*S),seed,1);cx=w*S*.95;y1=(h+22)*S;r=np.random.default_rng(seed);c={'v':(178,34,34),'b':(240,228,204),'p':(44,34,36)}[cor];e=tuple(int(v*.62) for v in c);a=tuple(min(255,int(v*1.0+(46 if cor!='b' else 12))) for v in c)
    f.forma(bola(cx,y1+3*S,21*S*.9,5.6*S),(150,92,58),5);f.forma(bola(cx,y1+1.2*S,15*S*.9,3.6*S),(98,58,40),3)
    L=6.6*S;y0=22*S;P=[(cx-L,y0+5)]+[(cx-L*.5,y0-3),(cx+L*.5,y0-3),(cx+L,y0+5)]+[(cx+L+1,y1),(cx+L*.4,y1+7),(cx-L*.4,y1+7),(cx-L-1,y1)];m=f.forma(P,c,5.4,mancha=.05);xx=np.mgrid[0:f.h,0:f.w][1].astype('float32');f._poe(e,m*np.clip((xx-cx)/L,0,1)*.65);f._poe(a,m*np.exp(-((xx-cx+L*.5)/(L*.26))**2)*.75)
    yy=np.mgrid[0:f.h,0:f.w][0].astype('float32');f._poe((255,196,110) if cor!='p' else (196,96,60),m*np.exp(-(yy-y0)/(7*S))*.62) # a cera acesa por dentro
    for k in range(2):x=cx+(-1)**k*L*(.45+.3*r.random());z=y0+(9+r.random()*h*.35)*S;f.forma(curva([(x-5,y0+4),(x-5.5,z),(x,z+9),(x+5.5,z),(x+5,y0+4)]),a if cor!='b' else (250,240,220),3.4)
    f.forma(bola(cx,y0+1,L*.86,5),a,3);f.pena([(cx,y0+1),(cx+2,y0-13)],5,afina=False);return f.pronta(),(cx,y0-13)
def monta():
    A=sala();CH=[]
    for k,(x,y,h,c) in enumerate(VELAS):
        im,(cx,cy)=vela(h,c,40+k);H,W=im.shape[:2];X0,Y0=int(x*S-cx),int(y*S-(H-9*S));q=A[Y0:Y0+H,X0:X0+W]
        yy,xx=np.mgrid[0:A.shape[0]//4,0:A.shape[1]//4].astype('float32')*4;s=np.exp(-(((xx-x*S)/(26*S))**2+((yy-(y-1)*S)/(6*S))**2));A*=(1-.40*cv2.resize(s,(A.shape[1],A.shape[0])))[...,None];q=A[Y0:Y0+H,X0:X0+W];q*=1-im[...,3:]/255;q+=im[...,:3];CH.append(((X0+cx)/S,(Y0+cy)/S-4))
    return A,CH
if __name__=='__main__':
    A,CH=monta();Image.fromarray(np.clip(A,0,255).round().astype('uint8')).save('amp/cortina3.png',compress_level=2);np.save('amp/chamas.npy',np.array(CH));print(CH);Image.fromarray(np.clip(A,0,255).astype('uint8')).resize((900,1600),Image.LANCZOS).save('z-cortina.jpg',quality=90)
