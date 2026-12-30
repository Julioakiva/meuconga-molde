# abertura: o médium concentra, agacha com as mãos para trás, incorpora, Seu Zé chega e a moça entra correndo
import sys,math,subprocess,numpy as np,cv2
from multiprocessing import Pool
from PIL import Image
o=sys.argv[1];modo=sys.argv[2] if len(sys.argv)>2 else 'nada';sys.argv=[sys.argv[0],o];sys.path.insert(0,o)
from base import *
from terreiro import Terreiro
from figura import Figura,brilho_volta,nuvem
import os
OGAN=os.path.exists(o+'/amp/ogan-canta_60_100.png') # com o Ogã, o ponto continua cantando por cima do médium
if OGAN:import ponto as CANTO
PA=dict(topo=(378,80),testa=(378,150),queixo=(378,262),gola=(378,330),ombE=(238,322),ombD=(520,322),manE=(214,478),manD=(542,478),pulE=(208,690),pulD=(548,690),maoE=(220,790),maoD=(536,790),peito=(378,470),cinE=(262,610),cinD=(495,610),barE=(262,715),barD=(495,715),cav=(380,800),joeE=(305,960),joeD=(455,960),torE=(300,1190),torD=(458,1190),peE=(262,1262),peD=(494,1262),dedE=(225,1255),dedD=(532,1255))
PB=dict(PA,topo=(378,86),testa=(378,130),queixo=(378,226),pulE=(118,648),pulD=(638,648),maoE=(72,720),maoD=(684,720),joeE=(255,965),joeD=(502,965),torE=(280,1190),torD=(476,1190),peE=(240,1262),peD=(514,1262),dedE=(203,1255),dedD=(553,1255))
PZ=dict(copa=(355,75),abaE=(290,185),abaD=(455,130),nariz=(370,210),queixo=(385,275),mao=(245,215),pulso=(212,262),cotE=(130,425),ombE=(262,300),ombD=(525,315),peito=(378,430),cotD=(590,520),punD=(605,660),maoD=(612,700),benM=(583,960),benP=(556,1262),cinE=(250,600),cinD=(505,600),barE=(232,720),barD=(505,730),joeE=(320,980),joeD=(480,960),peE=(330,1200),peD=(430,1200),bicE=(260,1270),bicD=(515,1275))
PM=dict(topo=(345,85),testa=(320,190),queixo=(318,350),nuca=(440,300),cabE=(230,270),cabD=(530,290),cabB=(505,405),pesc=(365,400),ombE=(290,430),ombD=(480,420),cotE=(270,560),maoE=(110,700),cotD=(590,540),maoD=(630,720),peito=(380,520),cint=(420,680),quaE=(345,740),quaD=(500,740),joeE=(310,945),joeD=(475,955),torE=(250,1150),torD=(610,1090),peE=(185,1225),peD=(620,1165))
MA=Figura(o+'/medium-original.png',PA);MB=Figura(o+'/medium-gira-original.png',PB);ZI=Figura(o+'/ze-inteiro.png',PZ);ZL=Figura(o+'/ze-inteiro-olha-lado.png',PZ);MW=Figura(o+'/moca-anda-descalca.png',PM)
TC=Terreiro(o,'terreiro-chao.png')
T0,T1,T2,T3,T4,FIMA=.40,3.10,4.14,4.26,6.76,7.88 # agacha, incorpora, clarão, Seu Zé, moça entra, corte para o grito (tudo na batida do ponto)
A2,A3,TP=1.02,1.38,1.54 # a cabeça baixa, o tronco desce, a câmera chega perto
K1,K2,K3,K4=2.06,3.62,4.86,6.72 # de perto: ele treme (K1 a T1), geme (K2 a T2); Seu Zé chama (K3 a K4)
JT=(2.063,2.583) # trancos do corpo, na batida
P1=dict(topo=(390,292),testa=(405,395),queixo=(405,545),gola=(378,580),ombE=(212,530),ombD=(545,530),cotE=(160,745),cotD=(595,745),peito=(378,690),cinE=(240,835),cinD=(520,835),joeE=(108,885),joeD=(650,885),cav=(378,1020),torE=(250,1112),torD=(500,1112),peE=(265,1215),peD=(490,1215),dedE=(212,1222),dedD=(545,1222))
P2=dict(P1,topo=(380,330),testa=(380,430),queixo=(380,585));P3=dict(P1,topo=(380,400),testa=(380,500),queixo=(380,645),gola=(378,625),ombE=(208,572),ombD=(550,572),cotE=(156,770),cotD=(600,770),peito=(378,735))
AG=[Figura(o+f'/medium-agacha{k}.png',q) for k,q in((1,P1),(2,P2),(3,P3))];FZ=.80 # os três desenhos vieram um pouco maiores que o do médium em pé
def estica(x,ey,px,py,ex=1,rasto=0): # estica ou achata em volta dos pés; rasto = borrão de movimento
    x=cv2.warpAffine(x,np.float32([[ex,0,px-ex*px],[0,ey,py-ey*py]]),(LARG,ALT),flags=cv2.INTER_LINEAR) if (ex,ey)!=(1,1) else x
    return cv2.blur(x,(1,int(rasto)*2+1)) if rasto>=1 else x
def agachado(t,z,px,py): # três poses que se emendam: agacha, baixa a cabeça, curva o tronco
    tr=ss(TP-.25,K1+.2,t);b=math.sin(t*88)*5.2*tr+math.sin(t*131+1)*2.6*tr;r=math.sin(t*5.2);k2=ss(A2,A2+.14,t);k3=ss(A3,A3+.18,t)
    trem=dict(topo=(b*1.1,-2*r+3*math.sin(t*97)*tr),testa=(b*.8,-2*r),queixo=(b*.5,-1.5*r),gola=(0,-3*r),ombE=(b*.5-2*r,-5*r+b*.7),ombD=(b*.5+2*r,-5*r-b*.7),cotE=(-5*tr+b*.9,-3*r),cotD=(5*tr+b*.9,-3*r),peito=(0,-4*r),joeE=(-4*tr+b*.35,0),joeD=(4*tr+b*.35,0))
    def pose(k,D):
        m=dict(trem)
        for n,(x,y) in D.items():m[n]=(m.get(n,(0,0))[0]+x,m.get(n,(0,0))[1]+y)
        return AG[k].desenha(ZF*FZ*z,(378,1222),(px,py),m)
    desce=lambda q:dict(topo=(0,66*q),testa=(0,64*q),queixo=(0,56*q),gola=(0,42*q),ombE=(-3*q,40*q),ombD=(4*q,40*q),cotE=(-3*q,24*q),cotD=(4*q,24*q),peito=(0,40*q))
    L=[]
    if k2<1:L.append((1-ss(.35,.65,k2),lambda:pose(0,dict(topo=(-8*k2,38*k2),testa=(-14*k2,34*k2),queixo=(-14*k2,38*k2)))))
    if k2>0 and k3<1:L.append((ss(.35,.65,k2)*(1-ss(.4,.7,k3)),lambda:pose(1,{**desce(k3),**({} if k2==1 else dict(topo=(8*(1-k2),-34*(1-k2)),testa=(12*(1-k2),-30*(1-k2)),queixo=(12*(1-k2),-34*(1-k2))))})))
    if k3>0:s=6*amola(t-A3-.18,15,.14) if t>A3+.18 else 0;L.append((ss(.4,.7,k3),lambda:pose(2,desce(-(1-k3)+s/40))))
    L=[(a,f) for a,f in L if a>.01];return L[0][1]() if len(L)==1 else sum(a*f() for a,f in L)
from meio import Meio,ler
AGP=Meio([ler('medium-agacha3_50_370')],(50,370),P3);
GEP=Meio([ler('medium-gira-original_100_40'),ler('medium-geme1_100_40'),ler('medium-geme2_100_40')],(100,40),PB) # boca fechada, meia boca e aberta (geme.py)
def boca_geme(t): # abre com o som do gemido; sem o som, abre e fecha pelo tempo
    g=CH.get('gemido',{}).get('boca');q=t-K2
    if g:i=round((t-CH['gemido']['ini'])*FPS);return g[i] if 0<=i<len(g) else 0
    return 1 if q<.034 or t>T2-.03 else 2
def perto_treme(tl,t): # de perto, agachado: treme cada vez mais, com um tranco em cada batida
    u=(t-K1)/(T1-K1);J=[t-j for j in JT];jq=sum(math.exp(-q/.13) for q in J if q>=0);js=sum(amola(q,30,.13) for q in J if q>=0);z=2.12+.30*u+.05*jq;tr=.55+.75*u
    a=math.sin(t*88)*5.4*tr+math.sin(t*131+1)*2.8*tr;b=math.sin(t*97+.6)*4*tr;sx,sy=3.2*u*math.sin(t*71)+7*js,3*u*math.sin(t*63+1)-6*js
    TC.fundo(tl,t,ZB*(2.36+.16*u),(176,640),(540+sx*.5,860+sy*.5),luz=.50+.10*u+.05*math.sin(t*23),tinta=(1.08,.90,.74));tl*=VIN;ant=(540,1500)
    chao(tl,540,1720,620,360,.34+.50*u+.12*math.sin(t*19),OUROL);riscos(tl,t,(540,930),(490,720),92,.020,cor=(255,208,120),forca=.30+.45*u)
    m=dict(topo=(a*1.3+9*js,-10*jq+b),testa=(a+8*js,-9*jq+b*.8),queixo=(a*.6+5*js,-7*jq+b*.5),gola=(a*.3,-9*jq),ombE=(a*.5-7*jq,-22*jq+b),ombD=(a*.5+7*jq,-22*jq-b),cotE=(-9*tr*abs(math.sin(t*44))-8*jq,-10*jq),cotD=(9*tr*abs(math.sin(t*44+.5))+8*jq,-10*jq),peito=(0,-8*jq-5*math.sin(t*9)),joeE=(-5*tr*math.sin(t*76),0),joeD=(5*tr*math.sin(t*76+1),0))
    x=AGP.desenha(0,z,(380,612),(540+sx,990+sy),m);g=brilho_volta(x,58)[...,None];tl+=g*OUROL*(.25+.75*u);x[...,:3]*=np.array([.90,.78,.64],'float32')*(1-.5*u)+np.array([1.05,.95,.78],'float32')*.5*u;poe(tl,np.clip(x,0,255));poeira(tl,t,540,1900,.4+.8*u,larg=520,alto=1700)
def perto_geme(tl,t): # de perto: a cabeça para trás e o gemido
    u=(t-K2)/(T2-K2);q=t-K2;sx,sy=tranco(t,K2,22,11,.14);z=2.72+.34*sai(u);v=math.sin(t*90)*4.2+math.sin(t*137)*2.2;ab=ss(0,.10,q)
    TC.fundo(tl,t,ZB*(2.50+.2*u),(176,600),(540+sx*.5,860+sy*.5),luz=.86+.08*math.sin(t*17),tinta=(1.10,.94,.76));tl*=VIN**.6;riscos(tl,t,(540,800),(480,640),100,.026,cor=(255,214,130),forca=.85);chao(tl,540,1500,900,900,.55,OUROL)
    m=dict(topo=(v*1.2,6*ab),testa=(v,4*ab),queixo=(v*.5,-3*ab),gola=(0,-6*ab),ombE=(-5*ab,-12*ab+v*.7),ombD=(5*ab,-12*ab-v*.7),peito=(0,-10*ab+v*.3),manE=(-6*ab,v),manD=(6*ab,-v))
    x=GEP.desenha(boca_geme(t),z,(378,214),(540+sx,850+sy),m,giro=1.2*math.sin(t*6));g=brilho_volta(x,58)[...,None];tl+=g*OUROL*1.15;x[...,:3]*=np.array([1.07,.98,.82],'float32');poe(tl,np.clip(x,0,255));fumaca(tl,t,540,1960,760,1500,.46);poeira(tl,t,540,1900,1.3,larg=560,alto=1800)
    if t>T2-.10:k=ss(T2-.10,T2,t);tl*=1-k;tl+=k*np.array([255,247,224],'float32')
NV=[nuvem(k) for k in (3,8)]
import json,expressoes as X;X.faz('lado')
CH=json.load(open(o+'/som/chamado.json')) if os.path.exists(o+'/som/chamado.json') else dict(ini=K3+.06,palavras=[['Quem',0,.2],['é',.2,.32],['a',.32,.4],['primeira?',.4,1.0],['Pode',1.1,1.3],['chegar!',1.3,1.55]]) # fala e tempo de cada palavra
PC=[dict(w=w,s=CH['ini']+a,d=z-a) for w,a,z in CH['palavras']];BC=boca(PC,lambda t:.1 if any(q['s']-.02<=t<=q['s']+q['d']+.03 for q in PC) else 0,round(FIMA*FPS)+2)
_kp=next(k for k,q in enumerate(PC) if q['w'].startswith('Pode'));LC=[(PC[0]['s']-.04,PC[_kp]['s']-.04,legenda(' '.join(q['w'] for q in PC[:_kp]),(255,211,77,255),112)),(PC[_kp]['s']-.04,99,legenda(' '.join(q['w'] for q in PC[_kp:]),(255,211,77,255),130))]
def chama(tl,t): # Seu Zé olha para o lado da porta e chama a primeira pessoa
    q=t-K3;u=q/(K4-K3);p=PC[_kp]['s'];k=pulso(t,p-.06,p+.10,p+.35,p+.7);sx,sy=tranco(t,p+.02,6,9,.12)
    TC.fundo(tl,t,3.02+.10*u,(150,668),(540+sx,900+sy),luz=.86,tinta=(1.03,.96,.88));tl*=VIN**.8
    X.ze(tl,BC[round(t*FPS)],1 if .62<=q<.72 else .5 if .585<=q<.62 or .72<=q<.77 else 0,1.36+.05*u+.05*k,(420,640),(480+sx,1126+sy),-2.2+.8*math.sin(q*2.1)+4.2*k,-7*k+6*(1-sai(q/.22)),1+.004*math.sin(t*2),exp='lado')
    for a,z,im in LC:
        if a<=t<z:carimba(tl,im,t,a,540,1500,0,.14)
R=np.random.default_rng(11);PO=[(R.random(),R.random(),R.random(),R.random()) for _ in range(46)] # poeira dourada
amola=lambda t,f,c:math.exp(-t/c)*math.cos(t*f) if t>0 else 0 # balanço que vai parando
def fumaca(tl,t,cx,base,larg,alto,forca,cor=(255,226,176)):
    h,w=ALT//4,LARG//4;y,x=np.mgrid[0:h,0:w].astype('float32')*4;p=lambda n,vx,vy,e:cv2.remap(np.tile(NV[n],(2,2)),(((x*e+vx*t)%512)).astype('float32'),(((y*e+vy*t)%512)).astype('float32'),cv2.INTER_LINEAR)
    d=p(0,26,190,.55)*.6+p(1,-34,280,.80)*.55;m=np.exp(-((x-cx)/larg)**2)*np.clip((base+60-y)/200,0,1)*np.clip((y-(base-alto))/(alto*.55),0,1);a=np.clip((d+.35)*.75,0,1)**1.3*m*forca;a=cv2.resize(a,(LARG,ALT),interpolation=cv2.INTER_CUBIC).clip(0,.92)[...,None];tl+=(255-tl).clip(0,255)*a*np.array(cor,'float32')/255
def poeira(tl,t,cx,base,forca,larg=430,alto=1250):
    for a,b,c,d in PO:
        u=(t*(.35+.5*b)+a)%1;xx_=cx+(c-.5)*2*larg*(.55+.45*u)+30*math.sin(t*3+a*20);yy_=base-u*alto;r=(3+7*d)*math.sin(math.pi*u)*forca
        if r>1.2 and 0<=xx_<LARG and 0<=yy_<ALT:cv2.circle(tl,(int(xx_*8),int(yy_*8)),int(r*8),(255,226,150),-1,cv2.LINE_AA,3)
def chao(tl,cx,cy,rx,ry,f,cor): # poça de luz no chão
    y,x=np.mgrid[0:ALT//4,0:LARG//4].astype('float32')*4;g=np.exp(-(((x-cx)/rx)**2+((y-cy)/ry)**2))*f;tl+=cv2.resize(g,(LARG,ALT),interpolation=cv2.INTER_LINEAR)[...,None]*np.array(cor,'float32')
def pes(tl,cx,cy,rx,ry,f): # sombra dos pés
    y,x=np.mgrid[0:ALT//4,0:LARG//4].astype('float32')*4;g=1-f*np.exp(-(((x-cx)/rx)**2+((y-cy)/ry)**2)**1.3);tl*=cv2.resize(g,(LARG,ALT),interpolation=cv2.INTER_LINEAR)[...,None]
OUROL=np.array([255,186,84],'float32')
def limpa(tl,antes,x,y,rx,ry): # os raios não passam por cima de Oxalá
    yy,xx=np.mgrid[0:ALT//4,0:LARG//4].astype('float32')*4;g=np.exp(-(((xx-x)/rx)**2+((yy-y)/ry)**2)**2);g=cv2.resize(g,(LARG,ALT),interpolation=cv2.INTER_LINEAR)[...,None];tl+=(antes-tl)*g
def raios(tl,cx,base,f,t): # feixes de luz que sobem do chão
    im=np.zeros((ALT//4,LARG//4),'float32')
    for k in range(9):
        a=(k-4)*.12+.03*math.sin(t*2.3+k*1.7);g=(.45+.55*math.sin(t*5.1+k*2.4)**2);w=.030+.02*math.sin(k*3.1)**2;p=[(cx+(k-4)*34,base),(cx+(k-4)*34+math.sin(a-w)*1700,base-math.cos(a-w)*1700),(cx+(k-4)*34+math.sin(a+w)*1700,base-math.cos(a+w)*1700)];q=np.zeros_like(im);cv2.fillPoly(q,[np.round(np.array(p)/4*16).astype('int32')],g,cv2.LINE_AA,4);im=np.maximum(im,q)
    im=cv2.GaussianBlur(im,(0,0),5);y=np.arange(ALT//4,dtype='float32')[:,None]*4;im*=np.clip((y-(base-1500))/1100,0,1);tl+=cv2.resize(im,(LARG,ALT),interpolation=cv2.INTER_LINEAR)[...,None]*f*OUROL
ZB,FB=1.66,(0,0) # terreiro encostado no canto de cima, à esquerda
def cena(tl,t,z=1,cx=540,cy=1000,sx=0,sy=0,luz=1,tinta=None,dx=0):
    """câmera: z aproxima em volta de (cx,cy)"""
    TC.fundo(tl,t,ZB*z,(0,0),(cx-z*cx+sx-dx*z,cy-z*cy+sy),nitido=True,luz=luz,tinta=tinta)
XF,YF,ZF=372,1772,.955 # onde a figura pisa e o tamanho dela
def cam(z,cx,cy,sx,sy):return lambda x,y:(cx+(x-cx)*z+sx,cy+(y-cy)*z+sy)
XM,YM,ZM=836,1806,.835
from passo import passo,nomes,borra
import os as _os
_b2=o+'/moca-passo2.png';PMB=dict(PM) # pontos do segundo desenho (a outra perna na frente)
MW2=Figura(_b2,PMB) if _os.path.exists(_b2) else MW
MO=Figura(o+'/moca-ofega-original.png',PM) # mesma pose, boca entreaberta
DU_,NP_,BP_=.80,3,.74
LADO2='EE' # no segundo desenho: qual perna e qual mão estão na frente (nomes dos pontos em PMB)
def chega(tl,t,z,C): # a moça entra andando ligeiro pela direita, para e fica ofegante
    q=t-T4;DU=DU_;u=min(1,q/DU);f=4-NP_*(1-u)**1.18;xs=XM+(4-f)*434*BP_*ZM;fe=q-DU;fr=amola(fe,17,.16) if fe>0 else 0;ft=(1-math.exp(-fe/.05)) if fe>0 else 0
    PS,k,bo=passo(f,BP_) if u<1 else passo(4,BP_);sobe=9+22*k if u<1 else 0;pul=sobe if u<1 else 9*math.exp(-fe/.05);inc=-3.5*(1-ss(.82,1,u))+4.5*fr*ft;of=math.sin(fe*15)*ss(0,.25,fe) if fe>0 else 0
    bal=math.sin(math.pi*2*f);cab=-30*fr*ft if fe>0 else 14*bal+10;ex=dict(cabE=(cab*.5,0),cabD=(cab,5*bal),cabB=(cab*1.25,7*bal),nuca=(cab*.2,0),ombE=(0,-6*of),ombD=(0,-6*of),peito=(0,-5*of),topo=(0,-3*of),testa=(0,-3*of),queixo=(0,-3*of))
    px,py=C(xs,YM-pul);pes(tl,px,C(0,YM)[1]-6,230*z*(1-.40*k),34*z,.55);x=0
    for ql,mm,w in PS:x=x+w*(MO if fe>.10 else MW2 if ql else MW).desenha(ZM*z,(400,1262),(px,py),{**nomes(mm,*(LADO2 if ql and MW2 is not MW else 'EE')),**ex},giro=inc)
    poe(tl,borra(x,py-ZM*z*600,py+30*z,bo))
    for c in(2,3,4): # poeirinha onde cada pé apoia
        tp=DU*(1-((4-c)/NP_)**(1/1.18));e=(q-tp)/.40
        if 0<e<1:
            bx=XM+(4-c)*434*BP_*ZM-217*BP_*ZM-30
            B=[(*C(bx+hx*(.55+.75*sai(e))-20*e,YM-6+hy*(.5+.6*sai(e))-14*e),hr*(.40+.60*sai(e))*z) for hx,hy,hr in ((-30,0,14),(-10,-11,19),(14,-8,17),(34,1,12))];nuvenzinha(tl,B,.8*(1-e)**.6)
    if fe>.05: # gotas de suor
        for j,(dx,dy,vx) in enumerate(((25,-1035,40),(120,-1040,110),(205,-960,190))):
            e=(fe-.05-.05*j)%.60
            if 0<=fe-.05-.05*j:X,Y=C(XM+dx+vx*e,YM+dy*ZM/.835-300*e+1100*e*e);gota(tl,X,Y,.34*z,math.atan2(vx,300-2200*e)*.6,1-ss(.40,.58,e))
def nuvenzinha(tl,B,a): # bolinhas juntas viram uma nuvem com um contorno só
    x0=int(min(x-r for x,y,r in B))-6;x1=int(max(x+r for x,y,r in B))+7;y0=int(min(y-r for x,y,r in B))-6;y1=int(max(y+r for x,y,r in B))+7
    if a<=0 or x0<0 or y0<0 or x1>=LARG or y1>=ALT:return
    m=np.zeros((y1-y0,x1-x0),'uint8');n=m.copy()
    for x,y,r in B:c=(int((x-x0)*8),int((y-y0)*8));cv2.circle(m,c,int((r+3)*8),255,-1,cv2.LINE_AA,3);cv2.circle(n,c,int(r*8),255,-1,cv2.LINE_AA,3)
    m=m[...,None]/255*a;n=n[...,None]/255*a;q=tl[y0:y1,x0:x1];q*=1-m;q+=np.array([30,18,13],'float32')*(m-n)+np.array([222,178,136],'float32')*n
PL=placa('CONSULTA COM SEU ZÉ',108);GANCHO=placa('OLHO GORDO\nOU LÍNGUA SOLTA?',106,cor=(255,246,226))
def quadro(i,ate=None):
    t=i/FPS;tl=np.zeros((ALT,LARG,3),'float32')
    if K1<=t<T1:perto_treme(tl,t)
    elif K2<=t<T2:perto_geme(tl,t)
    elif K3<=t<K4:chama(tl,t)
    elif t<T2: # médium
        inc=t>=T1;q=t-T1;ten=ss(TP-.1,T1,t);sx,sy=tranco(t,T1,26,11,.16) if inc else (3*ten*math.sin(t*71),2.6*ten*math.sin(t*63+1))
        if T0+.16<=t<T0+.40:sx,sy=0,7*amola(t-T0-.16,30,.08)
        cl=0 if not inc else ss(0,.12,q)*(.75+.25*math.sin(t*17));lz=.62+.05*math.sin(t*3.1)-.10*ten+.34*cl+.05*ten*math.sin(t*23)
        zA=1+.035*min(1,t/1.5);bA=(430*(1-zA),760*(1-zA));zB=1.29+.03*ten;bB=(-40,1642-1772*zB);k=ss(TP-.08,T1-.12,t);z=lerp(zA,zB,k);bx,by=lerp(bA[0],bB[0],k),lerp(bA[1],bB[1],k)
        if inc:zC=1.06+.06*sai(q/.16)+.035*q;bC=(430*(1-zC)+46*sai(q/.2),760*(1-zC));k=sai(q/.13);z=lerp(z,zC,k);bx,by=lerp(bx,bC[0],k),lerp(by,bC[1],k)
        cena(tl,t,z,0,0,bx+sx,by+sy,luz=lz,tinta=(1.05,.92,.80));tl*=VIN;C=cam(z,0,0,bx+sx,by+sy);px,py=C(XF,YF);baixo=ss(T0,T0+.25,t)*(not inc)
        ant=tl.copy() if inc or t>TP-.1 else None;ox,oy=C(627,775)
        if inc:riscos(tl,t,(int(px),int(py-640*z)),(int(330*z),int(640*z)),88,.022,cor=(255,208,120),forca=.55*ss(0,.08,q)*(1-.45*ss(.3,.9,q)));limpa(tl,ant,ox,oy,175*z,235*z);raios(tl,px,py,.42*cl*ss(0,.3,q),t);chao(tl,px,py-6,430,120,.75*cl,OUROL)
        else:chao(tl,px,py-6,330+90*ten,80+30*ten,.10+.52*ten*(.8+.2*math.sin(t*19)),OUROL);ten>.05 and riscos(tl,t,(int(px),int(py-330*z)),(int(330*z),int(400*z)),70,.016,cor=(255,208,120),forca=.42*ten);ant is not None and limpa(tl,ant,ox,oy,175*z,235*z)
        pes(tl,px,py-4,(300+20*baixo)*z,(46+12*baixo)*z,.55)
        if not inc and t<T0+.115: # em pé: respira, baixa a cabeça e começa a descer
            r=math.sin(t*4.2);b=ss(.02,.42,t);d=np.clip((t-T0)/.115,0,1)**1.5 if t>T0 else 0;L=95*d;m=dict(topo=(3*r,16*b+L),testa=(0,15*b+L),queixo=(0,11*b+L),gola=(0,-3*r+L),ombE=(-1.5*r+4*d,-4*r+L),ombD=(1.5*r-4*d,-4*r+L),peito=(0,-3*r+L),manE=(6*d,L),manD=(-6*d,L),pulE=(14*d,L*.7),pulD=(-14*d,L*.7),maoE=(26*d,L*.35),maoD=(-26*d,L*.35),cinE=(0,L*.9),cinD=(0,L*.9),barE=(-6*d,L*.85),barD=(6*d,L*.85),cav=(0,L*.8),joeE=(-46*d,26*d),joeD=(46*d,26*d));x=estica(MA.desenha(ZF*z,(378,1262),(px,py),m),1-.10*d,px,py,1+.05*d,rasto=26*d)
        elif not inc: # agacha: chega esticado, amassa, assenta
            q0=t-T0-.115;ey=1+.24*math.exp(-q0/.030)*max(0,1-q0/.09)-.075*math.exp(-q0/.09)*math.sin(min(math.pi,q0*17));x=estica(agachado(t,z,px,py),ey,px,py,1-(ey-1)*.45,rasto=40*max(0,1-q0/.07))
            if q0<.034:x=.62*x+.38*estica(MA.desenha(ZF*z,(378,1262),(px,py)),.72,px,py,1.08,rasto=60)
            if q0<.42: # poeirinha dos pés
                e=q0/.42;[nuvenzinha(tl,[(*C(XF+sd*(160+hx*(.62+.6*sai(e))+80*sai(e)),YF-8+hy*(.6+.6*sai(e))-18*e),hr*(.72+.5*sai(e))*z) for hx,hy,hr in((-36,0,19),(-10,-15,27),(22,-10,23),(46,1,16))],(1-e)**.55*min(1,q0/.03+.2)) for sd in(-1,1)]
        else: # o corpo vai para trás e os braços abrem, passam um pouco do ponto e voltam
            u=sai(q/.15);v=amola(q-.10,21,.17);ab=(1-u)*1.0;tr=math.sin(t*82)*2.6*(1-.5*ss(0,.5,q))+math.sin(t*131)*1.4;ov=.20*v if q>.10 else 0;D=lambda k,f=1:((PA[k][0]-PB[k][0])*(ab-ov)*f,(PA[k][1]-PB[k][1])*(ab-ov)*f);m={k:D(k) for k in('pulE','pulD','maoE','maoD','joeE','joeD','torE','torD','peE','peD','dedE','dedD')}
            for k,s in(('maoE',1),('maoD',-1)):m[k]=(m[k][0]+tr*2*s,m[k][1]+tr*1.5-10*ss(.2,.9,q))
            m.update(topo=(tr*1.5,20*ab-9*v-5*ss(.2,.9,q)),testa=(tr,14*ab-6*v-3*ss(.2,.9,q)),queixo=(0,8*ab-5*v),peito=(0,-7*ss(0,.2,q)+tr*.4),gola=(0,-5*ss(0,.2,q)));x=MB.desenha(ZF*z,(378,1262),(px,py),m);ey=1-.36*math.exp(-q/.035)+.05*math.exp(-q/.10)*math.sin(min(math.pi,q*16));x=estica(x,ey,px,py,1-(ey-1)*.35,rasto=34*max(0,1-q/.08))
        if cl:
            g=brilho_volta(x,58)[...,None];tl+=g*OUROL*1.0*cl
        esc=np.array([.86,.74,.62],'float32')*(1-cl)+np.array([1.08,.98,.80],'float32')*cl;x[...,:3]*=esc;poe(tl,np.clip(x,0,255))
        if inc:fumaca(tl,t,px,py+10,430,1150,.62*ss(.05,.5,q));poeira(tl,t,px,py,ss(.05,.3,q))
        if t>T2-.10:k=ss(T2-.10,T2,t);tl*=1-k;tl+=k*np.array([255,247,224],'float32')
    elif t<T3: # clarão: só a silhueta de quem chegou
        z=1.12;C=cam(z,430,760,24,0);px,py=C(XF,YF);tl[:]=(255,247,224);riscos(tl,t,(int(px),int(py-640*z)),(int(420*z),int(700*z)),90,.03,cor=(255,196,92),forca=.9);x=ZI.desenha(ZF*1.02*z,(378,1262),(px,py));a=x[...,3:]/255;tl*=1-a;tl+=a*np.array([44,20,14],'float32')
    else: # Seu Zé
        q=t-T3;z=1.12-.12*sai(q/.34)+.02*ss(.4,2,q);sx,sy=tranco(t,T3+.44,7,9,.10);cx,cy=430,760;sx+=24*(1-sai(q/.34));lz=.96+.10*math.exp(-q/.25);cena(tl,t,z,cx,cy,sx,sy,luz=lz,tinta=(1.03,.97,.90));tl*=VIN**.7;C=cam(z,cx,cy,sx,sy);px,py=C(XF,YF)
        ap=math.exp(-q/.45);chao(tl,px,py-6,420,110,.65*ap,OUROL);pes(tl,px+20,py-4,330*z,44*z,.55)
        c=1-sai((q-.05)/.36);c+=-.16*amola(q-.34,13,.18);bt=max(0,math.sin(math.pi*min(1,max(0,(q-.16)/.28))))*(1 if q<.44 else 0);gi=math.sin(q*2.6)*.6
        m=dict(copa=(-34*c,30*c),abaE=(-8*c,34*c),abaD=(-26*c,44*c),nariz=(-14*c,18*c),queixo=(-4*c,8*c),mao=(-10*c,34*c),pulso=(-8*c,28*c),cotE=(-4*c,12*c),maoD=(3*bt,-20*bt),punD=(2*bt,-15*bt),cotD=(4*bt,-6*bt),benM=(8*bt,-26*bt),benP=(22*bt,-34*bt),peito=(0,-3*math.sin(q*4.2)),ombE=(0,-3*math.sin(q*4.2)),ombD=(0,-3*math.sin(q*4.2)))
        olha=t>T4+.16;pi=ss(T4+.08,T4+.16,t)*(1-ss(T4+.16,T4+.26,t))
        if olha:m['nariz']=(5,1);m['copa']=(6,0);m['queixo']=(2,0)
        x=(ZL if olha else ZI).desenha(ZF*1.02*z,(378,1262),(px,py),m,giro=gi);g=brilho_volta(x,50)[...,None];tl+=g*OUROL*(.85*ap+.10);poe(tl,x);fumaca(tl,t,px,py+20,420+240*sai(q/.8),1150,.75*(1-ss(.05,.75,q)));poeira(tl,t,px,py,1-ss(.2,1.0,q))
        if .10<q<.62:u=(q-.10)/.52;estrela(tl,*[int(v) for v in C(XF-122*ZF,YF-1052*ZF)],118*math.sin(math.pi*u)**.7,-.2+.5*u)
        if t>=T4:chega(tl,t,z,C)
        if q<.16:k=1-q/.16;tl*=1-k;tl+=k*np.array([255,247,224],'float32')
    if OGAN and t<TP:CANTO.mostra(tl,t+CANTO.DO)
    if t<TP+.06:k=ss(TP-.06,TP+.06,t);carimba(tl,GANCHO*(1-k),t,-1,540,432+4*math.sin(t*2.2)-60*k,-1.4,0)
    elif t>=T3+.10:carimba(tl,PL,t,T3+.10,540,392,-1.6,.55)
    tl*=np.array([1.015,.99,.95],'float32');return np.clip(tl,0,255).round().astype('uint8')
if __name__=='__main__':
    N=round(FIMA*FPS)
    if modo.startswith('q:'):
        ts=[float(x) for x in modo[2:].split(',')]
        with Pool(4) as p:fr=p.map(quadro,[min(N-1,round(t*FPS)) for t in ts],chunksize=1)
        c=5;P=Image.new('RGB',(326*c,580*math.ceil(len(fr)/c)));[P.paste(Image.fromarray(f).resize((324,576),Image.LANCZOS),(326*(i%c),580*(i//c))) for i,f in enumerate(fr)];P.save(o+'/abertura-quadros.jpg',quality=90)
    if modo=='mudo':
        ff=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r',str(FPS),'-i','-','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p',o+'/abertura-mudo.mp4'],stdin=subprocess.PIPE)
        with Pool(4) as p:
            for f in p.imap(quadro,range(N),chunksize=2):ff.stdin.write(f.tobytes())
        ff.stdin.close();ff.wait()
