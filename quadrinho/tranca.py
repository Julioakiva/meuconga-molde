# "Quando Tranca Rua chega no terreiro": o ponto cantado inteiro, em quadrinho, dentro da gira
import sys
from pecas_tr import *
from tempo_tr import FPS,N,D,CORT,CENAS,LEG,GRITO,BO,v
from entrega import arroba
_a=np.array(arroba(AQ)).astype('float32')[:260];AR=(_a[...,:3]*_a[...,3:]/255,1-_a[...,3:]/255) # @ do canal
SALA=Sala();VERM=(1.06,.74,.60);QUENTE=(1.06,.90,.74);NOITE=(.74,.80,1.06);OURO=(255,196,104);BRASA=(255,92,52);_t0=[v(28.70)]
PL=[]
def plano(f):PL.append(f);return f
def bate(t):k,q,f=TT.batida(t);return math.exp(-q/.09) # 1 na batida, vai a 0
def feixes(tl,t,cx,cy,cor,f,n=13,vel=.12): # raios largos girando atrás de quem chegou
    Y,X=np.mgrid[0:ALT//6,0:LARG//6].astype('float32')*6+3;a=np.arctan2(Y-cy,X-cx)+t*vel;d=np.hypot(X-cx,Y-cy);g=np.clip(np.sin(a*n)*1.5+.15,0,1)*np.clip(d/260,0,1)*np.exp(-(d/1150)**2)*f;tl+=cv2.resize(g,(LARG,ALT),interpolation=cv2.INTER_LINEAR)[...,None]*np.array(cor,'float32')
def fagulhas(tl,t,cx,cy,f,seed=5,n=54,larg=560): # brasas que sobem
    r=np.random.default_rng(seed);u0=r.random(n);xs=r.random(n);vs=.35+.75*r.random(n);ts=2+5.5*r.random(n)**2
    for a,x,vv,s in zip(u0,xs,vs,ts):
        u=(a+t*vv*.55)%1;px=cx+(x-.5)*2*larg*(.5+.6*u)+26*math.sin(t*4+a*30);py=cy-u*1500;k=math.sin(math.pi*u)**.7*f
        if k>.08 and 0<=px<LARG and 0<=py<ALT:cv2.circle(tl,(int(px*8),int(py*8)),int(s*(.6+.6*k)*8),(255,int(150+90*(1-u)),int(60+80*(1-u))),-1,cv2.LINE_AA,3)
def nevoa_chao(tl,t,base,f,cor=(255,206,170)):fumaca(tl,t,540,base,900,560,f,cor)
TA='QUANDO TRANCA RUA\nCHEGA NO TERREIRO…';PLA=placa(TA,100);PLF=placa('TEM FÉ EM TRANCA RUA?\nCOMENTA LAROYÊ!',88)
GR={s:grito(s,tam) for s,tam in(('LAROYÊ!',250),('É MOJUBÁ!',214),('HÁ!',210))}
@plano
def rosto(tl,t,q,u,i): # cartola sobre os olhos, só o meio sorriso; na primeira palavra ele levanta o rosto
    h=1-ss(.40,1.16,q);z=1.52+.09*sai(u);SALA.fundo(tl,t,3.3+.15*u,(380,690),(540,900),False,.70,VERM,1.5);tl*=VIN;b=bate(t);riscos(tl,t,(540,985),(560,820),84,.018,(255,150,90),.10+.12*b);nevoa_chao(tl,t,1900,.42,(255,170,130));fagulhas(tl,t,540,1900,.9);p=(540,985+10*b);x=exu_perto(0,z,(384,690),p,h,g=.8*math.sin(t*1.7),dy=-2*math.sin(t*2.4));tl+=brilho_volta(x,60)[...,None]*np.array(BRASA,'float32')*.42
    borda(x,-9,4,(255,150,84),.85);borda(x,9,4,(255,96,60),.60);poe(tl,x);e=(q-1.06)/.50
    if 0<e<1:estrela(tl,540+(596-384)*z,985+(478-690)*z,92*math.sin(math.pi*e)**.7,-.3+.6*e)
@plano
def oga(tl,t,q,u,i): # o tambor chama
    b=bate(t);s=tranco(t,TT.BAT[TT.batida(t)[0]],5*b,12,.08);SALA.fundo(tl,t,2.9+.25*u,(330,720),(540+s[0],960+s[1]),False,.66,QUENTE,1.3);tl*=VIN
    gente(tl,t,0,96,1660,1.28,(.62,.54,.48),5);gente(tl,t,3,1000,1650,1.28,(.62,.54,.48),5);riscos(tl,t,(540,900),(540,800),84,.018,(255,205,120),.08+.26*b);z=lerp(1.36,1.92,ss(0,1,u))*(1+.012*b);ogã(tl,t,BO[i],z,(lerp(378,368,u),140),(540+s[0],lerp(330,350,u)+s[1]),contorno=(-7,3,(255,190,110),.7));poeira(tl,t,540,1900,.5,520,1700)
@plano
def lua(tl,t,q,u,i): # a nuvem vai fechando
    c=ss(.35,1.72,q);janela(tl,t,1.04+.10*u,c);tl*=VIN**.7
@plano
def escurece(tl,t,q,u,i): # a luz cai e só as velas ficam
    c=ss(.05,1.30,q);L=lerp(.92,.36,c);z=1.50+.10*u;SALA.fundo(tl,t,z,(378,690),(540,930),True,L,tuple(lerp(a,b,c) for a,b in zip((.94,.92,1.0),(1.0,.70,.60))),lerp(.9,1.9,c));m=np.zeros((ALT//4,LARG//4),'float32');cv2.fillPoly(m,[np.array([(-40,40),(30,-40),(185,372),(86,392)],'int32')],1.0);m=cv2.GaussianBlur(m,(0,0),7);tl+=cv2.resize(m,(LARG,ALT),interpolation=cv2.INTER_LINEAR)[...,None]*np.array([120,140,196],'float32')*.62*(1-c)
    cor=tuple(lerp(a,b,c) for a,b in zip((.90,.90,.96),(.52,.40,.36)));bd=(-6,3,(255,150,84),.25+.6*c)
    for k,x,y,zz in((1,300,1478,.94),(2,786,1478,.94),(0,122,1566,1.04),(3,962,1566,1.04)):pes(tl,x,y,130,26,.45);gente(tl,t,k,x,y,zz,cor,contorno=bd if k in(2,3) else (6,3,(255,150,84),.25+.6*c))
    pes(tl,540,1600,190,34,.6);tr=1.2*c*math.sin(t*31);x=MPE.desenha(0,.90,(378,1262),(540+tr,1600),dict(topo=(3*math.sin(t*1.6),2)),cabeca=(1.5*math.sin(t*1.3),0,3*c),piv=(375,300),grupo=CABS);x[...,:3]*=np.array([lerp(.98,.74,c),lerp(.96,.56,c),lerp(1.0,.46,c)],'float32');borda(x,-6,3,(255,150,84),.3+.6*c);borda(x,6,3,(255,150,84),.3+.6*c);poe(tl,x);tl*=VIN**(.6+.7*c)
@plano
def agacha(tl,t,q,u,i): # ele abaixa com a mão para trás; a sombra na cortina já é outra
    z=2.02+.12*u;SALA.fundo(tl,t,z,(378,752),(540,960),True,.66,VERM,1.5);clareia(tl,540,760,620,(255,170,110),.26);k=ss(.62,1.86,q);e=960+(990-752)*z;zs=lerp(.98,1.04,k);sombra(tl,t,k,zs,(378,1262),(540+10*math.sin(t*1.9),e+30),.80,1,0,e);n=0 if q<.40 else 1 if q<.98 else 2;tr=(2.6*ss(.3,.9,q))*math.sin(t*2*math.pi*9.5);cai=sai(q/.35)
    pes(tl,540,1642,330,46,.62);x=MED.desenha(n,1.0,(378,1228),(540+tr,1640),dict(ombE=(0,2*math.sin(t*7)),ombD=(0,2*math.sin(t*7+.5)),topo=(0,-26*(1-cai))),cabeca=(1.6*math.sin(t*2.2),0,4*math.sin(t*3)),piv=(384,600),grupo=CABM);x[...,:3]*=np.array([.92,.74,.62],'float32');borda(x,-7,3,(255,160,90),.8);borda(x,7,3,(255,120,70),.7);poe(tl,x);nevoa_chao(tl,t,1800,.30*ss(.5,1.8,q),(255,170,130));tl*=VIN
@plano
def sombra_ri(tl,t,q,u,i): # só a sombra, de cartola e capa, sacudindo os ombros
    ri=ss(.58,.72,q)*(1-ss(1.42,1.59,q));z=2.75+.18*u;s=tranco(t,v(24.88),10,8,.3);SALA.fundo(tl,t,z,(378,470),(540+s[0],900+s[1]),True,.80,(1.08,.66,.52),1.2);clareia(tl,540,800,760,(255,150,90),.30);riscos(tl,t,(540,820),(560,820),84,.018,(120,14,14),.10+.22*ri);sombra(tl,t,1,1.72+.10*u,(378,330),(540+s[0],850+s[1]),.86,1,ri)
    for k,(a,x,y,g,e) in enumerate(((24.90,196,470,-14,.80),(25.08,892,430,10,.92),(25.24,190,900,-9,1.02),(25.40,896,880,12,1.12))):
        if t>=v(a):solta(tl,GR['HÁ!'] if True else 0,t,v(a),x,y,g,.6,8)
    for w in(1,):x=MED.desenha(2,1.70,(384,330),(540+2*math.sin(t*60)*ri,1392),dict(ombE=(0,3*math.sin(t*7)),ombD=(0,3*math.sin(t*7+.5))),cabeca=(1.2*math.sin(t*2.2),0,3*math.sin(t*3)),piv=(384,600),grupo=CABM);x[...,:3]*=np.array([.50,.36,.31],'float32');borda(x,0,9,(255,150,84),.9);poe(tl,x)
    tl*=VIN
@plano
def fumaca_(tl,t,q,u,i): # um vulto sobe do chão
    s=tranco(t,v(26.42),5,9,.3);SALA.fundo(tl,t,1.60+.10*u,(378,690),(540+s[0],930+s[1]),True,.60-.20*u,VERM,1.7);feixes(tl,t,540,900,(255,70,40),.20+.30*u);clareia(tl,540,1000,520,(255,96,50),.40*u);k=sai(q/1.25);ey=lerp(.60,1,k);x=sombreia(PE.desenha(0,.97,(378,1262),(540,1500),cabeca=(0,0,10*(1-k)),piv=(380,330),grupo=CABX),(20,8,9));borda(x,-9,3,(255,120,60),1.0);borda(x,9,3,(255,60,40),.9);x=estica(x,ey,540,1500,lerp(1.10,1,k));tl+=brilho_volta(x,70)[...,None]*np.array((255,70,36),'float32')*(.35+.35*u);poe(tl,x);fumaca(tl,t*1.3,540,1700,560,lerp(700,1300,u),.62,(255,176,140));fagulhas(tl,t,540,1700,ss(.1,.8,q));riscos(tl,t,(540,900),(500,760),84,.022,(20,8,8),.30+.5*u);tl*=VIN
def _poder(tl,t,q,forca=1,cy=820): # fundo de quem chegou: cortina clara, raios dourados e brasas
    feixes(tl,t,540,cy,(255,176,84),.36*forca);clareia(tl,540,cy,640,(255,170,90),.34*forca)
@plano
def chegou(tl,t,q,u,i): # clarão: capa aberta e gargalhada
    s=tranco(t,CORT[7],26,9,.16);SALA.fundo(tl,t,1.62-.06*sai(q/.4),(378,690),(540+s[0],930+s[1]),True,.82,(1.08,.80,.62),1.5);_poder(tl,t,q);fagulhas(tl,t,540,1750,1.1);u_=q/.26;ab=1 if u_>4 else sai(u_)*(1+.20*math.sin(math.pi*min(1,u_/2.4))*math.exp(-u_*.5));z=.985*(1+.10*math.exp(-q/.10));p=(540+s[0],1480+s[1]);x=exu_capa(z,p,t,ab,1.5*math.sin(t*2.2),ss(.22,.40,q)*(1-.5*ss(1.0,1.4,q)));tl+=brilho_volta(x,64)[...,None]*np.array(OURO,'float32')*.46;pes(tl,p[0],p[1],230,36,.55);borda(x,-7,3,(255,206,130),.8);borda(x,7,3,(255,110,70),.8);poe(tl,x)
    for k in range(3):fumaca(tl,t+k*7,540+(k-1)*430*sai(q/.5),1640,330,560,.55*(1-ss(.35,1.4,q)),(255,214,180))
    riscos(tl,t,(540,820),(590,880),84,.024,(255,214,130),.55*math.exp(-q/.5)+.10);tl*=VIN**.7;flash(tl,1.15*math.exp(-q/.085))
def _dupla(tl,t,q,ks,xs,y,z,g,lado,cor=QUENTE): # dois da corrente, de perto
    a=next(h for x,w,_,h in GRITO if x<=t+.3 and t<w);b=math.exp(-abs(t-a)/.12) if t>=a else 0;SALA.fundo(tl,t,3.0,(250 if lado<0 else 510,650),(540,960),False,.78,cor,1.3);riscos(tl,t,(540,820),(560,840),84,.020,(255,196,110),.22+.5*b);tl*=VIN;k_=1+.035*b
    for k,x in zip(ks,xs):gente(tl,t,k,540+(x-540)*k_,960+(y-960)*k_,z*k_,(1.04,.95,.84),0,g,(-6*lado,3,(255,200,120),.8),1.25)
@plano
def laroye1(tl,t,q,u,i):_dupla(tl,t,q,(0,1),(292,806),2210-30*u,2.14,-2.2,1)
@plano
def laroye2(tl,t,q,u,i):_dupla(tl,t,q,(2,3),(276,800),2210-30*u,2.14,2.2,-1)
def _roda(tl,t,y0,cor,pessoas,contorno=.6): # corrente em volta
    for k,x,y,zz in pessoas:pes(tl,x,y,120,24,.42);gente(tl,t,k,x,y,zz,cor,contorno=((6 if x<540 else -6),3,(255,196,120),contorno))
@plano
def laroye3(tl,t,q,u,i): # todo mundo em volta dele
    k=sai(q/.35);z=lerp(1.95,1.52,k)-.04*u;b=math.exp(-max(0,t-v(30.85))/.30) if t>=v(30.85) else 0;s=tranco(t,v(30.85),12,9,.14);f=z/1.52;Y=lambda y:900+(y-900)*f+s[1];X_=lambda x:540+(x-540)*f+s[0];SALA.fundo(tl,t,z,(378,680),(540+s[0],900+s[1]),True,.86,(1.06,.86,.68),1.4);_poder(tl,t,q,.8+.6*b,740);fagulhas(tl,t,540,1700,.9);_roda(tl,t,0,(.96,.85,.74),[(k_,X_(x),Y(y),zz*f) for k_,x,y,zz in((1,268,1330,.93),(2,812,1330,.93),(0,96,1420,1.02),(3,986,1420,1.02))]);p=(X_(540),Y(1430));x=exu_capa(.87*f,p,t,1,1.5*math.sin(t*2.4),.8*(1-ss(.8,1.3,q)));pes(tl,*p,220,32,.55);tl+=brilho_volta(x,50)[...,None]*np.array(OURO,'float32')*.34;borda(x,-6,3,(255,206,130),.8);borda(x,6,3,(255,110,70),.7);poe(tl,x);riscos(tl,t,(540,820),(600,900),84,.020,(255,214,130),.10+.45*b);tl*=VIN**.7;flash(tl,.35*math.exp(-q/.06))
def _sil(t,L): # empurrão da voz em cada sílaba do mojubá
    return sum(math.exp(-(t-v(a))/.09)*k for a,k in L if t>=v(a))
@plano
def mojuba1(tl,t,q,u,i): # ele acena com a cabeça e ri
    a=v(33.15);ri=int(t>=a-.03);e=_sil(t,((32.45,.6),(32.66,.5),(32.86,.5),(33.15,1.4)));z=1.50+.10*u;SALA.fundo(tl,t,3.2,(300,660),(540,900),False,.80,(1.08,.78,.60),1.4);riscos(tl,t,(540,900),(560,820),84,.020,(255,170,100),.16+.30*e);tl*=VIN;fagulhas(tl,t,540,1900,.9);x=exu_perto(ri,z*(1+.02*e),(384,690),(540,970),0,g=-2+1.6*e,dy=15*e+(5*math.sin(t*36) if ri else 0));tl+=brilho_volta(x,60)[...,None]*np.array(OURO,'float32')*.40;borda(x,-9,4,(255,190,110),.8);borda(x,9,4,(255,110,70),.6);poe(tl,x)
@plano
def mojuba2(tl,t,q,u,i): # a bengala bate no chão
    a=v(33.95);e=t-a;sobe=(ss(0,.22,q)*(1-ss(-.085,0,e)))*58;b=math.exp(-max(0,e)/.16) if e>=0 else 0;s=tranco(t,a,26,10,.13);z=2.62;fo=(300,1130);po=(540+s[0],1120+s[1]);SALA.fundo(tl,t,3.4,(378,1010),(540+s[0],700+s[1]),True,.80,(1.04,.80,.66),1.1);tl*=VIN
    for w,(x_,l) in enumerate(((270,150),(490,150))):pes(tl,po[0]+(x_-fo[0])*z,po[1]+(1262-fo[1])*z,l*1.5,36,.55)
    if e>=0: # onda no chão e poeira
        cx,cy=po[0]+(183-fo[0])*z,po[1]+(1263-fo[1])*z;r=60+900*sai(e/.5);al=max(0,1-e/.5);im=np.zeros((ALT//2,LARG//2),'uint8');cv2.ellipse(im,(int(cx/2),int(cy/2)),(int(r/2),int(r*.26/2)),0,0,360,255,max(2,int(13*al)),cv2.LINE_AA);tl+=cv2.resize(im,(LARG,ALT),interpolation=cv2.INTER_LINEAR)[...,None].astype('float32')/255*np.array((255,214,150),'float32')*al
    x=exu_pe(z,po,t,beng=sobe,foco=fo);borda(x,-8,4,(255,200,120),.8);borda(x,8,4,(255,110,70),.7);poe(tl,x)
    if e>=0:fumaca(tl,t,cx,cy+90,260+260*sai(e/.4),330,.75*max(0,1-e/.75),(255,214,170));riscos(tl,t,(int(cx),int(cy)),(330,300),60,.026,(255,224,150),.55*b);flash(tl,.35*math.exp(-e/.05))
@plano
def mojuba3(tl,t,q,u,i): # o tambor responde
    b=bate(t);s=tranco(t,TT.BAT[TT.batida(t)[0]],7*b,12,.08);SALA.fundo(tl,t,3.1,(470,700),(540+s[0],960+s[1]),False,.76,QUENTE,1.3);tl*=VIN;gente(tl,t,1,70,1760,1.42,(.70,.60,.52),4);gente(tl,t,2,1010,1760,1.42,(.70,.60,.52),4);riscos(tl,t,(540,820),(520,780),84,.020,(255,205,120),.14+.36*b);z=lerp(2.12,1.86,sai(u*1.4))*(1+.014*b);ogã(tl,t,BO[i],z,(362,140),(540+s[0],330+s[1]),contorno=(-7,3,(255,190,110),.7));poeira(tl,t,540,1900,.5,520,1700)
@plano
def odara(tl,t,q,u,i): # ele no meio, contente
    z=1.70+.10*u;SALA.fundo(tl,t,2.6,(378,640),(540,900),False,.90,(1.06,.90,.70),1.3);_poder(tl,t,q,1.1,760);fagulhas(tl,t,540,1900,.9);gente(tl,t,0,70,1820,1.62,(.84,.74,.62),4);gente(tl,t,3,1016,1820,1.62,(.84,.74,.62),4);x=exu_capa(z,(540,700),t,1,3*math.sin(t*math.pi/.4615),.5+.3*bate(t),foco=(378,340));tl+=brilho_volta(x,60)[...,None]*np.array(OURO,'float32')*.46;borda(x,-7,3,(255,206,130),.8);borda(x,7,3,(255,130,80),.7);poe(tl,x);tl*=VIN**.6
@plano
def fe(tl,t,q,u,i): # a fé no rosto da mais velha
    z=4.0+.25*u;SALA.fundo(tl,t,3.4,(180,640),(540,900),False,.84,(1.06,.86,.66),1.6);clareia(tl,820,420,620,OURO,.34);gente(tl,t,1,1010,2560,2.6,(.74,.64,.54),7);tl*=VIN;poeira(tl,t,540,1900,.7,520,1700);gente(tl,t,0,520,780+(968-262)*z,z,(1.05,.96,.84),0,0,(8,3,(255,206,130),.8),.8)
@plano
def todos(tl,t,q,u,i): # a gira inteira
    z=1.60-.09*sai(u*1.2);f=z/1.52;Y=lambda y:960+(y-960)*f;X_=lambda x:540+(x-540)*f;SALA.fundo(tl,t,z,(378,690),(540,930),True,.88,(1.06,.88,.70),1.4);_poder(tl,t,q,.8,820);fagulhas(tl,t,540,1750,.8);_roda(tl,t,0,(.98,.88,.76),[(k_,X_(x),Y(y),zz*f) for k_,x,y,zz in((1,212,1380,.86),(2,668,1360,.88),(3,884,1350,.90),(0,66,1470,.95))]);p=(X_(434),Y(1510));x=exu_pe(.83*f,p,t,g=1.2*math.sin(t*2),beng=16*max(0,math.sin(math.pi*TT.batida(t)[1]/.46)));pes(tl,*p,230,30,.55);tl+=brilho_volta(x,50)[...,None]*np.array(OURO,'float32')*.34;borda(x,-6,3,(255,206,130),.8);borda(x,6,3,(255,110,70),.7);poe(tl,x);ogã(tl,t,BO[i],1.0*f,(395,1344),(X_(862),1938+30*(f-1)),(.98,.88,.76),contorno=(-6,3,(255,200,120),.7));tl*=VIN**.7
@plano
def final(tl,t,q,u,i): # gargalhada, e a cartola volta para cima dos olhos
    h=ss(1.36,2.02,q);r=q<1.28;ri=int(r and (q<.12 or math.sin((q-.12)*2*math.pi*3.6)>-.45));z=1.61-.09*ss(.2,1,u);ha=(1-ss(1.05,1.3,q))*math.sin(t*2*math.pi*5.6);SALA.fundo(tl,t,3.45-.15*u,(380,690),(540,900),False,.80-.10*h,tuple(lerp(a,b,h) for a,b in zip((1.08,.80,.62),VERM)),1.5);tl*=VIN;b=bate(t);riscos(tl,t,(540,985),(560,820),84,.018,(255,150,90),.10+.12*b);nevoa_chao(tl,t,1900,.42,(255,170,130));fagulhas(tl,t-D,540,1900,.9);p=(540,985+10*b);x=exu_perto(ri,z,(384,690),p,h,g=.8*math.sin((t-D)*1.7)-1.5*(1-h)*max(0,ha),dy=-2*math.sin((t-D)*2.4)-7*max(0,ha));tl+=brilho_volta(x,60)[...,None]*np.array(BRASA,'float32')*.42;borda(x,-9,4,(255,150,84),.85);borda(x,9,4,(255,96,60),.60);poe(tl,x)
OUR=(255,211,77,255);CRE=(255,240,206,255);LI=[legenda(x,CRE if k<7 else OUR,tam) for k,(a,b,x,tam) in enumerate(LEG)]
Y_GR=dict(laroye1=(540,1470,-4),laroye2=(540,1470,4),laroye3=(540,1520,-2),mojuba1=(540,1480,-3),mojuba2=(560,560,3),mojuba3=(540,1500,-3))
def quadro(i,arroba_=True):
    t=i/FPS;k=max(j for j in range(len(PL)) if CORT[j]<=t+1e-6);a,b=CORT[k],CORT[k+1];tl=np.zeros((ALT,LARG,3),'float32');f=PL[k];n=f.__name__;f(tl,t,t-a,(t-a)/(b-a),i);np.clip(tl,0,255,out=tl)
    for (x,z,tx,tam),im in zip(LEG,LI):
        if x<=t<z:carimba(tl,im,t,x,540,1530 if n!='sombra_ri' else 1318,-1.2 if tam>=136 else 0,.40 if tam>=150 else .15)
    for j,(x,z,tx,h) in enumerate(GRITO):
        if x<=t<z:
            X_,Y,g=Y_GR[n] if n in Y_GR else Y_GR['laroye1'];p=math.exp(-(t-h)/.10) if t>=h else 0;e=t-x;im=GR[tx];cola(tl,im,X_+7*p*math.sin(t*71),Y+7*p*math.sin(t*83),(1+.10*p)*(.72+.28*sai(e/.09))*(1.10 if j==2 else 1),g+2.5*math.exp(-e/.10)*math.sin(e*34),min(1,e/.034+.4))
    if n=='rosto':carimba(tl,PLA,t,-1,540,1478,-1.4,0)
    if n=='todos':carimba(tl,PLF,t,CORT[k]+.02,540,316,-1.4,.5)
    if n=='final':carimba(tl,PLF,t,-1,540,1478,-1.4,0)
    tl*=np.array([1.015,.99,.95],'float32')
    if arroba_:tl[:260]=tl[:260]*AR[1]+AR[0]
    return np.clip(tl,0,255).round().astype('uint8')
