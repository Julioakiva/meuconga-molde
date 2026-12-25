# plano do Ogã: ele canta o ponto e toca o atabaque enquanto a câmera chega perto (3,10 s, seis batidas do ponto)
import sys,os,json
from abertura import *
import ponto as PO
from meio import fecha,KM
DO=PO.DO;ND=round(DO*FPS);BO=boca(PO.PAL,PO.energia,ND);OC=(40,100) # canto do pedaço ampliado
PTO=dict(topo=(345,140),testa=(385,215),nuca=(275,250),orelha=(290,285),queixo=(388,365),gola=(372,455),ombE=(195,425),ombD=(485,415),peito=(345,560),cotE=(125,690),pulE=(325,665),maoE=(440,680),manD=(512,610),cotD=(585,655),maoD=(592,575),cint=(250,925),couro=(490,705),aroE=(345,745),aroD=(630,740),laco=(530,960),fundE=(395,1240),fundD=(565,1240),joeE=(230,1130),joeD=(410,1190),barE=(225,1335),barD=(415,1335))
PTB=dict(PTO,cotE=(175,625),pulE=(190,700),maoE=(230,800),manD=(545,585),cotD=(592,640),maoD=(515,688));COT=(100,640) # no braço B, o antebraço levantado é uma camada à parte que gira no cotovelo
CABO=('topo','testa','nuca','orelha','queixo')
OGA=Meio([ler(f'ogan-{n}_40_100') for n in ('Af','Aa')],OC,PTO);OGB=Meio([ler(f'ogan-{n}_40_100') for n in ('Bf','Ba')],OC,PTB);BRA=fecha(ler('ogan-braco_40_100')) # braço A ou B, boca fechada ou aberta (monta_ogan.py)
def gira(P,eixo,L,g): # gira o antebraço em volta do cotovelo
    c=complex(*P[eixo]);r={}
    for n in L:d=(complex(*P[n])-c)*(np.exp(1j*math.radians(g))-1);r[n]=(d.real,d.imag)
    return r
def pose(p,bm,t,q,falta,z,foco,pos,corpo,cab): # p=0: mão da esquerda no couro, a outra no alto; p=1: o contrário
    sobe=1-sai(q/.13);desce=1-ss(0,.10,falta);m=dict(corpo);aperta=math.exp(-q/.05)
    if p==0:m.update(gira(PTO,'cotD',('maoD',),-30*sobe-46*desce));m['maoE']=(0,9*aperta-16*desce);m['pulE']=(0,5*aperta-7*desce);return OGA.desenha(bm,z,foco,pos,m,cabeca=cab,piv=(355,385),grupo=CABO)
    m['maoD']=(0,9*aperta-14*desce);x=OGB.desenha(bm,z,foco,pos,m,cabeca=cab,piv=(355,385),grupo=CABO);g=66*sobe+70*desce;c,n=math.cos(math.radians(g)),math.sin(math.radians(g));dy=corpo['ombE'][1]
    e=z/KM;X0,Y0=OC[0]-COT[0],OC[1]-COT[1];px,py=pos[0]+(COT[0]-foco[0])*z,pos[1]+(COT[1]+dy-foco[1])*z;y=cv2.warpAffine(BRA,np.float32([[e*c,-e*n,px+z*(c*X0-n*Y0)],[e*n,e*c,py+z*(n*X0+c*Y0)]]),(LARG,ALT),flags=cv2.INTER_LINEAR).astype('float32')
    if g>14:y=cv2.warpAffine(cv2.blur(y,(1,int(g*.5*z/2)*2+1)),np.float32([[1,0,0],[0,1,0]]),(LARG,ALT)) # borrão do movimento
    return y+x*(1-y[...,3:]/255)
def impacto(tl,x,y,q,s,seed): # risquinhos em volta da mão que bateu
    if q>.13:return
    im=np.zeros((ALT//2,LARG//2,4),'float32');r=np.random.default_rng(seed);u=sai(q/.13)
    for lado in (1,0):
        M=np.zeros((ALT//2,LARG//2),'uint8');r=np.random.default_rng(seed)
        for a in np.linspace(math.pi*1.06,math.pi*1.94,8):
            a+=r.uniform(-.08,.08);d0=(70+90*u)*s;d1=d0+(70*r.uniform(.6,1.2)*(1-u)+16)*s;w=(9+7*lado)*s*(1-.5*u);c,n=math.cos(a),math.sin(a)*.62;e=(-n,c);k=4*lado*s;q1=[(x+c*(d0-k)+e[0]*w*.35,y+n*(d0-k)+e[1]*w*.35),(x+c*(d1+k)+e[0]*w,y+n*(d1+k)+e[1]*w),(x+c*(d1+k)-e[0]*w,y+n*(d1+k)-e[1]*w),(x+c*(d0-k)-e[0]*w*.35,y+n*(d0-k)-e[1]*w*.35)];cv2.fillPoly(M,[np.round(np.array(q1)/2*16).astype('int32')],255,cv2.LINE_AA,4)
        f=M.astype('float32')[...,None]/255;im=im*(1-f)+f*np.array([24,11,7,255] if lado else [255,236,170,255],'float32')
    poe(tl,np.clip(cv2.resize(im,(LARG,ALT),interpolation=cv2.INTER_LINEAR)*(1-max(0,u-.6)/.4),0,255))
def golpe(t): # número do golpe (batida e contratempo) e há quanto tempo a mão bateu
    k=max((i for i,b in enumerate(PO.GOLPES) if b<=t+.017),default=0);return k,max(0,t-PO.GOLPES[k]),PO.GOLPES[k+1]-t
def notas(tl,t,x,y,s0=1): # notas de música que sobem da boca
    for k,(t0,dx,g) in enumerate(((.10,120,8),(.80,200,-10),(1.50,90,12),(2.20,215,-6))):
        q=(t-t0)/1.25
        if 0<q<1:im=PO.NOTA[k%2];s=(.42+.26*q)*s0;a=pulso(q,0,.12,.72,1);c,n=math.cos(math.radians(g))*s,math.sin(math.radians(g))*s;h=im.shape[0]/2;poe(tl,np.clip(cv2.warpAffine(im,np.float32([[c,-n,x+dx*(.5+.6*q)+22*math.sin(q*7+k)-c*h+n*h],[n,c,y-300*q-n*h-c*h]]),(LARG,ALT),flags=cv2.INTER_LINEAR)*a,0,255))
def quadro(i,ate=None):
    t=i/FPS;tl=np.zeros((ALT,LARG,3),'float32');u=ss(.05,DO+.15,t)*.55+.45*min(1,t/DO);k,q,falta=golpe(t);forte=k%2==0;b=math.exp(-q/.10)*(1 if forte else .5);bb=(k//2)%2*2-1
    # a câmera cresce presa no gorro: a placa nunca cobre o rosto
    z=1.12*(2.42/1.12)**u*(1+.012*b);fx,fy=lerp(380,366,u),140;px,py=540,lerp(606,650,u);sx,sy=tranco(t,PO.GOLPES[k],5*b*(1+u),12,.08)
    TC.fundo(tl,t,ZB*(1.75+.75*u),(150,lerp(690,640,u)),(540+sx*.4,900+sy*.4),luz=.66+.05*math.sin(t*9)+.05*b,tinta=(1.10,.93,.76));tl*=VIN;riscos(tl,t,(540,900),(520,780),84,.018,cor=(255,205,120),forca=.10+.30*b)
    corpo=dict(couro=(0,7*b),aroE=(0,4*b),aroD=(0,4*b),peito=(0,3*b-2*math.sin(t*6)),ombE=(0,6*b),ombD=(0,6*b),gola=(0,4*b))
    cab=(bb*2.2*math.cos(math.pi*min(1,q/.26))*.6-1.2*BO[i],1.5*bb,5*b-4*BO[i]);A=(BO[i],t,q,falta,z,(fx,fy),(px+sx,py+sy),corpo,cab);x=pose(k%2,*A)
    if falta<.034:x=.5*x+.5*pose((k+1)%2,BO[i],t,0,.3,*A[4:]) # um quadro com as duas mãos no caminho
    g=brilho_volta(x,52)[...,None];tl+=g*OUROL*(.42+.25*b);x[...,:3]*=np.array([1.03,.955,.85],'float32')
    bocaxy=(px+(400-fx)*z,py+(300-fy)*z);poe(tl,np.clip(x,0,255));poeira(tl,t,540,1900,.5,larg=520,alto=1700);notas(tl,t,bocaxy[0]+60*z,bocaxy[1]-10,.75+.35*u)
    h=(430,672) if k%2==0 else (516,668);impacto(tl,px+(h[0]-fx)*z,py+(h[1]-fy)*z,q,.62*z,k+3);PO.mostra(tl,t);carimba(tl,GANCHO,t,-1,540,430,-1.6,0);tl*=np.array([1.015,.99,.95],'float32');return np.clip(tl,0,255).round().astype('uint8')
