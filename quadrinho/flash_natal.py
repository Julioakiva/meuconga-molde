# a tia bota a moça pra fora da ceia (e a casa dela, de noite)
import math,numpy as np,cv2,sys
import parte2 as P2
from parte2 import *
from pecas_natal import NA
from nanquim import cola
o=P2.o;MT_=Figura(o+'/moca-anda-original.png',PTM);BLAM=onoma('BLAM!',(255,205,64),150)
def fachada(tl,t,z,foco,pos,aberta=1,braco=0,aponta=0):
    M=np.float32([[z,0,pos[0]-z*foco[0]],[0,z,pos[1]-z*foco[1]]]);X=lambda x,y:(pos[0]+z*(x-foco[0]),pos[1]+z*(y-foco[1]));tl[:]=cv2.warpAffine(NA['casa'][...,:3],M,(LARG,ALT),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    if aberta<1:_porta(tl,X,z,1-aberta)
    if braco>0: # o braço sai de trás do batente da direita
        xb=int(max(0,min(LARG,X(1003,0)[0])));dir_=tl[:,xb:].copy();x,y=X(1040+620*(1-braco)-18*math.sin(t*15)*aponta,1034);cola(tl,NA['braco'],x,y,.98*z,3+5*math.sin(t*15)*aponta,ancora=(640,110));tl[:,xb:]=dir_
    for k in range(10): # luzinhas no beiral
        x,y=X(300+84*k,566+(10 if k%2 else 4));c=k%4;ac=(int(t*3)+k)%2==0;cola(tl,NA[f'l{c}{int(ac)}'],x,y,.62*z,(-1)**k*8,ancora=(45,14));ac and clareia(tl,x,y+30*z,58*z,[(255,80,60),(255,190,80),(110,220,100),(90,170,255)][c],.5)
    return X
def _porta(tl,X,z,q): # a folha gira na dobradiça da direita: fica estreita quando aberta e cobre o vão quando bate
    x1,y0=X(1003,771);x0=x1-250*z*q;y1=X(0,1504)[1];k=26*z*(1-q);s=np.float32([[0,0],[250,0],[250,736],[0,736]]);d=np.float32([[x0,y0-k],[x1,y0],[x1,y1],[x0,y1+k]]);im=cv2.warpPerspective(NA['porta'],cv2.getPerspectiveTransform(s,d),(LARG,ALT),flags=cv2.INTER_LINEAR);poe(tl,np.clip(im,0,255))
def fora_(tl,t,q,u,i,W,E,EN):
    b,f,c=W(0,'botou'),W(0,'fora'),W(0,'ceia');bt=c+.06;ab=1-ss(bt-.10,bt,t);sx,sy=tranco(t,bt,24);fx,fy=tranco(t,f+.06,12);sx+=fx;sy+=fy;z=1.06+.05*u;pos=(560+sx,1010+sy)
    X=fachada(tl,t,z,(590,1040),pos,ab,ss(0,.12,q)*(1-ss(bt-.30,bt-.12,t)),1)
    if ab>.02: # a luz da porta na calçada
        P=np.array([X(756,1538),X(1002,1538),X(700,1930),X(120,1930)]);m=np.zeros((ALT//4,LARG//4),'uint8');cv2.fillPoly(m,[np.round(P/4*16).astype('int32')],255,cv2.LINE_AA,4);m=cv2.resize(cv2.GaussianBlur(m,(0,0),4),(LARG,ALT)).astype('float32')[...,None]/255;tl+=m*np.array([255,186,96],'float32')*.34*ab
    v=(t-b+.02)/max(.1,f+.06-b);k=min(1,max(0,v));e=1-(1-k)**1.6;x=lerp(820,330,e);y=lerp(1500,1690,e)-190*math.sin(math.pi*k);zz=lerp(.40,.93,e);g=lerp(4,-14,math.sin(math.pi*k)) if k<1 else -3+7*math.exp(-(t-f-.06)/.12)*math.cos((t-f-.06)*24);m_=dict(maoE=(-30*math.sin(math.pi*k),-120*math.sin(math.pi*k)),cotE=(-10*k,-40*math.sin(math.pi*k)),maoD=(40*math.sin(math.pi*k),-150*math.sin(math.pi*k)),cotD=(10,-60*math.sin(math.pi*k)),cabE=(10*math.sin(t*20),0),cabD=(12*math.sin(t*20+1),0))
    if t>=b-.02:
        if k>=1:q2=tl[int(min(ALT-90,y-30)):int(min(ALT,y+60)),:];yy_,xx_=np.mgrid[0:q2.shape[0],0:LARG].astype('float32');q2*=(1-.45*np.exp(-(((xx_-x-20)/230)**2+((yy_-34)/26)**2)))[...,None]
        w=MT_.desenha(zz,(400,1262),(x+sx*.5,y+sy*.5+7*abs(math.sin(t*15))*(k>=1)*-1),m_,giro=g);poe(tl,w)
        if 0<k<1:
            for j in range(3):a=x+90+60*j;cv2.line(tl,(int(a+40),int(y-300*zz-90*j)),(int(a+190),int(y-360*zz-90*j)),(255,244,220),7,cv2.LINE_AA)
        n=t-f-.06
        if 0<n<.4:[cola(tl,FUM[j],x+(-150 if j else 190)*(1+n*2),y-10,(.24+.5*n),30*n,1-ss(.15,.4,n)) for j in(0,1)]
    n=t-bt
    if n>-.02:cola(tl,BLAM,800,1010,pula(n+.02)*1.02,-6+2.5*math.sin(t*42)*(n<.5))
    tl*=VIN**.6
def casa_(tl,t,q,u,i): # a casa quieta, a janela acesa
    z=1.26+.08*u;X=fachada(tl,t,z,(700,900),(540,930),0);clareia(tl,*X(535,860),330*z,(255,190,96),.24*ss(0,.5,q));tl*=VIN**.6
